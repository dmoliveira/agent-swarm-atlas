const $=s=>document.querySelector(s)
const escapeText=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
let entries=[]
const type=r=>r.scores?'Comparison':r.version?'Observation':'Foundation'
const fmt=n=>Number(n.toFixed(2)).toString()
const value=(n,r)=>fmt(n)+(r.unit==='pp'?'%':'')
function change(n,r){
  return (n<0?'−':n>0?'+':'')+fmt(Math.abs(n))+' '+r.unit
}
function current(){return entries.find(r=>r.id===Number($('#study').value))}
function draw(){
 updateReturn()
 const r=current(),base=Number($('#baseline').value)
 const focus=Number($('#candidate').value)
 const [name,score]=r.scores[focus], [ref,start]=r.scores[base]
 $('#plot').innerHTML=r.scores.map(([method,n],i)=>
   '<div class="barrow '+(i===focus?'target':i===base?'reference':'')+'"><span>'+escapeText(method)+'</span><div class="track"><div style="width:'+n+'%"></div></div><b>'+value(n,r)+'</b><small>'+(i===base?'Baseline':change(n-start,r))+'</small></div>').join('')
 $('#delta').textContent=change(score-start,r)
 $('#pair').textContent=name+' vs '+ref
 const url=viewAddress('study-'+pairKey()).href
 $('#save').href='data:application/json;charset=utf-8,'+encodeURIComponent(JSON.stringify({...r,baseline:r.scores[base],candidate:r.scores[focus],difference:Number((score-start).toFixed(3)),link:url},null,2))
 $('#plot').querySelectorAll('.barrow').forEach((row,i)=>row.classList.toggle('loss',r.scores[i][1]<start))
 $('#meaning').textContent=r.impact
 $('#limit').textContent=r.limit
 const details=r.annotations||{}
 const context=[details[name],details[ref]].filter(Boolean).join(' · ')
 $('#context').textContent=context||'No per-method uncertainty or cost transcribed for this pair.'
 if(r.id===14&&[base,focus].sort().join(',')==='0,3')$('#context').textContent='APT minus BoN-MAV · 95% paired bootstrap interval +1.33 to +10.67 pp (Table 5).'
}
function choose(id,b=0,c){
 $('#study').value=id
 const r=current()
 $('#task').textContent=r.task
 $('#metric').textContent=r.metric+' · Higher is better'
 $('#baseline').replaceChildren(...r.scores.map(([s],i)=>new Option(s,i)))
 $('#source').href=r.source
 $('#source').textContent=r.location+' · Source paper ↗'
 $('#candidate').replaceChildren(...r.scores.map(([s],i)=>new Option(s,i)))
 $('#baseline').selectedIndex=r.scores[b]?Number(b):0
 $('#candidate').selectedIndex=r.scores[c]?Number(c):r.focus
 draw()
}
function evidence(r){
 if(!r.scores)return escapeText(r.observation)
 const [a,x]=r.scores[0],[b,y]=r.scores[r.focus]
 return '<strong>'+change(y-x,r)+'</strong><br>'+escapeText(a)+' '+value(x,r)+' → '+escapeText(b)+' '+value(y,r)+'<br><button data-id="'+r.id+'">Compare methods ↑</button>'
}
function render(){
 const group=$('#group').value,kind=$('#kind').value,order=$('#order').value
 const rows=entries.filter(r=>(!group||group===r.group)&&(!kind||kind===type(r)))
 rows.sort((a,b)=>(order==='group'?a.group.localeCompare(b.group):0)||a.date.localeCompare(b.date)*(order==='asc'?1:-1))
 $('#count').textContent=rows.length+' of '+entries.length
 $('#empty').hidden=!!rows.length
 $('#findings tbody').innerHTML=rows.map(r=>`<tr id="result-${r.id}">
 <td><small>${r.date} · ${r.group}</small><h3>${escapeText(r.name)}</h3><span class="kind">${type(r)}</span></td>
 <td><b>${escapeText(r.task)}</b><br>${escapeText(r.metric)}<br><a href="${escapeText(r.source)}">${escapeText(r.location)} ↗</a></td>
 <td>${evidence(r)}</td>
 <td>${escapeText(r.impact)}<details><summary>Limits &amp; next test</summary><p>${escapeText(r.limit)}</p><p>${escapeText(r.experiment)}</p><a href="https://github.com/dmoliveira/agent-swarm-atlas/blob/main/${escapeText(r.demo)}">Python demo ↗</a></details></td></tr>`).join('')
 updateReturn()
}
function updateReturn(){
 const back=$('#backToRow')
 const inTable=document.getElementById('result-'+current().id)
 back.href=inTable?'#result-'+current().id:'#findings'
 back.textContent=inTable?'View technique ↓':'All results ↓'
}
function pairKey(){
 return [current().id,$('#baseline').value,$('#candidate').value].join('/')
}
const findingFilters=[['outcome','group'],['evidence','kind'],['sort','order']]
function viewAddress(hash){
 const url=new URL(location.href)
 url.hash=hash
 url.searchParams.set('pair',pairKey())
 for(const [key,id] of findingFilters){
   const input=$('#'+id)
   if(input.selectedIndex<=0)url.searchParams.delete(key)
   else url.searchParams.set(key,input.value)
 }
 return url
}
function remember(hash='study-'+pairKey()){
 history.replaceState(null,'',viewAddress(hash))
 $('#sharePapers').href=viewAddress('research').href
}
function restore(){
 const params=new URLSearchParams(location.search)
 for(const [key,id] of findingFilters){
   const input=$('#'+id)
   input.value=[...input.options].some(o=>o.value===params.get(key))?params.get(key):input.options[0].value
 }
 const key=location.hash.startsWith('#study-')?location.hash.slice(7):params.get('pair')
 const [id,b,c]=(key||'').split('/').map(Number)
 choose(entries.some(r=>r.id===id&&r.scores)?id:$('#study').options[0].value,b,c)
 render()
 if(location.hash.startsWith('#study-'))remember()
 if(/^#result-\d+$/.test(location.hash)){
   const target=document.getElementById(location.hash.slice(1))
   target?.classList.add('selected')
   target?.scrollIntoView()
 }
}
function trackSection(){
 const links=[...document.querySelectorAll('.result-jumps a')]
 const active=links.filter(a=>document.querySelector(a.hash).getBoundingClientRect().top<=175).pop()||links[0]
 for(const a of links){
   if(a===active)a.setAttribute('aria-current','location')
   else a.removeAttribute('aria-current')
 }
}
function activate(id,c){
 choose(id,0,c)
 remember()
}
async function start(){
 const resp=await fetch('results.json')
 if(!resp.ok)throw Error('Data unavailable')
 entries=await resp.json()
 paperFilters().catch(()=>{$('#paperTools').hidden=true})
 const comparisons=entries.filter(r=>r.scores).sort((a,b)=>b.date.localeCompare(a.date))
 for(const r of comparisons)$('#study').add(new Option(r.name,r.id))
 for(const name of [...new Set(entries.map(r=>r.group))].sort())$('#group').add(new Option(name,name))
 const tableHead=$('#findings thead')
 const measureHead=()=>$('#findings').style.setProperty('--headroom',tableHead.offsetHeight+'px')
 measureHead()
 if(window.ResizeObserver)new ResizeObserver(measureHead).observe(tableHead)
 restore()
 if(location.hash.startsWith('#study-'))$('.lab').scrollIntoView()
 else if(['#findings','#losses','#comparison'].includes(location.hash))$(location.hash).scrollIntoView()
 window.addEventListener('popstate',()=>{restore();trackSection()})
 window.addEventListener('scroll',trackSection,{passive:true})
 trackSection()
 $('#copyPair').onclick=async()=>{
   const url=viewAddress('study-'+pairKey()).href
   try{
     await navigator.clipboard.writeText(url)
     $('#copyPair').textContent='Copied'
     setTimeout(()=>$('#copyPair').textContent='Copy link',1800)
   }catch{
     window.prompt('Copy the comparison link',url)
   }
 }
 $('#study').onchange=e=>activate(e.target.value)
 $('#baseline').onchange=$('#candidate').onchange=()=>{draw();remember()}
 $('#swap').onclick=()=>{
   const i=$('#baseline').selectedIndex
   $('#baseline').selectedIndex=$('#candidate').selectedIndex
   $('#candidate').selectedIndex=i
   draw();remember()
 }
 for(const r of comparisons){
   const low=r.scores.reduce((j,x,i)=>x[1]<r.scores[j][1]?i:j,0)
   if(!low)continue
   const btn=document.createElement('button')
   btn.textContent=r.name+' · '+change(r.scores[low][1]-r.scores[0][1],r)
   btn.onclick=()=>{activate(r.id,low);$('.lab').scrollIntoView()}
   $('#losslist').append(btn)
 }
 $('.filters').onchange=()=>{render();remember('findings')}
 $('#empty button').onclick=()=>{$('#group').value=$('#kind').value='';render();remember('findings')}
 $('#findings tbody').onclick=e=>{
  const b=e.target.closest('button[data-id]')
  if(!b)return
  remember('result-'+b.dataset.id)
  choose(b.dataset.id)
  history.pushState(null,'',viewAddress('study-'+pairKey()))
  $('#sharePapers').href=viewAddress('research').href
  $('#study').focus({preventScroll:true})
  $('.lab').scrollIntoView()
 }

}
start().catch(()=>$('.lab').innerHTML='<p>Unable to load the studies. <a href="results.csv">Download the data</a></p>')

