'use strict'
const $=s=>document.querySelector(s)
const policies={
 stop:['Stop','Wait for an operator after the first error. No retry or lookup.'],
 resend:['Resend','Repeat the operation once without a key.'],
 lookup:['Look up','Read the ticket after an error. Resend without a key only if the record is missing.'],
 late:['Key on retry','Add a key only to the second send. The original write has no matching key.'],
 memory:['Memory key','Use the same key on both attempts. The worker remembers receipts in a volatile map.'],
 sqlite:['SQLite key','Store the key and effect in one row with a uniqueness constraint. Reuse the saved receipt on a repeat.'],
 first:['Read first','Use the SQLite key. After an error look up the record before deciding whether to resend.'],
 last:['Read last','Use the SQLite key. Resend after an error and look up the record only if both replies are missing.']
}
const scenarios={
 clean:['Clean','The write and its reply both arrive.'],
 before:['Refused','The first send fails before the worker runs.'],
 after:['Lost reply','The worker commits the first write. The client never receives that receipt.'],
 stale:['Stale read','The first write succeeds. Its reply is lost and an immediate lookup cannot see the new record.'],
 pending:['Delayed','The first operation stays in flight until the client finishes recovery. The ledger then settles.'],
 reset:['State loss','The first write succeeds. The worker forgets its in-memory keys and reopens SQLite. The reply is lost.'],
 twice:['Both lost','Neither send returns its receipt. A separate record lookup can still see a completed write.']
}
const events={
 send:'Send without a key',keyed:'Send with ticket key',commit:'Write committed',stored:'Reuse stored receipt',
 cached:'Reuse memory receipt',refused:'Rejected before work',queue:'First write delayed',settle:'First write resumes',
 reset:'Memory cleared · DB reopened',503:'HTTP 503 · outcome unknown',reply:'Receipt returned',hit:'Lookup · receipt found',miss:'Lookup · no record'
}
const query=new URLSearchParams(location.search)
const value=id=>$('#'+id).value
function options(id,items,current,fallback){
 const el=$('#'+id)
 el.replaceChildren(...items.map(([k,v])=>new Option(v,k)))
 el.value=items.some(([k])=>k===current)?current:fallback
}
const receipt=r=>r.reply==='ack '+r.id
const one=r=>r.rows.length===1&&r.rows[0][0]===r.id&&r.rows[0][1]==='ack '+r.id
const both=r=>receipt(r)&&one(r)
const reads=r=>r.events.filter(e=>e==='hit'||e==='miss').length
const turns=r=>r.sends.length+reads(r)
const total=(rows,f)=>rows.reduce((n,r)=>n+Number(f(r)),0)
const label=p=>policies[p][0]
const initial=['stop','resend','lookup','late','memory','sqlite']
const follow=['sqlite','first','last']
function ticket(r){
 const writes=r.rows.length
 return `<div class="stamp42"><strong>${writes} write${writes===1?'':'s'}</strong><span>${receipt(r)?'Receipt ✓':'No receipt'} · ${turns(r)} request${turns(r)===1?'':'s'}</span></div>
 <ol>${r.events.map(e=>`<li class="e${e}">${events[e]}</li>`).join('')}</ol>
 <div class="ledger ${writes>1?'dup':both(r)?'pass':'unknown'}">${writes>1?'Duplicate':!writes?'No effect':both(r)?'Confirmed once':'Unconfirmed'}<span>${writes? r.rows.map(([key])=>key).join(' + '):'Empty ledger'}</span></div>`
}
async function start(){
 const data={}
 await Promise.all(['trials','follow'].map(async key=>{
   const r=await fetch('receipts/'+key+'.json?v=4.2.0')
   if(!r.ok)throw Error(key)
   data[key]=(await r.json()).records
 }))
 $('#stage').value=query.get('stage')==='follow'?'follow':'trials'
 $('#metric').value=['receipt','one'].includes(query.get('metric'))?query.get('metric'):'both'
 options('fault',Object.entries(scenarios).map(([k,[v]])=>[k,v]),query.get('fault'),'after')
 options('rep',Array.from({length:6},(_,i)=>[String(i+1),'Run '+(i+1)]),query.get('rep'),'1')
 const later=()=>value('stage')==='follow'
 const choices=()=>later()?follow:initial
 function setPolicies(left,right){
   const menu=choices().map(k=>[k,label(k)])
   options('left',menu,left,later()?'first':'resend')
   options('right',menu,right,later()?'last':'sqlite')
 }
 setPolicies(query.get('left'),query.get('right'))
 function render(){
   const stage=value('stage'),fault=value('fault'),rep=+value('rep'),metric=value('metric')
   const keys=choices(),rows=data[stage],subset=k=>rows.filter(r=>r.policy===k)
   const sample=(k,c)=>rows.find(r=>r.policy===k&&r.case===c&&r.repeat===rep)
   const left=value('left'),right=value('right'),a=sample(left,fault),b=sample(right,fault)
   const path='?'+new URLSearchParams({stage,fault,rep,left,right,metric})
   history.replaceState(null,'',path+location.hash)
   $('#share').href=path+'#replay'
   $('#matrixLink').href=path+'#compare'
   $('#context').textContent=scenarios[fault][1]
   $('#a').innerHTML=ticket(a)
   $('#b').innerHTML=ticket(b)
   $('#difference').textContent=left===right?'Choose two different policies to compare.':receipt(a)===receipt(b)&&a.rows.length!==b.rows.length?'The clients see the same outcome. The ledger shows a different number of writes.':both(a)&&both(b)?'Both confirmed one write. '+label(left)+' used '+turns(a)+' request(s) and '+label(right)+' used '+turns(b)+'.':both(a)!==both(b)?'Only '+label(both(a)?left:right)+' confirmed a single write.':'Neither policy confirmed a single write.'
   const check={receipt,one,both}[metric]
   const cases=Object.keys(scenarios)
   $('#matrix42').innerHTML='<thead><tr><th>Policy</th>'+cases.map(c=>`<th>${scenarios[c][0]}</th>`).join('')+'</tr></thead><tbody>'+keys.map(k=>`<tr><td>${label(k)}</td>${cases.map(c=>{
     const r=sample(k,c),good=check(r)
     return `<td><button class="${good?'pass':'fail'}" data-policy="${k}" data-case="${c}" aria-pressed="${k===left&&fault===c}" aria-label="${label(k)}, ${scenarios[c][0]}, ${good?'pass':'fail'}, writes ${r.rows.length}">${good?'✓':'×'} · ${r.rows.length}</button></td>`
   }).join('')}</tr>`).join('')+'</tbody>'
   const ref=later()?'sqlite':'resend'
   $('#scope').textContent=(later()?'Exploratory follow-up · 126 trials':'Initial experiment · 252 trials')+' · Reference is '+label(ref)+'. Scores below always show all three tests.'
   $('#counts').innerHTML='<thead><tr>'+['Policy','Both','Receipt','One write','Duplicates','No effect','Sends','Lookups','Requests','Extra'].map(h=>'<th>'+h+'</th>').join('')+'</tr></thead><tbody>'+keys.map(k=>{
     const s=subset(k)
     const more=r=>{const matched=rows.find(t=>t.policy===ref&&t.id===r.id)
       return turns(r)>turns(matched)&&(both(r)||!both(matched))}
     return '<tr><td>'+label(k)+'</td>'+[both,receipt,one,r=>r.rows.length>1,r=>!r.rows.length,r=>r.sends.length,reads,turns,more].map(f=>'<td>'+total(s,f)+'</td>').join('')+'</tr>'
   }).join('')+'</tbody>'
   $('#rules').innerHTML=keys.map(k=>`<article class="tile"><small>${label(k)}</small><p>${policies[k][1]}</p></article>`).join('')
 }
 $('#stage').onchange=()=>{setPolicies();render()}
 for(const k of ['left','right','metric','fault','rep'])$('#'+k).onchange=render
 $('#matrix42').onclick=e=>{
   const btn=e.target.closest('button')
   if(!btn)return
   const selected=btn.dataset.policy
   if(selected===value('right'))$('#right').value=value('left')
   $('#left').value=selected
   $('#fault').value=btn.dataset.case
   render()
   $('#left').focus({preventScroll:true})
   $('#replay').scrollIntoView()
 }
 function weigh(){
   const weight=+value('weight')
   const cost=k=>total(data.follow.filter(r=>r.policy===k),r=>r.sends.length*weight+6*reads(r))/6
   const first=cost('first'),last=cost('last')
   $('#ratio').textContent=Number((weight/6).toFixed(3))+'×'
   $('#bars').innerHTML=[first,last].map((c,i)=>`<div>${i?'Read last':'Read first'}<span><span style="width:${c/Math.max(first,last)*100}%"></span></span>${c}</div>`).join('')
   $('#verdict').textContent=first===last?'Both cost '+first+' units.':(first<last?'Read first':'Read last')+' saves '+Math.abs(first-last)+' units over 42 tickets.'
 }
 $('#weight').oninput=weigh
 weigh()
 render()
 $('#notice').hidden=true
 $('#lab').hidden=false
 document.getElementById(location.hash.slice(1))?.scrollIntoView()
}
start().catch(e=>{console.error(e);$('#notice').innerHTML='Could not load the replay. <a href="receipts/scores.csv">Read the CSV ↓</a>'})
