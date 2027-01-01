// LA scène d'essai, la même pour tous les styles : Afi, de trois quarts, face à l'étal qui brûle avec le cahier.
const VIS=[[352,330],[346,400],[350,470],[364,532],[400,592],[450,638],[510,672],[560,686],[600,676],[628,638],[646,588],[665,530],[676,488],[668,456],[660,424],[670,384],[668,338],[640,270],[520,230],[400,250]];
const COU=[[388,540],[394,640],[384,740],[300,800],[330,900],[640,900],[690,810],[598,768],[570,700],[556,640]];
const HAUT=[[-60,1180,1],[-10,960],[90,870],[230,815],[340,770],[372,800],[450,858],[540,852],[606,790],[640,780],[740,828],[830,880],[900,990],[930,1180,1]];
const FOUL=[[344,420],[318,380],[300,300],[296,200],[330,100],[410,20],[520,-14],[620,10],[690,90],[712,190],[700,280],[680,345],[600,292],[500,290],[410,330],[366,378]];
const NOEUD=[[330,150],[270,70],[190,20],[120,40],[130,110],[190,170],[120,190],[80,250],[120,300],[210,280],[300,230]];
const OREI=[[352,440],[330,418],[306,430],[302,474],[318,520],[338,546],[356,536]];
function tete(t,o){const c=S,vis=P(VIS),cou=P(COU),haut=P(HAUT,16),foul=P(FOUL,14),noeud=P(NOEUD);
 // cou, buste
 F(cou,c.peau);M(cou,P([[340,520],[470,690],[590,716],[610,760],[500,800],[420,900],[250,900]]),c.peauO,1,16);M(cou,P([[560,730],[600,760],[650,800],[640,860],[580,800]]),c.peauL,.7,12);
 if(c.trait){T_([[390,590],[394,660],[384,735],[318,786]],8);T_([[573,690],[598,766],[668,800]],8);T_([[430,760],[470,800],[500,852]],5)}
 if(!c.corps){F(haut,c.robe);tissu(haut,'losange',c.robeM,c.robeM2,1.12);M(haut,P([[-80,1200],[-20,940],[120,860],[330,770],[360,830],[300,960],[330,1200]]),c.robeO,c.ombreA,30);M(haut,P([[690,800],[930,870],[990,1200],[860,1200],[850,990],[760,880]]),c.feuL,c.lumA,18);}
 const col=[[338,772],[372,806],[450,864],[540,858],[608,794],[640,782]];C.lineCap='round';if(!c.papier){encre(col,17,c.bijou,{a:.02,b:.02})}else F(ch(lisse(col,false).concat(lisse(col.map(p=>[p[0],p[1]+26]).reverse(),false))),c.bijou,{sb:8});
 for(let i=0;i<15;i++){const l=lisse([[380,716],[420,776],[486,806],[552,790],[596,738]],false,12),q=l[Math.round((i+.5)/15*(l.length-1))],b=new Path2D();b.arc(q[0],q[1],9.5,0,TAU);F(b,i%3?c.bijou:c.bijou2,{sb:5,sx:-2,sy:3,tr:1});if(c.trait)T_([0,1,2,3,4,5,6,7].map(k=>[q[0]+9.5*Math.cos(k*TAU/8),q[1]+9.5*Math.sin(k*TAU/8)]),3,{ferme:true})}
 if(!c.corps){T_([[-10,960],[90,870],[230,815],[340,770]],11);T_([[640,780],[740,828],[830,880],[900,990],[930,1180]],10);T_([[196,1180],[190,1060],[214,960]],7);T_([[720,1180],[726,1060],[704,970]],6);}
 // noeud du foulard (derrière)
 pos(300,200,1,.03*br(t*1.5),()=>{C.translate(-300,-200);F(noeud,c.foul);tissu(noeud,'feuille',c.foulM,c.foulM2,1);M(noeud,P([[120,190],[200,170],[330,150],[300,260],[200,300],[70,310]]),c.foulO,c.ombreA,14);T_(NOEUD,9,{ferme:true});T_([[300,170],[240,120],[180,90]],6);T_([[290,210],[220,220],[150,240]],6)});
 // oreille
 const ore=P(OREI);F(ore,c.peauO);M(ore,P([[340,440],[318,450],[318,490],[336,520]]),c.peauOO,.7,4);T_(OREI,7,{ferme:true});
 const bo=new Path2D();bo.arc(322,584,30,0,TAU);C.strokeStyle=c.bijou;C.lineWidth=10;C.save();if(c.papier){C.shadowColor='rgba(0,0,0,.5)';C.shadowBlur=8;C.shadowOffsetY=5}C.stroke(bo);C.restore();
 // visage
 F(vis,c.peau);
 M(vis,P([[330,300],[430,300],[428,400],[404,470],[420,560],[480,640],[570,716],[440,720],[330,600]]),c.peauO,1,26);            // côté dans l'ombre
 M(vis,P([[330,420],[372,440],[382,540],[430,620],[520,690],[420,700],[330,600]]),c.peauOO,.75,22);
 M(vis,P([[560,300],[650,290],[690,400],[668,420],[628,392],[560,388],[540,340]]),c.peauL,.85,20);                               // front
 M(vis,P([[628,470],[690,470],[680,540],[655,610],[640,560],[618,520]]),c.peauL,1,14);M(vis,P([[428,520],[480,500],[520,520],[500,560],[450,566]]),c.peauL,c.joue??.55,20); // pommettes
 M(vis,P([[560,654],[606,650],[630,660],[604,690],[566,690]]),c.peauL,.8,12);
 const coul=c.feuL;M(vis,P([[668,330],[720,330],[720,700],[600,720],[628,668],[650,600],[668,540],[676,496],[660,440],[662,400]]),coul,c.rim??.9,7);  // liseré du feu
 // orbites
 const ou=o.oeil,re=o.regard,ba=o.cli;
 M(vis,P([[418,420],[470,394],[534,404],[548,440],[520,470],[450,468]]),c.peauO,.8,12);M(vis,P([[584,414],[626,394],[664,414],[660,452],[606,458]]),c.peauO,.7,9);
 // nez
 M(vis,P([[556,420],[576,412],[572,460],[560,500],[543,524],[552,540],[532,541],[522,522],[540,490]]),c.peauO,.8,9);M(vis,P([[584,410],[598,420],[605,470],[612,500],[603,514],[591,504],[588,460]]),c.peauL,1,6);
 M(vis,P([[534,534],[566,546],[598,546],[618,533],[608,553],[568,558],[540,550]]),c.peauOO,.7,5);
 const nz=(x,y,r)=>{const p=P([[x-r,y+2],[x,y-5],[x+r,y],[x+r*.4,y+6],[x-r*.5,y+7]]);C.fillStyle=c.noir;C.fill(p)};nz(563,541,10);nz(602,540,6.5);
 T_([[534,505],[523,524],[532,542],[548,543]],5);T_([[607,478],[617,506],[622,526],[611,541]],5);T_([[572,550],[586,555],[600,549]],4);
 // yeux
 const yeux=(x,y,l,h,s)=>{const H1=h*ou*(1-ba),hh=Math.max(2,H1),f=[[x-l,y+5,1],[x-l*.45,y-hh*.86],[x+l*.1,y-hh],[x+l*.62,y-hh*.66],[x+l,y+3,1],[x+l*.45,y+hh*.52],[x-l*.3,y+hh*.6]],p=P(f);encre([[x-l+6,y+2],[x-l-10,y-5],[x-l-20,y-15]],7,c.noir,{a:.05,b:.7});
  M(vis,P([[x-l-8,y-hh-14],[x,y-hh-24],[x+l+6,y-hh-10],[x+l,y-hh*.4],[x-l,y-hh*.3]]),c.peauOO,.55,5);
  C.fillStyle=c.blanc;C.fill(p);C.save();C.clip(p);const ix=x+re*l*.42+l*.06,iy=y-hh*.16+o.bas*hh*.4,r=h*.93;C.fillStyle=c.iris;C.beginPath();C.ellipse(ix,iy,r*s,r,0,0,TAU);C.fill();C.fillStyle=c.noir;C.beginPath();C.ellipse(ix,iy,r*.58*s,r*.58,0,0,TAU);C.fill();
  C.fillStyle=al(c.peauOO,c.plat?0:.5);C.fillRect(x-l,y-hh-4,l*2,hh*.55);C.fillStyle=c.reflet;const fl=.9+.1*br(t*8);C.beginPath();C.arc(ix+r*.34*s,iy-r*.34,r*.26*fl,0,TAU);C.fill();C.beginPath();C.arc(ix-r*.2*s,iy+r*.38,r*.11,0,TAU);C.fill();C.restore();
  encre([[x-l-5,y+6],[x-l*.45,y-hh*.9],[x+l*.1,y-hh-1],[x+l*.62,y-hh*.7],[x+l+4,y+3]],c.cils||10,c.noir,{a:.25,b:.2});encre([[x-l*.5,y+hh*.55],[x,y+hh*.66],[x+l*.55,y+hh*.5]],3.5,c.peauOO,{a:.4,b:.4});
  encre([[x-l*.8,y-hh-11],[x,y-hh-19],[x+l*.8,y-hh-8]],4,c.peauOO,{a:.4,b:.4});
  if(o.larme&&s>.8){C.fillStyle=c.reflet;C.globalAlpha=.85;C.beginPath();C.ellipse(x+l*.3,y+hh*.5+6,7,5,0,0,TAU);C.fill();C.globalAlpha=1}};
 const E=c.oeilE||1;yeux(480,438,57*(.5+.5*E),31*E,1);yeux(628,434,34*(.5+.5*E),28*E,.78);
 // sourcils : inquiétude, puis décision
 const q=o.souci;encre([[414,lerp(392,404,q)],[452,lerp(374,372,q)],[500,lerp(380,358,q)],[546,lerp(398,358,q)]],c.sour||17,c.noir,{a:.45,b:.12});encre([[596,lerp(398,360,q)],[626,lerp(378,362,q)],[662,lerp(376,384,q)]],(c.sour||13)*.85,c.noir,{a:.12,b:.45});
 if(q>.35)encre([[566,386],[570,366]],4,c.peauOO,{a:.4,b:.4});
 // bouche
 const b=o.bouche,my=594,le=[[498,my+4,1],[530,my-11],[562,my-21],[580,my-15],[597,my-21],[620,my-9],[636,my+2,1]],mi=[[636,my+2,1],[610,my+4],[578,my+3],[536,my+5],[498,my+4,1]],mb=[[498,my+4,1],[536,my+6+b*26],[578,my+7+b*34],[614,my+5+b*26],[636,my+2,1]],lb=[[636,my+2,1],[618,my+27+b*36],[582,my+40+b*42],[538,my+30+b*36],[498,my+4,1]];
 const int=ch(lisse(mi.slice().reverse(),false).concat(lisse(mb.slice().reverse(),false)));C.fillStyle=c.noir;C.fill(int);if(b>.18){C.save();C.clip(int);C.fillStyle=c.blanc;C.fillRect(520,my-4,104,9+b*5);C.restore()}
 const sup=ch(lisse(le,false).concat(lisse(mi,false))),inf=ch(lisse(mb,false).concat(lisse(lb,false)));C.fillStyle=c.levreO;C.fill(sup);C.fillStyle=c.levre;C.fill(inf);M(inf,P([[556,my+12+b*36],[600,my+12+b*36],[612,my+20+b*38],[580,my+26+b*40],[550,my+20+b*38]]),c.levreL,.85,4);
 encre([[491,my+1],[536,my+5],[578,my+3],[610,my+4],[641,my]],c.trait?6:4,c.noir,{a:.2,b:.2});T_([[540,my+42+b*42],[580,my+48+b*42],[610,my+42+b*40]],4);
 M(vis,P([[536,my+40+b*42],[580,my+44+b*42],[616,my+38+b*40],[600,my+54+b*40],[550,my+54+b*40]]),c.peauO,.9,7);
 T_(VIS.slice(0,18),10.5,{a:.03,b:.03});
 // foulard
 F(foul,c.foul);tissu(foul,'feuille',c.foulM,c.foulM2,1);M(foul,P([[290,440],[290,180],[350,60],[420,10],[400,140],[380,260],[400,340],[350,420]]),c.foulO,c.ombreA,24);M(foul,P([[620,0],[740,80],[740,360],[680,360],[676,230],[650,100]]),c.feuL,c.lumA,14);
 for(const[l,w]of[[[[680,338],[590,262],[480,246],[380,280],[318,370]],7],[[[706,240],[600,170],[470,160],[360,200],[304,290]],7],[[[690,110],[590,80],[460,80],[350,130]],6],[[[344,120],[420,80],[500,20]],5]]){encre(l,w*(c.trait?1:1.6),c.trait?c.encre:al(c.foulO,.75),{a:.2,b:.2})}
 T_(FOUL,10.5,{ferme:true})}
