const $=s=>document.querySelector(s)
const labels={solo:'Solo coder',general:'Solo general',peers:'Two peers',lead:'Lead review',mixed:'Mixed models',sequence:'Sequential',reflect:'Reflection',debate:'Debate',tournament:'Tournament',shared:'Shared note',persistent:'Persisted note',worktrees:'Git worktrees',vote4:'Four voters',vote8:'Eight voters',vote16:'Sixteen voters'}
const key=r=>r.task+' · '+(r.repeat+1)
const sum=(a,f)=>a.reduce((n,item)=>n+f(item),0)
const data={}
let intervals
const num=id=>Number($('#'+id).value)
const cost=r=>sum(r.trace,t=>t.input*num('pin')+t.output*num('pout'))/1e6
const over=r=>r.seconds*1000>num('deadline')||r.tokens>num('budget')||cost(r)>num('cap')
const pass=r=>r.outcome==='pass'&&!over(r)
const mode=()=>$('#suite').value
const promptEdit=()=>mode()==='prompt'
const filtered=r=>!$('#layout').value||r.layout===$('#layout').value
function summarize(id){
 const runs=data[promptEdit()?'neutral':mode()].filter(r=>r.arm===id&&filtered(r))
 const ref=data[promptEdit()?'coding':mode()].filter(r=>r.arm===(promptEdit()?id:$('#ref').value)&&filtered(r))
 const pairs=runs.map(r=>[ref.find(b=>key(b)===key(r)),r])
 const times=runs.map(r=>r.seconds*1000).sort((a,b)=>a-b)
 const n=runs.length
 const count=f=>pairs.filter(([a,b])=>f(a,b)).length
 const wins=runs.filter(pass).length
 return {id,n,pairs,wins,gain:count((a,b)=>!pass(a)&&pass(b)),lost:count((a,b)=>pass(a)&&!pass(b)),over:runs.filter(over).length,
  tokens:sum(runs,r=>r.tokens),turns:sum(runs,r=>r.turns),extra:count((a,b)=>b.turns>a.turns&&Number(pass(b))>=Number(pass(a))),
  median:(times[Math.floor((n-1)/2)]+times[Math.floor(n/2)])/2,p95:times[Math.ceil(n*.95)-1],price:wins?sum(runs,cost)/wins:null}
}
function plot(rows,measure,title){
 const maxX=Math.max(...rows.map(r=>r[measure]))*1.1||1
 const maxY=100
 const x=r=>45+340*r[measure]/maxX,y=r=>220-190*r.wins/r.n
 const points=rows.map((r,i)=>[r,i]).sort(([r])=>r.id===$('#arm').value?1:-1).map(([r,i])=>{
  const selected=r.id===$('#arm').value
  return `<circle data-arm="${r.id}" cx="${x(r)}" cy="${y(r)}" r="${selected?9:6}" stroke="white" fill="${selected?'#db4e1d':'#1c5265'}" opacity="${selected?1:.78}"><title>${labels[r.id]} · ${r.wins}/${r.n} · ${r[measure].toFixed(2)}</title></circle>`
 }).join('')
 const ticks=[0,25,50,75,100].map(v=>`<path d="M45 ${220-v*1.9}h340" stroke="#d9d6cd"/><text x="3" y="${225-v*1.9}">${v}%</text>`).join('')
 return `<section class="tile"><div class="num">Pass rate vs ${title}</div><svg viewBox="0 0 420 256" style="width:100%" font-size="13" fill="#142537" role="img" aria-label="Pass rate versus ${title}">${ticks}<text x="45" y="245">0</text><text x="215" text-anchor="middle" y="245">${(maxX/2).toFixed(1)}</text><text x="385" y="245" text-anchor="end">${maxX.toFixed(1)}</text>${points}</svg><p class="fine">Orange · ${labels[$('#arm').value]}. Points can overlap. Use the strategy table for exact values.</p></section>`
}
function render(){
 const bad=[...document.querySelectorAll('input')].some(x=>!x.value||!x.validity.valid)
 if(bad){$('#delta').textContent='Check the budget fields. Each value must be nonnegative and both time and token limits must be positive.';for(const id of ['plots','scores','traces','curve'])$('#'+id).replaceChildren();return}
 const rows=Array.from($('#arm').options,o=>summarize(o.value)),a=rows.find(r=>r.id===$('#arm').value)
 $('#scaling').hidden=mode()!=='local'
 if(mode()==='local'){
  const series=['solo','peers','vote4','vote8','vote16'].map(id=>rows.find(r=>r.id===id))
  $('#curve').innerHTML=series.map((r,i)=>'<div class="scale-row"><b>'+2**i+'×</b><div><span style="width:'+100*r.wins/r.n+'%"></span><span style="width:'+100*r.tokens/series[4].tokens+'%"></span></div><small>'+r.wins+'/'+r.n+' · '+r.tokens.toLocaleString()+'</small></div>').join('')
 }
 const paid=rows.filter(r=>r.price!==null)
 $('#plots').innerHTML=(paid.some(r=>r.id===a.id)?plot(paid,'price','USD per pass'):'<div class="tile">No accepted results for this strategy. Cost per pass is undefined.</div>')+plot(rows,'median','median ms')
 $('#delta').innerHTML='<b>'+labels[a.id]+' vs '+(promptEdit()?'same strategy with examples':labels[$('#ref').value])+'</b><p>'+a.wins+' of '+a.n+' passed · '+a.gain+' gained · '+a.lost+' lost · '+a.extra+' extra-turn flags. Cost plots omit strategies with zero passes.</p>'
 const ci=intervals[mode()][a.id]
 if(a.n===18&&(promptEdit()||$('#ref').value==='solo')&&!rows.some(r=>r.over)&&!a.pairs.some(([b])=>over(b))){
   $('#delta').innerHTML+='<p>Paired change '+((a.gain-a.lost)*100/18).toFixed(1)+' percentage points · 95% task bootstrap range '+ci[0]+' to '+ci[1]+' points.</p>'
 }
 $('#scores').innerHTML=rows.map(r=>'<tr><td><button data-arm="'+r.id+'" aria-pressed="'+(a.id===r.id)+'">'+labels[r.id]+'</button></td>'+[r.wins+'/'+r.n,r.gain+' / '+r.lost,r.over,r.tokens,r.turns,r.extra,r.median.toFixed(2),r.p95.toFixed(2),r.price===null?'—':r.price.toFixed(6)].map(v=>'<td>'+v+'</td>').join('')+'</tr>').join('')
 $('#traces').replaceChildren()
 for(const [b,r] of a.pairs){
   const details=document.createElement('details'),title=document.createElement('summary'),pre=document.createElement('pre')
   const mark=x=>over(x)?'over budget':x.outcome
   title.textContent=key(r)+' · '+mark(b)+' → '+mark(r)+' · '+r.tokens+' tokens'
   if(pass(b)!==pass(r))title.style.color=pass(r)?'#106550':'#ad3816'
   else title.style.color='#142537'
   pre.textContent=JSON.stringify({baseline:b,candidate:r},null,2)
   details.append(title,pre);$('#traces').append(details)
 }
}
function load(){
 const suite=mode()
 const ids=Object.keys(labels).filter(id=>data[promptEdit()?'neutral':suite].some(r=>r.arm===id))
 for(const id of ['arm','ref'])$('#'+id).replaceChildren(...ids.map(k=>new Option(labels[k],k)))
 $('#arm').value=suite==='local'?'vote16':promptEdit()?'solo':'peers'
 $('#ref').disabled=promptEdit()
 $('#design').textContent={local:'Four choices, one generated token per call. Plurality ties use the first reply. In this suite lead means a reviewer and general means Qwen Instruct.',coding:'The model writes two expressions with example syntax in the prompt. Lead means a helper writes one function and the lead sees it before writing the second.',neutral:'The same coding tasks with example answers removed. Time and usage include the same deterministic evaluation.',prompt:'Each strategy is compared to itself. The candidate omits format examples. The baseline includes them.'}[suite]
 reset()
}
function reset(){
 $('#budget').value=mode()==='local'?4096:512
 for(const id of ['deadline','pin','pout','cap'])$('#'+id).value=$('#'+id).defaultValue
 render()
}
Promise.all(['coding','neutral','local'].map(async n=>{
 const res=await fetch('runs/'+n+'.jsonl')
 if(!res.ok)throw Error('Missing traces')
 data[n]=(await res.text()).trim().split('\n').map(s=>JSON.parse(s))
})).then(async()=>{
 intervals=await (await fetch('runs/intervals.json')).json()
 load()
 $('main').oninput=e=>e.target.id==='suite'?load():render()
 $('main').onclick=e=>{if(e.target.dataset.arm){$('#arm').value=e.target.dataset.arm;render()}}
 $('#reset').onclick=reset
}).catch(()=>$('#design').textContent='Unable to display trials. Download the raw logs below.')
