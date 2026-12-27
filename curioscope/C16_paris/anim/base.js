const W=1920,H=1080,cv=document.getElementById('c'),x=cv.getContext('2d');
const J=async u=>await(await fetch(u)).json(),I=async n=>{const i=new Image();i.src=n;try{await i.decode()}catch(e){console.log('error image',n)}return i};
const G=await J('/geo'),PG=await J('/plangeo'),pap=await I('/papier'),plan=await I('/i/plan.jpg');
await document.fonts.load('800 40px B');await document.fonts.ready;
const C={rose:'#F5D3CF',com:'#EBB7B4',bleu:'#2146C7',rouge:'#E43D22',citron:'#FFE04A',aub:'#3A1D3F',creme:'#FFF5EA',vert:'#5E9A78',bois:'#7DAF7F',gris:'#8E8093',ciel:'#CFE3EA'};
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),io=p=>(p=cl(p),p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2),eo=p=>1-Math.pow(1-cl(p),3),pr=(t,a,d)=>cl((t-a)/d),L=(a,b,p)=>a+(b-a)*p;
const back=p=>{p=cl(p);const c=1.7;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
const alea=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const fond=(c=C.rose)=>{x.globalAlpha=1;x.fillStyle=c;x.fillRect(0,0,W,H)};
const K=(E,N,k,X=960,Y=540)=>([e,n])=>[X+(e-E)*k,Y-(n-N)*k];               // km -> écran
const pa=(pts,p=v=>v,ferme=1)=>{const s=new Path2D();pts.forEach((q,i)=>{const r=p(q);i?s.lineTo(...r):s.moveTo(...r)});ferme&&s.closePath();return s};
const ce=pts=>{let a=1e9,b=-1e9,c=1e9,d=-1e9;for(const[u,v]of pts){a=Math.min(a,u);b=Math.max(b,u);c=Math.min(c,v);d=Math.max(d,v)}return[(a+b)/2,(c+d)/2,b-a,d-c]};
// papier coupé aux ciseaux : tranche blanche, ombre franche
const piece=(s,c,lev=.5,o={})=>{x.save();x.globalAlpha*=o.a??1;x.lineJoin='round';x.shadowColor='rgba(58,20,50,.42)';x.shadowBlur=8+22*lev;x.shadowOffsetX=4+12*lev;x.shadowOffsetY=6+22*lev;x.strokeStyle=x.fillStyle=o.bord||'#fff';x.lineWidth=o.lw??9;x.stroke(s);x.shadowColor='transparent';x.fillStyle=c;x.fill(s);x.restore()};
const plat=(s,c,st,lw=2)=>{x.fillStyle=c;x.fill(s);if(st){x.strokeStyle=st;x.lineWidth=lw;x.lineJoin='round';x.stroke(s)}};
const R=(X,Y,w,h,c,lev=.2,o={})=>{const s=new Path2D();s.rect(X,Y,w,h);piece(s,c,lev,{lw:5,...o})};
const RP=(X,Y,w,h,c)=>{x.fillStyle=c;x.fillRect(X,Y,w,h)};
const trait=(s,c,lw,o={})=>{x.save();x.globalAlpha*=o.a??1;x.lineJoin=x.lineCap='round';if(o.dash){x.setLineDash(o.dash);x.lineDashOffset=o.off||0;x.lineCap='butt'}x.strokeStyle=c;x.lineWidth=lw;x.stroke(s);x.restore()};
const tr=(X,Y,s,r,f,a=1)=>{if(a<=0)return;x.save();x.globalAlpha*=a;x.translate(X,Y);x.rotate(r||0);x.scale(s,s);f();x.restore()};
const txt=(t,X,Y,s,c=C.aub,al='center')=>{x.save();x.font=`800 ${s}px B`;x.fontStretch='condensed';x.fillStyle=c;x.textAlign=al;x.textBaseline='middle';x.fillText(t,X,Y);x.restore()};
const et=(t,X,Y,s,o={})=>{const a=o.a??1;if(a<=0)return;x.save();x.globalAlpha*=cl(a);x.font=`800 ${s}px B`;x.fontStretch='condensed';const w=x.measureText(t).width+s*.44,h=s*1.12,k=o.z??1;x.translate(X,Y);x.rotate((o.r??-2)*Math.PI/180);x.scale(k,k);
 x.shadowColor='rgba(58,20,50,.5)';x.shadowBlur=18;x.shadowOffsetX=8;x.shadowOffsetY=12;x.fillStyle=o.bg||C.citron;x.beginPath();x.moveTo(-w/2,-h/2+3);x.lineTo(w/2-4,-h/2);x.lineTo(w/2,h/2-3);x.lineTo(-w/2+5,h/2);x.closePath();x.fill();x.shadowColor='transparent';x.fillStyle=o.c||C.aub;x.textAlign='center';x.textBaseline='middle';x.fillText(t,0,s*.05);x.restore()};
const pop=(t,a)=>({a:pr(t,a,.12),z:.6+.4*back(pr(t,a,.32))});
const fin=(note,g=.42)=>{x.save();x.globalCompositeOperation='multiply';x.globalAlpha=g;x.drawImage(pap,0,0,W,H);x.restore();if(note){x.save();x.font='800 28px B';x.fontStretch='condensed';const w=x.measureText(note).width;x.fillStyle='rgba(58,29,63,.86)';x.fillRect(W-w-64,H-60,w+36,44);x.fillStyle='#FFF5EA';x.textAlign='right';x.textBaseline='middle';x.fillText(note,W-46,H-37);x.restore()}};
const croix=(X,Y,r,k,c=C.aub)=>{const q=(a,b,u,v,p)=>{if(p>0){const s=new Path2D();s.moveTo(a,b);s.lineTo(L(a,u,p),L(b,v,p));trait(s,'#fff',r*.34);trait(s,c,r*.22)}};q(X-r,Y-r,X+r,Y+r,cl(k*2));q(X+r,Y-r,X-r,Y+r,cl(k*2-1))};
const fleche=(P,c=C.aub,lw=16)=>{const n=P.length,a=P[n-2],b=P[n-1],q=Math.atan2(b[1]-a[1],b[0]-a[0]),u=lw*1.9,s=pa(P,v=>v,0),h=pa([[b[0]+Math.cos(q)*u,b[1]+Math.sin(q)*u],[b[0]+Math.cos(q+2.3)*u,b[1]+Math.sin(q+2.3)*u],[b[0]+Math.cos(q-2.3)*u,b[1]+Math.sin(q-2.3)*u]]);trait(s,'#fff',lw+10);trait(h,'#fff',10);trait(s,c,lw);plat(h,c)};
const bout=(pts,k,ferme=1)=>{const q=ferme?[...pts,pts[0]]:pts;let l=0;const d=q.slice(1).map((a,i)=>{const u=Math.hypot(a[0]-q[i][0],a[1]-q[i][1]);l+=u;return u});let r=l*cl(k);const o=[q[0]];for(let i=0;i<d.length;i++){if(r<=d[i]){const u=d[i]?r/d[i]:0;o.push([L(q[i][0],q[i+1][0],u),L(q[i][1],q[i+1][1],u)]);break}o.push(q[i+1]);r-=d[i]}return o};   // début d'une ligne
// mur : ligne + dents
const mur=(pts,p,k=1,o={})=>{const s=pa(bout(pts,k).map(p),v=>v,k>=1),z=o.z||1;trait(s,'#fff',17*z);trait(s,o.c||C.rouge,9*z);trait(s,o.c||C.rouge,22*z,{dash:[13*z,13*z]})};
const pion=(X,Y,s,c=C.aub,a=1)=>tr(X,Y,s,0,()=>{const q=new Path2D();q.arc(0,-46,17,0,7);q.moveTo(-24,0);q.quadraticCurveTo(-24,-30,0,-30);q.quadraticCurveTo(24,-30,24,0);q.closePath();piece(q,c,.1,{lw:6})},a);
const mairie=(X,Y,s,c=C.creme,a=1,d=1)=>tr(X,Y,s,0,()=>{R(-60,-62,120,62,c,.25);const t=pa([[-68,-62],[0,-100],[68,-62]]);piece(t,c,.1,{lw:5});for(const i of[-40,-14,14,40])RP(i-6,-50,12,24,C.aub);RP(-9,-24,18,24,C.aub);if(d){RP(-2,-140,4,42,C.aub);RP(2,-140,14,24,'#2146C7');RP(16,-140,14,24,'#fff');RP(30,-140,14,24,C.rouge)}},a);
const eiffel=(X,Y,s,c=C.aub)=>tr(X,Y,s,0,()=>{const q=new Path2D('M-5,-300 L5,-300 L9,-190 L20,-190 L20,-180 L13,-180 Q22,-100 36,-86 L36,-74 L32,-74 Q52,-20 78,0 L40,0 Q30,-40 0,-44 Q-30,-40 -40,0 L-78,0 Q-52,-20 -32,-74 L-36,-74 L-36,-86 Q-22,-100 -13,-180 L-20,-180 L-20,-190 L-9,-190 Z');piece(q,c,.25,{lw:6})});
const cis=(X,Y,s,r,o)=>tr(X,Y,s,r,()=>{for(const a of[-1,1]){x.save();x.rotate(a*o*.35);const b=pa([[-8,0],[130,-3],[140,3],[-8,14]]);piece(b,'#D9D2DC',.2,{lw:4});const c=new Path2D();c.ellipse(-52,a*24,34,24,a*.4,0,7);trait(c,'#fff',22);trait(c,C.aub,14);x.restore()}});
const camion=0,fmt=n=>Math.round(n).toLocaleString('fr-FR').replace(/\u202f/g,' ');
const P0=ce(G.paris),paris=(p,c=C.bleu,lev=.6,o)=>piece(pa(G.paris,p),c,lev,o);
const nomP=(p,s,c='#fff')=>{const q=p([652.6,6862.2]);txt('PARIS',q[0],q[1],s,c)};
const couronne=(p,c=C.com,st='#F8DEDB',lw=2)=>{for(const g of G.couronne)plat(pa(g,p),c,st,lw)};
// vieux plan : km -> pixels du plan, puis caméra
const PP=([e,n])=>[e*PG.M[0][0]+n*PG.M[1][0]+PG.M[2][0],e*PG.M[0][1]+n*PG.M[1][1]+PG.M[2][1]];
const cam=(cx,cy,z,f)=>{x.save();x.translate(W/2,H/2);x.scale(z,z);x.translate(-cx,-cy);f();x.restore()};
const QC=[0,436,861,1286,1709,2134,2556,2984,3409,3840],QL=[0,650,1286,1926,2581];
const deplie=(u,v)=>{const X=[1920*(1-u)],Y=[1290*(1-v)];// accordéon
 for(let i=0;i<9;i++)X.push(X[i]+(QC[i+1]-QC[i])*u);for(let j=0;j<4;j++)Y.push(Y[j]+(QL[j+1]-QL[j])*v);x.save();x.shadowColor='rgba(40,15,40,.5)';x.shadowBlur=60;x.shadowOffsetY=30;x.fillStyle='#EAD8BC';x.fillRect(X[0],Y[0],X[9]-X[0],Y[4]-Y[0]);x.restore();
 for(let i=0;i<9;i++)for(let j=0;j<4;j++){const w=X[i+1]-X[i],h=Y[j+1]-Y[j];if(w<1||h<1)continue;x.drawImage(plan,QC[i],QL[j],QC[i+1]-QC[i],QL[j+1]-QL[j],X[i],Y[j],w+.6,h+.6);const s=(i%2?(1-u)*.55:0)+(j%2?(1-v)*.4:0);if(s>.01){x.fillStyle=`rgba(50,22,45,${s})`;x.fillRect(X[i],Y[j],w+.6,h+.6)}}};
const compte=(X,Y,r,k,n)=>{const s=new Path2D();s.arc(X,Y,r,0,7);piece(s,C.creme,.5);const q=new Path2D();q.arc(X,Y,r-16,-Math.PI/2,-Math.PI/2+2*Math.PI*(1-k));trait(q,C.rouge,18);txt(String(n),X,Y+6,r*1.15)};
