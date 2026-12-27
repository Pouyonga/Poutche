// CurioScope C17 : carte marine en papier, étiquettes de bagage et ficelle (d3-geo + canvas)
const d3=window.d3,topo=window.topojson,W=1920,H=1080,PI=Math.PI;
const T10=await(await fetch('/land10')).json(),RG=await(await fetch('/i/regions.json')).json();
const terres=topo.feature(T10,T10.objects.land).features.flatMap(f=>f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates);
const boite=c=>{let a=[1e9,1e9,-1e9,-1e9];for(const[p,q]of c[0]){a=[Math.min(a[0],p),Math.min(a[1],q),Math.max(a[2],p),Math.max(a[3],q)]}return a};
const f_=cs=>({type:'Feature',properties:{},geometry:{type:'MultiPolygon',coordinates:cs}});
const dans=(c,x0,y0,x1,y1)=>{const b=boite(c);return b[0]>x0&&b[1]>y0&&b[2]<x1&&b[3]<y1};
const ILE=f_(terres.filter(c=>dans(c,-8.7,49.8,2.2,61)&&!(dans(c,-11,51,-5.3,55.6)&&boite(c)[2]<-5.3&&boite(c)[0]<-6)&&c[0].length>14));   // Grande-Bretagne et ses petites îles
const EIRE=f_(terres.filter(c=>dans(c,-11,51,-5.3,55.6)&&c[0].length>60));
const FOND=f_(terres.filter(c=>{const b=boite(c);return b[2]>-25&&b[0]<30&&b[3]>35&&b[1]<72&&c[0].length>10}));
const droite=f=>{for(const c of f.geometry.coordinates)if(d3.geoArea({type:'Polygon',coordinates:c})>2*PI)c[0].reverse();return f};
const BZH=droite(RG.breizh),CYM=droite(RG.galles),KER=droite(RG.corn),DEV=droite(RG.devon);
const C={mer:'#15616A',fonce:'#0C3F47',clair:'#2C7F86',terre:'#F1E4C6',trait:'#8b7449',encre:'#17323A',jaune:'#F6C637',papier:'#FBF3E2',kraft:'#E2BE86',rouge:'#E14B32',ile:'#F6C637',bzh:'#E14B32',vert:'#8FBF9F'};
const cv=document.getElementById('c'),x=cv.getContext('2d');let pap=null;{const i=new Image();i.src='/papier';try{await i.decode();pap=i}catch(e){}}
await document.fonts.load('800 40px B');await document.fonts.ready;
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),io=p=>(p=cl(p),p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2),eo=p=>1-Math.pow(1-cl(p),3),pr=(t,a,d)=>cl((t-a)/d),L=(a,b,p)=>a+(b-a)*p;
const back=p=>{p=cl(p);const c=1.7;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)},rebond=(t,a)=>t<a?0:Math.exp(-3.2*(t-a))*Math.sin(9*(t-a));
const alea=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const merc=(S,c,t=[W/2,H/2])=>d3.geoMercator().scale(S).center(c).translate(t).clipExtent([[-300,-300],[W+300,H+300]]).precision(.4);
const cam=(a,b,p)=>merc(Math.exp(L(Math.log(a[0]),Math.log(b[0]),p)),[L(a[1],b[1],p),L(a[2],b[2],p)]);
const LARGE=[2650,-3.2,53.4],MANCHE=[5200,-3.4,50.15],OUEST=[7600,-3.6,48.9];
const Pt=(p,f)=>new Path2D(d3.geoPath(p)(f)||'');
const cache={};
// une couleur de carte par grande partie de la vidéo
const THEMES={glaz:{mer:'#15616A',fonce:'#0C3F47',terre:'#F1E4C6',l:['#1B6A72','#1F7078','#196670','#2a7d84','#1f7179','#3a9095','#2C7F86']},
 nuit:{mer:'#27305E',fonce:'#141A3A',terre:'#EFE3CC',l:['#2d376a','#323d73','#2b3568','#3c4884','#333f77','#4d5b9b','#414e8d']},
 sable:{mer:'#C79A5B',fonce:'#4A2E17',terre:'#F6E9CB',l:['#cca063','#d1a76b','#c99d5f','#d9b27a','#d0a66b','#e4c391','#dab47d']}};
