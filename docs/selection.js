'use strict'
const $=s=>document.querySelector(s)
const esc=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
const controls=document.querySelectorAll('main select')
async function read(file){
 const response=await fetch('experiments/'+file)
 if(!response.ok)throw Error(file)
 return response.text()
}
async function start(){
 const [audit,raw,tasks]=await Promise.all([read('selection.json').then(JSON.parse),read('race.jsonl'),read('tasks.json').then(JSON.parse)])
 const inputs=raw.trim().split('\n').map(JSON.parse)
 const trials=audit.race.map((r,i)=>{
  const row=inputs[i]
  if(['task','arm','width','repeat'].some(k=>row[k]!==r[k]))throw Error('Mismatched records')
  return {...r,trace:row.trace}
 })
 for(const task of Object.keys(tasks))$('#task').add(new Option(task,task))
 $('#task').value='repeat sales'
 const params=new URLSearchParams(location.search)
 for(const el of controls){
  if([...el.options].some(o=>o.value===params.get(el.id)))el.value=params.get(el.id)
  el.onchange=draw
 }
 $('#split').onclick=()=>example(2,'repeat sales')
 $('#trap').onclick=()=>example(4,'latest receipt')
 function example(width,name){
  $('#width').value=width
  $('#task').value=name
  $('#attempt').value=3
  draw()
 }
 function draw(){
  const n=Number($('#protocol').value)
  const passed=checks=>checks.slice(0,n).every(Boolean)
  const available=r=>r.checks.some(passed)
  const picked=r=>passed(r.checks[r.selected])
  const sample=r=>passed(r.checks.find(c=>c[0])||r.checks[r.selected])
  const filtered=trials.filter(r=>r.arm===$('#arm').value)
  const agreement=$('#agreementRows')
  agreement.replaceChildren()
  const messages=[]
  for(const width of [2,4]){
   const pool=filtered.filter(r=>r.width===width)
   const same=pool.filter(r=>r.groups.every(g=>g>0&&g===r.groups[0]))
   const early=same.filter(r=>!r.checks[r.selected][0]).length
   const wins=same.filter(picked).length
   const later=same.length-early-wins
   const row=agreement.insertRow()
   for(const value of [width,same.length+' / '+pool.length,early,later,wins])row.insertCell().textContent=value
   messages.push('With '+width+' workers, '+later+' of '+(same.length-early)+' unanimous sample passes failed a later check.')
  }
  $('#agreementText').textContent=messages.join(' ')
  $('#summary').replaceChildren()
  $('#funnel').replaceChildren()
  for(const w of [1,2,4]){
   const list=filtered.filter(r=>r.width===w)
   const count=fn=>list.filter(fn).length
   const hits=count(picked),possible=count(available)
   const legend=[hits,possible-hits,list.length-possible]
   const line=document.createElement('div')
   line.className='vote-line'
   line.innerHTML=`<strong>${w}×</strong><div>${legend.map(v=>`<span style="width:${100*v/list.length}%"></span>`).join('')}</div><span>✓ ${hits} · ↺ ${possible-hits} · × ${list.length-possible}</span>`
   $('#funnel').append(line)
   const tr=document.createElement('tr')
   tr.innerHTML=`<td>${w}</td>`+[count(r=>passed(r.checks[0])),hits,count(sample),possible,count(r=>r.tied)].map(v=>`<td>${v} / ${list.length}</td>`).join('')
   $('#summary').append(tr)
  }
  const r=filtered.find(x=>x.task===$('#task').value&&x.width===Number($('#width').value)&&x.repeat===Number($('#attempt').value)-1)
  $('#reason').textContent=(picked(r)?'Selected a pass. ':available(r)?'Overlooked a pass. ':'No worker passed. ')+(r.tied?'The leading sample groups tied. ':'')+tasks[r.task].issue
  $('#candidates').innerHTML=r.trace.map((t,i)=>{
   const checks=r.checks[i],group=r.groups[i]
   const tag=!group?'Invalid sample':('Sample group '+String.fromCharCode(64+group))
   return `<article class="tile"><small>${tag} · Seed ${t.seed}</small><h3>Worker ${i+1}${i===r.selected?' · Selected':''}</h3>
   <b>${passed(checks)?'Pass':'Miss'} · ${checks.slice(0,n).filter(Boolean).length} / ${n}</b>
   <p>${checks.slice(0,n).map((v,k)=>`<span class="check${+v}">${k+1} ${v?'✓':'×'}</span>`).join(' ')}</p>
   <pre>${esc(t.sql||'(empty)')}</pre></article>`
  }).join('')
  $('#fixture').textContent='id, store_id, amount, status, day\n'+audit.case.map(row=>row.join(', ')).join('\n')+'\n\nExpected for '+r.task+'\n'+JSON.stringify(audit.expected[r.task])
  history.replaceState(null,'','?'+new URLSearchParams([...controls].map(s=>[s.id,s.value]))+location.hash)
 }
 draw()
}
start().catch(e=>{$('#funnel').textContent='Could not load worker checks. Reload to retry.';console.error(e)})
