// Théâtre d'ombres : outils communs (papier découpé, rétroéclairage, feu, marionnettes).
const W=1920,H=1080,TAU=Math.PI*2;
const ENCRE='#0a0610',BRAISE='#e4611a',CREME='#ffe0a0',NUIT='#26204a';   // les 4 couleurs du film
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
const hash=n=>{let x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const bruit=x=>{const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return lerp(hash(i),hash(i+1),u)*2-1};
const hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
const mix=(a,b,t)=>{a=hex(a);b=hex(b);return '#'+a.map((v,i)=>Math.round(lerp(v,b[i],t)).toString(16).padStart(2,'0')).join('')};
const al=(c,a)=>{const [r,g,b]=hex(c);return `rgba(${r},${g},${b},${a})`};
let C;                                  // contexte courant
// courbe lisse passant par des points ; 3e valeur = 1 : angle vif
function courbe(p,ferme=true){const n=p.length,q=new Path2D();q.moveTo(p[0][0],p[0][1]);
  for(let i=0;i<(ferme?n:n-1);i++){const g=k=>ferme?p[(k+n)%n]:p[cl(k,0,n-1)],a=g(i-1),b=g(i),c=g(i+1),d=g(i+2),k=1/6;
    const b1=b[2]?[b[0]+(c[0]-b[0])/3,b[1]+(c[1]-b[1])/3]:[b[0]+(c[0]-a[0])*k,b[1]+(c[1]-a[1])*k];
    const c1=c[2]?[c[0]-(c[0]-b[0])/3,c[1]-(c[1]-b[1])/3]:[c[0]-(d[0]-b[0])*k,c[1]-(d[1]-b[1])*k];
    q.bezierCurveTo(...b1,...c1,c[0],c[1]);}
  if(ferme)q.closePath();return q}
const cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const memo={};function cache(k,w,h,f){if(!memo[k]){const c=cv(w,h),s=C;C=c.getContext('2d');f(C);C=s;memo[k]=c}return memo[k]}
function pos(x,y,s,r,f){C.save();C.translate(x,y);if(r)C.rotate(r);if(s!==1)Array.isArray(s)?C.scale(...s):C.scale(s,s);f();C.restore()}
function flou(px,f){if(px<.3)return f();const s=C,c=memo.__fl||(memo.__fl=cv(W/2,H/2)),k=c.getContext('2d');k.setTransform(1,0,0,1,0,0);k.clearRect(0,0,W/2,H/2);
  k.setTransform(s.getTransform().multiply?new DOMMatrix([.5,0,0,.5,0,0]).multiply(s.getTransform()):s.getTransform());C=k;f();C=s;
  s.save();s.setTransform(1,0,0,1,0,0);s.filter=`blur(${px}px)`;s.drawImage(c,0,0,W,H);s.restore()}
function halo(x,y,r,c,a){if(c===CREME)c='#ffcf8a';const g=C.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,al(c,a));g.addColorStop(.35,al(c,a*.45));g.addColorStop(1,al(c,0));C.save();C.globalCompositeOperation='screen';C.fillStyle=g;C.fillRect(x-r,y-r,2*r,2*r);C.restore()}
// toile de fond : dégradé vertical + lumière
function ciel(stops){const g=C.createLinearGradient(0,0,0,H);stops.forEach(([p,c])=>g.addColorStop(p,c));C.fillStyle=g;C.fillRect(-400,-300,W+800,H+600)}
// ---------- motifs de pagne (originaux) : le motif FEUILLE est celui de la mère, du cahier, puis d'Afi
function motif(nom){const s=64;return cache('mo_'+nom,s*2,s*2,c=>{c.fillStyle='#fff';c.strokeStyle='#fff';c.lineWidth=4;
  const f=(x,y,r)=>{c.save();c.translate(x,y);c.rotate(r);
    if(nom==='feuille'){for(const k of[-1,1]){c.beginPath();c.moveTo(0,22);c.quadraticCurveTo(k*22,4,k*3,-24);c.quadraticCurveTo(k*2,0,0,22);c.fill()}c.beginPath();c.arc(0,-31,3.4,0,TAU);c.fill()}
    if(nom==='soleil'){c.beginPath();c.arc(0,0,9,0,TAU);c.fill();for(let i=0;i<10;i++){c.save();c.rotate(i*TAU/10);c.beginPath();c.moveTo(-3.5,-14);c.lineTo(3.5,-14);c.lineTo(0,-27);c.fill();c.restore()}}
    if(nom==='losange'){for(const r of[24,12]){c.beginPath();c.moveTo(0,-r);c.lineTo(r*.7,0);c.lineTo(0,r);c.lineTo(-r*.7,0);c.closePath();r===24?c.stroke():c.fill()}}
    if(nom==='onde'){c.beginPath();c.arc(0,10,22,Math.PI,0);c.stroke();c.beginPath();c.arc(0,10,11,Math.PI,0);c.stroke()}
    if(nom==='trait'){c.fillRect(-2,-26,4,52)}
    c.restore()};
  f(s/2,s/2,nom==='feuille'?.5:0);f(s*1.5,s*1.5,nom==='feuille'?-.5:0);
  if(nom==='soleil'||nom==='feuille'){c.globalAlpha=.9;for(const[a,b]of[[1.5,.5],[.5,1.5]]){c.beginPath();c.arc(a*s,b*s,5,0,TAU);c.fill()}}})}
