const $=s=>document.querySelector(s),esc=s=>String(s||'—').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;')
const goals=[
 ['Parallel tasks','Compare explicit graph control and recovery.','LangGraph','Google ADK','Microsoft Agent Framework'],
 ['Specialist handoffs','Decide who retains the conversation after transfer.','Strands Agents SDK','OpenAI Agents SDK','LangGraph Swarm JS'],
 ['Coding teams','Choose between sandboxing, issue dispatch and session coordination.','Sandcastle','Symphony','Gas City','OpenCode'],
 ['Team research','Compare voting, coordination measurement and graph search.','MassGen','OpenCollab','GPTSwarm'],
 ['Persistent workflows','Check replay boundaries and external side effects.','Temporal Python SDK','Restate Python SDK','Dapr Agents'],
 ['A2A clients','Inspect the SDK version and transport before delegating a task.','A2A Python SDK','A2A JavaScript SDK','A2A Java SDK','A2A Go SDK','A2A Rust SDK'],
 ['Parallel coding','Compare peer messaging and isolated worktrees.','jcode','Qwen Code','Maestro','agmsg'],
 ['Rust development','Compare native composition and cross-service communication.','Rig','AutoAgents','Swarms RS']]
const excerpt=(x,re)=>[x.claim,x.achieved,x.how_to_use,x.services,x.release_change].find(s=>s&&re.test(s))
const fields=[
 ['Steward',x=>x.author_team_and_steward],['Access',x=>x.openness],['Stack',x=>x.stack],['Coordination',x=>x.pattern+' · '+x.claim],['Evidence',x=>x.achieved],['Impact',x=>x.impact],
 ['License',x=>x.license],['Costs',x=>[x.cost,x.services].filter(Boolean).join(' ')],['First record',x=>x.record],['2026 update',x=>[x.updated,x.version,x.release_change].filter(Boolean).join(' · ')],
 ['Trial',x=>x.how_to_use],['Execution',x=>excerpt(x,/parallel|concurr|sequen|async|distributed/i)],
 ['Communication',x=>excerpt(x,/A2A|message|handoff|MCP|mailbox|transfer/i)],
 ['Models',x=>excerpt(x,/model|provider|local inference|cloud|OpenAI|Anthropic/i)],['Memory & recovery',x=>excerpt(x,/memor|persist|checkpoint|resum|replay|durab/i)],
 ['Observability',x=>excerpt(x,/trace|audit|logging|inspect|monitor|telemetry/i)]]
fetch('index.json?v=4.1.0').then(r=>r.json()).then(([patterns,projects])=>{
 const byName=new Map(projects.map(p=>[p.name,p]))
 let chosen=[...new Set(new URLSearchParams(location.search).getAll('pick'))].filter(n=>byName.has(n)).slice(0,5)
 function refresh(){
   const cols=chosen.map(n=>byName.get(n))
   const params=new URLSearchParams()
   chosen.forEach(n=>params.append('pick',n))
   history.replaceState(null,'','?'+params)
   const goal=goals.findIndex(g=>g.slice(2).join('|')===chosen.join('|'))
   $('#goal').value=goal
   $('#why').textContent=goal>=0?goals[goal][1]:chosen.length===1?'Choose another project to compare.':'Custom comparison · scroll horizontally for more projects.'
   $('#add').replaceChildren(new Option('Choose software…',''),...[...byName.keys()].sort().filter(n=>!chosen.includes(n)).map(n=>new Option(n,n)))
   $('#add').disabled=chosen.length===5
   $('#matrix').innerHTML='<thead><tr><th>Project</th>'+chosen.map((n,i)=>'<th><button aria-label="Remove '+esc(n)+'" data-i="'+i+'" '+(chosen.length===1?'disabled':'')+'>×</button>'+esc(n)+'</th>').join('')+'</tr></thead><tbody><tr><td>Sources</td>'+cols.map(x=>'<td><a href="'+esc(x.github)+'">GitHub</a> · <a href="'+esc(x.update_link)+'">Update</a> · <a href="'+esc(x.guide||x.github)+'">Guide</a> · <a href="'+esc(x.license_link)+'">License</a></td>').join('')+'</tr><tr><td>2027 activity</td>'+cols.map(x=>'<td><div class="signals-list">'+Activity.links(x)+'</div>'+Activity.review(x)+'</td>').join('')+'</tr>'+fields.map(([k,f])=>'<tr><td>'+k+'</td>'+cols.map(x=>'<td>'+esc(f(x))+'</td>').join('')+'</tr>').join('')+'</tbody>'
 }
 $('#goal').replaceChildren(new Option('Custom selection','-1'),...goals.map((g,i)=>new Option(g[0],i)))
 $('#goal').options[0].disabled=true
 $('#goal').onchange=e=>{chosen=goals[e.target.value].slice(2);refresh()}
 $('#add').onchange=e=>{if(e.target.value)chosen.push(e.target.value);refresh()}
 $('#matrix').onclick=e=>{if(e.target.dataset.i!==undefined){chosen.splice(+e.target.dataset.i,1);refresh()}}
 $('#copy').onclick=async e=>{try{await navigator.clipboard.writeText(location.href);e.target.textContent='Copied';setTimeout(()=>e.target.textContent='Copy link',1500)}catch{prompt('Copy this address',location.href)}}
 if(!chosen.length)chosen=goals[0].slice(2)
 refresh()
 $('#references').innerHTML=patterns.sort((a,b)=>b.record.localeCompare(a.record)).map(x=>{
   const project=projects.find(p=>p.github.toLowerCase()===x.github.toLowerCase())
   return '<div class="tile"><div class="num">'+esc(x.record)+' · '+esc(x.relationship)+'</div><h3>'+esc(x.technique)+'</h3><p>'+(project?'<a href="?pick='+encodeURIComponent(project.name)+'">'+esc(project.name)+'</a>':'Outside the software catalog')+'</p><a href="'+x.url+'">Paper</a> · <a href="'+x.github+'">Code</a> · <a href="'+x.example+'">Example</a> · <a href="results.html#result-'+x.id+'">Results</a></div>'
 }).join('')
}).catch(()=>$('#why').textContent='Could not load the comparison. Reload or open the software catalog.')
