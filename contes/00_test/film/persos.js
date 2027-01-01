// Marionnettes de profil, tournées vers la droite. Origine : pieds au sol. Taille adulte ~ 800.
// L = {trou: couleur de la lumière qui passe par les découpes, bord: couleur de bord, ba: force, bx: côté de la lumière (1 = devant), noir}
const LUM={trou:BRAISE,bord:BRAISE,ba:.8,bx:1,noir:ENCRE,mo:.8};
// --- têtes (repère : centre du crâne, hauteur ~ 210)
const PROFIL={
 afi:[[-40,175,1],[-44,110],[-62,62],[-92,8],[-88,-52],[-40,-98],[16,-100],[55,-72],[69,-38],[70,-16],[75,-1],[86,15],[91,25],[88,34],[78,38],[76,45],[83,52],[86,59],[81,65,1],[84,72],[79,81],[74,87],[77,98],[70,111],[52,117],[26,112],[16,128],[22,175,1]],
 petite:[[-36,165,1],[-38,104],[-60,62],[-96,8],[-94,-54],[-44,-102],[18,-104],[60,-74],[72,-38],[68,-12],[72,2],[82,16],[85,26],[81,34],[73,37],[72,44],[79,50],[81,56],[76,62,1],[79,69],[74,77],[68,83],[71,93],[62,106],[42,110],[22,104],[12,120],[16,165,1]],
 ayoko:[[-62,190,1],[-66,120],[-76,64],[-94,8],[-90,-52],[-40,-98],[18,-98],[56,-68],[69,-36],[72,-14],[78,2],[91,18],[97,28],[93,38],[82,42],[80,49],[88,56],[91,63],[86,69,1],[89,77],[84,87],[79,93],[84,107],[77,124],[56,136],[34,140],[34,160],[46,190,1]],
 kossi:[[-50,185,1],[-52,116],[-66,66],[-92,8],[-88,-52],[-40,-96],[16,-98],[56,-70],[72,-38],[71,-16],[79,2],[94,20],[100,31],[95,40],[82,44],[80,50],[86,57],[88,64],[83,70,1],[86,77],[80,87],[75,93],[81,106],[74,121],[54,126],[28,116],[20,134],[26,185,1]]};
const P2={};const chemin=(k,f)=>P2[k]||(P2[k]=f());
function visage(q,L,o){const p=chemin('pf_'+q,()=>courbe(PROFIL[q]));C.fillStyle=L.noir;C.fill(p);
  bord(p,-3*L.bx,0,4,L.bord,L.ba*.5);bord(p,0,0,2.2,mix(L.bord,CREME,.5),L.ba*.8);
  const det=o.detail??1;if(!det)return;const e=cl(o.oeil??1,0.06,1.4),c=mix(L.bord,CREME,.45);C.save();C.globalAlpha=det;
  // oeil découpé, paupière, sourcil
  const ey=-6,ex=46;C.fillStyle=c;const o1=new Path2D(`M${ex-17} ${ey+2} Q${ex-2} ${ey-13*e} ${ex+17} ${ey} Q${ex} ${ey+8*e} ${ex-17} ${ey+2}Z`);C.fill(o1);
  C.save();C.clip(o1);C.fillStyle=L.noir;C.beginPath();C.arc(ex+6+(o.regard||0)*5,ey-1+(o.bas||0)*4,7.2,0,TAU);C.fill();C.fillStyle=CREME;C.beginPath();C.arc(ex+9+(o.regard||0)*5,ey-4,1.8,0,TAU);C.fill();C.restore();
  fente(new Path2D(`M${ex-20} ${ey-11} Q${ex-2} ${ey-20} ${ex+15} ${ey-10}`),c,1.5,.45);
  const s=o.sourcil||0;fente(new Path2D(`M${ex-22} ${ey-27-s*4} Q${ex-4} ${ey-38-s*3} ${ex+17} ${ey-27+s*7}`),c,3.6,.75);
  fente(new Path2D('M78 37 Q69 41 66 32'),c,1.8,.6);const b=o.bouche||0;fente(new Path2D(`M${q==='petite'?75:81} ${q==='petite'?62:q==='afi'?65:69} Q74 ${67+b*2} ${64} ${66-b*7}`),c,2.2,.75);
  if(q==='ayoko'||q==='kossi'){fente(new Path2D('M70 46 Q60 58 62 78'),c,1.8,.45);fente(new Path2D(`M${ex-22} ${ey+10} Q${ex-8} ${ey+17} ${ex+8} ${ey+12}`),c,1.5,.35)}
  if(q==='kossi'){C.fillStyle=L.noir;C.fill(new Path2D('M58 54 Q74 43 88 52 Q78 58 58 54Z'));fente(new Path2D('M60 53 Q74 43 86 51'),c,1.6,.7)}
  // oreille
  fente(new Path2D('M-14 -6 Q-32 -14 -32 8 Q-30 24 -16 30 Q-8 26 -12 14 M-16 4 Q-24 4 -20 14'),c,2,.55);C.restore()}
