// Personnages « bande dessinée » : trait épais, aplats, ombre nette, grands yeux. Repère tête : centre (0,0), menton 152 ; cou à 185.
const TR='#1a0d18',VI='#5d2f6e';
const PL_=(p,n=10)=>ch(lisse(p,true,n));
const cont=(p,w=7,c=TR)=>{C.save();C.strokeStyle=c;C.lineWidth=w;C.lineJoin=C.lineCap='round';C.stroke(p);C.restore()};
const li=(pts,w=5,c=TR)=>{C.save();C.strokeStyle=c;C.lineWidth=w;C.lineJoin=C.lineCap='round';C.stroke(ch(lisse(pts,false,10),false));C.restore()};
const dans=(p,f)=>{C.save();C.clip(p);f();C.restore()};
// aplat + motif + ombre nette du côté opposé à la lumière + filet de lumière. L = côté de la lumière (+1 droite)
function cel(p,c,o={}){const{L=1,d=26,e=9,om=.42,lu='#ffc98a',la=.75,mot,w=7,bas=.35}=o;C.save();C.fillStyle=c;C.fill(p);C.clip(p);if(mot)mot();const hors=(dx,dy)=>{const q=new Path2D();q.rect(-3000,-3000,6000,6000);q.addPath(p,new DOMMatrix([1,0,0,1,dx,dy]));return q};
 if(om){C.globalCompositeOperation='multiply';C.globalAlpha=om;C.fillStyle='#7d4a94';C.fill(hors(d*L,-d*bas),'evenodd')}C.globalCompositeOperation='source-over';if(la){C.globalAlpha=la;C.fillStyle=lu;C.fill(hors(-e*L,e*.4),'evenodd')}C.restore();if(w)cont(p,w)}
const QUI={
 afi:{peau:'#9a5b3c',om:'#74392b',lum:'#bd7c50',levre:'#b8434c',ow:36,oh:30,rob:'#12907f',mt:['#ffc53d','#ff7a3d'],bord:'#ff7a3d',sourcil:'#24121a',cou:58,coif:'chignon'},
 ayoko:{peau:'#7c4530',om:'#592d26',lum:'#a0633f',levre:'#a13742',ow:29,oh:22,rob:'#7a2a8c',mt:['#ffc53d','#c95fd0'],bord:'#ffc53d',sourcil:'#4b3540',cou:66,coif:'gele',lun:1,age:1,gel:['#f2a71f','#c9700f','#ffd974','#8c2f9c']},
 mere:{peau:'#93563a',om:'#6c372b',lum:'#b9774c',levre:'#c04452',ow:34,oh:28,rob:'#c23a55',mt:['#ffd166','#ff8f6b'],bord:'#ffd166',sourcil:'#24121a',cou:58,coif:'gele',gel:['#1fb3a6','#0c7c7c','#8ff0df','#ffd166']}};
