// Capture real passages of McDonald's 2025 10-K (SEC) with highlights, at a readable size
const {chromium}=require('playwright'); const fs=require('fs');
(async()=>{
 const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1400,height:900},deviceScaleFactor:2});
 const meta={};
 await p.goto('file://'+process.cwd()+'/10k.htm',{waitUntil:'domcontentloaded'});
 await p.evaluate(()=>{
  const el=[...document.querySelectorAll('div,p,span')].filter(e=>e.childElementCount<3&&/Revenues from franchised restaurants consisted of/.test(e.textContent)).pop();
  let t=el; while(t&&t.tagName!=='TABLE'){ t=t.nextElementSibling||t.parentElement.nextElementSibling; if(t&&t.tagName!=='TABLE'&&t.querySelector&&t.querySelector('table')) t=t.querySelector('table'); }
  const wrap=document.createElement('div'); wrap.id='cap'; wrap.style.cssText='background:#fff;padding:28px 36px;width:820px;zoom:1.5';
  wrap.appendChild(el.cloneNode(true)); const tc=t.cloneNode(true); tc.style.width='100%'; wrap.appendChild(tc);
  for(const tr of tc.querySelectorAll('tr')) if(/^\s*Rents/.test(tr.textContent)){tr.id='rents';[...tr.querySelectorAll('td')].forEach(td=>td.style.background='#fff3a0');}
  document.body.innerHTML=''; document.body.style.margin='0'; document.body.appendChild(wrap);
 });
 const c=await p.locator('#cap').boundingBox(), r=await p.locator('#rents').boundingBox();
 meta.rents={y:(r.y-c.y)/c.height,h:r.height/c.height};
 await p.locator('#cap').screenshot({path:'doc_rents.png'});
 await p.goto('file://'+process.cwd()+'/10k.htm',{waitUntil:'domcontentloaded'});
 await p.evaluate(()=>{
  const el=[...document.querySelectorAll('div,p,span')].filter(e=>e.childElementCount<4&&/owned approximately 56% of the land/.test(e.textContent)).pop();
  const wrap=document.createElement('div'); wrap.id='cap'; wrap.style.cssText='background:#fff;padding:28px 36px;width:700px;zoom:1.6';
  const c=el.cloneNode(true); c.style.cssText+=';font-size:20px;line-height:1.55';
  c.innerHTML=c.innerHTML.replace(/(the Company owned approximately 56% of the land and approximately 80% of the buildings)/,'<mark style="background:#fff3a0">$1</mark>');
  wrap.appendChild(c); document.body.innerHTML=''; document.body.style.margin='0'; document.body.appendChild(wrap);
 });
 await p.locator('#cap').screenshot({path:'doc_land.png'});
 fs.writeFileSync('doc_meta.json',JSON.stringify(meta)); await b.close();})();