function foulard(k,L,nom,t){ // foulard noué haut (k=ayoko) ou simple (k=afi)
  const pts=k==='ayoko'?[[72,-44],[44,-30],[-20,-14],[-74,22],[-100,28],[-118,-20],[-112,-80],[-150,-128],[-176,-190],[-120,-196],[-74,-160],[-50,-206],[6,-228],[44,-196],[34,-158],[74,-118],[86,-76]]
   :[[70,-44],[40,-34],[-20,-14],[-66,26],[-92,38],[-110,2],[-108,-60],[-138,-64],[-164,-92],[-146,-116],[-112,-104],[-78,-118],[-20,-132],[40,-112],[72,-76]];
  const p=chemin('fl_'+k,()=>courbe(pts));C.fillStyle=L.noir;C.fill(p);tissu(p,nom,nom==='feuille'?CREME:L.trou,nom==='feuille'?1:L.mo*.85,nom==='feuille'?.5:.34);bord(p,-4*L.bx,3,5,L.bord,L.ba*.8);
  const pl=k==='ayoko'?'M78 -70 Q20 -84 -104 -30 M70 -112 Q10 -112 -110 -66 M34 -158 Q-20 -140 -74 -160 M-112 -80 Q-96 -120 -74 -160':'M74 -66 Q10 -84 -104 -26 M50 -100 Q-20 -100 -108 -60';fente(new Path2D(pl),mix(L.bord,CREME,.3),2.2,.7)}
