const {chromium}=require('playwright'),assert=require('node:assert/strict'),http=require('http'),fs=require('fs')
const server=http.createServer((req,res)=>{
 const file='docs'+(req.url==='/'?'/index.html':req.url.split('?')[0])
 if(file.includes('..')||!fs.existsSync(file))return res.writeHead(404).end()
 res.setHeader('Content-Type',({svg:'image/svg+xml',css:'text/css',js:'text/javascript',html:'text/html',webp:'image/webp',json:'application/json'})[file.split('.').pop()]||'text/plain')
 res.end(fs.readFileSync(file))
})
server.listen(0,'127.0.0.1',async()=>{const browser=await chromium.launch({args:['--mute-audio']})
try{
 const root='http://127.0.0.1:'+server.address().port+'/'

 const rootPage=await browser.newPage({viewport:{width:320,height:800}})
 await rootPage.goto(root)
 await rootPage.click('.atlas-menu')
 const targets=await rootPage.locator('.atlas-map a').evaluateAll(links=>links.map(a=>new URL(a.href)).filter(a=>a.origin===location.origin).map(a=>a.pathname.split('/').pop()||'index.html'))
 const pages=fs.readdirSync('docs').filter(f=>f.endsWith('.html'))
 assert.deepEqual([...new Set(targets)].sort(),pages.sort())
 console.log('Reachable from menu:',pages.length)
 await rootPage.close()
 const labs=new Set(fs.readFileSync('docs/handbook.csv','utf8').split('\n').flatMap(line=>{
   const match=line.match(/agent-swarm-atlas\/([a-z]+\.html),/)
   return match?[match[1]]:[]
 }))
 assert.equal(labs.size,17)
 const visited=new Set()
 for(const page of pages){
   const p=await browser.newPage({viewport:{width:320,height:800}})
   p.setDefaultTimeout(30000)
   await p.route('https://**',route=>route.abort())
   await p.goto(root+page)
   if(page==='fieldbook.html'){
     await p.click('[href="#chapter-tools"]')
     await p.waitForSelector('[data-group=tools][aria-pressed=true]')
     assert.equal(await p.locator('details:visible').count(),191)
   }else{
     await p.waitForSelector('.atlas-menu')
     assert(await p.locator('.atlas-top nav').evaluate(n=>n.scrollWidth<=n.clientWidth+1),page)
     if(labs.has(page)){
       assert.equal(await p.inputValue('.lab-path select'),page.slice(0,-5))
       assert.equal(await p.locator('.lab-onward a').count(),2)
       const targets=await p.locator('.lab-path option').evaluateAll(opts=>opts.map(o=>o.value+'.html'))
       for(const target of targets){assert(labs.has(target));visited.add(target)}
       assert(await p.locator('.lab-path').evaluate(n=>n.scrollWidth<=n.clientWidth+1))
     }
     await p.click('.atlas-menu')
     assert(await p.locator('.atlas-map').evaluate(n=>n.scrollWidth<=n.clientWidth+1),page)
     await p.click('.atlas-find button')
   }
   console.log(page,'OK')
   await p.close()
 }
 assert.deepEqual(visited,labs)
}finally{await browser.close();server.close()}
})
