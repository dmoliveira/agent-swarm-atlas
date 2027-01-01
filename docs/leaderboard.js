'use strict'
const $=s=>document.querySelector(s)
const names={direct:'Python',langgraph:'LangGraph',workflows:'LlamaIndex'}
const data={}
const read=async name=>{
 const file=await fetch('experiments/'+name+'.csv')
 if(!file.ok)throw Error('Missing summary')
 const [head,...rows]=(await file.text()).trim().split('\n').map(s=>s.trim().split(','))
 return rows.map(values=>Object.fromEntries(head.map((key,i)=>[key,i<2?values[i]:Number(values[i])])))
}
const money=n=>Number.isFinite(n)?'$'+n.toFixed(5):'—'
const rate=n=>(100*n/24).toFixed(1)+'%'
function draw(){
 const model=$('#group').value==='models',metric=$('#metric').value
 const desc=['passed','reliable','unseen'].includes(metric)
 const price=id=>Math.min(10000,Math.max(0,Number($(id).value)||0))
 const protocol=$('#protocol').value, suffix=protocol==='6'?'-audit':''
 $('#denom').textContent=(protocol-1)*24
 $('#raceData').href='experiments/race'+suffix+'.csv'
 $('#modelData').href='experiments/models'+suffix+'.csv'
 const rows=data[$('#group').value+suffix].map(r=>{
  const cost=(r.input*price('#inprice')+r.output*price('#outprice'))/1e6
  const name=model?r.model:names[r.arm]+' × '+r.width
  return {...r,name,price:r.passed?cost/r.passed:Infinity,volume:r.passed?(r.input+r.output)/r.passed:Infinity}
 }).sort((a,b)=>(desc?-1:1)*(a[metric]-b[metric]))
 const fmt=r=>({passed:rate(r.passed),unseen:r.unseen+"/"+((protocol-1)*24),reliable:r.reliable+'/8',price:money(r.price),p95_ms:r.p95_ms+' ms',volume:Number.isFinite(r.volume)?r.volume.toFixed(1):'—'})[metric]
 const top=rows[0],ties=rows.filter(r=>r[metric]===top[metric]).length
 const max=Math.max(0,...rows.map(r=>r[metric]).filter(Number.isFinite))||1
 $('#leader').innerHTML=`<div>${$('#metric').selectedOptions[0].text}<strong>${fmt(top)}</strong></div><div>${desc?'Highest':'Lowest'} · ${ties===1?'one leader':'tied'}<strong>${ties===1?top.name:ties+' runs'}</strong></div>`
 $('#ranking').innerHTML=rows.map(r=>{
  const rank=rows.findIndex(s=>s[metric]===r[metric])+1
  return `<div class="rankline"><span>${rank} · ${r.name}</span><div><i style="width:${Number.isFinite(r[metric])?100*r[metric]/max:0}%"></i></div><span>${fmt(r)}</span></div>`
 }).join('')
 $('#explain').textContent=(model?'Direct Python with one worker. Baseline is Qwen2.5 Coder 1.5B.':'Fixed 1.5B model. Baseline is Python with one worker. LlamaIndex denotes Workflows.')+' '+(desc?'Higher is better.':'Lower is better.')+' Ties use unrounded values.'
 $('#ranked').innerHTML=rows.map(r=>`<tr><td><a href="${model?'repairs.html?protocol='+protocol:'frameworks.html?protocol='+protocol+'&width='+r.width+'&engine='+(r.arm==='direct'?'langgraph':r.arm)}">${r.name} ↗</a></td><td>${r.passed} · ${rate(r.passed)}</td><td>${r.solved}</td><td>${r.sample_only}</td><td>${r.unseen}</td><td>${r.reliable}</td><td>${money(r.price)}</td><td>${Number.isFinite(r.volume)?r.volume.toFixed(1):'—'}</td><td>${r.p50_ms}</td><td>${r.p95_ms}</td><td>+${r.gained} / −${r.lost}</td><td>${r.extra_turns}</td></tr>`).join('')
 $('#scales').innerHTML=(model?['direct']:Object.keys(names)).map(arm=>{
  const series=rows.filter(r=>r.arm===arm).sort((a,b)=>model?parseFloat(a.model)-parseFloat(b.model):a.width-b.width)
  const a=series[0],b=series.at(-1)
  return `<article class="tile"><small>${model?'Model size':names[arm]}</small><h3>${series.map(r=>model?r.model:r.width+'×').join(' → ')}</h3><p>Passes · ${series.map(r=>r.passed).join(' → ')}<br>Median ms · ${series.map(r=>Math.round(r.p50_ms)).join(' → ')}</p><b>${((b.input+b.output)/(a.input+a.output)).toFixed(2)}× total tokens</b></article>`
 }).join('')
}
Promise.all(['models','race','models-audit','race-audit'].map(async key=>{data[key]=await read(key)})).then(()=>{
 document.querySelectorAll('main input,main select').forEach(s=>s.oninput=draw)
 $('#restore').onclick=()=>{for(const s of document.querySelectorAll('main input'))s.value=s.defaultValue;for(const s of document.querySelectorAll('main select'))s.selectedIndex=0;draw()}
 draw()
}).catch(()=>{$('#leader').textContent='Unable to read results. Reload to retry.'})