function coiffe(q,L,o){const c=mix(L.bord,CREME,.3);
  if(q==='petite'){ // nattes : rangs et petites tresses dressées
    C.fillStyle=L.noir;for(const[x,y,r]of[[-96,-34,-1.25],[-70,-82,-.7],[-22,-108,-.15],[28,-104,.35]])pos(x,y,1,r+(o.vent||0)*.06,()=>{const p=courbe([[-9,6],[-10,-16],[-5,-34],[0,-46],[6,-34],[10,-16],[9,6]]);C.fill(p);fente(new Path2D('M-8 -8 L8 -12 M-7 -20 L7 -24 M-5 -32 L5 -35'),c,1.6,.55)});
    fente(new Path2D('M58 -66 Q0 -92 -70 -78 M68 -44 Q0 -66 -90 -38 M30 -44 Q-30 -44 -92 0'),c,1.6,.4)}
  if(q==='afi'&&!o.foulard){ // chignon haut de tresses
    const p=chemin('ch_afi',()=>courbe([[56,-66],[10,-62],[-46,-30],[-80,30],[-96,14],[-102,-36],[-84,-84],[-92,-128],[-62,-168],[-14,-172],[14,-142],[10,-112],[40,-96]]));C.fillStyle=L.noir;C.fill(p);bord(p,-4*L.bx,3,4,L.bord,L.ba*.7);
    fente(new Path2D('M52 -72 Q-10 -84 -60 -96 M40 -60 Q-20 -60 -88 -60 M4 -62 Q-50 -40 -96 -14 M-80 -96 Q-40 -116 8 -112 M-88 -130 Q-40 -150 12 -138 M-62 -166 Q-44 -130 -56 -100 M-20 -172 Q-10 -140 -22 -106'),c,1.8,.5)}
  if(q==='afi'&&o.foulard)foulard('afi',L,o.foulard);
  if(q==='ayoko'){foulard('ayoko',L,'soleil');C.fillStyle=L.noir;pos(-20,34,1,(o.vent||0)*.12,()=>{C.strokeStyle=mix(L.bord,CREME,.6);C.lineWidth=5;C.beginPath();C.arc(0,22,17,0,TAU);C.stroke()})}
  if(q==='kossi'&&o.nu){const p=chemin('ras',()=>courbe([[60,-62],[30,-62],[2,-40],[-8,-10],[-34,-8],[-60,30],[-90,20],[-100,-30],[-84,-76],[-40,-106],[16,-108],[50,-88]]));C.fillStyle=L.noir;C.fill(p);bord(p,-2*L.bx,2,3,L.bord,L.ba*.7)}
  if(q==='kossi'&&!o.nu){const p=chemin('chapeau',()=>courbe([[-136,-34],[-90,-48,1],[-84,-118],[-50,-142],[-8,-128],[38,-140],[62,-112],[70,-52,1],[128,-30],[120,-20],[40,-36],[-60,-36],[-126,-22]]));const d=o.chapeau||0;
    pos(d*60,-d*120,1,d*.5,()=>{C.fillStyle=L.noir;C.fill(p);bord(p,-3*L.bx,4,4,L.bord,L.ba*.9);fente(new Path2D('M-88 -62 Q-10 -74 70 -66 M-90 -50 Q-10 -62 72 -54'),c,2.4,.8)})}
}
function tete(q,L,o={}){visage(q,L,o);coiffe(q,L,o);if(q==='ayoko'&&o.detail!==0){C.save();C.globalAlpha=(o.detail??1);fente(new Path2D('M-60 150 Q-10 178 42 158 M-62 162 Q-8 194 46 172'),mix(L.bord,CREME,.5),4,.85);C.restore()}}
// main en moufle fine, doigts découpés ; origine : poignet, vers le bas (+y)
function main(L,o={}){const g=o.geste||'repos';let pts;
  if(g==='repos')pts=[[-9,-6],[-11,14],[-13,32],[-9,54],[-4,62],[1,56],[5,63],[9,54],[11,36],[16,42],[20,36],[14,18],[10,-6]];
  if(g==='tient')pts=[[-9,-6],[-12,14],[-12,30],[-4,40],[10,38],[22,30],[24,20],[14,18],[10,-6]];
  if(g==='pointe')pts=[[-9,-6],[-12,16],[-11,34],[-4,44],[-2,78],[3,82],[7,76],[7,44],[14,32],[20,26],[14,14],[10,-6]];
  if(g==='ouverte')pts=[[-9,-6],[-14,14],[-22,40],[-19,58],[-14,56],[-9,40],[-8,66],[-2,70],[2,42],[6,66],[12,64],[10,38],[18,52],[22,46],[16,26],[24,20],[28,10],[14,8],[10,-6]];
  const p=courbe(pts);C.fillStyle=L.noir;C.fill(p);bord(p,-2,0,2.4,L.bord,L.ba*.8)}
