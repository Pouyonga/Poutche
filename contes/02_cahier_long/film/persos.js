// Personnages du film. Repère : centre du visage (0,0), menton y=165, épaules y=290, taille y=640, pieds y=1650.
const WAXV=['#f0b24c','#a5432c','#e7dcc0'],FE={jw:1,cou:50,ep:222,vet:'afi',sourc:'#1d1012',cils:1,age:0};
const PA={peau:'#7a4630',ombre:'#4c2721',fond:'#331917',lum:'#a9683f',clair:'#d39160',levre:'#a4504a',levreO:'#77332f'};
const PB={peau:'#653826',ombre:'#40201b',fond:'#2a1413',lum:'#925836',clair:'#c07f52',levre:'#8c3436',levreO:'#642225'};
const PC={peau:'#583122',ombre:'#361b17',fond:'#241110',lum:'#81502f',clair:'#b17447',levre:'#7c4438',levreO:'#552a25'};
const PD={peau:'#6d4029',ombre:'#45241c',fond:'#2d1614',lum:'#9a5f39',clair:'#c68753',levre:'#9a3f4c',levreO:'#6e2733'};
const AY={...PB,jw:1.1,cou:60,ep:262,cils:.7,age:1,sourc:'#2b1a18',nez:30,sq:6.5,vet:'ayoko',coif:'foulard',bo:'anneau',gris:1,lun:1,col:{B:'#5b2350',m:['#d9973c','#f0cf8a','#c4566a'],pl:'#3a1638',A:'#c8862f',Ao:'#5f2c1a'}};
const HO={jw:1.14,cou:72,ep:288,homme:1,cils:0,age:.7,sourc:'#1c1213',vet:'kossi',coif:'court'};
const PERSOS={
 afi:{...PA,...FE,coif:'tresses',bo:'perle',col:{B:'#1f6a66',m:WAXV,bd:'#b8472f',ce:'#b8472f'}},
 enfant:{...PA,...FE,jw:1.1,coif:'aklui',enfant:1,sq:7.5,col:{B:'#a8743a',m:['#c99450','#8a5426','#d8b27a'],bd:'#7c4526',ce:'#7c4526',om:'#3d1d1c'}},
 jeune:{...PA,...FE,jw:1.05,coif:'aklui',bo:'perle',col:{B:'#b5622c',m:['#f3cf86','#5a1f1a','#f4e6c4'],bd:'#1f6a66',ce:'#1f6a66',om:'#3d1418'}},
 mere:{...PA,...FE,jw:1.04,coif:'foulard',bo:'perle',col:{B:'#8c3a30',m:['#f0c46a','#5a1a1e','#f3dfb4'],om:'#3a0f1c',bd:'#e0a84c',ce:'#e0a84c',A:'#1f6a66',Ao:'#0c2836'}},
 ayoko:AY,
 cliente:{...PD,...FE,jw:1.16,cou:60,ep:262,nez:28,vet:'ayoko',coif:'foulard',bo:'anneau',col:{B:'#1f5f86',m:['#f2e3bd','#e88a4a','#a9d3cf'],pl:'#163f5e',A:'#b23a4e',Ao:'#4c1226'}},
 voisine:{...PB,...FE,jw:1.05,cou:58,nez:27,vet:'ayoko',coif:'foulard',bo:'anneau',col:{B:'#9a4a22',m:['#f4cf86','#3a1a1c','#f4e6c4'],pl:'#5d2414',A:'#e0c9a0',Ao:'#7a4a34',sn:1}},
 kossi:{...PC,...HO,col:{B:'#b79a68',O:'#5d4534',c1:'#cdb07a',c2:'#a58758'}},
 deuil:{...PC,...HO,col:{B:'#4c4650',O:'#1d1826',c1:'#645c68',c2:'#3e3844'}},
 oncle2:{...PB,...HO,jw:1.22,gr:.2,col:{B:'#5a4a40',O:'#211818',c1:'#73604f',c2:'#4a3b34'}}};
