'use strict'
const $=id=>document.getElementById(id)
const number=n=>n.toLocaleString('en-US')
const initial={policy:'timeout',format:'tuple',cap:'128',deadline:'10',scenario:'offline',trial:'ACB',reserved:'4',round:'10'}
const strategies={single:'Single',parallel:'Both now',hedge:'Wait 2',timeout:'Timeout'}
const formats={record:'Record',tuple:'Tuple',lossy:'Omit'}
const status={offline:'relay offline',blocked:'over budget',lost:'receipt lost',confirmed:'receipt arrived',relay:'forwarded',delivered:'update arrived'}
const label=e=>e[1]+' '+(e[2]==='ack'?'receipt':'update')+' '+e[3][0]+' → '+e[3][1]+' · '+status[e[4]]+' · '+e[5]+' B'
const bar=(n,d)=>'<div class="meter"><i style="width:'+100*n/d+'%"></i></div>'
function start(spec,data){
  const state={...initial}
  const params=new URLSearchParams(location.search)
  for(const n of spec.budgets) $('cap').add(new Option(n+' B',n))
  for(const n of spec.deadlines) $('deadline').add(new Option(n+' rounds',n))
  for(const k of ['policy','format','cap','deadline','scenario','reserved']){
    const input=$(k)
    if([...input.options].some(o=>o.value===params.get(k))) state[k]=params.get(k)
    input.onchange=()=>render({[k]:input.value})
  }
  if(spec.scenarios[state.scenario].includes(params.get('trial'))) state.trial=params.get('trial')
  state.round=/^([1-9]|1[0-4])$/.test(params.get('round'))?params.get('round'):state.deadline
  for(const k of ['scenario','cap','deadline']){
    const sync=$('compare'+k[0].toUpperCase()+k.slice(1))
    sync.replaceChildren(...Array.from($(k).options,o=>o.cloneNode(true)))
    sync.onchange=()=>render({[k]:sync.value})
  }
  $('trial').onchange=()=>render({trial:$('trial').value})
  $('reset').onclick=()=>render(initial)
  const presets={
    late:{deadline:'14',round:'14'},
    lost:{scenario:'lost',trial:'AC-',round:'3',policy:'parallel'},
    blocked:{format:'record',policy:'parallel',round:'1'},
    lossy:{format:'lossy',policy:'parallel',round:'5'}
  }
  for(const button of document.querySelectorAll('[data-preset]')) button.onclick=()=>{
    render({...initial,...presets[button.dataset.preset]})
    $(button.dataset.preset==='lossy'?'action':'trace').scrollIntoView()
  }
  function render(changes){
    Object.assign(state,changes)
    if(changes.deadline&&!changes.round) state.round=state.deadline
    const cases=spec.scenarios[state.scenario]
    if(!cases.includes(state.trial)) state.trial=cases.find(k=>k.slice(0,2)===state.trial.slice(0,2))||cases[0]
    const {policy,format,cap,deadline,scenario,trial,reserved,round}=state
    if($('trial').dataset.mode!==scenario){
      $('trial').replaceChildren(...cases.map(c=>new Option(c[0]+' → '+c[1]+(c[2]==='-'?'':' · '+c[2]+' offline'),c)))
      $('trial').dataset.mode=scenario
    }
    for(const k in state) if(k!=='round') $(k).value=state[k]
    $('compareScenario').value=scenario
    $('compareCap').value=cap
    $('compareDeadline').value=deadline
    const url='?'+new URLSearchParams(state)
    history.replaceState(null,'',url+location.hash)
    $('share').href=url+'#lab'
    const events=(fmt,strategy)=>data.events[data.index[[scenario,cap,fmt,strategy].join('/')][cases.indexOf(trial)]]
    const trace=events(format,policy)
    const before=trace.filter(e=>e[0]<=+deadline)
    const arrival=before.find(e=>e[4]==='delivered')
    const receipt=before.find(e=>e[4]==='confirmed')
    const total=before.reduce((a,e)=>a+e[5],0)
    $('path').textContent=$('trial').selectedOptions[0].text+' / '+strategies[policy]+' / '+formats[format]
    $('verdict').textContent=!arrival?'No delivery by round '+deadline:'Delivered in round '+arrival[0]+(receipt?' · Confirmed in round '+receipt[0]:' · No receipt by round '+deadline)
    $('timeline').replaceChildren()
    for(let t=1;t<=14;t++){
      const b=document.createElement('button')
      const batch=trace.filter(e=>e[0]===t)
      b.textContent='R'+t
      b.dataset.round=t
      b.setAttribute('aria-pressed',String(t===+round))
      b.setAttribute('aria-label','Round '+t+' · '+(batch.map(label).join(' · ')||'Idle')+(t>+deadline?' · after deadline':''))
      if(t>+deadline)b.className='future'
      for(const lane of ['primary','backup']){
        const e=batch.find(v=>v[1]===lane)
        const line=document.createElement('span')
        const failed=e&&['lost','blocked','offline'].includes(e[4])
        line.className=!e?'empty':failed?'fail':e[2]
        line.textContent=e?e[3][0]+(failed?'×':'→')+e[3][1]:'·'
        b.append(line)
      }
      b.onclick=()=>{
        render({round:String(t)})
        $('timeline').children[t-1].focus({preventScroll:true})
      }
      $('timeline').append(b)
    }
    const focus=trace.filter(e=>e[0]===+round)
    $('event').textContent='R'+round+(+round>+deadline?' (after deadline)':'')+' · '+(focus.map(label).join(' / ')||'No transmissions')
    $('bytes').textContent=total+' of '+cap+' bytes used'
    $('usage').style.width=100*total/cap+'%'
    $('spent').textContent='Through round '+deadline+' · '+before.filter(e=>e[4]==='blocked').length+' blocked hops'
    const index=spec.reserved.indexOf(+reserved)
    $('payloads').replaceChildren()
    for(const fmt of spec.formats){
      const wire=spec.payloads[fmt][index]
      const arrival=events(fmt,policy).find(e=>e[0]<=+deadline&&e[4]==='delivered')
      const units=data.outcomes[fmt][index]
      const target=data.expected[index]
      const card=document.createElement('article')
      card.className='tile'+(fmt===format?' chosen':'')
      const h=document.createElement('h3')
      h.textContent=({record:'Named fields',tuple:'Full tuple',lossy:'Omit reserves'})[fmt]+' · '+wire.length+' B'
      const code=document.createElement('pre')
      code.textContent=wire
      const p=document.createElement('p')
      p.textContent=arrival?(units===target?'Correct':'Wrong')+' · allocated '+units+' of '+target+' allowed':'No delivery · would allocate '+units+' of '+target+' allowed'
      const b=document.createElement('button')
      b.textContent='Trace '+formats[fmt].toLowerCase()
      b.onclick=()=>{render({format:fmt});$('lab').scrollIntoView()}
      card.append(h,code,p,b)
      $('payloads').append(card)
    }
    const rows=data.summary.filter(r=>r.scenario===scenario&&r.cap===+cap)
    $('scope').textContent=$('scenario').selectedOptions[0].text+' · '+cases.length+' transport cases · '+3*cases.length+' allocation tests per row. Select a row to replay it above.'
    const body=$('scores').tBodies[0]
    body.replaceChildren()
    for(const row of rows.filter(r=>r.deadline===+deadline)){
      const tr=body.insertRow()
      const b=document.createElement('button')
      b.textContent=strategies[row.policy]+' · '+formats[row.format]
      if(row.format===format&&row.policy===policy)tr.className='selected'
      b.setAttribute('aria-pressed',String(tr.className==='selected'))
      b.onclick=()=>{
        render({policy:row.policy,format:row.format,round:deadline})
        $('policy').focus({preventScroll:true})
        $('lab').scrollIntoView()
      }
      tr.insertCell().append(b)
      tr.insertCell().innerHTML=row.verified+' / '+row.allocations+bar(row.verified,row.allocations)
      for(const value of [row.delivered,row.confirmed,row.correct,row.incorrect,row.bytes,row.duplicates,row.blocked]) tr.insertCell().textContent=number(value)
    }
    $('sweepNote').textContent='Correct allocations with a receipt out of '+3*cases.length+' · '+formats[format]+' · '+cap+' bytes · '+$('scenario').selectedOptions[0].text
    $('sweep').replaceChildren()
    for(const limit of spec.deadlines){
      const tile=document.createElement('article')
      tile.className='tile'
      tile.innerHTML='<h3>Round '+limit+'</h3>'
      for(const r of rows.filter(r=>r.deadline===limit&&r.format===format)){
        tile.insertAdjacentHTML('beforeend','<p>'+strategies[r.policy]+' · <b>'+r.verified+'</b> · '+number(r.bytes)+' B</p>'+bar(r.verified,r.allocations))
      }
      $('sweep').append(tile)
    }
  }
  render({})
  if(['#lab','#action','#comparison'].includes(location.hash)) $(location.hash.slice(1)).scrollIntoView()
}
Promise.all(['protocol','traces'].map(async file=>{
  const r=await fetch('recovery/'+file+'.json?v=3.5.0')
  if(!r.ok)throw Error(file)
  return r.json()
})).then(data=>start(...data)).catch(error=>{
  $('verdict').textContent='Could not load traces. Use the CSV below or reload.'
  console.error(error)
})
