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
 const r=current(),base=Number($('#baseline').value)
 const focus=Number($('#candidate').value)
 const [name,score]=r.scores[focus], [ref,start]=r.scores[base]
 $('#plot').innerHTML=r.scores.map(([method,n],i)=>
   '<div class="barrow '+(i===focus?'target':i===base?'reference':'')+'"><span>'+escapeText(method)+'</span><div class="track"><div style="width:'+n+'%"></div></div><b>'+value(n,r)+'</b><small>'+(i===base?'Baseline':change(n-start,r))+'</small></div>').join('')
 $('#delta').textContent=change(score-start,r)
 $('#pair').textContent=name+' vs '+ref
 const url='#study-'+r.id+'/'+base+'/'+focus
 $('#save').href='data:application/json;charset=utf-8,'+encodeURIComponent(JSON.stringify({...r,baseline:r.scores[base],candidate:r.scores[focus],difference:Number((score-start).toFixed(3)),link:location.href.split('#')[0]+url},null,2))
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
 $('tbody').innerHTML=rows.map(r=>`<tr id="result-${r.id}">
 <td><small>${r.date} · ${r.group}</small><h3>${escapeText(r.name)}</h3><span class="kind">${type(r)}</span></td>
 <td><b>${escapeText(r.task)}</b><br>${escapeText(r.metric)}<br><a href="${escapeText(r.source)}">${escapeText(r.location)} ↗</a></td>
 <td>${evidence(r)}</td>
 <td>${escapeText(r.impact)}<details><summary>Limits &amp; next test</summary><p>${escapeText(r.limit)}</p><p>${escapeText(r.experiment)}</p><a href="https://github.com/dmoliveira/agent-swarm-atlas/blob/main/${escapeText(r.demo)}">Python demo ↗</a></details></td></tr>`).join('')
}
function remember(){
 history.replaceState(null,'','#study-'+current().id+'/'+$('#baseline').value+'/'+$('#candidate').value)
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
 const [id,b,c]=location.hash.replace('#study-','').split('/').map(Number)
 choose(comparisons.some(r=>r.id===id)?id:comparisons[0].id,b,c)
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
 $('.filters').onchange=render
 $('#empty button').onclick=()=>{$('#group').value=$('#kind').value='';render()}
 $('tbody').onclick=e=>{
  const b=e.target.closest('button[data-id]')
  if(!b)return
  activate(b.dataset.id)
  $('#study').focus({preventScroll:true})
  $('.lab').scrollIntoView()
 }
 render()
 if(/^#result-\d+$/.test(location.hash)){const target=document.getElementById(location.hash.slice(1));target?.classList.add('selected');target?.scrollIntoView()}
}
start().catch(()=>$('.lab').innerHTML='<p>Unable to load the studies. <a href="results.csv">Download the data</a></p>')

// The server-rendered reading list stays available if the topic index is offline.
async function paperFilters(){
 const response=await fetch('research.json?v=3.7.0')
 if(!response.ok)return
 const papers=await response.json()
 const byUrl=new Map(papers.map(p=>[p.url,p]))
 const matches=[...document.querySelectorAll('#research details')].map(item=>{
   const paper=byUrl.get(item.querySelector('a').href)
   const lab=paper.lab?paper.lab.split('.')[0]:'none'
   const terms=[paper.title,paper.trial,paper.finding,paper.date,paper.url,...paper.topics.map(i=>entries.find(e=>e.id===i).name)].join(' ').toLowerCase()
   return {item,paper,terms,lab}
 })
 const topic=$('#paperTopic'),lab=$('#paperLab'),q=$('#paperQuery')
 for(const entry of [...entries].sort((a,b)=>a.name.localeCompare(b.name)))topic.add(new Option(entry.name,entry.id))
 const params=new URLSearchParams(location.search)
 for(const [k,input] of [['topic',topic],['lab',lab]]){
   if([...input.options].some(o=>o.value===params.get(k)))input.value=params.get(k)
 }
 q.value=params.get('q')||''
 function filter(update){
   const tokens=q.value.trim().toLowerCase().split(/\s+/)
   let count=0
   for(const m of matches){
     const visible=(!topic.value||m.paper.topics.includes(+topic.value))&&(!lab.value||lab.value===m.lab)&&tokens.every(s=>m.terms.includes(s))
     m.item.hidden=!visible
     count+=Number(visible)
   }
   if(count===1) matches.find(m=>!m.item.hidden).item.open=true
   $('#paperCount').textContent=count?count+' of '+papers.length+' studies':'No matches. Try fewer filters.'
   const url=new URL(location.href)
   for(const [k,v] of [['q',q.value.trim()],['lab',lab.value],['topic',topic.value]]){
     if(v)url.searchParams.set(k,v)
     else url.searchParams.delete(k)
   }
   url.hash='research'
   $('#sharePapers').href=url.href
   if(update) history.replaceState(null,'',url)
 }
 q.oninput=topic.onchange=lab.onchange=()=>filter(true)
 $('#clearPapers').onclick=()=>{topic.value=lab.value=q.value='';filter(true);q.focus({preventScroll:true})}
 $('#paperTools').hidden=false
 filter(false)
 if(location.hash==='#research')$('#research').scrollIntoView()
}
