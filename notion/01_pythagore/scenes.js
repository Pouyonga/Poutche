const c=document.getElementById('c').getContext('2d'),INK='#14213D',NAV='#26365C',SOFT='#5B6B86',OR='#F2A019',ORT='#C96F00',RO='#E8392E',BL='#2F6BEA',GR='#AFBED3',VE='#1E9E62',W='#fff',PI=Math.PI;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),E=x=>{x=cl(x);return x*x*(3-2*x)},O=x=>1-Math.pow(1-cl(x),3),k=(t,a,d=.5)=>O((t-a)/d),m=(t,a,b)=>E((t-a)/(b-a)),L=(a,b,x)=>a+(b-a)*x,Lp=(p,q,x)=>[L(p[0],q[0],x),L(p[1],q[1],x)];
const vis=(t,a,b,d=.35)=>Math.min(k(t,a,d),1-E((t-b)/d)),pulse=(t,a,d=.7)=>t>a&&t<a+d?Math.sin((t-a)/d*PI):0;
function T(x,X,Y,z,w=700,col=INK,al=1,align='center'){if(al<=.003)return;c.save();c.globalAlpha*=al;c.font=`${w} ${z}px P`;c.fillStyle=col;c.textAlign=align;c.textBaseline='middle';c.fillText(x,X,Y);c.restore()}
// texte en plusieurs couleurs : [[texte, couleur, début], ...]
function rich(t,X,Y,z,parts,w=900,align='center'){c.font=`${w} ${z}px P`;const ws=parts.map(p=>c.measureText(p[0]).width),tot=ws.reduce((a,b)=>a+b,0);let x=align=='center'?X-tot/2:X;parts.forEach((p,i)=>{T(p[0],x,Y,z,w,p[1],p[2]==null?1:k(t,p[2],.3),'left');x+=ws[i]})}
function A_(al,f){if(al<=.003)return;c.save();c.globalAlpha*=al;f();c.restore()}
function poly(p,col,al=1,lw=0){A_(al,()=>{c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.closePath();c.lineJoin='round';if(lw){c.strokeStyle=col;c.lineWidth=lw;c.stroke()}else{c.fillStyle=col;c.fill()}})}
function line(p,q,col,lw,al=1,dash){A_(al,()=>{c.strokeStyle=col;c.lineWidth=lw;c.lineCap='round';if(dash)c.setLineDash(dash);c.beginPath();c.moveTo(...p);c.lineTo(...q);c.stroke()})}
function dot(x,y,r,col,al=1){A_(al,()=>{c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,7);c.fill()})}
function card(x,y,w,h,r=26,col=W,al=1){A_(al,()=>{c.shadowColor='rgba(20,33,61,.14)';c.shadowBlur=46;c.shadowOffsetY=16;c.fillStyle=col;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()})}
function at(X,Y,z,f,r=0){c.save();c.translate(X,Y);c.rotate(r);c.scale(z,z);f();c.restore()}
function cam(z,x,y,f,sx=960,sy=540){c.save();c.translate(sx,sy);c.scale(z,z);c.translate(-x,-y);f();c.restore()}
function pill(s,X,Y,z,col,al=1,fg=W){A_(al,()=>{c.font=`900 ${z}px P`;const w=c.measureText(s).width+z*.9;c.fillStyle=col;c.beginPath();c.roundRect(X-w/2,Y-z*.72,w,z*1.4,z*.7);c.fill();T(s,X,Y+z*.04,z,900,fg)})}
function scene(t,a,b,f,d=.35){if(t<a||t>b+d)return;A_(Math.min(a<=0?1:k(t,a,d),1-E((t-b)/d)),f)}
function circ(x,y,rx,ry,p,col=RO){if(p<=0)return;c.save();c.strokeStyle=col;c.lineWidth=9;c.lineCap='round';c.beginPath();c.ellipse(x,y,rx,ry,-.04,-2.2,-2.2+6.5*p);c.stroke();c.restore()}
function tick(x,y,s,col,al=1,ok=1){A_(al,()=>{c.strokeStyle=col;c.lineWidth=s*.26;c.lineCap=c.lineJoin='round';c.beginPath();if(ok){c.moveTo(x-s*.5,y);c.lineTo(x-s*.12,y+s*.4);c.lineTo(x+s*.6,y-s*.45)}else{c.moveTo(x-s*.4,y-s*.4);c.lineTo(x+s*.4,y+s*.4);c.moveTo(x+s*.4,y-s*.4);c.lineTo(x-s*.4,y+s*.4)}c.stroke()})}
// --- pizzas : 1 point = même surface partout (360 + 640 = 1000)
const Q=5.8,STEP=50*Q/Math.sqrt(1000),GA=PI*(3-Math.sqrt(5)),SD=[...Array(1400)].map((_,i)=>{const r=STEP*Math.sqrt(i+.5),a=i*GA;return[r*Math.cos(a),r*Math.sin(a)]});
const P1=[285,520],P2=[800,520],P3=[1490,520],R1=30*Q,R2=40*Q,R3=50*Q;
function plate(x,y,R,al,part=0,rot=0){A_(al,()=>{c.translate(x,y);c.rotate(rot);const a0=part?(part>0?PI:0):0,a1=part?a0+PI:2*PI;c.shadowColor='rgba(20,33,61,.18)';c.shadowBlur=36;c.shadowOffsetY=14;c.fillStyle='#D99B55';c.beginPath();c.arc(0,0,R+13,a0,a1);c.fill();c.shadowColor='transparent';c.fillStyle='#FFEFC9';c.beginPath();c.arc(0,0,R+2,a0,a1);c.fill()})}
function grains(x,y,R,col,al,part=0,rot=0,n0=0){A_(al,()=>{c.translate(x,y);c.rotate(rot);const n=n0||Math.round((R/STEP)**2),z=R/(STEP*Math.sqrt(n));c.scale(z,z);c.fillStyle=col;c.beginPath();for(let i=0;i<n;i++){const[a,b]=SD[i];if(part&&b*part>-3)continue;c.moveTo(a+6.3,b);c.arc(a,b,6.3,0,7)}c.fill()})}
// vraie pizza (photo), rayon R
function photo(x,y,R,al,rot){A_(al,()=>{c.translate(x,y);c.rotate(rot);c.shadowColor='rgba(20,33,61,.28)';c.shadowBlur=30;c.shadowOffsetY=12;const d=2.2*(R+13);c.drawImage(PZ,-d/2,-d/2,d,d)})}
const pizza=(x,y,R,col,al=1,part=0,rot=0,n=0)=>{plate(x,y,R,al,part,rot);grains(x,y,R,col,al,part,rot,n)};
function empty(x,y,R,al){A_(al,()=>{c.fillStyle=W;c.strokeStyle=GR;c.lineWidth=6;c.setLineDash([16,14]);c.beginPath();c.arc(x,y,R+6,0,7);c.fill();c.stroke()})}
function vol(t,t0,d,p1,p2,p3){const fly=i=>E((t-t0-i/1000*d)/.85);[[p1,OR,0,360],[p2,RO,360,640]].forEach(([q,col,i0,n])=>{c.fillStyle=col;c.beginPath();for(let i=0;i<n;i++){const s=SD[i],e=SD[i0+i],f=fly(i0+i),x=L(q[0]+s[0],p3[0]+e[0],f),y=L(q[1]+s[1],p3[1]+e[1],f)-Math.sin(f*PI)*150;c.moveTo(x+6.3,y);c.arc(x,y,6.3,0,7)}c.fill()})}
// --- triangle rectangle : P = angle droit, a = bout du côté orange, b = bout du côté rouge
function mark(P,a,b,col=W,al=1,s=42,lw=8){A_(al,()=>{const u=p=>{const d=Math.hypot(p[0]-P[0],p[1]-P[1]);return[(p[0]-P[0])/d*s,(p[1]-P[1])/d*s]},x=u(a),y=u(b);c.strokeStyle=col;c.lineWidth=lw;c.lineJoin='miter';c.beginPath();c.moveTo(P[0]+x[0],P[1]+x[1]);c.lineTo(P[0]+x[0]+y[0],P[1]+x[1]+y[1]);c.lineTo(P[0]+y[0],P[1]+y[1]);c.stroke()})}
function sq(p,q,opp,col,g=1,al=1,bands){if(g<=0)return;const dx=q[0]-p[0],dy=q[1]-p[1];let n=[dy,-dx];if((opp[0]-p[0])*n[0]+(opp[1]-p[1])*n[1]>0)n=[-dy,dx];const B=(u,v,C,A=1)=>poly([[p[0]+n[0]*u,p[1]+n[1]*u],[q[0]+n[0]*u,q[1]+n[1]*u],[q[0]+n[0]*v,q[1]+n[1]*v],[p[0]+n[0]*v,p[1]+n[1]*v]],C,al*A);if(col)B(0,g,col);if(bands)bands(B);return[(p[0]+q[0])/2+n[0]*.5,(p[1]+q[1])/2+n[1]*.5]}
const ctr=(p,q,o)=>{const dx=q[0]-p[0],dy=q[1]-p[1];let n=[dy,-dx];if((o[0]-p[0])*n[0]+(o[1]-p[1])*n[1]>0)n=[-dy,dx];return[(p[0]+q[0])/2+n[0]*.5,(p[1]+q[1])/2+n[1]*.5]};
function faisceau(P,a,b,p,al=1){if(p<=0)return;poly([P,Lp(P,a,p),Lp(P,b,p)],BL,.35*al)}
// --- la boîte (carré de côté a+b), les triangles ne font que glisser
const a=300,b=400,S=700,mir=p=>p.map(v=>[S-v[0],v[1]]);
const TR=[[[0,0],[a,0],[0,b]],[[S,0],[a,0],[S,a]],[[S,S],[S,a],[b,S]],[[0,S],[b,S],[0,b]]];
function boite(X,Y,z,o){A_(o.al??1,()=>at(X,Y,z,()=>{c.save();c.shadowColor='rgba(20,33,61,.16)';c.shadowBlur=50;c.shadowOffsetY=18;c.fillStyle=W;c.fillRect(0,0,S,S);c.restore();
 const H=mir([[a,0],[S,a],[b,S],[0,b]]);poly(H,BL,o.bleu||0);if(o.mk)mark(H[2],H[1],H[3],W,o.mk,44,8);
 if(o.or)poly(mir([[0,b],[a,b],[a,S],[0,S]]),OR,o.or);if(o.ro)poly(mir([[a,0],[S,0],[S,b],[a,b]]),RO,o.ro);
 const mv=[[0,0],[0,b*o.m2],[-b*o.m3,-a*o.m3],[a*o.m4,0]];
 TR.forEach((p,i)=>{const z=o.app?o.app[i]:1;if(z<=0)return;const q=mir(p.map(v=>[v[0]+mv[i][0],v[1]+mv[i][1]])).map(v=>[v[0],v[1]-60*(1-z)]);poly(q,NAV,z);poly(q,W,z,4)});
 poly([[0,0],[S,0],[S,S],[0,S]],INK,1,9)}))}
