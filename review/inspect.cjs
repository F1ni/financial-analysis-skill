// Review QA only. Requires an installed Playwright and Chrome.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),assert=require('assert');
(async()=>{
const browser=await chromium.launch({channel:'chrome'});
try {
const root=path.join(__dirname,'v3'), screens=path.join(root,'screens');
fs.mkdirSync(screens,{recursive:true});
const ctx=await browser.newContext({offline:true,hasTouch:true});
const page=await ctx.newPage();
page.setDefaultTimeout(4000);
const go=async name=>page.goto(pathToFileURL(path.join(root,name+'.html')).href);
for(const co of ['amd-initial','amd','sofi','meta']){
let shared;
for(const mode of ['normal','beginner']){
const name=co+'-'+mode, beginner=mode==='beginner',snap=type=>page.screenshot({path:path.join(screens,name+'-'+type+'.png')});
await go(name);
await page.emulateMedia({media:'screen'});
const hits=page.locator('.word');
const term=co==='meta'?'free cash flow':co==='sofi'?'deferred tax assets':co==='amd'?'operating leverage':'fabless';
const item=hits.filter({hasText:new RegExp('^'+term+'$','i')}).first();
const stats=await page.evaluate(()=>{
 const entries=[...document.querySelectorAll('.entry')],keys=entries.map(e=>e.id);
 assertIds();
 function assertIds(){
 const ids=[...document.querySelectorAll('[id]')].map(el=>el.id);
 if(new Set(ids).size!==ids.length||[...document.querySelectorAll('a[href^="#"],[popovertarget]')].some(a=>!document.getElementById(a.getAttribute('popovertarget')||a.hash.slice(1))))throw Error('id');
 }
 const words=[...document.querySelectorAll('.word')];
 if(words.some(w=>!document.getElementById(w.getAttribute('popovertarget').slice(6)).innerText.includes(w.nextElementSibling.querySelector('span').textContent)))throw Error('definition mismatch');
 if(new Set(words.map(w=>w.getAttribute('popovertarget'))).size!==words.length)throw Error('duplicate');
 const clone=document.body.cloneNode(true);
 clone.querySelectorAll('.lookup,.meaning,.word-link,details,.entry,.letters,#financial-glossary,nav a[href="#financial-glossary"]').forEach(e=>e.remove());
 return [keys.length,words.length,clone.textContent.trim().replace(/\s+/g,' ').replace(/Beginner|Normal/,'Mode')];
});
if(beginner){assert(stats[0]>0);assert.strictEqual(stats[2],shared)}else{shared=stats[2];assert.deepEqual(stats.slice(0,2),[0,0])}
console.log(name,stats.slice(0,2));
for(const width of [1366,390,320]){
await page.setViewportSize({width,height:850});
await page.evaluate(()=>scrollTo(0,0));
assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),name+width);
if(!beginner){
 if(width===1366)await snap('desktop');
 continue;
}
if(width===1366){
 await item.evaluate(e=>e.scrollIntoView({block:'center'}));
 await item.focus();
 await page.keyboard.press('Enter');
}else{
 await item.evaluate(e=>e.scrollIntoView({block:'center'}));
 await item.tap();
}
const pop=page.locator('.meaning:popover-open');
await pop.waitFor();
assert(await pop.evaluate(e=>e.getBoundingClientRect().right<=innerWidth+1&&e.getBoundingClientRect().bottom<=innerHeight+1&&e.scrollWidth<=e.clientWidth+1));
if(width!==320)await snap(width===1366?'desktop':'mobile');
if(width===1366){
 await page.keyboard.press('Escape');
 assert(await item.evaluate(e=>document.activeElement===e));
 await page.keyboard.press('Space');
 await pop.waitFor();
 await page.keyboard.press('Escape');
 await page.locator('#financial-glossary').evaluate(e=>e.scrollIntoView());
 await snap('glossary');
 const lesson=page.locator('details').filter({hasText:co==='meta'?'Why more sales':co==='sofi'?'Why the jump':co==='amd'?'reported and adjusted':'Why Embedded'});
 await lesson.evaluate(e=>e.scrollIntoView({block:'center'}));
 await snap('insight');
}else await pop.locator('button').tap();
assert.equal(await pop.count(),0);
}
if(beginner){
 await page.evaluate(()=>document.querySelectorAll('details').forEach(e=>e.open=false));
 await item.evaluate(e=>e.click());
}
await page.setViewportSize({width:673,height:960});
await page.emulateMedia({media:'print'});
assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('.meaning,.word')].every(e=>!e.getClientRects().length)&&[...document.querySelectorAll('.entry')].every(e=>e.getClientRects().length)));
await page.pdf({path:path.join(process.env.TEMP,name+'-print.pdf'),format:'A4',printBackground:true});
}
}
}finally{await browser.close()}
})();
