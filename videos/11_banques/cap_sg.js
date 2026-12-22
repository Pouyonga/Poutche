// Capture du vrai site (page très longue : on défile jusqu'à la phrase puis on photographie l'écran)
// usage : node cap_sg.js <url> <sortie> "phrase" [largeur] [selecteurs à masquer] [titre]
const {chromium}=require('playwright'),fs=require('fs');const [url,out,ph,L='900',cache='',tit='']=process.argv.slice(2);
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:+L,height:700},deviceScaleFactor:2.4,locale:'fr-FR'});
try{const r=await p.goto(url,{waitUntil:'domcontentloaded',timeout:45000});if(r.status()>=400)throw Error('refus '+r.status());await p.waitForTimeout(4000);
for(const n of [/continuer sans accepter/i,/tout refuser/i,/^refuser/i,/^non merci$/i,/^reject all/i]){const x=p.getByText(n).first();if(await x.isVisible().catch(()=>0)){await x.click({timeout:2000}).catch(()=>{});await p.waitForTimeout(1500);break}}
for(const n of [/lire la suite/i,/afficher (plus|davantage)/i,/suite de l/i,/^plus/i]){const x=p.locator('button').filter({hasText:n}).first();if(await x.isVisible().catch(()=>false)){await x.evaluate(e=>e.click());await p.waitForTimeout(3000);break}}
if(process.env.DBG)console.log(await p.locator('button').allInnerTexts());
let q;for(let tour=0;tour<3;tour++){q=await p.evaluate(([ph,cache,tit])=>{const n=s=>s.replace(/[\s\u00a0\u202f]+/g,' ').replace(/[’‘]/g,"'");
for(const e of document.querySelectorAll('body *')){const c=getComputedStyle(e);if(c.position==='fixed'||c.position==='sticky')e.style.setProperty('display','none','important')}
if(cache)for(const e of document.querySelectorAll(cache))e.style.setProperty('display','none','important');
if(tit){scrollTo(0,+tit);return {titre:1}}
const t=n(ph).trim(),w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let s='',pos=[],k;
while(k=w.nextNode()){if(!k.parentElement||!k.parentElement.getClientRects().length||/SCRIPT|STYLE/.test(k.parentElement.tagName))continue;for(let i=0;i<k.data.length;i++){const c=n(k.data[i]);if(c===' '&&s.endsWith(' '))continue;s+=c;pos.push([k,i])}}
const i=s.indexOf(t);if(i<0)return {err:1,txt:s.slice(0,200)};const g=document.createRange();g.setStart(...pos[i]);const f=pos[i+t.length-1];g.setEnd(f[0],f[1]+1);
const st=document.createElement('style');st.textContent='::highlight(preuve){background:#ffe95c;color:#111}';document.head.append(st);g.startContainer.parentElement.scrollIntoView({block:'center',behavior:'instant'});CSS.highlights.set('preuve',new Highlight(g));
scrollTo({top:g.getBoundingClientRect().top+scrollY-300,behavior:'instant'});window.__g=g;return {}},[ph,cache,tit]);if(tit||q.err)break;await p.waitForTimeout(1200)}
if(q.err)throw Error('introuvable : '+q.txt);if(!q.titre)for(let i=0;i<4;i++){Object.assign(q,await p.evaluate(()=>{const f=()=>__g.getBoundingClientRect();document.documentElement.style.scrollBehavior='auto';scrollBy({top:f().top-300,behavior:'instant'});const r=f();return {x:r.left,y:r.top,w:r.width,h:r.height}}));await p.waitForTimeout(500)}
await p.waitForTimeout(500);await p.screenshot({path:out});
if(!q.titre)fs.writeFileSync(out.replace('.png','.json'),JSON.stringify({hl:{x:q.x/+L,y:q.y/700,w:q.w/+L,h:q.h/700},url,vraie_capture:true}));console.log(out,JSON.stringify(q))}catch(e){console.log('échec',out,e.message.slice(0,300))}await b.close()})()
