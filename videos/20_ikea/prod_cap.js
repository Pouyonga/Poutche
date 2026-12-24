// Fiches produits ikea.com/fr telles quelles (photo, nom, prix). usage : node prod_cap.js nom url
const {chromium}=require('playwright');(async()=>{const [n,u]=process.argv.slice(2);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1500,height:860},deviceScaleFactor:1.5,locale:'fr-FR'});
await p.goto(u,{waitUntil:'domcontentloaded',timeout:40000});await p.waitForTimeout(3500);
await p.getByText("Continuer sans accepter").first().click({timeout:4000}).catch(()=>{});
await p.waitForTimeout(1500);
const y=await p.evaluate(()=>{const e=document.querySelector('.pip-price-module,[class*=price-module]');const r=e&&e.getBoundingClientRect();return r&&{x:r.left,y:r.top+scrollY,w:r.width,h:r.height}});
await p.evaluate(y=>scrollTo(0,y),Math.max(0,(y?y.y:300)-330));await p.waitForTimeout(700);
await p.screenshot({path:`assets/${n}.png`});console.log('ok',n,JSON.stringify(y));await b.close()})().catch(e=>{console.log('ECHEC',process.argv[2],e.message.slice(0,150));process.exit(1)})
