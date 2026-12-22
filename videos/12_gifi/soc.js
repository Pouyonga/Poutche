const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:1000},deviceScaleFactor:2,locale:'fr-FR'});
await p.goto('https://www.societe.com/societe/gifi-mag-478725625.html',{waitUntil:'domcontentloaded'});await p.waitForTimeout(3500);
for(const n of [/tout refuser/i,/continuer sans accepter/i,/^refuser/i]){const x=p.getByText(n).first();if(await x.isVisible().catch(()=>0)){await x.click().catch(()=>{});break}}
const ss=await p.locator('select').evaluateAll(s=>s.map((x,i)=>[i,x.id,x.className,[...x.options].map(o=>o.value+':'+o.text).slice(0,5)]));console.log(JSON.stringify(ss));
const t=await p.evaluate(()=>document.body.innerText);const i=t.indexOf("Performance de l'entreprise");console.log(t.slice(i,i+500));
for(const y of ['2022','2024']){for(const [k] of ss.filter(s=>s[3].some(o=>o.includes(y))).slice(0,1)){await p.locator('select').nth(k).selectOption({label:y},{force:true}).catch(e=>console.log(e.message.slice(0,100)));await p.waitForTimeout(1500);
const t=await p.evaluate(()=>document.body.innerText);const i=t.indexOf("Performance de l'entreprise");console.log(y,t.slice(i,i+330).replace(/\n/g,'|'));
await p.evaluate(()=>{for(const e of document.querySelectorAll('body *')){if(getComputedStyle(e).position==='fixed')e.style.display='none'}});
const h=p.getByText("Performance de l'entreprise").first();const q=await h.evaluate(e=>{const r=e.getBoundingClientRect();return{x:r.x+scrollX,y:r.y+scrollY}});await p.screenshot({path:`assets/d_soc${y}.png`,fullPage:true,clip:{x:0,y:q.y-20,width:900,height:430}})}}
await b.close()})()
