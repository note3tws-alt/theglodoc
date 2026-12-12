const {chromium}=require('playwright');const http=require('http');const fs=require('fs');const path=require('path');
const root=path.resolve('site-seo');
const types={'.html':'text/html','.css':'text/css','.js':'text/javascript','.jpg':'image/jpeg','.webp':'image/webp','.png':'image/png','.svg':'image/svg+xml','.xml':'text/xml','.txt':'text/plain','.pdf':'application/pdf','.woff2':'font/woff2','.mp4':'video/mp4'};
const srv=http.createServer((q,r)=>{let u=decodeURIComponent(q.url.split('?')[0]);let f=path.join(root,u);
 if(fs.existsSync(f)&&fs.statSync(f).isDirectory())f=path.join(f,'index.html');
 if(!fs.existsSync(f)){r.writeHead(404,{'content-type':'text/html'});return r.end(fs.readFileSync(path.join(root,'404.html')));}
 r.writeHead(200,{'content-type':types[path.extname(f)]||'application/octet-stream'});r.end(fs.readFileSync(f));});
(async()=>{await new Promise(r=>srv.listen(8099,r));
const b=await chromium.launch();const pages=['/','/about/','/health-education/','/womens-health/','/gut-health/','/skin-and-hair/','/medical-cosmetology/','/videos/','/brand-partnerships/','/media-kit/','/contact/','/editorial-policy/','/medical-disclaimer/','/privacy-policy/','/terms/','/nope'];
const bad=[];const seen=new Set();
for(const vp of [{width:1280,height:800},{width:820,height:1180},{width:390,height:800},{width:360,height:740}]){
 const ctx=await b.newContext({viewport:vp});
 for(const p of pages){const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
  pg.on('requestfailed',r=>{if(r.url().startsWith('http://localhost'))errs.push('reqfail '+r.url())});
  pg.on('response',r=>{if(r.url().startsWith('http://localhost')&&r.status()>=400&&p!=='/nope')errs.push(r.status()+' '+r.url())});
  await pg.goto('http://localhost:8099'+p,{waitUntil:'networkidle'});
  const d=await pg.evaluate(()=>{const j=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>{try{JSON.parse(s.textContent);return 1}catch(e){return 0}});
   return {title:document.title,desc:(document.querySelector('meta[name=description]')||{}).content,canon:(document.querySelector('link[rel=canonical]')||{}).href,h1:document.querySelectorAll('h1').length,h2:document.querySelectorAll('h2').length,
   ov:document.documentElement.scrollWidth>innerWidth+1,ld:j,noalt:[...document.images].filter(i=>!i.hasAttribute('alt')).length,broken:[...document.images].filter(i=>i.complete&&!i.naturalWidth).length,
   links:[...document.querySelectorAll('a[href^="/"]')].map(a=>a.getAttribute('href')),forms:[...document.forms].map(f=>f.name)}});
  if(vp.width===1280){console.log(p.padEnd(24),String(d.title.length).padStart(3),String((d.desc||'').length).padStart(4),'h1:'+d.h1,'h2:'+d.h2,'ld:'+d.ld.join(''),'forms:'+d.forms.join(','),d.canon||'-');d.links.forEach(l=>seen.add(l.split('#')[0]||'/'));}
  if(d.ov)bad.push(vp.width+' overflow '+p);if(d.noalt)bad.push('noalt '+p);if(d.broken)bad.push('broken img '+p);if(d.h1!==1)bad.push('h1 count '+p+' '+d.h1);errs.forEach(e=>bad.push(p+' '+e));
  await pg.close();}
 await ctx.close();}
// link check
const ctx=await b.newContext();for(const l of seen){const r=await ctx.request.get('http://localhost:8099'+l);if(r.status()!==200)bad.push('link '+l+' '+r.status());}
// form submission check (live flag) 
const pg=await ctx.newPage();let posted=null;await pg.route('**/',r=>{if(r.request().method()==='POST'){posted=r.request().postData();r.fulfill({status:200,body:'ok'})}else r.continue()});
await pg.goto('http://localhost:8099/contact/#general');await pg.waitForTimeout(300);await pg.fill('#c-name','Test');await pg.fill('#c-email','a@b.co');await pg.selectOption('#c-reason','A brand partnership');await pg.fill('#c-msg','hello');await pg.click('button[type=submit]');await pg.waitForTimeout(600);
console.log('form posted:',posted);console.log('status:',await pg.textContent('.enq-status'));
// partnership form
const pp=await ctx.newPage();let pposted=null;await pp.route('**/',r=>{if(r.request().method()==='POST'){pposted=r.request().postData();r.fulfill({status:200,body:'ok'})}else r.continue()});
await pp.goto('http://localhost:8099/brand-partnerships/');
for(const [sel,v] of [['#p-company','Acme Health'],['#p-name','Test'],['#p-email','a@b.co'],['#p-website','https://acme.example'],['#p-country','UAE'],['#p-goals','Awareness'],['#p-audience','Women 25-40'],['#p-deliv','2 Reels'],['#p-time','March']])await pp.fill(sel,v);
await pp.selectOption('#p-industry','Hospital or clinic');await pp.selectOption('#p-type','Health awareness campaign');
await pp.click('button[type=submit]');await pp.waitForTimeout(300);if(pposted)bad.push('partnership form posted without consent checkbox');
await pp.check('input[name=standards_ack]');await pp.click('button[type=submit]');await pp.waitForTimeout(600);
console.log('partnership posted:',pposted);console.log('status:',await pp.textContent('.enq-status'));
const dl=await ctx.request.get('http://localhost:8099/media-kit/theglodoc-media-kit.pdf');console.log('pdf:',dl.status(),(await dl.body()).length,'bytes');
// analytics events
const ev=await pp.evaluate(()=>window.dataLayer.map(a=>a[1]).filter(Boolean));console.log('events:',ev.join(','));
// mobile menu
const m=await b.newContext({viewport:{width:390,height:800}});const mp=await m.newPage();await mp.goto('http://localhost:8099/about/');await mp.click('.menu-btn');await mp.waitForTimeout(600);console.log('menu links visible:',await mp.locator('#mobile-nav a:visible').count(),'expanded:',await mp.getAttribute('.menu-btn','aria-expanded'));await mp.keyboard.press('Escape');await mp.waitForTimeout(500);console.log('menu closed:',await mp.getAttribute('.menu-btn','aria-expanded'));
// homepage animation hooks still present
await pg.goto('http://localhost:8099/');console.log('letters:',await pg.locator('.nm .l').count(),'bignum:',await pg.textContent('.bignum'),'followers:',await pg.textContent('.cred-row [data-site=instagramFollowers]'));
await pg.goto('http://localhost:8099/videos/');await pg.click('.vlib .vcard >> nth=2');await pg.waitForTimeout(500);console.log('yt lightbox iframe:',await pg.getAttribute('.lightbox iframe','src'));await pg.keyboard.press('Escape');await pg.waitForTimeout(400);
await pg.goto('http://localhost:8099/');await pg.click('.showcase .work .frame >> nth=0');await pg.waitForTimeout(800);console.log('brand video:',await pg.evaluate(()=>{const v=document.querySelector('.lightbox video');return v&&[v.currentSrc,v.readyState>0]}));await pg.keyboard.press('Escape');
await pg.click('.faq summary >> nth=0');await pg.waitForTimeout(700);console.log('faq open:',await pg.evaluate(()=>document.querySelector('.faq').open));
const cq=await ctx.newPage();let qposted=null;await cq.route('**/',r=>{if(r.request().method()==='POST'){qposted=r.request().postData();r.fulfill({status:200,body:'ok'})}else r.continue()});
await cq.goto('http://localhost:8099/contact/#brand');await cq.waitForTimeout(300);await cq.fill('#q-name','T');await cq.fill('#q-email','a@b.co');await cq.fill('#q-company','Acme');await cq.selectOption('#q-type','Health awareness campaign');await cq.fill('#q-msg','hi');await cq.click('[data-pane=brand] button[type=submit]');await cq.waitForTimeout(500);console.log('quick form posted:',qposted);
await cq.goto('http://localhost:8099/videos/');await cq.click('.filters [data-f=skin]');console.log('filter skin visible:',await cq.locator('.vlib .vcard:visible').count());
console.log('PROBLEMS:',bad.length?bad:'none');await b.close();srv.close();})();
