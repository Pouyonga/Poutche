// Vraies captures des fiches Rappel Conso : carte (photo, date, marque) et ligne « Marque de salubrité » surlignée. Rien n'est réécrit.
const {chromium}=require('playwright'),fs=require('fs');const L=process.argv.slice(2);
(async()=>{const b=await chromium.launch();await Promise.all([0,1,2].map(async k=>{for(let i=k;i<L.length;i+=3){const id=L[i],p=await b.newPage({viewport:{width:640,height:1100},deviceScaleFactor:3});
await p.goto(`https://rappel.conso.gouv.fr/fiche-rappel/${id}/interne`,{waitUntil:'networkidle',timeout:45000}).catch(()=>{});
const r=await p.evaluate(()=>{const Y=e=>{const q=e.getBoundingClientRect();return {x:q.left,y:q.top+scrollY,w:q.width,h:q.height,b:q.bottom+scrollY}};
 const f=(t)=>[...document.querySelectorAll('body *')].filter(e=>e.children.length==0&&e.textContent.trim()==t).pop();
 const lab=f('Marque de salubrité');let val=null;const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let vu=0,n;while(n=w.nextNode()){if(vu&&n.data.trim()){val=n;break}if(n.parentElement==lab||n.data.trim()=='Marque de salubrité')vu=1}
 const g=document.createRange();g.selectNodeContents(val);const s=document.createElement('style');s.textContent='::highlight(preuve){background:#ffe95c;color:#111}';document.head.append(s);CSS.highlights.set('preuve',new Highlight(g));
 const h1=document.querySelector('h1');const im=[...document.images].map(Y).filter(q=>q.w>250&&q.h>150)[0];
 let prev=lab;const all=[...document.querySelectorAll('body *')].filter(e=>e.children.length==0&&e.textContent.trim());const ix=all.indexOf(lab);
 return {lab:Y(lab),v:Y(g),h1:Y(h1),im,a:Y(all[Math.max(0,ix-4)]),z:Y(all[ix+3]||lab),ref:Y(all.find(e=>/Origine de la fiche/.test(e.textContent))||h1),t:h1.textContent.trim(),c:val.data}});
const S=(o,y,h)=>p.screenshot({path:o,fullPage:true,clip:{x:0,y,width:640,height:h}});
const y0=r.im?r.im.y-6:r.h1.y-60; await S(`assets/f${id}_carte.png`,y0,r.ref.y-y0-4);
const a=r.a.y-14,z=r.z.b+14; await S(`assets/f${id}_code.png`,a,z-a);
fs.writeFileSync(`assets/f${id}_code.json`,JSON.stringify({source:`rappel.conso.gouv.fr, fiche ${id}`,url:p.url(),vraie_capture:true,hl:{x:r.v.x/640,y:(r.v.y-a)/(z-a),w:r.v.w/640,h:r.v.h/(z-a)}}));
console.log(id,r.t,r.c.trim());await p.close()}}));await b.close()})()
