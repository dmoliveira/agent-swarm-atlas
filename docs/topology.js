'use strict'
const $ = id => document.getElementById(id)
const defaults = {policy:'ring-flood',scenario:'offline',trial:'ACB',rounds:'3',stale:'2'}
const titles = {star:'Star',tree:'Tree',ring:'Ring',mesh:'Mesh',board:'Board'}
const modes = {direct:'fixed',flood:'flood',open:'open',scoped:'scoped'}
const num = n => n.toLocaleString('en-US')
function title(key){
  const [graph,mode]=key.split('-')
  return titles[graph]+' · '+modes[mode]
}
function positions(graph,workers){
  if(graph==='tree') return {A:[190,34],B:[102,138],C:[278,138],D:[42,252],E:[142,252],F:[238,252],G:[338,252]}
  const nodes=graph==='star'?workers.slice(1):workers
  const xy={}
  if(graph==='star') xy.A=[190,151]
  if(graph==='board') xy.S=[190,151]
  Array.from(nodes).forEach((w,i)=>{
    const angle=2*Math.PI*i/nodes.length
    xy[w]=[190+150*Math.sin(angle),151-120*Math.cos(angle)]
  })
  return xy
}
function draw(spec,policy,trial,batches){
  const [src,dst,down]=trial, graph=policy.split('-')[0]
  const xy=positions(graph,spec.workers)
  const seen=new Set([src])
  const lines=[]
  function link(a,b,color,width,dash,tip){
    const [x,y]=xy[a], [u,v]=xy[b]
    const d=Math.hypot(u-x,v-y)
    const trim=tip?29/d:0
    lines.push('<line x1="'+x+'" y1="'+y+'" x2="'+(u+(x-u)*trim)+'" y2="'+(v+(y-v)*trim)+'" stroke="'+color+'" stroke-width="'+width+'" stroke-dasharray="'+dash+'" '+(tip?'marker-end="url(#'+tip+')"':'')+'/>')
  }
  for(const [a,b] of spec.graphs[graph]) link(a,b,'#526578',1.6,'none')
  for(const [a,b] of batches.flat()){
    if(b!==down) seen.add(b)
    link(a,b,b===down?'#ff977c':'#89dfbf',3.5,b===down?'6 5':'none',b===down?'miss':'hit')
  }
  for(const [w,[x,y]] of Object.entries(xy)){
    const color=w===down?'#ff977c':seen.has(w)?'#94e4c6':'#e6edf1'
    const ring=w===dst?'<circle r="24" fill="none" stroke="#ffbf85" stroke-width="3"/>':''
    lines.push('<g transform="translate('+x+' '+y+')">'+ring+'<circle r="18" fill="'+color+'"/><text fill="#102131">'+w+(w===down?'×':'')+'</text></g>')
  }
  const marker=(id,c)=>'<marker id="'+id+'" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path fill="'+c+'" d="M0 0L10 5L0 10Z"/></marker>'
  $('network').innerHTML='<defs>'+marker('miss','#ff977c')+marker('hit','#89dfbf')+'</defs>'+lines.join('')
  $('network').setAttribute('aria-label',title(policy)+' from '+src+' to '+dst+'. '+$('verdict').textContent+'. '+$('log').innerText)
}
function start(spec,{traces,summary}){
  const state={...defaults}
  const query=new URLSearchParams(location.search)
  for(const key of Object.keys(state)) if(query.has(key)) state[key]=query.get(key)
  if(!spec.policies.includes(state.policy)) state.policy=defaults.policy
  if(!Object.hasOwn(spec.cases,state.scenario)) state.scenario=defaults.scenario
  if(!spec.deadlines.map(String).includes(state.rounds)) state.rounds='3'
  if(!spec.stale.map(String).includes(state.stale)) state.stale='2'
  function set(changes){
    Object.assign(state,changes)
    const service=state.scenario==='service'
    const choices=spec.policies.filter(k=>!service||k.startsWith('board'))
    if(!choices.includes(state.policy)) state.policy='board-scoped'
    const cases=spec.cases[state.scenario]
    if(!cases.includes(state.trial)) state.trial=cases.find(c=>c.slice(0,2)===state.trial.slice(0,2))||cases[0]
    const {trial,scenario,policy,rounds,stale}=state
    if($('trial').dataset.scenario!==scenario){
      $('policy').replaceChildren(...choices.map(k=>new Option(title(k),k)))
      $('trial').replaceChildren(...cases.map(k=>new Option(k[0]+' → '+k[1]+(k[2]==='-'?'':' · '+k[2]+' offline'),k)))
      $('trial').dataset.scenario=scenario
    }
    for(const k of Object.keys(state)) $(k).value=state[k]
    const search='?'+new URLSearchParams(state)
    history.replaceState(null,'',search+location.hash)
    $('share').href=search+'#lab'
    const [src,dst,down]=trial
    const path=traces[policy][trial], batches=path.slice(0,+rounds)
    const arrived=batches.flat().some(edge=>edge[1]===dst)
    $('back').disabled=+rounds===1
    $('next').disabled=+rounds===6
    $('tick').value=rounds+(rounds==='1'?' round':' rounds')
    $('route').textContent=title(policy)+' / '+src+' → '+dst
    $('verdict').textContent=arrived?'Delivered in round '+batches.length:path.length>+rounds?'Still in transit':'No path left'
    $('log').replaceChildren()
    for(const [i,batch] of batches.entries()){
      const line=document.createElement('div')
      const stamp=document.createElement('b')
      stamp.textContent='R'+(i+1)
      line.append(stamp,batch.map(([a,b])=>a+' → '+b+(b===down?' ×':'')).join('   ·   '))
      $('log').append(line)
    }
    draw(spec,policy,trial,batches)
    const overwrite=arrived&&batches.length<=+stale&&+stale<=+rounds
    $('hint').textContent=batches.flat().length+' transmissions. '+(!arrived?'The reader has no current copy by the deadline.':overwrite?'The cache overwrites revision 2 after round '+stale+' unless the reader checks versions.':'Both memory rules retain revision 2 at the deadline.')
    const series=summary.filter(r=>r.scenario===scenario)
    const rows=series.filter(r=>r.rounds===+rounds)
    const selected=rows.find(r=>r.policy===policy)
    $('scope').textContent=cases.length+' cases · '+$('scenario').selectedOptions[0].text+' · '+$('tick').value
    const body=$('scores').tBodies[0]
    body.replaceChildren()
    for(const r of rows){
      const tr=body.insertRow()
      if(r.policy===policy) tr.className='selected'
      const button=document.createElement('button')
      button.textContent=title(r.policy)
      button.setAttribute('aria-pressed',String(r.policy===policy))
      button.onclick=()=>{set({policy:r.policy});$('policy').focus({preventScroll:true});$('lab').scrollIntoView()}
      tr.insertCell().append(button)
      for(const v of [r.delivered+' / '+r.cases,num(r.messages),num(r.exposure),'+'+r.gains+' / −'+r.losses,r.extra_round_trials]) tr.insertCell().textContent=v
    }
    $('curves').replaceChildren()
    const seriesKeys=service?choices:new Set([policy,'ring-flood','ring-direct','star-flood'])
    for(const k of seriesKeys){
      const card=document.createElement('div')
      card.className='tile'
      const name=document.createElement('h3')
      name.textContent=title(k)
      const strip=document.createElement('div')
      strip.className='roundstrip'
      for(const r of series.filter(v=>v.policy===k)){
        const b=document.createElement('button')
        b.innerHTML=r.delivered+'<span style="height:'+Math.max(1,r.delivered/r.cases*62)+'px"></span>R'+r.rounds
        b.setAttribute('aria-pressed',String(r.rounds===+rounds))
        b.setAttribute('aria-label',title(k)+' at round '+r.rounds+', '+r.delivered+' delivered')
        b.onclick=()=>{set({rounds:String(r.rounds),policy:k});document.querySelector('#curves button[aria-pressed=true]').focus({preventScroll:true})}
        strip.append(b)
      }
      card.append(name,strip)
      $('curves').append(card)
    }
    const last=selected['last_'+stale], guard=selected['guard_'+stale]
    $('retention').innerHTML='<h3>'+title(policy)+' · '+cases.length+' cases</h3><div class="stats"><div><strong>'+selected.delivered+'</strong>Delivered</div><div><strong>'+last+'</strong>Last arrival wins</div><div><strong>'+guard+'</strong>Version guard</div><div><strong>'+(guard-last)+'</strong>Overwrites prevented</div></div>'
    const note=document.createElement('p')
    note.textContent=+stale>+rounds?'The cache event falls after this deadline.':(cases.length-selected.delivered)+' missing updates remain missing under both rules. The cache event follows round '+stale+'.'
    $('retention').append(note)
  }
  for(const k of Object.keys(state)) $(k).onchange=()=>set({[k]:$(k).value})
  $('rounds').oninput=$('rounds').onchange
  $('next').onclick=()=>set({rounds:String(+state.rounds+1)})
  $('back').onclick=()=>set({rounds:String(+state.rounds-1)})
  $('reset').onclick=()=>set(defaults)
  const examples={detour:{rounds:'5'},fixed:{rounds:'5',policy:'ring-direct'},overwrite:{policy:'board-scoped'}}
  for(const b of document.querySelectorAll('[data-example]')) b.onclick=()=>{set({...defaults,...examples[b.dataset.example]});$('stage').scrollIntoView()}
  set({})
}
Promise.all(['protocol','traces'].map(async name=>{
  const response=await fetch('topology/'+name+'.json?v=3.4.0')
  if(!response.ok) throw Error(name)
  return response.json()
})).then(data=>start(...data)).catch(error=>{
  $('verdict').textContent='Simulation unavailable. Reload or use the CSV below.'
  console.error(error)
})
