// Preuve de presse : VRAIE capture d'écran du site, là où se trouve l'information. Rien n'est réécrit ni remis en page.
// usage : node capture_web.js <url> <sortie.png> "phrase exacte de la page"
// Écrit : <sortie>.png        le passage, avec la phrase surlignée (seul ajout) + <sortie>.json (position, pour `entourer`)
//         <sortie>_titre.png  le haut de la page : logo du site et titre
// Texte trop petit (10-K…) : LARGEUR=620 node capture_web.js … rétrécit la fenêtre, donc agrandit le texte.
// Photos de presse : cadrage au-dessus ou en dessous quand c'est possible (droits). Toujours regarder les 2 images.
// Site qui bloque les robots, mur payant, phrase introuvable : échec. Prendre une autre source ou demander la capture au créateur.
const {chromium}=require('playwright'); const fs=require('fs');
const [url,out,phrase]=process.argv.slice(2);
if(!phrase||!/\.png$/.test(out)){ console.error('usage : node capture_web.js <url> <sortie.png> "phrase exacte"'); process.exit(1); }
const L=+process.env.LARGEUR||1120,H=1000,MIN=Math.min(720,L);   // fenêtre étroite : texte lisible une fois à l'écran
// COOKIES=oui : accepte les cookies, pour un site qui propose « accepter ou s'abonner » (Larousse). Navigateur jetable, sans donnée personnelle.
const REFUS=process.env.COOKIES==='oui'?/^(j'accepte|tout accepter|accepter)\b/i:/^(continuer sans accepter|tout refuser|refuser( tout| et continuer| et fermer)?|je refuse|reject( all)?( cookies)?|decline( all)?( cookies)?|only necessary|necessary only|deny( all)?)\b/i;
(async()=>{
 const br=await chromium.launch(); let code=0;
 try{
  const p=await br.newPage({viewport:{width:L,height:H},deviceScaleFactor:L<900?3:2,locale:/\.fr\//.test(url)?'fr-FR':'en-US'});
  const rep=await p.goto(url,{waitUntil:'domcontentloaded',timeout:45000});
  if(rep&&rep.status()>=400) throw new Error('le site refuse la page ('+rep.status()+')');
  await p.waitForTimeout(process.env.COOKIES==='oui'?7000:3500);
  for(const f of p.frames()) for(const b of await f.locator('button,a,[role=button],span').filter({hasText:REFUS}).all().catch(()=>[]))
   if(await b.isVisible().catch(()=>false)){ await b.click({timeout:2000}).catch(()=>{}); await p.waitForTimeout(process.env.COOKIES==='oui'?6000:1200); break; }
  // chargement des images différées, puis retour en haut
  for(let y=0;y<6000;y+=900){ await p.evaluate(y=>scrollTo(0,y),y); await p.waitForTimeout(120); }
  await p.evaluate(()=>scrollTo(0,0)); await p.waitForTimeout(500);
  const r=await p.evaluate(([ph,col])=>{
   const n=s=>s.replace(/[\s\u00a0\u202f]+/g,' ').replace(/[’‘]/g,"'").replace(/[“”]/g,'"');
   // fenêtres flottantes (cookies, abonnement, pub) : masquées ; un en-tête collant est remis à sa place
   for(const e of document.querySelectorAll('body *')){ const c=getComputedStyle(e);
    if(c.position==='fixed'||c.position==='sticky'){ const b=e.getBoundingClientRect();
     if(c.position==='fixed'&&!(b.top<=5&&b.height<220&&b.width>innerWidth*.8)) e.style.setProperty('display','none','important');
     else e.style.setProperty('position',c.position==='fixed'?'absolute':'relative','important'); } }
   for(const e of [document.documentElement,document.body]) e.style.setProperty('overflow','visible','important');
   const cible=n(ph).trim(); let rg=null,bloc=null;
   const blocs=[...document.querySelectorAll('p,li,blockquote,h1,h2,h3,h4,td,div,span')].filter(e=>e.getClientRects().length&&n(e.textContent).includes(cible)&&!e.closest('footer,aside,nav')).sort((a,b)=>a.textContent.length-b.textContent.length);
   for(const el of blocs){
    const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT); let s='',pos=[],k;
    while(k=w.nextNode()) for(let i=0;i<k.data.length;i++){ const c=n(k.data[i]); if(c===' '&&s.endsWith(' ')) continue; s+=c; pos.push([k,i]); }
    const i=s.indexOf(cible); if(i<0) continue;
    rg=document.createRange(); rg.setStart(...pos[i]); const f=pos[i+cible.length-1]; rg.setEnd(f[0],f[1]+1);
    if(rg.getBoundingClientRect().height>0){ bloc=el; break; } rg=null; }
   if(!rg) return {err:'phrase introuvable (ou cachée) dans la page'};
   for(let e=bloc;e;e=e.parentElement){ const c=getComputedStyle(e); if(/blur/.test(c.filter)||+c.opacity<.3) return {err:'passage flouté : article payant'}; }
   while(bloc.parentElement&&getComputedStyle(bloc).display.startsWith('inline')) bloc=bloc.parentElement;
   const st=document.createElement('style'); st.textContent='::highlight(preuve){background:'+col+';color:#111}'; document.head.append(st);
   CSS.highlights.set('preuve',new Highlight(rg));
   const B=b=>({x:b.left+scrollX,y:b.top+scrollY,w:b.width,h:b.height}), b=B(rg.getBoundingClientRect());
   const h1=[...document.querySelectorAll('h1')].filter(e=>e.getClientRects().length&&n(e.innerText).trim().length>8).sort((a,b)=>parseFloat(getComputedStyle(b).fontSize)-parseFloat(getComputedStyle(a).fontSize))[0];
   const ph1=[...document.querySelectorAll('img,video,picture,iframe,figure')].map(e=>B(e.getBoundingClientRect())).filter(i=>i.w>280&&i.h>140);
   return {b,col:B(bloc.getBoundingClientRect()),large:document.documentElement.clientWidth,t:h1&&{...B(h1.getBoundingClientRect()),txt:n(h1.innerText).trim()},im:ph1,haut:document.documentElement.scrollHeight};
  },[phrase,process.env.SURLIGNE||'#ffe95c']);
  if(r.err) throw new Error(r.err);
  await p.waitForTimeout(400);
  const cadre=(bloc,av,ap)=>{   // agrandit autour du bloc sans prendre de grande photo
   let a=Math.max(0,bloc.y-av),z=Math.min(r.haut,bloc.y+bloc.h+ap);
   for(const i of r.im){ if(i.y+i.h<=bloc.y+4&&i.y+i.h>a) a=i.y+i.h+4; if(i.y>=bloc.y+bloc.h-4&&i.y<z) z=i.y-6; }
   if(z-a<bloc.h+20){ a=Math.max(0,bloc.y-25); z=Math.min(r.haut,bloc.y+bloc.h+25); }   // page où des cadres invisibles recouvrent le texte
   return {x:0,y:a,width:Math.min(L,r.large),height:z-a}; };
  const c=cadre(r.b,150,150);   // resserré sur la colonne de texte : lisible sur téléphone
  const x0=Math.max(0,Math.min(r.col.x,r.b.x)-50),x1=Math.min(r.large,Math.max(x0+MIN,Math.min(r.col.x+r.col.w,L)+50));
  c.x=Math.max(0,Math.min(x0,x1-MIN)); c.width=x1-c.x;
  await p.screenshot({path:out,clip:c,fullPage:true});
  fs.writeFileSync(out.replace(/\.png$/,'.json'),JSON.stringify({hl:{x:(r.b.x-c.x)/c.width,y:(r.b.y-c.y)/c.height,w:r.b.w/c.width,h:r.b.h/c.height},url,vraie_capture:true}));
  if(r.t){ await p.evaluate(()=>CSS.highlights.clear()); await p.screenshot({path:out.replace(/\.png$/,'_titre.png'),clip:cadre(r.t,Math.min(r.t.y,420),190),fullPage:true}); }
  console.log('capture :',out,'|',r.t?r.t.txt:'(pas de titre trouvé)');
 }catch(e){ console.error('échec :',e.message.split('\n')[0]); code=1; }
 await br.close(); process.exit(code);
})();