// bras articulé : a = épaule, b = coude (0 = pend ; négatif = vers l'avant/haut)
function bras(x,y,l1,l2,e,a,b,L,o={}){pos(x,y,1,a,()=>{const m=chemin(`b1_${l1}_${e}_${o.manche||0}`,()=>{const k=e*(o.manche||1);return courbe([[-e,-e*.7],[e,-e*.7],[k*1.05,l1*.5],[k*.95,l1*.82],[e*.66,l1+6],[-e*.66,l1+6],[-k*.95,l1*.82],[-k*1.05,l1*.5]])});
  pos(0,l1,1,b,()=>{const v=chemin(`b2_${l2}_${e}`,()=>courbe([[-e*.66,-8],[e*.66,-8],[e*.6,l2*.4],[e*.4,l2],[-e*.4,l2],[-e*.66,l2*.35]]));C.fillStyle=L.noir;C.fill(v);bord(v,-2,0,2.6,L.bord,L.ba*.8);fente(new Path2D(`M${-e*.4} ${l2*.9} L${e*.4} ${l2*.9}`),mix(L.bord,CREME,.4),2.4,.7);
    if(o.porte&&!o.devant)pos(0,l2+22,1,0,o.porte);pos(0,l2,e/20,o.poignet||0,()=>main(L,o));if(o.porte&&o.devant)pos(0,l2+22,1,0,o.porte)});
  C.fillStyle=L.noir;C.fill(m);if(o.motif)tissu(m,o.motif,L.trou,L.mo*.8,.4);bord(m,-2,0,3,L.bord,L.ba*.85)})}
const CORPS={ // h : hauteur d'épaule, torse et jupe en pagne, e : épaisseur du bras
 afi:{ep:[2,-610],cou:[4,-648],te:.72,e:19,l1:150,l2:138,motif:'losange',haut:[[-26,-660],[22,-660],[50,-622],[66,-560],[56,-500],[44,-440],[74,-400],[-70,-400],[-44,-446],[-50,-540],[-58,-610]],jupe:[[-56,-448],[46,-448],[70,-390],[78,-280],[70,-120],[64,-52,1],[-66,-52,1],[-74,-150],[-86,-320],[-80,-400]]},
 petite:{ep:[0,-452],cou:[2,-484],te:.68,e:15,l1:112,l2:104,motif:'trait',haut:[[-22,-496],[18,-496],[40,-462],[46,-400],[42,-340],[54,-300],[-52,-300],[-42,-360],[-46,-452]],jupe:[[-44,-330],[42,-330],[62,-200],[70,-96,1],[-70,-96,1],[-60,-220]]},
 ayoko:{ep:[-4,-590],cou:[0,-632],te:.78,e:27,l1:150,l2:130,motif:'soleil',manche:1.35,haut:[[-46,-648],[40,-648],[84,-612],[112,-540],[112,-465],[90,-405],[128,-345],[-134,-345],[-98,-410],[-100,-520],[-86,-606]],jupe:[[-94,-430],[90,-430],[132,-330],[136,-200],[112,-44,1],[-112,-44,1],[-146,-200],[-146,-330]]},
 kossi:{ep:[-2,-640],cou:[2,-680],te:.72,e:20,l1:158,l2:144,homme:1,haut:[[-34,-694],[26,-694],[58,-650],[82,-560],[96,-470],[88,-390],[80,-330,1],[-66,-330,1],[-58,-430],[-56,-560],[-62,-640]]}};
