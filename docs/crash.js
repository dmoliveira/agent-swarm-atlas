'use strict'
const $=s=>document.querySelector(s)
const rules={
 check:['Check then send','A worker sends if it saw no completion record. Several workers can all pass that check before the first one reports success.'],
 claim:['Claim once','A unique sender claim admits only one worker. A replacement skips an existing claim even if the original worker never finished.'],
 pending:['Pending','The first worker records a pending job. After a crash a replacement sends any pending job again, even if the receiver already wrote it.'],
 key:['Receiver key','All workers may send. A unique key in the receiver database lets only one write succeed. Other sends return its receipt.'],
 both:['Pending + key','The sender reserves pending work for one worker. A replacement retries unfinished jobs with the same receiver key.']
}
const cuts={
 clean:['No exit','All workers finish. Can they prevent duplicates without a failure?'],
 before:['Before send','The process exits after the sender decides who may send. The receiver has seen nothing.'],
 between:['After write','The receiver has committed. The process exits before the sender records success.'],
 after:['After confirmation','The sender has saved the completion record before the process exits.']
}
const query=new URLSearchParams(location.search)
const val=k=>$('#'+k).value
function select(id,items,def){
 const el=$('#'+id)
 el.replaceChildren(...items.map(([k,v])=>new Option(v,k)))
 el.value=items.some(([k])=>k===query.get(id))?query.get(id):def
}
const names=obj=>Object.entries(obj).map(([k,[name]])=>[k,name])
const count=(n,word)=>n+' '+word+(n===1?'':'s')
const sent=r=>r.workers.filter(w=>w.send).length
const attempts=r=>sent(r)+Number(['commit','reuse'].includes(r.recovery))
const writes=r=>r.final.rows.length
const done=r=>r.final.local==='done'
const success=r=>writes(r)===1&&done(r)
const outcome=r=>!writes(r)?'No write':writes(r)>1?'Duplicate':done(r)?'Confirmed once':'Unconfirmed'
const tone=r=>success(r)?'good':writes(r)>1?'duplicate':'uncertain'
const sum=(rows,fn)=>rows.reduce((n,r)=>n+Number(fn(r)),0)
const widths=['1','2','4','8'].map(x=>[x,x])
async function start(){
 const res=await fetch('crash/trials.json?v=4.3.0')
 if(!res.ok)throw Error('Capture unavailable')
 const rows=(await res.json()).records
 select('width',widths,'4')
 select('rep',['1','2','3','4','5'].map(k=>[k,'Run '+k]),'1')
 select('rule',names(rules),'pending')
 select('point',[['all','All exit points'],...names(cuts)],'all')
 select('size',[['all','All worker counts'],...widths],'all')
 let cut=Object.hasOwn(cuts,query.get('cut'))?query.get('cut'):'between'
 $('#cuts').innerHTML=names(cuts).map(([k,name])=>`<button data-cut="${k}">${name}</button>`).join('')
 function render(){
   const rule=val('rule'),width=+val('width'),rep=+val('rep'),size=val('size'),point=val('point')
   const path='?'+new URLSearchParams({rule,width,cut,rep,size,point})
   history.replaceState(null,'',path+location.hash)
   $('#share').href=path+'#replay'
   $('#tableLink').href=path+'#results'
   const sample=k=>rows.find(x=>x.rule===k&&x.width===width&&x.cut===cut&&x.rep===rep)
   const r=sample(rule)
   $('#case').textContent='Ticket '+r.id+' · exit '+r.exit
   for(const b of document.querySelectorAll('[data-cut]'))b.setAttribute('aria-pressed',b.dataset.cut===cut)
   $('#reason').textContent=cuts[cut][1]
   $('#workers').innerHTML=r.workers.map((w,i)=>`<div class="${w.send||(!w.admitted?'skip':'wait')}"><small>Worker ${i+1}</small><strong>${w.send==='commit'?'Wrote row':w.send==='reuse'?'Reused':w.admitted?'Stopped':'Held back'}</strong></div>`).join('')
   $('#local').textContent={empty:'Empty',pending:'Pending',claimed:'Claimed',done:'Confirmed'}[r.before.local]
   $('#allowed').textContent=r.workers.filter(w=>w.admitted).length+' of '+width+' allowed to send'
   $('#remote').textContent=count(r.before.rows.length,'write')
   $('#attempts').textContent=count(sent(r),'initial send')
   $('#retry').textContent={skip:'Skipped',none:'No recovery',commit:'Wrote again',reuse:'Reused receipt'}[r.recovery]
   if(!r.before.rows.length&&r.recovery==='commit')$('#retry').textContent='First write'
   $('#why').textContent=r.recovery==='none'?'Normal completion':r.recovery==='skip'?r.before.local==='done'?'Already confirmed':'Claim still present':r.recovery==='reuse'?'Key matched':'New row saved'
   $('#verdict').className=tone(r)
   $('#verdict').textContent=outcome(r)+' · '+count(writes(r),'final write')+' · '+count(attempts(r),'send')+' · sender '+(done(r)?'confirmed':'unconfirmed')
   $('#policy').textContent=rules[rule][1]
   $('#lanes').innerHTML=names(rules).map(([k,name])=>{
     const x=sample(k)
     return `<button data-rule="${k}" aria-pressed="${k===rule}"><b>${name}</b><span class="strip ${tone(x)}">${'<span></span>'.repeat(attempts(x))}</span><span>${count(attempts(x),'send')} · ${count(writes(x),'write')}</span><strong>${outcome(x)}</strong></button>`
   }).join('')
   const pool=rows.filter(x=>(size==='all'||+size===x.width)&&(point==='all'||x.cut===point))
   const stats=k=>pool.filter(x=>x.rule===k)
   $('#scores tbody').innerHTML=names(rules).map(([k,name])=>{
      const a=stats(k)
      return `<tr><td>${name}</td><td>${sum(a,success)} / ${a.length}</td>${[x=>!writes(x),x=>writes(x)>1,x=>Math.max(0,writes(x)-1),x=>!done(x),attempts].map(f=>'<td>'+sum(a,f)+'</td>').join('')}</tr>`
   }).join('')
   const a=sum(stats('key'),attempts),b=sum(stats('both'),attempts)
   $('#delta').textContent=`Both keyed policies confirmed one write on all ${stats('both').length} tickets per policy. Adding a pending record saved ${a-b} of ${a} sends (${(100*(a-b)/a).toFixed(1)}%).`
 }
 for(const id of ['rule','rep','width','point','size'])$('#'+id).onchange=render
 $('#cuts').onclick=e=>{if(e.target.dataset.cut){cut=e.target.dataset.cut;render()}}
 $('#lanes').onclick=e=>{
   const b=e.target.closest('button')
   if(!b)return
   $('#rule').value=b.dataset.rule
   render()
   $('#rule').focus({preventScroll:true})
   $('#replay').scrollIntoView()
 }
 render()
 $('#notice').hidden=true
 $('#experiment').hidden=false
 document.getElementById(location.hash.slice(1))?.scrollIntoView()
}
start().catch(e=>{console.error(e);$('#notice').innerHTML='Could not load the capture. <a href="crash/scores.csv">Download the results ↓</a>'})
