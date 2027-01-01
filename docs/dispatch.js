'use strict'
const $=id=>document.getElementById(id)
const names={deadline:'Earliest due',shortest:'Shortest',slack:'Least slack',safe_due:'Reachable due',safe_size:'Reachable short',auto:'Automatic',age6:'Age 6',age12:'Age 12',age24:'Age 24',overdue:'Overdue lane'}
const rules={
  deadline:'Serve the earliest absolute deadline, even if the ticket will be late.',
  shortest:'Serve the ticket with the fewest bytes left, including its return hops.',
  slack:'Prioritize the least time left after subtracting all remaining hops. Negative values go first.',
  safe_due:'Put tickets that could still meet their deadline first. Sort each group by deadline.',
  safe_size:'Start with reachable deadlines, sorting those tickets by fewest remaining bytes. Sort the rest by deadline.',
  auto:'If work due by any reachable deadline exceeds the available bytes at the current rate, choose Reachable short. Otherwise choose Reachable due. Reconsider every round.',
  overdue:'Use Automatic, but every fourth round give the first hop to the longest waiting ticket already past its deadline, if any.'
}
for(const n of [6,12,24]) rules['age'+n]='Use Automatic, but give the first hop to the longest waiting ticket once it has waited '+n+' rounds since release or its last hop.'
const profiles={dip:'Middle dip',flat:'Steady',rising:'Rising',falling:'Falling',pulse:'Alternating'}
const modes={D:'deadline order',S:'shortest remaining',R:'no deadlines still reachable',L:'least slack','-':'idle'}
const defaults={arrival:'burst',capacity:'dip',policy:'age12',reference:'auto',batch:'1',cohort:'2',ticket:'BD',metric:'on_time',round:'45'}
const fmt=n=>n.toLocaleString('en-US')
const signed=n=>n===0?'0':(n>0?'+':'−')+fmt(Math.abs(n))
const pct=(n,d)=>100*n/d+'%'
const route=path=>path[0]+path.at(-1)
const option=(v,k)=>new Option(v,k)

function reconstruct(spec,log,arrival,batch){
  const jobs=spec.batches.slice(batch*3,batch*3+3).flatMap((group,k)=>group.map(j=>{
    const start=k*32+1+j.wave*spec.gaps[arrival][k],dist=j.path.length-1
    return {...j,start,dist,cohort:k+1,route:route(j.path),due:start+2*dist+(j.urgent?4:21),hops:[]}
  }))
  log.sent.forEach((ids,t)=>ids.forEach(i=>jobs[i].hops.push(t+1)))
  for(const j of jobs){
    j.end=j.hops.at(-1)
    j.pass=j.end<=j.due
    j.gap=Math.max(...j.hops.map((t,i)=>t-(j.hops[i-1]??j.start-1)-1))
  }
  const backlog=Array.from({length:Math.max(96,log.sent.length)},(_,i)=>jobs.filter(j=>j.start<=i+1&&j.end>i+1).length)
  return {jobs,backlog,...log}
}

