const {geoNaturalEarth1,geoMercator,geoPath}=require('d3-geo'),t=require('topojson-client'),{chromium}=require('playwright');
const w=require('world-atlas/countries-50m.json');const F=t.feature(w,w.objects.countries).features;const S='/home/user/Poutche/curioscope/C03_1er_janvier/assets/';
const svg=(proj,col,extra='')=>{const p=geoPath(proj);return `<svg width="2560" height="1440" style="background:#0b1a33">${F.filter(f=>f.properties.name!=='Antarctica').map(f=>`<path d="${p(f)}" fill="${col[f.properties.name]||'#28436f'}" stroke="#0b1a33" stroke-width="2"/>`).join('')}${extra}</svg>`};
const T=(x,y,s,c='#fff',z=70)=>`<text x="${x}" y="${y}" font-family="Poppins" font-weight="800" font-size="${z}" fill="${c}" stroke="#0b1a33" stroke-width="16" paint-order="stroke" text-anchor="middle">${s}</text>`;
const pin=([x,y],c,r=20)=>`<circle cx="${x}" cy="${y}" r="${r*2.2}" fill="${c}" opacity=".25"/><circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="#fff" stroke-width="6"/>`;
const R='#e23c32',Y='#ffd23f',B='#4aa3ff',V='#3fbf74';
const G=geoNaturalEarth1().rotate([-11,0]).fitExtent([[40,60],[2520,1560]],{type:'Sphere'});
const P=geoMercator().center([2.8,46.6]).scale(6300).translate([1280,720]);const L=(lo,la,n,d)=>{const q=P([lo,la]);return pin(q,Y,18)+T(q[0],q[1]-52,n,'#fff',62)+T(q[0],q[1]+92,d,Y,72)};
const L0=(lo,la,n,d)=>{const q=P([lo,la]);return T(q[0],q[1]-10,n,'#fff',62)+T(q[0],q[1]+76,d,Y,72)};
const E=geoMercator().center([-1,50.3]).scale(3300).translate([1280,720]);const e=E([-1.4,52.6]),f=E([2.4,46.9]),sa=E([-1.8,51.07]);
const c=G([104,35]),et=G([39,9]);
const M={carte_france:svg(P,{France:'#2f5fa8'},L(4.83,45.76,'Lyon','Noël')+L0(1.9,49.0,'Ailleurs','25 mars')+L0(-0.2,46.2,'Ailleurs encore','Pâques')),
carte_uk:svg(E,{'United Kingdom':R,France:'#2f5fa8'},T(e[0]-10,e[1]-120,'25 mars','#fff',96)+T(f[0],f[1],'1er janvier','#fff',96)),
carte_nouvelan:svg(G,{China:R,Ethiopia:V,France:'#2f5fa8'},T(c[0],c[1]-10,'6 février')+T(et[0]+30,et[1]+130,'Septembre',Y))};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2560,height:1440}});const ft=require('fs').readFileSync('/home/user/Poutche/fabrique/polices/Poppins-Black.ttf').toString('base64');
const css=`<style>@font-face{font-family:Poppins;src:url(data:font/ttf;base64,${ft})}*{margin:0;box-sizing:border-box}body{font-family:Poppins;background:radial-gradient(#1b3b70,#0d1f40);color:#fff;width:2560px;height:1440px;position:relative}</style>`;
for(const k in M){await p.setContent(css+M[k]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);await p.screenshot({path:S+k+'.png'})}
// frise : l'année anglaise 1683, du 25 mars au 24 mars
const mo=['avril','mai','juin','juil.','août','sept.','oct.','nov.','déc.','janv.','fév.'];const x0=180,w0=2200;const X=d=>x0+w0*d/365;const st=[7,37,68,98,129,160,190,221,251,282,313,341];
const fr=n=>{let h=`<div style="position:absolute;left:0;right:0;top:110px;text-align:center;font-size:96px;color:#ffd23f">L'année 1683, à l'anglaise</div><div style="position:absolute;left:${x0}px;width:${w0}px;top:680px;height:150px;border-radius:26px;background:#2f5fa8"></div>`;
if(n>1)h+=`<div style="position:absolute;left:${X(49)}px;width:${X(331)-X(49)}px;top:680px;height:150px;background:#ffd23f"></div>`;
mo.forEach((m,i)=>h+=`<div style="position:absolute;left:${X(st[i])}px;width:${X(st[i+1])-X(st[i])}px;top:728px;text-align:center;font-size:42px;color:${n>1&&i>0&&i<11?'#0d1f40':'#fff'}">${m}</div>`);
const mk=(d,a,b2,co,up)=>`<div style="position:absolute;left:${X(d)-7}px;width:14px;top:${up?520:680}px;height:${up?160:310}px;background:${co}"></div><div style="position:absolute;left:${X(d)-400}px;width:800px;top:${up?330:1000}px;text-align:center;line-height:1.25"><div style="font-size:62px">${a}</div><div style="font-size:76px;color:${co}">${b2}</div></div>`;
h+=mk(49,'Naissance','13 mai 1683','#fff',1);if(n>1)h+=mk(331,'Mort','19 février 1683','#fff',1);
h+=`<div style="position:absolute;left:${x0}px;top:870px;font-size:52px;color:#b9cbea">25 mars : nouvel an</div>`;
if(n>2)h+=`<div style="position:absolute;left:${x0+w0-900}px;width:900px;text-align:right;top:870px;font-size:52px;color:#ff8f87">24 mars : dernier jour de 1683</div>`;
if(n>3)h+=`<div style="position:absolute;left:0;right:0;top:1060px;text-align:center;font-size:150px;color:#ffd23f">Il a vécu 9 mois</div>`;return h};
for(const n of [1,2,3,4]){await p.setContent(css+fr(n));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({path:S+'frise'+n+'.png'})}
// capture National Geographic (vraie page, phrase surlignée)
if(process.env.CAP)for(const [u,o,ph] of [['https://www.nationalgeographic.com/history/article/april-fools-day-origins','d_poisson','1508 poem by French poet and composer'],['https://www.nationalgeographic.com/history/article/the-new-year-once-started-in-march-heres-why','d_ngmars','304-day calendar year began in March']]){
const q=await b.newPage({viewport:{width:700,height:1000},deviceScaleFactor:3});try{await q.goto(u,{waitUntil:'domcontentloaded',timeout:30000});await q.waitForTimeout(2500);
const r=await q.evaluate(ph=>{for(const e of document.querySelectorAll('body *')){const p=getComputedStyle(e).position;if(p==='fixed'||p==='sticky')e.style.setProperty('display','none','important')}
const P=[...document.querySelectorAll('p')].filter(e=>e.textContent.replace(/\s+/g,' ').includes(ph));const el=P.find(e=>e.getClientRects().length)||P[0];if(!el)return null;let s='',pos=[],k,w=document.createTreeWalker(el,4);while(k=w.nextNode())for(let i=0;i<k.data.length;i++){s+=k.data[i].replace(/\s/,' ');pos.push([k,i])}const i=s.indexOf(ph);if(i<0)return null;const g=document.createRange();g.setStart(...pos[i]);g.setEnd(pos[i+ph.length-1][0],pos[i+ph.length-1][1]+1);const st=document.createElement('style');st.textContent='::highlight(z){background:#ffe95c;color:#111}';document.head.append(st);CSS.highlights.set('z',new Highlight(g));const B=b=>({x:b.left+scrollX,y:b.top+scrollY,w:b.width,h:b.height});return {b:B(g.getBoundingClientRect()),l:[...g.getClientRects()].map(B),c:B(el.getBoundingClientRect())}},ph);
console.log(o,JSON.stringify(r));if(r&&r.c.h){const cl={x:0,y:Math.max(0,r.b.y-170),width:700,height:r.b.h+340};await q.waitForTimeout(400);await q.screenshot({path:S+o+'.png',clip:cl,fullPage:true});require('fs').writeFileSync(S+o+'.json',JSON.stringify({url:u,vraie_capture:true,r,cl}))}}catch(e){console.log(o,e.message.slice(0,90))}await q.close()}
await b.close()})()
