// Index the rendered citations and descriptions once. Link targets and image
// descriptions are deliberately excluded to avoid accidental keyword matches.
const paperQuery=$('#paper-query'), clearQuery=$('#clear-query');
const topics=all('[data-filter]');
let currentTopic='all';

function words(text){
 return text.normalize('NFKD').toLowerCase().replace(/\p{M}/gu,'')
  .replace(/\bsummaries\b/g,'summary').replace(/\b(video|poster|api|recording)s\b/g,'$1')
  .replace(/\b(?:1|one)[ -]page summary\b/g,'summary1 one page')
  .replace(/\b(?:3|three)[ -]page summary\b/g,'summary3 three page')
  .replace(/stabiliz/g,'stabilis').replace(/clifford\s*(?:\+|plus|\s)\s*t\b/g,'cliffordt')
  .replace(/\b(?:https?:\/\/)?(?:www\.)?arxiv\.org\/(?:abs|pdf)\//g,'arxiv ')
  .replace(/\b(?:https?:\/\/)?(?:dx\.)?doi\.org\//g,'doi ')
  .replace(/(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?\b/g,'$1')
  .match(/[\p{L}\p{N}]+/gu)||[];
}
function matches(tokens,term){
 // Word starts allow partial names without finding “Ross” in “across”.
 return term.length===1 ? tokens.includes(term) : tokens.some(word=>word.startsWith(term));
}
const paperIndex=all('.paper').map(paper=>{
 const topic=paper.dataset.topic;
 const topicName=topics.find(b=>b.dataset.filter===topic).textContent;
 const text=Array.from(paper.querySelectorAll('.paper-title,.authors,time,.venue,.paper-question,.story-copy p'),el=>el.textContent);
 const links=Array.from(paper.querySelectorAll('.links a'),a=>({
  a,tokens:words(a.textContent+' '+(a.dataset.keywords||''))
 }));
 const tokens=words([topic,topicName,paper.dataset.keywords,...text].join(' '));
 return {paper,topic,links,tokens:tokens.concat(...links.map(link=>link.tokens)),hits:paper.querySelector('.resource-hits')};
});

// Promote the relevant link next to the venue when looking for materials.
// A clone keeps the originals in their exact order for the next search.
const resourceWords=words('GitHub repo repository software code dataset data benchmark slides talk video recording poster Agda formalisation formalization arXiv DOI proceedings PDF summary1 summary3 supplement thesis API YouTube Zoo');
function filter(topic){
 currentTopic=topic;
 const query=paperQuery.value.trim();
 const number=query.match(/^(?:#?(\d{1,2})|\[(\d+)\])$/);
 const terms=words(query);
 const requested=terms.filter(t=>t.length>=3&&matches(resourceWords,t));
 let count=0, total=0;
 topics.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===topic)));
 for(const entry of paperIndex){
  const {paper,tokens,hits,links}=entry;
  const found=number ? paper.id==='paper-'+Number(number[1]||number[2]) :
   (!query||terms.length>0&&terms.every(term=>matches(tokens,term)));
  if(found)total++;
  paper.hidden=!found||(topic!=='all'&&topic!==entry.topic);
  if(!paper.hidden)count++;
  hits.replaceChildren();
  for(const {a,tokens:labels} of links){
   const promote=!paper.hidden&&!a.hash.startsWith('#poster-')&&requested.some(t=>matches(labels,t));
   a.hidden=false;
   if(promote){
    hits.append(a.cloneNode(true));
    a.hidden=true;
   }
  }
 }
 clearQuery.hidden=!paperQuery.value;
 $('#filter-status').textContent=count===1?'1 paper':count+' papers';
 $('#no-papers').hidden=count!==0;
 if(!count){
  $('#search-hint').textContent=total?'This search matches papers in other topics.':'Try a surname, an arXiv ID, or a resource such as slides or GitHub.';
  $('#reset-papers').textContent=total?'Search all topics':'Show all papers';
  $('#reset-papers').onclick=()=>{
   if(!total)paperQuery.value='';
   filter('all');
   paperQuery.focus();
  };
 }
}
paperQuery.addEventListener('input',()=>filter(currentTopic));
clearQuery.onclick=()=>{
 paperQuery.value='';
 filter(currentTopic);
 paperQuery.focus();
};
paperQuery.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&!e.isComposing&&paperQuery.value){
  e.preventDefault();
  clearQuery.click();
 }
});
topics.forEach(b=>b.onclick=()=>filter(b.dataset.filter));
