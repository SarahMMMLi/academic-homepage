"""Rebuild the site and repository overview from local sources."""
from pathlib import Path
from datetime import datetime
from html import escape
from urllib.parse import urlsplit
import json
from hashlib import sha256
from guide import write_guide
from cv import build_cv
from profile_section import header
ROOT = Path(__file__).resolve().parents[1]
DATE_LABELS = {
    'preprint': 'First posted on arXiv',
    'proceedings': 'Proceedings published',
    'journal': 'Journal issue',
}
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

def artwork(path):
    version = sha256((ROOT / path).read_bytes()).hexdigest()[:12]
    return f"{path}?v={version}"

def article(item):
    p = {k: escape(str(v)) for k, v in item.items() if k != 'links'}
    n, i = p['number'], p['id']
    png = artwork(f'assets/originals/{n}.png')
    webp = artwork(f'assets/preview/{n}.webp')
    names = p['authors'].replace("S.M. Li", "<strong>S.M. Li</strong>")
    materials = ''.join(link(x, p['short']) for x in item['links'])
    keywords = escape(" ".join(item.get(k, "") for k in ("author_names", "keywords", "short")))
    date = datetime.strptime(p['date'], '%Y-%m').strftime('%b %Y')
    date_label = DATE_LABELS[p['date_kind']]
    note = f'<p class="reading-note">{p["scope"]}</p>' if i in ('5','9') else ''
    return f"""<article class="paper" data-topic="{p['topic']}" data-keywords="{keywords}" id="paper-{i}">
<h2 class="paper-title">{p['title']}</h2>
<div class="authors">{names}</div>
<div class="meta"><span class="pub-number">[{i}]</span><time datetime="{p['date']}" title="{date_label}">{date}</time><span class="venue">{p['venue']}</span><span class="resource-hits"></span></div>
<p class="paper-question">{p['question']}</p>
<div class="story">
<figure><a href="{png}" target="_blank" rel="noopener" aria-label="View full-resolution illustration for {p['short']}">
<img src="{webp}" width="3200" height="1600" loading="lazy" decoding="async" alt="{p['alt']}"></a>
<figcaption><span>{p['caption']}</span><a class="source-credit" href="{p['source']}#page={p['page']}">Adapted from {p['figure']}</a></figcaption></figure>
<div class="story-copy">
<section><h3>The problem</h3><p>{p['problem']}</p></section>
<section><h3>The idea</h3><p>{p['idea']}</p></section>
</div></div>
{note}
<div class="links paper-materials" role="group" aria-label="Resources for {p['short']}"><a href="{p['source']}" aria-label="Paper PDF for {p['short']}">Paper PDF</a>
{materials}</div>
<p class="source-locations">{p['locator']}</p>
</article>"""

def appearances(name):
    """Render the same on-demand poster in the event and poster listings."""
    html = read('data/' + name + '.html')
    for item in json.loads(read('data/poster-files.json')):
        stem = item['file']
        key = '@@poster:' + stem + '@@'
        if key not in html:
            continue
        path = 'assets/posters/' + stem
        thumb, pdf = artwork(path + '.webp'), artwork(path + '.pdf')
        label = escape(item['label'])
        alt = escape(item['alt'])
        width, height = item['size']
        html = html.replace(key, f"""<div class="poster-view">
<a class="poster-thumb" href="{thumb}" aria-label="Enlarge poster for {label}">
<img data-src="{thumb}" width="{width}" height="{height}" alt="{alt}" decoding="async">
</a>
<div class="poster-tools"><button class="poster-open" type="button" aria-label="Enlarge poster for {label}">Enlarge</button><a href="{pdf}" download="{stem}.pdf" aria-label="Download PDF for {label}">Download PDF</a></div>
</div>""")
    return html


def main():
    papers = json.loads(read('data/papers.json'))
    assert len(set(p['id'] for p in papers)) == len(papers)
    # CV numbers are stable link targets, independent of publication order.
    papers.sort(key=lambda p: (p.get('featured', False), p['date']), reverse=True)
    html = read('tools/layout.html')
    pieces = {'PROFILE':header(), 'SEARCH':read('tools/paper-search.js'), 'PAPERS': '\n'.join(map(article,papers)), 'TALKS':appearances('talks'),
              'POSTERS':appearances('posters'), 'STYLES':read('tools/illustrations.css')}
    for name,value in pieces.items():
        key = '@@'+name+'@@'
        assert html.count(key)==1, name
        html = html.replace(key,value)
    assert '@@' not in html
    (ROOT / 'index.html').write_text(html,encoding='utf-8')
    build_cv()
    write_guide()
if __name__ == '__main__':
    main()
