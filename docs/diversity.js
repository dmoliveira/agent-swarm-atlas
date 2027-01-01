'use strict'
const $=id=>document.getElementById(id)
const teams={plain:'Identical prompts',roles:'Roles',methods:'Methods',both:'Roles + methods',mixed:'Mixed replay',solo15:'Solo 1.5B',solo3:'Solo 3B'}
const esc=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
const key=r=>r.task+'-'+r.repeat
const count=n=>n.toLocaleString('en-US')
const read=async name=>{
 const r=await fetch(name)
 if(!r.ok)throw Error(name)
 const s=await r.text()
 return name.endsWith('.jsonl')?s.trim().split('\n').map(line=>JSON.parse(line)):JSON.parse(s)
}
async function start(){
 const [{table,cases},spec,tasks,batches,large]=await Promise.all([
  'diversity/analysis.json','diversity/protocol.json','experiments/tasks.json','diversity/batches.jsonl','experiments/model3.jsonl'
 ].map(read))
 const rows=(arm,method='selected')=>table.find(r=>r.arm===arm&&r.method===method)
 const controls=[$('team'),$('task'),$('attempt')]
 const params=new URLSearchParams(location.search)
 const changed=[]
 function teamRow(arm){
  const r=rows(arm),v=rows(arm,'verified')
  const tr=document.createElement('tr')
  tr.innerHTML=`<td>${teams[arm]}</td><td>${r.passes} / 24</td><td>${v?v.passes+' / 24':'—'}</td><td>${r.available} / 24</td><td>${r.tickets}${v?' → '+v.tickets:''}</td><td>${v?'+'+v.fixed+' / −'+v.broke:'—'}</td><td>${count(r.tokens)}</td><td>${r.p50_ms===null?'—':Math.round(r.p50_ms)+' / '+Math.round(r.p95_ms)}</td>`
  $('teams').append(tr)
  if(!v)return
  for(const a of Object.values(cases[arm]))if(a.selected!==a.verified)changed.push([arm,a.task,String(a.repeat+1)])
  const btn=document.createElement('button')
  btn.className='pool'
  btn.dataset.arm=arm
  const pct=n=>100*n/r.attempts+'%'
  btn.innerHTML=`<span>${teams[arm]}</span><span class="track"><span style="width:${pct(r.available)}"></span><span style="width:${pct(r.passes)}"></span><span style="left:${pct(v.passes)}"></span></span><span>${r.passes} → ${v.passes} / 24</span>`
  btn.onclick=()=>{$('team').value=arm;draw();$('decision').scrollIntoView({block:'center'})}
  $('pools').append(btn)
 }
 for(const [arm,label] of Object.entries(teams)){
  teamRow(arm)
  $('team').add(new Option(label,arm))
 }
 for(const task of Object.keys(tasks))$('task').add(new Option(task,task))
 const headline=[['Plain vote',rows('plain')],['Roles + methods vote',rows('both')],['Same team verified',rows('both','verified')]]
 $('takeaway').innerHTML=headline.map(([title,r])=>`<div>${title}<strong>${r.passes} / 24</strong>${r.tickets} of 8 tickets solved</div>`).join('')
 const both=rows('both','verified')
 $('caption').textContent='For roles + methods, verification recovered '+both.fixed+' passes and lost '+both.broke+'. On '+(24-both.available)+' attempts no worker passed all twelve checks.'
 const choice=changed.find(([arm,t,i])=>{
  const r=cases[arm][t+'-'+(i-1)]
  return r.marks[r.selected]<12&&r.marks[r.verified]===12
 })||changed[0]
 if(choice)controls.forEach((c,i)=>c.value=choice[i])
 for(const c of controls){
  if([...c.options].some(o=>o.value===params.get(c.id)))c.value=params.get(c.id)
  c.onchange=draw
 }
 $('change').disabled=!changed.length
 $('change').onclick=()=>{
  const cursor=changed.findIndex(item=>item.every((v,i)=>v===controls[i].value))
  controls.forEach((c,i)=>c.value=changed[(cursor+1)%changed.length][i])
  draw()
 }
 function draw(){
  const [arm,task,attempt]=controls.map(c=>c.value)
  const id=task+'-'+(attempt-1)
  const r=cases[arm][id]
  const a=rows(arm),v=rows(arm,'verified')
  const extra=Object.entries(cases[arm]).filter(([k,x])=>x.marks[x.selected]===12||cases.solo15[k].marks[0]!==12).length
  $('paired').textContent=v?
   `Against plain voting, this vote gained ${a.gained} and lost ${a.lost} attempts. Verification gained ${v.gained} and lost ${v.lost} against the same baseline. Compared with solo 1.5B, the vote used three extra calls at equal or better correctness on ${extra}/24 attempts, including ties on failures.`:
   `Compared with plain voting, this reply gained ${a.gained} and lost ${a.lost} attempts.`
  $('heat').replaceChildren()
  for(const taskName of Object.keys(tasks)){
   const row=document.createElement('div')
   row.className='ticket-row'
   row.textContent=taskName
   for(let i=0;i<3;i++){
    const x=cases[arm][taskName+'-'+i]
    const before=x.marks[x.selected]===12,after=x.marks[x.verified]===12
    const b=document.createElement('button')
    b.textContent=before?(after?(v?'Held':'Pass'):'Lost'):(after?'Fixed':'Miss')
    b.className=before?(after?'both':'loss'):(after?'gain':'neither')
    b.setAttribute('aria-label',taskName+' attempt '+(i+1)+' '+b.textContent)
    b.setAttribute('aria-pressed',taskName===task&&i+1===Number(attempt))
    b.onclick=()=>{
     $('task').value=taskName
     $('attempt').value=i+1
     draw()
     $('heat').querySelector('[aria-pressed=true]').focus({preventScroll:true})
     $('decision').scrollIntoView({block:'center'})
    }
    row.append(b)
   }
   $('heat').append(row)
  }
  const src=arm==='mixed'||arm.startsWith('solo')?'plain':arm
  let trace=batches.find(b=>b.arm===src&&key(b)===id).trace.slice()
  if(arm==='mixed'||arm==='solo3')trace[0]=large.find(b=>key(b)===id).trace[0]
  if(arm.startsWith('solo'))trace=trace.slice(0,1)
  for(const b of document.querySelectorAll('.pool'))b.setAttribute('aria-pressed',b.dataset.arm===arm)
  $('issue').textContent=tasks[task].issue
  const selected=i=>'Worker '+(i+1)+' · '+(r.marks[i]===12?'pass':'miss')
  $('decision').textContent=trace.length===1?selected(0):'Vote → '+selected(r.selected)+'   /   Verify → '+selected(r.verified)+'   /   '+(r.available?'Pass available':'No passing reply')
  $('source').textContent=tasks[task].prompt+'\n\nReference\n'+tasks[task].reference
  $('workers').innerHTML=trace.map((t,i)=>{
   const model=(i===0&&['mixed','solo3'].includes(arm))?'3B':'1.5B'
   const role=['roles','both'].includes(arm)?'You are a '+spec.roles[i]+'. ':''
   const miss=r.misses[i]
   let details=''
   if(miss){
    const orders=spec.holdout[miss.index].map(([store,amount,status,day],idx)=>[idx+1,store,amount,status,'2026-01-'+String(day).padStart(2,'0')])
    const show=rows=>rows===null?'Invalid or outside evaluator limits':rows.map(r=>JSON.stringify(r)).join('\n')||'(empty)'
    details='<details><summary>First miss · case '+(miss.index+1)+'</summary><pre>'+esc('Orders · id, store, amount, status, day\n'+show(orders)+'\n\nExpected\n'+show(miss.expected)+'\n\nReturned\n'+show(miss.actual))+'</pre></details>'
   }
   const method=['methods','both'].includes(arm)?spec.methods[i]:''
   return `<article class="tile"><small>Worker ${i+1} / ${model} · Seed ${t.seed}</small><h3>${r.marks[i]} / 12 checks</h3>
    <span class="check${+(r.marks[i]===12)}">${r.marks[i]===12?'Pass':'Miss'}</span>
    ${trace.length===1?'Solo':(r.selected===i?' · Vote':'')+(r.verified===i?' · Verify':'')}
    <p>${esc(role+method||'Original prompt')}</p>
    <p class="fine">${r.probes[i]} / 3 probe matches · ${t.input+t.output} tokens</p>
    <details><summary>Read reply</summary><pre>${esc(t.raw||'(empty)')}</pre></details>${details}</article>`
  }).join('')
  history.replaceState(null,'','?'+new URLSearchParams(controls.map(c=>[c.id,c.value]))+location.hash)
 }
 draw()
 if(location.hash==='#decision')$('decision').scrollIntoView({block:'center'})
}
start().catch(e=>{$('takeaway').textContent='Unable to read trial data. Reload to retry.';console.error(e)})