QUI.ayokoJ={...QUI.ayoko,lun:0,age:0,gris:0,ow:33,oh:27,sourcil:'#24121a',levre:'#b8434c'};
// ------------------------------------------------ gestes : élan, départ vif, dépassement, arrêt
const geste_=x=>{if(x<=0)return 0;if(x<.22)return-.10*Math.sin(Math.PI*x/.22*.5);x=(x-.22)/.78;if(x>=1)return 1;const k=1-Math.pow(1-x,3.2);return lerp(-.10,1,k)+Math.sin(x*Math.PI)*.085};
const G=(t,l)=>{let v=l[0];for(let i=1;i<l.length;i++){const[T,B,d=.42]=l[i];if(t<T)break;const k=geste_((t-T)/d);v=Array.isArray(B)?B.map((b,j)=>lerp(v[j],b,k)):lerp(v,B,k)}return v};
const PO=(t,l)=>{let r=[l[0],l[0],1];for(let i=1;i<l.length;i++)if(t>=l[i][0]+.08)r=[i===1?l[0]:l[i-1][1],l[i][1],ss(0,.14,t-l[i][0]-.08)];return r};
const cil=(t,g)=>{const T=2.3,i=Math.floor(t/T+g),b=(i+.25+.6*hash(i+g*7)-g)*T,x=t-b;return x>0&&x<.2?1-Math.abs(x-.1)/.1:0};
// ------------------------------------------------ bouche : les lettres du mot, au moment où elles sont dites
const VIS={a:[.95,1.05],â:[.95,1.05],à:[.95,1.05],e:[.38,.92],é:[.5,1.16],è:[.66,1.12],ê:[.66,1.12],i:[.32,1.24],y:[.32,1.24],o:[.68,.66],ô:[.6,.58],u:[.34,.52],û:[.34,.52],m:[0,.95],b:[0,.95],p:[0,.9],f:[.14,1],v:[.14,1],l:[.34,1],n:[.26,1.02],t:[.24,1.04],d:[.28,1.02],r:[.34,.95],s:[.18,1.1],c:[.24,1.05],z:[.18,1.1],q:[.3,.8],g:[.3,.95],j:[.26,.72],x:[.2,1.05]};
const PHRASES=Object.entries(MOTS).filter(([k])=>k.startsWith('aveu')).flatMap(([k,l])=>l);
function parle(t){let o=0,w=0,s=0;for(let k=-2;k<=2;k++){const u=t+k*.022,m=PHRASES.find(q=>u>=q[0]&&u<=q[1]);let v=[0,1];if(m){const T=[...m[2].toLowerCase()].filter(z=>VIS[z]);if(T.length)v=VIS[T[Math.min(T.length-1,Math.floor((u-m[0])/(m[1]-m[0]+.001)*T.length))]]}const p=3-Math.abs(k);o+=v[0]*p;w+=v[1]*p;s+=p}const b=BOU[Math.round(t*25)]||0;return[cl(o/s*(.5+.75*b))*(b>.03?1:.25),w/s]}
// ------------------------------------------------ visage
function oeil(c,x,y,sx,cote,s,t){const ow=c.ow*sx,oh=c.oh,ouv=Math.max(0,s.oeil*(1-s.cli)),sq=s.joue||0;C.save();C.translate(x,y);C.scale(cote,1);
 // repère : +x = vers l'extérieur
 if(ouv<.16){li([[-ow,2],[-ow*.4,13],[ow*.3,13],[ow*1.05,0]],8);li([[ow*.75,6],[ow*1.25,9]],5);if(s.larme>.1)li([[-ow*.5,18],[ow*.3,19]],6,'rgba(214,240,255,.9)');C.restore();return}
 const ht=[[-ow,5],[-ow*.55,-oh*.72*ouv+1],[ow*.05,-oh*ouv],[ow*.62,-oh*.72*ouv],[ow*1.04,-3]],ba=[[ow*.6,oh*.52*(1-sq*.7)],[0,oh*.72*(1-sq*.8)],[-ow*.6,oh*.5*(1-sq*.7)]],p=PL_([[...ht[0],1],...ht.slice(1,4),[...ht[4],1],...ba],8);
 // paupière
 C.fillStyle=c.om;C.fill(ch(lisse(ht,false).concat(lisse(ht.map(([a,b],i)=>[a,b-(i==0||i==4?0:9)]),false).reverse())));li(ht.slice(1,4).map(([a,b])=>[a,b-10]),3,mix(c.om,TR,.45));
 C.fillStyle='#fffaf0';C.fill(p);dans(p,()=>{C.fillStyle='rgba(120,90,160,.30)';C.fill(ch(lisse(ht,false).concat(lisse(ht.map(([a,b])=>[a,b+9]),false).reverse())));const r=Math.min(ow,oh)*.80*(s.iris||1),ix=(s.rx*cote)*ow*.42,iy=s.ry*oh*.35+oh*-.06;
  C.save();C.translate(ix,iy);const e=(a,b,rx,ry,c)=>{C.fillStyle=c;C.beginPath();C.ellipse(a,b,rx,ry,0,0,TAU);C.fill()};e(0,0,r,r*1.08,'#2b1210');e(0,r*.25,r*.78,r*.70,'#7a3c1c');e(0,r*.5,r*.5,r*.36,'#c07a34');e(0,0,r*.48,r*.52,'#14080c');const m=s.larme>.2?Math.sin(t*9)*1.6:0;e(-r*.34*cote+m,-r*.40,r*.34,r*.36,'#fff');e(r*.38*cote-m,r*.36,r*.17,r*.18,'#fff');C.restore();
  if(s.larme>.05){C.fillStyle='rgba(196,232,255,.85)';C.beginPath();const h=oh*.72*(1-sq*.8);C.moveTo(-ow,h);for(let i=0;i<=8;i++){const u=i/8*2-1;C.lineTo(u*ow,h-(6+5*s.larme)*(1-u*u)-3+Math.sin(t*8+i)*1.1)}C.lineTo(ow,h+20);C.lineTo(-ow,h+20);C.fill()}});
 li(ba.slice().reverse(),3.4);encre(ht,c.age?9:11,TR,{a:.25,b:.06});if(!c.age){encre([[ow*.8,-oh*.42*ouv],[ow*1.15,-oh*.55*ouv-5],[ow*1.36,-oh*.62*ouv-9]],8,TR,{a:.02,b:.9});encre([[ow*.95,-5],[ow*1.28,-9],[ow*1.46,-15]],8,TR,{a:.02,b:.9})}
 C.restore()}