let TH=THEMES.glaz;const theme=n=>{TH=THEMES[n]||THEMES.glaz;C.mer=TH.mer;C.fonce=TH.fonce;C.terre=TH.terre};
function fond(c=C.mer){x.globalAlpha=1;x.fillStyle=c;x.fillRect(0,0,W,H)}
// fond marin : lignes de profondeur autour des côtes, terres en papier crème
function mer(p,cle,o={}){
 const dessin=q=>{q.fillStyle=C.mer;q.fillRect(0,0,W,H);const s=new Path2D(d3.geoPath(p)(FOND)||'');q.lineJoin='round';
  for(const[w,c]of[[230,TH.l[0]],[226,C.mer],[150,TH.l[1]],[146,TH.l[2]],[84,TH.l[3]],[80,TH.l[4]],[36,TH.l[5]],[32,TH.l[6]]]){q.strokeStyle=c;q.lineWidth=w;q.stroke(s)}
  q.save();q.globalAlpha=.10;q.strokeStyle='#fff';q.lineWidth=1.5;for(let i=0;i<16;i++){const a=i*PI/8;q.beginPath();q.moveTo(250,860);q.lineTo(250+Math.cos(a)*2600,860+Math.sin(a)*2600);q.stroke()}q.restore();
  q.save();q.shadowColor='rgba(2,24,30,.6)';q.shadowBlur=16;q.shadowOffsetX=6;q.shadowOffsetY=10;q.fillStyle=C.terre;q.fill(s);q.restore();q.fillStyle=C.terre;q.fill(s);q.strokeStyle='#fffaf0';q.lineWidth=3;q.stroke(s)};
 if(!cle)return dessin(x);cle+=C.mer;if(!cache[cle]){const c=document.createElement('canvas');c.width=W;c.height=H;dessin(c.getContext('2d'));cache[cle]=c}x.drawImage(cache[cle],0,0)}
function pays(p,f,c,a=1,o={}){if(a<=0)return;const s=Pt(p,f);x.save();x.globalAlpha=cl(a);x.lineJoin='round';if(o.leve){x.shadowColor='rgba(2,20,26,.6)';x.shadowBlur=14+o.leve*22;x.shadowOffsetX=5+o.leve*10;x.shadowOffsetY=8+o.leve*20;x.translate(-o.leve*8,-o.leve*14)}x.fillStyle=c;x.fill(s);x.shadowColor='transparent';x.strokeStyle='#fffaf0';x.lineWidth=o.lw||5;x.stroke(s);x.restore()}
// ficelle torsadée : points [départ, creux…, arrivée], coupe entre 0 et 1
function ficelle(A,B,mou=60,o={}){const k=o.k??1;if(k<=0)return;const n=Math.max(2,Math.round(Math.hypot(B[0]-A[0],B[1]-A[1])/7)),P=[];for(let i=0;i<=n*k;i++){const u=i/n;P.push([L(A[0],B[0],u),L(A[1],B[1],u)+Math.sin(u*PI)*mou])}
 const w=o.w||11;x.save();x.lineCap=x.lineJoin='round';const tr=()=>{x.beginPath();P.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.stroke()};
 x.shadowColor='rgba(2,20,26,.55)';x.shadowBlur=7;x.shadowOffsetX=4;x.shadowOffsetY=8;x.strokeStyle='#7a5a33';x.lineWidth=w+3;tr();x.shadowColor='transparent';x.strokeStyle='#c99f63';x.lineWidth=w;tr();x.strokeStyle='#8a6638';x.lineWidth=2.2;
 for(let i=1;i<P.length-1;i++){const a=Math.atan2(P[i+1][1]-P[i-1][1],P[i+1][0]-P[i-1][0])+.95;x.beginPath();x.moveTo(P[i][0]-Math.cos(a)*w*.55,P[i][1]-Math.sin(a)*w*.55);x.lineTo(P[i][0]+Math.cos(a)*w*.55,P[i][1]+Math.sin(a)*w*.55);x.stroke()}x.restore()}
