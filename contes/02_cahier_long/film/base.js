// Outils communs : courbes, traits d'encre, flammes, tissus. Un style = un objet S (couleurs + façon de peindre).
const W=1920,H=1080,TAU=Math.PI*2;let C,S,T=0;
const lerp=(a,b,t)=>a+(b-a)*t,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
const hash=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const br=x=>{const i=Math.floor(x),f=x-i;return lerp(hash(i),hash(i+1),f*f*(3-2*f))*2-1};
const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const mix=(a,b,t)=>{const A=hx(a),B=hx(b);return '#'+A.map((v,i)=>Math.round(lerp(v,B[i],t)).toString(16).padStart(2,'0')).join('')};
const al=(h,a)=>{const[r,g,b]=hx(h);return`rgba(${r},${g},${b},${a})`};
// points [x,y,coin?] -> liste lissée (Catmull-Rom centripète simple)
function lisse(p,ferme=true,n=12){const r=[],N=p.length,g=i=>ferme?p[(i+N)%N]:p[cl(i,0,N-1)];for(let i=0;i<(ferme?N:N-1);i++){const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2),k1=b[2]?0:.5,k2=c[2]?0:.5;
 for(let j=0;j<n;j++){const t=j/n,t2=t*t,t3=t2*t;r.push([0,1].map(q=>{const m1=(c[q]-a[q])*k1,m2=(d[q]-b[q])*k2;return(2*t3-3*t2+1)*b[q]+(t3-2*t2+t)*m1+(-2*t3+3*t2)*c[q]+(t3-t2)*m2}))}}
 if(!ferme)r.push(p[N-1].slice(0,2));return r}
const ch=(l,f=true)=>{const p=new Path2D();l.forEach((q,i)=>i?p.lineTo(q[0],q[1]):p.moveTo(q[0],q[1]));if(f)p.closePath();return p};
const P=(p,n)=>ch(lisse(p,true,n));
const pos=(x,y,s,r,f)=>{C.save();C.translate(x,y);if(r)C.rotate(r);Array.isArray(s)?C.scale(s[0],s[1]):C.scale(s,s);f();C.restore()};
// trait d'encre à largeur variable
function encre(pts,w,c,{ferme=false,a=.15,b=.15,tr=0}={}){const l=lisse(pts,ferme,10),n=l.length,L=[],R=[];for(let i=0;i<n;i++){const p=l[Math.max(0,i-1)],q=l[Math.min(n-1,i+1)],dx=q[0]-p[0],dy=q[1]-p[1],d=Math.hypot(dx,dy)||1,u=i/(n-1);
 let e=w*(ferme?.75+.35*Math.sin(u*TAU*1.5+1):Math.min(1,u<a?(u/a)**.7:1,u>1-b?((1-u)/b)**.7:1));e*=1+tr*br(i*.35+w);L.push([l[i][0]-dy/d*e/2,l[i][1]+dx/d*e/2]);R.unshift([l[i][0]+dy/d*e/2,l[i][1]-dx/d*e/2])}
 C.fillStyle=c;C.fill(ch(L.concat(R)))}
// remplissage selon le style (papier : ombre portée)
function F(p,c,o={}){C.save();if(S.papier&&!o.plat){C.shadowColor='rgba(8,4,10,.62)';C.shadowBlur=o.sb??22;C.shadowOffsetX=o.sx??-7;C.shadowOffsetY=o.sy??10}C.fillStyle=c;C.fill(p);C.restore();
 if(S.papier&&!o.plat){C.save();C.clip(p);C.strokeStyle='rgba(255,240,215,.28)';C.lineWidth=o.tr??3;C.stroke(p);C.restore()}}
// ombre ou lumière peinte à l'intérieur d'une forme
function M(dans,p,c,a=1,fl=0){C.save();C.clip(dans);C.globalAlpha*=a;const f=S.doux?fl*S.doux:0;if(f)C.filter=`blur(${f}px)`;C.fillStyle=c;C.fill(p);C.restore()}
function T_(pts,w,o={}){if(!S.trait)return;encre(pts,w*S.trait,o.c||S.encre,{tr:S.tremble||0,...o})}
// tissu : motif répété dans une forme
function tissu(dans,nom,c1,c2,e=1,r=0){C.save();C.clip(dans);C.rotate(r);const k=78*e;for(let j=-14;j<22;j++)for(let i=-14;i<22;i++){const x=i*k+(j&1?k/2:0),y=j*k*.86;pos(x,y,e,nom==='feuille'?((i+j)&1?.5:-.6):0,()=>{
 if(nom==='feuille'){C.fillStyle=c1;C.beginPath();C.moveTo(0,-30);C.quadraticCurveTo(21,-4,0,29);C.quadraticCurveTo(-21,-4,0,-30);C.fill();C.strokeStyle=c2;C.lineWidth=3;C.beginPath();C.moveTo(0,-22);C.lineTo(0,27);C.stroke();C.fillStyle=c2;C.beginPath();C.arc(34,2,4.5,0,TAU);C.fill()}
 else if(nom==='soleil'){C.fillStyle=c1;for(let q=0;q<10;q++){C.save();C.rotate(q*TAU/10);C.fillRect(-2.6,-27,5.2,12);C.restore()}C.beginPath();C.arc(0,0,11,0,TAU);C.fill();C.fillStyle=c2;C.beginPath();C.arc(0,0,5,0,TAU);C.fill()}
 else{C.fillStyle=c1;C.beginPath();C.moveTo(0,-27);C.lineTo(19,0);C.lineTo(0,27);C.lineTo(-19,0);C.fill();C.fillStyle=c2;C.beginPath();C.moveTo(0,-13);C.lineTo(9,0);C.lineTo(0,13);C.lineTo(-9,0);C.fill()}})}C.restore()}
// une langue de feu souple
function langue(x,y,w,h,g,t){const a=[],b=[],n=7;for(let i=0;i<=n;i++){const u=i/n,o=(Math.sin(t*5.2+g*9-u*4.6)*.30+br(t*2.1+g*5+u*2)*.22)*w*u*1.05,e=w*.5*(1-u)**.75*(1+.28*Math.sin(u*5+g*3+t*3));a.push([x+o-e,y-h*u]);if(i<n)b.unshift([x+o+e,y-h*u])}a[n][2]=1;return P(a.concat(b),7)}
function feu(x,y,w,h,g,t,cs=S.feu){cs.forEach((c,k)=>{const q=1-k/cs.length*.78,n=Math.max(3,Math.round(w/70));for(let i=0;i<n;i++){const u=(i+.5)/n-.5,hh=h*q*(1-1.7*u*u)*(.72+.38*hash(g+i*3+k));F(langue(x+u*w*(1-k*.09),y+8,w/n*2.1*(1-k*.1),hh*(.9+.16*Math.sin(t*6+i*2+g)),g+i*1.7+k,t),c,{sb:12,sx:-3,sy:4,tr:2})}})}
function braises(n,t,c,x0,y0,w,h){for(let i=0;i<n;i++){const v=.1+hash(i)*.16,u=(hash(i+50)+t*v)%1,x=x0+hash(i+9)*w+Math.sin(t*1.4+i)*40*u,y=y0-u*h,r=(1.5+hash(i+3)*4.5)*(1-u*.5);C.globalAlpha=Math.sin(u*Math.PI);C.fillStyle=c;C.beginPath();C.arc(x,y,r,0,TAU);C.fill()}C.globalAlpha=1}