function bouche(c,x,y,sx,s,t){const w=36*s.bw*sx,o=s.bo*40,k=s.sour*14,tr_=s.trem?Math.sin(t*26)*2.4*s.trem:0;C.save();C.translate(x,y+tr_*.4);C.rotate(s.biais||0);const cg=[-w,-k],cd=[w,-k+tr_];
 const H=[[...cg,1],[-w*.45,-13+o*-.06],[-w*.14,-16-o*.06],[0,-12-o*.06],[w*.14,-16-o*.06],[w*.45,-13-o*.06],[...cd,1]],ib=[[w*.55,o+3-k*.1],[0,o+k*.5+4],[-w*.55,o+3-k*.1]],ob=[[w*.62,o+13],[0,o+19+k*.3],[-w*.62,o+13]],lev=PL_(H.concat(ob),8);C.fillStyle=c.levre;C.fill(lev);dans(lev,()=>{C.fillStyle='rgba(255,190,180,.5)';C.beginPath();C.ellipse(w*.12,o+11,w*.30,3.6,0,0,TAU);C.fill();C.fillStyle='rgba(60,10,30,.28)';C.fill(ch(lisse(H,false).concat([[w,0],[0,2],[-w,0]])))});cont(lev,4);
 const it=[[...cg,1],[-w*.4,-4-o*.10],[0,-3-o*.10+(o<4?k*.35:0)],[w*.4,-4-o*.10],[...cd,1]];if(o>3){const q=PL_(it.concat(ib),8);C.fillStyle='#4a0d1e';C.fill(q);dans(q,()=>{C.fillStyle='#e2646c';C.beginPath();C.ellipse(0,o+8,w*.6,o*.42,0,0,TAU);C.fill();C.fillStyle='#fffaf2';C.fill(PL_([[-w*.8,-14],[w*.8,-14],[w*.74,-2+Math.min(9,o*.3)],[0,2+Math.min(10,o*.34)],[-w*.74,-2+Math.min(9,o*.3)]]));if(s.dents){C.fill(PL_([[-w*.7,o+14],[w*.7,o+14],[w*.64,o-5],[0,o-2],[-w*.64,o-5]]))}});cont(q,4.5)}else li(it.map(([a,b])=>[a,b+2]),5.5);
 if(k>3)for(const q of[-1,1])li([[q*(w+2),-k-5],[q*(w+9),-k+1],[q*(w+5),-k+7]],3.6);C.restore()}
function larmes(c,x,y,sens,f,a,t,g){if(a<=.02)return;const l=[[x,y],[x+sens*9,y+34],[x+sens*13,y+70],[x+sens*4,y+104]],L=lisse(l,false,10),n=Math.max(3,Math.round(L.length*cl(a)));C.save();const q=L.slice(0,n);encre(q,17,'rgba(70,40,90,.55)',{a:.2,b:.12});encre(q,11.5,'#bfe6ff',{a:.2,b:.12});encre(q.map(p=>[p[0]-2.5,p[1]]),3.5,'#fff',{a:.3,b:.3});const e=q[n-1],r=9.5;C.fillStyle='#bfe6ff';C.beginPath();C.arc(e[0],e[1],r,0,TAU);C.fill();cont(rond_(e,r),3,'rgba(70,40,90,.8)');C.fillStyle='#fff';C.beginPath();C.arc(e[0]-3,e[1]-3,3.2,0,TAU);C.fill();
 if(a>=1)for(let i=0;i<2;i++){const u=(t*.75+i*.5+g)%1,p=L[Math.floor(u*(L.length-1))];C.fillStyle='#fff';C.globalAlpha=.9*Math.sin(u*Math.PI);C.beginPath();C.ellipse(p[0],p[1],4.5,8,0,0,TAU);C.fill()}C.restore()}
