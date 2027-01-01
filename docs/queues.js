'use strict'
const $=id=>document.getElementById(id)
const num=n=>n.toLocaleString('en-US')
const workers='ABCDEFG'
const names={fifo:'FIFO',urgent:'Urgent first',deadline:'Earliest due',shortest:'Shortest',rotate:'Rotate',ack25:'25% receipts',ack50:'50% receipts',ack100:'100% receipts'}
const limits=['Eager','1 round','2 rounds']
const rules={
  fifo:'Serve each ready hop in arrival order.',
  urgent:'Serve urgent tickets first, then routine tickets. Use arrival order within each class.',
  deadline:'Choose the ticket with the earliest absolute deadline, using arrival order to break ties.',
  shortest:'Choose the fewest remaining bytes for the complete trip, including every receipt hop.',
  rotate:'Take one ready hop per sender in cyclic order. Skip senders without ready work.'
}
const initial={gap:'2',budget:'48',policy:'deadline',window:'1',metric:'on_time',batch:'1',ticket:'BF'}
const route=j=>j.path[0]+j.path.at(-1)
const label=r=>names[r.policy]+' · '+limits[r.window]
const compare=(a,b)=>a===b?(a?'same':'late'):a?'gain':'loss'
const pct=(v,max)=>100*v/max+'%'
const digits=n=>Number(n.toFixed(2))
const track=(value,cls)=>value+' / 252<div class="completion-bar '+cls+'"><span style="width:'+pct(value,252)+'"></span></div>'

function replay(spec,log,batch,gap){
  const jobs=spec.workloads[batch].map((j,i)=>{
    const start=1+j.wave*gap
    const hops=2*(j.path.length-1)
    return {...j,start,hops,deadline:start+hops+(j.urgent?4:21),code:spec.symbols[i],admit:[],sent:[]}
  })
  log.split(' ').forEach((pair,t)=>{
    const [entered,sent]=pair.split(':')
    for(const c of entered) jobs[spec.symbols.indexOf(c)].admit.push(t+1)
    for(const c of sent) jobs[spec.symbols.indexOf(c)].sent.push(t+1)
  })
  for(const j of jobs){
    j.finish=j.sent.at(-1)
    j.pass=j.finish<=j.deadline
    j.flow=j.finish-j.start+1
    j.after=j.sent.reduce((sum,t,i)=>sum+t-j.admit[i],0)
    j.before=j.flow-j.hops-j.after
  }
  return Object.fromEntries(jobs.map(j=>[route(j),j]))
}