function tissu(p,nom,coul,a,ech=.5,ox=0,oy=0){if(!a)return;C.save();C.clip(p);const t=cache('mt_'+nom+coul,128,128,c=>{c.drawImage(motif(nom),0,0);c.globalCompositeOperation='source-in';c.fillStyle=coul;c.fillRect(0,0,128,128)});
  const q=C.createPattern(t,'repeat');q.setTransform(new DOMMatrix([ech,0,0,ech,ox,oy]));C.globalAlpha=a;C.fillStyle=q;C.fillRect(-1500,-1500,3000,3000);C.restore()}
// lumière de bord, à l'intérieur de la découpe
function bord(p,dx,dy,l,c,a){if(!a)return;C.save();C.clip(p);C.globalAlpha=a;C.strokeStyle=c;C.lineWidth=l*2;C.translate(dx,dy);C.stroke(p);C.restore()}
const fente=(p,c,l=2,a=.8)=>{C.save();C.globalAlpha*=a;C.strokeStyle=c;C.lineWidth=l;C.lineCap='round';C.lineJoin='round';C.stroke(p);C.restore()};
// ---------- feu en papier découpé
function flamme(x,y,l,h,t,g,c,a=1,b=60){C.save();C.globalAlpha*=a;C.fillStyle=c;const n=Math.max(3,Math.round(l/70)),p=[[x-l/2,y+b,1]];
  for(let i=0;i<n;i++){const u=(i+.5)/n,env=Math.pow(Math.sin(Math.PI*u),.45),k=g*17+i*3.1,hh=h*env*(.55+.45*Math.abs(bruit(t*1.7+k))+.25*bruit(t*4+k*2)),xx=x-l/2+l*u,d=l/n,sw=bruit(t*1.3+k)*d*.55;
    p.push([xx-d*.46,y-hh*.12]);p.push([xx-d*.30+sw*.2,y-hh*.5]);p.push([xx+sw,y-hh,1]);p.push([xx+d*.24+sw*.4,y-hh*.55]);}
  p.push([x+l/2,y+b,1]);C.fill(courbe(p));C.restore()}