function natte(x,y,n,s,t,lx,ly,c){let X=x,Y=y;for(let i=0;i<n;i++){const u=i/n,e=new Path2D(),dx=lx*(u**1.3)*20+Math.sin(t*1.7+i*.4)*1.3*u;const w=17-u*5;e.ellipse(X+dx,Y,w,13.5,(i&1?.45:-.45),0,TAU);C.fillStyle='#34202b';C.fill(e);cont(e,4.5);li([[X+dx-w*.4,Y-4],[X+dx+w*.2,Y-6]],2.6,'#7a5060');if(i===n-2||i===n-4){const q=new Path2D();q.ellipse(X+dx,Y+2,w*.9,8,0,0,TAU);C.fillStyle='#ffc53d';C.fill(q);cont(q,4)}X+=dx*.34+s*.5;Y+=17.5+ly*u}}
function tete(c,s,t,LU){const mir=s.f<0?-1:1,f=Math.min(1,Math.abs(s.f)),pi=s.p,L=LU*mir;C.save();C.scale(mir,1);const lag=s.lag*mir,dx=f*47,dy=pi*26,sx2=1-.30*f,ex=[-55+f*40,55+f*38];
 // arrière : chignon, natte lointaine
 if(c.coif==='chignon'){const bx=-66*f-lag*9,by=-186-pi*16,b=PL_([[bx-66,by+22],[bx-62,by-34],[bx-20,by-66],[bx+34,by-60],[bx+68,by-18],[bx+58,by+34],[bx,by+54]]);cel(b,'#3a2430',{L,d:20,lu:'#8f6070',la:.9});for(const k of[-.6,0,.6])li([[bx+k*44-16,by+34],[bx+k*52,by-10],[bx+k*30+14,by-48]],4,'#160a12');li([[bx-52,by-22],[bx-28,by-46]],6,'#8f6070');const r=PL_([[bx*.7-54,-150-pi*12],[bx*.7,-166-pi*12],[bx*.7+54,-150-pi*12],[bx*.7+50,-126-pi*12],[bx*.7,-140-pi*12],[bx*.7-50,-126-pi*12]]);cel(r,'#ffc53d',{L,d:12,e:5});natte(112-f*18,-20,11,-.6,t+2,lag,0,c)}
 // oreille lointaine
 if(f<.55){const e=PL_([[126-f*50,-18],[152-f*52,-20],[154-f*52,20],[128-f*50,38]]);cel(e,c.peau,{L,la:0})}
 const V=PL_([[-62,-152],[-122-14*f,-106],[-137-6*f,-40],[-126,34],[-92+20*f,104],[-38+40*f,148+pi*6],[30+36*f,150+pi*6],[84+12*f,104],[123-2*f,46],[121-17*f,-8],[122-8*f,-60],[84,-136],[10,-160]],10);
 const jo=c.age?8:0;cel(V,c.peau,{L,d:30,lu:'#ffb877',mot:()=>{if(s.suie){C.fillStyle='rgba(50,26,44,.38)';for(const[a,b,w,h,r]of[[88,84,24,9,-.6],[-76+dx*.6,-62,34,12,.4],[24+dx,136,24,9,.1]]){C.beginPath();C.ellipse(a,b,w,h,r,0,TAU);C.fill()}}if(s.rouge){C.fillStyle=`rgba(226,70,80,${.34*s.rouge})`;for(const q of[0,1]){C.beginPath();C.ellipse(ex[q]+(q?14:-14),52+dy,32*(q?sx2:1),19,0,0,TAU);C.fill()}}}});
 // nez
 {const nx=dx*1.28,ny=54+dy*1.2;C.fillStyle=c.om;C.globalAlpha=.55;C.fill(PL_([[nx-L*4,ny-30],[nx-L*16,ny-2],[nx-L*22,ny+10],[nx,ny+16],[nx-L*2,ny-4]]));C.globalAlpha=1;li([[nx-22,ny],[nx-25,ny+10],[nx-14,ny+14],[nx,ny+12]],4.4);li([[nx+21-f*4,ny],[nx+24-f*5,ny+10],[nx+13,ny+14],[nx,ny+12]],4.4);if(f>.35)li([[nx+12,ny-36],[nx+21,ny-14],[nx+22,ny-2]],4);C.fillStyle=c.lum;C.beginPath();C.ellipse(nx+L*3,ny-5,7,5,0,0,TAU);C.fill()}
 if(c.age)for(const q of[-1,1]){const a=q<0?ex[0]-6:ex[1]+6-f*12;li([[dx*1.1+q*30*(q>0?sx2:1),68+dy],[dx+q*(50*(q>0?sx2:1)),84+dy],[dx+q*(54*(q>0?sx2:1)),104+dy]],3.6,mix(c.om,TR,.35))}
 const S2={...s,rx:s.rx*mir};oeil(c,ex[0],6+dy,1,-1,S2,t);oeil(c,ex[1],6+dy,sx2,1,S2,t);
 // sourcils
 for(const q of[0,1]){const k=q?sx2:1,e=q?1:-1,x=ex[q],y=-41+dy-(c.age?0:5)-s.oeil*6,w=c.ow;encre([[x-e*w*.95*k,y-s.si*15+6],[x-e*w*.15*k,y-8-(s.si+s.se)*7],[x+e*w*1.15*k,y+5-s.se*13]],c.age?12:15,c.sourcil,{a:.35,b:.8})}
 if(s.si<-.5)for(const q of[-1,1])li([[dx+q*7,-46+dy],[dx+q*9,-28+dy]],3.8,mix(c.om,TR,.4));if(s.si>.7)li([[dx-16,-70+dy],[dx,-75+dy],[dx+16,-70+dy]],3.6,mix(c.om,TR,.4));
 bouche(c,dx*1.08,101+dy*.9,1-.15*f,s,t);
 if(c.lun){for(const q of[0,1]){const r=q?sx2:1,x=ex[q],g=new Path2D();g.ellipse(x,10+dy,43*r,40,0,0,TAU);C.fillStyle='rgba(255,240,200,.13)';C.fill(g);dans(g,()=>{C.fillStyle='rgba(255,255,255,.34)';const k=s.f*70*mir+Math.sin(t*.8)*6;C.beginPath();C.moveTo(x-60+k,70);C.lineTo(x-38+k,70);C.lineTo(x+22+k,-50);C.lineTo(x+k,-50);C.fill()});cont(g,10);cont(g,5,'#ffc53d')}const a=ex[0]+43,b=ex[1]-43*sx2;li([[a,6+dy],[(a+b)/2,-2+dy],[b,6+dy]],9);li([[a,6+dy],[(a+b)/2,-2+dy],[b,6+dy]],4.5,'#ffc53d');li([[ex[0]-43,4+dy],[-128+f*46,0]],8);li([[ex[0]-43,4+dy],[-128+f*46,0]],4,'#ffc53d')}
 if(s.coul>0){larmes(c,ex[0]-8,30+dy,-1,f,s.coul,t,0);larmes(c,ex[1]+6*sx2,30+dy,.6,f,s.coul*1.15-.15,t,.4)}
 // cheveux / foulard
 if(c.coif==='chignon'){const h=PL_([[-122-4*f+f*30,26,1],[-142-8*f,-30],[-134-16*f,-112],[-70-6*f,-166],[12,-174],[92,-148],[130-7*f,-66],[120-12*f,-18,1],[104-4*f,-66],[62+f*20,-100],[dx*.6,-110],[-62+f*18,-98],[-108+f*26,-50]],10);cel(h,'#3a2430',{L,d:22,lu:'#8f6070',la:.9,mot:()=>{for(let i=-5;i<=5;i++){const x=i*23+dx*.5;li([[x*1.05+f*6,-88+Math.abs(i)*7],[x*.8-20*f,-140],[x*.28-54*f,-182]],4.4,'#170b13');li([[x*1.05+f*6+8,-98+Math.abs(i)*7],[x*.8-20*f+6,-136]],2.6,'#6d4657')}}})}
 else{const g=c.gel,l=-f*26-lag*7;if(c.age)cel(PL_([[-124+f*30,-50],[-100+f*34,-46],[-104+f*34,-4],[-124+f*32,6],[-136+f*26,-20]]),'#b9aab4',{L,d:8,la:0,w:5});
  C.save();C.scale(mir,1);const nd=PL_([[56+l,-236],[92+l,-312],[150+l,-330],[176+l,-290],[150+l,-236],[196+l,-214],[190+l,-164],[130+l,-168]]);cel(nd,g[0],{L,d:22,lu:g[2]});li([[96+l,-222],[128+l,-262],[146+l,-300]],4.5,g[1]);li([[106+l,-206],[150+l,-202],[176+l,-190]],4.5,g[1]);C.restore();
  const p=PL_([[-128+f*16,-34,1],[-150-4*f,-92],[-172+l,-176],[-140+l,-256],[-46+l,-300],[60+l,-288],[134+l,-232],[146+l*.6,-150],[126-8*f,-46,1],[72+f*16,-84],[dx*.6,-94],[-70+f*14,-82]],10);
  cel(p,g[0],{L,d:34,lu:g[2],mot:()=>{for(let j=0;j<9;j++)for(let i=-4;i<5;i++){const x=i*44+(j&1?22:0)+l*(j/8),y=-70-j*30;C.fillStyle=(i+j)&1?g[3]:g[2];C.beginPath();C.arc(x,y-Math.abs(x)*-.10,(i+j)&1?6.5:4.5,0,TAU);C.fill()}for(const[a,b,k]of[[-104,-138,18],[-142,-196,24],[-190,-246,22]]){const q=[[-170,a],[-60+l,a-k-10],[60+l,b-k+14],[170,b-8]];li(q.map(z=>[z[0],z[1]+9]),11,al(g[1],.8));li(q,5.5)}}})}
 // oreille proche et boucle
 {const x=-130+f*50,y=4,e=PL_([[x+14,-22],[x-12,-26],[x-18,2],[x-2,32],[x+14,28]]);cel(e,c.peau,{L,d:10,la:0,w:6});li([[x-4,-10],[x-8,4],[x+2,14]],3.6,c.om);const a=lag*.32+Math.sin(t*2)*.03;pos(x-2,34,1,a,()=>{if(c.lun||c.coif==='gele'){const r=new Path2D();r.arc(0,20,18,0,TAU);cont(r,11);cont(r,5.5,'#ffc53d')}else{const r=PL_([[0,0],[11,18],[0,42],[-11,18]]);cel(r,'#ffc53d',{L,d:6,e:3,w:5})}})}
 if(c.coif==='chignon')natte(-118+f*20,-34,13,-.5,t,lag,0,c);
 C.restore()}
