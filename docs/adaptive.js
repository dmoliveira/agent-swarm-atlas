'use strict'
const $ = id => document.getElementById(id)
const format = n => Math.round(n).toLocaleString('en-US')
const policies = {
  small: ['Solo 1.5B', 'Use the first plain worker.'],
  large: ['Solo 3B', 'Use the larger model once.'],
  vote: ['Vote', 'Ask four plain workers and choose the largest group with identical results on one sample. Ties go to the earliest valid reply. If all are invalid, use the first reply.'],
  locked: ['Lock vote', 'Use the same vote. Stop if the lead over the runner-up exceeds the remaining replies.'],
  retry: ['Retry', 'Try up to four seeds with the same 1.5B prompt.'],
  escalate: ['Escalate', 'Try 1.5B before requesting the 3B reply.'],
  recruit: ['Recruit', 'Try a plain reply followed by up to four different solving instructions.'],
  hybrid: ['Hybrid', 'Try the plain worker, then four methods, then 3B.'],
  full: ['All six', 'Run every hybrid worker and choose the highest check count. Break ties by order.']
}
const names = {p0:'Plain 1',p1:'Plain 2',p2:'Plain 3',p3:'Plain 4',big:'Solo 3B',m0:'Rebuild',m1:'Named CTE',m2:'Edge cases',m3:'Subquery'}
const reasons = {accepted:'Threshold reached',fallback:'Best available check count',locked:'Vote decided',vote:'All votes collected',full:'Best of six',solo:'Single reply'}
const initial = {gate:'strict',rotation:'0',weight:'1',policy:'hybrid',trial:'repeat sales-0'}
const label = id => id.slice(0,-2)+' · '+(Number(id.slice(-1))+1)
const bar = (n,max) => '<span class="track" aria-hidden="true"><i style="width:'+100*n/max+'%"></i></span>'

