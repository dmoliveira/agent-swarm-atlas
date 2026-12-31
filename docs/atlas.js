const $=s=>document.querySelector(s), grid=$('#grid'), search=$('input'), modal=$('dialog')
const repo='https://github.com/dmoliveira/agent-swarm-atlas'
const esc=s=>String(s??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const link=(url,label)=>/^https:\/\//.test(url)?'<a href="'+esc(url)+'">'+esc(label)+' ↗</a>':''
const section=(title,value)=>value?'<h4>'+title+'</h4><p>'+esc(value)+'</p>':''
const number=n=>String(n).padStart(2,'0')
// Each topology uses a three-row, five-column lattice. Red marks the deciding node.
const diagrams=[
 ['afkhdjn', 'ah fh kh dh jh nh', 'h'],
 ['bgldin','bd db gi ig ln nl bg gl di in','gi'],
 ['afkchmdjo','ac ah fc fm kh km cd hd hj mj mo','djo'],
 ['abdfhjln','ab bh dh fh jh lh nh','h'],
 ['akbgmicje','ab kg bg gm mi ic cj je','c'],
 ['afkhj','ah fh kh hj','h'],
 ['fcdmij','fc fm ci mi di ij','f'],
 ['akgbmdnje','ab kg gb gm bd mn nj de ej','e'],
 ['fbldni','fb fl bd bi li ln','f'],
 ['bgmdij','bg gm mb gi id ij','i'],
 ['afkhdjn','ah fh kh hd hj hn','h'],
 ['bdfhjln','bf bj fl jn bh dh lh nh','h'],
 ['fcdmij','fc cm mi ic ij di','m'],
 ['afkcbmij','ab fb kc bm ci mi ij','j'],
 ['afkchmdjo','ac fh km cd co hd hj mo','d'],
 ['fbdljn','fb fl bd ln dj nj','j'],
 ['fghij','fg gh hi ij ih','h'],
 ['bdhln','bd dn nl lb bh dh lh nh','h']
]
function art(id){
 const [nodes,edges,accent]=diagrams[id-1]
 const pos=c=>{let n=c.charCodeAt(0)-97;return [30+n%5*60,21+Math.floor(n/5)*45]}
 let svg='<svg aria-hidden="true" class="art" viewBox="0 0 300 132">'
 for(const edge of edges.split(' ')){
   const [x,y]=pos(edge[0]),[u,v]=pos(edge[1]), ang=Math.atan2(v-y,u-x)*180/Math.PI
   svg+='<g transform="translate('+x+' '+y+') rotate('+ang+')" fill="#172b40"><path stroke="#172b40" stroke-width="1.65" d="M0 0H'+Math.hypot(v-y,u-x)+'"/><path transform="translate('+(Math.hypot(v-y,u-x)-13)+' 0)" d="M0 0l-7 -4v8z"/></g>'
 }
 for(const c of new Set(nodes+edges.replaceAll(' ',''))){
   let [x,y]=pos(c),hot=accent.includes(c)
   svg+='<g transform="translate('+x+' '+y+')">'+(hot?'<circle r="17" fill="#fff0dc" stroke="#ec501e"/>':'')+'<circle r="10" stroke-width="2" stroke="'+(hot?'#ea4b13':'#142537')+'" fill="'+(hot?'#ea4b13':'#fffcf6')+'"/><circle r="3" fill="'+(hot?'white':'#142537')+'"/></g>'
 }
 return svg+'</svg>'
}
let patterns,projects,mode,rows
function detail(x){
 let html,links
 if(mode==='software'){
   html='<div class="num">'+esc(x.form)+'</div><h2>'+esc(x.name)+'</h2><p>'+esc([x.author_team_and_steward||x.owner,x.stack,x.license].filter(Boolean).join(' · '))+'</p>'
    +section(x.form==='Supplement'?'Suggested trial':'Claim',x.claim)+section('Evidence',x.achieved)+section('Cost', [x.cost,x.services].filter(Boolean).join(' '))+section('How to use',x.how_to_use)+section('Follow-up',x.follow_up)
   links=link(x.github,'GitHub')+link(x.guide,'Guide')+link(x.update_link,x.updated)+link(x.license_link,'License')
 } else {
   html='<div class="num">Pattern '+number(x.id)+'</div><h2>'+esc(x.technique)+'</h2>'+art(x.id)+'<p>'+esc(x.claim)+'</p>'+section(x.paper,x.impact_and_limits)+section('Experiment',x.experiment)+'<code>python3 patterns.py '+x.id+'</code>'
   links=link(x.url,'Paper')+link(x.github,x.relationship)+link(x.example,'Example')+link(repo+'/blob/main/'+x.demo,'Python demo')
 }
 $('article').innerHTML=html+'<div class="links">'+links+'</div>'
 modal.setAttribute('aria-label',x.name||x.technique)
 modal.showModal();modal.scrollTop=0
}
function render(){
 const q=search.value.toLowerCase().trim()
 const software=mode==='software'
 rows=(software?projects:patterns).filter(x=>[...document.querySelectorAll('select')].every(s=>!s.value||x[s.name]===s.value)&&(!q||Object.values(x).join(' ').toLowerCase().includes(q)))
 if(software)$('#count').textContent=rows.length+' profiles · evidence through Dec 2026'
 grid.innerHTML=rows.map((x,i)=>{
   const [tag,title,summary]=software?[x.form+' · '+x.license,x.name,[x.stack,x.pattern,x.updated].filter(Boolean).join(' · ')]:mode==='papers'?[x.technique,x.paper,x.impact_and_limits]:['Pattern '+number(x.id),x.technique,x.claim]
   return '<button class="card" data-i="'+i+'"><span class="arrow">↗</span><span class="num">'+esc(tag)+'</span>'+(mode==='patterns'?art(x.id):'')+'<h3>'+esc(title)+'</h3><p>'+esc(summary)+'</p></button>'
 }).join('')||'<p>No matches. Try a shorter search or clear the filters.</p>'
}
function show(){
 mode=['patterns','software','papers'].includes(location.hash.slice(1))?location.hash.slice(1):'patterns'
 search.value='';search.placeholder='Search '+mode
 document.querySelectorAll('.tabs a').forEach(a=>a.classList.toggle('active',a.hash==='#'+mode))
 $('#filters').innerHTML=mode==='software'?['form','license'].map((key,i)=>'<select aria-label="'+key+'" name="'+key+'"><option value="">All '+(i?'licenses':'categories')+'</option>'+[...new Set(projects.map(x=>x[key]))].sort().map(s=>'<option>'+esc(s)+'</option>').join('')+'</select>').join('')+'<span id="count"></span>':''
 render()
 if(location.hash)$('#library').scrollIntoView()
}
grid.onclick=e=>{const b=e.target.closest('button');if(b)detail(rows[b.dataset.i])}
$('.close').onclick=()=>modal.close()
modal.onclick=e=>{if(e.target===modal)modal.close()}
search.oninput=render;$('#filters').onchange=render
fetch('index.json').then(r=>r.json()).then(data=>{
 ;[patterns,projects]=data
 projects.sort((a,b)=>Number(!!b.shortlist)-Number(!!a.shortlist)||a.name.localeCompare(b.name))
 window.onhashchange=show
 document.querySelectorAll('a[href^="#"]').forEach(a=>a.onclick=()=>{if(location.hash===a.hash)show()})
 show()
}).catch(()=>grid.innerHTML='Could not load the data. '+link(repo,'Read on GitHub'))
