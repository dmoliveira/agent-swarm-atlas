'use strict'
const text = (selector,s) => { $(selector).textContent=s }
function graph(layers){
  const nodes=layers.flat(), edges=[]
  let start=0
  for (let i=1;i<layers.length;i++){
    const before=layers[i-1].length
    for(let a=0;a<before;a++) for(let b=0;b<layers[i].length;b++)
      edges.push([start+a,start+before+b])
    start+=before
  }
  return {version:1,nodes,edges,prompt:600,reply:200,seconds:3,slots:5}
}
// The arrowheads connect each stage to all inputs of the next stage.
function diagram(layers,g){
  const vertical=$('#diagram').clientWidth<layers.length*113
  const width=vertical?280:Math.max(460,130*layers.length),height=vertical?layers.length*74:208
  const coords=layers.flatMap((names,i)=>names.map((_,j)=>vertical
    ? [width*(j+.5)/names.length,74*i+37]
    : [width*(i+.5)/layers.length,height*(j+.5)/names.length]))
  const edges=g.edges.map(([a,b])=>{
    const [x,y]=coords[a],[u,v]=coords[b]
    const path=vertical
      ? `M${x} ${y+18} C${x} ${y+37} ${u} ${v-37} ${u} ${v-22}`
      : `M${x+49} ${y} C${(x+u)/2} ${y} ${(x+u)/2} ${v} ${u-54} ${v}`
    return `<path d="${path}" fill="none" stroke="#b3ced1" stroke-width="2" marker-end="url(#tip)"/>`
  }).join('')
  const nodes=g.nodes.map((name,i)=>{
    const [x,y]=coords[i],fill=i===0?'#ffb58b':i===coords.length-1?'#93e1c9':'#f9f5e8'
    return `<g transform="translate(${x} ${y})"><rect x="-49" y="-18" width="98" height="36" rx="7" fill="${fill}"/><text y="5" text-anchor="middle" font-family="Arial,sans-serif" font-weight="bold" font-size="13" fill="#142537">${name}</text></g>`
  }).join('')
  $('#diagram').innerHTML=`<svg viewBox="0 0 ${width} ${height}" aria-hidden="true"><defs><marker id="tip" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0 0L5 2.5L0 5Z" fill="#b3ced1"/></marker></defs>${edges}${nodes}</svg>`
  $('#diagram').setAttribute('aria-label',layers.map(l=>l.join(' and ')).join(' then '))
}
function link(to,label){
  const a=document.createElement('a')
  a.href=to
  a.textContent=label
  return a
}
async function startGuide(){
  const [routes,[patterns,projects],data]=await Promise.all([read('guide'),read('index'),read('capacity/summary')])
  for(const [id,t] of Object.entries(routes)) $('#task').add(new Option(t.label,id))
  restore(['task',...fields])
  function choices(){
    const route=routes[selected('task')]
    text('#follow span',route.question)
    $('#follow').hidden=!route.question
    $('#settings').hidden=!!route.question
    $('#path').replaceChildren(...Object.entries(route.paths).map(([id,p])=>new Option(p.label,id)))
  }
  choices()
  restore(['path'])
  let current,blob
  function show(){
    const task=selected('task'), path=selected('path'), t=routes[task], route=t.paths[path]
    const tools=task==='tools', settings=setting()
    const plan=graph(route.layers)
    const state=tools?{task,...settings}:{task,path}
    const rows=tools?rank(data,settings):[], best=rows[0]
    const lab=tools?'capacity.html?'+new URLSearchParams({...settings,rule:best.rule==='pin'?'adaptive':best.rule})+'#compare':route.lab
    const finding=tools?title(best)+' ranked first. '+explain(rows,settings.metric):route.finding
    const query=updateLink(state,'guide')
    text('#badge',tools?'Scheduling simulation · '+title(best):'Suggested design · '+route.label)
    text('#routeName',route.title)
    text('#advice',route.advice+(tools?' '+rules[best.rule][1]:''))
    current=()=>diagram(route.layers,plan)
    current()
    $('#edit').href='designer.html#'+encodeURIComponent(JSON.stringify(plan))
    text('#kind','01 / '+route.kind)
    text('#finding',finding)
    text('#caveat',route.limit)
    text('#trial',route.trial)
    $('#evidence').href=lab
    const topics=t.topics.map(id=>patterns.find(p=>+p.id===id))
    $('#techniques').replaceChildren(...topics.map(p=>link('results.html#result-'+p.id,p.technique+' →')))
    const shortlist=t.projects.map(name=>projects.find(p=>p.name===name)).sort((a,b)=>b.record.localeCompare(a.record))
    $('#compareTools').href='compare.html?'+new URLSearchParams(shortlist.map(p=>['pick',p.name]))
    $('#shortlist').replaceChildren(...shortlist.map(p=>{
      const card=document.createElement('article')
      card.className='tile'
      const add=(tag,...parts)=>{
        const el=document.createElement(tag)
        el.append(...parts)
        card.append(el)
      }
      add('small',p.stack+' · '+p.record)
      add('h3',link(p.github,p.name+' ↗'))
      add('div',link(p.license_link,p.license),' · '+p.cost)
      add('p',p.claim)
      add('p',p.how_to_use)
      add('div',link(p.guide,'Guide ↗'),' · ',link(p.update_link,'Update ↗'))
      return card
    }))
    const payload={...plan,url:new URL(query,location.href).href,task:t.label,settings:state,route,
      schedule:best,alternatives:rows.slice(1),finding,lab:new URL(lab,location.href).href,
      projects:shortlist.map(({name,license,cost,github,guide,how_to_use,updated})=>({name,license,cost,github,guide,how_to_use,updated})),
      techniques:topics.map(({technique,url,github})=>({technique,url,github})),
      scope:'Editorial architecture and library choices. Tool schedules use simulated workloads. Designer costs are examples.'}
    if(blob)URL.revokeObjectURL(blob)
    blob=URL.createObjectURL(new Blob([JSON.stringify(payload,null,2)],{type:'application/json'}))
    $('#planFile').href=blob
  }
  $('#task').onchange=()=>{choices();show()}
  for(const id of ['path',...fields]) $('#'+id).onchange=show
  $('#reset').onclick=()=>location.assign('guide.html')
  $('#guide').hidden=false
  show()
  new ResizeObserver(()=>current()).observe($('#diagram'))
  ready('guide')
}
startGuide().catch(failed)