const A0=[670,560],B0=[1250,560],TH0=2*Math.atan2(3,4);
const apex=th=>[960-290*Math.cos(th),560-290*Math.sin(th)];
function copie(X,Y,w,h,titre,al=1){A_(al,()=>{card(X,Y,w,h,14);for(let y=Y+150;y<Y+h-30;y+=86)line([X+30,y],[X+w-30,y],'#DCE6F3',3);line([X+92,Y+20],[X+92,Y+h-20],'#F3B9B4',4);T(titre,X+125,Y+72,44,700,SOFT,1,'left')})}

function render(t){
 c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;const g=c.createLinearGradient(0,0,0,1080);g.addColorStop(0,'#E6F1FB');g.addColorStop(1,'#FFFDF8');c.fillStyle=g;c.fillRect(0,0,1920,1080);
 // 1. l'offre
 if(t<35.6)A_(1-E((t-35.2)/.35),()=>{const un=(p,R,col,s,n)=>{const q=k(t,s,.5);return[p[0],p[1]+50*(1-q),q]},vide=k(t,19.1,.6),fin=k(t,24.2,.3);
  const q1=un(P1,0,0,-.5),q2=un(P2,0,0,-.35),q3=un(P3,0,0,-.2);
  empty(...P3,R3,vide*(1-fin));const dp=m(t,17.5,18.3);plate(q3[0],q3[1],R3,dp*Math.max(1-vide,fin));grains(q3[0],q3[1],R3,BL,dp*(1-vide));
  const pl=L(1,.3,m(t,21.3,23.8));plate(q1[0],q1[1],R1,dp*pl);plate(q2[0],q2[1],R2,dp*pl);
  const ph=1-m(t,17.5,18.5);photo(q1[0],q1[1],R1,q1[2]*ph,.9);photo(q2[0],q2[1],R2,q2[2]*ph,2.6);photo(q3[0],q3[1],R3,q3[2]*ph,0);A_(Math.min(q1[2],1-ph),()=>{if(t<1.2){grains(q1[0],q1[1],R1,OR,1);grains(q2[0],q2[1],R2,RO,q2[2])}else vol(t,20.8,2.5,P1,P2,P3)});
  const cm=(s,p,R,al)=>T(s,p[0],p[1]+R+72,58,700,INK,al);cm('30 cm',P1,R1,k(t,4.9));cm('40 cm',P2,R2,k(t,6.2));cm('50 cm',P3,R3,k(t,9));
  T('+',514,520,110,900,INK,k(t,.9));T('ou',1116,520,80,900,SOFT,k(t,1.3)*(1-k(t,20.3,.3)));const e=k(t,24.3,.35);if(e>0)at(1116,520,L(1.9,1,e),()=>T('=',0,0,150,900,INK,e));
  T('Deux offres, même prix',960,120,92,900,INK,vis(t,1.2,9.7));T('Laquelle ?',960,120,104,900,INK,vis(t,10.1,12.5));
  T('30 + 40 = 70',560,120,92,900,INK,vis(t,12.9,18.2));T('70 > 50 ?',1490,120,92,900,SOFT,vis(t,15.3,18.2));
  T('Exactement la même quantité.',960,120,90,900,INK,vis(t,25.9,28));T('Un hasard ?',960,120,104,900,INK,vis(t,28.4,31.5));T('Pourquoi ?',960,120,104,900,BL,vis(t,31.9,33.4));T('+ un exercice comme au brevet',960,120,84,900,INK,vis(t,33.8,35.2));
  T('Tailles = diamètres. Même épaisseur.',960,1005,54,600,SOFT,vis(t,4.2,18.2))});
 // 2. les moitiés, le triangle, les carrés
 const wob=t>43.6&&t<48.3?-.28*(1-Math.cos((t-43.6)/4.7*2*PI)):0,C=apex(TH0+wob),sh=m(t,48.6,49.5),zz=L(1,.7,sh),cx=L(960,1180,sh);
 if(t>35.1&&t<57.5){const out=1-E((t-56.2)/.5),go=m(t,37,38.5),cut=m(t,36.2,36.9),la=Math.hypot(C[0]-A0[0],C[1]-A0[1]),lb=Math.hypot(C[0]-B0[0],C[1]-B0[1]),mid=(p,q)=>Lp(p,q,.5),pz=1-m(t,48.5,49.1);
  cam(zz,cx,525,()=>{A_(out*k(t,35.2,.4),()=>{
   const it=[[P1,R1,OR,mid(A0,C),la/2,Math.atan2(C[1]-A0[1],C[0]-A0[0]),360],[P2,R2,RO,mid(C,B0),lb/2,Math.atan2(B0[1]-C[1],B0[0]-C[0]),640],[P3,R3,BL,mid(A0,B0),290,PI,1000]];
   if(pz>0)for(const[p,R,col,d,r,rot,n]of it){const q=Lp(p,d,go);pizza(q[0],q[1]-18*cut*(1-go),t>42?r:R,col,pz,1,rot*go,n);pizza(p[0],p[1]+18*cut+120*go,R,col,1-m(t,37,37.6),-1,0)}
   sq(A0,C,B0,OR,m(t,49.1,49.7));sq(C,B0,A0,RO,m(t,49.35,49.95));sq(A0,B0,C,BL,m(t,49.6,50.2))})
   if(t<56.3){poly([A0,B0,C],INK,k(t,39.8,.5));mark(C,A0,B0,W,k(t,41.3,.3))}},960,525);
  T('un angle droit',960,960,66,700,INK,vis(t,41.3,43));T('Ça marche toujours.',960,960,66,700,INK,vis(t,44.3,46));T('Sans un seul calcul',960,960,66,700,INK,vis(t,46.9,48.3));
  A_(vis(t,50.6,52.9),()=>{card(1260,420,540,210);T('On a le droit ?',1530,490,58,900);T('Réponse à la fin',1530,565,46,600,SOFT)});
  A_(vis(t,53.5,56.1),()=>{T('bleu',1500,390,100,900,BL);T('=',1500,500,100,900,INK,k(t,54));rich(t,1500,610,72,[['orange',ORT],[' + ',INK],['rouge',RO]].map(p=>[...p,54.6]));T('?',1500,740,130,900,INK,k(t,55.3))})}
 // 3. la boîte
 if(t>56.2&&t<82.5){const sp=m(t,76.2,77.3),out=1-E((t-82.05)/.3),z=L(1.14,.9,sp),X=L(561,180,sp),Y=L(118,150,sp);
  A_(out,()=>{const mor=m(t,56.5,57.5);
   if(sp>0)boite(L(561,1110,sp),Y,.9,{al:sp,bleu:1,m2:0,m3:0,m4:0});
   const fl=pulse(t,71)*.25;boite(X,Y,z,{al:k(t,56.5,.5),app:[mor>=1?1:0,...[1,2,3].map(i=>k(t,57.7+i*.28,.35))],mk:vis(t,61.9,63.1),bleu:k(t,61.5,.4)*(1-m(t,63.3,63.9)),m3:m(t,64,65.3),m2:m(t,65.8,67.1),m4:m(t,67.6,68.9),or:Math.max(fl,k(t,73.2,.4)),ro:Math.max(fl,k(t,75.1,.35))});
   if(mor<1){const to=v=>[960+(v[0]-1180)*.7,525+(v[1]-525)*.7],C1=apex(TH0),f=[C1,A0,B0].map(to),d=mir(TR[0]).map(v=>[561+v[0]*1.14,118+v[1]*1.14]);poly(f.map((p,i)=>Lp(p,d[i],mor)),NAV)}
   T('=',960,465,150,900,INK,k(t,78.7,.3));
   T('orange',360,880,88,900,ORT,k(t,79.5,.3));T('+',560,880,88,900,INK,k(t,80.1,.3));T('rouge',735,880,88,900,RO,k(t,80.4,.3));T('=',960,880,88,900,INK,k(t,80.9,.3));T('bleu',1425,880,88,900,BL,k(t,81.3,.3))});
  A_(vis(t,58,63),()=>{T('4 fois',290,420,104,900);T('le même triangle',290,510,46,600,SOFT)});
  A_(vis(t,60.9,63),()=>{T('le trou',1640,420,104,900,BL);T('= le carré bleu',1640,510,46,600,SOFT,k(t,61.5))});
  T('rien ajouté',290,420,72,900,INK,vis(t,65.5,76));T('rien enlevé',290,525,72,900,INK,vis(t,67.2,76))}
 // 4. la formule : les carrés sortent des boîtes
 if(t>82&&t<92.4)A_(1-E((t-91.9)/.35),()=>{const y=640,f=m(t,82.1,83.3),D=[[[675,645,270,0],[780,y-93,186,0],'a²',OR,86.9],[[360,330,360,0],[1130,y-124,248,0],'b²',RO,87.8],[[1425,465,450,-.6435],[1610,y-155,310,0],'c²',BL,89.1]];
  const K=78,P=[200,y],a1=[P[0]+3*K,y],b1=[P[0],y-4*K];A_(k(t,83.5,.5),()=>{poly([P,a1,b1],INK);line(P,a1,OR,14);line(P,b1,RO,14);line(a1,b1,BL,14);mark(P,a1,b1,W,1,44,7);T('a',P[0]+1.5*K,y+58,68,900,ORT,k(t,86.9));T('b',P[0]-52,y-2*K,68,900,RO,k(t,87.8));T('c',P[0]+1.5*K+62,y-2*K-36,68,900,BL,k(t,89.1))});
  D.forEach(([p,q,l,col,s0])=>{const v=p.map((x,i)=>L(x,q[i],f)),s=v[2];at(v[0],v[1],1+.07*pulse(t,s0),()=>{c.fillStyle=col;c.fillRect(-s/2,-s/2,s,s);T(l,0,6,s*.5,900,W,k(t,s0,.3))},v[3])});
  T('+',940,y-93,120,900,INK,k(t,87.5,.3));T('=',1355,y-110,120,900,INK,k(t,88.6,.3));
  T('triangle rectangle seulement',960,170,66,700,INK,vis(t,84.3,89.8));T('Le théorème de Pythagore',960,850,104,900,INK,k(t,90.3))});
 // 5. l'hypoténuse
 scene(t,92.2,101.8,()=>{const P=[640,800],a1=[1012,800],b1=[640,304];poly([P,a1,b1],INK,1);faisceau(P,a1,b1,m(t,96.4,97.4));mark(P,a1,b1,W,1,60,8);line(a1,b1,BL,L(0,26,k(t,97.2)),k(t,97.2)*1);const h=pulse(t,98.3,.9);if(h)line(a1,b1,BL,26+18*h);
  T('Qui est le bleu ?',1380,300,84,900,BL,vis(t,93.6,96));A_(k(t,96.4),()=>{T('en face',1380,300,92,900);T('de l’angle droit',1380,400,72,700)});T('le plus long',1380,520,72,700,INK,k(t,98.3));const e=k(t,100.8,.4);if(e>0)at(1380,690,L(1.25,1,e),()=>pill('hypoténuse',0,0,96,BL,e))});
 // 6. le jeu
 scene(t,102.1,113.1,()=>{T('Montre l’hypoténuse',960,130,92,900,INK,k(t,105.2));[[330,560,2.5,300,230],[960,560,-.75,190,400],[1580,560,3.9,330,250]].forEach(([x,y,r,u,v],i)=>{const e=k(t,102.6+i*.35,.5),R=(p)=>{const X=p[0]-u/3,Y=p[1]-v/3;return[x+X*Math.cos(r)-Y*Math.sin(r),y+X*Math.sin(r)+Y*Math.cos(r)]},P=R([0,0]),p=R([u,0]),q=R([0,v]);A_(e,()=>{poly([P,p,q],'#8594AE');mark(P,p,q,W,1,46,8);const s=110.3+i*.22;faisceau(P,p,q,m(t,s,s+.4),2);line(p,q,BL,24,k(t,s+.3,.3))})});
  const r=cl((t-107.3)/3);if(t>107.3&&t<110.5){card(560,890,800,30,15,'#D5DEEB');card(560,890,800*(1-r)+.1,30,15,BL)}T('3 sur 3 ?',960,905,84,900,BL,k(t,110.9))});
 // 7. la phrase à retenir
 scene(t,113.3,120.5,()=>{cam(.66,960,560,()=>{const C1=apex(TH0);sq(A0,C1,B0,OR);sq(C1,B0,A0,RO);sq(A0,B0,C1,BL);poly([A0,B0,C1],INK);mark(C1,A0,B0)},470,560);
  const X=900;rich(t,X,250,62,[['Si un triangle est ',INK,113.5],['rectangle',INK,115]],700,'left');rich(t,X,390,66,[['le carré de l’',INK,115.9],['hypoténuse',BL,116.6]],900,'left');T('=',X,510,100,900,INK,k(t,117.9),'left');T('la somme des carrés',X,640,66,900,INK,k(t,118.2),'left');rich(t,X,740,66,[['des ',INK,119.2],['deux ',ORT,119.2],['autres côtés',RO,119.4]],900,'left')});
 // 8. le parc
 if(t>120.6&&t<163)scene(t,120.7,162.4,()=>{const P=[700,660],A=[952,660],B=[700,324],z=m(t,132,134.4),zo=L(1.85,1,z);const txt=1-z;
  cam(zo,L(826,960,z),L(492,540,z),()=>{A_(L(1,.45,z),()=>{c.fillStyle='#BFE3A4';c.beginPath();c.roundRect(700,324,252,336,4);c.fill();let s=5;for(let i=0;i<46;i++){s=s*16807%2147483647;const x=712+s%226;s=s*16807%2147483647;const y=338+s%306;line([x,y],[x+3,y-6],'#98CC76',2.4);line([x+4,y],[x+8,y-5],'#98CC76',2.4)}});
   A_(1-z,()=>{line(P,A,'#E9D9B8',26);line(P,B,'#E9D9B8',26)});
   const gO=m(t,136.9,137.8),gR=m(t,140.2,141.2),v1=m(t,143,143.5),v2=m(t,143.4,143.9),bl=k(t,144,.4);
   sq(P,A,B,OR,gO);sq(P,B,A,RO,gR);if(t>142.9)sq(A,B,P,null,1,1,f=>{f(0,1,W,.7);f(0,.36*v1,OR);f(.36,.36+.64*v2,RO,v2>0?1:0);f(0,1,BL,bl)});
   if(z>.3)poly([P,A,B],INK,.9*cl((z-.3)/.7));
   const w1=m(t,125,126),w2=m(t,126.1,127.1),wl=m(t,129.2,130.3);line(P,A,OR,8,k(t,125,.3));line(P,Lp(P,B,w2),RO,8,w2>0?1:0);line(A,Lp(A,B,Math.max(wl,z)),BL,z>0?12:8,wl>0?1:0);
   if(t<132){const q=w2>0?Lp(P,B,w2):Lp(A,P,w1);dot(...q,9,INK,k(t,122.6)*(1-k(t,128.6)));dot(...Lp(A,B,wl),9,BL,k(t,128.8))}
   mark(P,A,B,z>.5?W:INK,k(t,123.8),z>.5?30:26,5);
   const fz=L(34,58,z);T('60 m',826,660+L(32,-38,z),fz,900,z>.5?W:ORT,k(t,125));if(z<.5)T('80 m',648,492,34,900,RO,k(t,126.3));at(736,520,1,()=>T('80 m',0,0,56,900,W,cl(z*2-1)),-PI/2);
   T('? m',870,478,30,900,BL,k(t,130.5)*(1-k(t,131.8)));
   T('3 600',826,772,64,900,W,k(t,139));T('m²',826,828,40,700,W,k(t,139));T('6 400',532,478,78,900,W,k(t,141.6));T('m²',532,545,44,700,W,k(t,141.6));
   const cb=ctr(A,B,P);T('10 000',cb[0],cb[1]-12,86,900,W,k(t,144));T('m²',cb[0],cb[1]+62,46,700,W,k(t,144));
   if(z>.9){line(A,B,W,pulse(t,149.1,1.2)*26+.1);line(A,B,BL,pulse(t,149.1,1.2)*16+.1)}});
  A_(txt,()=>{T('60 + 80',1560,420,84,900,INK,k(t,127));T('= 140 m',1560,530,104,900,INK,k(t,127.5));T('et en coupant ?',1560,670,56,700,BL,k(t,129.2))});
  const X=1610;T('J’additionne',X,180,66,900,INK,vis(t,135.2,144.4));rich(t,X,620,58,[['3 600',ORT,143.1],[' + ',INK,143.1],['6 400',RO,143.1]].map(p=>[p[0],p[1],t>144.4?999:p[2]]));
  A_(vis(t,145.5,150),()=>{T('la longueur ?',X,600,64,900,INK);line([X-215,602],[X+215,598],RO,12,k(t,146.3));T('la surface',X,710,78,900,BL,k(t,147.3));T('côté = ?',X,830,64,700,INK,k(t,149.2))});
  A_(k(t,150.6),()=>{const o=k(t,156.1,.3);T('? × ?',X,600,92,900,INK,1-o);T('100 × 100',X,600,82,900,BL,o);T('= 10 000',X,700,82,900,INK,k(t,154.3))});
  A_(k(t,161,.4),()=>{card(X-250,775,500,130,24,BL);rac(X-225,842,'10 000',58,W);T('= 100',X+140,844,58,900,W)})});
 // 9. le gain
 scene(t,162.7,169.1,()=>{const x=300,u=9;T('le raccourci',x,250,56,700,BL,1,'left');c.fillStyle=BL;c.fillRect(x,300,100*u*k(t,163.2,.6),110);T('100 m',x+50*u,357,72,900,W,k(t,163.6));
  T('les allées',x,520,56,700,INK,1,'left');const e=k(t,162.9,.6);c.fillStyle=OR;c.fillRect(x,570,60*u*e,110);c.fillStyle=RO;c.fillRect(x+60*u*e,570,80*u*e,110);T('60',x+30*u,627,66,900,W,e);T('80',x+100*u,627,66,900,W,e);
  const g=k(t,165.2);A_(g,()=>{c.strokeStyle=VE;c.lineWidth=7;c.setLineDash([18,14]);c.strokeRect(x+100*u,300,40*u,110);T('− 40 m',x+120*u,357,72,900,VE)});
  const s=k(t,167,.3);if(s>0)at(960,860,L(1.4,1,s),()=>{A_(s,()=>{card(-330,-62,660,124,16,VE);T('PELOUSE INTERDITE',0,4,56,900,W)})},-.03)});
 // 10. l'échelle
 if(t>169.3&&t<205.6)scene(t,169.4,205,()=>{const K=58,P=[760,700],A=[760+2.5*K,700],B=[760,700-6*K],z=m(t,183.7,185.2),zo=L(1.75,1,z);
  cam(zo,L(905,960,z),L(560,540,z),()=>{A_(L(1,.5,z),()=>{c.fillStyle='#D3DCE9';c.fillRect(600,250,160,450);for(let y=0;y<10;y++)for(let x=0;x<3;x++)line([608+x*54,270+y*44],[640+x*54,270+y*44],'#C0CBDB',3);line([560,702],[1260,702],'#8C9AB2',6)});
   const gB=m(t,186,186.9),gO=m(t,191.4,192.2),ret=m(t,196.5,197.5),gR=m(t,197.6,198.5);
   if(gB>0)sq(A,B,P,null,1,1,f=>{f(0,gB,BL);if(gO>=1||t>196){f(1-.148*m(t,195.8,196.4),1,OR,t>195.8?1-ret:0);if(ret>0)f(.852,1,'#EEF5FB',ret)}});
   sq(P,A,B,OR,gO);sq(P,B,A,RO,gR);if(z>.3)poly([P,A,B],INK,.9*cl((z-.3)/.7));
   // échelle
   const lad=k(t,172.3);A_(lad,()=>{const fr=L(.66,1,cl(z*2)),B0_=Lp(A,B,fr),d=[(B[0]-A[0])/377,(B[1]-A[1])/377],n=[-d[1]*9,d[0]*9],bc=t>179?BL:'#9A6B3F';if(z<.5){line([A[0]+n[0],A[1]+n[1]],[B0_[0]+n[0],B0_[1]+n[1]],bc,5);line([A[0]-n[0],A[1]-n[1]],[B0_[0]-n[0],B0_[1]-n[1]],bc,5);for(let i=1;i<15*fr;i++){const q=Lp(A,B,i/15);line([q[0]+n[0],q[1]+n[1]],[q[0]-n[0],q[1]-n[1]],bc,4)}}else line(A,B,BL,12)});
   // gouttière + ballon
   const des=m(t,203.7,204.7);const bo=Math.max(1-cl(z*2),k(t,201.5));line([744,B[1]-2],[784,B[1]-2],'#7C8AA3',9,bo);const bp=des>0?Lp([768,B[1]-20],[A[0]+34,686],des):[768,B[1]-20];dot(...bp,15,VE,bo);
   line(P,Lp(P,B,L(.7,1,z)),RO,9,k(t,182.6),z<.5?[14,12]:null);line(P,A,OR,9,k(t,175.3));mark(P,A,B,z>.5?W:INK,k(t,181.1),z>.5?26:30,5);
   if(z<.6)A_(1-z*1.6,()=>{T('6 m',683,350,38,900,INK,k(t,171.5));T('6,50 m',932,545,34,900,t>179?BL:'#85582F',k(t,173.5));T('2,50 m',832,732,32,900,ORT,k(t,175.3));T('?',792,432,70,900,RO,k(t,173.5))});
   const cb=ctr(A,B,P);T(t<198?'42,25':'36',cb[0],cb[1]-4,t<198?84:84,900,W,k(t,188.6)*(1-k(t,197.3,.3)));T('6,25',832,772,48,900,W,k(t,194.6));T('36',586,526,120,900,W,k(t,198.2));pill('6 m',760,526,50,RO,k(t,201.5,.3))});
  const X=1600;A_(1-z,()=>{T('L’échelle arrive',1530,300,70,900,INK,vis(t,176.6,178.3));T('au ballon ?',1530,390,70,900,INK,vis(t,176.6,178.3));A_(k(t,179),()=>{T('le bleu,',1530,300,76,900,BL);T('on l’a déjà',1530,390,76,900,INK)})});
  T('J’enlève',X,190,76,900,INK,k(t,184.3)*(z>.5?1:0));rich(t,X,640,52,[['6,5 × 6,5 = ',INK,186.6],['42,25',BL,188.6]]);rich(t,X,730,52,[['2,5 × 2,5 = ',INK,192.2],['6,25',ORT,194.6]]);rich(t,X,840,60,[['reste ',INK,197.9],['36',RO,198.3]]);T('6 mètres, pile',X,950,60,900,RO,k(t,202.1))});
 // 11. la règle
 scene(t,205.3,211.9,()=>{rich(t,960,150,96,[['Je cherche ',INK,205.6],['le bleu',BL,208.1],[' ?',INK,208.1]]);const box=(x,s,ti,col,f)=>A_(k(t,205.6)*L(.28,1,k(t,s)),()=>{card(x,270,780,620,34);T(ti,x+390,365,92,900,col);f(x)}),y=760,K=46;
  const S3=(x,n,col,al=1)=>A_(al,()=>{c.fillStyle=col;c.fillRect(x,y-n*K,n*K,n*K)});
  box(140,209,'OUI : j’ajoute',BL,x=>{S3(x+50,3,OR);S3(x+50+3*K+50,4,RO);T('=',x+460,y-80,90,900);const e=m(t,209.5,210.3);S3(x+505,5,BL,e);T('+',x+213,y-60,0)});
  box(1000,210.5,'NON : j’enlève',RO,x=>{S3(x+30,5,BL);T('−',x+290,y-80,80,900);S3(x+322,3,OR);T('=',x+494,y-80,80,900);S3(x+530,4,RO,m(t,210.9,211.5))});
  T('+',140+213,y-60,80,900,INK,k(t,209.2))});
 // 12. les copies
 scene(t,212.2,214.6,()=>{T('Trouve l’erreur',960,170,110,900);[0,1,2].forEach(i=>{const e=k(t,213.1+i*.25,.4);if(e>0)at(480+i*480,620+60*(1-e),1,()=>A_(e,()=>{copie(-190,-250,380,500,'');T(''+(i+1),30,20,200,900,BL)}),(i-1)*.05)})});
 scene(t,214.8,224.3,()=>{copie(110,150,820,620,'Copie 1');T('60² + 80² = 10 000',240,345,60,700,BL,k(t,215.4),'left');T('Raccourci :',240,500,60,700,BL,k(t,216.3),'left');T('10 000 m',240,600,92,900,BL,k(t,217.8),'left');circ(450,602,265,76,cl((t-220.4)/.5));
  const z=m(t,220.6,222);T('10 km !',1450,165,130,900,RO,k(t,220.6));A_(k(t,215.3),()=>{const s=L(2.3,.09,z),x=L(1230,1080,z),y=L(700,580,z),o=1-cl(z*3);c.fillStyle='#9BD278';c.fillRect(x,y-200*s,150*s,200*s);line([x,y],[x,y-200*s],RO,10*o+.1,o);line([x,y],[x+150*s,y],OR,10*o+.1,o);line([x+150*s,y],[x,y-200*s],BL,10*o+.1,o);line([1080,580],[L(1080,1830,z),580],BL,z>0?14:.1,z>0?1:0);T('le parc',1065,640,50,700,VE,k(t,221.7),'left');T('sa réponse',1500,640,50,700,BL,k(t,221.7))});
  A_(k(t,222.9),()=>{card(1060,720,760,170,26,BL);rac(1110,808,'10 000',80,W);T('= 100 m',1620,808,80,900,W)})});
 scene(t,224.8,240.2,()=>{copie(110,150,820,620,'Copie 2');T('6,5² + 2,5² = 48,5',240,345,60,700,BL,k(t,226.8),'left');T('Hauteur :',240,500,60,700,BL,k(t,228.8),'left');T('≈ 7 m',240,600,92,900,BL,k(t,229.7),'left');circ(380,345,34,42,cl((t-235.8)/.4));A_(k(t,236.7),()=>{T('−',380,425,120,900,RO)});
  const K=92,g=900,X=1240,r=m(t,233,234.4);c.fillStyle='#D3DCE9';c.fillRect(X-110,110,110,g-110);line([X-150,g],[1800,g],'#8C9AB2',7);const th=L(Math.acos(2.5/6.5),PI/2,r),foot=[X+14+6.5*K*Math.cos(th),g-4],top=[foot[0]-6.5*K*Math.cos(th),foot[1]-6.5*K*Math.sin(th)];line(foot,top,'#9A6B3F',16);
  A_(k(t,230),()=>{line([X-70,g-7*K],[X+150,g-7*K],RO,8);T('7 m',X+250,g-7*K,74,900,RO)});A_(k(t,234.3),()=>{line([X,g-6.5*K],[X+150,g-6.5*K],INK,5,1,[14,12]);T('6,50 m',X+290,g-6.5*K+30,64,900,INK)});
  A_(k(t,237.8),()=>{T('hypoténuse',1590,600,72,900,BL);T('= le plus long côté',1590,690,52,700,INK)})});
 scene(t,240.6,251.9,()=>{copie(110,150,820,620,'Copie 3');T('3² + 4² = 25',240,345,66,700,BL,k(t,241.8),'left');rac(240,475,'25',66,BL,k(t,242.1));T('= 5',420,475,66,700,BL,k(t,242.1),'left');T('3e côté : 5 cm',240,605,62,900,BL,k(t,242.5),'left');tick(770,345,60,VE,k(t,242.8,.3));tick(770,475,60,VE,k(t,243,.3));const X=k(t,244.5,.3);tick(845,610,110,RO,X,0);
  const P=[1180,720],K=120,an=72*PI/180,q=[P[0]+4*K,720],p=[P[0]+3*K*Math.cos(an),720-3*K*Math.sin(an)];A_(k(t,241.2),()=>{poly([P,q,p],'#8594AE');T('4 cm',P[0]+2*K,780,56,700,INK);T('3 cm',P[0]-95,535,56,700,INK)});
  const e=k(t,246.3,.5);A_(e,()=>{line([P[0],P[1]],[P[0],P[1]-330],RO,7,1,[18,14]);mark(P,[P[0]+9,P[1]],[P[0],P[1]-9],RO,1,70,8)});T('pas d’angle droit',1450,250,78,900,RO,k(t,248));T('pas de Pythagore',1450,900,78,900,INK,k(t,250.4))});
 // 13. à l'envers
 scene(t,252.5,257.1,()=>{const f=m(t,255.6,256.4);card(140,310,660,420,34);const P=[360,630],A=[570,630],B=[360,370];poly([P,A,B],INK);mark(P,A,B,W,1,60,8);card(1120,310,660,420,34);rich(t,1450,520,92,[['a²',ORT],[' + ',INK],['b²',RO],[' = ',INK],['c²',BL]]);at(960,520,1,()=>{const C=f>.5?BL:INK;line([-95,0],[95,0],C,18);line([45,-45],[95,0],C,18);line([45,45],[95,0],C,18)},PI*f);T('À l’envers',960,880,92,900,INK,k(t,255.7));T('Angle droit ?',960,180,84,900,INK,vis(t,253.6,257))});
 // 14. l'étagère
 if(t>257.2&&t<289.8)scene(t,257.3,289.2,()=>{const K=7.6,P=[700,630],de=4.88*PI/180*m(t,277,278.3)+.42*m(t,286.5,287.6),u=[Math.cos(de),Math.sin(de)],A=[700,630-30*K],B=[700+40*K*u[0],630+40*K*u[1]],hid=1-m(t,285.9,286.4);
  c.fillStyle='#D3DCE9';c.fillRect(560,150,140,760);A_(hid,()=>{const s=Math.max(.001,1);sq(A,B,P,BL,m(t,267.4,268.3));sq(P,A,B,OR,m(t,269.1,269.9));sq(P,B,A,RO,m(t,270.2,271));});
  at(700,630,1,()=>{c.fillStyle='#8A5A3B';c.beginPath();c.roundRect(0,-8,520,22,5);c.fill()},de);
  const bk=Math.max(1-k(t,267.2),k(t,286));[[BL,78],['#8E5BD0',62],[VE,88],[OR,70]].forEach(([col,h],i)=>{const sl=Math.pow(cl((t-287.3-(3-i)*.12)/1.3),2),d=345+i*34+sl*700;const q=[700+d*u[0],630+d*u[1]+(d>520?Math.pow((d-520)/200,2)*260:0)];A_(bk*k(t,258.1),()=>at(q[0],q[1],1,()=>{c.fillStyle=col;c.fillRect(0,-8-h,28,h)},de+sl*1.2))});
  A_(hid,()=>{line(P,A,OR,12,k(t,261));line(P,B,RO,12,k(t,263.2));line(A,B,BL,12,k(t,265.9));dot(...A,13,INK,k(t,261));dot(...B,13,INK,k(t,263.2));
   const l1=1-k(t,267.3);T('30 cm',605,516,48,900,ORT,k(t,261)*l1);T('40 cm',852,690,48,900,RO,k(t,263.2)*l1);T('50 cm',930,470,48,900,BL,k(t,266.2)*l1);
   const cb=ctr(A,B,P),co=ctr(P,A,B),cr=ctr(P,B,A),n=k(t,279.9,.3);T('2 500',...cb,82,900,W,k(t,268.3)*(1-k(t,276.9,.3)));T('2 704',...cb,82,900,W,n);T('900',...co,72,900,W,k(t,269.2));T('1 600',...cr,78,900,W,k(t,270.4));mark(P,A,B,VE,k(t,273.6)*(1-k(t,277,.3)),34,8)});
  const X=1540;A_(1-k(t,276.8,.3),()=>{rich(t,X,560,56,[['900',ORT,269.2],[' + ',INK,270],['1 600',RO,270.4]]);T('= 2 500',X,645,66,900,BL,k(t,271.5));T('angle droit',X-40,780,70,900,VE,k(t,273.5));tick(X+225,780,62,VE,k(t,273.8));pill('réciproque',X,910,66,INK,k(t,275))});
  A_(k(t,277)*(t>277?1:0),()=>{T('52 cm ?',X,560,80,900,BL,1-k(t,280));rich(t,X,560,60,[['2 704',BL,280.1],[' ≠ ',INK,281.3],['2 500',INK,281.3]]);T('pas d’angle droit',X,690,62,900,RO,k(t,282.9));pill('contraposée',X,830,66,INK,k(t,284.9))})});
 // 15. l'exercice
 if(t>289.5&&t<353.3)scene(t,289.6,352.9,()=>{const K=60,Bp=[240,800],Ap=[240,800-7*K],Cp=[240+4*K,800],X=720,i0=k(t,293.1);
  A_(1-k(t,292.8,.3),()=>{T('Un exercice',960,440,130,900);T('comme au brevet',960,590,130,900,BL,k(t,290.5))});
  A_(i0,()=>{poly([Bp,Ap,Cp],'#DDE6F2');poly([Bp,Ap,Cp],INK,1,8);line(Bp,Ap,RO,13,k(t,296.2));line(Bp,Cp,OR,13,k(t,298.4));faisceau(Bp,Ap,Cp,m(t,317,318.4),1-k(t,321.8));line(Ap,Cp,BL,14,k(t,318.3));mark(Bp,Ap,Cp,INK,1,46,7);T('A',240,328,72,900);T('B',185,842,72,900);T('C',532,842,72,900);T('7 cm',140,590,52,900,RO,k(t,297.2));T('4 cm',360,862,52,900,ORT,k(t,299.2));T('?',440,560,90,900,BL,k(t,300.6)*(1-k(t,344,.3)));const y81=k(t,344,.3);T('8,1 cm',470,550,58,900,BL,y81);
   card(X,35,1110,280,26);T('ABC est un triangle rectangle en B.',X+55,98,50,700,INK,1,'left');c.font='700 50px P';const wa=c.measureText('ABC est un triangle ').width,wb=c.measureText('rectangle en B.').width;circ(X+55+wa+wb/2,99,wb/2+26,44,cl((t-312.8)/.5),BL);T('AB = 7 cm     BC = 4 cm',X+55,176,50,700,INK,k(t,296.2),'left');T('Calculer AC. Arrondir au millimètre.',X+55,254,50,700,INK,k(t,300.3),'left')});
  const pa=vis(t,303.4,308.3);A_(pa,()=>{card(X+380,480,350,290,40,BL);c.fillStyle=W;c.beginPath();c.roundRect(X+475,540,55,170,12);c.roundRect(X+580,540,55,170,12);c.fill();T('À toi !',X+555,850,84,900,INK)});
  A_(k(t,308.5),()=>{copie(X,345,1110,690,'Ma copie');const ln=(s,y,z,parts,w=700)=>rich(t,X+130,y,z,parts.map(p=>p),w,'left');
   ln(0,480,48,[['Le triangle ABC est rectangle en B.',INK,311.6]]);ln(0,566,48,[['L’hypoténuse est [AC].',BL,319]]);ln(0,652,48,[['D’après le théorème de Pythagore :',INK,322.1]]);
   ln(0,738,56,[['AC²',BL,324.3],[' = ',INK,325.4],['AB²',RO,326.1],[' + ',INK,327.6],['BC²',ORT,328.2]],900);ln(0,824,52,[['AC²',BL,329.3],[' = ',INK,329.3],['7²',RO,329.3],[' + ',INK,329.3],['4²',ORT,329.3],[' = ',INK,330],['49',RO,330],[' + ',INK,330.4],['16',ORT,330.7],[' = 65',INK,331.5]],900);
   A_(k(t,332.9),()=>{T('AC =',X+130,910,56,900,INK,1,'left');rac(X+290,910,'65',56,INK)});A_(k(t,340.2),()=>{T('≈ 8,06…',X+462,910,54,900,SOFT,1,'left')});const e=k(t,343.4,.4);A_(e,()=>pill('AC ≈ 8,1 cm',X+905,910,52,BL))});
  A_(k(t,346.8),()=>{rich(t,370,965,52,[['8,1',BL,346.8],[' > 7',RO,348.6],['   8,1',BL,349.3],[' > 4',ORT,349.8]])})});
 // 16. retour aux pizzas
 if(t>353&&t<378.8)scene(t,353.2,378.3,()=>{const pi=i=>k(t,358.2+i*.35,.6),fall=m(t,368.9,370),vo=370.1,fin=k(t,372.9,.35),D=[[P1,R1,OR,363.9],[P2,R2,RO,364.8],[P3,R3,BL,365.8]];
  D.forEach(([p,R,col,s],i)=>{const e=k(t,353.3+i*.2,.5),y=p[1];A_(e*(1-fall),()=>{c.fillStyle=col;const r=R*(1+.03*pulse(t,s));A_(L(1,.3,pi(i)),()=>c.fillRect(p[0]-r,y-r+fall*200,2*r,2*r))})});
  empty(...P3,R3,m(t,369.9,370.3)*(1-fin));
  D.forEach(([p,R,col,s],i)=>{const e=pi(i),q=i<2?L(1,.3,m(t,370.6,372.4)):Math.max(1-m(t,369.7,370.1),fin);plate(p[0],p[1]-80*(1-e),L(R-12,R,fall),e*q);if(i==2)grains(p[0],p[1]-80*(1-e),R-12,col,e*(1-m(t,369.7,370.1)),0,0,1000);else if(t<vo)grains(p[0],p[1]-80*(1-e),L(R-12,R,fall),col,e,0,0,i?640:360)});
  if(t>=vo)vol(t,vo,2,P1,P2,P3);
  D.forEach(([p,R,col,s])=>{pill('79 %',p[0],p[1],66,INK,k(t,362,.3)*(1-k(t,367.8,.3)))});
  T('Et nos pizzas ?',960,120,100,900,INK,vis(t,353.6,356.3));T('On a le droit ?',960,120,100,900,INK,vis(t,356.9,361));T('la même part du carré',960,120,84,900,INK,vis(t,361.2,367.5));
  T('30²',P1[0],P1[1]+R1+80,84,900,ORT,k(t,372.1));T('+',514,520,110,900,INK,k(t,372.8,.3));T('40²',P2[0],P2[1]+R2+80,84,900,RO,k(t,373.1));T('=',1116,520,150,900,INK,k(t,374,.3));T('50²',P3[0],P3[1]+R3+80,84,900,BL,k(t,374.5));T('Pas une miette de trop.',960,120,92,900,INK,k(t,375.9))});
 // 17. la question
 if(t>378.5)A_(k(t,378.6,.4),()=>{const y=520;const r26=26*Q*1.2,r40=40*Q*1.2;[[260,r26,OR,379.1],[745,r26,OR,379.5],[1480,r40,BL,382.6]].forEach(([x,r,col,s])=>{const e=k(t,s,.5);photo(x,y+40*(1-e),r-13,e,x/300);T(r==r26?'26 cm':'40 cm',x,y+r+80,64,700,INK,e*k(t,380.7))});T('+',502,y,110,900,INK,k(t,380.8));T('ou',1060,y,90,900,SOFT,k(t,382.3));
  T('Tu prends quoi ?',960,125,108,900,INK,k(t,382.6));T('Même prix, même épaisseur',960,905,0);T('Ta réponse en commentaire',800,985,66,900,BL,k(t,387.1))});
}
function rac(x,y,s,z,col,al=1){A_(al,()=>{c.font=`900 ${z}px P`;const w=c.measureText(s).width;c.strokeStyle=col;c.lineWidth=z*.1;c.lineJoin='round';c.lineCap='round';c.beginPath();c.moveTo(x,y+z*.08);c.lineTo(x+z*.14,y);c.lineTo(x+z*.34,y+z*.45);c.lineTo(x+z*.58,y-z*.58);c.lineTo(x+z*.72+w+z*.08,y-z*.58);c.stroke();T(s,x+z*.72,y+z*.04,z,900,col,1,'left')})}
window.go=async()=>{await PZ.decode();await Promise.all([500,600,700,900].map(w=>document.fonts.load(`${w} 40px P`)))}
