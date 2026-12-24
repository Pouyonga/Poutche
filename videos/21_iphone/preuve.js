// Captures sur mesure (pages dont les prix s'affichent par script). Seul ajout : le surlignage. usage : node preuve.js [filtre]
const {chromium}=require('playwright'),fs=require('fs');
const BUY='https://www.apple.com/fr/shop/buy-iphone/iphone-17',R='https://support.apple.com/fr-fr/iphone/repair/';
// nom, url, texte de l'élément à surligner, hauteur avant/après, marge gauche/droite, action
const J=[
['w_prix',BUY,'1 119 €',260,330,null],
['w_ecr17',R+'screen-replacement','€405',330,120,'iPhone 17'],
['w_ecr15',R+'screen-replacement','€338,99',330,120,'iPhone 15'],
['w_bat17',R+'battery-replacement','€109',330,120,'iPhone 17'],
['w_bat15',R+'battery-replacement','€109',330,120,'iPhone 15'],
['w_care','https://www.apple.com/fr/applecare/','129,99 €',230,200,null],
['w_yt','https://apps.apple.com/fr/app/youtube/id544007664','16,99 €',200,240,'ACHATS']];
(async()=>{const b=await chromium.launch();await Promise.all(J.filter(j=>!process.argv[2]||new RegExp(process.argv[2]).test(j[0])).map(async([n,u,t,av,ap,act])=>{const p=await b.newPage({locale:'fr-FR',viewport:{width:900,height:1000},deviceScaleFactor:2});try{
await p.goto(u,{waitUntil:'domcontentloaded'});await p.waitForTimeout(6000);
for(let y=0;y<5000;y+=800){await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(100)}
if(act&&act!=='ACHATS'){for(const s of await p.locator('select.device-dropdown').all()) await s.selectOption({label:act}).catch(()=>{});await p.waitForTimeout(2500);
 for(const s of await p.locator('select.model-dropdown').all()) await s.selectOption({label:act}).catch(()=>{});await p.waitForTimeout(2500)}
if(n==='w_256')await p.evaluate(()=>{[...document.querySelectorAll('label.form-selector-label')].find(e=>/256/.test(e.textContent))?.scrollIntoView()});if(act==='ACHATS'){await p.evaluate(()=>{for(const d of document.querySelectorAll('details'))d.open=true});await p.locator('text=Achats intégrés').first().click({timeout:3000}).catch(()=>{});await p.waitForTimeout(800)}
if(n==='w_care')await p.evaluate(()=>{const c=document.querySelector('table').closest('.modal-content-container');c.style.cssText='padding:40px 60px;width:900px;background:#fff';document.body.innerHTML='';document.body.append(c);c.querySelectorAll('*').forEach(e=>{e.style.visibility='visible'});c.style.visibility='visible'});
const r=await p.evaluate(t=>{const n=s=>s.replace(/[\s\u00a0\u202f]+/g,' ').trim();const st=document.createElement('style');st.textContent='::highlight(preuve){background:#ffe95c;color:#111}';document.head.append(st);
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let k;while(k=w.nextNode()){const e=k.parentElement;if(!n(k.data).includes(t)||!e.getClientRects().length||(getComputedStyle(e).visibility==='hidden'))continue;const q=document.createRange();q.selectNodeContents(k);const b=q.getBoundingClientRect();if(b.width<8&&t!=='x'||b.left<0||b.right>innerWidth)continue;
CSS.highlights.set('preuve',new Highlight(q));for(const f of document.querySelectorAll('body *')){const c=getComputedStyle(f);if(c.position==='fixed'||c.position==='sticky')f.style.setProperty('position','static','important')}
const z=q.getBoundingClientRect();return{x:z.left+scrollX,y:z.top+scrollY,w:z.width,h:z.height}}return 0},t);if(!r)throw Error('introuvable');
const y0=Math.max(0,r.y-av),H=r.h+av+ap;await p.screenshot({path:`assets/${n}.png`,fullPage:true,clip:{x:0,y:y0,width:900,height:H}});
fs.writeFileSync(`assets/${n}.json`,JSON.stringify({url:u,vraie_capture:true,hl:{x:r.x/900,y:(r.y-y0)/H,w:r.w/900,h:r.h/H}}));console.log('ok',n)}catch(e){console.log('ECHEC',n,e.message.slice(0,120))}}));await b.close()})()
