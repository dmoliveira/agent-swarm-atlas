const $=s=>document.querySelector(s)
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;')
Promise.all(['failures','index','research'].map(k=>fetch(k+'.json?v=3.9.0').then(r=>r.json()))).then(([cases,[patterns,projects],papers])=>{
 const node=$('#node')
 for(const x of patterns.sort((a,b)=>b.record.localeCompare(a.record)))node.add(new Option(x.technique,x.id))
 function render(){
   const q=$('#symptom').value.toLowerCase()
   const matches=cases.filter(([id,...fields])=>{
     const group=['Atlas additions','Design','Alignment','Verification'][Number(id[0])||0]
     return (!$('#stage').value||group===$('#stage').value)&&[group,id,...fields].join(' ').toLowerCase().includes(q)
   })
   $('#count').textContent=matches.length+' cases'
   $('#cases').innerHTML=matches.map(([id,title,example,signal,action,n])=>`<section class="tile"><div class="num">${id.startsWith('Atlas')?id:'MAST '+id}</div><h3>${title}</h3><p>${example}</p><p><b>Detect</b> · ${signal}</p><p><b>Try</b> · ${action}</p><button data-node="${n}">${esc(patterns.find(x=>x.id==n).technique)} →</button></section>`).join('')||'No matching case. Clear your search or try another stage.'
 }
 function graph(){
  const x=patterns.find(p=>p.id===node.value)
  const project=projects.find(p=>p.github.toLowerCase()===x.github.toLowerCase())
  const links=[[x.url,'Cited paper'],[x.github,'GitHub'],[x.example,'Example'],['results.html#result-'+x.id,'Results']]
  $('#graph').innerHTML=`<div class="num" style="color:#ffad77">${x.record} · ${esc(x.relationship)}</div><h3>${esc(x.technique)}</h3><p>${esc(x.paper)}</p><svg viewBox="0 0 480 152" style="width:100%;max-width:760px;display:block;margin:auto" aria-label="Links to four evidence sources">${links.map(([url,title],i)=>{
   const cx=60+i*120
   return `<path d="M240 22 Q240 64 ${cx} 75 V95" fill="none" stroke="#91bfc5" stroke-width="2"/><a href="${esc(url)}"><rect x="${cx-56}" y="94" width="112" height="45" rx="6" fill="#fff9ed"/><text x="${cx}" y="122" font-size="16" text-anchor="middle" fill="#142537">${title} ↗</text></a>`
  }).join('')}<circle cx="240" cy="22" r="14" fill="#ff9352"/></svg><p>${project?'<a href="compare.html?pick='+encodeURIComponent(project.name)+'">Inspect '+esc(project.name)+' →</a>':'This code is outside the dated software directory.'}</p><p>Next test · ${esc(x.experiment)}</p>`
  $('#related').innerHTML=papers.filter(p=>p.topics.includes(+x.id)).map(p=>`<section class="tile"><div class="num">${p.date} · Related study</div><h3><a href="${esc(p.url)}">${esc(p.title)} ↗</a></h3><p>${p.authors?esc(p.authors)+' · ':''}${esc(p.finding)}</p><p><b>Experiment</b> · ${esc(p.trial)}</p>${p.lab?'<a href="'+esc(p.lab)+'">Related Atlas lab →</a>':''}${p.code?' · <a href="'+esc(p.code)+'">GitHub ↗</a>':''}</section>`).join('')
 }
 $('#cases').onclick=e=>{if(e.target.dataset.node){node.value=e.target.dataset.node;graph();location.hash='map';$('#map').scrollIntoView()}}
 $('#stage').onchange=$('#symptom').oninput=render
 node.onchange=graph
 render();graph()
 if(location.hash==='#map')$('#map').scrollIntoView()
})