// ------------------------------------------------ mains et bras
function mainB(x,y,a,z,c,pose,mir){const[pA,pB,k]=Array.isArray(pose)?pose:[pose,pose,1],A=MAINS[pA],B=MAINS[pB],V=A.map((l,i)=>l.map((q,j)=>[lerp(q[0],B[i][j][0],k),lerp(q[1],B[i][j][1],k)]));C.save();C.translate(x,y);C.rotate(a);C.scale(z,z*mir);const do_=PL_([[-30,-25],[8,-28],[42,-37],[76,-35],[88,-6],[78,33],[40,37],[6,29],[-30,25]]),f=V.slice(0,4).map((l,i)=>tubeP(l,[23,23,22,19][i],[17,17.5,16.5,14][i])),th=tubeP([[2,-10],...V[4]],35,19);
 for(const p of[do_,...f,th])cont(p,11/z);C.fillStyle=c.peau;for(const p of[...f,do_,th])C.fill(p);for(const p of[...f,do_])M(p,ch([[-40,14],[60,20],[200,14],[200,80],[-40,80]]),c.om,.55,0);C.fillStyle=c.peau;C.fill(th);const S_=V.slice(0,4).map(l=>lisse(l,false,8));for(let i=0;i<3;i++)li(S_[i].map((q,j)=>[(q[0]+S_[i+1][j][0])/2,(q[1]+S_[i+1][j][1])/2]).filter((q,j)=>j%4==0&&j<16),3.8/z);
 for(const s of[...S_,lisse(V[4],false,8)]){const e=s[s.length-1],p=s[s.length-3],n=Math.atan2(e[1]-p[1],e[0]-p[0]);C.save();C.translate(e[0],e[1]);C.rotate(n);C.fillStyle='#e9a58a';C.beginPath();C.ellipse(1,-2,7,5,0,0,TAU);C.fill();C.restore()}C.restore()}
