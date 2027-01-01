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
 p.setDefaultTimeout(6000)
 const errors=[]
 p.on('pageerror',e=>errors.push(e.message))
 const check=async()=>assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),width,p.url())
 const go=async page=>p.goto(root+page)
 await go('results.html#study-1/0/4')
 await p.waitForSelector('.barrow')
 assert.equal(await p.innerText('#delta'),'−1.55 pp')
 await p.click('#swap');await p.reload();await p.waitForSelector('.barrow')
 assert.equal(await p.innerText('#delta'),'+1.55 pp')
 assert.equal(await p.locator('#losslist button').count(),8)
 assert.equal(await p.locator('#research details').count(),7)
 await check()
 await go('compare.html')
 await p.waitForSelector('#matrix th')
 for(let i=0;i<6;i++){
   await p.selectOption('#goal',String(i))
   assert(await p.locator('#matrix th').count()>=4)
 }
 await p.selectOption('#add','LangGraph')
 await p.selectOption('#add','CrewAI')
 await p.reload();await p.waitForSelector('#matrix th')
 assert.equal(await p.locator('#matrix th').count(),6)
 await p.click('#matrix button')
 assert.equal(await p.locator('#references .tile').count(),18)
 await check()
 // Additional pages
 assert.deepEqual(errors,[])
 console.log(width,'OK')
 await p.close()
 }
}finally{await browser.close();server.close()}})
