'use strict'
const $=s=>document.querySelector(s)
const weekly='https://raw.githubusercontent.com/dmoliveira/agent-swarm-atlas/refs/heads/research-data/changes.json'
const titles={all:'All events',release:'Releases',preview:'Previews',commit:'Commits'}
const tags={release:'Release',preview:'Preview',commit:'Commit'}
const reviewed={'https://github.com/swarm-agent/swarm/releases/tag/v0.2.0':'swarm','https://github.com/framerslab/agentos/releases/tag/v0.28.0':'agentos','https://github.com/code-yeongyu/oh-my-openagent/releases/tag/v5.1.209':'omo'}
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const time=s=>s.slice(0,16).replace('T',' ')
const initial=new URLSearchParams(location.search)
let filter=Object.hasOwn(titles,initial.get('kind'))?initial.get('kind'):'all'
let data,projects,visible
const profiles=x=>projects.get(x.slug)||[]
function validate(rows){
 if(!Array.isArray(rows)||!rows.length)throw Error('No intervals')
 let start='2027-01-01T09:30:00Z'
 for(const row of rows){
  if(row.start!==start||!Date.parse(row.end)||row.end<=start||!Array.isArray(row.missing)||!Number.isInteger(row.total))throw Error('Invalid interval')
  for(const x of row.events){
   if(!(start<x.time&&x.time<=row.end)||!Object.hasOwn(tags,x.kind)||!/^https:\/\/github\.com\/[^/]+\/[^/]+\/(releases\/tag|commit)\//.test(x.url))throw Error('Invalid event')
  }
  start=row.end
 }
 return rows
}
async function read(url){
 const r=await fetch(url,{cache:'no-cache',signal:AbortSignal.timeout(12000)})
 if(!r.ok)throw Error('Feed unavailable')
 return r.json()
}
function render(){
 const period=$('#period').value,category=$('#category').value,q=$('#query').value.trim().toLowerCase()
 const selected=data.filter(d=>!period||d.end===period)
 const events=selected.flatMap(d=>d.events).filter(x=>{
   const ps=profiles(x)
   return (!category||ps.some(p=>p.form===category))&&[x.slug,x.label,x.subject,...ps.flatMap(p=>[p.name,p.stack,p.author_team_and_steward,p.pattern,p.claim])].join(' ').toLowerCase().includes(q)
 }).sort((a,b)=>b.time.localeCompare(a.time))
 visible=events.filter(x=>filter==='all'||x.kind===filter)
 const amount=k=>events.filter(e=>k==='all'||e.kind===k).length
 for(const key of Object.keys(titles)){
  const button=$('[data-kind='+key+']')
  button.setAttribute('aria-pressed',filter===key)
  button.querySelector('strong').textContent=amount(key)
 }
 $('#strip').innerHTML=Object.keys(tags).map(k=>`<span class="${k}" style="flex:${amount(k)}"></span>`).join('')
 const last=selected.at(-1)
 $('#range').textContent=time(selected[0].start)+' → '+time(last.end)+' UTC'
 $('#note').textContent=selected.length+' interval'+(selected.length===1?'':'s')+' · '+(last.total-last.missing.length)+' of '+last.total+' repositories available at the selected cutoff'
 $('#count').textContent=visible.length+' events · '+new Set(visible.map(x=>x.slug)).size+' repositories · newest first'
 $('#export').disabled=!visible.length
 $('#table').hidden=!visible.length
 $('tbody').innerHTML=visible.map(x=>{
   const ps=profiles(x)
   const profile=ps.map(p=>`<a href="./#software/table/desc?item=${encodeURIComponent(p.name)}">${esc(p.name)} →</a>`).join(' · ')
   const version=ps.map(p=>`<a href="${esc(p.update_link)}">${esc(p.version||p.updated)} ↗</a>`).join(' · ')
   const note=reviewed[x.url]
   return `<tr><td>${time(x.time)}<span class="tag ${x.kind}">${tags[x.kind]}</span></td><td>${profile}<small>${esc(x.slug)}</small></td><td><a href="${esc(x.url)}">${esc(x.subject||x.label)} ↗</a>${note?`<a class="read" href="#${note}">Read the review ↓</a>`:''}</td><td>${version||'—'}</td></tr>`
 }).join('')
 const args=new URLSearchParams()
 for(const [key,v] of Object.entries({period,category,q:$('#query').value,kind:filter==='all'?'':filter}))if(v)args.set(key,v)
 const url=location.pathname+(args.size?'?'+args:'')
 history.replaceState(null,'',url+location.hash)
 $('#share').href=url+'#timeline'
}
function show(rows,wanted){
 data=rows
 const options=[new Option('All checks',''),...rows.slice().reverse().map(d=>new Option(time(d.start)+' → '+(d.start.slice(0,10)===d.end.slice(0,10)?d.end.slice(11,16):time(d.end))+' UTC',d.end))]
 $('#period').replaceChildren(...options)
 if(rows.some(d=>d.end===wanted))$('#period').value=wanted
 render()
 $('#timeline').hidden=false
}
function download(){
 const quote=v=>{
   const s=String(v)
   return '"'+(/^\s*[=+@-]/.test(s)?"'":'')+s.replaceAll('"','""')+'"'
 }
 const lines=[['UTC','Type','Repository','Profiles','Tag or commit','Subject','Source','Reviewed versions'],...visible.map(x=>[x.time,x.kind,x.slug,profiles(x).map(p=>p.name).join(' | '),x.label,x.subject||'',x.url,profiles(x).map(p=>p.version||p.updated).join(' | ')])]
 const a=document.createElement('a')
 a.download='atlas-changes.csv'
 a.href=URL.createObjectURL(new Blob([lines.map(row=>row.map(quote).join(',')).join('\r\n')],{type:'text/csv;charset=utf-8'}))
 a.click()
 setTimeout(()=>URL.revokeObjectURL(a.href),10000)
}
async function start(){
 const [fixed,[,directory]]=await Promise.all([read('changes.json'),read('index.json?v=4.1.0')])
 projects=new Map()
 for(const p of directory){
   const key=p.github.slice(19)
   if(!projects.has(key))projects.set(key,[])
   projects.get(key).push(p)
 }
 $('#signals').innerHTML=Object.entries(titles).map(([k,title])=>`<button data-kind="${k}"><strong></strong>${title}</button>`).join('')
 $('#category').replaceChildren(new Option('All categories',''),...[...new Set(directory.map(p=>p.form))].sort().map(k=>new Option(k,k)))
 $('#category').value=initial.get('category')||''
 $('#category').selectedIndex=Math.max(0,$('#category').selectedIndex)
 $('#query').value=initial.get('q')||''
 let touched=false
 const update=()=>{touched=true;render()}
 $('#signals').onclick=e=>{const b=e.target.closest('button');if(b){filter=b.dataset.kind;update()}}
 $('#query').oninput=$('#category').onchange=$('#period').onchange=update
 $('#reset').onclick=()=>{filter='all';$('#period').value=$('#query').value=$('#category').value='';update()}
 $('#export').onclick=download
 const wanted=initial.get('period')
 show(validate(fixed),wanted)
 document.getElementById(location.hash.slice(1))?.scrollIntoView()
 $('#status').textContent='Bundled history · Checking for updates…'
 try{
  const rows=validate(await read(weekly))
  if(rows.at(-1).end<fixed.at(-1).end)throw Error('Stale')
  show(rows,touched?$('#period').value:wanted)
  $('#status').textContent='Weekly feed · Checked through '+time(rows.at(-1).end)+' UTC'
 }catch{
  $('#status').textContent='Bundled history · Weekly feed unavailable or older'
 }
 if(wanted&&$('#period').value!==wanted&&!touched)$('#status').textContent+=' · Requested interval unavailable, showing all checks'
}
start().catch(e=>{console.error(e);$('#status').textContent='Timeline unavailable. The three reviewed releases are below.'})