// The server-rendered reading list stays available if the topic index is offline.
async function paperFilters(){
 const response=await fetch('research.json?v=4.15.0')
 if(!response.ok)return
 const papers=await response.json()
 const byUrl=new Map(papers.map(p=>[p.url,p]))
 const matches=[...document.querySelectorAll('#research details')].map(item=>{
   const paper=byUrl.get(item.querySelector('a').href)
   const lab=paper.lab?paper.lab.split('.')[0]:'none'
   const topics=paper.topics.map(i=>entries.find(e=>e.id===i).name)
   const date=paper.submitted||paper.date
   const terms=[paper.title,paper.authors,paper.trial,paper.finding,date,paper.url,paper.code,paper.limit,...topics].join(' ').toLowerCase()
   return {item,paper,terms,lab,topics,date}
 })
 const topic=$('#paperTopic'),lab=$('#paperLab'),q=$('#paperQuery')
 for(const entry of [...entries].sort((a,b)=>a.name.localeCompare(b.name)))topic.add(new Option(entry.name,entry.id))
 const params=new URLSearchParams(location.search)
 for(const [k,input] of [['topic',topic],['lab',lab]]){
   if([...input.options].some(o=>o.value===params.get(k)))input.value=params.get(k)
 }
 q.value=params.get('q')||''
 let table=params.get('view')==='table'
 let visible=[]
 function cells({item,paper,topics,date}){
   const links=Array.from(item.querySelectorAll('a'),a=>a.outerHTML).join(' · ')
   const info='<small>'+date+'</small><h3>'+escapeText(paper.title)+'</h3>'+escapeText(paper.authors)+'<br>'+links
   const techniques=topics.map((v,i)=>'<a href="#result-'+paper.topics[i]+'">'+escapeText(v)+'</a>').join(' · ')
   return '<tr><td>'+info+'</td><td>'+escapeText(paper.finding)+(paper.limit?'<p><b>Limit</b> · '+escapeText(paper.limit)+'</p>':'')+'</td><td>'+escapeText(paper.trial)+'</td><td>'+techniques+'</td></tr>'
 }
 function filter(update){
   const tokens=q.value.trim().toLowerCase().split(/\s+/)
   visible=[]
   for(const m of matches){
     const hit=(!topic.value||m.paper.topics.includes(+topic.value))&&(!lab.value||lab.value===m.lab)&&tokens.every(s=>m.terms.includes(s))
     m.item.hidden=table||!hit
     if(hit)visible.push(m)
   }
   const count=visible.length
   if(count===1&&!table)visible[0].item.open=true
   $('#studyTable tbody').innerHTML=table?visible.map(cells).join(''):''
   $('#studyTable').hidden=!count||!table
   $('#research').classList.toggle('tabular',table)
   $('#tableMode').setAttribute('aria-pressed',String(table))
   $('#tableMode').textContent=table?'List view':'Table view'
   $('#paperExport').disabled=!count
   $('#paperCount').textContent=count?count+' of '+papers.length+' studies':'No matches. Try fewer filters.'
   const url=viewAddress('research')
   for(const [k,v] of [['q',q.value.trim()],['lab',lab.value],['topic',topic.value],['view',table?'table':'']]){
     if(v)url.searchParams.set(k,v)
     else url.searchParams.delete(k)
   }
   url.hash='research'
   $('#sharePapers').href=url.href
   if(update)history.replaceState(null,'',url)
 }
 $('#studyTable').onclick=e=>{
   const jump=e.target.closest('a[href^="#result-"]')
   if(jump&&!document.getElementById(jump.hash.slice(1))){
     $('#group').value=$('#kind').value=''
     render()
     remember('research')
   }
 }
 $('#paperExport').onclick=()=>{
   const rows=[['First date','Study','Authors (abbreviated)','Reported finding','Follow-up','Techniques','Paper','Code','Atlas page','Demo','Dataset','Interpretation limit']]
   for(const {paper:p,topics,date} of visible){
     rows.push([date,p.title,p.authors,p.finding,p.trial,topics.join(' | '),p.url,p.code||'',p.lab?new URL(p.lab,location.href).href:'',p.demo||'',p.dataset||'',p.limit||''])
   }
   const csv=rows.map(row=>row.map(v=>'"'+v.replaceAll('"','""')+'"').join(',')).join('\r\n')+'\r\n'
   const a=document.createElement('a')
   const url=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}))
   a.href=url
   a.download='atlas-'+visible.length+'-studies.csv'
   a.click()
   setTimeout(()=>URL.revokeObjectURL(url),1000)
 }
 q.oninput=topic.onchange=lab.onchange=()=>filter(true)
 $('#tableMode').onclick=()=>{table=!table;filter(true)}
 $('#clearPapers').onclick=()=>{topic.value=lab.value=q.value='';filter(true);q.focus({preventScroll:true})}
 $('#paperTools').hidden=false
 filter(false)
 if(location.hash==='#research')$('#research').scrollIntoView()
}
