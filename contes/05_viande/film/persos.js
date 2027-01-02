// personnages de « Ma belle-mère comptait les morceaux de viande »
QUI.philo={peau:'#8a4f36',om:'#633428',lum:'#b0714a',levre:'#b02f45',ow:31,oh:22,rob:'#1f7a5c',mt:['#ffd166','#e2574c'],bord:'#ffd166',sourcil:'#2b1a22',cou:70,coif:'gele',ample:1,age:1,mot:'losange',gel:['#c22f4e','#8a1a38','#ff8fa0','#fff0c0']};
QUI.philoJ={...QUI.philo,age:0,ow:34,oh:28};
QUI.sena={peau:'#a0603f',om:'#77402d',lum:'#c78455',levre:'#c0424f',ow:36,oh:31,rob:'#f0653f',mt:['#ffe08a','#1fb3a6'],bord:'#ffe08a',sourcil:'#24121a',cou:56,coif:'tresses',chev:1,nat:1,ruban:'#1fb3a6'};
QUI.firmin={peau:'#85503a',om:'#5f352a',lum:'#a86c4b',homme:1,ample:1,cou:78,ow:30,oh:26,levre:'#8f4038',sourcil:'#1d1014',sanscol:1,rob:'#e9a93a',mt:['#c77c1c','#fff0c0'],bord:'#fff0c0',mot:'rond',coif:'ras'};
QUI.basile={peau:'#744633',om:'#523027',lum:'#95604a',homme:1,age:1,cou:60,ow:27,oh:20,levre:'#8a463f',sourcil:'#d9cdd6',sanscol:1,k:.95,rob:'#8f9bb0',mt:['#737f96','#c3cbd9'],bord:'#c3cbd9',mot:'raie',coif:'ras',barbe:1,poil:'#cfc3cf',poil2:'#fff'};
QUI.basileJ={...QUI.basile,age:0,poil:0,poil2:0,barbe:0,moust:1,sourcil:'#1d1014',rob:'#3d6fb0',mt:['#2b528c','#bcd9ff'],bord:'#bcd9ff',ow:30,oh:25,k:1};
QUI.dodji={garcon:1,peau:'#8a5138',om:'#643428',lum:'#ad7049',cou:46,ow:38,oh:33,levre:'#b8434c',sourcil:'#1d1014',sanscol:1,k:.72,rob:'#3d8fd0',mt:['#ffe08a','#e2574c'],bord:'#ffe08a',coif:'ras'};
// clé de la marmite, toujours au cou de Maman Philo
const cleB=(x,y,z,r=0)=>pos(x,y,z,r,()=>{const o=new Path2D();o.arc(0,0,20,0,TAU);for(const[w,c]of[[20,TR],[10,'#ffc53d']]){cont(o,w,c);li([[0,20],[0,92]],w+2,c);li([[0,68],[24,68]],w,c);li([[0,88],[28,88]],w,c)}});
const pendule=(t,k=1)=>{const a=Math.sin(t*2.3)*.07*k;li([[-62,10],[-30,90],[0,128]],5,'#5a2f3a');li([[62,10],[30,90],[0,128]],5,'#5a2f3a');cleB(0,146,.95,a)};
const PH=(f)=>({devant:s=>{if(!s.dos)pendule(tGlob);if(f)f(s)}});
// marmite au cadenas : ouv 0..1 soulève le couvercle
function marmiteC(x,y,z,t,{ouv=0,bleu=0,vap=0,cad=1}={}){pos(x,y,z,0,()=>{
 if(vap)for(let i=0;i<5;i++){const u=(t*.35+i/5)%1;C.globalAlpha=.35*Math.sin(u*Math.PI)*vap;rondP(-70+i*36+Math.sin(t*2+i)*18,-150-u*300,30+u*46,'#fff6e0')}C.globalAlpha=1;
 if(ouv>.05)pl(PL_([[-140,-128],[0,-156],[140,-128],[0,-104]]),'#3a1a18',TR,8);
 cel(PL_([[-150,-120],[150,-120],[176,-20],[116,90],[-116,90],[-176,-20]]),'#4f4a63',{d:34,lu:'#b9b4d6'});
 for(const q of[-1,1]){li([[q*160,-70],[q*212,-60],[q*206,-8],[q*168,-10]],26);li([[q*160,-70],[q*212,-60],[q*206,-8],[q*168,-10]],12,bleu?mix('#6f6a86','#2b56c9',bleu):'#6f6a86')}
 pos(0,-ouv*190,1,ouv*.18,()=>{cel(PL_([[-172,-116,1],[-150,-150],[0,-182],[150,-150],[172,-116,1]]),'#7d7896',{d:22,lu:'#dcd8f0'});rondP(0,-196,22,'#4f4a63',TR,8)});
 if(cad&&ouv<.05){const a=new Path2D();a.arc(0,-96,24,Math.PI,0);cont(a,20);cont(a,10,'#dcd8f0');cel(PL_([[-38,-96],[38,-96],[38,-34],[-38,-34]]),'#ffc53d',{d:12,lu:'#fff0b8'});rondP(0,-70,8,TR);li([[0,-68],[0,-50]],7)}})}
// même marmite, moitié avant seulement : ce qui plonge dedans passe derrière
const marmiteAvant=(x,y,z,t,o)=>{C.save();const k=u=>[x+u[0]*z,y+u[1]*z];C.clip(ch([[-400,-128],[-140,-128],[-70,-110],[0,-104],[70,-110],[140,-128],[400,-128],[400,300],[-400,300]].map(k)));marmiteC(x,y,z,t,{...o,ouv:1,vap:0});C.restore()};
// morceau de viande en sauce
const viande=(x,y,z,r=0,a=1)=>{if(a<=0)return;pos(x,y,z,r,()=>{cel(PL_([[-52,-8],[-30,-40],[18,-44],[54,-20],[50,22],[10,40],[-38,32]]),'#9c4a2a',{d:16,lu:'#e08a4a',e:7});li([[-22,-12],[8,-20],[28,-6]],6,'#c46a38');li([[-18,12],[6,8]],6,'#c46a38');pos(50,-20,1,-.5,()=>{li([[0,0],[40,0]],20);li([[0,0],[40,0]],10,'#fff3dc');rondP(44,-7,9,'#fff3dc',TR,5);rondP(44,8,9,'#fff3dc',TR,5)})})};
