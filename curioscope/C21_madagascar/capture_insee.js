// Insee : le chiffre est dans le 2e onglet de la page ; on l'ouvre comme un lecteur, puis on capture. node capture_insee.js
const {chromium}=require('playwright'),fs=require('fs');const url='https://www.insee.fr/fr/statistiques/6467148';
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:760,height:1000},deviceScaleFactor:3,locale:'fr-FR'});
await p.goto(url,{waitUntil:'domcontentloaded',timeout:40000});await p.waitForTimeout(3000);
for(const t of ['Continuer sans accepter','Tout refuser','Refuser']){const x=p.getByText(t,{exact:false}).first();if(await x.isVisible().catch(()=>0)){await x.click();break}}
await p.locator('[href="#onglet-2"],[aria-controls="onglet-2"],[data-target="#onglet-2"]').first().click({timeout:5000}).catch(async e=>console.log('onglet',await p.evaluate(()=>[...document.querySelectorAll('[class*=onglet] a,[role=tab],[class*=onglet] button')].map(x=>x.outerHTML.slice(0,200)).join('\n'))));
await p.waitForTimeout(800);
const r=await p.evaluate(()=>{for(const e of document.querySelectorAll('body *')){const c=getComputedStyle(e);if(c.position==='fixed')e.style.setProperty('display','none','important')}
const e=[...document.querySelectorAll('p')].find(e=>/18\s%\s+le kibushi/.test(e.textContent));const w=document.createTreeWalker(e,4);let s='',pos=[],k;while(k=w.nextNode())for(let i=0;i<k.data.length;i++){s+=k.data[i];pos.push([k,i])}
const m=/18\s%\s+le kibushi/.exec(s),g=document.createRange();g.setStart(...pos[m.index]);const f=pos[m.index+m[0].length-1];g.setEnd(f[0],f[1]+1);
const st=document.createElement('style');st.textContent='::highlight(preuve){background:#ffd9a0;color:#111}';document.head.append(st);CSS.highlights.set('preuve',new Highlight(g));
const q=x=>{const b=x.getBoundingClientRect();return{x:b.left+scrollX,y:b.top+scrollY,w:b.width,h:b.height}};return{b:q(g),e:q(e)}});
const c={x:Math.max(0,r.e.x-30),y:r.e.y-95,width:Math.min(760,r.e.w+60),height:r.e.h+130};
await p.screenshot({path:'assets/d_insee3.png',clip:c,fullPage:true});
fs.writeFileSync('assets/d_insee3.json',JSON.stringify({hl:{x:(r.b.x-c.x)/c.width,y:(r.b.y-c.y)/c.height,w:r.b.w/c.width,h:r.b.h/c.height},url,vraie_capture:true}));console.log(JSON.stringify(r));await b.close()})()
