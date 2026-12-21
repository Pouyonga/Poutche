const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1400,height:900},deviceScaleFactor:2});
 await p.goto('file://'+process.cwd()+'/10k.htm',{waitUntil:'domcontentloaded'});
 // find table containing "Revenues from franchised restaurants consisted of"
 const ok=await p.evaluate(()=>{
  const all=[...document.querySelectorAll('div,p,span')].filter(e=>e.childElementCount<3&&/Revenues from franchised restaurants consisted of/.test(e.textContent));
  if(!all.length) return 'nohead';
  let el=all[all.length-1]; let t=el; while(t&&t.tagName!=='TABLE'){ t=t.nextElementSibling||t.parentElement.nextElementSibling; if(t&&t.querySelector&&t.querySelector('table')&&t.tagName!=='TABLE') t=t.querySelector('table'); }
  if(!t) return 'notable';
  const wrap=document.createElement('div'); wrap.id='cap'; wrap.style.cssText='background:#fff;padding:40px 50px;width:1100px';
  const h=el.cloneNode(true); wrap.appendChild(h); const tc=t.cloneNode(true); tc.style.width='100%'; wrap.appendChild(tc);
  for(const tr of tc.querySelectorAll('tr')){ if(/^\s*Rents/.test(tr.textContent)) {tr.id='rents'; [...tr.querySelectorAll('td')].forEach(td=>td.style.background='#fff3a0');}}
  document.body.innerHTML=''; document.body.style.background='#fff'; document.body.appendChild(wrap); return 'ok';
 });
 console.log(ok);
 await p.locator('#cap').screenshot({path:'doc_rents.png'});
 // second: land ownership sentence
 await p.goto('file://'+process.cwd()+'/10k.htm',{waitUntil:'domcontentloaded'});
 const ok2=await p.evaluate(()=>{
  const el=[...document.querySelectorAll('div,p,span')].filter(e=>e.childElementCount<4&&/owned approximately 56% of the land/.test(e.textContent)).pop();
  if(!el) return 'no';
  const wrap=document.createElement('div'); wrap.id='cap'; wrap.style.cssText='background:#fff;padding:40px 50px;width:1000px;font-size:20px;line-height:1.5';
  const c=el.cloneNode(true); c.innerHTML=c.innerHTML.replace(/(the Company owned approximately 56% of the land and approximately 80% of the buildings)/,'<mark style="background:#fff3a0">$1</mark>');
  wrap.appendChild(c); document.body.innerHTML=''; document.body.appendChild(wrap); return 'ok';
 });
 console.log(ok2); await p.locator('#cap').screenshot({path:'doc_land.png'});
 await b.close();})();
