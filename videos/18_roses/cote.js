// Cote officielle de Rungis (rnm.franceagrimer.fr) : vraie page à la date choisie, seule la ligne citée est surlignée.
// usage : node cote.js  → assets/r_<nom>.png + .json
const {chromium}=require('playwright'),fs=require('fs');
const R='ROSE Red-Naomie Pays-Bas cat.I 70cm botte',E='ROSE Equateur cat.I 70cm',R6='ROSE Red-Naomie Pays-Bas cat.I 60cm';
const L=[['j20','20-01-26',R],['f03','03-02-26',R],['f10','10-02-26',R],['f12','12-02-26',R],['f24','24-02-26',R],['e_j20','20-01-26',E],['e_f10','10-02-26',E],['e_f12','12-02-26',E],['e_f24','24-02-26',E],['a25','11-02-25',R],['a24','13-02-24',R6]];
(async()=>{const b=await chromium.launch();
await Promise.all(L.map(async([n,d,ligne],i)=>{const p=await b.newPage({viewport:{width:820,height:900},deviceScaleFactor:3,locale:'fr-FR'});await p.waitForTimeout(i*400);
 await p.goto('https://rnm.franceagrimer.fr/prix?ROSE',{waitUntil:'load'});await p.fill('#val1',d);
 await Promise.all([p.waitForNavigation({waitUntil:'load'}),p.click('#une_esp input[type=submit]')]);await p.waitForTimeout(500);
 const r=await p.evaluate(l=>{const n=s=>s.replace(/\s+/g,' ').trim();const tr=[...document.querySelectorAll('tr')].filter(t=>n(t.innerText).startsWith(l)&&!t.querySelector('tr')).pop();if(!tr)return null;
  const tds=[...tr.children].slice(0,2);tds.forEach(t=>{t.style.setProperty('background','#ffe95c','important')});
  const B=e=>{const b=e.getBoundingClientRect();return{x:b.left+scrollX,y:b.top+scrollY,w:b.width,h:b.height}};const a=B(tds[0]),z=B(tds[1]);
  const T=tr.closest('table');return{h:{x:a.x,y:a.y,w:z.x+z.w-a.x,h:a.h},t:B(T),txt:n(tr.innerText)}},ligne);
 if(!r){console.log('ABSENT',n);await p.close();return}
 const c={x:Math.max(0,r.t.x-8),y:r.t.y-6,width:Math.min(820,r.t.w+16),height:r.t.h+12};
 await p.screenshot({path:`assets/r_${n}.png`,clip:c,fullPage:true});
 fs.writeFileSync(`assets/r_${n}.json`,JSON.stringify({hl:{x:(r.h.x-c.x)/c.width,y:(r.h.y-c.y)/c.height,w:r.h.w/c.width,h:r.h.h/c.height},url:p.url(),date:d,vraie_capture:true}));
 if(n==='f12')await p.screenshot({path:'assets/r_site.png',clip:{x:0,y:0,width:820,height:Math.min(620,r.t.y+r.t.h)}});
 console.log(n,r.txt,Math.round(c.width),Math.round(c.height));await p.close()}));await b.close()})()