const REPOS={tour:0,tete:0,oeil:1,cli:0,regard:0,bas:0,souci:0,colere:0,bouche:0,sourire:0};
let SB=0;const CACHE={};
function garde(cle,w,h,f){if(!CACHE[cle]){const k=document.createElement('canvas');k.width=w;k.height=h;const a=C;C=k.getContext('2d');f();C=a;CACHE[cle]=k}return CACHE[cle]}
function corpsCache(nom,c,sb){const z=1.7,k=garde('corps'+nom+(sb?1:0),820*z,820*z,()=>{C.scale(z,z);C.translate(410,-70);SB=sb;if(c.enfant)C.scale(.86,1);corpsP(nom,c,0);SB=0;C.clearRect(-600,797,1200,200)});C.drawImage(k,-410,70,820,820)}
const sy=(a)=>a.concat(a.slice().reverse().filter(q=>q[0]!==0).map(q=>[-q[0],q[1],q[2]]));
const E1='#2a1414';
const tr=(p,w,o={})=>encre(p,w*.78,o.c||E1,{tr:.18,a:.22,b:.22,...o});
// motif imprimé qui suit le corps : il tourne et rétrécit vers les côtés
function wax(dans,cx,dem,nom,c,k=46){C.save();C.clip(dans);for(let j=0;j<26;j++)for(let i=-9;i<10;i++){const u=(i+(j&1?.5:0))*k,y=150+j*k*.8+u*u*.00045,x=cx+u,f=Math.max(.35,1-.5*Math.pow(Math.abs(u)/dem,3));pos(x,y,[f,1],u*.0011+((i+j)&1?.5:-.5)*(nom==='palme'),()=>{
 if(nom==='palme'){C.fillStyle=c[0];C.beginPath();C.moveTo(0,-15);C.quadraticCurveTo(12,-3,0,15);C.quadraticCurveTo(-12,-3,0,-15);C.fill();C.strokeStyle=c[1];C.lineWidth=1.8;C.beginPath();C.moveTo(0,-10);C.lineTo(0,18);C.stroke();C.fillStyle=c[2];C.beginPath();C.arc(k/2,0,2.6,0,TAU);C.fill()}
 else{C.strokeStyle=c[0];C.lineWidth=2.6;C.beginPath();C.arc(0,0,14,0,TAU);C.stroke();C.fillStyle=c[1];for(let q=0;q<8;q++){const a=q*TAU/8;C.beginPath();C.arc(Math.cos(a)*9,Math.sin(a)*9,2.3,0,TAU);C.fill()}C.fillStyle=c[0];C.beginPath();C.arc(0,0,4,0,TAU);C.fill();C.fillStyle=c[2];C.beginPath();C.arc(k/2,0,2.4,0,TAU);C.fill()}})}C.restore()}
