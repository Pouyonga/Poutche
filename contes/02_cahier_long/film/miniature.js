// miniature unique : node rendu.js image mini 0 - sortie.jpg
SC.mini=()=>{const t=3.2;d('feurue',t,560,430,1.7,12);halo(700,500,900,'255,120,30',.5);
 feu(960,1120,700,900,3,t);feu(1750,1130,600,900,9,t);
 pos(1420,420,1.02,0,()=>personnage('ayoko',t,{cli:0,tour:-.35,regard:-.75,colere:1,oeil:.86,lueur:['#ff8a34',1,.5],...porteCahier({brule:1})}));
 pos(540,400,1.72,-.03,()=>personnage('afi',t,{cli:0,tour:.2,regard:-.05,souci:1,oeil:1.18,larme:1,suie:.8,bouche:.12,lueur:['#ff8a34',1,.5]}));
 feu(1830,1150,420,420,27,t);braises(50,t,'#ffc060',200,1050,1700,1000);FEU_(t)};
const dessus0=dessus;dessus=function(r,nom,t){if(nom!=='mini')return dessus0(r,nom,t);const g=TC.getContext('2d');g.drawImage(r,0,0);g.textAlign='left';g.lineJoin='round';
 const L=[['ELLE NOTAIT',50,850,150,'#fff6e0'],['TOUT',50,1045,232,'#ffc928']];for(const[s,x,y,z,c]of L){g.font=`800 ${z}px gros`;const m=Math.min(1,(W-x-40)/g.measureText(s).width);g.save();g.translate(x,y);g.scale(m,1);g.strokeStyle='#1a060c';g.lineWidth=34;g.strokeText(s,0,0);g.fillStyle=c;g.fillText(s,0,0);g.restore()}return TC};
