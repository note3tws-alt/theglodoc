// Screenshots of the built site. Usage: node seo/shot.js <outdir> [scale] [page...]
// Serves site-seo/ on :8098; desktop 1440x900 and phone 390x844, full page, after scrolling so reveals have run.
const {chromium}=require('playwright');const http=require('http');const fs=require('fs');const path=require('path');
const root=path.resolve('site-seo');const types={'.html':'text/html','.css':'text/css','.js':'text/javascript','.jpg':'image/jpeg','.webp':'image/webp','.png':'image/png','.svg':'image/svg+xml','.woff2':'font/woff2','.mp4':'video/mp4'};
const srv=http.createServer((q,r)=>{let f=path.join(root,decodeURIComponent(q.url.split('?')[0]));if(fs.existsSync(f)&&fs.statSync(f).isDirectory())f=path.join(f,'index.html');if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':types[path.extname(f)]||'text/plain'});r.end(fs.readFileSync(f))});
const [out='shots',scale='1',...want]=process.argv.slice(2);
const pages=want.length?want:['/','/about/','/consultations/','/health-education/','/womens-health/','/videos/','/brand-partnerships/','/media-kit/','/contact/','/privacy-policy/'];
(async()=>{fs.mkdirSync(out,{recursive:true});await new Promise(r=>srv.listen(8098,r));const b=await chromium.launch();
for(const [tag,vp] of [['desktop',{width:1440,height:900}],['phone',{width:390,height:844}]]){
 const c=await b.newContext({viewport:vp,deviceScaleFactor:+scale});
 for(const p of pages){const pg=await c.newPage();await pg.goto('http://localhost:8098'+p,{waitUntil:'networkidle'});
  await pg.evaluate(()=>document.querySelectorAll('img[loading=lazy]').forEach(i=>{i.loading='eager';i.decoding='sync'}));
  await pg.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=400){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,60));}window.scrollTo(0,0);document.querySelectorAll('[data-reveal]').forEach(e=>e.classList.add('is-in'));});
  await pg.waitForLoadState('networkidle');await pg.waitForTimeout(1600);
  const n=(p==='/'?'home':p.replace(/\//g,''));await pg.screenshot({path:`${out}/${n}-${tag}.png`,fullPage:true});await pg.close();}
 await c.close();}
await b.close();srv.close();})();
