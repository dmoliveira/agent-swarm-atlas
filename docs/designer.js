'use strict'
const $=s=>document.querySelector(s)
const defaults=[
 [['Planner','Research','Checks','Editor'],[[0,1],[0,2],[1,3],[2,3]]],
 [['Intake','Draft','Review','Publish'],[[0,1],[1,2],[2,3]]],
 [['Analyst','Critic','Verifier','Judge'],[[0,3],[1,3],[2,3]]],
 [['Worker'],[]]
]
const fields=['prompt','reply','seconds','slots']
const preset=i=>({version:1,nodes:[...defaults[i][0]],edges:[...defaults[i][1]],prompt:600,reply:200,seconds:3,slots:4})
let g=preset(0),selected=0,phase=0,waves=[]
const past=[],future=[]
const esc=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
function schedule(d){
 const done=new Set(),steps=[]
 while(done.size<d.nodes.length){
  const ready=d.nodes.map((_,i)=>i).filter(i=>!done.has(i)&&d.edges.every(([a,b])=>b!==i||done.has(a))).slice(0,d.slots)
  if(!ready.length)throw Error('This handoff creates a cycle. Each worker can run only once.')
  steps.push(ready)
  ready.forEach(i=>done.add(i))
 }
 return steps
}
function validate(d){
 const n=d?.nodes?.length
 if(d?.version!==1||!Array.isArray(d.nodes)||!n||n>12||d.nodes.some(x=>typeof x!=='string'||!x.trim()||x.length>32)||!Array.isArray(d.edges)||d.edges.length>66||d.edges.some(e=>!Array.isArray(e)||e.length!==2||e.some(x=>!Number.isInteger(x)||x<0||x>=n))||new Set(d.edges.map(String)).size!==d.edges.length)throw Error('Invalid version, roles or handoffs.')
 for(const k of fields)if(!Number.isInteger(d[k])||d[k]<1||d[k]>Number($('#'+k).max))throw Error('Use positive whole numbers within the displayed limits.')
 schedule(d)
 return {version:1,nodes:d.nodes,edges:d.edges,...Object.fromEntries(fields.map(k=>[k,d[k]]))}
}
function edit(fn,index=selected){
 try{
  const next=structuredClone(g)
  fn(next)
  const clean=validate(next)
  if(JSON.stringify(clean)!==JSON.stringify(g)){past.push(g);if(past.length>100)past.shift();future.length=0}
  g=clean;selected=index;phase=0
  history.replaceState(null,'',location.pathname)
  $('#status').textContent=''
  draw()
 }catch(e){$('#warning').textContent=e.message;for(const k of fields)$('#'+k).value=g[k]}
}
function selections(){
 const to=$('#to'),old=to.value
 to.replaceChildren()
 g.nodes.forEach((name,i)=>{if(i!==selected)to.add(new Option((i+1)+' · '+name,i))})
 if(old!==''&&+old!==selected&&+old<g.nodes.length)to.value=old
 const linked=g.edges.some(([a,b])=>a===selected&&b===+to.value)
 $('#connect').disabled=!to.value||linked
 $('#disconnect').disabled=!linked
 $('#edges').textContent='Sends to '+(g.edges.filter(([a])=>a===selected).map(([,b])=>g.nodes[b]).join(', ')||'no other worker')
}
function draw(){
 $('#warning').textContent=''
 const n=g.nodes.length
 selected=Math.min(selected,n-1)
 waves=schedule(g)
 $('#undo').disabled=!past.length;$('#redo').disabled=!future.length
 $('#addNode').disabled=n>=12;$('#removeNode').disabled=n===1
 for(const k of fields)$('#'+k).value=g[k]
 $('#node').replaceChildren(...g.nodes.map((name,i)=>new Option((i+1)+' · '+name,i)))
 $('#node').value=selected;$('#role').value=g.nodes[selected];selections()
 const sinks=g.nodes.filter((_,i)=>!g.edges.some(([a])=>a===i))
 $('#valid').textContent=sinks.length===1?'Final answer from '+sinks[0]:sinks.length+' outputs. Connect them to a reviewer for one final answer.'
 $('#plan').replaceChildren(...waves.map((w,i)=>{
  const li=document.createElement('li')
  li.textContent=(i*g.seconds)+'s · '+w.map(x=>g.nodes[x]).join(' + ')
  return li
 }))
 $('#figures').innerHTML=[['Calls',n],['Handoffs',g.edges.length],['Total tokens',n*(g.prompt+g.reply)+g.edges.length*g.reply],['Elapsed',waves.length*g.seconds+'s']].map(([k,v])=>`<div>${k}<strong>${v}</strong></div>`).join('')
 plot()
}
function plot(){
 const svg=$('#canvas'),n=g.nodes.length
 const width=Math.max(210,svg.clientWidth),mobile=width<560||waves.length*74>width
 const coords=[],pad=mobile?34:53
 const cross=mobile?Math.max(width,Math.max(...waves.map(w=>w.length))*44):Math.max(200,Math.max(...waves.map(w=>w.length))*64)
 const axis=mobile?waves.length*97:Math.max(width,1)
 const height=mobile?axis:cross
 svg.setAttribute('viewBox',`0 0 ${mobile?cross:width} ${height}`)
 svg.style.height=height+'px'
 waves.forEach((w,k)=>w.forEach((i,j)=>{
  const a=waves.length===1?axis/2:pad+k*(axis-2*pad)/(waves.length-1)
  const c=(j+.5)*cross/w.length
  coords[i]=mobile?[c,a]:[a,c]
 }))
 const active=waves[phase-1]||[]
 const nodes=coords.map(([x,y],i)=>{
  const text=g.nodes[i],limit=mobile?Math.floor(width/Math.max(...waves.map(w=>w.length))/7):Math.floor(width/waves.length/7)
  const label=limit<4?'#'+(i+1):text.length>limit?text.slice(0,limit-1)+'…':text
  return `<g data-id="${i}" role="button" tabindex="0" aria-label="Worker ${i+1}" transform="translate(${x} ${y})"><title>${esc(text)}</title><circle r="16" fill="${active.includes(i)?'#ffac7c':'#c9e7df'}" stroke="${i===selected?'#ff8051':'#142537'}" stroke-width="3"/><text text-anchor="middle" y="5" fill="#142537">${i+1}</text><text text-anchor="middle" y="31" fill="white" stroke="#142537" stroke-width="3" paint-order="stroke" font-size="12">${esc(label)}</text></g>`
 })
 const paths=g.edges.map(([a,b])=>{
  const [x,y]=coords[a],[u,v]=coords[b]
  const bend=mobile?Math.abs(v-y)>110?36:0:Math.abs(x-u)>width/Math.max(1,waves.length-1)*1.4?-65:0
  const cx=(x+u)/2+(mobile?bend:0),cy=(y+v)/2+(mobile?0:bend)
  const z=Math.atan2(v-cy,u-cx)
  return `<path d="M${x} ${y} Q${cx} ${cy} ${u-23*Math.cos(z)} ${v-23*Math.sin(z)}" fill="none" stroke="${active.includes(a)||a===selected?'#ffa573':'#91b4bc'}" stroke-width="2" marker-end="url(#tip)"/>`
 })
 svg.innerHTML='<defs><marker id="tip" refX="5" refY="3" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#f5ca99"/></marker></defs>'+paths.join('')+nodes.join('')
 svg.querySelectorAll('g').forEach(el=>{
  el.onclick=()=>{selected=+el.dataset.id;draw()}
  el.onkeydown=e=>{if(['Enter',' '].includes(e.key)){e.preventDefault();el.onclick();svg.querySelectorAll('g')[selected].focus()}}
 })
 $('#phase').textContent=phase?'Wave '+phase+' / '+waves.length+' · '+active.map(i=>g.nodes[i]).join(' + '):'Select a worker or step through the waves'
}
$('#step').onclick=()=>{phase=phase%waves.length+1;plot()}
$('#restart').onclick=()=>{phase=0;plot()}
$('#load').onclick=()=>edit(d=>Object.assign(d,preset($('#preset').selectedIndex)),0)
$('#addNode').onclick=()=>edit(d=>d.nodes.push('Worker '+(d.nodes.length+1)),g.nodes.length)
$('#removeNode').onclick=()=>edit(d=>{d.nodes.splice(selected,1);d.edges=d.edges.filter(e=>!e.includes(selected)).map(e=>e.map(i=>i>selected?i-1:i))},0)
$('#rename').onclick=()=>edit(d=>d.nodes[selected]=$('#role').value.trim())
$('#node').onchange=e=>{selected=+e.target.value;draw()}
$('#to').onchange=selections
$('#connect').onclick=()=>edit(d=>d.edges.push([selected,+$('#to').value]))
$('#disconnect').onclick=()=>edit(d=>d.edges=d.edges.filter(([a,b])=>a!==selected||b!==+$('#to').value))
for(const k of fields)$('#'+k).onchange=e=>edit(d=>d[k]=+e.target.value)
for(const [id,src,dst] of [['undo',past,future],['redo',future,past]])$('#'+id).onclick=()=>{dst.push(g);g=src.pop();phase=0;history.replaceState(null,'',location.pathname);$('#status').textContent='';draw()}
$('#save').onclick=()=>{
 const a=document.createElement('a')
 a.href=URL.createObjectURL(new Blob([JSON.stringify(g,null,2)],{type:'application/json'}))
 a.download='swarm-plan.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
}
$('#file').onchange=async e=>{
 const file=e.target.files[0]
 if(!file)return
 try{
  if(file.size>16000)throw Error('File exceeds 16 KB')
  const d=validate(JSON.parse(await file.text()))
  edit(work=>Object.assign(work,d),0)
 }catch(err){$('#warning').textContent='Cannot import. '+err.message}
 e.target.value=''
}
$('#share').onclick=async()=>{
 history.replaceState(null,'','#'+encodeURIComponent(JSON.stringify(g)))
 try{await navigator.clipboard.writeText(location.href);$('#status').textContent='Link copied.'}
 catch{$('#status').textContent='Copy the link from the address bar.'}
}
let error=''
if(location.hash)try{g=validate(JSON.parse(decodeURIComponent(location.hash.slice(1))))}catch{error='Invalid shared design. Loaded the supervisor pattern.'}
draw()
$('#warning').textContent=error
window.addEventListener('resize',plot)