const pli=(d,l,w,a=.5,c='#1a0a18')=>{C.save();C.clip(d);C.globalAlpha=a;C.filter='blur(7px)';encre(l,w,c,{a:.3,b:.5});C.restore();C.save();C.globalAlpha=.75;tr(l,3.2,{a:.2,b:.6});C.restore()};
function personnage(nom,t,o){o={...REPOS,...o};const c=PERSOS[nom];if(o.pied)jambes(c,t,o);if(o.dos)return dosP(nom,c,t,o);const d=o.tour,H=c.homme,re=Math.sin(t*1.6)*2;
 const X=(x,k=1)=>x*(x*d>0?1-.2*Math.abs(d):1+.03*Math.abs(d))+d*30*k,V=a=>a.map(q=>[X(q[0]),q[1],q[2]]);
 C.save();C.translate(0,re);corpsCache(nom,c,o.sansbras);if(o.pied&&!o.sansbras&&c.vet!=='ayoko')for(const s of[-1,1])main(s*(c.homme?270:c.enfant?199:232),790,Math.PI/2,.8,c,'plat',-s);C.restore();
 C.save();C.translate(0,200);C.rotate(o.tete||0);C.translate(0,-200+re*.6+(c.homme?44:c.vet==='afi'?40:34));
 if(c.coif==='tresses'){ // chignon bas et cheveux derrière
  C.save();C.translate(-d*40,26);const ch1=P([[-d*96-62,-92],[-d*96-78,-130],[-d*96-60,-176],[-d*96-8,-196],[-d*96+44,-180],[-d*96+62,-134],[-d*96+40,-90]]);F(ch1,'#22141a');for(let i=0;i<5;i++)tr([[-d*96-66+i*13,-112-i*6],[-d*96-34+i*15,-160-i*4],[-d*96+22+i*8,-176+i*10]],2.6,{c:'#5a3a3c'});C.restore()}
 // oreilles
 for(const s of[-1,1]){if(s*d>.35)continue;const x=X(s*121,.2),q=P([[x-s*6,-28],[x+s*12,-38],[x+s*22,-20],[x+s*18,10],[x+s*8,36],[x-s*6,34]]);F(q,c.peau);M(q,P([[x-s*4,-20],[x+s*10,-24],[x+s*12,0],[x+s*2,26],[x-s*6,30]]),c.ombre,.9,4);tr([[x-s*4,-28],[x+s*12,-38],[x+s*22,-20],[x+s*18,10],[x+s*8,36],[x-s*3,38]],4);
  if(c.bo){if(c.bo==='perle'){C.fillStyle='#e0aa48';C.beginPath();C.arc(x+s*7,44,6.5,0,TAU);C.fill();const g=Math.sin(t*2)*1.2;F(P([[x+s*7+g,50],[x+s*7+9+g,68],[x+s*7+g,84],[x+s*7-9+g,68]]),'#d98a3a');tr([[x+s*7+g,50],[x+s*7+9+g,68],[x+s*7+g,84],[x+s*7-9+g,68]],2,{ferme:true})}else{C.strokeStyle='#dba544';C.lineWidth=6;C.beginPath();C.ellipse(x+s*7,62,13,20,0,0,TAU);C.stroke();C.strokeStyle='#7a4a1c';C.lineWidth=1.5;C.beginPath();C.ellipse(x+s*7,62,16,23,0,0,TAU);C.stroke()}}}
 // visage
 const j=c.jw,cont=V(sy([[0,-180],[62,-172],[106,-128],[123,-66],[121,-6],[113*lerp(1,j,.4),46],[95*j,92],[63*j,134+(H?6:0)],[29*j,159+(H?5:0)],[0,166+(H?5:0)]])),vis=P(cont,14);
 F(vis,c.peau);const mv=(a,col,al_=1,fl=10)=>M(vis,P(V(a)),col,al_,fl);
 // modelé : lumière chaude à gauche, ombre fraîche à droite
 mv([[60,-190],[150,-190],[150,120],[40,180],[62,130],[90,60],[88,-20],[84,-100]],c.ombre,.85,24);
 mv([[-140,60],[-112,50],[-88,98],[-50,140],[0,158],[40,150],[20,180],[-80,180]],c.ombre,.5,16);
 mv([[-70,-150],[0,-160],[40,-120],[30,-70],[-40,-62],[-84,-90]],c.lum,.75,20);
 mv([[-104,24],[-70,16],[-44,34],[-56,62],[-92,62]],c.lum,.95,14);mv([[52,26],[78,22],[88,38],[74,58],[50,50]],c.lum,.5,12);
 if(!H)mv([[-98,34],[-66,30],[-52,48],[-78,66]],'#b4523f',.30,12);
 mv([[-18,138],[14,136],[20,152],[-16,154]],c.lum,.6,7);
 // orbites, nez
 for(const s of[-1,1])mv([[s*20,-24],[s*50,-36],[s*88,-22],[s*88,6],[s*54,14],[s*22,8]],c.ombre,.55,9);
 mv([[14,-30],[20,0],[22,34],[34,56],[26,68],[12,58],[9,10]],c.ombre,.75,7);mv([[-8,-24],[5,-24],[7,30],[10,48],[-10,48],[-7,10]],c.lum,.85,6);
 mv([[-9,38],[5,37],[7,49],[-8,50]],c.clair,.75,5);mv([[-30,64],[0,70],[32,64],[20,80],[-18,80]],c.fond,.5,6);
 const nw=H?33:(c.nez||25);tr(V([[-nw+3,42],[-nw-2,55],[-nw+5,64],[-nw+13,62]]),3.6);tr(V([[nw-3,42],[nw+2,55],[nw-5,64],[nw-13,62]]),3.6);tr(V([[-9,66],[0,70],[9,66]]),3);
 C.fillStyle=c.fond;for(const s of[-1,1])C.fill(P(V([[s*9,62],[s*15,57],[s*21,60],[s*15,64]])));
 if(c.age){C.save();C.globalAlpha=.55*c.age;tr(V([[-32,54],[-48,76],[-52,98]]),3);tr(V([[32,54],[48,76],[52,98]]),3);for(const s of[-1,1])tr(V([[s*34,22],[s*54,28],[s*74,20]]),2.4);if(c.homme)tr(V([[-44,-96],[0,-102],[44,-96]]),2.4);C.restore()}
 // yeux
 for(const s of[-1,1]){const ex=X(s*53,1.12),ey=-4,f=(s*d>0?1-.17*Math.abs(d):1),l=(H?27:31)*f,h=Math.max(1.2,(H?10.5:15)*o.oeil*(1-o.cli)*(c.age?.9:1)),q=x=>ex+s*x,hT=h*(1-.66*cl(o.bas)); // x>0 : vers la tempe
  const hh=[[q(-l),ey+5,1],[q(-l*.55),ey-hT*.72+4*o.bas],[q(0),ey-hT+5*o.bas],[q(l*.55),ey-hT*.82+4*o.bas],[q(l),ey-2,1]],bb=[[q(l),ey-2,1],[q(l*.5),ey+h*.55],[q(-l*.1),ey+h*.72],[q(-l*.6),ey+h*.52],[q(-l),ey+5,1]],oe=ch(lisse(hh,false).concat(lisse(bb,false)));
  if(o.bas>.15){const pa=P([[q(-l),ey+4,1],[q(-l*.55),ey-h*.8],[q(0),ey-h*1.05],[q(l*.55),ey-h*.9],[q(l),ey-2,1],[q(0),ey+6]]);C.globalAlpha=cl(o.bas*1.4);C.fillStyle=mix(c.peau,c.ombre,.25);C.fill(pa);M(pa,P([[q(-l*.6),ey-h],[q(l*.6),ey-h],[q(l*.4),ey-h*.5],[q(-l*.4),ey-h*.5]]),c.lum,.6,4);C.globalAlpha=1}C.fillStyle='#ecdcc6';C.fill(oe);C.save();C.clip(oe);const ix=ex+o.regard*l*.42,iy=ey-h*.1+o.bas*h*.62,r=H?11.5:14.5;C.fillStyle='#1c0d0b';C.beginPath();C.arc(ix,iy,r,0,TAU);C.fill();const g=C.createRadialGradient(ix,iy+r*.35,1,ix,iy,r);g.addColorStop(0,'#8a4c26');g.addColorStop(1,'#2e1510');C.fillStyle=g;C.beginPath();C.arc(ix,iy,r*.88,0,TAU);C.fill();C.fillStyle='#0e0607';C.beginPath();C.arc(ix,iy,r*.46,0,TAU);C.fill();C.fillStyle='rgba(50,20,20,.42)';C.fillRect(ex-l-4,ey-h-3,l*2+8,h*.62);C.fillStyle='#fff6e6';C.beginPath();C.arc(ix-r*.34,iy-r*.32,r*.25,0,TAU);C.fill();C.globalAlpha=.5;C.beginPath();C.arc(ix+r*.3,iy+r*.4,r*.13,0,TAU);C.fill();C.restore();
  encre([[q(-l-1),ey+6],[q(-l*.55),ey-hT*.76+4*o.bas],[q(0),ey-hT-1+5*o.bas],[q(l*.55),ey-hT*.86+4*o.bas],[q(l+(c.cils?6:1)),ey-4-(c.cils?3:0)]],c.cils?7:5,'#150a0b',{a:.35,b:.12});
  if(c.cils>.9)for(const[u,w]of[[.55,9],[.8,11],[1,12]])encre([[q(l*u),ey-hT*(1.02-u*.72)+4*o.bas],[q(l*u+w*.6),ey-hT*(1.02-u*.72)-w*.35+5*o.bas],[q(l*u+w),ey-hT*(1.02-u*.72)-w*.9+(w*1.2)*o.bas]],3,'#150a0b',{a:.01,b:.8});
  C.globalAlpha=.6;tr([[q(-l*.6),ey-h-5],[q(0),ey-h-9],[q(l*.75),ey-h-4]],2.6,{c:c.fond});tr([[q(-l*.5),ey+h*.62+2],[q(0),ey+h*.8+2],[q(l*.6),ey+h*.58+1]],2,{c:c.fond});C.globalAlpha=1;
  // sourcil
  const so=o.souci,co=o.colere,y0=-37-(H?0:2);encre(V([[s*(20-co*3),y0+4-so*11+co*9],[s*42,y0-6-so*3+co*3],[s*66,y0-9+so*1-co*3],[s*90,y0+2+so*5-co*1]]),H?12:c.sq||8.5,c.sourc,{a:.18,b:.7});}
 if(o.souci>.5||o.colere>.5){C.globalAlpha=.5;tr(V([[-7,-46],[-5,-32]]),2.4);tr(V([[8,-46],[6,-32]]),2.4);C.globalAlpha=1}
 if(o.suie){for(const[x,y,a,b,z]of[[-70,40,34,16,-.5],[60,-90,40,18,.3],[30,122,30,12,.2],[-40,-110,26,12,.1]]){C.save();C.clip(vis);C.globalAlpha=.36*o.suie;C.filter='blur(10px)';C.fillStyle='#1a0e10';C.beginPath();C.ellipse(X(x),y,a,b,z,0,TAU);C.fill();C.restore()}}
 if(o.larme)for(const s of[-1,1]){const x=X(s*50,1.1),k=cl(o.larme*(s<0?1:1.25)-(s<0?0:.25)),l=[[x,14],[x+s*5,40],[x+s*7,66],[x+s*4,92],[x,118]],m=lisse(l,false,8).slice(0,Math.max(2,Math.round(33*k)));if(k<=.03)continue;C.save();C.clip(vis);C.globalAlpha=.26;encre(m.filter((q,i)=>i%3==0||i==m.length-1).map(q=>q),5,'#ffe2bd',{a:.1,b:.1});const e=m[m.length-1];C.globalAlpha=.62;C.fillStyle='#ffeccc';C.beginPath();C.ellipse(e[0],e[1],3.8,5.6,0,0,TAU);C.fill();C.restore();C.fillStyle='rgba(255,240,215,.38)';C.beginPath();C.ellipse(x,10,9,2,0,0,TAU);C.fill()}
 // bouche
 {const b=o.bouche,so=o.sourire,my=104,m=(H?43:38)*(1+so*.08),cy=my-so*9,ga=V([[-m,cy,1],[-22,my-11],[-8,my-17],[0,my-13],[8,my-17],[22,my-11],[m,cy+(o.biais||0),1]]),mi=V([[-m,cy,1],[-18,my+1],[0,my-1],[18,my+1],[m,cy+(o.biais||0),1]]),mb=V([[-m,cy,1],[-20,my+2+b*17],[0,my+2+b*21],[20,my+2+b*17],[m,cy+(o.biais||0),1]]),ba=V([[-m,cy,1],[-26,my+15+b*19],[0,my+23+b*23],[26,my+15+b*19],[m,cy+(o.biais||0),1]]);
  const R=(a,z)=>ch(lisse(a,false).concat(lisse(z,false).reverse()));C.fillStyle='#260c10';const tb=R(mi,mb);C.fill(tb);if(b>.12){C.save();C.clip(tb);C.fillStyle='#eadac4';C.fillRect(X(-26),my-5,52,8+b*3);C.fillStyle='#8c3a3a';C.beginPath();C.ellipse(X(0),my+6+b*24,20,8,0,0,TAU);C.fill();C.restore()}
  const su=R(ga,mi),inf=R(mb,ba);C.fillStyle=c.levreO;C.fill(su);M(su,P(V([[-40,my-20],[0,my-20],[0,my-8],[-36,my-4]])),c.levre,.7,4);C.fillStyle=c.levre;C.fill(inf);M(inf,P(V([[-20,my+6+b*21],[6,my+7+b*22],[8,my+13+b*23],[-16,my+12+b*22]])),mix(c.levre,'#e0936f',.45),.45,5);M(inf,P(V([[10,my],[50,my-4],[40,my+30+b*20],[8,my+30+b*20]])),c.levreO,.6,6);
  encre(V([[-m-4,cy-1],[-18,my+1],[0,my-1],[18,my+1],[m+4,cy-1+(o.biais||0)]]),3.8,'#260c10',{a:.15,b:.15});C.globalAlpha=.55;tr(V([[-16,my+27+b*23],[0,my+30+b*24],[16,my+27+b*23]]),3,{c:c.fond});C.globalAlpha=1;
  if(H){const mo=P(V([[-44,my-10],[-26,my-25],[-5,my-29],[0,my-26],[5,my-29],[26,my-25],[44,my-10],[24,my-15],[0,my-17],[-24,my-15]]));F(mo,'#2a1c1c');C.save();C.clip(mo);C.globalAlpha=.5;for(let i=0;i<26;i++){const x=-42+i*3.3,y=my-26+hash(i)*12;tr([[X(x),y],[X(x*1.08),y+7]],1.6,{c:i%3?'#150c0d':'#57484a'})}C.restore()}}
 if(o.lueur){M(vis,P(V(o.lueur[1]<0?[[-140,-190],[-60,-190],[-76,-60],[-62,40],[-70,120],[-30,175],[-140,180]]:[[140,-190],[60,-190],[76,-60],[62,40],[70,120],[30,175],[140,180]])),o.lueur[0],o.lueur[2]??.5,20)}
 tr(cont.slice(3,cont.length-2),5,{a:.06,b:.06});
 coiffe(nom,c,t,d,X,V,vis);C.restore();if(o.devant){C.save();C.translate(0,re);o.devant(c,t);C.restore()}}