// o : {marche: phase ou null, pas, penche, tete, bd:[a,b], bg:[a,b], gd, gg (gestes), porteD, porteG, charge, ...options de tête}
function perso(q,L,o={}){const K=CORPS[q],m=o.marche,y0=m!=null?-Math.abs(Math.sin(m))*7:0;L={...LUM,...L};const mo=o.motif||K.motif;
  pos(0,y0,1,0,()=>{
   const amp=(o.pas??1)*.34;
   for(const i of[1,0]){const a=m!=null?Math.sin(m+i*Math.PI)*amp:(i?-.05:.06)*(K.homme?1.4:1),pl=m!=null?Math.max(0,Math.cos(m+i*Math.PI))*.6*(o.pas??1):0;
    const hy=K.homme?-350:q==='petite'?-240:-330,l1=-hy*.5,l2=-hy*.5-12,e=K.homme?31:q==='petite'?15:20;
    pos(i?-12:14,hy,1,-a,()=>{const c=courbe([[-e,-20],[e,-20],[e*.86,l1*.5],[e*.66,l1+6],[-e*.66,l1+6],[-e,l1*.5]]);C.fillStyle=L.noir;
     pos(0,l1,1,pl,()=>{const j=K.homme?courbe([[-e*.7,-8],[e*.66,-8],[e*.62,l2*.6],[e*.62,l2-8,1],[-e*.62,l2-8,1],[-e*.72,l2*.4]]):courbe([[-e*.64,-8],[e*.6,-8],[e*.5,l2*.4],[e*.34,l2],[-e*.36,l2],[-e*.78,l2*.36]]);C.fill(j);bord(j,-2,0,3,L.bord,L.ba*.7);
      pos(0,l2,K.homme?1:.82,a*.7,()=>{const s=K.homme?courbe([[-22,-10],[16,-12],[40,0],[76,7],[74,13],[-22,13,1]]):courbe([[-17,-10],[12,-12],[36,0],[52,7],[50,13],[-20,13,1]]);C.fill(s);bord(s,0,3,3,L.bord,L.ba*.8)})});
     C.fill(c);if(K.homme)bord(c,-2,0,3,L.bord,L.ba*.6)})}
   pos(0,K.homme?-340:-420,1,o.penche||0,()=>C.translate(0,0));
   C.save();C.translate(0,-400);C.rotate(o.penche||0);C.translate(0,400);
   const bra=(i)=>{const v=(i?o.bg:o.bd)||[m!=null?-Math.sin(m+i*Math.PI)*.35*(o.pas??1):.05,-.18];bras(K.ep[0]+(i?10:-4),K.ep[1]+18,K.l1,K.l2,K.e,v[0],v[1],L,{motif:K.homme?null:mo,manche:K.manche,geste:i?o.gg:o.gd,porte:i?o.porteG:o.porteD,poignet:i?o.pg:o.pd,devant:o.devant})};
   bra(1);
   if(K.jupe){C.save();C.translate(0,-400);C.rotate(-(o.penche||0));C.translate(0,400);const sw=m!=null?Math.sin(m*2)*5:(o.vent||0)*5;const p=courbe(K.jupe.map(v=>[v[0]+sw*(1+v[1]/450)*.9,v[1],v[2]]));C.fillStyle=L.noir;C.fill(p);tissu(p,mo,L.trou,L.mo,.62,sw*.5);bord(p,-4*L.bx,0,6,L.bord,L.ba*.8);
     C.save();C.clip(p);const y1=K.jupe.reduce((a,v)=>Math.max(a,v[1]),-999);C.fillStyle=al(L.trou,L.mo*.8);C.fillRect(-300,y1-16,600,4);C.fillRect(-300,y1-26,600,2);C.restore();fente(new Path2D(`M${26+sw*.2} ${K.jupe[0][1]+20} Q${44} ${K.jupe[0][1]*.5} ${30+sw} ${y1-4}`),mix(L.bord,CREME,.3),2.4,.55);C.restore()}
   if(K.jupe){C.fillStyle=L.noir;C.beginPath();C.ellipse(0,q==='petite'?-312:q==='ayoko'?-385:-420,q==='ayoko'?100:q==='petite'?42:52,38,0,0,TAU);C.fill()}
   // cou + tête
   pos(K.cou[0],K.cou[1],1,0,()=>{pos(0,0,K.te,(o.tete||0),()=>{C.translate(6,-128);if(o.charge)pos(-16,(q==='petite'?-104:-150),1/K.te,-(o.tete||0),o.charge);tete(q,L,o)})});
   const h=chemin('ht_'+q,()=>courbe(K.haut));C.fillStyle=L.noir;C.fill(h);
   if(!K.homme)tissu(h,mo,L.trou,L.mo*.75,.5);else{fente(new Path2D('M26 -690 Q52 -600 44 -520 L70 -336 M30 -690 L58 -610 L46 -560 M58 -470 L58 -468 M62 -420 L62 -418'),mix(L.bord,CREME,.35),3,.75)}
   bord(h,-4*L.bx,2,6,L.bord,L.ba*.85);
   if(o.avant)o.avant();
   if(!o.sansBras)bra(0);C.restore()})}
