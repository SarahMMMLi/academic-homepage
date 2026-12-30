"""Rebuild the site from local sources. Optional --pdf regenerates the 300 ppi handouts."""
from pathlib import Path
from html import escape
from urllib.parse import urlsplit
import json
from guide import write_guide
from profile_section import header
import subprocess
import sys
import shutil
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
def read(path):
    return (ROOT / path).read_text(encoding="utf-8")

def link(item,topic):
    href = escape(item["href"])
    label = escape(item["label"])
    url = urlsplit(item["href"])
    tags = [item.get("keywords", "")]
    if url.hostname == "github.com":
        tags.append("github repository repo")
    if url.hostname == "arxiv.org":
        identifier = url.path.rsplit("/", 1)[-1]
        tags.extend([identifier, "20" + identifier[:2]])
    if url.hostname == "doi.org":
        tags.extend(["doi", url.path[1:]])
    if label == "Recorded talk":
        tags.append("video recording")
    tags = escape(" ".join(tags).strip())
    return f'<a href="{href}" data-keywords="{tags}" aria-label="{label} for {topic}">{label}</a>'

def zoo_resources():
    project, *links = json.loads(read('data/zoo.json'))
    def anchor(item):
        lang = ' lang="zh-Hans"' if item['label'] == '中文导览' else ''
        return f'<a{lang} href="{escape(item["href"])}">{escape(item["label"])}</a>'
    tours = ''.join(map(anchor, links[:3]))
    topics = ''.join(map(anchor, links[3:]))
    return f'''<aside id="zoo" aria-labelledby="zoo-heading" class="resources zoo-resources">
<h2 id="zoo-heading">{anchor(project)}</h2>
<div class="links" role="group" aria-label="Map and tours">{tours}</div>
<div class="links zoo-topics" role="group" aria-label="Browse the Zoo">{topics}</div>
</aside>'''

def article(item):
    p = {k: escape(str(v)) for k, v in item.items() if k != 'links'}
    n, i = p['number'], p['id']
    names = p['authors'].replace("S.M. Li", "<strong>S.M. Li</strong>")
    action = lambda x: link(x,p['short'])
    role = action(next(x for x in item['links'] if x['href'].startswith('#role-')))
    materials = ''.join(action(x) for x in item['links'] if not x['href'].startswith('#'))
    events = ''.join(action(x) for x in item['links'] if x['href'].startswith(('#talk-', '#poster-')))
    paper_link = 'QPL manuscript' if i == '11' else 'Paper PDF'
    keywords = escape(" ".join(item.get(k, "") for k in ("author_names", "keywords")))
    return f"""<article class="paper" data-topic="{p['topic']}" data-keywords="{keywords}" id="paper-{i}">
<div class="meta"><span class="pub-number">[{i}]</span><strong class="short">{p['short']}</strong><span class="venue">{p['venue']}</span><span class="resource-hits"></span></div>
<h2>{p['question']}</h2>
<div class="story">
<figure><a href="assets/originals/{n}.png" target="_blank" rel="noopener" aria-label="View full-resolution illustration for {p['short']}">
<img src="assets/preview/{n}.webp" width="1774" height="887" loading="lazy" decoding="async" alt="{p['alt']}"></a>
<figcaption><span>{p['left']}</span><span>{p['right']}</span></figcaption></figure>
<div class="story-copy">
<section><h3>The problem</h3><p>{p['problem']}</p></section>
<section><h3>The idea</h3><p>{p['idea']}</p></section>
</div></div>
<p class="reading-note">{p['scope']}</p>
<div class="citation"><span class="paper-title">{p['title']}</span><div class="authors">{names}</div></div>
<div class="links paper-materials" role="group" aria-label="Resources for {p['short']}"><a href="{p['source']}" aria-label="{paper_link} for {p['short']}">{paper_link}</a>
{materials}</div>
<div class="links paper-extras" role="group" aria-label="Contributions, presentations and illustrations for {p['short']}">{role}{events}
<a class="single-sheet" aria-label="One-page illustration for {p['short']}" href="illustrated/{n}.pdf" target="_blank" rel="noopener">One-page illustration · PDF</a>
<a href="assets/originals/{n}.png" aria-label="HD artwork for {p['short']}" download="Sarah-Meng-Li-{n}.png">HD artwork · PNG</a>
</div>
<p class="source-locations">{p['locator']}</p>
</article>"""

def main():
    papers = json.loads(read('data/papers.json'))
    assert len(set(p['id'] for p in papers)) == len(papers)
    html = read('tools/layout.html')
    pieces = {'PROFILE':header(), 'ZOO':zoo_resources(), 'SEARCH':read('tools/paper-search.js'), 'PAPERS': '\n'.join(map(article,papers)), 'TALKS':read('data/talks.html'),
              'POSTERS':read('data/posters.html'), 'STYLES':read('tools/illustrations.css')}
    for name,value in pieces.items():
        key = '@@'+name+'@@'
        assert html.count(key)==1, name
        html = html.replace(key,value)
    if '--pdf' in sys.argv:
        (ROOT / 'illustrated').mkdir(exist_ok=True)

        # Use full-dimension print files. Keep the original PNGs untouched.
        with TemporaryDirectory(dir=ROOT) as temp:
            path = Path(temp)
            encoding = 'assets/originals/'
            ext = '.png'
            if '--lossless' not in sys.argv and shutil.which('sips'):
                for p in papers:
                    num = p['number']
                    subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','97',
                                    'assets/originals/'+num+'.png','--out',str(path/(num+'.jpg'))],
                                   cwd=ROOT,check=True,stdout=subprocess.DEVNULL)
                encoding = path.name+'/'
                ext = '.jpg'
            for key,name in [('all','Research-in-Pictures')] + [(str(p['id']),p['number']) for p in papers]:
                subprocess.run(['typst','compile','--root','.','--input','paper='+key,'--input',
                                'art='+encoding,'--input','ext='+ext,'tools/sheet.typ',
                                'illustrated/'+name+'.pdf'],cwd=ROOT,check=True)
    total=(ROOT/'illustrated/Research-in-Pictures.pdf').stat().st_size/1e6
    html=html.replace('@@SIZE@@',f'{total:.1f} MB')
    assert '@@' not in html
    (ROOT / 'index.html').write_text(html,encoding='utf-8')
    write_guide()
if __name__ == '__main__':
    main()
