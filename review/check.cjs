const {chromium}=require("playwright"), {pathToFileURL}=require("url"),fs=require("fs"), path=require("path"),assert=require("assert");
(async()=>{
const browser=await chromium.launch({channel:"chrome",headless:true});
try{
const p=await browser.newPage();
for(const file of ["examples/synthetic-earnings.html",...fs.readdirSync("review").filter(x=>/-(beginner|normal).html$/.test(x)).map(x=>"review/"+x)]){
const name=path.basename(file,'.html'), out='review/screens/'+name;
await p.goto(pathToFileURL(path.resolve(file)).href);
for(const width of [1366,390,320]){
await p.setViewportSize({width,height:850});
await p.emulateMedia({media:'screen'});
await p.evaluate(()=>scrollTo(0,0));
assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth && [...document.querySelectorAll('a[href^="#"]')].every(a=>document.getElementById(a.hash.slice(1)))),name+width);
if(width===320) continue;
if(name.includes('synthetic')&&width===1366) await p.screenshot({path:out+'.png'});
if(!name.includes('synthetic')){
await p.locator('figure').last().evaluate(e=>scrollBy(0,e.getBoundingClientRect().top-35));
await p.screenshot({path:out+'-'+width+'.png'});
}
}
await p.setViewportSize({width:673,height:960});
await p.emulateMedia({media:'print'});
console.log(name,await p.evaluate(()=>[document.documentElement.scrollWidth,document.querySelectorAll('figure').length,document.querySelectorAll('details').length]));
await p.pdf({path:path.join(process.env.TEMP,name+'-mode-check.pdf'),format:'A4',printBackground:true});
}
}finally{await browser.close()}
})();

