'use strict'
function sweep(data,opts){
  const counts=new Map(), metric=opts.metric
  $('#objective').value=metric
  $('#frontier').innerHTML=Object.entries(orders).map(([order,name])=>{
    const lines=[1,2,4,36].map(n=>{
      const cells=[0,1,3].map(c=>{
        const [r]=rank(data,{profile:order,limit:n,cost:c,metric})
        const active=opts.profile===order && +opts.limit===n && +opts.cost===c
        counts.set(title(r),(counts.get(title(r))||0)+1)
        const desc=`${name}, ${n} tool slots, restart cost ${c}, ${title(r)}, ${goals[metric]} ${r[metric]}`
        return `<button data-cell="${order}-${n}-${c}" class="leader-${r.rule}" aria-pressed="${active}" aria-label="${desc}"><span>${title(r)}</span><strong>${r[metric]}</strong></button>`
      }).join('')
      return `<b>${n}</b>${cells}`
    }).join('')
    return `<div><h3>${name}</h3><div class="leaderGrid"><small>Slots</small><small>Free</small><small>1 turn</small><small>3 turns</small>${lines}</div></div>`
  }).join('')
  $('#leadCounts').textContent='First in 36 settings · '+[...counts].sort((a,b)=>b[1]-a[1]).map(([rule,n])=>rule+' '+n).join(' · ')
}
async function startLab(){
  const [data,spec]=await Promise.all([read('capacity/summary'),read('capacity/protocol')])
  for(const [k,[name,description]] of Object.entries(rules)){
    $('#rule').add(new Option(name,k))
    const p=document.createElement('p')
    p.innerHTML=`<b>${name}</b> · ${description}`
    $('#explain').append(p)
  }
  $('#objective').replaceChildren(...[...$('#metric').options].map(o=>new Option(o.text,o.value)))
  $('#rule').value='adaptive'
  restore([...fields,'rule','reference'])
  let batch=Number(params.get('batch'))
  if(!Number.isInteger(batch)||batch<1||batch>24)batch=13
  function show(){
    const opts=setting(),{profile,metric,limit,cost}=opts
    const rows=rank(data,opts), [best]=rows, key=selected('rule'),reference=selected('reference')
    const query=updateLink({...opts,rule:key,reference,batch},'lab')
    $('#shareSample').href=query+'#sample'
    $('#shareSweep').href=query+'#sweep'
    sweep(data,opts)
    $('#guideLink').href='guide.html?'+new URLSearchParams({task:'tools',...opts})+'#guide'
    $('#context').textContent=`First by ${goals[metric].toLowerCase()} · ${orders[profile]}`
    $('#best').textContent=title(best)
    $('#result').textContent=rules[best.rule][1]
    $('#outcomes').textContent=explain(rows,metric)
    $('#measure').textContent=goals[metric]
    $('#unit').textContent={timely:'of 864 ↑',setup:'turns ↓',p95_flow:'rounds ↓'}[metric]
    const series=key==='pin'?['pin']:['pin',key]
    const groups=[1,2,4,36].map(n=>{
      const group=rank(data,{...opts,limit:n})
      return [n,series.map(k=>group.find(r=>r.rule===k)[metric])]
    })
    const max=metric==='timely'?864:Math.max(1,...groups.flatMap(g=>g[1]))
    $('#bars').innerHTML=groups.map(([n,values])=>`<button type="button" data-limit="${n}" aria-pressed="${n===+limit}" aria-label="${n} tool slots. ${series.map((k,i)=>rules[k][0]+' '+values[i]).join(', ')}">
      <span>${n} ${n===1?'slot':'slots'}</span><span>${values.map(v=>`<span class="capbar"><span><i style="width:${100*v/max}%"></i></span>${v}</span>`).join('')}</span></button>`).join('')
    $('#legend').innerHTML=series.map(k=>'<span>'+rules[k][0]+'</span>').join('')
    $('#scores tbody').innerHTML=rows.map(r=>`<tr class="${r.rule===key?'traced':''}">
      <td><button data-rule="${r.rule}" aria-pressed="${r.rule===key}">${title(r)}</button></td>
      <td>${r.timely}</td><td>${r.gain_vs_pin} / ${r.loss_vs_pin}</td><td>${r.p95_flow}</td><td>${r.p95_queue}</td>
      <td>${r.setup}</td><td>${r.extra_vs_pin}</td><td>${r.utilization_pct.toFixed(1)}%</td><td>${r.full_rounds.toLocaleString('en-US')}</td></tr>`).join('')
    const runs=(k,order=profile)=>data.details[[order,limit,cost,k].join('/')]
    const changes=runs(key).map(([wins],b)=>wins-runs(reference)[b][0])
    $('#contrast').textContent=rules[key][0]+' vs '+rules[reference][0]+' · '+signed(changes.reduce((a,b)=>a+b))+' on time'
    $('#changeCount').textContent=[changes.filter(x=>x>0).length+' improved',changes.filter(x=>x===0).length+' unchanged',changes.filter(x=>x<0).length+' worse'].join(' · ')
    $('#seeds').innerHTML=changes.map((d,i)=>`<button data-batch="${i+1}" aria-pressed="${batch===i+1}" class="${d<0?'loss':d>0?'gain':'even'}" aria-label="Assignment ${i+1}, change ${signed(d)}"><small>${i+1}</small>${signed(d)}</button>`).join('')
    const jobs=[...spec.assignments[batch-1]].sort((a,b)=>a.release-b.release)
    const waits=jobs.map(j=>j.wait[profile])
    $('#batch').textContent='Assignment '+batch+' / 24'
    $('#sumWait').textContent=waits.reduce((a,b)=>a+b)+' waiting rounds'
    $('#sequences').innerHTML=Object.entries(orders).map(([k,name])=>`<button data-order="${k}" aria-pressed="${k===profile}" aria-label="${name}, ${runs(key,k)[batch-1][0]} of 36 on time">
      <span>${name}</span><span class="spark">${jobs.map(j=>`<i title="${j.wait[k]} rounds" style="height:${100*j.wait[k]/60}%"></i>`).join('')}</span>
      <span>${runs(key,k)[batch-1][0]} / 36</span></button>`).join('')
    const [wins,restarts,blocked,rounds]=runs(key)[batch-1]
    $('#example').textContent=`${rules[key][0]} met ${wins} deadlines. Protected met ${runs('pin')[batch-1][0]} and Guarded launch met ${runs('guard')[batch-1][0]}. The traced schedule spent ${restarts} ${restarts===1?'turn':'turns'} restoring analyses. In ${blocked} of ${rounds} rounds the pool was full with a launch still waiting.`
    $('#numbers').textContent=waits.join(' · ')
  }
  for(const id of [...fields,'rule','reference']) $('#'+id).onchange=show
  for(const [selector,attr,id] of [['#bars','limit','limit'],['#seeds','batch'],['#scores','rule','rule'],['#sequences','order','profile']]){
    $(selector).onclick=e=>{
      const btn=e.target.closest('button')
      if(!btn)return
      const value=btn.dataset[attr]
      if(id) $('#'+id).value=value
      else batch=+value
      show()
      $(selector).querySelector(`button[data-${attr}="${value}"]`).focus({preventScroll:true})
    }
  }
  $('#objective').onchange=()=>{ $('#metric').value=selected('objective');show() }
  $('#frontier').onclick=e=>{
    const cell=e.target.closest('[data-cell]')
    if(!cell)return
    const values=cell.dataset.cell.split('-')
    fields.slice(0,3).forEach((id,i)=>{ $('#'+id).value=values[i] })
    show()
    $('#compare').setAttribute('tabindex','-1')
    $('#compare').focus({preventScroll:true})
    $('#compare').scrollIntoView()
  }
  $('#reset').onclick=()=>location.assign('capacity.html')
  show()
  ready('lab')
}
startLab().catch(failed)