// Bras en volume : la main avance devant le corps, le coude reste en bas et dehors (jamais de bascule).
const L1=206,L2=200;
function os3(S,p,cote){let d=[p[0]-S[0],p[1]-S[1],0];const R=(L1+L2)*.985,h=Math.hypot(d[0],d[1]);if(h>R){d[0]*=R/h;d[1]*=R/h}const q=Math.min(1,h/R);d[2]=185*(1-ss(.35,1,q));
 const D=Math.min(R,Math.hypot(...d))||1,n=d.map(v=>v/D),P=[cote*.5,1,-.3],k=P[0]*n[0]+P[1]*n[1]+P[2]*n[2],w=P.map((v,i)=>v-k*n[i]),W_=Math.hypot(...w)||1,a=(L1*L1-L2*L2+D*D)/(2*D),b=Math.sqrt(Math.max(0,L1*L1-a*a));
 return{E:[S[0]+n[0]*a+w[0]/W_*b,S[1]+n[1]*a+w[1]/W_*b],Q:[S[0]+d[0],S[1]+d[1]]}}
// A(u) = réglages du bras au temps u : position adoucie, main qui traîne un peu, poignet qui roule en douceur
function brasT(S,A,t,cote){const c={},os=k=>{if(c[k])return c[k];let x=0,y=0;for(const[d,w]of[[-2,.12],[-1,.23],[0,.3],[1,.23],[2,.12]]){const p=A(t+(k+d)*.045).p;x+=p[0]*w;y+=p[1]*w}return c[k]=os3(S,[x,y],cote)},ax=cote<0?2.094:1.047,br=k=>{const o=os(k),d=Math.atan2(o.Q[1]-o.E[1],o.Q[0]-o.E[0])-ax;return Math.atan2(Math.sin(d),Math.cos(d))},ang=k=>{let x=0,W_=0;for(const[d,w]of[[-4,.5],[-3,.8],[-2,1],[-1,1],[0,1],[1,1],[2,1],[3,.8],[4,.5]]){x+=br(k+d)*w;W_+=w}return x/W_+ax},cote_=a=>Math.cos(a)-cote*(.45*Math.sin(a)+.1)>0?1:-1;
 let m=0;for(let k=-2;k<=2;k++)m+=cote_(ang(k))/5;return{...A(t),...os(0),a:ang(0),roul:Math.abs(m)<.45?(m<0?-.45:.45):m}}
