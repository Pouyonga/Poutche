// capture d'un tableau du 10-K ou du haut d'une lettre. usage : node tableau.js <htm> <sortie> <texte1|texte2> <début de ligne surlignée>
const {chromium}=require('playwright'),fs=require('fs');const [h,o,t,l]=process.argv.slice(2);
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1100,height:1300},deviceScaleFactor:2});await p.goto('file://'+h);
if(t==='PAGE'){await p.evaluate(()=>document.querySelectorAll('img').forEach(i=>{if(!i.naturalWidth)i.style.visibility='hidden'}));await p.waitForTimeout(500);await p.screenshot({path:o,clip:{x:0,y:0,width:1100,height:1250}});fs.writeFileSync(o.replace('.png','.json'),'{}');return b.close()}
const r=await p.evaluate(([t,l])=>{const T=[...document.querySelectorAll('table')].filter(x=>t.split('|').every(k=>x.textContent.includes(k))).pop();if(!T)return 0;
const w=document.createElement('div');w.id='cap';w.style.cssText='background:#fff;padding:28px 36px;width:900px;zoom:1.4';const c=T.cloneNode(true);c.style.width='100%';w.appendChild(c);
for(const r of c.querySelectorAll('tr'))if(r.textContent.trim().startsWith(l)){r.id='hl';r.querySelectorAll('td').forEach(d=>d.style.background='#fff3a0');break}
document.body.innerHTML='';document.body.appendChild(w);return 1},[t,l]);if(!r)throw 'introuvable';
const c=await p.locator('#cap').boundingBox(),q=await p.locator('#hl').boundingBox();await p.locator('#cap').screenshot({path:o});
fs.writeFileSync(o.replace('.png','.json'),JSON.stringify({hl:{x:(q.x-c.x)/c.width,y:(q.y-c.y)/c.height,w:q.width/c.width,h:q.height/c.height}}));await b.close()})();