function start(spec,data){
  const state={...defaults}
  const params=new URLSearchParams(location.search)
  for(const [k,name] of Object.entries(profiles)) $('capacity').add(option(name,k))
  for(const k of spec.policies){
    $('policy').add(option(names[k],k))
    $('reference').add(option(names[k],k))
    const item=document.createElement('p')
    item.innerHTML='<b>'+names[k]+'</b> · '+rules[k]
    $('rules').append(item)
  }
  for(const id of spec.batches[0].map(j=>route(j.path)).sort()) $('ticket').add(option(id[0]+' → '+id[1],id))
  for(let i=1;i<=12;i++)$('batch').add(option(i+' of 12',i))
  for(const k in defaults){
    if(k==='round')continue
    const control=$(k)
    if([...control.options].some(o=>o.value===params.get(k)))state[k]=params.get(k)
    control.onchange=()=>render({[k]:control.value})
  }
  if(/^\d{1,3}$/.test(params.get('round')))state.round=params.get('round')
  const cache=new Map()
  function replay(policy,batch){
    const key=[state.arrival,state.capacity,policy].join('/'),id=key+'/'+batch
    if(!cache.has(id)){
      if(cache.size>72)cache.clear()
      cache.set(id,reconstruct(spec,data.logs[key][batch],state.arrival,batch))
    }
    return cache.get(id)
  }
  const find=(policy,arrival=state.arrival,capacity=state.capacity)=>data.summary.find(r=>r.arrival===arrival&&r.capacity===capacity&&r.policy===policy)
  let active,base,cap,rounds
  $('reset').onclick=()=>render(defaults)
  $('swap').onclick=()=>render({policy:state.reference,reference:state.policy})
  $('tick').oninput=()=>move(+$('tick').value)
  $('back').onclick=()=>move(+state.round-1)
  $('forward').onclick=()=>move(+state.round+1)
  $('plot').onclick=e=>{
    const box=$('plot').getBoundingClientRect()
    move(Math.floor((e.clientX-box.left)*rounds/box.width)+1)
  }
  $('peak').onclick=()=>move(active.backlog.indexOf(Math.max(...active.backlog))+1)
  $('promotion').onclick=()=>move(active.assists.find(t=>t>+state.round)||active.assists[0])
  const examples={pause:{batch:'2',ticket:'GD',round:'56'},miss:{},simple:{policy:'auto',reference:'safe_due',round:'33'}}
  for(const b of document.querySelectorAll('[data-example]')) b.onclick=()=>{
    render({...defaults,...examples[b.dataset.example]})
    $(b.dataset.example==='simple'?'compare':'trace').scrollIntoView()
  }
  function move(t){
    const tick=Math.max(1,Math.min(t,rounds))
    state.round=String(tick)
    const search='?'+new URLSearchParams(state)
    history.replaceState(null,'',search+location.hash)
    $('share').href=search+'#lab'
    $('shareTicket').href=search+'#trace'
    $('tick').value=tick
    $('back').disabled=tick===1
    $('forward').disabled=tick===rounds
    $('promotion').disabled=!active.assists.length
    const x=(tick-.5)*960/rounds
    $('marker').setAttribute('x1',x)
    $('marker').setAttribute('x2',x)
    const service=active.sent[tick-1]||[]
    const used=service.reduce((sum,i)=>{
      const j=active.jobs[i]
      return sum+(j.hops.indexOf(tick)<j.dist?spec.data:spec.ack)
    },0)
    const promoted=active.assists.includes(tick)?active.jobs[service[0]]:null
    const extra=promoted?' · First hop reserved for '+promoted.route.split('').join(' → ')+' (group '+promoted.cohort+')':''
    $('moment').innerHTML='<b>Round '+tick+'</b> · '+used+' / '+cap[tick-1]+' bytes · '+(modes[active.modes[tick-1]]||'finished')+extra+
      '<p>Unfinished after service · '+names[state.policy]+' '+(active.backlog[tick-1]||0)+' / '+names[state.reference]+' '+(base.backlog[tick-1]||0)+'</p>'
  }
  function chart(row,ref){
    const n=names[row.policy],other=names[ref.policy]
    $('profile').textContent=profiles[state.capacity]+' / '+$('arrival').selectedOptions[0].text+' · 1,512 tickets'
    $('totals').innerHTML=[['on_time','On time'],['long_gaps','Long waits¹'],['worst_gap','Worst pause'],['p95_flow','P95 flow · rounds']].map(([k,label])=>
      '<div><strong>'+fmt(row[k])+'</strong>'+label+'<small>'+other+' · '+fmt(ref[k])+'</small></div>').join('')
    $('lineA').textContent=n+' · unfinished'
    $('lineB').textContent=other+' · unfinished'
    const width=960/rounds
    const scale=Math.max(10,Math.ceil(Math.max(...active.backlog,...base.backlog)/10)*10)
    const y=v=>158-145*v/scale
    let content=''
    for(let i=0;i<rounds;i++){
      const height=cap[i]/2
      content+='<rect x="'+i*width+'" y="'+(213-height)+'" width="'+(width-.6)+'" height="'+height+'" fill="#839fc6"/>'
    }
    for(const t of [32,64,96])content+='<path d="M'+t*width+' 2V214" stroke="#92a3ad" stroke-dasharray="3 4"/>'
    for(const v of [0,scale/2,scale])content+='<path d="M0 '+y(v)+'H960" stroke="#475e73"/>'
    for(const [log,color,fill] of [[active,'#8ce6c5',true],[base,'#ffb088',false]]){
      let d='M0 '+y(log.backlog[0])
      for(let i=0;i<rounds;i++)d+='V'+y(log.backlog[i]||0)+'H'+(i+1)*width
      if(fill)content+='<path d="'+d+'V158H0Z" fill="#8ce6c5" opacity=".13"/>'
      content+='<path d="'+d+'" stroke="'+color+'" stroke-width="2.5" fill="none" '+(fill?'':'stroke-dasharray="5 3"')+'/>'
    }
    $('plot').innerHTML=content+'<line id="marker" y1="0" y2="215" stroke="white" stroke-width="1.5"/>'
    $('plot').setAttribute('aria-label','End-of-round unfinished tickets, scale 0 to '+scale+'. '+n+' peak '+Math.max(...active.backlog)+', '+other+' peak '+Math.max(...base.backlog)+'. Capacity in the band below.')
    $('axis').innerHTML='<span>R1</span>'+[32,64,96].filter(t=>t<=rounds-10).map(t=>'<span style="left:calc('+pct(t,rounds)+' - 12px)">R'+t+'</span>').join('')+'<span style="right:0">R'+rounds+'</span>'
    $('tick').max=rounds
    $('explain').textContent=n+' · '+rules[row.policy]+' '+(spec.age[row.policy]||row.policy==='overdue'?rules.auto:'')
    $('scale').textContent='Unfinished tickets · 0 to '+scale
    move(+state.round)
  }
  function receipt(){
    const {ticket,cohort,policy,reference,batch}=state
    const i=active.jobs.findIndex(j=>j.cohort===+cohort&&j.route===ticket)
    const job=active.jobs[i]
    const end=Math.max(job.due+1,job.end,base.jobs[i].end)
    const span=end-job.start+1
    let html='<h3>'+job.path.split('').join(' → ')+' · '+(job.urgent?'Urgent':'Routine')+'</h3><p>Assignment '+batch+' · Released R'+job.start+' · Due R'+job.due+'</p>'
    for(const [log,name] of [[active,policy],[base,reference]]){
      const j=log.jobs[i]
      const blocks=j.hops.map((t,k)=>'<span class="'+(k>=j.dist?'returning':'outgoing')+'" style="left:'+pct(t-j.start,span)+';width:'+pct(1,span)+'" title="Round '+t+'"></span>').join('')
      html+='<div class="trip"><header><b>'+names[name]+'</b><b>R'+j.end+' · '+(j.pass?'on time':(j.end-j.due)+' late')+'</b></header><div class="journey">'+blocks+
        '<span class="deadline" style="left:'+pct(j.due-j.start+1,span)+'"></span></div><p>Sent at '+j.hops.slice(0,j.dist).join(', ')+' · Return at '+j.hops.slice(j.dist).join(', ')+' · Longest pause '+j.gap+'</p></div>'
    }
    $('receipt').innerHTML=html+'<p class="fine">Green outbound · Orange return · Dark line at deadline · Empty space between hops is waiting time.</p>'
    for(const [id,gain] of [['gain',true],['loss',false]]){
      let next=null
      for(let step=1;step<=1512;step++){
        const pos=((+batch-1)*126+i+step)%1512
        const trial=Math.floor(pos/126),k=pos%126
        const j=replay(policy,trial).jobs[k]
        if(j.pass===gain&&replay(reference,trial).jobs[k].pass!==gain){
          next={batch:String(trial+1),cohort:String(j.cohort),ticket:j.route,round:String(j.due)}
          break
        }
      }
      $(id).disabled=!next
      $(id).onclick=()=>{if(next) render(next)}
    }
  }
  function comparison(){
    const {arrival,capacity,policy,reference,metric}=state
    $('scope').textContent=$('arrival').selectedOptions[0].text+' · '+profiles[capacity]+' · Measured against '+names[reference]+'. Choose a row to replay it.'
    const body=$('scores').tBodies[0]
    body.replaceChildren()
    for(const p of spec.policies){
      const row=find(p),tr=body.insertRow()
      let gains=0,losses=0
      for(let b=0;b<12;b++){
        const other=replay(reference,b).jobs
        replay(p,b).jobs.forEach((j,i)=>{
          if(j.pass&&!other[i].pass)gains++
          if(!j.pass&&other[i].pass)losses++
        })
      }
      tr.className=p===policy?'active':p===reference?'reference':''
      const button=document.createElement('button')
      button.textContent=names[p]
      button.setAttribute('aria-pressed',String(p===policy))
      button.onclick=()=>{render({policy:p});$('lab').scrollIntoView()}
      tr.insertCell().append(button)
      tr.insertCell().innerHTML=fmt(row.on_time)+'<span class="under"><span style="width:'+pct(row.on_time,1512)+'"></span></span>'
      for(const value of [row.urgent,row.routine,'+'+gains+' / −'+losses,row.long_gaps,row.worst_gap,row.p95_flow,Number(row.p95_slowdown.toFixed(2))+'×',row.p95_late??'—',row.max_late,row.backlog96])tr.insertCell().textContent=value
    }
    const land=$('landscape')
    land.innerHTML='<div>Capacity</div><div>Middle burst</div><div>Regular waves</div>'
    let better=0,same=0
    for(const [c,name] of Object.entries(profiles)){
      const header=document.createElement('div')
      header.className='profile'
      const v=spec.capacities[c]
      header.innerHTML=name+'<span>'+(c==='pulse'?'24 / 72 every 4':[v[0],v[32],v[64]].join(' / '))+'</span>'
      land.append(header)
      for(const a of Object.keys(spec.gaps)){
        const delta=find(policy,a,c)[metric]-find(reference,a,c)[metric]
        const btn=document.createElement('button')
        const good=metric==='on_time'?delta>0:delta<0
        better+=Number(good)
        same+=Number(!delta)
        btn.className=good?'good':delta?'bad':''
        btn.textContent=signed(delta)
        btn.dataset.case=a+'-'+c
        btn.setAttribute('aria-label',a+' · '+name+' · '+signed(delta))
        btn.setAttribute('aria-pressed',String(c===capacity&&a===arrival))
        btn.onclick=()=>{render({capacity:c,arrival:a});$('lab').scrollIntoView()}
        land.append(btn)
      }
    }
    $('spread').textContent=names[policy]+' vs '+names[reference]+' · '+better+' better, '+same+' tied and '+(10-better-same)+' worse on this measure.'
  }
  function render(changes){
    Object.assign(state,changes)
    for(const k of Object.keys(defaults))if(k!=='round')$(k).value=state[k]
    active=replay(state.policy,+state.batch-1)
    base=replay(state.reference,+state.batch-1)
    rounds=Math.max(active.backlog.length,base.backlog.length)
    cap=Array.from({length:rounds},(_,i)=>spec.capacities[state.capacity][i]??spec.drain)
    chart(find(state.policy),find(state.reference))
    receipt()
    comparison()
  }
  render({})
  if(['#lab','#trace','#compare'].includes(location.hash)) $(location.hash.slice(1)).scrollIntoView()
}
Promise.all(['protocol','traces'].map(async name=>{
  const response=await fetch('dispatch/'+name+'.json?v=3.7.0')
  if(!response.ok)throw Error(name)
  return response.json()
})).then(data=>start(...data)).catch(error=>{
  $('profile').textContent='Schedules unavailable. Reload or download the CSV below.'
  console.error(error)
})