function start(spec,data){
  const state={...initial}
  const url=new URLSearchParams(location.search)
  for(const key of spec.policies) $('policy').add(new Option(names[key],key))
  spec.seeds.forEach((_,i)=>$('batch').add(new Option((i+1)+' of '+spec.seeds.length,i+1)))
  for(const k of Object.keys(initial)){
    if(k==='ticket')continue
    const select=$(k)
    if([...select.options].some(o=>o.value===url.get(k)))state[k]=url.get(k)
    select.onchange=()=>render({[k]:select.value})
  }
  if(spec.workloads[0].some(j=>route(j)===url.get('ticket')))state.ticket=url.get('ticket')
  $('reset').onclick=()=>render(initial)
  const cache=new Map()
  function run(row,batch){
    const key=[row.gap,row.budget,row.policy,row.window].join('/')
    const id=key+'/'+batch
    if(!cache.has(id)){
      if(cache.size>120) cache.clear()
      cache.set(id,replay(spec,data.traces[key][batch],batch,row.gap))
    }
    return cache.get(id)
  }
  function render(changes){
    Object.assign(state,changes)
    for(const k in state)if(k!=='ticket')$(k).value=state[k]
    const {gap,budget,policy,window:limit,metric}=state
    const query='?'+new URLSearchParams(state)
    history.replaceState(null,'',query+location.hash)
    $('share').href=query+'#lab'
    $('permalink').href=query+'#inspect'
    const rows=data.summary.filter(r=>r.gap===+gap&&r.budget===+budget)
    const pick=(p,w)=>rows.find(r=>r.policy===p&&r.window===+w)
    const selected=pick(policy,limit),base=pick('fifo',0),eager=pick(policy,0)
    const series=[...new Set([base,eager,selected])]
    $('chart').innerHTML='<div class="axis"><div>On time / 504</div><div>Urgent</div><div>Routine</div><div>P95 slowdown</div></div>'+
      series.map(r=>'<div class="series"><div><strong>'+r.on_time+'</strong>'+label(r)+'</div><div>'+track(r.urgent,'urgent')+'</div><div>'+track(r.routine,'routine')+'</div><div>'+digits(r.p95_slowdown)+'×</div></div>').join('')
    $('finding').textContent=selected===base?'Eager FIFO is the reference. Choose a different rule or limit to compare the same 504 tickets.':
      'Against eager FIFO, '+selected.gain+' tickets moved inside the deadline and '+selected.loss+' moved outside it. '+(selected===eager?'':'Against the same rule with eager admission, '+selected.window_gain+' gained and '+selected.window_loss+' lost.')
    $('rule').textContent=(rules[policy]||'Prioritize ready receipts until queued receipt bytes reach '+policy.slice(3)+'% of a round, then follow the earliest deadline.')+' '+(limit==='0'?'Admit every ready hop.':'Keep at most '+(+limit*budget)+' bytes committed at once.')
    $('heat').innerHTML='<div>Policy</div><div>Eager</div><div>2 rounds</div><div>1 round</div>'
    const values=rows.map(r=>r[metric])
    const low=Math.min(...values),high=Math.max(...values)
    for(const p of spec.policies){
      const name=document.createElement('div')
      name.className='rowname'
      name.textContent=names[p]
      $('heat').append(name)
      for(const w of spec.windows){
        const r=pick(p,w)
        const v=r[metric]
        const b=document.createElement('button')
        const score=high===low?0.5:metric==='p95_slowdown'?(high-v)/(high-low):(v-low)/(high-low)
        b.style.backgroundColor='hsl(161 40% '+(96-28*score)+'%)'
        b.textContent=digits(v)+(metric==='p95_slowdown'?'×':'')
        b.setAttribute('aria-label',label(r)+' · '+b.textContent)
        b.setAttribute('aria-pressed',String(r===selected))
        b.dataset.pick=p+'-'+w
        b.onclick=()=>{
          render({policy:p,window:String(w)})
          $('heat').querySelector('[aria-pressed=true]').focus({preventScroll:true})
        }
        $('heat').append(b)
      }
    }
    const maxWait=Math.max(...series.map(r=>r.before+r.after),1)
    $('pressure').innerHTML='<h3>Where did the wait go?</h3><p class="fine">Total waiting rounds · <b style="color:#a43917">before admission</b> / <b style="color:#265d73">in queue</b></p>'+
      series.map(r=>'<p>'+label(r)+' · '+num(r.before)+' / '+num(r.after)+'</p><div class="stack"><span style="width:'+pct(r.before,maxWait)+'"></span><span style="width:'+pct(r.after,maxWait)+'"></span></div>').join('')+
      '<div class="totals"><div><strong>'+selected.peak+' B</strong>Peak queue</div><div><strong>'+selected.utilization+'%</strong>Capacity used</div></div><p class="fine">Darker cells mark better values within the selected comparison. Every run sends 1,512 bytes.</p>'
    const body=$('scores').tBodies[0]
    body.replaceChildren()
    for(const r of rows){
      const tr=body.insertRow()
      tr.className=r===selected?'selected':''
      const button=document.createElement('button')
      button.textContent=label(r)
      button.onclick=()=>{render({policy:r.policy,window:String(r.window)});$('lab').scrollIntoView()}
      tr.insertCell().append(button)
      for(const v of [r.on_time,r.urgent,r.routine,'+'+r.gain+' / −'+r.loss,r.p95_flow,digits(r.p95_slowdown)+'×',r.min_sender+'/72',num(r.before),num(r.after),r.peak+' B',r.utilization+'%'])tr.insertCell().textContent=v
    }
    inspect(series)
  }

  function inspect(series){
    const {ticket,batch}=state
    const index=+batch-1
    const base=series[0],chosen=series.at(-1)
    const reference=run(base,index),current=run(chosen,index)
    const map=$('gridMap')
    map.replaceChildren()
    for(const letter of '↘'+workers){
      const head=document.createElement('div')
      head.textContent=letter
      map.append(head)
    }
    for(const a of workers){
      const head=document.createElement('div')
      head.textContent=a
      map.append(head)
      for(const b of workers){
        if(a===b){
          const cell=document.createElement('div')
          cell.className='self'
          cell.textContent='·'
          map.append(cell)
          continue
        }
        const id=a+b,job=current[id]
        const btn=document.createElement('button')
        btn.className=compare(job.pass,reference[id].pass)
        btn.textContent={gain:'+',loss:'−',same:'✓',late:'×'}[btn.className]
        btn.setAttribute('aria-pressed',String(id===ticket))
        btn.setAttribute('aria-label',a+' to '+b+' · '+btn.className+' · finish '+job.finish+' · due '+job.deadline)
        btn.dataset.route=id
        btn.onclick=()=>{
          render({ticket:id})
          map.querySelector('[aria-pressed=true]').focus({preventScroll:true})
        }
        map.append(btn)
      }
    }
    const ids=Object.keys(current).sort()
    for(const change of ['gain','loss']){
      let next
      const total=ids.length*spec.seeds.length
      for(let i=1;i<=total;i++){
        const offset=(index*ids.length+ids.indexOf(ticket)+i)%total
        const trial=Math.floor(offset/ids.length),id=ids[offset%ids.length]
        if(compare(run(chosen,trial)[id].pass,run(base,trial)[id].pass)===change){
          next={batch:String(trial+1),ticket:id}
          break
        }
      }
      $(change).disabled=!next
      $(change).onclick=()=>{if(next)render(next)}
    }
    const j=current[ticket]
    $('route').textContent=j.path.split('').join(' → ')+' / '+(j.urgent?'Urgent':'Routine')+' / assignment '+batch
    $('ticketTitle').textContent='Released R'+j.start+' · Due R'+j.deadline
    const end=Math.max(j.deadline+1,...series.map(row=>run(row,index)[ticket].finish))
    const width=end-j.start+1
    $('lanes').replaceChildren()
    for(const r of series){
      const job=run(r,index)[ticket]
      const lane=document.createElement('div')
      lane.className='lane'
      const strip=document.createElement('div')
      strip.className='strip'
      let ready=job.start
      function block(n,cls){
        if(!n)return
        const part=document.createElement('span')
        part.className=cls
        part.style.width=pct(n,width)
        strip.append(part)
      }
      job.sent.forEach((sent,i)=>{
        block(job.admit[i]-ready,'pre')
        block(sent-job.admit[i],'queued')
        block(1,'sent')
        ready=sent+1
      })
      const due=document.createElement('span')
      due.className='due'
      due.style.left=pct(job.deadline-job.start+1,width)
      strip.append(due)
      lane.innerHTML='<div><span>'+label(r)+'</span><b>R'+job.finish+(job.pass?' · on time':' · late')+'</b></div>'
      strip.setAttribute('aria-label',job.before+' rounds before admission, '+job.after+' queued, '+job.hops+' sending')
      lane.append(strip)
      $('lanes').append(lane)
    }
    $('caption').textContent='The selected rule took '+j.flow+' rounds. '+j.before+' before admission, '+j.after+' in the queue and '+j.hops+' sending. That is '+digits(j.flow/j.hops)+'× the solo time.'
  }
  render({})
  if(['#lab','#matrixLab','#inspect','#table'].includes(location.hash)){
    if(location.hash==='#table')$('table').open=true
    $(location.hash.slice(1)).scrollIntoView()
  }
}
Promise.all(['protocol','traces'].map(async name=>{
  const result=await fetch('queues/'+name+'.json?v=3.6.0')
  if(!result.ok)throw Error(name)
  return result.json()
})).then(data=>start(...data)).catch(e=>{
  $('chart').textContent='Could not load the schedules. Reload or open the results CSV below.'
  console.error(e)
})
