// fiches INA (la page défile dans un cadre interne) : vraie capture de la fenêtre, phrase surlignée. node capture_ina.js nom "url" "phrase"
const {chromium}=require('playwright'),fs=require('fs');const [nom,url,ph]=process.argv.slice(2);
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:540,height:1000},deviceScaleFactor:3,locale:'fr-FR'});await p.goto(url,{waitUntil:'domcontentloaded',timeout:45000});await p.waitForTimeout(4000);
const r=await p.evaluate(ph=>{const n=s=>s.replace(/[\s\u00a0\u202f]+/g,' ').replace(/[’‘]/g,"'"),c=n(ph);
 for(const el of [...document.querySelectorAll('p,li,div')].filter(e=>n(e.textContent).includes(c)).sort((a,b)=>a.textContent.length-b.textContent.length)){
  const w=document.createTreeWalker(el,4);let s='',pos=[],k;while(k=w.nextNode())for(let i=0;i<k.data.length;i++){const q=n(k.data[i]);if(q===' '&&s.endsWith(' '))continue;s+=q;pos.push([k,i])}
  const i=s.indexOf(c);if(i<0)continue;const g=document.createRange();g.setStart(...pos[i]);const f=pos[i+c.length-1];g.setEnd(f[0],f[1]+1);if(!g.getBoundingClientRect().height)continue;
  const st=document.createElement('style');st.textContent='::highlight(preuve){background:#ffd08a;color:#111}';document.head.append(st);CSS.highlights.set('preuve',new Highlight(g));
  el.scrollIntoView({block:'center'});let q=g.getBoundingClientRect();for(let e=el;e;e=e.parentElement)if(e.scrollHeight>e.clientHeight+5&&/auto|scroll/.test(getComputedStyle(e).overflowY)){e.scrollTop+=q.top-450;q=g.getBoundingClientRect()}
  return {x:q.left,y:q.top,w:q.width,h:q.height}}return null},ph);
if(!r){console.log(nom,'introuvable');process.exit(1)}await p.waitForTimeout(500);const h=300,y=Math.max(0,Math.min(1000-h,r.y+r.h/2-h/2));await p.screenshot({path:`assets/${nom}.png`,clip:{x:0,y,width:540,height:h}});
fs.writeFileSync(`assets/${nom}.json`,JSON.stringify({hl:{x:r.x/540,y:(r.y-y)/h,w:r.w/540,h:r.h/h},url,vraie_capture:true}));console.log(nom,JSON.stringify(r));await b.close()})()
