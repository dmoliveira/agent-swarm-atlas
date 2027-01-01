'use strict'
const $=s=>document.querySelector(s)
const files=$('#trial').dataset.files.split(',')
const framework=files[0]==='race'
const labels={direct:'Python',langgraph:'LangGraph',workflows:'LlamaIndex Workflows'}
const pass=r=>r.outcome==='pass'
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
const label=r=>framework?labels[r.arm]:r.model
const tokens=group=>group.reduce((n,r)=>n+r.tokens,0)
const median=group=>{
 const xs=group.map(r=>r.seconds).sort((a,b)=>a-b)
 return ((xs[11]+xs[12])*500).toFixed(0)
}
function inspect(r){
 const chosen=r.trace[r.selected]
 const cases=['Sample','Nulls & ties','Refunds','Empty','Missing & zero','Late receipt']
 return `<article class="tile"><small>${r.tokens} tokens · ${Math.round(r.seconds*1000)} ms</small>
 <h3>${label(r)} · ${pass(r)?'Pass':'Miss'}</h3><pre>${esc(chosen.sql||'(empty)')}</pre>
 <p>${r.checks.map((ok,i)=>`<span class="check${+ok}">${ok?'✓':'×'} ${cases[i]}</span>`).join(' ')}</p>
 ${r.trace.map((t,i)=>`<details><summary>Worker ${i+1}${i===r.selected?' · selected':''}</summary><small>Seed ${t.seed} · ${t.ms} ms</small><pre>${esc(t.raw)}</pre></details>`).join('')}</article>`
}
async function init(){
 async function read(file){
  const r=await fetch('experiments/'+file)
  if(!r.ok)throw Error(file)
  return r.text()
 }
 const tasks=JSON.parse(await read('tasks.json'))
 const audit=JSON.parse(await read('selection.json'))
 const original=(await Promise.all(files.map(async f=>(await read(f+'.jsonl')).trim().split('\n').map((s,i)=>{
   const row=JSON.parse(s),extra=audit[f][i]
   if(row.task!==extra.task||row.repeat!==extra.repeat||row.width!==extra.width||row.arm!==extra.arm)throw Error('Mismatched audit')
   return {...row,extended:extra.checks[row.selected]}
 })))).flat()
 for(const task of Object.keys(tasks))$('#ticket').add(new Option(task,task))
 const arg=new URLSearchParams(location.search)
 const inputs=document.querySelectorAll('#trial select')
 function draw(){
  const extended=$('#protocol').value==='6'
  const runs=extended?original.map(r=>({...r,checks:r.extended,outcome:r.extended.every(Boolean)?'pass':'wrong'})):original
  $('#summaryCSV').href='experiments/'+(framework?'race':'models')+(extended?'-audit':'')+'.csv'
  const filtered=runs.filter(r=>!framework||r.width===Number($('#width').value))
  const left=filtered.filter(r=>framework?r.arm==='direct':r.model==='1.5B')
  const right=filtered.filter(r=>framework?r.arm===$('#engine').value:r.model==='3B')
  const match=(rs,t,i)=>rs.find(r=>r.task===t&&r.repeat===i)
  const side=(t,i)=>[match(left,t,i),match(right,t,i)]
  const name=$('#ticket').value,index=Number($('#attempt').value)-1
  const changes=left.map(r=>Number(pass(match(right,r.task,r.repeat)))-Number(pass(r)))
  $('#totals').innerHTML='<div class="stats">'+[left,right].map(rs=>`<div>${label(rs[0])}<strong>${rs.filter(pass).length} / 24</strong>${median(rs)} ms median<br>${new Set(rs.filter(pass).map(r=>r.task)).size} / 8 distinct tickets solved<br>${rs.filter(r=>r.checks[0]&&!pass(r)).length} passed the sample but missed an unseen case<br>${tokens(rs).toLocaleString()} tokens</div>`).join('')+`<div>Gained / lost<strong>+${changes.filter(x=>x>0).length} / −${changes.filter(x=>x<0).length}</strong>vs ${label(left[0])}</div></div>`
  if(framework){
   const sql=r=>r.trace[r.selected].sql
   const identical=left.filter(r=>sql(r)===sql(match(right,r.task,r.repeat))).length
   const note=document.createElement('p')
   note.textContent=identical+' of 24 selected queries match Python exactly. Changes in wall time also reflect local load and model scheduling.'
   $('#totals').append(note)
  }
  $('#heat').replaceChildren()
  for(const task of Object.keys(tasks)){
   const row=document.createElement('div')
   row.className='ticket-row'
   row.textContent=task
   for(let i=0;i<3;i++){
    const [a,b]=side(task,i).map(pass)
    const btn=document.createElement('button')
    btn.className=a===b?(a?'both':'neither'):(b?'gain':'loss')
    btn.textContent=a===b?(a?'Both ✓':'Both ×'):(b?'Gain':'Loss')
    btn.setAttribute('aria-label',task+' attempt '+(i+1)+' '+btn.textContent)
    btn.setAttribute('aria-pressed',task===name&&i===index)
    btn.onclick=()=>{$('#ticket').value=task;$('#attempt').value=i+1;draw();$('#heat').querySelector('[aria-pressed=true]').focus({preventScroll:true});$('#issue').scrollIntoView({block:'start'})}
    row.append(btn)
   }
   $('#heat').append(row)
  }
  $('#issue').textContent=name+' · attempt '+(index+1)
  $('#request').textContent=tasks[name].issue
  $('#problem').textContent=tasks[name].prompt+'\n\nReference\n'+tasks[name].reference
  $('#answers').innerHTML=side(name,index).map(inspect).join('')
  const params=new URLSearchParams(Array.from(inputs,s=>[s.id,s.value]))
  history.replaceState(null,'','?'+params)
 }
 for(const s of inputs){
  if(Array.from(s.options).some(o=>o.value===arg.get(s.id)))s.value=arg.get(s.id)
  s.onchange=draw
 }
 draw()
}
init().catch(e=>{$('#totals').textContent='Unable to read the trial records. Reload to retry.';console.error(e)})