function corpsP(nom,c,t){const H=c.homme,k=c.cou,e=c.ep;
 const cou=P(sy([[0,80],[k-2,90],[k-4,170],[k+4,214],[k+44,246],[130,290],[0,390]]));F(cou,c.peau);M(cou,P([[-k-10,90],[k+10,90],[k+60,300],[10,300],[14,222],[-34,196],[-k-10,160]]),c.ombre,1,14);M(cou,P([[-k,120],[k+10,120],[k+6,186],[0,204],[-k,172]]),c.fond,.55,12);M(cou,P([[-120,262],[-40,258],[-20,290],[-100,320]]),c.lum,.5,12);
 tr([[-k+2,120],[-k+4,170],[-k-4,214],[-k-44,246]],4.5);tr([[k-2,120],[k-4,170],[k+4,214],[k+44,246]],4.5);C.globalAlpha=.6;tr([[-70,284],[-34,290],[-14,304]],3);tr([[70,284],[34,290],[14,304]],3);C.globalAlpha=1;
 if(c.vet==='afi'){ // haut wax ajusté, encolure coeur, manches courtes, pagne noué
  if(!SB)for(const s of[-1,1]){const b=[[s*200,420],[s*268,420],[s*280,520],[s*272,620],[s*262,800],[s*196,800],[s*204,620]],a=P(b);F(a,c.peau);M(a,P(s>0?[[232,400],[290,400],[290,820],[226,820]]:[[-222,400],[-190,400],[-190,820],[-226,820]]),c.ombre,.85,12);if(s<0)M(a,P([[-262,440],[-240,440],[-238,700],[-258,700]]),c.lum,.8,9);tr([[s*268,430],[s*280,520],[s*272,620],[s*262,800]],4.5);tr([[s*204,440],[s*204,620],[s*196,800]],4)}
  const tor=P([[-104,262],[-96,300],[-60,338],[-24,350],[0,338],[24,350],[60,338],[96,300],[104,262],[160,280],[196,320],[192,430],[172,560],[176,640],[214,800,1],[-214,800,1],[-176,640],[-172,560],[-192,430],[-196,320],[-160,280]],12),B=c.col.B;F(tor,B);wax(tor,0,205,'palme',c.col.m);
  M(tor,P([[90,250],[240,250],[240,820],[90,820],[130,600],[120,440]]),(c.col.om||'#0c2836'),.72,26);M(tor,P([[-190,300],[-130,290],[-110,420],[-130,560],[-180,560]]),'#f2c070',.20,18);M(tor,P([[-110,440],[-60,474],[0,452],[60,474],[120,440],[100,520],[0,510],[-100,520]]),(c.col.om||'#0c2836'),.5,14);
  for(const s of[-1,1]){pli(tor,[[s*186,420],[s*130,470],[s*80,478]],9);pli(tor,[[s*168,560],[s*110,590],[s*40,596]],10);pli(tor,[[s*120,270],[s*112,360],[s*128,440]],7,.35);tr([[s*192,430],[s*172,560],[s*176,640],[s*214,800]],4.5);
   const m=P([[s*126,268],[s*172,278],[s*226,304],[s*262,350],[s*280,432],[s*240,452],[s*194,446],[s*186,370]],12);F(m,B);wax(m,s*150,210,'palme',c.col.m);M(m,P(s>0?[[190,290],[300,290],[300,470],[200,470],[224,380]]:[[-200,330],[-170,330],[-170,470],[-214,470]]),(c.col.om||'#0c2836'),.65,14);if(s<0)M(m,P([[-240,310],[-200,300],[-210,360],[-256,420]]),'#f2c070',.25,12);
   tr([[s*126,268],[s*172,278],[s*226,304],[s*262,350],[s*280,432]],5);tr([[s*280,432],[s*240,452],[s*194,446]],5);tr([[s*277,420],[s*240,440],[s*194,434]],2.2,{c:'#f0b24c'});tr([[s*194,446],[s*186,370],[s*150,300]],3.4);pli(m,[[s*246,330],[s*230,380],[s*236,436]],7,.4)}
  const en=[[-104,262],[-96,300],[-60,338],[-24,350],[0,338],[24,350],[60,338],[96,300],[104,262]];encre(en,13,c.col.bd,{a:.02,b:.02});encre(en,3,'#f0c46a',{a:.02,b:.02});tr(en.map(q=>[q[0]*1.07,q[1]+7]),3);
  const ce=P([[-176,622],[0,640],[176,622],[180,672],[0,694],[-180,672]]);F(ce,c.col.ce);M(ce,P([[60,600],[200,600],[200,700],[60,700]]),'#3a1018',.6,16);tr([[-176,622],[0,640],[176,622]],4);tr([[-180,672],[0,694],[180,672]],4);tr([[-160,648],[0,664],[160,648]],2.4,{c:'#7a2a1e'});
  if(c.bo){const l=lisse([[-64,236],[-40,276],[0,292],[40,276],[64,236]],false,10);for(let i=0;i<25;i++){const q=l[Math.round(i/24*(l.length-1))];C.fillStyle=i%4?'#b8472f':'#f0c46a';C.beginPath();C.arc(q[0],q[1],4.6,0,TAU);C.fill();C.fillStyle='rgba(255,240,210,.7)';C.beginPath();C.arc(q[0]-1.4,q[1]-1.6,1.3,0,TAU);C.fill()}}}
 if(c.vet==='ayoko'){ // grand boubou, plastron brodé
  const bo=P([[-92,250],[-140,266],[-230,300],[-300,372],[-350,520],[-380,800,1],[380,800,1],[350,520],[300,372],[230,300],[140,266],[92,250],[70,300],[0,330],[-70,300]],12),B=c.col.B;F(bo,B);wax(bo,0,330,'roue',c.col.m,62);M(bo,P([[100,240],[400,300],[400,820],[150,820],[190,560]]),'#1c0c2a',.72,34);M(bo,P([[-300,380],[-210,310],[-170,340],[-230,520],[-330,700]]),'#f0b070',.22,24);
  for(const[l,w]of[[[[-216,310],[-236,480],[-220,800]],16],[[[-290,400],[-300,560],[-310,800]],12],[[[216,310],[240,480],[222,800]],16],[[[290,400],[304,560],[306,800]],14],[[[-150,520],[-166,660],[-150,800]],10],[[[150,520],[170,660],[150,800]],10]])pli(bo,l,w,.6);
  const pl=P([[-92,250],[-104,290],[-84,420],[-50,520],[0,560],[50,520],[84,420],[104,290],[92,250],[64,300],[0,326],[-64,300]],12);F(pl,c.col.pl);C.save();C.clip(pl);for(let q=0;q<5;q++)encre([[-104+q*15,290],[-84+q*13,420],[-50+q*8,520-q*12],[0,560-q*24],[50-q*8,520-q*12],[84-q*13,420],[104-q*15,290]],q%2?2.6:5,q%2?'#f3d490':'#d9973c',{a:.01,b:.01});for(let y=356;y<480;y+=30){C.fillStyle='#f3d490';C.beginPath();C.moveTo(0,y-10);C.lineTo(8,y);C.lineTo(0,y+10);C.lineTo(-8,y);C.fill()}C.restore();M(pl,P([[30,240],[120,240],[120,580],[20,580]]),'#1c0c2a',.55,16);
  tr([[-104,290],[-84,420],[-50,520],[0,560],[50,520],[84,420],[104,290]],4);const en=[[-92,250],[-64,300],[0,326],[64,300],[92,250]];encre(en,11,'#d9973c',{a:.02,b:.02});tr(en.map(q=>[q[0]*1.06,q[1]+8]),3);tr(en.map(q=>[q[0]*.95,q[1]-6]),2.6);
  tr([[-92,250],[-140,266],[-230,300],[-300,372],[-350,520],[-380,800]],5.5);tr([[92,250],[140,266],[230,300],[300,372],[350,520],[380,800]],5.5);
  for(const[y,r]of[[262,7],[282,8.5]]){const l=lisse([[-72,y-34],[-40,y],[0,y+12],[40,y],[72,y-34]],false,10);for(let i=0;i<17;i++){const q=l[Math.round(i/16*(l.length-1))];C.fillStyle='#8a5418';C.beginPath();C.arc(q[0]+1,q[1]+1.5,r,0,TAU);C.fill();C.fillStyle='#e3ac48';C.beginPath();C.arc(q[0],q[1],r-1,0,TAU);C.fill();C.fillStyle='#fff0c0';C.beginPath();C.arc(q[0]-2,q[1]-2.5,1.9,0,TAU);C.fill()}}}
 if(c.vet==='kossi'){ // veste saharienne des années 70
  const B=c.col.B,O=c.col.O,v=P([[-80,236],[-150,262],[-240,288],[-296,344],[-316,470],[-322,800,1],[322,800,1],[316,470],[296,344],[240,288],[150,262],[80,236],[44,330],[0,420],[-44,330]],12);F(v,B);M(v,P([[80,230],[340,280],[340,820],[90,820],[150,560],[120,400]]),O,.75,30);M(v,P([[-290,370],[-200,300],[-120,300],[-180,420],[-280,560]]),c.col.c1,.5,24);
  for(const s of[-1,1]){tr([[s*238,420],[s*226,560],[s*236,800]],4.5);pli(v,[[s*236,440],[s*196,480],[s*160,484]],10,.35,O);pli(v,[[s*290,470],[s*268,560],[s*276,700]],10,.35,O);const x=s*130,po=ch([[x-52,452],[x+52,452],[x+52,566],[x-52,566]]);M(v,po,O,.12);tr([[x-52,452,1],[x+52,452,1],[x+52,566,1],[x-52,566,1]],3.4,{ferme:true});tr([[x-54,452,1],[x-54,482,1],[x,500,1],[x+54,482,1],[x+54,452,1]],3.6);C.fillStyle='#6b4a2c';C.beginPath();C.arc(x,484,5,0,TAU);C.fill();for(const y of[466])tr([[x-46,y+13],[x,y+27],[x+46,y+13]],1.4,{c:c.col.O});
   tr([[s*170,272],[s*262,306]],3.4);tr([[s*158,290],[s*246,330]],3);C.fillStyle='#6b4a2c';C.beginPath();C.arc(s*172,284,4.5,0,TAU);C.fill()}
  tr([[0,420],[4,600],[0,800]],4);for(const y of[460,540,620]){C.fillStyle='#4f351f';C.beginPath();C.arc(13,y,8,0,TAU);C.fill();C.fillStyle='#b98a50';C.beginPath();C.arc(11,y-2,3,0,TAU);C.fill()}
  for(const s of[-1,1]){const r=P([[s*78,206],[s*112,250],[s*150,300],[s*92,352],[s*40,412],[s*0,424],[s*30,336],[s*58,270]],8);C.save();C.translate(3,8);C.globalAlpha=.35;C.fillStyle=O;C.fill(r);C.restore();F(r,s<0?c.col.c1:c.col.c2);M(r,P([[s*58,230],[s*80,260],[s*40,340],[s*0,430],[s*20,320]]),O,.45,9);tr([[s*78,206],[s*112,250],[s*150,300],[s*92,352],[s*40,412],[0,424]],4.5);tr([[s*78,206],[s*58,270],[s*30,336],[0,424]],4.5);tr([[s*104,256],[s*134,300],[s*86,342],[s*40,396]],1.6,{c:c.col.O})}
  tr([[-150,262],[-240,288],[-296,344],[-316,470],[-322,800]],5.5);tr([[150,262],[240,288],[296,344],[316,470],[322,800]],5.5)}}
