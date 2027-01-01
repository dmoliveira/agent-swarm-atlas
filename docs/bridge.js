'use strict'
const $=s=>document.querySelector(s)
const policies={always:'Always discover',reuse:'Reuse',four:'Every four',retry:'Refresh on rejection'}
const query=new URLSearchParams(location.search)
const escapeText=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const number=(k,lo,hi,d)=>{
 const n=Number(query.get(k))
 return query.has(k)&&Number.isInteger(n)&&n>=lo&&n<=hi?n:d
}
const read=async name=>{
 const r=await fetch(name+'.json?v=4.1.0')
 if(!r.ok)throw Error(name)
 return r.json()
}
const passes=r=>r.reply==='ack '+r.id && r.executed.length===1 && r.executed[0]===r.id
const outcome=r=>!passes(r)?'miss':r.events.includes('410')?'again':'ok'
const description=r=>({miss:'Missed',again:'Recovered',ok:'Delivered'})[outcome(r)]
const symbol=r=>({miss:'×',again:'↻',ok:'✓'})[outcome(r)]
async function start(){
 const [sample,summary,[,directory]]=await Promise.all(['bridge/requests','bridge/summary','index'].map(read))
 let ticket=number('ticket',1,12,6)
 const select=(id,options,value)=>{
   const el=$('#'+id)
   el.replaceChildren(...options.map(([key,label])=>new Option(label,key)))
   el.value=String(value)
 }
 select('move',Array.from({length:12},(_,i)=>[i,i?'After ticket '+i:'Never']),number('move',0,11,5))
 select('run',[1,2,3,4].map(i=>[i,'Run '+i]),number('run',1,4,1))
 select('rule',Object.entries(policies),Object.hasOwn(policies,query.get('rule'))?query.get('rule'):'retry')
 $('#group').value=query.get('group')==='fixed'?'fixed':'moving'
 const clients=directory.filter(p=>p.name.startsWith('A2A ')).sort((a,b)=>b.updated.localeCompare(a.updated))
 $('#clientList').innerHTML=clients.map(p=>`<article class="tile"><small>${escapeText(p.updated)} · ${escapeText(p.version)} · ${escapeText(p.license)}</small><h3>${escapeText(p.name)}</h3><p>${escapeText(p.how_to_use)}</p><a href="${escapeText(p.guide)}">Guide ↗</a> · <a href="./#software/table/desc?item=${encodeURIComponent(p.name)}">Profile →</a></article>`).join('')
 function display(){
   const move=+$('#move').value,run=+$('#run').value,rule=$('#rule').value,group=$('#group').value
   const url='?'+new URLSearchParams({move,rule,run,ticket,group})
   history.replaceState(null,'',url+location.hash)
   $('#share').href=url+'#replay'
   $('#tableLink').href=url+'#findings'
   const rows=sample.records.filter(r=>r.move===move && r.repeat===run)
   const series=k=>rows.filter(r=>r.policy===k)
   const trace=series(rule),r=trace[ticket-1]
   $('#caption').textContent=policies[rule]+' · '+trace.filter(passes).length+'/12 delivered'
   $('#path').textContent=move?'Endpoint A → B after '+move:'Endpoint A · fixed'
   $('#tickets').innerHTML=trace.map(a=>`<button data-ticket="${a.ticket}" class="${outcome(a)}" aria-label="Ticket ${a.ticket}, ${description(a)}${a.events.includes('card')?', read card':''}" aria-pressed="${ticket===a.ticket}"><small>${a.ticket}${a.events.includes('card')?' ●':''}</small>${symbol(a)}</button>`).join('')
   $('#status').textContent='Ticket '+ticket+' · '+description(r)
   $('#explain').textContent=(passes(r)?r.events.includes('410')?'One rejected send, a fresh card and a successful resend.':r.events.includes('card')?'The client checked the card before sending.':'The client reused the current address.':'The client sent to A after the agent moved to B. No worker ran.')+' '+r.executed.length+' execution'+(r.executed.length===1?'':'s')+' · '+r.ms.toFixed(2)+' ms.'
   const endpoint=move&&ticket>move?'B':'A'
   $('#events').innerHTML=r.events.map((e,i)=>`<div><span>0${i+1}</span> ${({card:'Read card → '+endpoint,'410':'Send to A → HTTP 410',a:'Send to A → receipt',b:'Send to B → receipt'})[e]}</div>`).join('')
   $('#lanes').innerHTML=Object.entries(policies).map(([key,name])=>{
     const batch=series(key)
     return `<button data-rule="${key}" aria-pressed="${key===rule}"><strong>${name}</strong><span class="sequence">${batch.map(a=>`<span class="${outcome(a)}">${symbol(a)}</span>`).join('')}</span><span>${batch.filter(passes).length}/12 · ${batch.reduce((n,a)=>n+a.events.length,0)} HTTP</span></button>`
   }).join('')
   const stats=summary.rows.filter(r=>r.group===group)
   $('#scores tbody').innerHTML=stats.map(a=>`<tr><td>${policies[a.policy]}</td><td>${a.received} / ${a.tickets}</td><td>${a.loss}</td><td>${a.discoveries}</td><td>${a.sends}</td><td>${a.http}</td><td>${a.extra_turns_equal_or_better}</td><td>${a.p50_ms.toFixed(2)}</td><td>${a.p95_ms.toFixed(2)}</td></tr>`).join('')
   const [baseline,,,retry]=stats
   $('#cost').textContent=`Refresh on rejection used ${baseline.http-retry.http} fewer HTTP requests (${(100*(1-retry.http/baseline.http)).toFixed(1)}% less) than Always discover. It needed ${retry.sends-baseline.sends} extra sends and delivered the same ${retry.received} receipts.`
 }
 for(const key of ['move','run','rule','group'])$('#'+key).onchange=()=>{
   if(key==='move')ticket=+$('#move').value+1
   display()
 }
 for(const [id,key] of [['tickets','ticket'],['lanes','rule']]){
   $('#'+id).onclick=e=>{
     const target=e.target.closest('button')
     if(!target)return
     const value=target.dataset[key]
     if(key==='ticket')ticket=+value
     else $('#rule').value=value
     display()
     $('#'+id+' [aria-pressed=true]').focus({preventScroll:true})
   }
 }
 $('#reset').onclick=()=>location.assign('bridge.html')
 display()
 $('#notice').hidden=true
 $('#replay').hidden=false
 document.getElementById(location.hash.slice(1))?.scrollIntoView()
}
start().catch(e=>{console.error(e);$('#notice').innerHTML='Could not load the recorded runs. <a href="bridge/summary.csv">View the results CSV ↓</a>'})