// ---------- le cahier, couvert du pagne FEUILLE (indice)
function cahier(L,w=92,h=64,o={}){L={...LUM,...L};const p=new Path2D();p.roundRect(-w/2,-h/2,w,h,5);C.fillStyle=L.noir;C.fill(p);tissu(p,'feuille',o.coul||mix(L.trou,CREME,.55),o.a??1,o.ech||.42,-w/2,-h/2);C.fillStyle=mix(L.trou,CREME,.55);C.fillRect(-w/2+w*.1,-h/2,w*.03,h);C.lineWidth=Math.max(2,w*.02);C.strokeStyle=mix(L.trou,CREME,.5);C.stroke(p)}
function cahierOuvert(L,w=100,o={}){L={...LUM,...L};const a=o.ouvre??1;C.fillStyle=L.noir;for(const k of[-1,1]){const p=courbe([[0,0,1],[k*w*.3,-w*.10*a],[k*w*.62,-w*.02*a,1],[k*w*.62,w*.07,1],[k*w*.3,w*.01],[0,w*.10,1]]);C.fill(p);bord(p,0,4,4,CREME,.9)}}
// cahier ouvert vu de l'extérieur : les deux plats de la couverture, motif FEUILLE
function cahierLu(L,w=150,h=100,o=1){L={...LUM,...L};for(const k of[-1,1]){const p=new Path2D(`M0 ${-h/2} L${k*w*.5*o} ${-h/2-h*.08} L${k*w*.5*o} ${h/2-h*.08} L0 ${h/2}Z`);C.fillStyle=L.noir;C.fill(p);tissu(p,'feuille',CREME,1,.42,0,-h/2);C.strokeStyle=CREME;C.lineWidth=2.4;C.stroke(p)}}
function ballot(L,w,h,noms=['feuille','soleil','onde']){L={...LUM,...L};const n=noms.length,e=h/n;for(let i=0;i<n;i++){const y=-h+i*e,d=(i%2?8:-6),p=new Path2D();p.roundRect(-w/2+d,y+1,w,e-2,e*.42);C.fillStyle=L.noir;C.fill(p);tissu(p,noms[i],L.trou,L.mo,.4,0,y);bord(p,0,2,2.6,L.bord,L.ba)}C.strokeStyle=mix(L.bord,CREME,.4);C.lineWidth=3;C.beginPath();C.moveTo(-w*.22,-h);C.lineTo(-w*.2,0);C.moveTo(w*.24,-h);C.lineTo(w*.22,0);C.stroke()}
function marmite(L,r){L={...LUM,...L};const p=courbe([[-r*.7,-r*1.2],[r*.7,-r*1.2],[r,-r*.6],[r*.7,0],[-r*.7,0],[-r,-r*.6]]);C.fillStyle=L.noir;C.fill(p);C.fillRect(-r*.86,-r*1.34,r*1.72,r*.16);C.fillRect(-r*.1,-r*1.55,r*.2,r*.2);bord(p,-3,0,4,L.bord,L.ba);C.strokeStyle=L.noir;C.lineWidth=6;for(const k of[-1,1]){C.beginPath();C.arc(k*r*1.02,-r*.8,r*.2,0,TAU);C.stroke()}}