function coiffe(nom,c,t,d,X,V,vis){
 if(c.coif==='aklui')aklui(c,d,X,V);
 if(c.coif==='tresses'){ // tresses plaquées
  const h=V([[-128,2],[-134,-60],[-122,-130],[-78,-186],[0,-206],[78,-186],[122,-130],[134,-60],[128,2],[114,-34],[102,-88],[70,-122],[30,-134],[0,-136],[-30,-134],[-70,-122],[-102,-88],[-114,-34]]),p=P(h,12);F(p,'#22141a');C.save();C.clip(p);
  for(let i=-6;i<=6;i++){const a=i/6,x0=a*104,y0=-134+Math.abs(a)**2.2*92,l=lisse(V([[x0,y0],[a*116-d*10,-164+Math.abs(a)**2*70],[a*92-d*50,-206+Math.abs(a)*44]]),false,14);for(let q=0;q<l.length-1;q+=3){const u=l[q],w=l[Math.min(l.length-1,q+3)];C.save();C.translate((u[0]+w[0])/2,(u[1]+w[1])/2);C.rotate(Math.atan2(w[1]-u[1],w[0]-u[0]));C.fillStyle=i<0?'#4a3034':'#34212a';C.beginPath();C.ellipse(0,0,7,6.2,0,0,TAU);C.fill();C.strokeStyle='#160c12';C.lineWidth=1.8;C.stroke();if(i<2){C.strokeStyle='rgba(225,160,110,.45)';C.lineWidth=1.6;C.beginPath();C.arc(0,0,3.6,3.6,5.2);C.stroke()}C.restore()}}C.restore();
  tr(h.slice(0,9),5,{a:.05,b:.05});C.save();C.globalAlpha=.6;C.filter='blur(3px)';encre(h.slice(8),6,'#22141a');C.restore()}
 if(c.coif==='foulard'){ // tempes grises + foulard haut en plis + lunettes
  for(const s of[-1,1]){if(!c.gris)break;const q=P(V([[s*126,0],[s*130,-50],[s*112,-84],[s*100,-60],[s*112,-26]]));F(q,'#5c4d4c');for(let i=0;i<5;i++)tr(V([[s*(104+i*5),-74],[s*(112+i*4),-40],[s*(118+i*2),-6]]),1.8,{c:'#a89890'})}
  const A=c.col.A,O=c.col.Ao,fl=V([[-134,-52],[-142,-120],[-150,-200],[-118,-282],[-40,-322],[56,-316],[128,-276],[156,-196],[142,-116],[134,-52],[96,-92],[40,-112],[-24,-112],[-88,-94]]),f=P(fl,14);F(f,A);M(f,P(V([[50,-340],[180,-320],[180,-40],[96,-70],[90,-180]])),O,.8,26);M(f,P(V([[-120,-280],[-50,-310],[-30,-240],[-100,-170],[-136,-180]])),'#f4cd7c',.55,18);
  const fp=[[[-136,-64],[-60,-116],[40,-136],[136,-128]],[[-142,-110],[-70,-164],[40,-178],[148,-160]],[[-148,-164],[-70,-216],[40,-226],[154,-204]],[[-142,-226],[-60,-268],[50,-270],[140,-250]]];for(const l of fp){C.save();C.clip(f);C.globalAlpha=.5;C.filter='blur(6px)';encre(V(l.map(q=>[q[0],q[1]+9])),15,O);C.restore();tr(V(l),4)}
  C.save();C.clip(f);for(const l of fp){const q=lisse(V(l.map(z=>[z[0],z[1]-20])),false,8);q.forEach((z,i)=>{if(i%4==2){C.fillStyle=i%8==2?'#7a2440':'#fbe3a8';C.beginPath();C.ellipse(z[0],z[1],6,3.6,-.2,0,TAU);C.fill()}})}C.restore();
  const n=V([[30,-300],[10,-356],[52,-392],[112,-380],[132,-340],[176,-350],[196,-306],[166,-266],[110,-258],[60,-270]]),nn=P(n,12);tr(fl,5.5,{ferme:true});if(!c.col.sn){F(nn,A);M(nn,P(V([[90,-300],[200,-340],[210,-250],[80,-250]])),O,.7,16);tr(n,5,{ferme:true});tr(V([[70,-284],[66,-330],[84,-364]]),3.6);tr(V([[90,-280],[130,-304],[170,-306]]),3.6);tr(V([[56,-292],[40,-330],[44,-360]]),3)}
  C.save();C.globalAlpha=.55;C.filter='blur(6px)';C.clip(vis);encre(V([[-130,-44],[-88,-82],[-24,-100],[40,-100],[96,-80],[130,-44]]),16,c.fond);C.restore();
  if(c.lun){
  for(const s of[-1,1]){const gx=X(s*53,1.15),w=s*d>0?36:41;C.fillStyle='rgba(255,235,200,.10)';C.beginPath();C.ellipse(gx,10,w,30,0,0,TAU);C.fill();C.strokeStyle='#6d431a';C.lineWidth=6;C.stroke();C.strokeStyle='#e0ab4c';C.lineWidth=3;C.stroke();C.strokeStyle='rgba(255,246,225,.55)';C.lineWidth=3;C.beginPath();C.arc(gx,10,26,3.5,4.2);C.stroke();encre([[gx+s*w,2],[X(s*124,.3),-10]],4.5,'#a8742c')}encre([[X(-13,1.25),8],[X(0,1.25),2],[X(13,1.25),8]],4.5,'#a8742c')}}
 if(c.coif==='court'){ // cheveux courts grisonnants, front dégagé
  const h=V([[-127,-4],[-136,-60],[-122,-134],[-76,-184],[0,-198],[76,-184],[122,-134],[136,-60],[127,-4],[116,-40],[108,-84],[86,-112],[74,-140],[40,-146],[0,-138],[-40,-146],[-74,-140],[-86,-112],[-108,-84],[-116,-40]]),p=P(h,10);F(p,'#2c2021');C.save();C.clip(p);for(let i=0;i<1500;i++){const x=(hash(i)-.5)*290+d*20,y=-205+hash(i+.5)*210,g=Math.abs(x-d*20)>96?.75:.25;C.fillStyle=hash(i+.3)<g*(c.gr??1)?'#8d7f7a':'#171012';C.globalAlpha=.75;C.beginPath();C.arc(x,y,2.1,0,TAU);C.fill()}C.restore();tr(h.slice(0,9),5,{a:.05,b:.05})}}
