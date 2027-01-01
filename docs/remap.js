'use strict'
const $ = id => document.getElementById(id)
const methods = {original:'Keep original',replace:'First change',vote:'Majority vote',one:'Select · first row',two:'Select · both rows',rewire:'Rewire · both rows'}
const digits = [...document.querySelectorAll('#bits button')]
const signatures = [...document.querySelectorAll('#bits output')]
const format = n => n.toLocaleString('en-US')
const params = new URLSearchParams(location.search)
let second = params.get('bits') || '0101'
if(!/^[01]{4}$/.test(second)) second='0101'
let rows

function render(update=true){
  const worker=$('worker').value
  const codes=digits.map((button,i)=>{
    button.textContent=second[i]
    button.setAttribute('aria-pressed',String(second[i]==='1'))
    return '0011'[i]+second[i]
  })
  signatures.forEach((out,i)=>{
    out.textContent=codes[i]
    out.classList.toggle('collision',codes.indexOf(codes[i])!==codes.lastIndexOf(codes[i]))
  })
  const n=new Set(codes).size
  $('diagnosis').textContent=n===4?'Four unique signatures. Every source can be traced.':n+' unique signatures. Underlined fields are ambiguous, so rewiring holds the case.'
  const filtered=rows.filter(r=>r.bits===second&&(worker==='all'||worker===r.worker))
  $('bars').replaceChildren()
  $('counts').replaceChildren()
  const titles=[...document.querySelectorAll('#replay thead th')].slice(1)
  for(const [key,label] of Object.entries(methods)){
    const subset=filtered.filter(r=>r.method===key)
    const [preserved,fixed,broken,missed,right,wrong]=Array.from({length:6},(_,i)=>subset.reduce((sum,r)=>sum+r.values[i],0))
    const correct=preserved+fixed, errors=broken+missed, held=right+wrong
    const total=correct+errors+held
    if(key==='original')$('summary').textContent=format(total)+' original cases · '+format(correct)+' correct · '+format(errors)+' wrong. Each bar covers all selected cases.'
    if(key==='two')$('takeaway').textContent='Selecting with both rows leaves '+format(errors)+' wrong deliveries and '+format(held)+' cases for review. '+(n===4?'Rewiring can recover the source order even when all candidates are wrong.':'Change the second row to distinguish all sources before rewiring.')
    const card=document.createElement('div')
    const widths=[correct,errors,held].map(v=>'<i style="width:'+100*v/total+'%"></i>').join('')
    card.innerHTML='<div class="barhead"><b>'+label+'</b><span>'+format(correct)+' correct · '+format(errors)+' wrong · '+format(held)+' held</span></div><div class="meter" aria-hidden="true">'+widths+'</div>'
    $('bars').append(card)
    const tr=document.createElement('tr')
    tr.innerHTML='<th scope="row">'+label+'</th>'+[fixed,broken,preserved,missed,right,wrong].map(v=>'<td>'+format(v)+'</td>').join('')
    tr.querySelectorAll('td').forEach((cell,i)=>cell.dataset.title=titles[i].textContent)
    $('counts').append(tr)
  }
  const url=new URL(location.href)
  url.searchParams.set('bits',second)
  url.searchParams.set('worker',worker)
  $('share').href=url.href
  if(update)history.replaceState(null,'',url)
}

async function start(){
  const response=await fetch('remap.csv')
  if(!response.ok)throw Error('Missing scores')
  rows=(await response.text()).trim().split(/\r?\n/).slice(1).map(line=>{
    const [bits,worker,method,...counts]=line.split(',')
    return {bits,worker,method,values:counts.map(Number)}
  })
  if(rows.length!==384)throw Error('Incomplete scores')
  if([...$('worker').options].some(o=>o.value===params.get('worker')))$('worker').value=params.get('worker')
  $('worker').onchange=()=>render()
  digits.forEach((button,i)=>button.onclick=()=>{
    second=second.slice(0,i)+(second[i]==='1'?'0':'1')+second.slice(i+1)
    render()
  })
  for(const button of document.querySelectorAll('[data-bits]'))button.onclick=()=>{
    second=button.dataset.bits
    render()
  }
  render(false)
  $('status').hidden=true
  $('replay').hidden=false
  if(location.hash==='#results')$('results').scrollIntoView()
}
start().catch(()=>{$('status').textContent='Scores unavailable. Reload to retry.'})
