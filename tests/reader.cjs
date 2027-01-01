const {chromium}=require('playwright'),assert=require('node:assert/strict'),http=require('http'),fs=require('fs')
const server=http.createServer((req,res)=>{
 const file='docs'+(req.url==='/'?'/index.html':req.url.split('?')[0])
 if(file.includes('..')||!fs.existsSync(file))return res.writeHead(404).end()
 res.setHeader('Content-Type',({svg:'image/svg+xml',css:'text/css',js:'text/javascript',html:'text/html',webp:'image/webp',json:'application/json'})[file.split('.').pop()]||'text/plain')
 res.end(fs.readFileSync(file))
})
server.listen(0,'127.0.0.1',async()=>{const browser=await chromium.launch({args:['--mute-audio']})
try{
 const root=process.argv[2]||'http://127.0.0.1:'+server.address().port+'/'
 for(const width of [1440,375,320,820]){
 const p=await browser.newPage({viewport:{width,height:960}})
 p.setDefaultTimeout(15000)
 const errors=[]
 p.on('pageerror',e=>errors.push(e.message))
 for(const route of ['software/table/desc?form=Library','patterns','papers/table']){
   await p.goto(root+'#'+route)
   const count=route.startsWith('software')?84:18
   await p.waitForFunction(n=>document.querySelectorAll('#jumpEntry option').length===n+1,count)
   await p.selectOption('#jumpEntry','5')
   await p.waitForSelector('.entry-reader[open]')
   assert.equal(await p.innerText('#entryPosition'),'6 / '+count)
   await p.click('#nextEntry')
   assert.equal(await p.innerText('#entryPosition'),'7 / '+count)
   await p.keyboard.press('ArrowLeft')
   assert.equal(await p.innerText('#entryPosition'),'6 / '+count)
   const name=await p.innerText('.entry-reader h2')
   await p.reload()
   await p.waitForSelector('.entry-reader[open]')
   assert.equal(await p.innerText('.entry-reader h2'),name)
   assert.equal(await p.innerText('#entryPosition'),'6 / '+count)
   await p.selectOption('#entrySection',{label:'Links'})
   await p.waitForFunction(()=>document.querySelector('.entry-reader .links').getBoundingClientRect().top<innerHeight)
   assert(await p.evaluate(()=>['.entry-reader','.reader-bar','.entry-jump','html'].every(k=>{
     const el=document.querySelector(k)
     return el.scrollWidth<=el.clientWidth+1
   })),route+' overflow '+width)
   await p.selectOption('#entrySection',{label:'Overview'})
   assert.equal(await p.evaluate(()=>document.querySelector('.entry-reader').scrollTop),0)
   await p.click('.entry-reader .close')
   await p.waitForFunction(()=>document.activeElement.dataset.i==='5')
   assert(await p.evaluate(()=>{const r=document.activeElement.getBoundingClientRect();return r.top>=120&&r.top<innerHeight}))
   assert(!p.url().includes('item='))
   await p.click('#backFilters')
   assert(await p.evaluate(()=>document.activeElement.matches('#library input')))
 }
 assert.deepEqual(errors,[])
 console.log(width,'OK')
 await p.close()
 }
}finally{await browser.close();server.close()}
})
