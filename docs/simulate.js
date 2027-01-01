const $=s=>document.querySelector(s),get=id=>Number($('#'+id).value)
const prices=[
 ['prompt','Input tokens / call',1200,1,1000000,1],['output','Output tokens / call',250,1,100000,1],
 ['inputPrice','Input USD / million',2,0,10000,.01],['cachedPrice','Cached USD / million',.5,0,10000,.01],
 ['outPrice','Output USD / million',8,0,10000,.01],['cache','Cached input %',25,0,100,1],
 ['duration','Seconds / call',3,.1,3600,.1],['failure','Failed attempts %',15,0,100,1],
 ['retry','Max retries',1,0,20,1],['requests','Requests / month',1000,1,10000000,1],
 ['solo','Solo USD / attempt',.02,0,10000,.001],['accept','Solo success %',70,0,100,1]]
$('#prices').innerHTML=prices.map(([id,label,v,min,max,step])=>`<label>${label}<input required id="${id}" type="number" min="${min}" max="${max}" step="${step}" value="${v}"></label>`).join('')
for(let i=1;i<=16;i++)$('#workers').add(new Option(i,i))
$('#workers').value=4
let step=0,timer,frames=[]
const shape=()=>$('#shape').selectedIndex
const central=()=>[0,3].includes(shape())
const range=n=>Array.from({length:n},(_,i)=>i)
function stages(n){
 const ids=range(n)
 if(central())return [ids.map(i=>[n,i]),...ids.map(i=>[[i,n]])]
 if(shape()===1)return ids.slice(1).map(i=>[[i-1,i]])
 return ids.map(i=>ids.filter(j=>j!==i).map(j=>[i,j]))
}
function simulate(n){
 const rounds=get('rounds'),output=get('output'),messages=stages(n).flat().length*rounds
 const calls=(n+Number(central()))*rounds
 const history=[0,n*(rounds-1),n*n*rounds*(rounds-1)/2][$('#memory').selectedIndex]
 const input=get('prompt')*calls+output*(history+messages)
 const cache=get('cache')/100
 const cost=(input*((1-cache)*get('inputPrice')+cache*get('cachedPrice'))+calls*output*get('outPrice'))/1e6
 const fail=get('failure')/100
 const attempts=range(1+get('retry')).reduce((s,i)=>s+fail**i,0)
 const success=1-fail**(get('retry')+1)
 const time=rounds*(shape()===1?n:Math.ceil(n/get('slots'))+Number(central()))*get('duration')
 return {messages,calls,input,total:input+calls*output,time,cost,success,accepted:success?cost*attempts/success:null,monthly:cost*attempts*get('requests')}
}
const money=n=>n==null?'No successes':n.toLocaleString('en-US',{style:'currency',currency:'USD',minimumFractionDigits:2,maximumFractionDigits:6})
const metric=(label,x)=>'<div>'+label+'<strong>'+x+'</strong></div>'
function paint(){
 const n=get('workers'),center=central(),coords=range(n).map(i=>[350+285*Math.sin(2*Math.PI*i/n),175-140*Math.cos(2*Math.PI*i/n)])
 if(center)coords.push([350,175])
 const frame=frames[step],active=frame.flat()
 const label=i=>i===n?(shape()===3?'Board':'Lead'):'W'+(i+1)
 const line=([a,b],lit)=>'<line x1="'+coords[a][0]+'" y1="'+coords[a][1]+'" x2="'+coords[b][0]+'" y2="'+coords[b][1]+'" stroke="'+(lit?'#ff9562':'#38556b')+'" stroke-width="'+(lit?3:1)+'"/>'
 $('#diagram').innerHTML=stages(n).flat().map(e=>line(e,false)).join('')+frame.map(e=>line(e,true)).join('')+coords.map(([x,y],i)=>'<g transform="translate('+x+','+y+')"><circle r="24" fill="'+(active.includes(i)?'#ffad77':'#e6f0ed')+'"/><text text-anchor="middle" y="5" font-size="15">'+label(i)+'</text></g>').join('')
 $('#step').textContent='Round '+(1+Math.floor(step/(frames.length/get('rounds'))))+' · Step '+(step+1)+' / '+frames.length
 $('#route').textContent=frame.length?label(frame[0][0])+' → '+frame.map(e=>label(e[1])).join(', '):'One worker · no peer messages'
}
function stop(){clearInterval(timer);timer=null;$('#play').textContent='Play'}
function refresh(){
 stop()
 const bad=Array.from(document.querySelectorAll('input')).find(x=>!x.value||!x.validity.valid)
 $('#problem').textContent=bad?'Check '+bad.parentNode.textContent+' ('+bad.min+' to '+bad.max+'). Estimates paused.':''
 for(const id of ['play','next','reset'])$('#'+id).disabled=!!bad
 if(bad){for(const s of ['#money','#stats','#breakEven','tbody','#diagram','#route','#step'])$(s).textContent='';return}
 step=0
 const n=get('workers'),s=simulate(n),list=stages(n)
 frames=Array.from({length:get('rounds')},()=>list.length?list:[[]]).flat()
 paint()
 $('#stats').innerHTML=metric('Calls',s.calls)+metric('Messages',s.messages)+metric('Tokens',s.total.toLocaleString())+metric('Attempt',s.time.toFixed(1)+'s')
 $('#money').innerHTML=metric('One attempt',money(s.cost))+metric('One accepted',money(s.accepted))+metric('Monthly spend',money(s.monthly))+metric('Eventual success',(s.success*100).toFixed(1)+'%')
 const need=get('solo')?s.cost*get('accept')/get('solo'):Infinity
 $('#breakEven').textContent=!get('accept')?'No accepted solo runs to compare.':get('solo')===0?'Solo cost is zero.':need>100?'No success rate can match the solo cost per accepted answer.':'Break-even team success per attempt: '+need.toFixed(2)+'%.'
 $('tbody').innerHTML=[...new Set([1,2,4,8,16,n])].sort((a,b)=>a-b).map(i=>{
  const v=simulate(i)
  return '<tr>'+[i===n?i+' ◀':i,v.messages,v.total,v.time.toFixed(1),money(v.accepted),money(v.monthly)].map(s=>'<td>'+s+'</td>').join('')+'</tr>'
 }).join('')
}
$('main').oninput=refresh
$('#next').onclick=()=>{step=(step+1)%frames.length;paint()}
$('#reset').onclick=refresh
$('#play').onclick=()=>{if(timer)return stop();$('#play').textContent='Pause';timer=setInterval(()=>$('#next').click(),800)}
refresh()
