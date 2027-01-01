// Optional offline export. Use Playwright with its Chromium browser installed.
const { chromium } = require('playwright')
const { pathToFileURL } = require('node:url')
const path = require('node:path')
const assert = require('node:assert/strict')
async function run(){
 const browser = await chromium.launch({args:['--mute-audio']})
 try{
   const page = await browser.newPage({offline:true})
   const errors = []
   page.on('pageerror',err=>errors.push(err.message))
   await page.goto(pathToFileURL(path.resolve(__dirname,'../docs/fieldbook.html')).href)
   await page.click('[data-group="research"]')
   assert.equal(await page.locator('details:visible').count(),69)
   await page.fill('#search','GraphMeta')
   assert.equal(await page.locator('details:visible').count(),1)
   await page.click('#clear')
   assert.equal(await page.locator('details:visible').count(),295)
   assert.deepEqual(await page.evaluate(()=>Array.from(document.querySelectorAll('a[href^="#"]')).filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.href)),[])
   await page.pdf({path:process.argv[2]||'fieldbook.pdf',outline:true,tagged:true,preferCSSPageSize:true,displayHeaderFooter:true,
     headerTemplate:'<span></span>',footerTemplate:'<div style="width:100%;margin:0 16mm;font:9px sans-serif;color:#236357">AGENT SWARM ATLAS · 2027 <span style="float:right"><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'})
   assert.deepEqual(errors,[])
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1})
