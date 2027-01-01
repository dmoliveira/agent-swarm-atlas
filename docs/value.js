'use strict'
const $=id=>document.getElementById(id)
const names={fifo:'FIFO',due:'Deadline',reachable:'Reachable due',short:'Shortest',priority:'Priority',value:'Value per turn',correct:'Corrected',reserve:'Reserve two'}
const rules={
  fifo:'Serve jobs in release order.',
  due:'Serve the earliest deadline first, even after it passes.',
  reachable:'Serve jobs that could still meet their deadline with uninterrupted service first. Keep each group in deadline order.',
  short:'Serve the job with the fewest predicted turns left.',
  priority:'Serve high-value work before standard jobs, in deadline order within each class.',
  value:'Estimate the points if the job ran uninterrupted, then divide by predicted turns left. Serve the highest ratio first.',
  correct:'Use Value per turn after adjusting forecasts by the average error of the last 12 completed jobs. Round to the nearest turn and cap the adjustment at three in either direction.',
  reserve:'Use Corrected. From round 81, protect up to two slots for jobs released by round 80. They can take more slots in the regular order.'
}
const signals={drift:'Drift',jitter:'Jitter',blind:'Fixed guess',exact:'Perfect'}
const profiles={dip:'Dip',flat:'Steady',outage:'Outage'}
const signalText={
  drift:'Each forecast starts with a random error of up to two turns. From round 41, subtract another three turns.',
  jitter:'Add a random integer from −2 to +2 turns to every forecast.',
  blind:'Each job starts with the same five-turn forecast.',
  exact:'The scheduler sees the actual length of each job at release. This is a diagnostic control.'
}
const defaults={estimate:'drift',capacity:'dip',policy:'correct',reference:'value',weight:'4',grace:'12',batch:'9',job:'72',metric:'points'}
const number=(x,d=2)=>x.toLocaleString('en-US',{maximumFractionDigits:d})
const signed=x=>Math.abs(x)<1e-8?'0':(x>0?'+':'−')+number(Math.abs(x))
const display=x=>number(x)+'×'
const point=(row,w)=>row.std+row.hi*w
const difference=(a,b)=>({std:a.std-b.std,hi:a.hi-b.hi})
const key=(signal,cap,policy)=>[signal,cap,policy].join('/')
const arrow=route=>route[0]+' → '+route[1]
function predicted(j,s){
  if(s==='blind')return 5
  if(s==='exact')return j.work
  return Math.max(1,j.work+j.noise-(s==='drift'&&j.start>40?3:0))
}
function credit(delay,grace){
  return delay<=0?1:grace?Math.max(0,1-delay/grace):0
}
function indexRuns(spec,data){
  const byKey=new Map()
  for(const row of data.summary){
    const id=key(row.estimate,row.capacity,row.policy),logs=data.logs[id]
    const late=logs.map((run,b)=>{
      const jobs=spec.assignments[b],delay=new Int16Array(jobs.length)
      run.forEach((picks,t)=>{for(const i of picks)delay[i]=t+1-jobs[i].due})
      return delay
    })
    byKey.set(id,{...row,logs,late})
  }
  return byKey
}
// Group earned credit by class before applying the visitor's weight.
function reprice(rows,spec,grace){
  for(const row of rows.values()){
    row.hi=0
    row.std=0
    row.zero=0
    row.seeds=row.late.map((delays,b)=>{
      let hi=0,std=0
      const div=grace||1
      for(let i=0;i<delays.length;i++){
        const units=delays[i]<=0?div:Math.max(0,grace-delays[i])
        if(!units)row.zero++
        if(spec.assignments[b][i].high)hi+=units
        else std+=units
      }
      row.hi+=hi
      row.std+=std
      return {std:std/div,hi:hi/div}
    })
    row.std/=grace||1
    row.hi/=grace||1
    if(grace===12 && Math.round(12*point(row,4))!==row.points_twelfths)throw Error('Score mismatch')
  }
}
function moves(a,b){
  const gain=[],loss=[]
  a.late.forEach((delays,batch)=>delays.forEach((v,i)=>{
    const other=b.late[batch][i]
    if(v<=0&&other>0)gain.push([batch,i])
    if(v>0&&other<=0)loss.push([batch,i])
  }))
  return {gain,loss}
}
function plot(diff,w){
  const svg=$('line'),W=Math.max(215,Math.round(svg.getBoundingClientRect().width)),H=184
  const left=56,right=W-16,top=14,bottom=H-28
  const lo=Math.min(0,point(diff,1),point(diff,8)),hi=Math.max(0,point(diff,1),point(diff,8))
  const pad=Math.max(1,(hi-lo)*.13),max=hi+pad,min=lo-pad
  const X=v=>left+(v-1)*(right-left)/7,Y=v=>bottom-(v-min)*(bottom-top)/(max-min)
  const zero=Y(0),win='#8be6c6',lose='#ffb088',x=X(w),y=Y(point(diff,w))
  const line=(x1,y1,x2,y2,c,width=1,dash='')=>'<line x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'" stroke="'+c+'" stroke-width="'+width+'" stroke-dasharray="'+dash+'"/>'
  const label=(x,y,s,anchor='end')=>'<text x="'+x+'" y="'+y+'" text-anchor="'+anchor+'" font-size="12" fill="#dce6ed">'+s+'</text>'
  svg.setAttribute('viewBox','0 0 '+W+' '+H)
  svg.setAttribute('aria-label','Point difference from '+signed(point(diff,1))+' at equal weights to '+signed(point(diff,8))+' at eight times. Selected difference '+signed(point(diff,w))+'.')
  let paths=''
  for(const v of [max,0,min]){
    paths+=line(left,Y(v),right,Y(v),v===0?'#d4dfe9':'#496074',1,v===0?'':'3 4')
    paths+=label(left-8,Y(v)+4,v===0?'0':signed(Math.abs(v)>10?Math.round(v):+v.toFixed(1)))
  }
  const cut=diff.hi?Math.min(8,Math.max(1,-diff.std/diff.hi)):8
  for(const [l,r] of [[1,cut],[cut,8]]){
    if(l===r)continue
    const xl=X(l),xr=X(r),yl=Y(point(diff,l)),yr=Y(point(diff,r)),color=point(diff,(l+r)/2)>=0?win:lose
    paths+='<polygon points="'+xl+','+zero+' '+xl+','+yl+' '+xr+','+yr+' '+xr+','+zero+'" fill="'+color+'" opacity=".12"/>'
    paths+=line(xl,yl,xr,yr,color,3)
  }
  for(const i of (W<350?[1,2,4,6,8]:[1,2,3,4,5,6,7,8]))paths+=label(X(i),H-6,i+'×','middle')
  svg.innerHTML=paths+line(x,top,x,bottom,'#f8f6ec',1,'3 3')+'<circle cx="'+x+'" cy="'+y+'" r="6" fill="#fffdf7" stroke="#142537" stroke-width="2"/>'
  const edge=-diff.std/diff.hi
  $('breakEven').textContent=(!diff.hi&&!diff.std)?'Both schedules tie at every weight.':edge>=1&&edge<=8?'Equal points at '+display(edge)+'. '+(diff.hi>0?'Higher':'Lower')+' weights favor the selected schedule.':(point(diff,4)>0?'Selected schedule leads':'Reference leads')+' across all weights shown.'
}
function timeline(row,b,i,group){
  const log=row.logs[b],job=group[i],hits=[],served=Array(group.length).fill(0),observed=[]
  let fix=0
  log.forEach((picks,t)=>{
    if(!hits.length&&picks.includes(i)&&['correct','reserve'].includes(row.policy)&&observed.length){
      const sample=observed.slice(-12),mean=sample.reduce((x,y)=>x+y,0)/sample.length
      const floor=Math.floor(mean),rounded=mean-floor===.5?floor+(Math.abs(floor)%2):Math.round(mean)
      fix=Math.min(3,Math.max(-3,rounded))
    }
    for(const n of picks){
      if(n===i)hits.push(t+1)
      if(++served[n]===group[n].work)observed.push(served[n]-predicted(group[n],row.estimate))
    }
  })
  return {hits,fix,name:names[row.policy],uses:['correct','reserve'].includes(row.policy)}
}
function start(spec,data){
  const rows=indexRuns(spec,data)
  const params=new URLSearchParams(location.search)
  const s={...defaults}
  const add=(k,v,text)=>$(k).add(new Option(text,v))
  for(const p of spec.rules){
    for(const field of ['policy','reference'])add(field,p,names[p])
    $('rules').insertAdjacentHTML('beforeend','<p><b>'+names[p]+'</b> · '+rules[p]+'</p>')
  }
  for(const [p,v] of Object.entries(spec.slots))add('capacity',p,profiles[p]+' · '+v.join('/'))
  for(const signal of spec.estimates)add('estimate',signal,signals[signal])
  spec.seeds.forEach((seed,i)=>add('batch',i+1,(i+1)+' · seed '+seed))
  function jobs(){
    $('job').replaceChildren()
    spec.assignments[s.batch-1].forEach((j,i)=>add('job',i+1,(i+1)+' · '+arrow(j.route)+' · '+(j.high?'High':'Standard')))
  }
  jobs()
  for(const k of Object.keys(s)){
    const value=params.get(k)
    if(k==='weight'){
      if(+value>=1&&+value<=8)s[k]=String(Math.round(+value*10)/10)
    }else if([...$(k).options].some(o=>o.value===value))s[k]=value
  }
  let a,b,selected,change
  const w=()=>+s.weight
  const get=p=>rows.get(key(s.estimate,s.capacity,p))
  const docLink=()=>{
    const url=new URL(location.href)
    for(const [k,v] of Object.entries(s)){
      if(v===defaults[k])url.searchParams.delete(k)
      else url.searchParams.set(k,v)
    }
    for(const [id,anchor] of [['share','lab'],['jobLink','trace'],['matrixLink','matrix']]){
      const address=new URL(url)
      address.hash=anchor
      $(id).href=address.href
    }
    history.replaceState(null,'',url)
  }
  function top(){
    const total=1680+840*w(),delta=point(selected,w())
    $('price').textContent=display(w())
    $('pair').textContent=names[a.policy]+' vs '+names[b.policy]
    $('delta').textContent=signed(delta)
    $('delta').className=delta<0?'negative':''
    $('score').textContent=number(point(a,w()))+' vs '+number(point(b,w()))+' out of '+number(total)+' possible points.'
    $('tally').innerHTML='<div><strong>'+signed(a.on_time-b.on_time)+'</strong>deadlines met</div><div><strong>'+signed(a.median_clear-b.median_clear)+'</strong>rounds to clear old jobs</div>'
    $('assumption').textContent='A standard job earns 1 point. A high-value job earns '+number(w())+(w()===1?' point.':' points.')+(+s.grace?' Each round late removes 1/'+s.grace+' of its full value until zero.':' Late jobs earn zero.')
    $('context').textContent=signalText[s.estimate]+' Estimates never fall below one turn. '+names[a.policy]+' · '+rules[a.policy]
    plot(selected,w())
  }
  function breakdown(){
    const tile=(title,note,main,detail)=>'<article class="tile"><small>'+title+'</small><h3>'+main+'</h3><p>'+note+'</p><b>'+detail+'</b></article>'
    const cohort=(field,title,size,diff)=>tile(title,number(a[field])+' vs '+number(b[field])+' on time out of '+number(size)+'.',signed(a[field]-b[field])+' deadlines',signed(diff)+' points')
    $('classes').innerHTML=cohort('high_on_time','High value',840,selected.hi*w())+cohort('standard_on_time','Standard',1680,selected.std)+
      tile('Recovery','Old jobs cleared in '+number(a.median_clear)+' vs '+number(b.median_clear)+' rounds at the median.',signed(a.median_clear-b.median_clear)+' rounds',signed(a.final_group_on_time-b.final_group_on_time)+' final-group deadlines')
    const diffs=a.seeds.map((v,i)=>point(difference(v,b.seeds[i]),w()))
    const max=Math.max(1,...diffs.map(Math.abs)),plus=diffs.filter(d=>d>1e-8).length,minus=diffs.filter(d=>d< -1e-8).length
    $('seedResult').textContent=plus+' assignments earned more points, '+(20-plus-minus)+' tied and '+minus+' earned fewer. Select one to inspect a job below.'
    $('seeds').innerHTML=diffs.map((v,i)=>{
      const d=Math.abs(v)<1e-8?0:v,pos=d<0?'loss':d===0?'tie':'win',height=Math.max(2,Math.abs(d)*36/max)
      return '<button data-seed="'+(i+1)+'" aria-pressed="'+(+s.batch===i+1)+'" aria-label="Assignment '+(i+1)+', '+signed(d)+' points"><span class="bar"><span class="'+pos+'" style="height:'+height+'px"></span></span><span>'+(i+1)+'</span><b>'+signed(d)+'</b></button>'
    }).join('')
    const interval=data.contrasts[a.policy+' vs '+b.policy]
    $('interval').textContent=(interval&&s.estimate==='drift'&&s.capacity==='dip'&&w()===4&&+s.grace===12?
      '95% bootstrap interval for the total point difference across 20 assignments, '+interval.interval_95.map(x=>signed(x)).join(' to ')+'. We resampled whole assignments 10,000 times. ':'')+
      'Each bar pairs the same 126 jobs under both schedules. Bars share a scale within this comparison.'
  }
  function table(){
    const ordered=spec.rules.map(get).sort((x,y)=>point(y,w())-point(x,w()))
    $('scores').tBodies[0].innerHTML=ordered.map(r=>{
      const m=moves(r,b)
      const cells=[point(r,w()),r.on_time,r.high_on_time,r.standard_on_time,r.final_group_on_time,number(m.gain.length)+' / '+number(m.loss.length),r.zero,r.median_clear,r.p95_flow,r.worst_gap,r.unfinished_120]
      return '<tr class="'+(r===a?'active':r===b?'ref':'')+'"><td><button data-rule="'+r.policy+'" aria-pressed="'+(r===a)+'">'+names[r.policy]+'</button></td>'+cells.map(v=>'<td>'+(typeof v==='number'?number(v):v)+'</td>').join('')+'</tr>'
    }).join('')
  }
  function receipt(){
    const batch=s.batch-1,i=s.job-1,group=spec.assignments[batch],j=group[i],guess=predicted(j,s.estimate)
    const pair=[a,b].map(row=>timeline(row,batch,i,group))
    const last=Math.max(j.due,...pair.map(t=>t.hits.at(-1)))
    const step=100/(last-j.start+1)
    const lanes=pair.map(({hits,fix,name,uses})=>{
      const end=hits.at(-1),late=end-j.due,points=credit(late,+s.grace)*(j.high?w():1)
      const bars=hits.map(t=>'<span style="left:'+((t-j.start)*step)+'%;width:'+step+'%" title="Round '+t+'"></span>').join('')
      return '<div class="lane"><div class="heading"><strong>'+name+'</strong><span>R'+end+' · '+(late>0?late+' late':'on time')+' · '+number(points)+' pts</span></div><div class="ticks">'+bars+'<span class="due" style="left:'+((j.due-j.start+1)*step)+'%"></span></div><p>Turns · '+hits.join(', ')+(uses?' &nbsp; / &nbsp; Adjustment at first service '+signed(fix):'')+'</p></div>'
    }).join('')
    $('receipt').innerHTML='<small>Assignment '+s.batch+' / Job '+s.job+' · '+(j.high?'High value':'Standard')+'</small><h3>'+arrow(j.route)+' · '+guess+' predicted, '+j.work+' actual turns</h3><p>Released R'+j.start+' · Due R'+j.due+' · Both timelines run through R'+last+'. Each block marks one turn. The vertical line marks the deadline.</p>'+lanes
    for(const sign of ['gain','loss']){
      $(sign).disabled=!change[sign].length
      $(sign).textContent='Next '+sign+' ('+number(change[sign].length)+')'
    }
  }
  function grid(){
    const count={good:0,bad:0,tie:0}
    const pricing=s.metric==='points'
    const lower=s.metric==='median_clear'
    let html='<span>Estimate</span>'+Object.keys(spec.slots).map(k=>'<strong>'+profiles[k]+'</strong>').join('')
    for(const e of spec.estimates){
      html+='<strong>'+signals[e]+'</strong>'
      for(const cap of Object.keys(spec.slots)){
        const x=rows.get(key(e,cap,s.policy)),y=rows.get(key(e,cap,s.reference))
        const value=pricing?point(difference(x,y),w()):x[s.metric]-y[s.metric]
        const cls=Math.abs(value)<1e-8?'tie':(lower?value<0:value>0)?'good':'bad'
        count[cls]++
        html+='<button data-setting="'+e+'-'+cap+'" class="'+cls+'" aria-pressed="'+(x===a)+'" aria-label="'+signals[e]+', '+profiles[cap]+', '+signed(value)+'">'+signed(value)+'</button>'
      }
    }
    $('grid').innerHTML=html
    $('spread').textContent=names[s.policy]+' vs '+names[s.reference]+' · '+count.good+' better, '+count.tie+' tied and '+count.bad+' worse. '+(lower?'Fewer rounds are better.':'Higher values are better.')+' Green favors the selected schedule.'
  }
  function render(patch){
    const oldBatch=s.batch,first=!a,oldGrace=s.grace
    Object.assign(s,patch)
    if(first||oldBatch!==s.batch)jobs()
    for(const k of Object.keys(s))$(k).value=s[k]
    if(first||s.grace!==oldGrace)reprice(rows,spec,+s.grace)
    a=get(s.policy)
    b=get(s.reference)
    selected=difference(a,b)
    change=moves(a,b)
    top()
    breakdown()
    table()
    receipt()
    grid()
    docLink()
  }
  for(const field of Object.keys(s)){
    $(field).addEventListener(field==='weight'?'input':'change',e=>render({[field]:e.target.value}))
  }
  $('line').onclick=e=>{
    const bounds=$('line').getBoundingClientRect()
    const at=1+7*(e.clientX-bounds.left-56)/(bounds.width-72)
    render({weight:String(Math.max(1,Math.min(8,Math.round(at*10)/10)))})
  }
  $('swap').onclick=()=>render({policy:s.reference,reference:s.policy})
  $('reset').onclick=()=>render(defaults)
  $('scores').onclick=e=>{
    const rule=e.target.dataset.rule
    if(!rule)return
    render({policy:rule})
    $('scores').querySelector('[data-rule="'+rule+'"]').focus({preventScroll:true})
  }
  $('grid').onclick=e=>{
    if(!e.target.dataset.setting)return
    const [estimate,capacity]=e.target.dataset.setting.split('-')
    render({estimate,capacity})
    $('lab').scrollIntoView()
  }
  function focusJob(pair){
    render({batch:String(pair[0]+1),job:String(pair[1]+1)})
  }
  $('seeds').onclick=e=>{
    const target=e.target.closest('button')
    if(!target)return
    const batch=+target.dataset.seed-1
    focusJob([...change.gain,...change.loss].find(v=>v[0]===batch)||[batch,0])
    $('job').focus({preventScroll:true})
    $('trace').scrollIntoView()
  }
  for(const kind of ['gain','loss']){
    $(kind).onclick=()=>{
      const pairs=change[kind]
      focusJob(pairs.find(([b,i])=>b>s.batch-1||(b===s.batch-1&&i>s.job-1))||pairs[0])
    }
  }
  const examples={equal:{weight:'1'},perfect:{estimate:'exact'},recovery:{...defaults,policy:'reserve',reference:'correct'},baseline:{weight:'4',grace:'12'}}
  document.querySelectorAll('[data-preset]').forEach(btn=>btn.onclick=()=>render(examples[btn.dataset.preset]))
  render({})
  new ResizeObserver(()=>plot(selected,w())).observe($('line'))
  if(['lab','compare','matrix','trace','findings'].includes(location.hash.slice(1)))$(location.hash.slice(1)).scrollIntoView()
}
async function loadFile(name){
  const res=await fetch(name+'.json?v=3.8.0')
  if(!res.ok)throw Error(name)
  return res.json()
}
Promise.all([loadFile('value/protocol'),loadFile('value/traces')]).then(d=>start(...d)).catch(error=>{
  $('pair').textContent='Unable to load schedules. Download the CSV below or try again.'
  console.error(error)
})
