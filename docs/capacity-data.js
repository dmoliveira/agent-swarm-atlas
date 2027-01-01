'use strict'
// A single, retrospective lookup serves the lab and the design guide.
const $ = selector => document.querySelector(selector)
const params = new URLSearchParams(location.search)
const rules = {
  due: ['Deadline', 'Run the nearest deadline first. Reconsider unfinished work each round.'],
  live: ['Live bounds', 'Estimate the longer branch from observed returns and running calls. Favor the least spare time among reachable deadlines.'],
  slice: ['Three turns', 'Run up to three useful analysis turns before reconsidering. Use Live bounds between blocks.'],
  pin: ['Protected', 'Use Live bounds but let a started analysis finish uninterrupted.'],
  open: ['Launch first', 'Put the oldest eligible launch ahead of regular work when a tool slot is free. Leave analyses interruptible.'],
  guard: ['Guarded launch', 'Let analyses finish. With a spare worker and tool slot, prioritize the oldest eligible launch.'],
  adaptive: ['Adaptive', 'Use Guarded launch, but yield one busy worker if a tool has waited at least the restart cost. With free restarts, use Launch first.']
}
const goals = {timely:'On-time joins',p95_flow:'P95 flow',setup:'Setup turns'}
const orders = {ordered:'Sample order',shuffled:'Shuffled',burst:'Burst'}
const fields = ['profile','limit','cost','metric']
const selected = id => $('#'+id).value
const setting = () => Object.fromEntries(fields.map(id=>[id,selected(id)]))
const title = row => rules[row.rule][0]
const signed = n => n>0?'+'+n:n<0?'−'+Math.abs(n):'0'
const read = async name => {
  const response = await fetch(name+'.json?v=4.0.0')
  if (!response.ok) throw Error(name+' could not be loaded')
  return response.json()
}
function restore(keys){
  for (const k of keys){
    const el = $('#'+k)
    if ([...el.options].some(opt=>opt.value===params.get(k))) el.value=params.get(k)
  }
}
function rank(data, opts){
  const {profile,limit,cost,metric}=opts
  const candidates=data.rows.filter(r=>r.profile===profile && r.limit===+limit && r.cost===+cost)
  // Stable sort preserves the protocol order when all measured criteria tie.
  return candidates.sort((a,b)=>
    (metric==='timely'?b.timely-a.timely:a[metric]-b[metric]) ||
    b.timely-a.timely || a.setup-b.setup || a.p95_flow-b.p95_flow)
}
function explain(rows,metric){
  const best=rows[0], ties=rows.filter(r=>r[metric]===best[metric]).length
  const counts=`${best.timely} of 864 on time · P95 flow ${best.p95_flow} rounds · ${best.setup} setup turns.`
  return counts+(ties>1?' '+ties+' rules tied on '+goals[metric].toLowerCase()+'. The tie-break selects '+title(best)+'.':'')
}
function updateLink(state,anchor){
  const query='?'+new URLSearchParams(state)
  history.replaceState(null,'',query+location.hash)
  $('#share').href=query+'#'+anchor
  return query
}
function ready(id){
  $('#notice').hidden=true
  $('#'+id).hidden=false
  const target=document.getElementById(location.hash.slice(1))
  if (target) target.scrollIntoView()
}
function failed(error){
  console.error(error)
  $('#notice').hidden=false
  $('#notice').innerHTML='Unable to load the comparison. <a href="capacity/summary.csv">Open the results CSV ↓</a>'
}