function start({table,paths,candidates,issues},protocol){
  for(const [k,[name]] of Object.entries(policies)) $('policy').add(new Option(name,k))
  for(const id of Object.keys(candidates)) $('trial').add(new Option(label(id),id))
  const params = new URLSearchParams(location.search)
  for(const k of Object.keys(initial)){
    const control=$(k)
    control.value=params.get(k)
    if(control.selectedIndex<0) control.value=initial[k]
    control.onchange=render
  }
  $('reset').onclick=()=>{
    for(const k of Object.keys(initial)) $(k).value=initial[k]
    render()
  }
  function render(){
    const state=Object.fromEntries(Object.keys(initial).map(k=>[k,$(k).value]))
    const {policy,gate,trial,weight,rotation}=state
    const search='?'+new URLSearchParams(state)
    history.replaceState(null,'',search+location.hash)
    $('share').href=search+'#decision'
    const rows=table.filter(r=>(r.gate==='none'||r.gate===gate)&&
      r.rotation===(protocol.policies[r.policy].includes('m0')?Number(rotation):0))
    const row=name=>rows.find(r=>r.policy===name)
    const h=row('hybrid'), f=row('full')
    $('headline').textContent='Hybrid used '+(f.calls-h.calls)+' fewer calls than all six. It passed '+h.passes+'/24 versus '+f.passes+'/24. Of '+h.early+' early stops, '+h.wrong_early+' failed. In '+h.skipped_pass+' of those failures, a later worker had a passing reply.'
    $('units').textContent=weight==='1'?'Tokens':'Weighted units'
    const body=$('policies').tBodies[0]
    body.replaceChildren()
    for(const r of rows){
      const tr=body.insertRow()
      const units=r.tokens+(weight-1)*r.large_tokens
      const button=document.createElement('button')
      button.textContent=policies[r.policy][0]
      button.setAttribute('aria-pressed',String(r.policy===policy))
      button.onclick=()=>{
        $('policy').value=r.policy
        render()
        $('policy').focus({preventScroll:true})
        $('decision').scrollIntoView()
      }
      if(r.policy===policy) tr.className='active'
      tr.insertCell().append(button)
      tr.insertCell().innerHTML=r.passes+' / 24'+bar(r.passes,24)
      tr.insertCell().innerHTML=r.calls+bar(r.calls,144)
      for(const item of [r.large_calls,format(units),r.passes?format(units/r.passes):'—',r.tickets,
        '+'+r.gained+' / −'+r.lost,r.early?r.wrong_early+' / '+r.early:'—',r.skipped_pass,
        r.probe_queries+r.sample_queries,r.extra_turn_trials]) tr.insertCell().textContent=item
    }
    const r=row(policy)
    const runs=paths[[policy,r.gate,r.rotation].join('/')]
    const run=runs[trial]
    const ids=Object.keys(runs)
    const start=ids.indexOf(trial)+1
    const next=ids.slice(start).concat(ids.slice(0,start)).find(k=>k!==trial&&runs[k].early&&!runs[k].passed)
    $('wrong').disabled=!next
    $('wrong').onclick=()=>{if(next){$('trial').value=next;render()}}
    $('rule').textContent=policies[policy][1]+(r.probe_queries&&policy!=='full'?' Stop on the first reply meeting the threshold. Otherwise use the earliest reply with the highest score.':'')
    $('ticket').textContent=label(trial)+' / '+policies[policy][0]
    $('issue').textContent=issues[trial.slice(0,-2)]
    $('steps').replaceChildren()
    $('traces').replaceChildren()
    const count=protocol.gates[gate][0]
    const order=protocol.policies[policy].map(w=>w.startsWith('m')?'m'+((Number(w[1])+r.rotation)%4):w)
    for(const [i,w] of order.entries()){
      const reply=candidates[trial][w]
      const used=run.path.includes(w), chosen=w===run.pick
      const node=document.createElement('div')
      node.className=chosen?'picked':used?'used':'skip'
      const line=document.createElement('span')
      const name=document.createElement('strong')
      const metric=document.createElement('span')
      line.textContent=(i+1)+' / '+(chosen?'Selected':used?'Called':'Skipped')
      name.textContent=names[w]
      const probes=reply.probes.slice(0,count)
      metric.textContent=!used?'—':r.probe_queries?probes.filter(Boolean).length+' / '+count+' checks':
        r.sample_queries?(reply.sample===null?'Invalid':'Group '+String.fromCharCode(65+reply.sample)):'Solo'
      node.append(line,name,metric)
      $('steps').append(node)
      const detail=document.createElement('details')
      const head=document.createElement('summary')
      head.textContent=names[w]+' · '+(chosen?'selected':used?'called':'skipped')+' · '+(reply.passed?'final pass':'final fail')
      const info=document.createElement('p')
      info.textContent='Seed '+reply.seed+' · '+reply.input+' input + '+reply.output+' output tokens'+(used?'':' (excluded)')+
        (r.probe_queries?' · Checks in order '+probes.map(ok=>ok?'✓':'×').join(' '):'')
      const sql=document.createElement('pre')
      sql.textContent=reply.sql||'No SQL'
      detail.append(head,info,sql)
      $('traces').append(detail)
    }
    $('outcome').textContent=reasons[run.reason]+' · '+run.path.length+' of '+order.length+' calls · '+format(run.tokens)+' raw tokens · '+(run.passed?'Final pass':'Final fail')+(run.skipped_pass?' · A skipped worker passed.':'')
  }
  render()
}
async function load(file){
  const res=await fetch('adaptive/'+file+'.json?v=3.3.0')
  if(!res.ok) throw Error('Failed to load '+file)
  return res.json()
}
Promise.all([load('routes'),load('protocol')]).then(data=>start(...data)).catch(error=>{
  $('headline').textContent='Could not load the replay. Reload this page or download the CSV below.'
  console.error(error)
})
