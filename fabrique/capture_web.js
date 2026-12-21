// Preuve de presse : capture du titre d'un article (ou d'un communiqué) + la phrase citée, surlignée. Écrit aussi <sortie>.json.
// usage : node capture_web.js <url | fichier.html> <sortie.png> "phrase exacte" "Nom du média, date"
// Le texte vient toujours de la page elle-même : phrase introuvable = échec. Pas de photo d'agence dans la capture (droits).
const {chromium}=require('playwright'); const fs=require('fs'),path=require('path');
const [url,out,phrase,media]=process.argv.slice(2);
if(!media){ console.error('usage : node capture_web.js <url> <sortie.png> "phrase exacte" "Média, date"'); process.exit(1); }
(async()=>{
 const br=await chromium.launch(); let code=0;
 try{
  const p=await br.newPage({viewport:{width:1400,height:900},deviceScaleFactor:2,locale:'fr-FR'});
  await p.goto(/^https?:/.test(url)?url:'file://'+path.resolve(url),{waitUntil:'domcontentloaded',timeout:45000}); await p.waitForTimeout(1500);
  const r=await p.evaluate(([ph])=>{
   const n=s=>s.replace(/[\s\u00a0\u202f]+/g,' ').replace(/[’‘]/g,"'").trim();
   const t=[...document.querySelectorAll('h1')].map(e=>n(e.innerText)).find(x=>x.length>8)||n(document.title);
   const el=[...document.querySelectorAll('p,li,blockquote,h2,h3,td,div')].filter(e=>n(e.innerText||'').includes(n(ph))).pop();
   if(!el) return {err:'phrase introuvable dans la page'};
   return {t,txt:n(el.innerText),ph:n(ph)};
  },[phrase]);
  if(r.err) throw new Error(r.err);
  const i=r.txt.indexOf(r.ph); let av=r.txt.slice(0,i),ap=r.txt.slice(i+r.ph.length);   // citation courte : un peu de contexte seulement
  if(av.length>160) av='… '+av.slice(-160).replace(/^\S*\s/,''); if(ap.length>160) ap=ap.slice(0,160).replace(/\s\S*$/,'')+' …';
  const h=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
  await p.goto('about:blank');
  await p.setContent(`<body style="margin:0"><div id="cap" style="background:#fff;width:1160px;padding:44px 54px;font-family:Georgia,'Liberation Serif',serif;color:#161616">
   <div style="font:600 22px Inter,sans-serif;letter-spacing:1px;color:#8a1c14;margin-bottom:18px">${h(media)}</div>
   <div style="font-size:46px;line-height:1.18;font-weight:700;margin-bottom:26px">${h(r.t)}</div>
   <div style="font-size:30px;line-height:1.5;border-top:2px solid #ddd;padding-top:24px">${h(av)}<mark id="hl" style="background:#fff3a0">${h(r.ph)}</mark>${h(ap)}</div></div></body>`);
  const c=await p.locator('#cap').boundingBox(),m=await p.locator('#hl').boundingBox();
  await p.locator('#cap').screenshot({path:out});
  fs.writeFileSync(out.replace(/\.png$/,'.json'),JSON.stringify({hl:{x:(m.x-c.x)/c.width,y:(m.y-c.y)/c.height,w:m.width/c.width,h:m.height/c.height},url}));
  console.log('capture :',out,'|',r.t);
 }catch(e){ console.error('échec :',e.message.split('\n')[0]); code=1; }
 await br.close(); process.exit(code);
})();