function etal(t){const c=S;const mur=ch([[-330,-420],[330,-420],[330,330],[-330,330]]);F(mur,c.bois);for(let i=0;i<8;i++){C.fillStyle=al(c.boisL,.35);C.fillRect(-330,-420+i*95,660,3)}
 const ouv=ch([[-250,-250],[250,-250],[250,330],[-250,330]]);const g=C.createLinearGradient(0,-250,0,330);if(c.plat)F(ouv,c.feuF,{plat:1});else{g.addColorStop(0,mix(c.feu[0],c.noir,.35));g.addColorStop(1,c.feuF);F(ouv,g,{plat:1})}
 C.save();C.clip(ouv);for(let j=0;j<3;j++){F(ch([[-20,-150+j*105],[250,-150+j*105],[250,-138+j*105],[-20,-138+j*105]]),c.bois,{sb:6});for(let i=0;i<5;i++){const h=34+hash(i+j*7)*34;F(ch([[-6+i*52,-150+j*105-h],[38+i*52,-150+j*105-h],[38+i*52,-150+j*105],[-6+i*52,-150+j*105]]),c.piles[(i+j*2)%c.piles.length],{sb:4})}}C.restore();
 feu(-90,330,330,400,3,t);
 F(ch([[20,150],[270,150],[270,330],[20,330]]),c.bois,{sb:10});F(ch([[4,136],[280,136],[280,156],[4,156]]),c.boisL,{sb:6});
 pos(130,78,1.3,-.08,()=>{const p=ch([[-66,-45],[66,-45],[66,45],[-66,45]]);F(p,c.foul);C.save();C.clip(p);tissu(p,'feuille',c.foulM,c.foulM2,.5);C.restore();C.lineWidth=5;C.strokeStyle=c.trait?c.encre:c.foulM;C.stroke(p)});
 feu(236,150,90,170,8,t);
 const n=9,a=[[-390,-235,1],[-340,-360,1],[340,-360,1],[390,-235,1]];for(let i=n-1;i>0;i--)a.push([-390+780*i/n,i%2?-212:-238]);const au=P(a);F(au,c.auvent);tissu(au,'soleil',c.auventM,c.auvent,.8);if(c.trait){T_(a,9,{ferme:true});T_([[-250,-225],[-250,330]],8,{a:.01,b:.01});T_([[250,-225],[250,330]],8,{a:.01,b:.01})}
 feu(0,-330,640,330,14,t)}
