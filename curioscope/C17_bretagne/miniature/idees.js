
const charge=async u=>{const i=new Image();i.src=u;await i.decode();return i};
// drapeaux dessinés puis ombrés comme du tissu
const toile=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const q=c.getContext('2d');f(q,w,h);const g=q.createLinearGradient(0,0,w,h*.25);for(let i=0;i<=14;i++)g.addColorStop(i/14,i%2?`rgba(255,255,255,${.10+.09*((i*7)%3)/2})`:`rgba(10,8,30,${.16+.12*((i*5)%4)/3})`);q.fillStyle=g;q.fillRect(0,0,w,h);if(pap){q.globalCompositeOperation='multiply';q.globalAlpha=.55;q.drawImage(pap,0,0,w,h)}return c};
const UK=toile(1200,1200,(q,w,h)=>{q.fillStyle='#0B2A7A';q.fillRect(0,0,w,h);const l=(a,b,c,d,W_,k)=>{q.strokeStyle=k;q.lineWidth=W_;q.beginPath();q.moveTo(a,b);q.lineTo(c,d);q.stroke()};l(0,0,w,h,190,'#fff');l(w,0,0,h,190,'#fff');l(0,0,w,h,72,'#D4182F');l(w,0,0,h,72,'#D4182F');l(w/2,0,w/2,h,330,'#fff');l(0,h/2,w,h/2,330,'#fff');l(w/2,0,w/2,h,200,'#D4182F');l(0,h/2,w,h/2,200,'#D4182F')});
const herm=(q,X,Y,s)=>{q.save();q.translate(X,Y);q.scale(s,s);q.fillStyle='#111';q.beginPath();q.moveTo(0,-14);q.quadraticCurveTo(3,6,16,30);q.quadraticCurveTo(6,24,0,34);q.quadraticCurveTo(-6,24,-16,30);q.quadraticCurveTo(-3,6,0,-14);q.fill();for(const[a,b]of[[0,-24],[-10,-13],[10,-13]]){q.beginPath();q.arc(a,b,5.5,0,7);q.fill()}q.restore()};
const BR=toile(1200,760,(q,w,h)=>{for(let i=0;i<9;i++){q.fillStyle=i%2?'#fbfaf5':'#15151a';q.fillRect(0,i*h/9,w,h/9+1)}q.fillStyle='#fbfaf5';q.fillRect(0,0,w*.42,h*5/9);const N=[4,3,4];N.forEach((n,r)=>{for(let i=0;i<n;i++)herm(q,w*.42*(i+.5+(n==3?.5:0))/4,h*5/9*(r+.5)/3-8,1.7)})});
// silhouette posée comme un objet : bord de papier blanc épais et ombre
const forme=(f,cx,cy,haut,rot,tex,o={})=>{const P=d3.geoMercator().rotate([-f.c[0],0]).center([0,f.c[1]]).scale(1).translate([0,0]).precision(.0001);const b=d3.geoPath(P).bounds(f.g),k=haut/(b[1][1]-b[0][1]);P.scale(k);const bb=d3.geoPath(P).bounds(f.g),mx=(bb[0][0]+bb[1][0])/2,my=(bb[0][1]+bb[1][1])/2,s=new Path2D(d3.geoPath(P)(f.g));x.save();x.translate(cx,cy);x.rotate(rot*PI/180);x.translate(-mx,-my);x.lineJoin='round';x.shadowColor='rgba(0,20,28,.7)';x.shadowBlur=26;x.shadowOffsetX=10;x.shadowOffsetY=18;x.strokeStyle='#fffdf6';x.lineWidth=o.b||20;x.stroke(s);x.shadowColor='transparent';x.fillStyle='#fffdf6';x.fill(s);x.save();x.clip(s);const w=bb[1][0]-bb[0][0],h=bb[1][1]-bb[0][1];if(typeof tex==='string'){x.fillStyle=tex;x.fillRect(bb[0][0]-9,bb[0][1]-9,w+18,h+18)}else{const r=Math.max(w/tex.width,h/tex.height)*(o.z||1);x.drawImage(tex,mx-tex.width*r/2+(o.dx||0),my-tex.height*r/2+(o.dy||0),tex.width*r,tex.height*r)}x.restore();if(o.fil){x.lineCap='round';x.setLineDash([13,9]);x.strokeStyle='rgba(60,35,15,.55)';x.lineWidth=5;x.save();x.translate(1.5,2.5);x.stroke(s);x.restore();x.strokeStyle='#F3E3BE';x.lineWidth=4;x.stroke(s);x.setLineDash([])}x.restore();return(a,b_)=>{const q=P([a,b_]),u=rot*PI/180,X=q[0]-mx,Y=q[1]-my;return[cx+X*Math.cos(u)-Y*Math.sin(u),cy+X*Math.sin(u)+Y*Math.cos(u)]}};
const GB={g:f_(ILE.geometry.coordinates.filter(c=>c[0].length>1500)),c:[-2.5,54.5]};
const BZ={g:f_(BZH.geometry.coordinates.slice().sort((a,b)=>b[0].length-a[0].length).slice(0,1)),c:[-3,48.2]};
const lisse=(f,n)=>({c:f.c,g:f_(f.g.geometry.coordinates.map(c=>[c[0].filter((_,i)=>i%n==0||i==c[0].length-1)]))});const GB2=lisse(GB,2),BZ2=BZ;
const sol=(a,b)=>{const g=x.createRadialGradient(640,330,80,640,360,850);g.addColorStop(0,a);g.addColorStop(1,b);x.fillStyle=g;x.fillRect(0,0,W,H);if(pap){x.save();x.globalCompositeOperation='multiply';x.globalAlpha=.7;x.drawImage(pap,0,0,W,H);x.restore()}};
const noeud=(X,Y,k=1)=>{epingle(X,Y,'#E14B32',k)};
const TU=await charge('/s/t_uk.jpg'),TB=await charge('/s/t_bzh.jpg'),TP=await charge('/s/t_papier.jpg'),TR=await charge('/s/t_route.jpg');pap=await charge('/s/t_grain.jpg');
let SAT=null;try{SAT=await charge('/i/p_sat.jpg')}catch(e){}
const I={
 A(){sol('#38C2BE','#0E7F86');const g=forme(GB,300,372,820,4,UK,{z:.92}),b=forme(BZ,975,215,300,-3,BR);const a=g(-1.7,52.6),c=b(-2.6,48.05);const X=690,Y=520;ficelle([X-305,Y+20],a,8,{w:17});ficelle([X+200,Y-60],c,-6,{w:17});noeud(...a,1.5);noeud(...c,1.5);etq('BRETAGNE',X,Y,170,{r:-5,bg:C.jaune})},
 B(){sol('#38C2BE','#0E7F86');forme(GB,290,372,830,5,UK,{z:.92});forme(BZ,965,215,310,-4,BR);etq('QUI A COPIÉ ?',760,535,140,{r:-5,bg:C.jaune})},
 C(){x.drawImage(SAT,0,0,W,H);x.fillStyle='rgba(0,0,0,.05)';x.fillRect(0,0,W,H);const a=[520,150],c=[620,560];const X=760,Y=350;ficelle([X-300,Y-10],a,10,{w:16});ficelle([X-290,Y+30],c,10,{w:16});noeud(...a,1.5);noeud(...c,1.5);etq('BRETAGNE',X,Y,170,{r:-5,bg:C.jaune})},
 D(t='BRETAGNE',z=172){sol('#3CC9C4','#0F868C');const g=forme(GB,205,358,672,5,UK,{z:1.08,b:18,dx:-20,dy:30}),b=forme(BZ,975,196,322,-4,BR,{b:20});const a=g(-1.9,52.7),c=b(-4.35,48.25);const r=11,w=larg(t,z)+z*1.42,h=z*1.42,q=r*PI/180;const E=[448,430];const X=E[0]+Math.cos(q)*(w/2-h*.3),Y=E[1]+Math.sin(q)*(w/2-h*.3)+0;etq(t,X,Y,z,{r,bg:C.jaune});ficelle(a,E,26,{w:19});ficelle(E,c,-6,{w:19});epingle(E[0],E[1],'#c99f63',1.05);noeud(...a,1.7);noeud(...c,1.7)},
 E(){I.D('QUI A COPIÉ ?',150)},
 F(){I.D('BRETAGNE ?',160)},
 G(t='QUI A COPIÉ ?',z=158,ts=173){x.drawImage(TP,0,0);const g=forme(GB2,205,360,676,3,TU,{z:1.02,b:20}),b=forme(BZ2,975,180,318,-4,TB,{b:20});const a=g(-1.55,52.9),c=b(-4.05,47.98);const r=-4,w=larg(t,z)+z*1.42,h=z*1.42,q=r*PI/180,X=778,Y=503,E=[X+Math.cos(q)*(-w/2+h*.3),Y+Math.sin(q)*(-w/2+h*.3)];etq(t,X,Y,z,{r,bg:C.jaune,ts,tx:20});ficelle(a,E,16,{w:17});ficelle(E,c,-62,{w:17});x.fillStyle='#8a6638';epingle(E[0],E[1],'#b98a50',.8);noeud(...a,1.25);noeud(...c,1.25)},
 H(t='GRANDE ?',z=150,ts=182){x.drawImage(TR,0,0,W,H);
  const cx=640,cy=440,pw=1130,ph=330,rr=26;x.save();x.translate(cx,cy);x.rotate(1.6*PI/180);
  // poteaux
  for(const X of[-330,330]){const g=x.createLinearGradient(X-24,0,X+24,0);g.addColorStop(0,'#8b9196');g.addColorStop(.35,'#eef1f2');g.addColorStop(1,'#71777c');x.fillStyle=g;x.fillRect(X-24,60,48,420)}
  const bo=(m)=>{x.beginPath();x.roundRect(-pw/2+m,-ph/2+m,pw-2*m,ph-2*m,Math.max(4,rr-m*.6))};
  x.shadowColor='rgba(0,12,24,.6)';x.shadowBlur=34;x.shadowOffsetX=8;x.shadowOffsetY=20;x.fillStyle='#fff';bo(0);x.fill();x.shadowColor='transparent';
  x.fillStyle='#D3202C';bo(9);x.fill();x.fillStyle='#FAFAF7';bo(40);x.fill();
  x.save();bo(0);x.clip();const g=x.createLinearGradient(-pw/2,-ph/2,pw/2,ph/2);g.addColorStop(0,'rgba(255,255,255,.35)');g.addColorStop(.45,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(20,40,70,.22)');x.fillStyle=g;x.fillRect(-pw/2,-ph/2,pw,ph);x.globalCompositeOperation='multiply';x.globalAlpha=.16;x.drawImage(pap,-pw/2,-ph/2,pw,ph);x.restore();
  x.fillStyle='#17181c';x.font='800 252px B';x.textAlign='center';x.textBaseline='middle';x.fillText('BRETAGNE',0,14);
  for(const X of[-pw/2+66,pw/2-66]){x.fillStyle='#9aa1a6';x.beginPath();x.arc(X,-ph/2+66,9,0,7);x.fill();x.fillStyle='#5d6469';x.fillRect(X-6,-ph/2+64,12,3)}
  x.restore();
  const X=530,Y=156,r=-6;const w=larg(t,z)+z*1.42,h=z*1.42,q=r*PI/180,E=[X+Math.cos(q)*(-w/2+h*.3),Y+Math.sin(q)*(-w/2+h*.3)],V=[142,326];
  etq(t,X,Y,z,{r,bg:C.jaune,ts,tx:12});ficelle(E,[V[0]-16,V[1]],-14,{w:15});ficelle([E[0]+2,E[1]+6],[V[0]+12,V[1]+4],16,{w:15});epingle(E[0],E[1],'#b98a50',.75);epingle(V[0],V[1],'#8d959b',1)}
};
window.idee=n=>{x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.clearRect(0,0,W,H);I[n]()};window.pret=1;
