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
    ['Verification replay','verification.html','SQL answer keys tests voting'],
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
 // Keep the same chapter order on the handbook and each experiment page.
 const paths=[
   ['Choosing an answer','Does another worker improve the final answer?',[
     ['benchmark','Local pilot'],['repairs','SQL repair'],['frameworks','Framework trials'],
     ['diversity','Diversity and verification'],['adaptive','Adaptive routing']]],
   ['Reliable delivery','Did the receiver do the work exactly once?',[
     ['bridge','Agent discovery'],['receipts','Lost receipts'],['crash','Worker crashes']]],
   ['Checking handoffs','Can a correct-looking answer hide a mistake?',[
     ['handoffs','Silent swaps'],['remap','Repair decisions']]],
   ['Working under limits','Which jobs finish when time and capacity run short?',[
     ['topology','Communication paths'],['recovery','Backup messages'],['queues','Queue limits'],
     ['dispatch','Dispatch policies'],['value','Late work'],['workflows','Parallel workflows'],['capacity','Tool concurrency']]]
 ]
 function readingPaths(){
   const main=document.querySelector('main')
   if(!main)return
   const lab=page.replace(/\.html$/,'')
   if(lab==='handbook'){
     const block=document.createElement('section')
     block.id='paths'
     block.innerHTML='<h2>Choose a reading path</h2><div class="path-cards"></div>'
     paths.forEach(([name,question,steps],i)=>{
       const card=document.createElement('div')
       card.innerHTML='<small>0'+(i+1)+' / '+steps.length+' experiments</small><h3>'+name+'</h3><p>'+question+'</p>'
       card.append(anchor('Start with '+steps[0][1]+' →',steps[0][0]+'.html'))
       block.lastElementChild.append(card)
     })
     main.querySelector('.head').after(block)
     shortcuts.push(['Reading paths','#paths','experiment series'])
     return
   }
   for(const [name,,steps] of paths){
     const i=steps.findIndex(([id])=>id===lab)
     if(i<0)continue
     const strip=document.createElement('div')
     strip.className='lab-path'
     const select=document.createElement('select')
     select.setAttribute('aria-label','Jump to another experiment in '+name)
     steps.forEach(([id,title],j)=>select.add(new Option((j+1)+' / '+steps.length+' · '+title,id)))
     select.value=lab
     select.onchange=()=>{
       const target=select.value
       select.value=lab
       location.assign(target+'.html')
     }
     strip.append(anchor('Reading paths','handbook.html#paths'),document.createTextNode(' / '+name),select,anchor('Study notes ↗','handbook.html#'+lab))
     main.prepend(strip)
     const onward=document.createElement('div')
     onward.className='lab-onward'
     for(const [direction,step] of [['Previous',steps[i-1]],['Next',steps[i+1]]]){
       const [id,title]=step||['handbook','All reading paths']
       const a=anchor(title,step?id+'.html':'handbook.html#paths')
       const caption=document.createElement('small')
       caption.textContent=direction==='Next'?(step?'Next →':'Finish →'):(step?'← Previous':'← Handbook')
       a.prepend(caption)
       onward.append(a)
     }
     const footer=main.querySelector('footer')
     if(footer)footer.before(onward)
     else main.append(onward)
     break
   }
 }
 readingPaths()
 const menu=document.createElement('button')
 menu.type='button'
 menu.className='atlas-menu'
 menu.setAttribute('aria-haspopup','dialog')
 menu.innerHTML='<span aria-hidden="true">☰</span> Menu'
 const search=document.createElement('button')
 search.className='atlas-search'
 search.type='button'
 search.setAttribute('aria-label','Search the Atlas')
 search.setAttribute('aria-haspopup','dialog')
 search.innerHTML='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/></svg><span>Search</span>'
 const brand=nav.querySelector('.brand')
 nav.replaceChildren(brand,...primary.map(([name,url])=>anchor(name,url)),search,menu)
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
 const normalize=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').trim()
 let catalog
 const chapters={research:'Research',tools:'Tools',results:'Results',lessons:'Lessons'}
 const positionKey='swarm-atlas:report-chapter'
 function resume(){
   try{
     const id=sessionStorage.getItem(positionKey)
     if(Object.hasOwn(chapters,id))return ['Resume report · '+chapters[id],'report.html#'+id,'continue reading']
   }catch{}
 }
 if(page==='report.html'){
   const links=Array.from(document.querySelectorAll('.reading-layout aside a'))
   const progress=document.createElement('div')
   progress.className='atlas-progress'
   header.append(progress)
   let current=null
   function track(){
     if(document.querySelector('.atlas-map[open]'))return
     const end=window.scrollY+innerHeight>=document.documentElement.scrollHeight-2
     const active=links.filter(link=>document.querySelector(link.hash).getBoundingClientRect().top<=155).pop()
     const next=end?links.at(-1):active
     progress.style.width=100*Math.min(1,window.scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight))+'%'
     if(current===next)return
     current=next
     for(const link of links){
       if(link===current)link.setAttribute('aria-current','location')
       else link.removeAttribute('aria-current')
     }
     if(current)try{sessionStorage.setItem(positionKey,current.hash.slice(1))}catch{}
   }
   window.addEventListener('scroll',track,{passive:true})
   window.addEventListener('resize',track)
   window.addEventListener('pageshow',track)
   track()
 }
 function openMenu(focusSearch=false){
   if(document.querySelector('dialog[open]'))return
   const panel=document.createElement('dialog')
   panel.className='atlas-map'
   panel.setAttribute('aria-label','Browse Atlas pages')
   panel.innerHTML='<div class="atlas-find"><input type="search" placeholder="Search pages, tools and studies" aria-label="Search pages, tools and studies"><button type="button" aria-label="Close menu">Close ×</button></div><div class="atlas-groups"></div><p hidden>No pages found. Try a tool, topic or lab name.</p>'
   const input=panel.querySelector('input')
   if(!focusSearch&&matchMedia('(max-width:760px)').matches)panel.querySelector('button').autofocus=true
   const sections=panel.querySelector('.atlas-groups')
   const last=resume()
   const directory=last&&page!=='report.html'?[['Continue',[last]],...groups]:groups
   for(const [name,items] of directory){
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
   const hits=document.createElement('div')
   hits.className='atlas-hits'
   hits.hidden=true
   sections.before(hits)
   const note=panel.querySelector('p')
   note.setAttribute('role','status')
   const filters=document.createElement('div')
   filters.className='atlas-scopes'
   filters.setAttribute('role','group')
   filters.setAttribute('aria-label','Limit matches')
   filters.hidden=true
   let scope='All'
   const names=['All','Pages','Tools','Research','Techniques','Experiments']
   for(const name of names){
     const button=document.createElement('button')
     button.type='button'
     button.textContent=name
     button.onclick=()=>{scope=name;display();input.focus({preventScroll:true})}
     filters.append(button)
   }
   hits.before(filters,note)
   let failed=false
   let selected=0
   const choices=()=>Array.from(hits.querySelectorAll('a'))
   function highlight(){
     const list=choices()
     list.forEach((a,i)=>a.classList.toggle('chosen',i===selected))
     if(list.length&&catalog)note.textContent=(selected+1)+' of '+list.length+' · '+list[selected].firstChild.textContent
   }
   const pages=Array.from(sections.querySelectorAll('a'),a=>({title:a.textContent,href:a.getAttribute('href'),group:'Pages',tag:a.parentNode.firstElementChild.textContent,terms:a.dataset.terms}))
   function display(){
     const q=normalize(input.value)
     hits.replaceChildren()
     filters.hidden=!q
     if(!q)scope='All'
     hits.hidden=!q
     sections.hidden=Boolean(q)
     note.hidden=true
     selected=0
     panel.scrollTop=0
     if(!q)return
     const words=q.split(/\s+/)
     const matches=[]
     for(const row of pages.concat(catalog||[])){
       const title=normalize(row.title)
       const text=normalize([row.title,row.group,row.tag,row.terms].join(' '))
       if(!words.every(w=>text.includes(w)))continue
       const rank=title===q?0:title.startsWith(q)?1:title.includes(q)?2:words.every(w=>title.includes(w))?3:4
       matches.push({row,rank})
     }
     matches.sort((a,b)=>a.rank-b.rank)
     note.hidden=false
     Array.from(filters.children).forEach((button,i)=>{
       const name=names[i]
       const count=i===0?matches.length:matches.filter(m=>m.row.group===name).length
       button.textContent=name+' ('+count+')'
       button.setAttribute('aria-pressed',String(scope===name))
       button.hidden=i>0&&count===0&&scope!==name
     })
     const visible=matches.filter(m=>scope==='All'||m.row.group===scope)
     note.textContent=visible.length?visible.length+(visible.length===1?' match':' matches'):catalog?'No matches. Try a name, author or technique.':'Searching pages…'
     if(!catalog)note.textContent=failed?'Only page titles are available. Retry by reopening the menu.':'Searching the Atlas…'
     for(const {row} of visible){
       const a=anchor(row.title,row.href)
       const meta=document.createElement('small')
       meta.textContent=row.group+' · '+row.tag
       a.append(meta)
       a.onclick=()=>panel.close()
       hits.append(a)
     }
     highlight()
   }
   if(!catalog)fetch('search.json?v=4.15.0').then(r=>{
     if(!r.ok)throw Error()
     return r.json()
   }).then(rows=>{
     catalog=rows
     if(panel.isConnected&&input.value)display()
   }).catch(()=>{failed=true;if(panel.isConnected&&input.value)display()})
   input.oninput=display
   input.onkeydown=e=>{
     if(e.isComposing)return
     const list=choices()
     if(!list.length)return
     if(e.key==='Enter'){e.preventDefault();list[selected].click()}
     if(e.key==='ArrowDown'||e.key==='ArrowUp'){
       e.preventDefault()
       selected=(selected+(e.key==='ArrowDown'?1:-1)+list.length)%list.length
       highlight()
       list[selected].scrollIntoView({block:'nearest'})
     }
   }
   panel.querySelector('button').onclick=()=>panel.close()
   panel.onclick=e=>{if(e.target===panel)panel.close()}
   const previousY=window.scrollY
   panel.onclose=()=>{
     panel.remove()
     if(page==='report.html'&&!panel.dataset.follow)window.scrollTo(0,previousY)
   }
   panel.addEventListener('click',event=>{
     if(event.target.closest('a'))panel.dataset.follow='yes'
   },true)
   document.body.append(panel)
   panel.showModal()
   if(focusSearch||matchMedia('(min-width: 761px)').matches)input.focus({preventScroll:true})
 }
 menu.onclick=()=>openMenu()
 search.onclick=()=>openMenu(true)
 document.addEventListener('keydown',e=>{
   if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'&&!document.querySelector('dialog[open]')){
     e.preventDefault()
     openMenu(true)
   }
 })
})()
