"""Generate the GitHub front page from the same material as the site."""
from pathlib import Path
import json
from profile_section import guide_profile
ROOT=Path(__file__).resolve().parents[1]
def write_guide():
    papers=json.loads((ROOT/'data/papers.json').read_text(encoding="utf-8"))
    zoo = json.loads((ROOT/'data/zoo.json').read_text(encoding="utf-8"))
    sections={'circuits':'Quantum circuits','qec':'Quantum error correction','ftqc':'Fault-tolerant quantum computing'}
    out=['# Sarah Meng Li', *guide_profile(),
         '[![A mouse and a cat cross a river, protect a star and inspect a fault in a strand of yarn.](assets/cover.webp)](illustrated/Research-in-Pictures.pdf)',
         '[All illustrated papers](illustrated/Research-in-Pictures.pdf) · [CV](assets/Sarah-Meng-Li-CV.pdf)',
         ' · '.join(f'[{title}](#{title.lower().replace(" ","-")})' for title in sections.values())]
    for topic,title in sections.items():
        out.append('## '+title)
        for p in (p for p in papers if p['topic']==topic):
            n=p['number']
            resources = ''.join(f" · [{link['label']}]({link['href']})" for link in p['links']
                                if link['href'].startswith('https://'))
            out.extend([f"### {p['question']}",
                        f"[![{p['alt']}](assets/preview/{n}.webp)](illustrated/{n}.pdf)",
                        p['problem'], '<details>\n<summary>How we approached it</summary>\n\n'+p['idea']+'\n\n'+p['scope']+'\n\n</details>',
                        f"**[{p['id']}] {p['title']}**  \n{p['authors']}  \n[Read the paper]({p['source']}){resources}<br>\n[One-page illustration](illustrated/{n}.pdf) · [Full-resolution PNG](assets/originals/{n}.png)"])
    out.append(f"## [{zoo[0]['label']}]({zoo[0]['href']})")
    for group in (zoo[1:4], zoo[4:]):
        out.append(' · '.join(f"[{entry['label']}]({entry['href']})" for entry in group))
    out.extend(['---','[Search the papers and resources](https://sarahmmmli.github.io/academic-homepage/#papers). Try `SpiderCat slides`, `GitHub` or a coauthor’s name. See [editing and export notes](tools/EDITING.md).'])
    (ROOT/'README.md').write_text('\n\n'.join(out)+'\n',encoding='utf-8')
if __name__=='__main__':
    write_guide()