const epingle=(X,Y,c=C.rouge,k=1)=>{if(k<=0)return;x.save();x.translate(X,Y);x.scale(k,k);x.shadowColor='rgba(2,20,26,.6)';x.shadowBlur=8;x.shadowOffsetX=5;x.shadowOffsetY=9;x.fillStyle=c;x.beginPath();x.arc(0,0,17,0,7);x.fill();x.shadowColor='transparent';x.fillStyle='rgba(255,255,255,.55)';x.beginPath();x.arc(-6,-6,5,0,7);x.fill();x.restore()};
const larg=(t,s)=>{x.save();x.font=`800 ${s}px B`;x.fontStretch='condensed';const w=x.measureText(t).width;x.restore();return w};
// étiquette de bagage : coins coupés à gauche, œillet ; renvoie la position de l'œillet
function etq(t,X,Y,s,o={}){const a=o.a??1,r=(o.r??-3)*PI/180,k=o.z??1,h=s*1.42,w=larg(t,s)+h*1.0,co=h*.3,dr=o.droite?-1:1;const oe=[X+Math.cos(r)*dr*(-w/2+h*.3)*k,Y+Math.sin(r)*dr*(-w/2+h*.3)*k];if(a<=0)return oe;
 x.save();x.globalAlpha*=cl(a);x.translate(X,Y);x.rotate(r);x.scale(k,k);const R=alea(t.length*31+7),j=()=>(R()-.5)*3.2;
 const b=()=>{x.beginPath();x.moveTo(dr*(-w/2+co),-h/2);for(let i=1;i<=14;i++)x.lineTo(dr*L(-w/2+co,w/2,i/14),-h/2+j());for(let i=1;i<=5;i++)x.lineTo(dr*(w/2+j()),L(-h/2,h/2,i/5));for(let i=1;i<=14;i++)x.lineTo(dr*L(w/2,-w/2+co,i/14),h/2+j());x.lineTo(-dr*w/2,h/2-co);x.lineTo(-dr*w/2,-h/2+co);x.closePath()};
 const lv=o.leve??0;x.shadowColor='rgba(2,20,26,.62)';x.shadowBlur=14+26*lv;x.shadowOffsetX=6+16*lv;x.shadowOffsetY=10+30*lv;x.fillStyle=o.bg||C.papier;b();x.fill();x.shadowColor='transparent';x.save();b();x.clip();
 const g=x.createLinearGradient(-w/2,-h/2,w/2,h/2);g.addColorStop(0,'rgba(255,255,255,.35)');g.addColorStop(.55,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(90,55,15,.20)');x.fillStyle=g;x.fillRect(-w/2,-h/2,w,h);if(pap){x.globalCompositeOperation='multiply';x.globalAlpha*=.8;x.drawImage(pap,300,200,Math.min(1500,w),h,-w/2,-h/2,w,h)}x.restore();
 x.strokeStyle='rgba(120,85,40,.45)';x.lineWidth=2.5;x.stroke();const ox=dr*(-w/2+h*.3);x.fillStyle=o.oeil||'#B9462F';x.beginPath();x.arc(ox,0,h*.135,0,7);x.fill();x.fillStyle=C.fonce;x.beginPath();x.arc(ox,0,h*.062,0,7);x.fill();
 x.font=`800 ${o.ts||s}px B`;x.fontStretch='condensed';x.fillStyle=o.c||C.encre;x.textAlign='center';x.textBaseline='middle';x.fillText(t,dr*h*.17+(o.tx||0),(o.ts||s)*.05);if(o.barre){x.strokeStyle=C.rouge;x.lineWidth=s*.13;x.lineCap='round';const u=o.barre,wt=larg(t,s);x.beginPath();x.moveTo(dr*h*.17-wt*.52,s*.1);x.lineTo(dr*h*.17-wt*.52+wt*1.04*u,-s*.06);x.stroke()}x.restore();return oe}
const pop=(t,a)=>({a:pr(t,a,.12),z:.6+.4*back(pr(t,a,.35))});
// bandeau de texte plat (chiffres, dates)
const mot=(t,X,Y,s,o={})=>{const a=o.a??1;if(a<=0)return;x.save();x.globalAlpha=cl(a);x.translate(X,Y);x.rotate((o.r||0)*PI/180);x.scale(o.z??1,o.z??1);x.font=`800 ${s}px B`;x.fontStretch='condensed';x.textAlign=o.al||'center';x.textBaseline='middle';if(!o.net){x.lineJoin='round';x.strokeStyle=o.bord||C.fonce;x.lineWidth=s*.16;x.strokeText(t,0,0)}x.fillStyle=o.c||'#fff';x.fillText(t,0,0);x.restore()};
// barque à voile en papier plié
const barque=(X,Y,s,o={})=>{x.save();x.translate(X,Y);x.scale(o.g?-s:s,s);x.rotate((o.r||0));x.shadowColor='rgba(2,20,26,.5)';x.shadowBlur=8;x.shadowOffsetX=4;x.shadowOffsetY=7;x.fillStyle='#7B4A2B';x.beginPath();x.moveTo(-62,4);x.quadraticCurveTo(-48,40,0,42);x.quadraticCurveTo(52,40,72,-6);x.quadraticCurveTo(30,12,-62,4);x.fill();x.fillStyle=o.v||C.papier;x.beginPath();x.moveTo(-34,-92);x.quadraticCurveTo(6,-86,40,-96);x.quadraticCurveTo(56,-50,36,-12);x.quadraticCurveTo(4,-4,-34,-10);x.quadraticCurveTo(-16,-50,-34,-92);x.fill();x.shadowColor='transparent';x.strokeStyle='#5a3620';x.lineWidth=5;x.beginPath();x.moveTo(0,18);x.lineTo(0,-108);x.stroke();x.strokeStyle='rgba(225,75,50,.8)';x.lineWidth=7;for(const u of[-70,-46,-22]){x.beginPath();x.moveTo(-26,u);x.quadraticCurveTo(8,u+5,44,u-2);x.stroke()}x.strokeStyle='rgba(255,255,255,.55)';x.lineWidth=5;x.beginPath();x.moveTo(-86,40);x.quadraticCurveTo(-40,56,0,46);x.quadraticCurveTo(50,56,92,38);x.stroke();x.restore()};
const zoom=(z,cx,cy,f)=>{x.save();x.translate(W/2,H/2);x.scale(z,z);x.translate(-cx,-cy);f();x.restore()};
const image=(i,X,Y,w,r=0,o={})=>{const h=w*i.height/i.width;x.save();x.globalAlpha=o.a??1;x.translate(X,Y);x.rotate(r*PI/180);x.scale(o.z??1,o.z??1);x.shadowColor='rgba(2,20,26,.6)';x.shadowBlur=26;x.shadowOffsetY=16;x.fillStyle='#fffaf0';x.fillRect(-w/2-10,-h/2-10,w+20,h+20);x.shadowColor='transparent';x.drawImage(i,-w/2,-h/2,w,h);x.restore()};
function fin(note='Carte simplifiée CurioScope'){if(pap){x.save();x.globalCompositeOperation='multiply';x.globalAlpha=.55;x.drawImage(pap,0,0,W,H);x.restore()}
 if(note){x.save();x.font='800 30px B';x.fontStretch='condensed';const w_=x.measureText(note).width;x.fillStyle='rgba(6,34,40,.78)';x.fillRect(W-w_-64,H-62,w_+36,46);x.fillStyle='#F3E6CD';x.textAlign='right';x.textBaseline='middle';x.fillText(note,W-46,H-38);x.restore()}}
