'use strict'
const $ = id => document.getElementById(id)
const checks = {repeat:'Repeat unchanged',reorder:'Rotate rows',rename:'Rotate aliases',either:'Either rewrite flags',tied:'Test equal pairs',unique:'Test distinct values'}
const rotate = s => s.slice(1)+s[0]
const number = n => n.toLocaleString('en-US')
const letters = 'ABCD'
const inputs = ['policy','order','aliases','edit','group']
const params = new URLSearchParams(location.search)
let rows

function draw(id,title,order,aliases,map){
  const block=$(id)
  const svg=document.createElementNS('http://www.w3.org/2000/svg','svg')
  svg.setAttribute('viewBox','0 0 320 208')
  svg.setAttribute('aria-hidden','true')
  const line=(str,y,x,color='#fffdf7')=>'<text x="'+x+'" y="'+y+'" fill="'+color+'">'+str+'</text>'
  let content=line('Source · alias',25,4,'#abdfd4')+line('Output',25,251,'#abdfd4')
  for(const [i,source] of [...order].entries()){
    const y=55+i*44, j=map.indexOf(source), dest=55+j*44
    const color=source===letters[j]?'#80d6ba':'#ffa67d'
    content+=line(source+' · '+aliases[letters.indexOf(source)],y+5,12)+line(letters[j],dest+5,283)
    content+='<path d="M76 '+y+' C155 '+y+' 175 '+dest+' 266 '+dest+'" fill="none" stroke="'+color+'" stroke-width="3"/><circle cx="266" cy="'+dest+'" r="4" fill="'+color+'"/>'
  }
  svg.innerHTML=content
  const heading=document.createElement('h3'), caption=document.createElement('small')
  heading.textContent=title
  caption.textContent='Sources for A, B, C, D → '+[...map].join(', ')+(map===letters?' · Correct':' · Wrong')
  if(map!==letters)caption.className='bad'
  block.replaceChildren(heading,svg,caption)
}

function score(){
  const subset=rows.filter(r=>$('group').value==='all'||r.policy===$('group').value)
  const wrong=subset.filter(r=>r.wrong==='1'), right=subset.filter(r=>r.wrong==='0')
  $('summary').textContent=number(subset.length)+' cases · '+number(wrong.length)+' wrong originals · '+number(right.length)+' correct originals. A dash means no eligible cases.'
  const cell=(count,total)=>total?number(count)+' / '+number(total)+'<i style="width:'+100*count/total+'%"></i>':'—'
  $('scoresBody').innerHTML=Object.entries(checks).map(([key,label])=>{
    const hits=wrong.filter(r=>r[key]==='1').length
    const alerts=right.filter(r=>r[key]==='1').length
    return '<tr><th scope="row">'+label+'</th><td>'+cell(hits,wrong.length)+'</td><td>'+(wrong.length?number(wrong.length-hits):'—')+'</td><td>'+cell(alerts,right.length)+'</td></tr>'
  }).join('')
}

function render(update=true){
  const r=rows.find(row=>['policy','order','aliases'].every(k=>row[k]===$(k).value))
  const edit=$('edit').value, next=r[edit]
  draw('before','01 · Original',r.order,r.aliases,r.base)
  draw('after','02 · '+$('edit').selectedOptions[0].text,edit==='reordered'?rotate(r.order):r.order,edit==='renamed'?rotate(r.aliases):r.aliases,next)
  $('verdict').textContent=r.base===next?(r.wrong==='1'?'Both mappings agree and both are wrong. Repeating this check misses the swap.':'Both mappings are correct.'):(r.wrong==='0'?'The rewrite changed a correct answer. Replacing the original would introduce an error.':next===letters?'The rewrite fixed the mapping. Use the trusted row below to check the original.':'The mappings disagree. Both are wrong.')
  $('samples').innerHTML=[['Equal pairs','5588'],['Distinct values','5689']].map(([name,values])=>{
    const out=[...r.base].map(c=>values[letters.indexOf(c)]).join('')
    return '<div><h3>'+name+'</h3><code>Expected  '+[...values].join(' ')+'\nReceived  '+[...out].join(' ')+'</code>'+(out!==values?'<strong class="bad">Swap detected</strong>':r.wrong==='1'?'<strong class="bad">Error missed</strong>':'<strong>Correct</strong>')+'</div>'
  }).join('')
  score()
  const url=new URL(location.href)
  inputs.forEach(k=>url.searchParams.set(k,$(k).value))
  $('share').href=url.href
  if(update)history.replaceState(null,'',url)
}

async function start(){
  const res=await fetch('handoffs.csv')
  if(!res.ok)throw Error('CSV unavailable')
  // Fixed alphabet, comma-free values, no quoted fields in this generated fixture.
  const [header,...lines]=(await res.text()).trim().split(/\r?\n/)
  const keys=header.split(',')
  rows=lines.map(line=>{
    if(!/^[a-zA-Z01,]+$/.test(line))throw Error('Unexpected record')
    const values=line.split(',')
    return Object.fromEntries(keys.map((k,i)=>[k,values[i]]))
  })
  for(const k of ['order','aliases'])for(const value of new Set(rows.map(r=>r[k])))$(k).add(new Option(value,value))
  for(const opt of $('policy').options)$('group').add(new Option(opt.text,opt.value))
  for(const k of inputs){
    if([...$(k).options].some(o=>o.value===params.get(k)))$(k).value=params.get(k)
    $(k).onchange=()=>render()
  }
  for(const [id,policy,aliases,edit] of [['miss','swap','wxyz','reordered'],['alarm','order','wxyz','reordered'],['fragile','alias','xwyz','renamed']]){
    $(id).onclick=()=>{
      $('policy').value=policy
      $('order').value='ABCD'
      $('aliases').value=aliases
      $('edit').value=edit
      render()
    }
  }
  render(false)
  $('lab').hidden=false
  $('status').hidden=true
  if(location.hash==='#scores')$('scores').scrollIntoView()
}
start().catch(()=>{$('status').textContent='Could not load the cases. Download the CSV below to inspect the data.'})
