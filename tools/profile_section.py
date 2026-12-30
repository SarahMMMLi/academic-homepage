"""Don’t duplicate the profile or its contact links between the site and GitHub."""
import json,re
from pathlib import Path
from html import escape
ROOT=Path(__file__).resolve().parents[1]
def about():
    return json.loads((ROOT/'data/about.json').read_text(encoding='utf-8'))

def inline(s):
    out=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',escape(s))
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',out)

def contact(record,github=False):
    key, label, href = map(escape,record)
    src = f"assets/icons/{key}.svg"
    if github:
        return f'<a href="{href}" title="{label}"><img width="34" height="34" src="{src}" alt="{label}"></a>'
    icon=(ROOT / src).read_text().strip().replace('<svg ','<svg aria-hidden="true" focusable="false" width="32" height="32" ')
    return f'<a aria-label="{label}" href="{href}" title="{label}">{icon}<span>{label}</span></a>'

def header():
    profile=about()
    links='\n'.join(contact(a) for a in profile['profiles'])
    lead,body,zoo=map(inline,profile['paragraphs'])
    return f"""<section id="about" aria-labelledby="name">
<header class="profile">
<div class="portrait"><img id="photo" src="assets/portrait.webp" width="1504" height="1128" alt="Sarah Meng Li"></div>
<div class="identity">
<h1 id="name">Sarah Meng Li</h1>
<p>PhD student in Computer Science <span>·</span> <span class="institution">University of Amsterdam, QuSoft &amp; CWI</span></p>
<div class="contacts" role="group" aria-label="Contact and profiles">{links}</div>
</div>
</header>
<div class="bio">
<h2 id="about-title">About</h2>
<div class="bio-copy">
<p class="lead">{lead}</p>
<p>{body}</p>
<p class="zoo"><span class="gold-star" aria-hidden="true">★</span>{zoo}</p>
<p>Beyond research, I enjoy photography, travelling, and cooking. You can find more on my <a class="personal" href="https://sarahmengli.com/" target="_blank" rel="noopener noreferrer">personal website <span aria-hidden="true">↗</span></a>.</p>
</div></div></section>"""

def guide_profile():
    info=about()
    links=' &nbsp; '.join(contact(a,True) for a in info['profiles'])
    def relink(m):
        label,dest=m.groups()
        if dest=='#papers': dest='illustrated/Research-in-Pictures.pdf'
        if dest.startswith('#paper-'): dest='illustrated/'+dest[7:].zfill(2)+'.pdf'
        return f'[{label}]({dest})'
    paragraphs=[re.sub(r'\[([^\]]+)\]\(([^)]+)\)',relink,s) for s in info['paragraphs']]
    return ['PhD student in Computer Science · University of Amsterdam, QuSoft & CWI',links,'## About', *paragraphs, '## Research']
