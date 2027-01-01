'use strict'
const $=s=>document.querySelector(s)
let feed
const url='https://raw.githubusercontent.com/dmoliveira/agent-swarm-atlas/refs/heads/research-data/radar.json'
const elem=(tag,text)=>Object.assign(document.createElement(tag),{textContent:text})
function render(){
 const mode=$('#kind').value,search=$('#query').value.toLowerCase().trim()
 const rows=mode==='papers'?feed.papers.map(p=>[p.date,p.title,p.authors.join(', '),'https://arxiv.org/abs/'+p.key]):feed.repos.map(r=>{
  const m=r.metadata,rel=m?.latestRelease
  if(mode==='releases')return rel?[rel.publishedAt?.slice(0,10),r.slug,rel.tagName,rel.url]:null
  return [m?.pushedAt?.slice(0,10),r.slug,!m?'Unavailable':m.isArchived?'Archived':'Last push','https://github.com/'+r.slug]
 })
 const list=rows.filter(r=>r&&r.join(' ').toLowerCase().includes(search)).sort((a,b)=>(b[0]||'').localeCompare(a[0]||''))
 $('#found').textContent=list.length+' matches · newest first'
 $('#feed').replaceChildren(...list.map(([day,title,detail,href])=>{
  const tile=document.createElement('article')
  tile.className='tile'
  const link=elem('a',title+' ↗')
  if(/^https:\/\/(github\.com|arxiv\.org)\//.test(href))link.href=href
  const h=elem('h3','')
  h.append(link)
  tile.append(elem('small',day||'Date unavailable'),h,elem('p',detail))
  return tile
 }))
}
async function load(){
 $('#refresh').disabled=true
 try{
  for(const path of ['radar.json',url]){
   let source=path===url?'Weekly feed':'Bundled snapshot'
   try{
    const r=await fetch(path,{signal:AbortSignal.timeout(8000),cache:'no-cache'})
    if(!r.ok)throw Error()
    const next=await r.json()
    if(next.schema!==1||!next.repos?.length||!next.papers?.length||!Date.parse(next.updated))throw Error()
    if(feed&&Date.parse(next.updated)<Date.parse(feed.updated))continue
    const old=feed
    feed=next
    try{render()}catch{feed=old;throw Error()}
   }catch{
    if(!feed)continue
    source='Last available snapshot · refresh unavailable'
   }
   $('#pulse').textContent=source+' · '+feed.updated.slice(0,16).replace('T',' ')+' UTC · '+feed.papers.length+' papers · '+feed.repos.length+' repositories'
  }
  if(!feed)$('#pulse').textContent='No snapshot available. Refresh to retry.'
 }finally{$('#refresh').disabled=false}
}
$('#kind').onchange=$('#query').oninput=()=>{if(feed)render()}
$('#refresh').onclick=load
load()
