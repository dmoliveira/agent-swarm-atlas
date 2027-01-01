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
 for(const page of pages){
   const p=await browser.newPage({viewport:{width:320,height:800}})
   p.setDefaultTimeout(30000)
   await p.route('https://**',route=>route.abort())
   await p.goto(root+page)
   if(page==='fieldbook.html'){
     await p.click('[href="#chapter-tools"]')
     assert.equal(await p.locator('details:visible').count(),191)
   }else{
     await p.waitForSelector('.atlas-menu')
     assert(await p.locator('.atlas-top nav').evaluate(n=>n.scrollWidth<=n.clientWidth+1),page)
     await p.click('.atlas-menu')
     assert(await p.locator('.atlas-map').evaluate(n=>n.scrollWidth<=n.clientWidth+1),page)
     await p.click('.atlas-find button')
   }
   console.log(page,'OK')
   await p.close()
 }
}finally{await browser.close();server.close()}
})
