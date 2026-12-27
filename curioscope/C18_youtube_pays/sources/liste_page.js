// Capture longue de la vraie page de YouTube (en-tête + liste) et position de chaque ligne : node sources/liste_page.js <numéro> <langue> <sortie sans extension> [largeur]
const {execSync}=require('child_process');const {chromium}=require(execSync('npm root -g').toString().trim()+'/playwright');const fs=require('fs');
const [n,hl,out,L=760]=process.argv.slice(2);
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:+L,height:1000},deviceScaleFactor:3,locale:hl});
await p.goto(`https://support.google.com/youtube/answer/${n}?hl=${hl}`,{waitUntil:'networkidle',timeout:45000}).catch(()=>{});await p.waitForTimeout(1500);
const r=await p.evaluate(()=>{for(const e of document.querySelectorAll('body *')){const c=getComputedStyle(e);if(c.position==='fixed'||c.position==='sticky')e.style.setProperty('position','absolute','important')}
 for(const b of document.querySelectorAll('button'))if(/refuser|reject|OK|compris/i.test(b.innerText)&&b.innerText.length<30){}
 const a=document.querySelector('article')||document.body,B=e=>{const q=e.getBoundingClientRect();return{x:q.left+scrollX,y:q.top+scrollY,w:q.width,h:q.height}};
 return {art:B(a),li:[...a.querySelectorAll('li')].map(e=>{const g=document.createRange();g.selectNodeContents(e);return{t:e.innerText.trim(),...B(g)}}).filter(e=>e.t&&e.h>5)}});
const c={x:0,y:Math.max(0,r.art.y-90),width:+L,height:Math.min(r.art.h+130,7900)};await p.screenshot({path:out+'.png',clip:c,fullPage:true});
fs.writeFileSync(out+'.json',JSON.stringify({w:c.width,h:c.height,li:r.li.map(e=>({t:e.t,x:e.x-c.x,y:e.y-c.y,w:e.w,h:e.h}))}));console.log(out,c,r.li.length);await b.close()})();
