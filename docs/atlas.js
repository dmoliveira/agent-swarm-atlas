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
    +section('Recommended for',x.shortlist)+section('Claim',x.claim)+section('Evidence',x.achieved)+section('Practical impact',x.impact)+section('Cost', [x.cost,x.services].filter(Boolean).join(' '))+(x.install?'<h4>Installation</h4><code>'+esc(x.install)+'</code>':'')+section('How to use',x.how_to_use)
    +section('Selected update · '+esc(x.updated),[x.version,x.release_change||x.commit_subject].filter(Boolean).join(' · '))
    +section('Credits',[x.package_author,x.contributors].filter(Boolean).join(' · '))+section('Follow-up',x.follow_up)
   links='<a href="compare.html?pick='+encodeURIComponent(x.name)+'">Compare →</a>'+link(x.github,'GitHub')+link(x.guide,'Guide')+link(x.artifact_link,x.artifact_kind+' · '+x.record)+link(x.update_link,'Update · '+x.updated)+link(x.license_link,'License')+link(x.pricing_link,'Pricing')+link(x.release_notes,'Release notes')+link(x.credits,'Contributors')+link(x.watch,'Releases')
 } else {
   html='<div class="num">Pattern '+number(x.id)+'</div><h2>'+esc(x.technique)+'</h2>'+art(x.id)+'<p>'+esc(x.claim)+'</p>'+section(x.paper,x.impact_and_limits)+section('Practical impact',x.impact)+section('Experiment',x.experiment)+'<code>python3 patterns.py '+x.id+'</code><h4>Recorded demo output</h4><code>'+esc(x.trace)+'</code><p class="meta">Scripted example of the mechanics. The paper’s benchmark is a separate experiment.</p>'
   links='<a href="results.html#result-'+x.id+'">See results →</a>'+link(x.url,'Paper')+link(x.github,x.relationship)+link(x.example,'Example')+link(repo+'/blob/main/'+x.demo,'Python demo')
 }
 $('article').innerHTML=html+'<div class="links">'+links+'</div>'
 modal.setAttribute('aria-label',x.name||x.technique)
 modal.showModal();modal.scrollTop=0
}
const isSoft=()=>mode==='software'
const titleOf=x=>isSoft()?x.name:mode==='papers'?x.paper:x.technique
const displayDate=d=>d.length===4?d:new Date(d+(d.length===7?'-01':'')+'T00:00:00Z').toLocaleDateString('en-GB',{month:'short',year:'numeric',day:d.length===7?undefined:'numeric',timeZone:'UTC'})
let table=false,order='desc',previous=''
function tableRows(){
 const update=order.startsWith('update')
 const column=isSoft()?(update?'Update':'First record'):'Paper date'
 const headings=[column,isSoft()?'Software':mode==='papers'?'Paper':'Pattern','Claim','Results & evidence','Practical impact']
 const cell=(i,html)=>'<td data-label="'+headings[i]+'">'+html+'</td>'
 return '<table><thead><tr>'+headings.map(h=>'<th scope="col">'+h+'</th>').join('')+'</tr></thead><tbody>'+rows.map((x,i)=>{
   const date=update?x.updated:x.record
   const url=update?x.update_link:isSoft()?x.artifact_link:x.url
   const sub=isSoft()?[x.owner,x.stack,x.license].filter(Boolean).join(' · '):mode==='papers'?x.technique:x.paper
   const other=isSoft()?'<div class="other">'+link(update?x.artifact_link:x.update_link,(update?'First ':'Update ')+displayDate(update?x.record:x.updated))+'</div>':''
   return '<tr>'+cell(0,link(url,displayDate(date))+other)+cell(1,'<button data-i="'+i+'">'+esc(titleOf(x))+' ↗</button><div class="meta">'+esc(sub)+'</div>')+cell(2,esc(x.claim))+cell(3,esc(x.result))+cell(4,esc(x.impact))+'</tr>'
 }).join('')+'</tbody></table>'
}
function render(){
 const q=search.value.toLowerCase().trim()
 const field=order.startsWith('update')?'updated':'record'
 const date=x=>x[field]
 const filters=[...document.querySelectorAll('#filters select')]
 rows=(isSoft()?projects:patterns).filter(x=>filters.every(s=>!s.value||(s.name==='shortlist'?(x.shortlist?'yes':'no'):s.name==='year'?date(x).slice(0,4):x[s.name])===s.value)&&(!q||Object.values(x).join(' ').toLowerCase().includes(q)))
 if(order!=='featured')rows.sort((a,b)=>date(a).localeCompare(date(b))*(order.endsWith('desc')?-1:1)||titleOf(a).localeCompare(titleOf(b)))
 $('#export').disabled=!rows.length
 $('#count').textContent=rows.length+' '+(isSoft()?'profiles':mode)
 $('#note').textContent=isSoft()?'171 profiles cover 170 repositories. First records can postdate launch. Updates show activity in 2026.':'Dates refer to the linked paper or preprint. Results come from the authors.'
 grid.classList.toggle('tabular',table)
 grid.innerHTML=(!rows.length?'<p>No matches. Try a shorter search or clear the filters.</p>':table?tableRows():rows.map((x,i)=>{
   const [tag,title,summary]=isSoft()?[x.form+' · '+x.license,x.name,x.claim]:mode==='papers'?[x.technique,x.paper,x.impact_and_limits]:['Pattern '+number(x.id),x.technique,x.claim]
   return '<button class="card" data-i="'+i+'"><span class="arrow">↗</span><span class="num">'+esc(tag)+'</span>'+(mode==='patterns'?art(x.id):'')+'<h3>'+esc(title)+'</h3><p>'+esc(summary)+'</p>'+(order==='featured'?'':'<div class="stamp">'+(isSoft()?(field==='updated'?'Updated · ':'First record · '):'Paper · ')+displayDate(date(x))+'</div>')+'</button>'
 }).join(''))
}
function years(){
 const y=$('[name=year]'),old=y.value
 const dates=(isSoft()?projects:patterns).map(x=>(order.startsWith('update')?x.updated:x.record).slice(0,4))
 y.innerHTML='<option value="">All years</option>'+[...new Set(dates)].sort().reverse().map(v=>'<option>'+v+'</option>').join('')
 if(dates.includes(old))y.value=old
}
function show(){
 const [tab,view,sort]=location.hash.slice(1).split('/')
 mode=['patterns','software','papers'].includes(tab)?tab:'patterns'
 table=view==='table'
 const allowed=['desc','asc','featured',...(isSoft()?['update-desc','update-asc']:[])]
 order=allowed.includes(sort)?sort:'desc'
 if(previous!==mode){
   search.value='';search.placeholder='Search '+mode
   $('#filters').innerHTML='<select name="year" aria-label="Year"></select>'+(isSoft()?['form','license'].map((key,i)=>'<select aria-label="'+key+'" name="'+key+'"><option value="">All '+(i?'licenses':'categories')+'</option>'+[...new Set(projects.map(x=>x[key]))].sort().map(s=>'<option>'+esc(s)+'</option>').join('')+'</select>').join('')+'<select name="shortlist" aria-label="Selection"><option value="">All software</option><option value="yes">Shortlist (20)</option></select>':'')
 }
 previous=mode
 const suffix=table?'/table':''
 document.querySelectorAll('.tabs a').forEach(a=>{
   const t=a.hash.slice(1).split('/')[0]
   a.classList.toggle('active',t===mode)
   a.setAttribute("href","#"+t+suffix)
 })
 $('#sort').innerHTML=allowed.map(v=>'<option value="'+v+'">'+({'asc':isSoft()?'Oldest first record':'Oldest paper first','desc':isSoft()?'Newest first record':'Newest paper first','featured':'Guide order','update-asc':'Oldest update','update-desc':'Newest update'})[v]+'</option>').join('')
 $('#sort').value=order
 $('#cards').setAttribute('aria-pressed',!table)
 $('#table').setAttribute('aria-pressed',table)
 years()
 render()
 if(location.hash)$(tab==='workbench'?'#workbench':'#library').scrollIntoView()
}
function switchView(v,s){
 const next='#'+mode+'/'+v+'/'+s
 if(location.hash!==next)location.hash=next
}
$('#sort').onchange=e=>switchView(table?'table':'cards',e.target.value)
$('#table').onclick=()=>switchView('table',order)
$('#cards').onclick=()=>switchView('cards',order)
grid.onclick=e=>{const b=e.target.closest('button');if(b)detail(rows[b.dataset.i])}
$('.close').onclick=()=>modal.close()
modal.onclick=e=>{if(e.target===modal)modal.close()}
search.oninput=render;$('#filters').onchange=render
$('#export').onclick=()=>{
 const fields=isSoft()?['name','owner','record','updated','stack','license','claim','result','impact','github','artifact_link','update_link','guide']:['technique','record','paper','claim','result','impact','experiment','url','github','example','trace']
 const quote=value=>{
   let text=String(value??'')
   if(/^[\s]*[=+@-]/.test(text))text="'"+text
   return '"'+text.replaceAll('"','""')+'"'
 }
 const csv=[fields.join(','),...rows.map(x=>fields.map(k=>quote(x[k])).join(','))].join('\r\n')
 const a=document.createElement('a')
 a.href=URL.createObjectURL(new Blob(['\uFEFF',csv],{type:'text/csv;charset=utf-8'}))
 a.download='atlas-'+mode+'.csv'
 a.click()
 setTimeout(()=>URL.revokeObjectURL(a.href),10000)
}
fetch('index.json?v=3.0.0').then(r=>r.json()).then(data=>{
 ;[patterns,projects]=data
 projects.sort((a,b)=>Number(!!b.shortlist)-Number(!!a.shortlist)||a.name.localeCompare(b.name))
 window.onhashchange=show
 document.querySelectorAll('a[href^="#"]').forEach(a=>a.onclick=()=>{if(location.hash===a.hash)show()})
 show()
}).catch(()=>grid.innerHTML='Could not load the data. '+link(repo,'Read on GitHub'))
