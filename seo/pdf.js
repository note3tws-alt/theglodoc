// Renders a local HTML file with Chromium. Usage: node seo/pdf.js <in.html> <out.pdf|out.png>
// .pdf -> A4 PDF (media kit); .png -> 1200x630 screenshot (social share image).
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [inp,out]=process.argv.slice(2);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1200,height:630}});
await p.goto('file://'+path.resolve(inp),{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);
if(out.endsWith('.png'))await p.screenshot({path:out});
else await p.pdf({path:out,format:'A4',printBackground:true,preferCSSPageSize:true});
await b.close();console.log('wrote',out);})();