function brasB(c,S,A,t,LU,cote){const{E,Q}=A,l1=Math.hypot(E[0]-S[0],E[1]-S[1])||1,l2=Math.hypot(Q[0]-E[0],Q[1]-E[1])||1,af=Math.atan2(Q[1]-E[1],Q[0]-E[0]),an=A.a+(A.an||0),am=c.rob,mir=(A.mir||A.roul)*(A.pouce||1);
 const forme=(ps,col,mot)=>{for(const p of ps)cont(p,14);for(const p of ps){C.fillStyle=col;C.fill(p);if(mot)dans(p,mot)}},om=(a,b,x,y,p)=>M(p,seg([a[0]-LU*x*.34,a[1]+x*.22],[b[0]-LU*y*.34,b[1]+y*.22],x*.55,y*.55).p,'#2a0f3c',.26,0);
 const mh=()=>{if(A.objet)A.objet(Q,an);mainB(Q[0]+Math.cos(an)*8,Q[1]+Math.sin(an)*8,an,A.z||.92,c,A.pose||'repos',mir)};
 if(c.coif==='gele'&&c.lun!=null){ // manche large
  const u=[Math.cos(af),Math.sin(af)],W_=[lerp(E[0],Q[0],.86),lerp(E[1],Q[1],.86)],n=[-u[1],u[0]],b=n[1]>=0?1:-1,bl=[W_[0]+n[0]*b*33,W_[1]+n[1]*b*33+Math.min(1,Math.abs(n[1])*2.2)*34+Math.abs(n[1])*40],ht=[W_[0]-n[0]*b*33,W_[1]-n[1]*b*33],p1=seg(S,E,112,104).p,p2=PL_([[E[0]-n[0]*b*50,E[1]-n[1]*b*50],[...ht,1],[...bl,1],[lerp(E[0],bl[0],.45),lerp(E[1],bl[1],.45)+34],[E[0]+n[0]*b*50-u[0]*10,E[1]+n[1]*b*50-u[1]*10]],8),cE=rond_(E,52),cS=rond_(S,56);
  const mot=()=>motifB(c);forme([cS,p1,cE,p2],am,mot);om(S,E,112,104,p1);M(p2,ch([bl,[lerp(ht[0],bl[0],.5),lerp(ht[1],bl[1],.5)],[lerp(E[0],ht[0],.3),lerp(E[1],ht[1],.3)+20],[E[0],E[1]+120]]),'#2a0f3c',.28,0);
  {const c0=[(ht[0]+bl[0])/2,(ht[1]+bl[1])/2],dx=bl[0]-ht[0],dy=bl[1]-ht[1],R=Math.hypot(dx,dy)/2,e=new Path2D();e.ellipse(c0[0],c0[1],R,13+16*(1-Math.min(1,l2/190)),Math.atan2(dy,dx),0,TAU);cont(e,15);C.fillStyle='#2a0f3c';C.fill(e);C.lineWidth=7;C.strokeStyle=c.bord;C.stroke(e);
   const w=seg([lerp(E[0],Q[0],.84),lerp(E[1],Q[1],.84)],Q,42,40,0).p;cont(w,13);C.fillStyle=c.peau;C.fill(w);mh()}}
 else{const a=seg(S,E,64,54).p,b=seg(E,Q,54,40,8).p,cE=rond_(E,27);forme([a,cE,b],c.peau);om(S,E,64,54,a);om(E,Q,54,40,b);mh();{const u=.9,w=[lerp(E[0],Q[0],u),lerp(E[1],Q[1],u)],n=[-(Q[1]-E[1])/l2,(Q[0]-E[0])/l2],l=[[w[0]+n[0]*23,w[1]+n[1]*23],[w[0],w[1]],[w[0]-n[0]*23,w[1]-n[1]*23]];li(l,14);li(l,7.5,'#ffc53d')}
  const u=[(E[0]-S[0])/l1,(E[1]-S[1])/l1],n=[-u[1],u[0]],ra=a=>a>0?a*cl(l1/170,.62,1):a,k=(a,b)=>[S[0]+u[0]*ra(a)+n[0]*b,S[1]+u[1]*ra(a)+n[1]*b],p=PL_([k(-44,0),k(-22,-54),k(40,-62),[...k(92,-48),1],k(100,0),[...k(92,48),1],k(40,62),k(-22,54)],8);cel(p,am,{L:LU,d:20,mot:()=>motifB(c)});li([k(88,-46),k(97,0),k(88,46)],13);li([k(88,-46),k(97,0),k(88,46)],7,c.bord)}}
function motifB(c){if(c.coif==='gele'&&c.lun!=null)for(let j=-3;j<20;j++)for(let i=-7;i<8;i++){const x=i*74+(j&1?37:0),y=j*58;cont(rond_([x,y],13),5,c.mt[0]);C.fillStyle=c.mt[1];C.beginPath();C.arc(x,y,5,0,TAU);C.fill()}
 else for(let j=-3;j<20;j++)for(let i=-7;i<8;i++){const x=i*66+(j&1?33:0),y=j*54;pos(x,y,.95,(i+j)&1?.6:-.6,()=>{C.fillStyle=c.mt[0];C.beginPath();C.moveTo(0,-20);C.quadraticCurveTo(17,-2,0,20);C.quadraticCurveTo(-17,-2,0,-20);C.fill();li([[0,-10],[0,12]],3,c.rob)})}}
