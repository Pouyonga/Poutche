// Vraie page de l'Insee, lignes surlignées (la capture automatique coupait la gauche du tableau)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({locale:'fr-FR',viewport:{width:1300,height:900},deviceScaleFactor:2});
await p.goto('https://www.insee.fr/fr/statistiques/serie/011815140',{waitUntil:'domcontentloaded',timeout:40000});await p.waitForTimeout(4000);
await p.evaluate(()=>{for(const b of document.querySelectorAll('button,a'))if(/tout accepter|tout refuser|accepter tout|refuser/i.test(b.innerText||'')){b.click();break}});await p.waitForTimeout(800);
const r=await p.evaluate(()=>{const c=[...document.querySelectorAll('td')].find(e=>e.innerText.trim()=='106,26');const tr=c.closest('tr');for(const t of tr.children)t.style.background='#ffe95c';const T=c.closest('table');T.scrollIntoView();const R=T.getBoundingClientRect(),q=tr.getBoundingClientRect();return{x:R.x,y:R.y+scrollY,w:R.width,qy:q.y+scrollY,qh:q.height,qw:q.width}});console.log(JSON.stringify(r));
const X=r.x-250,Y=r.y-82,W=800,H=283;const cl={x:X,y:Y,width:W,height:H};await p.screenshot({path:'assets/w_insee.png',clip:cl,fullPage:true});
require('fs').writeFileSync('assets/w_insee.json',JSON.stringify({hl:{x:(r.x-X)/W,y:(r.qy-Y)/H,w:r.qw/W,h:r.qh/H}}));await b.close()})()