function feu(x,y,l,h,t,g=1,a=1,b=60){flamme(x,y,l*1.1,h*1.15,t*.8,g,mix(ENCRE,BRAISE,.45),a*.9,b);flamme(x,y,l,h,t,g+1,BRAISE,a,b);flamme(x,y,l*.8,h*.66,t*1.15,g+2,mix(BRAISE,CREME,.5),a,b);flamme(x,y,l*.58,h*.36,t*1.3,g+3,CREME,a,b)}
function braises(t,n,g,x0,y0,l,h,a=1,v=1){C.save();C.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const k=g*100+i,d=2+hash(k)*3.5,u=((t*v/d+hash(k+.3))%1),x=x0+(hash(k+.6)-.5)*l+bruit(t*.7+k)*60*u,y=y0-u*h,r=(1+hash(k+.9)*3)*(1-u*.6);
  C.fillStyle=al(hash(k+.2)>.5?CREME:BRAISE,a*Math.sin(Math.PI*u)*(.6+.4*bruit(t*9+k)));C.beginPath();C.ellipse(x,y,r,r*1.5,bruit(t+k)*3,0,TAU);C.fill()}C.restore()}
function fumee(t,g,x,y,l,h,c,a,n=9){const s=cache('puff'+c,256,256,k=>{const q=k.createRadialGradient(128,128,0,128,128,128);q.addColorStop(0,al(c,.55));q.addColorStop(.5,al(c,.2));q.addColorStop(1,al(c,0));k.fillStyle=q;k.fillRect(0,0,256,256)});
  C.save();for(let i=0;i<n;i++){const k=g*50+i,u=(t*(.07+.05*hash(k))+hash(k+.4))%1,r=(160+hash(k+.7)*220)*(.6+u);C.globalAlpha=a*Math.sin(Math.PI*u);C.drawImage(s,x+(hash(k+.1)-.5)*l+bruit(t*.3+k)*90-r,y-u*h-r,2*r,2*r)}C.restore()}
function poussiere(t,n,g,a){C.save();C.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const k=g*70+i,x=((hash(k)*W+t*(8+14*hash(k+.5)))%(W+80))-40,y=hash(k+.2)*H+bruit(t*.25+k)*50,r=1+hash(k+.7)*3;C.fillStyle=al(CREME,a*(.35+.35*bruit(t*.8+k)));C.beginPath();C.arc(x,y,r,0,TAU);C.fill()}C.restore()}
function pluie(t,g,n,a,lg=46){C.save();C.strokeStyle=al(CREME,a);C.lineWidth=1.6;C.beginPath();for(let i=0;i<n;i++){const k=g*90+i,v=1500+hash(k)*700,y=((t*v+hash(k+.3)*1600)%1300)-100,x=hash(k+.6)*(W+300)-y*.12;C.moveTo(x,y);C.lineTo(x-lg*.12,y+lg)}C.stroke();C.restore()}
// ---------- finition : halo, grain de toile, vignette
function finir(t,o={}){const s=C;const b=cache('__b',480,270,()=>{}),k=b.getContext('2d');k.globalCompositeOperation='copy';k.filter='brightness(.8) contrast(1.5) blur(9px)';k.drawImage(s.canvas,0,0,480,270);k.filter='none';
  s.save();s.setTransform(1,0,0,1,0,0);s.globalCompositeOperation='screen';s.globalAlpha=o.bloom??.34;s.drawImage(b,0,0,W,H);
  const toile=cache('__toile',W+64,H+64,c=>{const d=c.createImageData(W+64,H+64);for(let i=0,y=0;y<H+64;y++)for(let x=0;x<W+64;x++,i+=4){const v=128+((x%4<2)^(y%4<2)?2.5:-2.5)+(Math.random()-.5)*34+9*Math.sin(x*.011+Math.sin(y*.007)*2);d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}c.putImageData(d,0,0)});
  s.globalCompositeOperation='soft-light';s.globalAlpha=.5;const f=Math.floor(t*12);s.drawImage(toile,-Math.floor(hash(f)*60),-Math.floor(hash(f+.5)*60));
  s.globalCompositeOperation='multiply';s.globalAlpha=1;s.drawImage(cache('__vig',W,H,c=>{const g=c.createRadialGradient(W/2,H*.48,H*.42,W/2,H/2,H*1.12);g.addColorStop(0,'#fff');g.addColorStop(.6,'#b9a9a4');g.addColorStop(1,'#2b1d26');c.fillStyle=g;c.fillRect(0,0,W,H)}),0,0);s.restore()}
