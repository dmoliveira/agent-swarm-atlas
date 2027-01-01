;(()=>{
 const header=document.querySelector('body > header')
 const nav=header?.querySelector('nav')
 if(!nav)return
 const page=location.pathname.split('/').pop()||'index.html'
 const groups=[
  ['Start here',[
    ['Research report','report.html','overview findings takeaways read first'],
    ['Experiment handbook','handbook.html','methods replay learning'],
    ['Offline fieldbook','fieldbook.html','download pdf search'],
    ['Architecture guide','guide.html','choose design'],
    ['Field notes','notes.html','methodology'],
    ['GitHub repository','https://github.com/dmoliveira/agent-swarm-atlas','code source release']]],
  ['Research',[
    ['Research papers','results.html?view=table#research','studies literature'],
    ['Technique library','./#patterns','architectures patterns'],
    ['Six illustrated comparisons','brief.html','charts'],
    ['Research radar','radar.html','new papers projects']]],
  ['Tools',[
    ['Software directory','./#software/table','libraries license cost'],
    ['Compare tools','compare.html','shortlist'],
    ['Weekly updates','changes.html','releases timeline'],
    ['Workflow designer','designer.html','architecture'],
    ['Simulator','simulate.html','design']]],
  ['Results',[
    ['Technique results','results.html','impact benchmarks'],
    ['Cost and reliability','leaderboard.html','leaderboard'],
    ['Local model benchmark','benchmark.html','pilot inference'],
    ['Framework trials','frameworks.html','langgraph'],
    ['SQL repair','repairs.html','sqlite'],
    ['Candidate selection','selection.html','voting'],
    ['Diversity and verification','diversity.html','role verification'],
    ['Adaptive routing','adaptive.html','early stopping']]],
  ['Communication and scheduling',[
    ['Communication topology','topology.html','network memory'],
    ['Retry budgets','recovery.html','routing backup'],
    ['Queue limits','queues.html','backpressure'],
    ['Dispatch policies','dispatch.html','deadline'],
    ['Value of late work','value.html','forecast'],
    ['Parallel workflows','workflows.html','interruptions'],
    ['Tool concurrency','capacity.html','slots']]],
  ['Lessons and failures',[
    ['Practical lessons','handbook.html#lessons','learning findings'],
    ['Failure atlas','failures.html','debug'],
    ['Negative results','results.html#losses','regressions'],
    ['A2A handoffs','bridge.html','sdk discovery'],
    ['Lost receipts','receipts.html','duplicate retries'],
    ['Worker crashes','crash.html','duplicate writes'],
    ['Silent swaps','handoffs.html','detection'],
    ['Repair a handoff','remap.html','rewire']]]
 ]
 const shortcuts=Array.from(nav.querySelectorAll('a[href^="#"]'),a=>[a.textContent,a.getAttribute('href'),''])
 if(shortcuts.length&&page!=='index.html')groups.unshift(['On this page',shortcuts])
 const primary=[['Read first','report.html'],['Research','results.html?view=table#research'],['Tools','./#software/table'],['Results','results.html'],['Lessons','handbook.html#lessons']]
 const anchor=(label,href)=>{
   const a=document.createElement('a')
   a.textContent=label
   a.href=href
   return a
 }
 const menu=document.createElement('button')
 menu.type='button'
 menu.className='atlas-menu'
 menu.setAttribute('aria-haspopup','dialog')
 menu.innerHTML='<span aria-hidden="true">☰</span> Menu'
 const brand=nav.querySelector('.brand')
 nav.replaceChildren(brand,...primary.map(([name,url])=>anchor(name,url)),menu)
 header.classList.add('atlas-top')
 nav.setAttribute('aria-label','Atlas')
 function mark(){
   for(const a of nav.querySelectorAll('a')){
     const current=a.pathname===location.pathname&&(a.hash?
     location.hash.startsWith(a.hash.split('/')[0]):
     page==='results.html'?location.hash!=='#research':a!==brand||!location.hash)
     if(current)a.setAttribute('aria-current','page')
     else a.removeAttribute('aria-current')
   }
 }
 mark()
 window.addEventListener('hashchange',mark)
 function openMenu(){
   if(document.querySelector('dialog[open]'))return
   const panel=document.createElement('dialog')
   panel.className='atlas-map'
   panel.setAttribute('aria-label','Browse Atlas pages')
   panel.innerHTML='<div class="atlas-find"><input type="search" placeholder="Find a page or lab" aria-label="Find a page or lab"><button type="button" aria-label="Close menu">Close ×</button></div><div class="atlas-groups"></div><p hidden>No pages found. Try a tool, topic or lab name.</p>'
   const input=panel.querySelector('input')
   if(matchMedia('(max-width:760px)').matches)panel.querySelector('button').autofocus=true
   const sections=panel.querySelector('.atlas-groups')
   for(const [name,items] of groups){
     const block=document.createElement('section')
     const title=document.createElement('h2')
     title.textContent=name
     block.append(title)
     for(const [label,href,terms] of items){
       const a=anchor(label,href)
       a.dataset.terms=[name,label,terms].join(' ').toLowerCase()
       if(href===page)a.setAttribute('aria-current','page')
       a.onclick=()=>panel.close()
       block.append(a)
     }
     sections.append(block)
   }
   const first=()=>sections.querySelector('a:not([hidden])')
   input.oninput=()=>{
     const words=input.value.trim().toLowerCase().split(/\s+/)
     for(const section of sections.children){
       for(const a of section.querySelectorAll('a'))a.hidden=!words.every(w=>a.dataset.terms.includes(w))
       section.hidden=!section.querySelector('a:not([hidden])')
     }
     panel.querySelector('p').hidden=Boolean(first())
     panel.scrollTop=0
   }
   input.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing)first()?.click()}
   panel.querySelector('button').onclick=()=>panel.close()
   panel.onclick=e=>{if(e.target===panel)panel.close()}
   panel.onclose=()=>panel.remove()
   document.body.append(panel)
   panel.showModal()
   if(matchMedia('(min-width: 761px)').matches)input.focus()
 }
 menu.onclick=openMenu
 document.addEventListener('keydown',e=>{
   if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'&&!document.querySelector('dialog[open]')){
     e.preventDefault()
     openMenu()
   }
 })
})()
