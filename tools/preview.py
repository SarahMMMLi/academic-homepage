"""Generate a private, self-contained preview from the current site."""
from pathlib import Path
import base64, json
import re
import sys
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'index.html').read_text(encoding="utf-8")
def data(name):
    kind='application/pdf' if name.endswith('.pdf') else 'image/webp'
    return "data:"+kind+";base64,"+base64.b64encode((ROOT/name).read_bytes()).decode('ascii')

html=re.sub(r'(assets/(?:originals|preview)/[0-9]+[.](?:png|webp))[?]v=[0-9a-f]{12}', r'\1', html)
# This edition opens without the ZIP. Keep the original papers and CV accessible.
html=re.sub(r'<a href="assets/originals/\d+.png" download="[^"]+"[^>]*>[^<]*</a>','',html)
html=re.sub(r'<a href="assets/originals/\d+.png" aria-label="HD artwork[^"]+"[^>]*>[^<]*</a>','',html)
html=re.sub(r'<a href="assets/originals/(\d+).png" target="_blank" rel="noopener" aria-label="View full-resolution illustration for ([^"]+)">',r'<a class="enlarge" href="#art-dialog" aria-label="View full-resolution illustration for \2">',html)
html=re.sub(r'(assets/posters/[A-Za-z0-9-]+[.](?:pdf|webp))[?]v=[0-9a-f]{12}',lambda m:data(m[1]),html)
html=html.replace('assets/portrait.webp',data('assets/portrait.webp'))
# Embed the reader in the offline edition using the site's existing hash navigation.
cv=(ROOT/'cv.html').read_text(encoding='utf-8')
css=cv.split('<style>',1)[1].split('</style>',1)[0].split('.cv-bar{',1)[1]
html=html.replace('</style>',".cv-bar{"+css+'\n#cv .cv-bar{position:sticky;top:calc(var(--nav-height, 68px))} #cv .cv-home{display:none!important} #cv .cv-sheet span{scroll-margin-top:160px}</style>',1)
html=html.replace('document.documentElement.style.scrollPaddingTop=',"document.documentElement.style.setProperty('--nav-height',navigation.offsetHeight+'px');document.documentElement.style.scrollPaddingTop=")
reader=cv.split('<body>',1)[1].split('</body>',1)[0].replace('href="index.html#about"','href="#about"')
reader=reader.replace('<main class="cv-pages">','<div class="cv-pages">').replace('</main>','</div>')
reader=re.sub(r'assets/(Sarah-Meng-Li-CV[.]pdf|cv/page-\d+[.]webp)[?]v=[0-9a-f]+',lambda m:data("assets/"+m[1]),reader)
html=html.replace('href="cv.html"','href="#cv" data-page="cv"')
html=html.replace('</main>','<section class="page" hidden id="cv">'+reader+'</section></main>')
papers=json.loads((ROOT/'data/papers.json').read_text(encoding='utf-8'))
for item in papers:
    p='assets/preview/'+item['number']+'.webp'
    html=html.replace(p,data(p))
html=html.replace('</style>',"""
#art-dialog{padding:1rem;border:none;border-radius:4px;background:var(--paper);color:var(--ink);max-width:96vw;max-height:95vh}
#art-dialog::backdrop{background:#211b16bd}
#art-dialog img{display:block;width:min(3200px,88vw);height:auto}
#art-dialog .controls{display:flex;align-items:center;justify-content:space-between;margin-bottom:.6rem;gap:1rem;flex-wrap:wrap}
#art-dialog button,#art-dialog a{min-height:44px;font-weight:600;display:inline-flex;align-items:center}
#art-dialog h2{font-size:clamp(1.25rem,2.1vw,1.9rem);max-width:56ch;margin:0 0 .7rem}
</style>""",1)
html=html.replace('<main>',"""<main><dialog id="art-dialog" aria-labelledby="art-question">
<div class="controls"><a id="art-download" download>Save full-size WebP</a><button type="button" id="close-art">Close ×</button></div>
<h2 id="art-question"></h2><img id="large-scene" alt=""></dialog>""",1)
html=html.replace("function compact(on){","""const dlg=$('#art-dialog');
all('a.enlarge').forEach(a=>a.addEventListener('click',e=>{
 e.preventDefault();
 const src=a.querySelector('img'),parent=a.closest('article');
 $('#large-scene').src=src.src;
 $('#large-scene').alt=src.alt;
 $('#art-question').textContent=parent.querySelector('h2').textContent;
 $('#art-download').href=src.src;
 $('#art-download').download='Sarah-Meng-Li-'+parent.id+'.webp';
 dlg.showModal();
}));
$('#close-art').onclick=()=>dlg.close();
dlg.onclick=e=>{if(e.target===dlg)dlg.close()};
function compact(on){""")
assert '"assets/' not in html and '"illustrated/' not in html
assert html.count('class="enlarge"')==len(papers),html.count('class="enlarge"')
Path(sys.argv[1]).write_text(html,encoding="utf-8")
