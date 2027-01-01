'use strict'
const controls=[...document.querySelectorAll('main select')]
const params=new URLSearchParams(location.search)
const names={vote:'Sample vote',joint:'Two-input vote',sample:'Sample key',both:'Two keys'}
const finding=document.querySelector('#finding')
async function start(){
 const response=await fetch('experiments/verification.csv')
 if(!response.ok)throw Error('Missing replay')
 const [header,...lines]=(await response.text()).trim().split(/\r?\n/)
 const fields=header.split(',')
 const rows=lines.map(line=>{
   const values=line.split(',')
   return Object.fromEntries(fields.map((key,i)=>[key,values[i]]))
 })
 for(const el of controls){
   if([...el.options].some(o=>o.value===params.get(el.id)))el.value=params.get(el.id)
   el.onchange=()=>{
     for(const c of controls)params.set(c.id,c.value)
     history.replaceState(null,'','?'+params+location.hash)
     draw()
   }
 }
 function draw(){
   const selected=rows.filter(r=>controls.every(el=>r[el.id==='width'?'workers':el.id==='arm'?'runtime':el.id]===el.value))
   const scores=document.querySelector('#scores')
   scores.replaceChildren()
   for(const r of selected){
     const row=scores.insertRow()
     for(const value of [names[r.policy],r.passed+' / '+r.attempts,r.changed,r.rescued,r.lost,r.candidate_runs,r.keys])row.insertCell().textContent=value
   }
   const [vote,joint,key,both]=selected
   finding.textContent='The second input doubled voting work from '+vote.candidate_runs+' to '+joint.candidate_runs+' SQL runs per attempt. '+(joint.lost==='1'?'It lost one pass.':'It left the pass count unchanged.')+' With one answer key, '+key.passed+' of 24 passed. With two keys, '+both.passed+' passed.'
 }
 draw()
}
start().catch(()=>{finding.textContent='Unable to load the replay. Download the CSV below.'})
