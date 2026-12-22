// Vraies captures des pages produits GiFi et Action (prix du 22 décembre 2026)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const go=async(u,liste)=>{const p=await b.newPage({viewport:{width:1300,height:1100},deviceScaleFactor:2,locale:'fr-FR'});
 await p.goto(u,{waitUntil:'domcontentloaded',timeout:40000});await p.waitForTimeout(3500);
 for(const n of [/tout refuser/i,/^refuser/i,/continuer sans accepter/i]){const x=p.getByText(n).first();if(await x.isVisible().catch(()=>0)){await x.click().catch(()=>{});await p.waitForTimeout(800);break}}
 for(let y=0;y<9000;y+=800){await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(150)}
 for(const [nom,ph] of liste){ const r=await p.evaluate(ph=>{const n=s=>s.replace(/[\s\u00a0]+/g,' ');
   let e=[...document.querySelectorAll('a,h2,h3,p,span,div')].filter(x=>x.getClientRects().length&&n(x.innerText||'').includes(ph)).sort((a,b)=>a.innerText.length-b.innerText.length)[0]; if(!e)return null;
   while(e.parentElement&&!(/€/.test(e.innerText)&&e.querySelector('img')&&e.getBoundingClientRect().height>260))e=e.parentElement;
   e.scrollIntoView({block:'center'});const q=e.getBoundingClientRect();return {w:q.width,h:q.height,t:n(e.innerText).slice(0,160),i:(e.setAttribute('data-cap','1'),1)}},ph);
  console.log(nom,JSON.stringify(r)); if(!r||r.w>700)continue; await p.waitForTimeout(900); await p.locator('[data-cap]').first().screenshot({path:`assets/${nom}.png`}); await p.evaluate(()=>document.querySelector('[data-cap]').removeAttribute('data-cap')); }
 await p.close()};
await Promise.all([
 go('https://www.gifi.fr/resultat-recherche?q=boite+de+rangement+plastique',[['p_g80','Box de rangement à roulettes plastique 80L'],['p_gbac','Bac plastique gris 40x29,8xH22,8cm'],['p_g1','Boîte de rangement plastique transparent 1L'],['p_g13','Smartstore Classic plastique transparent 13L']]),
 go('https://www.action.com/fr-fr/search/?q=bo%C3%AEte%20de%20rangement',[['p_a80','58 x 39 x 43 cm'],['p_a19','39 x 29 x 26 cm'],['p_a1','15 x 19,5 x 6 cm'],['p_a12','38.5 x 28.5 x 16.5 cm']])]);
await b.close()})()
