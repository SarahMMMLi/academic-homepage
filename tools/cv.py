"""Generate the static, same-origin CV reader from the downloadable PDF."""
from base64 import b64encode
import re
import subprocess
from hashlib import sha256
from html import escape
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'assets/Sarah-Meng-Li-CV.pdf'
OUTPUT = ROOT / 'cv.html'
PAGES = ROOT / 'assets/cv'


def version():
    return sha256(SOURCE.read_bytes()).hexdigest()[:16]


def sheet(page, pdf, targets, lines, number, count, stamp, image):
    w, h = float(page.mediabox.width), float(page.mediabox.height)
    # Lossless image plus a selectable text layer. Only the download uses the PDF.
    filename = f'page-{number:02}.webp'
    subprocess.run(['cwebp', '-quiet', '-lossless', str(image), '-o',
                    str(image.with_name(filename))], check=True)
    out = [f'<div class="cv-sheet" role="group" aria-label="Page {number} of {count}">',
           f'<img src="assets/cv/{filename}?v={stamp}" width="{round(w * 3)}" height="{round(h * 3)}" loading="lazy" decoding="async" alt="">',
           f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" fill="transparent" font-family="Palatino,serif">']
    for line in lines.iterfind('.//{*}line'):
        x,y,X,Y = (float(line.get(k)) for k in ('xMin','yMin','xMax','yMax'))
        text = escape(' '.join(t.text or '' for t in line))
        if text.strip() and X>x:
            out.append(f'<text x="{x:.2f}" y="{Y-(Y-y)*.2:.2f}" font-size="{Y-y:.2f}" textLength="{X-x:.2f}" lengthAdjust="spacingAndGlyphs">{text}</text>')
    out.append('</svg>')
    for key, dest in pdf.named_destinations.items():
        if key in targets and pdf.get_destination_page_number(dest)==number-1:
            out.append(f'<span id="cv-{key}" style="top:{100*(1-float(dest.top)/h):.3f}%"></span>')
    last = None
    for item in page.get('/Annots', []):
        ann = item.get_object()
        action = ann.get('/A', {})
        x,y,X,Y = map(float,ann['/Rect'])
        if action.get('/S') == '/GoTo':
            last = None
            dest = str(action['/D'])
            assert re.fullmatch(r'Item\.[0-9]+',dest) and dest in pdf.named_destinations
            link = f'href="#cv-{dest}" aria-label="Publication {dest[5:]}"'
        else:
            url = str(action['/URI'])
            assert url.startswith(('https://','mailto:'))
            words = [word.text or '' for word in lines.iterfind('.//{*}word')
                     if x <= (float(word.get('xMin'))+float(word.get('xMax')))/2 <= X
                     and y <= h-(float(word.get('yMin'))+float(word.get('yMax')))/2 <= Y]
            name = ' '.join(words).strip(' ,.;') or url
            extra = ''
            # Two rectangles can represent a single link wrapped onto two lines.
            if last and last[0] == url and 0 < last[1]-Y < 20 and x < last[2]:
                whole = re.sub(r'- ', '', last[3]+' '+name)
                out[-1] = out[-1].replace(escape(last[3])+'" target=',escape(whole)+'" target=')
                name = whole
                extra = ' tabindex="-1"'
            last = (url,Y,x,name)
            link = f'href="{escape(url)}" aria-label="{escape(name)}" target="_blank" rel="noopener noreferrer"{extra}'
        rect = f'left:{100*x/w:.3f}%;top:{100*(1-Y/h):.3f}%;width:{100*(X-x)/w:.3f}%;height:{100*(Y-y)/h:.3f}%'
        out.append(f'<a {link} style="{rect}"></a>')
    out.append('</div>')
    return '\n'.join(out)


def build_cv(force=False):
    stamp = version()
    template = (ROOT / 'tools/cv.html').read_text(encoding='utf-8')
    script = template.split('<script>',1)[1].split('</script>',1)[0]
    template = template.replace('@@SCRIPT@@', b64encode(sha256(script.encode()).digest()).decode())
    marker = f'<!-- PDF {stamp} -->'
    previous = OUTPUT.read_text(encoding='utf-8') if OUTPUT.exists() else ''
    if not force and marker in previous and all((PAGES/f).is_file() for f in re.findall(r'assets/cv/(page-\d+.webp)', previous)):
        body = previous.split(marker,1)[1].split('<!-- end pages -->',1)[0]
    else:
        from pypdf import PdfReader
        pdf = PdfReader(SOURCE)
        targets = {a.get_object().get('/A',{}).get('/D') for p in pdf.pages for a in p.get('/Annots', [])}
        xml = subprocess.check_output(['pdftotext','-bbox-layout',str(SOURCE),'-'])
        lines = ElementTree.fromstring(xml).findall('.//{*}page')
        with TemporaryDirectory() as work:
            subprocess.run(['pdftoppm','-png','-r','216',str(SOURCE),str(Path(work)/'p')],check=True)
            files = sorted(Path(work).glob('p-*.png'))
            assert len(pdf.pages)==len(lines)==len(files)>0
            body = '\n'.join(sheet(page,pdf,targets,lines[i],i+1,len(files),stamp,files[i])
                             for i,page in enumerate(pdf.pages))
            PAGES.mkdir(exist_ok=True)
            for f in Path(work).glob('page-*.webp'):
                (PAGES/f.name).write_bytes(f.read_bytes())
            for f in PAGES.glob('page-*.webp'):
                if f.name not in body:
                    f.unlink()
    OUTPUT.write_text(template.replace('@@VERSION@@',stamp).replace('@@PAGES@@',marker+body+'<!-- end pages -->'),encoding='utf-8')


if __name__ == '__main__':
    build_cv(force=True)