// ------------------------------------------------ personnage entier
const NEUTRE={f:0,p:0,r:0,b:0,lean:0,sq:0,oeil:1,cli:0,rx:0,ry:0,si:0,se:0,joue:0,sour:0,bo:0,bw:1,larme:0,coul:0,rouge:0,trem:0,suie:0,hx:0,hy:0,ep:0,lag:0,iris:1};
function perso(nom,x,y,z,E,t,o={}){const c=QUI[nom],LU=o.L??1,g=nom.length*.31,lire=u=>({...NEUTRE,...E(u)}),s=lire(t),s1=lire(t-.13),s2=lire(t-.26);s.lag+=cl(((s1.f-s.f)*1.5+(s1.r-s.r)*5+(s1.hx-s.hx)*.03+(s1.lean-s.lean)*6)*1.1-((s2.f-s1.f)*1.5+(s2.r-s1.r)*5)*.6,-2.4,2.4);s.cli=Math.max(s.cli,o.sanscli?0:cil(t,g));
 if(s.parle){const[bo,bw]=parle(t);s.bo=Math.max(s.bo,bo*(s.ampl||1));s.bw=lerp(s.bw,bw,.8)}
 const resp=Math.sin(t*2.1+g*9),sg=s.sanglot?Math.max(0,Math.sin(t*15))*Math.max(0,Math.sin(t*3.1+g))*s.sanglot:0,ay=c.coif==='gele'&&c.lun!=null,b=s.b,ew=(ay?150:136)*(1-.16*Math.abs(b)),ey=62-resp*3-sg*16-s.ep*22;
 C.save();C.translate(x,y);C.scale(z*(1-s.sq*.6),z*(1+s.sq));C.translate(0,185);
 // le corps pivote sur les hanches
 C.translate(0,440);C.rotate(s.lean);C.translate(0,-440);
 const Sg=[-ew-b*8,ey],Sd=[ew-b*8,ey],bd=(k,q)=>u=>{const v=E(u)[k];return v===undefined?{p:[q*(ew+34),430],pose:'repos'}:v},AG=s.g===null?null:brasT(Sg,bd('g',-1),t,-1),AD=s.d===null?null:brasT(Sd,bd('d',1),t,1),devG=AG&&AG.dev!==0,devD=AD&&AD.dev!==0;
 const part=o.part;if(part!=='bras'){if(AG&&!devG)brasB(c,Sg,AG,t,LU,-1);if(AD&&!devD)brasB(c,Sd,AD,t,LU,1);
 const co=b*22;let p;
 if(ay)p=PL_([[-52+co,0],[-ew+10,24+ey-62],[-ew-44,ey+40],[-ew-34,240],[-206,520],[-238,1120,1],[238,1120,1],[206,520],[ew+34,240],[ew+44,ey+40],[ew-10,24+ey-62],[52+co,0]],8);
 else p=PL_([[-50+co,2],[-ew+22,22+ey-62],[-ew-14,ey+14],[-122,180],[-92+b*6,318],[-128,470],[-132,760],[-112,1120,1],[112,1120,1],[132,760],[128,470],[92+b*6,318],[122,180],[ew+14,ey+14],[ew-22,22+ey-62],[50+co,2]],8);
 if(o.pieds)for(const q of[-1,1]){const P_=PL_([[q*50-34,1110],[q*50+30,1110],[q*50+46+b*10,1158],[q*50-44+b*10,1158]]);cel(P_,c.peau,{L:LU})}
 cel(p,c.rob,{L:LU,d:44,e:11,mot:()=>{motifB(c);
  if(ay){const v=PL_([[co-66,-10],[co+66,-10],[co*1.5+44,300,1],[co*1.5,352,1],[co*1.5-44,300,1]],6);C.fillStyle=mix(c.rob,'#2c0d3c',.55);C.fill(v);cont(v,13);cont(v,7,c.bord);for(let i=0;i<6;i++){C.fillStyle=c.bord;pos(co*(1+i*.08),98+i*38,1,Math.PI/4,()=>C.fillRect(-7,-7,14,14))}}
  for(const[a,d_]of ay?[[-90,-150],[80,130]]:[[-46,-66],[40,58]])li([[a+co,ay?520:420],[a*1.05+d_*.1+co,760],[d_,1120]],5,al(TR,.5))}});
 if(!ay){const q=[[-96+b*6,300],[b*16,322],[96+b*6,300]],r=PL_([[-100+b*6,284],[b*20,304],[100+b*6,284],[102+b*6,338],[b*20,360],[-102+b*6,338]]);cel(r,c.bord,{L:LU,d:18});li([[-70,312],[b*18,330],[70,312]],3.6,al(TR,.6))}
 // cou et encolure
 const nk=c.cou/2+4,hx_=s.hx,co2=co*1.1;{const e=PL_([[co-76,-4],[co+76,-4],[co+58,46],[co+4,66],[co-50,48]]);if(!ay){C.fillStyle=c.peau;C.fill(e);li([[co-78,0],[co-56,46],[co+2,68],[co+60,46],[co+78,0]],15);li([[co-78,0],[co-56,46],[co+2,68],[co+60,46],[co+78,0]],8,c.bord)}
  const n=ch([[hx_-nk+co*.5,-70],[hx_+nk+co*.5,-70],[co+nk+10,14],[co+nk*.4,34],[co-nk*.4,34],[co-nk-10,14]]);C.fillStyle=c.peau;C.fill(n);dans(n,()=>{C.fillStyle=c.om;C.fill(ch([[-200,-80],[200,-80],[200,-26],[hx_+s.f*26,-4],[-200,-30]]))});li([[hx_-nk+co*.5,-60],[co-nk-4,8],[co-nk-26,22]],6.5);li([[hx_+nk+co*.5,-60],[co+nk+4,8],[co+nk+26,22]],6.5);
  for(let r=0;r<(ay?3:1);r++)for(let i=0;i<=12;i++){const u=i/12*2-1,w=(ay?50:56)+r*9,X=co+u*w,Y=(ay?-2:6)+(1-u*u)*(38+r*26)+r*4,q=rond_([X,Y],ay?7.5:7);C.fillStyle=ay?'#ffc53d':i%3?'#ff5d4a':'#ffc53d';C.fill(q);cont(q,3.4)}}
 C.save();C.translate(hx_,s.hy-sg*9);C.translate(co*.5,-30);C.rotate(s.r);C.translate(0,-155);tete(c,s,t,LU);C.restore();
 if(o.devant)o.devant(s)}if(part!=='corps')if(AG&&devG)brasB(c,Sg,AG,t,LU,-1);if(part!=='corps')if(AD&&devD)brasB(c,Sd,AD,t,LU,1);if(o.dessus)o.dessus(s);C.restore()}
