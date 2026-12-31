#let papers = json("../data/papers.json")
#let only = sys.inputs.at("paper", default: "all")
#let area = (circuits: "Quantum circuits", nisq: "NISQ", qec: "Quantum error correction", ftqc: "Fault-tolerant quantum computing")
#let ink = rgb("#322b28")
#let green = rgb("#155955")
#let wine = rgb("#873451")
#let muted = rgb("#635952")
#let rule = rgb("#daccb9")
#let sans = ("Avenir Next","Libertinus Serif")
#let serif = ("Iowan Old Style","Palatino","Libertinus Serif")
#let label(s) = text(font: sans, size: 8pt, weight: "semibold", tracking: 0.9pt, fill: wine, upper(s))
#let prose(title, s) = block(width: 100%)[
  #text(font:serif, size:15pt, fill:green, weight:"bold", title)
  #v(3pt)
  #text(font:sans, size:10.6pt, s)
]
#set document(title:"Research in pictures — Sarah Meng Li",author:"Sarah Meng Li",date:none)
#set page(width: 478pt, height: 690pt, margin:(x:26.12pt,y:22pt), fill:rgb("#fffdf9"))
#set text(font:sans, size:10pt,fill:ink,lang:"en",hyphenate:false)
#set par(spacing:3.3pt, leading: 5.3pt)
#show link: it => text(fill:green,it)
#for p in papers {
  if only != "all" and only != str(p.id) {continue}
  let source = p.source
  grid(columns:(auto,1fr,auto),align:horizon,
    text(font:serif,weight:"bold",size:12pt,fill:green)[Sarah Meng Li],
    align(center,label(area.at(p.topic))),
    text(font:sans,weight:"semibold",fill:wine, size:10pt)[#p.number],
  )
  v(4pt)
  line(length:100%,stroke:.6pt+rule)
  v(8pt)
  text(font:sans,weight:"semibold",size:9pt,fill:wine,p.short)
  v(2pt)
  block(height:52pt)[
    #set par(leading:3pt)
    #text(size:21.3pt, font:serif,weight:"bold", p.question)
  ]
  v(3pt)
  image("../"+sys.inputs.at("art",default:"assets/originals/")+p.number+sys.inputs.at("ext",default:".png"),width:100%,alt:p.alt)
  v(4pt)
  grid(columns:(1fr,1fr),gutter:10pt,align:center,
     ..(p.left,p.right).map(s=>text(font:serif,style:"italic",fill:muted,size:10.2pt,s)))
  v(11pt)
  grid(columns:(1fr,1fr),column-gutter:16pt,prose("The problem",p.problem),prose("The idea",p.idea))
  v(8pt)
  block(width:100%,inset:(x:9pt,y:6pt),fill:rgb("#f3eddf"),radius:3pt)[
    #set par(leading:3pt)
    #text(font:serif, size:10.3pt, fill:ink, p.scope)
  ]
  v(1fr)
  line(length:100%,stroke:0.6pt+rule)
  v(5pt)
  set par(leading:3pt)
  link(source)[#text(font:serif,weight:"bold",size:10.5pt,p.title)]
  v(2pt)
  text(size:8.9pt,p.authors)
  v(3pt)
  link(source)[#text(size:8pt,weight:"semibold")[Read the paper ↗]]
  h(5pt)
  text(size:8pt,fill:muted,p.locator)
  pagebreak(weak:true)
}
