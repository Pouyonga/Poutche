// Trois maquettes de miniature (dessinées en 1920 x 1080, réduites en 1280 x 720). Coin bas droit laissé vide.
const fond=f=>()=>{C.setTransform(1,0,0,1,0,0);C.globalAlpha=1;C.save();f();C.restore();finir(3.2,{bloom:.28});const c=cv(1280,720),k=c.getContext('2d');k.imageSmoothingQuality='high';k.drawImage(toile,0,0,1280,720);return c.toDataURL('image/png')};
const texte=(l,x,y,t,c=CREME)=>{C.font=`800 ${t}px Gros`;C.textAlign='left';C.lineJoin='round';l.forEach((s,i)=>{C.strokeStyle=ENCRE;C.lineWidth=t*.13;C.strokeText(s,x,y+i*t*.88);C.fillStyle=c;C.fillText(s,x,y+i*t*.88)})};
const cahierFeu=(x,y,s,r)=>pos(x,y,1,0,()=>{halo(0,-40*s,330*s,CREME,.9);feu(0,-20*s,250*s,330*s,2.3,40,1,20);pos(0,0,s,r,()=>cahier({trou:CREME},250,170,{ech:.95}));feu(70*s,30*s,130*s,120*s,1.1,44,1,10)});
// 1 : visage d'Afi en très gros, le cahier en feu devant elle
window.mini1=fond(()=>{ciel([[0,mix(ENCRE,BRAISE,.4)],[.55,BRAISE],[1,mix(BRAISE,CREME,.6)]]);flamme(1250,1150,1700,1150,1.9,5,mix(ENCRE,BRAISE,.62));flamme(1350,1160,1500,820,2.6,6,mix(BRAISE,CREME,.28));halo(1080,620,800,CREME,.5);buste('afi',520,520,3.55,{ba:1,bord:CREME,trou:BRAISE},{sourcil:.9,oeil:1.3,bouche:-1,regard:.6,tete:.02});cahierFeu(1290,760,1.45,-.1);texte(['LAISSE-LE','BRÛLER'],1010,190,205)});
// 2 : Afi entière dans l'encadrement en flammes, cahier levé
window.mini2=fond(()=>{ciel([[0,mix(ENCRE,BRAISE,.25)],[.5,BRAISE],[1,CREME]]);flamme(960,1120,2300,1150,1.2,8,mix(ENCRE,BRAISE,.6));flamme(960,1140,2000,860,2.2,9,BRAISE);flamme(980,1150,1500,760,.7,10,mix(BRAISE,CREME,.5));halo(1000,560,820,CREME,.85);pos(1010,1290,1.5,0,()=>perso('afi',{ba:1,bord:CREME},{marche:.9,pas:1,bd:[-2.35,-.35],gd:'tient',bg:[-.6,-.9],gg:'ouverte',sourcil:1,bouche:-.8,tete:-.05,oeil:1.2,porteD:()=>pos(0,26,1.5,-2.6,()=>cahier({trou:CREME},150,104))}));feu(300,1150,560,420,1.7,12);feu(1560,1150,300,250,.9,13);texte(['LAISSE-LE','BRÛLER'],70,230,190)});
// 3 : les deux femmes face à face, le cahier brûle entre elles
window.mini3=fond(()=>{ciel([[0,ENCRE],[.5,mix(ENCRE,BRAISE,.5)],[1,BRAISE]]);halo(960,600,900,CREME,.55);flamme(960,1160,1200,900,1.4,15,mix(ENCRE,BRAISE,.7));buste('afi',380,560,2.95,{ba:1,bord:CREME},{sourcil:1.5,oeil:1.3,bouche:-.9});C.save();C.translate(W,0);C.scale(-1,1);buste('ayoko',370,610,2.75,{ba:1,bord:CREME},{sourcil:.3,oeil:.9,bouche:-.3});C.restore();cahierFeu(960,830,1.15,.05);texte(['DIX ANS'],690,190,190)});
// Version retenue : la 1, retravaillée. Afi tend la main dans le feu vers le cahier.
window.miniature=fond(()=>{ciel([[0,mix(ENCRE,BRAISE,.12)],[.5,mix(ENCRE,BRAISE,.5)],[.85,mix(ENCRE,BRAISE,.8)],[1,BRAISE]]);halo(1330,690,760,BRAISE,1);halo(1330,690,430,CREME,.9);
 flamme(1330,1110,1700,560,1.9,5,BRAISE);flamme(1330,1110,1500,330,2.6,6,mix(BRAISE,CREME,.5));
 pos(1350,960,2.5,0,()=>{flamme(0,0,330,330,1.1,44,BRAISE,1,20);flamme(0,0,265,270,1.5,45,mix(BRAISE,CREME,.55),1,20);flamme(0,0,215,215,2.2,46,CREME,1,20)});
 buste('afi',470,560,3.2,{ba:1,bord:CREME,trou:BRAISE},{sourcil:1,oeil:1.35,bouche:-1,regard:.6,tete:.03});
 pos(1340,720,1.25,-.1,()=>cahier({trou:CREME},430,290,{ech:1.6}));
 pos(1420,1100,2.5,0,()=>{flamme(0,0,330,130,1.9,51,BRAISE,1,20);flamme(0,0,300,95,2.7,52,CREME,1,20)});
 pos(965,935,1.95,-.36,()=>grandeMain({ba:1,bord:CREME},.12,{manche:'losange'}));
 texte(['LAISSE-LE','BRÛLER'],965,195,225)});