// grande main de profil, pour les gros plans ; poignet à l'origine, doigts vers la droite. f = fermeture 0..1
function grandeMain(L,f=.4,o={}){const F=o.pointe?0:f;L={...LUM,...L};const doigt=(x,y,l,e,a)=>pos(x,y,1,a,()=>{const f=o.pointe&&y>-10?1.35:F;const l1=l*.55,l2=l*.5;const q=courbe([[0,-e],[l1,-e*.95],[l1+4,0],[l1,e*.95],[0,e]]);pos(l1-2,0,1,f*1.15,()=>{const r=courbe([[0,-e*.95],[l2*.7,-e*.82],[l2,-e*.1],[l2*.7,e*.78],[0,e*.95]]);C.fillStyle=L.noir;C.fill(r);bord(r,0,2,2.6,L.bord,L.ba);if(L.ba){const on=courbe([[l2*.68,-e*.62],[l2*.95,-e*.3],[l2*.9,e*.05],[l2*.66,-e*.05]]);C.fillStyle=mix(L.bord,CREME,.4);C.save();C.globalAlpha*=.55;C.fill(on);C.restore()}});C.fillStyle=L.noir;C.fill(q);bord(q,0,2,2.6,L.bord,L.ba)});
 const g=o.pointe?1.35:f;doigt(118,46,84,12,.34+g*.5);doigt(130,26,104,13.5,.2+g*.42);doigt(134,2,112,14,.06+g*.36);if(o.pointe)f=0;
 const pa=courbe([[-420,-52,1],[-120,-42],[0,-34],[60,-46],[128,-30],[148,-6],[146,30],[124,60],[70,66],[0,40],[-120,48],[-420,62,1]]);C.fillStyle=L.noir;C.fill(pa);bord(pa,0,3,4,L.bord,L.ba);
 doigt(128,-20,108,13.5,-.06+f*.34);
 pos(44,40,1,.75-f*.35,()=>{const q=courbe([[-20,-24],[40,-20],[86,-13],[104,2],[84,15],[36,20],[-16,22]]);C.fillStyle=L.noir;C.fill(q);bord(q,0,2,3,L.bord,L.ba)});
 if(o.bracelet){C.strokeStyle=mix(L.bord,CREME,.6);C.lineWidth=7;for(const x of[-36,-52]){C.beginPath();C.moveTo(x,-36);C.quadraticCurveTo(x+10,4,x,42);C.stroke()}}
 if(o.manche){const m=courbe([[-460,-120,1],[-210,-90],[-190,0],[-210,96],[-460,130,1]]);C.fillStyle=L.noir;C.fill(m);tissu(m,o.manche,L.trou,L.mo,.9);bord(m,-4,0,5,L.bord,L.ba)}}
// buste pour gros plan : tête à l'échelle s, épaules dessous
function buste(q,x,y,s,L,o={}){L={...LUM,...L};pos(x,y,s,o.penche||0,()=>{const e=q==='ayoko'?1.5:q==='petite'?.8:1,p=courbe([[-70,150],[-40,140],[30,140],[60,158],[130*e,200],[170*e,300],[180*e,520,1],[-230*e,520,1],[-210*e,310],[-150*e,200]]);
  pos(0,0,1,o.tete||0,()=>{visage(q,L,o);if(q!=='ayoko')coiffe(q,L,o)});C.fillStyle=L.noir;C.fill(p);if(q==='kossi')fente(new Path2D('M34 142 L100 330 M40 146 L76 210 L96 250'),mix(L.bord,CREME,.3),2.5,.7);else tissu(p,o.motif||CORPS[q].motif,L.trou,L.mo*.7,.62);bord(p,-3*L.bx,3,4,L.bord,L.ba*.9);
  if(q==='ayoko')pos(0,0,1,o.tete||0,()=>{coiffe(q,L,o);fente(new Path2D('M-60 150 Q-10 178 42 158 M-62 162 Q-8 194 46 172'),mix(L.bord,CREME,.5),4,.85)})})}
