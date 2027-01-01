'use strict'
const find = id => document.getElementById(id)
const query=find('query'), kind=find('kind')
const entries=[...document.querySelectorAll('#records article')].map(card=>({
  card, text:(card.id+' '+card.textContent).toLowerCase()
}))
const params=new URLSearchParams(location.search)
query.value=params.get('q') || ''
if([...kind.options].some(o=>o.value===params.get('kind')))kind.value=params.get('kind')
function render(update=true){
  const tokens=query.value.trim().toLowerCase().split(/\s+/)
  let count=0
  for(const {card,text} of entries){
    card.hidden=Boolean(kind.value && kind.value!==card.dataset.kind)||!tokens.every(token=>text.includes(token))
    if(!card.hidden)count++
  }
  find('count').textContent=count?count+' of '+entries.length+' experiments':'No matches. Clear the filters or try fewer words.'
  const url=new URL(location.href)
  for(const [key,value] of [['q',query.value.trim()],['kind',kind.value]]){
    if(value)url.searchParams.set(key,value)
    else url.searchParams.delete(key)
  }
  url.hash='studies'
  find('share').href=url.href
  if(update)history.replaceState(null,'',url)
}
query.oninput=()=>render()
kind.onchange=()=>render()
find('reset').onclick=()=>{
  query.value=kind.value=''
  render()
  query.focus()
}
find('controls').hidden=false
render(false)
