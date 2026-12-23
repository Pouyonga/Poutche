// Pages à publicités mouvantes : une seule ouverture, on attend que la page soit stable, puis une capture par phrase (seul ajout : le surligneur)
// usage : node cap2.js url largeur haut  nom "phrase" nom "phrase"…
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const [u,L,H,...r]=process.argv.slice(2);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:+L,height:1000},deviceScaleFactor:2.5});
await p.route(/doubleclick|googlesyndication|adservice|amazon-adsystem|taboola|criteo/,x=>x.abort());
await p.goto(u,{waitUntil:'domcontentloaded',timeout:40000});await p.waitForTimeout(3000);
for(let y=0;y<16000;y+=1200){await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(90)}
await p.evaluate(()=>{for(const e of document.querySelectorAll('body *')){const c=getComputedStyle(e);if(c.position=='fixed'||c.position=='sticky')e.style.setProperty('display','none','important')}for(const e of [document.documentElement,document.body])e.style.setProperty('overflow','visible','important');const s=document.createElement('style');s.textContent='::highlight(preuve){background:#ffe95c;color:#111}';document.head.append(s)});
for(let i=0;i<r.length;i+=2){const f=()=>p.evaluate(ph=>{const n=s=>s.replace(/[\s\u00a0\u202f]+/g,' ').replace(/[’‘]/g,"'").replace(/[“”]/g,'"');const q=n(ph);
const E=[...document.querySelectorAll('p,li,h1,h2')].find(e=>e.getClientRects().length&&n(e.textContent).includes(q));if(!E)return null;
const w=document.createTreeWalker(E,4);let s='',P=[],k;while(k=w.nextNode())for(let i=0;i<k.data.length;i++){const c=n(k.data[i]);if(c==' '&&s.endsWith(' '))continue;s+=c;P.push([k,i])}
const a=s.indexOf(q),g=document.createRange();g.setStart(...P[a]);const z=P[a+q.length-1];g.setEnd(z[0],z[1]+1);CSS.highlights.set('preuve',new Highlight(g));E.scrollIntoView({block:'center'});
const o=g.getBoundingClientRect();scrollBy(0,o.top+o.height/2-500);const m=g.getBoundingClientRect(),d=E.getBoundingClientRect();return{x:m.left,y:m.top,w:m.width,h:m.height,cx:d.left,cw:d.width,lh:parseFloat(getComputedStyle(E).lineHeight)||28}},r[i+1]);
let o=await f();if(!o){console.log('ECHEC',r[i]);continue}await p.waitForTimeout(700);o=await f();await p.waitForTimeout(150);
const nl=+H,top=o.y-nl*o.lh-2,c={x:Math.max(0,o.cx-30),y:top,width:Math.min(+L-Math.max(0,o.cx-30),o.cw+60),height:o.h+2*nl*o.lh+4};
await p.screenshot({path:`assets/${r[i]}.png`,clip:c});fs.writeFileSync(`assets/${r[i]}.json`,JSON.stringify({source:u,hl:{x:(o.x-c.x)/c.width,y:(o.y-c.y)/c.height,w:o.w/c.width,h:o.h/c.height}}));console.log('ok',r[i])}
await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,200));process.exit(1)})
