'use strict'
const $=id=>document.getElementById(id)
const number=(x,d=2)=>x.toLocaleString('en-US',{maximumFractionDigits:d})
const signed=x=>x===0?'0':(x>0?'+':'−')+number(Math.abs(x))
const pct=(n,d)=>number(100*n/d,1)+'%'
const defaults={profile:'wall',cost:'1',policy:'pin',reference:'live',batch:'19',job:'21',round:'28',metric:'timely',channel:'wall'}
const names={fifo:'FIFO',due:'Deadline',fixed:'Fixed',done:'Completed mean',live:'Live bounds',signal:'Near return',pin:'Protected',exact:'Exact wait'}
const profiles={wall:'Wall · 60',smooth:'Smooth',long:'Long · 300',effective:'Effective · 60',instant:'Instant'}
const descriptions={
  wall:'TraceLab wall durations rounded up and capped at 60 rounds.',
  smooth:'The same total wait as Wall, spread as evenly as possible within each assignment.',
  long:'The same wall-time draws with the cap raised to 300 rounds.',
  effective:'Internal duration when present, otherwise wall time, capped at 60 rounds.',
  instant:'The result is ready to read the round after launch.'
}
const rules={
  fifo:'Serve workflows in release order.',
  due:'Serve the earliest deadline first, including overdue work.',
  fixed:'Always forecast a four-round wait.',
  done:'Average the durations of tools that have returned. Start with a single four-round observation.',
  live:'Also count pending tools. Use the larger of the completed estimate and the minimum wait implied by each tool still running.',
  signal:'Use Live bounds with a simulated hint about whether a pending tool will return within two rounds.',
  pin:'Use Live bounds and keep each analysis running once it starts. New work can use the remaining slots.',
  exact:'Give the scheduler actual tool durations at release. This diagnostic still uses the same greedy rule.'
}
const label={P:'Plan',L:'Launch tool',W:'Wait for tool',R:'Read result',X:'Analysis',H:'Restore',J:'Join'}
const scenarios={
  protect:{...defaults},free:{...defaults,cost:'0'},estimate:{...defaults,policy:'live',reference:'done',batch:'3',job:'21',round:'35'},
  perfect:{...defaults,policy:'exact',reference:'done'}
}
const stories={gain:{...defaults},loss:{...defaults,batch:'17',job:'29',round:'55'},stall:{...defaults,batch:'15',job:'1',round:'33'}}
const add=(id,v,text)=>$(id).add(new Option(text,v))
const key=(profile,cost,policy)=>[profile,cost,policy].join('/')
function events(log,tag,wait){
  const out={P:[],L:[],R:[],X:[],H:[],J:[],W:[]}
  for(let t=0;t<log.length;t++){
    const entries=log[t]
    for(let i=0;i<entries.length;i+=2)if(entries[i]===tag)out[entries[i+1]].push(t+1)
  }
  out.W=Array.from({length:wait},(_,i)=>out.L[0]+i+1)
  out.end=out.J[0]
  return out
}
function outcome(row,spec){
  if(row.outcomes)return row.outcomes
  const list=[]
  row.logs.forEach((log,b)=>{
    const jobs=spec.assignments[b],end=[],setup=new Uint16Array(jobs.length)
    for(let t=0;t<log.length;t++){
      const entries=log[t]
      for(let k=0;k<entries.length;k+=2){
        const j=spec.ids.indexOf(entries[k])
        if(entries[k+1]==='H')setup[j]++
        if(entries[k+1]==='J')end[j]=t+1
      }
    }
    jobs.forEach((job,j)=>list.push({b,j,ok:end[j]<=job.due,setup:setup[j]}))
  })
  row.outcomes=list
  return list
}
function diff(a,b,spec){
  const ref=outcome(b,spec)
  const gain=[],loss=[]
  let extra=0
  outcome(a,spec).forEach((x,i)=>{
    const y=ref[i]
    if(x.ok&&!y.ok)gain.push(x)
    if(y.ok&&!x.ok)loss.push(x)
    if(x.setup>y.setup&&Number(x.ok)>=Number(y.ok))extra++
  })
  return {gain,loss,extra}
}
function start(spec,data,timing){
  const rows=new Map()
  for(const r of data.summary){
    const k=key(r.profile,r.cost,r.policy)
    rows.set(k,{...r,logs:data.logs[k]})
  }
  const s={...defaults}
  const query=new URLSearchParams(location.search)
  for(const p of spec.profiles)add('profile',p,profiles[p])
  $('rules').innerHTML='<p class="wide">Except for FIFO and Deadline, rules give priority to workflows with the least time to spare that can still meet a deadline under the estimate. Remaining jobs follow deadline order. Within a workflow, prefer the longer branch. The estimate changes as the tool runs.</p>'
  for(const p of spec.policies){
    for(const id of ['policy','reference'])add(id,p,names[p])
    $('rules').insertAdjacentHTML('beforeend','<p><b>'+names[p]+'</b> · '+rules[p]+'</p>')
  }
  spec.seeds.forEach((seed,b)=>add('batch',b+1,(b+1)+' · seed '+seed))
  for(let j=0;j<spec.ids.length;j++)add('job',j+1,'Workflow '+(j+1))
  for(const k of Object.keys(s)){
    const v=query.get(k)
    if(k==='round'){
      if(Number.isInteger(+v)&&+v>0)s.round=String(+v)
    }else if([...$(k).options].some(o=>o.value===v))s[k]=v
  }
  const get=(p,c=s.cost,r=s.profile)=>rows.get(key(r,c,p))
  let a,b,change,active,ref,job,last
  function share(){
    const url=new URL(location.href)
    for(const [k,v] of Object.entries(s)){
      if(v===defaults[k])url.searchParams.delete(k)
      else url.searchParams.set(k,v)
    }
    for(const [id,anchor] of [['share','lab'],['traceLink','trace'],['matrixLink','matrix'],['forecastLink','forecast']]){
      const copy=new URL(url)
      copy.hash=anchor
      $(id).href=copy.href
    }
    history.replaceState(null,'',url)
  }
  function panel(){
    const n=a.timely-b.timely
    $('pair').textContent=names[a.policy]+' vs '+names[b.policy]
    $('delta').textContent=signed(n)
    $('delta').className=n<0?'negative':''
    $('tally').textContent=a.timely+' vs '+b.timely+' on time · '+change.gain.length+' gained, '+change.loss.length+' lost.'
    $('trade').innerHTML='<span><strong>'+signed(a.setup-b.setup)+'</strong>setup turns</span><span><strong>'+signed(a.p95_flow-b.p95_flow)+'</strong>rounds of P95 flow</span>'
    $('key').innerHTML='<span>'+names[a.policy]+'</span><span>'+names[b.policy]+'</span>'
    $('bars').innerHTML=[0,1,3].map(cost=>{
      const x=get(s.policy,cost).timely,y=get(s.reference,cost).timely
      const bar=v=>'<span class="meter"><span style="width:'+v/864*100+'%"></span></span><b>'+v+'</b>'
      return '<button data-cost="'+cost+'" aria-pressed="'+(+s.cost===cost)+'"><span class="cost">'+cost+' turn'+(cost===1?'':'s')+'</span>'+bar(x)+bar(y)+'</button>'
    }).join('')
    const test=data.paired[s.policy+' vs '+s.reference]
    $('interval').textContent=test&&s.profile==='wall'&&s.cost==='1'?
      'Across 24 assignments, the 95% bootstrap interval for the difference is '+test.interval.map(signed).join(' to ')+' deadlines. Each resample keeps all workflows from an assignment together.':
      'All schedules use 8,640 useful turns. Extra turns restore interrupted analysis. A shorter P95 flow means faster completion at the 95th percentile.'
    $('context').textContent=descriptions[s.profile]+' '+names[s.policy]+' · '+rules[s.policy]
  }
  function comparison(){
    const ordered=spec.policies.map(p=>get(p)).sort((x,y)=>y.timely-x.timely||x.turns-y.turns)
    $('scores').tBodies[0].innerHTML=ordered.map(r=>{
      const m=diff(r,b,spec)
      const cells=[r.timely,r.short,r.long,m.gain.length+' / '+m.loss.length,r.interruptions,r.setup,m.extra,r.p95_flow,r.p95_branch_gap,r.tool_last,r.analysis_last,r.tie]
      return '<tr class="'+(r===a?'active':r===b?'ref':'')+'"><td><button data-rule="'+r.policy+'" aria-pressed="'+(a===r)+'">'+names[r.policy]+'</button></td>'+cells.map(v=>'<td>'+(typeof v==='number'?number(v):v)+'</td>').join('')+'</tr>'
    }).join('')
    let good=0,bad=0
    const up=s.metric==='timely'
    let cells='<span>Tool wait</span><strong>Free</strong><strong>1 turn</strong><strong>3 turns</strong>'
    for(const p of spec.profiles){
      cells+='<strong>'+profiles[p]+'</strong>'
      for(const c of [0,1,3]){
        const x=get(s.policy,c,p),y=get(s.reference,c,p)
        const gap=x[s.metric]-y[s.metric]
        const win=up?gap>0:gap<0
        if(win)good++
        else if(gap)bad++
        cells+='<button data-setting="'+p+'-'+c+'" aria-label="'+profiles[p]+', '+c+' turns, '+signed(gap)+'" class="'+(win?'good':gap?'bad':'')+'" aria-pressed="'+(x===a)+'">'+signed(gap)+'</button>'
      }
    }
    $('grid').innerHTML=cells
    $('spread').textContent=names[s.policy]+' vs '+names[s.reference]+' · '+good+' better, '+(15-good-bad)+' tied and '+bad+' worse. '+(up?'Higher counts are better.':'Lower values are better.')
    const f=data.forecast[s.profile+'/'+s.cost]
    $('test').textContent=profiles[s.profile]+' · '+s.cost+' restart turn'+(s.cost==='1'?'':'s')
    $('errors').innerHTML=['done','live'].map(id=>'<div><h3>'+names[id]+'</h3><div class="errorPair"><span><b>'+number(f[id+'_abs']/f.calls)+'</b>mean absolute error</span><span><b>'+signed(f[id+'_signed']/f.calls)+'</b>mean signed error</span></div></div>').join('')
    $('effect').textContent='Live bounds came closer on '+f.better+' calls, missed by more on '+f.worse+' and tied on '+(f.calls-f.better-f.worse)+'. Errors are in rounds.'
  }
  function source(){
    const d=timing[s.channel],n=d.positive
    $('population').textContent=number(n)+' positive durations'
    const ranges=[['Up to 1 second',0,1],['Over 1 to 5 s',1,5],['Over 5 to 15 s',5,15],['Over 15 to 60 s',15,60],['Over 60 to 300 s',60,300],['Over 300 s',300,301]]
    $('histogram').innerHTML=ranges.map(([name,i,j])=>{
      const count=d.histogram.slice(i,j).reduce((x,y)=>x+y,0)
      return '<div><span>'+name+'</span><span class="meter"><span style="width:'+100*count/n+'%"></span></span><b>'+number(count)+'</b><span>'+pct(count,n)+'</span></div>'
    }).join('')
    $('sourceNote').textContent=(s.channel==='wall'?'Wall time runs from sending a tool call until its result was observed.':'Effective uses reported internal time when present and wall time otherwise. The sample changes, so the difference does not isolate overhead.')+' Excluded '+number(d.excluded)+' missing or nonpositive durations. This selector changes only the source chart.'
  }
  function seek(t){
    const tick=Math.max(job.release,Math.min(last,t))
    const span=last-job.release+1
    s.round=String(tick)
    $('tick').value=tick
    $('prev').disabled=tick===job.release
    $('next').disabled=tick===last
    $('replay').style.setProperty('--position',(tick-job.release+.5)*100/span+'%')
    function status(e,r){
      let tasks=Object.keys(label).filter(k=>e[k].includes(tick)).map(k=>label[k])
      if(!tasks.length)tasks=[tick>e.end?'Finished':tick<e.P[0]?'Waiting for a slot':tick>Math.max(e.X.at(-1),e.R[0])?'Waiting to join':'Queued']
      return '<div><b>'+names[r.policy]+'</b><span>'+tasks.join(' + ')+'</span></div>'
    }
    $('moment').innerHTML='<strong>Round '+tick+'</strong>'+status(active,a)+status(ref,b)
    share()
  }
  function replay(){
    const group=spec.assignments[s.batch-1]
    job=group[s.job-1]
    const tag=spec.ids[s.job-1],wait=job.wait[s.profile]
    active=events(a.logs[s.batch-1],tag,wait)
    ref=events(b.logs[s.batch-1],tag,wait)
    last=Math.max(job.due,active.end,ref.end)
    const width=100/(last-job.release+1)
    $('title').textContent='Workflow '+s.job+' · R'+job.release+' to R'+last
    $('meta').textContent='Due R'+job.due+' · '+wait+' waiting rounds · '+job.work+' analysis turns'
    function lane(e,r){
      function block(t,k,len=1){
        return '<span class="event '+k+'" style="left:'+(t-job.release)*width+'%;width:'+len*width+'%" title="'+label[k]+', R'+t+'"></span>'
      }
      const tracks=[['Plan / join',['P','J']],['Tool',['L','W','R']],['Analysis',['X','H']]]
      const body=tracks.map(([name,keys])=>{
        const slots=keys.map(k=>k==='W'?(wait?block(e.W[0],k,wait):''):e[k].map(t=>block(t,k)).join('')).join('')
        return '<div class="lane"><span>'+name+'</span><div class="rail">'+slots+'<span class="due" style="left:'+(job.due-job.release+1)*width+'%"></span><span class="cursor"></span></div></div>'
      }).join('')
      const late=e.end-job.due
      return '<article><div class="heading"><b>'+names[r.policy]+'</b><span>Joined R'+e.end+' · '+(late>0?late+' late':'on time')+'</span></div>'+body+'<p>Launched R'+e.L[0]+' · Ready R'+(e.L[0]+wait+1)+' · Read R'+e.R[0]+' · Analysis ended R'+e.X.at(-1)+' · '+e.H.length+' setup turns</p></article>'
    }
    $('tracks').innerHTML=lane(active,a)+lane(ref,b)
    $('tick').min=job.release
    $('tick').max=last
    $('resume').disabled=!(active.H.length+ref.H.length)
    for(const kind of ['gain','loss']){
      $(kind).disabled=!change[kind].length
      $(kind).textContent='Next '+kind+' ('+change[kind].length+')'
    }
    seek(+s.round)
  }
  function render(patch){
    Object.assign(s,patch)
    for(const k in defaults)if(k!=='round')$(k).value=s[k]
    a=get(s.policy)
    b=get(s.reference)
    change=diff(a,b,spec)
    panel()
    comparison()
    source()
    replay()
  }
  for(const field of Object.keys(s))if(field!=='round'){
    $(field).onchange=e=>render({[field]:e.target.value})
  }
  $('tick').oninput=e=>seek(+e.target.value)
  $('next').onclick=()=>seek(+s.round+1)
  $('prev').onclick=()=>seek(+s.round-1)
  $('resume').onclick=()=>{
    const list=[...active.H,...ref.H].sort((x,y)=>x-y)
    seek(list.find(t=>t>+s.round)??list[0])
  }
  $('tracks').onclick=e=>{
    const lane=e.target.closest('.rail')
    if(!lane)return
    const box=lane.getBoundingClientRect()
    seek(job.release+Math.floor((e.clientX-box.left)*(last-job.release+1)/box.width))
  }
  for(const kind of ['gain','loss']){
    $(kind).onclick=()=>{
      const set=change[kind],item=set.find(({b,j})=>b>s.batch-1||(b===s.batch-1&&j>s.job-1))||set[0]
      render({batch:String(item.b+1),job:String(item.j+1),round:String(spec.assignments[item.b][item.j].due)})
    }
  }
  $('swap').onclick=()=>render({policy:s.reference,reference:s.policy})
  $('reset').onclick=()=>render(defaults)
  $('bars').onclick=e=>{
    const btn=e.target.closest('button')
    if(btn){render({cost:btn.dataset.cost});$('bars').querySelector('[aria-pressed="true"]').focus({preventScroll:true})}
  }
  $('scores').onclick=e=>{
    if(!e.target.dataset.rule)return
    render({policy:e.target.dataset.rule})
    $('scores').querySelector('[aria-pressed="true"]').focus({preventScroll:true})
  }
  $('grid').onclick=e=>{
    if(!e.target.dataset.setting)return
    const [profile,cost]=e.target.dataset.setting.split('-')
    render({profile,cost})
    $('profile').focus({preventScroll:true})
    $('lab').scrollIntoView()
  }
  document.querySelectorAll('[data-preset]').forEach(el=>el.onclick=()=>render(scenarios[el.dataset.preset]))
  document.querySelectorAll('[data-story]').forEach(el=>el.onclick=()=>{render(stories[el.dataset.story]);$('trace').scrollIntoView()})
  render({})
  if(['lab','compare','matrix','trace','findings','timings','forecast'].includes(location.hash.slice(1)))$(location.hash.slice(1)).scrollIntoView()
}
Promise.all(['protocol','traces','timings'].map(async name=>{
  const res=await fetch('workflows/'+name+'.json?v=3.9.0')
  if(!res.ok)throw Error(name)
  return res.json()
})).then(d=>start(...d)).catch(error=>{
  $('pair').textContent='Schedules unavailable. Try again or download the CSV below.'
  console.error(error)
})
