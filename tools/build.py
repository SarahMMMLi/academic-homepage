"""Rebuild the site and repository overview from local sources."""
from pathlib import Path
from html import escape
from urllib.parse import urlsplit
import json
from hashlib import sha256
from guide import write_guide
from profile_section import header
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

def artwork(path):
    version = sha256((ROOT / path).read_bytes()).hexdigest()[:12]
    return f"{path}?v={version}"

def article(item):
    p = {k: escape(str(v)) for k, v in item.items() if k != 'links'}
    n, i = p['number'], p['id']
    png = artwork(f'assets/originals/{n}.png')
    webp = artwork(f'assets/preview/{n}.webp')
    names = p['authors'].replace("S.M. Li", "<strong>S.M. Li</strong>")
    action = lambda x: link(x,p['short'])
    role = action(next(x for x in item['links'] if x['href'].startswith('#role-')))
    materials = ''.join(action(x) for x in item['links'] if not x['href'].startswith('#'))
    events = ''.join(action(x) for x in item['links'] if x['href'].startswith(('#talk-', '#poster-')))
    keywords = escape(" ".join(item.get(k, "") for k in ("author_names", "keywords")))
    note = f'<p class="reading-note">{p["scope"]}</p>' if i in ('5','9') else ''
    return f"""<article class="paper" data-topic="{p['topic']}" data-keywords="{keywords}" id="paper-{i}">
<div class="meta"><span class="pub-number">[{i}]</span><strong class="short">{p['short']}</strong><span class="venue">{p['venue']}</span><span class="resource-hits"></span></div>
<h2>{p['question']}</h2>
<div class="story">
<figure><a href="{png}" target="_blank" rel="noopener" aria-label="View full-resolution illustration for {p['short']}">
<img src="{webp}" width="3200" height="1600" loading="lazy" decoding="async" alt="{p['alt']}"></a>
<figcaption><span>{p['caption']}</span><a class="source-credit" href="{p['source']}#page={p['page']}">Adapted from {p['figure']}</a></figcaption></figure>
<div class="story-copy">
<section><h3>The problem</h3><p>{p['problem']}</p></section>
<section><h3>The idea</h3><p>{p['idea']}</p></section>
</div></div>
{note}
<div class="citation"><span class="paper-title">{p['title']}</span><div class="authors">{names}</div></div>
<div class="links paper-materials" role="group" aria-label="Resources for {p['short']}"><a href="{p['source']}" aria-label="Paper PDF for {p['short']}">Paper PDF</a>
{materials}</div>
<div class="links paper-extras" role="group" aria-label="Contributions, presentations and illustrations for {p['short']}">{role}{events}
<a href="{png}" aria-label="HD artwork for {p['short']}" download="Sarah-Meng-Li-{n}.png">PNG · 3200 × 1600</a>
</div>
<p class="source-locations">{p['locator']}</p>
</article>"""

def main():
    papers = json.loads(read('data/papers.json'))
    assert len(set(p['id'] for p in papers)) == len(papers)
    html = read('tools/layout.html')
    pieces = {'PROFILE':header(), 'SEARCH':read('tools/paper-search.js'), 'PAPERS': '\n'.join(map(article,papers)), 'TALKS':read('data/talks.html'),
              'POSTERS':read('data/posters.html'), 'STYLES':read('tools/illustrations.css')}
    for name,value in pieces.items():
        key = '@@'+name+'@@'
        assert html.count(key)==1, name
        html = html.replace(key,value)
    assert '@@' not in html
    (ROOT / 'index.html').write_text(html,encoding='utf-8')
    write_guide()
if __name__ == '__main__':
    main()
