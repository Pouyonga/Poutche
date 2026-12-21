// Capture lisible d'un passage du 10-K. Écrit aussi <sortie>.json avec la position de la ligne surlignée (fractions).
const {chromium}=require('playwright'); const fs=require('fs');
const [htm,out,mode,a,b]=process.argv.slice(2);
(async()=>{
 const br=await chromium.launch(); const p=await br.newPage({viewport:{width:1400,height:900},deviceScaleFactor:2});
 await p.goto('file://'+htm,{waitUntil:'domcontentloaded'});
 const ok=await p.evaluate(([mode,a,b])=>{
  const esc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
  if(mode==='tableau'){
   const el=[...document.querySelectorAll('div,p,span,td')].filter(e=>e.childElementCount<3&&new RegExp(esc(a)).test(e.textContent)).pop();
   if(!el) return 'titre introuvable';
   let t=el.closest('table')||el; while(t&&t.tagName!=='TABLE'){ t=t.nextElementSibling||t.parentElement.nextElementSibling; if(t&&t.tagName!=='TABLE'&&t.querySelector&&t.querySelector('table')) t=t.querySelector('table'); }
   if(!t) return 'tableau introuvable';
   const w=document.createElement('div'); w.id='cap'; w.style.cssText='background:#fff;padding:28px 36px;width:820px;zoom:1.5';
   if(!el.closest('table')) w.appendChild(el.cloneNode(true));
   const tc=t.cloneNode(true); tc.style.width='100%'; w.appendChild(tc);
   if(b) for(const tr of tc.querySelectorAll('tr')) if(tr.textContent.trim().startsWith(b)){tr.id='hl';[...tr.querySelectorAll('td')].forEach(td=>td.style.background='#fff3a0');break;}
   document.body.innerHTML=''; document.body.style.margin='0'; document.body.appendChild(w); return 'ok';
  } else {
   const el=[...document.querySelectorAll('div,p,span')].filter(e=>e.childElementCount<6&&e.textContent.includes(a)).pop();
   if(!el) return 'phrase introuvable';
   const w=document.createElement('div'); w.id='cap'; w.style.cssText='background:#fff;padding:28px 36px;width:700px;zoom:1.6';
   const c=el.cloneNode(true); c.style.cssText+=';font-size:20px;line-height:1.55';
   c.innerHTML=c.innerHTML.replace(new RegExp('('+esc(a).replace(/ /g,'(?:\\s|&nbsp;|<[^>]+>)+')+')'),'<mark id="hl" style="background:#fff3a0">$1</mark>');
   w.appendChild(c); document.body.innerHTML=''; document.body.style.margin='0'; document.body.appendChild(w); return 'ok';
  }},[mode,a,b]);
 if(ok!=='ok'){ console.error(ok); process.exit(1); }
 const c=await p.locator('#cap').boundingBox(); const meta={};
 if(await p.locator('#hl').count()){ const r=await p.locator('#hl').boundingBox(); meta.hl={x:(r.x-c.x)/c.width,y:(r.y-c.y)/c.height,w:r.width/c.width,h:r.height/c.height}; }
 await p.locator('#cap').screenshot({path:out}); fs.writeFileSync(out.replace(/\.png$/,'.json'),JSON.stringify(meta));
 console.log('capture :',out,JSON.stringify(meta)); await br.close();
})();