function palmier(x,y,h,t,c){const k=ch(lisse([[x-9,y],[x+10,y-h*.5],[x+34,y-h],[x+46,y-h],[x+30,y-h*.5],[x+14,y]],true));F(k,c,{sb:8});for(let i=0;i<9;i++){const a=-Math.PI*(.02+i*.12)+.05*br(t+i),l=h*.42,X=x+40,Y=y-h,ex=X+Math.cos(a)*l,ey=Y+Math.sin(a)*l*.7+l*.25,mx=(X+ex)/2,my=Math.min(Y,ey)-l*.2;F(ch(lisse([[X,Y,1],[mx,my],[ex,ey,1],[mx,my+26]])),c,{sb:5,tr:1.5})}}
function decor(t){const c=S;const g=C.createLinearGradient(0,0,0,H);c.ciel.forEach((v,i)=>g.addColorStop(i/(c.ciel.length-1),v));C.fillStyle=g;C.fillRect(-300,-200,W+600,H+400);
 if(!c.plat){const r=C.createRadialGradient(1390,620,40,1390,620,900);r.addColorStop(0,al(c.feu[1],.75));r.addColorStop(1,al(c.feu[1],0));C.fillStyle=r;C.fillRect(-300,-200,W+600,H+400)}
 if(c.fond)c.fond(t);
 const f=c.loin;C.save();C.translate(215,20);F(ch([[690,760],[690,470],[720,390],[750,470],[750,560],[830,560],[830,470],[860,390],[890,470],[890,760]]),f,{sb:10});for(const x of[720,860]){C.fillStyle=f;C.fillRect(x-3,350,6,46);C.fillRect(x-12,364,24,5)}C.restore();
 palmier(1790,900,520,t,f);palmier(60,840,470,t,f);F(P([[-300,820,1],[300,770],[800,800],[1300,780],[2200,800,1],[2200,1300,1],[-300,1300,1]]),c.sol);
 C.save();if(!c.plat)C.filter='blur(26px)';C.globalAlpha=c.plat?.55:.6;C.fillStyle=mix(c.sol,c.feu[1],.6);C.beginPath();C.ellipse(1390,1000,520,c.plat?46:90,0,0,TAU);C.fill();C.restore();
 for(const[x,y,e,k]of[[930,905,.9,0],[1030,930,1.02,1],[1830,945,1.05,2]])pos(x+Math.sin(t*2+k)*7,y,[k===2?-e:e,e],0,()=>{const q=mix(f,'#000000',c.plat?.25:.45);F(P([[-26,0],[-34,-90],[-24,-150],[22,-150],[32,-90],[26,0]]),q,{sb:8});F(P([[-20,-190],[0,-214],[20,-190],[16,-162],[-16,-162]]),q,{sb:4});if(k!==1)F(P([[-22,-196],[-26,-226],[4,-240],[26,-214],[20,-196]]),q,{sb:4});encre([[14,-138],[50,-150+Math.sin(t*6+k)*12],[78,-176+Math.sin(t*6+k)*18]],15,q,{a:.05,b:.2});encre([[-14,-138],[20,-120],[52,-124]],14,q,{a:.05,b:.2})})}
function scene(t,o){const z=1+t*.012;C.save();C.translate(W/2,H/2);C.scale(z,z);C.translate(-W/2,-H/2);decor(t);pos(1420,650,1.02,0,()=>etal(t));
 if(!S.plat){C.save();C.globalCompositeOperation='screen';const r=C.createRadialGradient(1400,560,30,1400,560,720);r.addColorStop(0,al(S.feu[1],.42+.07*br(t*7)));r.addColorStop(1,al(S.feu[1],0));C.fillStyle=r;C.fillRect(0,0,W,H);C.restore()}
 C.restore();const zz=1+t*.016;pos(60-t*5,58-t*6+Math.sin(t*1.9)*4,1.2*zz,0,()=>pos(500,700,1,o.tete,()=>{C.translate(-500,-700);tete(t,o)}));braises(70,t,S.feu[S.feu.length-1],300,1100,1700,1100)}
