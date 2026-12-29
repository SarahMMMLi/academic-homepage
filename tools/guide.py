"""Generate the private GitHub front page from the same material as the site."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
def write_guide():
    papers=json.loads((ROOT/'data/papers.json').read_text(encoding="utf-8"))
    sections={'circuits':'Quantum circuits','qec':'Quantum error correction','ftqc':'Fault-tolerant quantum computing'}
    out=['# Sarah Meng Li','University of Amsterdam & QuSoft',
         'How do we turn a quantum operation into a circuit we can build, check and trust when gates can fail?',
         '[![A mouse and a cat cross a river, protect a star and inspect a fault in a strand of yarn.](assets/cover.webp)](illustrated/Research-in-Pictures.pdf)',
         '[All illustrated papers](illustrated/Research-in-Pictures.pdf) · [CV](assets/Sarah-Meng-Li-CV.pdf) · [Personal website](https://sarahmengli.com/) · [Quantum Circuit Zoo](https://qc-outreach.github.io/quantum-circuit-zoo/)',
         ' · '.join(f'[{title}](#{title.lower().replace(" ","-")})' for title in sections.values())]
    for topic,title in sections.items():
        out.append('## '+title)
        for p in (p for p in papers if p['topic']==topic):
            n=p['number']
            out.extend([f"### {p['question']}",
                        f"[![{p['alt']}](assets/preview/{n}.webp)](illustrated/{n}.pdf)",
                        p['problem'], '<details>\n<summary>How we approached it</summary>\n\n'+p['idea']+'\n\n'+p['scope']+'\n\n</details>',
                        f"**[{p['id']}] {p['title']}**  \n{p['authors']}  \n[One-page illustration](illustrated/{n}.pdf) · [Read the paper]({p['source']}) · [Full-resolution PNG](assets/originals/{n}.png)"])
    out.extend(['---','To view the full website with talks and posters, open `index.html` in the downloaded project. See [editing and export notes](tools/EDITING.md).'])
    (ROOT/'README.md').write_text('\n\n'.join(out)+'\n',encoding='utf-8')
if __name__=='__main__':
    write_guide()
