// identité « La Cour aux Secrets », sans personnage d'un film : un œil derrière une serrure, une cour dont les portes cachent quelqu'un
// node film/rendu_mini.js image profil 0 - p.jpg (recadrer le carré central) banniere 0 - b.jpg
const serrure=(k=1)=>{const p=new Path2D();p.arc(0,-70*k,190*k,Math.PI*.72,Math.PI*2.28);p.lineTo(150*k,232*k);p.lineTo(-150*k,232*k);p.closePath();return p};
const oeilS=(x,y,z,rx=0)=>pos(x,y,z,0,()=>{const e=PL_([[-150,8,1],[-80,-66],[0,-88],[80,-66],[150,8,1],[80,62],[0,78],[-80,62]]);C.save();C.fillStyle='#fffaf0';C.fill(e);C.clip();rondP(rx,-6,72,'#8a4a22');rondP(rx,-6,72,'rgba(0,0,0,0)','#2a1020',8);rondP(rx,-6,38,'#150a14');rondP(rx+24,-32,17,'#fff');C.restore();cont(e,15);li([[-150,8],[-80,-66],[0,-88],[80,-66],[150,8]],24)});
SCB.profil=()=>{degr([0,'#ef6a4a'],[1,'#c63f3d']);halo_(900,420,800,'#ffb27a',.5);
 rondP(960,540,500,'#ffc93f',TR,22);rondP(960,540,446,'#f5b02e',TR,8);for(const a of[45,135,225,315]){const q=a/180*Math.PI;rondP(960+Math.cos(q)*422,540+Math.sin(q)*422,0.1,'#b5702a')}
 pos(960,508,1.42,0,()=>{const s=serrure();cont(s,26);C.save();C.clip(s);C.fillStyle='#2b1638';C.fillRect(-400,-400,900,900);halo_(0,-60,330,'#8a4a7a',.75);C.save();C.beginPath();C.ellipse(0,40,260,330,0,0,TAU);C.fillStyle='#7d4a30';C.fill();C.restore();li([[-112,-176],[-40,-206],[50,-204],[118,-172]],20,'#1a0d18');oeilS(0,-62,1.12,16);C.restore();cont(s,20)})};
SCB.banniere=()=>{const t=3;cielN2(t);rang2(470,23,{t:'#1b4a6a',k:.9,l:'#0f2238',nuit:1});
 const l='#16203c';C.fillStyle='#2b7f96';C.fillRect(-10,352,1940,500);C.fillStyle='#1d5673';C.fillRect(-10,690,1940,160);li([[0,690],[1920,690]],6,l);
 pl(ch([[-20,352],[-20,296],[1940,296],[1940,352]]),'#b5533f',l,8);for(let i=0;i<33;i++)li([[i*60,300],[i*60-6,350]],4,'#7f332e');
 const P=[[150,'#e0603c','cliente',0],[395,'#f2b632',null,1],[1525,'#d84a78',null,1],[1770,'#57a86a','kossi',0]];
 for(const[x,c,n,y]of P){re(x-92,420,184,420,'#f7e7c2',l,8);const r=()=>{C.beginPath();C.rect(x-76,438,152,402)};C.save();r();C.clip();C.fillStyle=n?'#ffcf62':'#1b1030';C.fillRect(x-90,430,190,430);if(n){halo_(x,560,170,'#fff3b8',.8);silh(()=>perso(n,x,590,.36,t=>({f:x<900?.4:-.4,...JOINT}),t),'#2a1440',1)}C.restore();
  if(n){const d=x<900?-1:1;pl(ch([[x+d*76,438],[x+d*(76+62),410],[x+d*(76+62),866],[x+d*76,840]]),c,l,8);rondP(x+d*126,650,7,'#ffd24a',l,4)}
  else{const d=x<900?-1:1;pl(ch([[x+d*76,438],[x-d*8,452],[x-d*8,852],[x+d*76,840]]),c,l,8);rondP(x+d*8,650,8,'#ffd24a',l,4);for(const q of[22,54]){const e=new Path2D();e.ellipse(x-d*q,545,13,15,0,0,TAU);pl(e,'#fffaf0',l,3);rondP(x-d*(q+4),546,6.5,l)}}}
 C.fillStyle='#8a4a4a';C.fillRect(-10,840,1940,260);li([[0,840],[1920,840]],7,l);C.fillStyle='rgba(255,207,98,.25)';for(const x of[150,1770])C.fill(ch([[x-76,842],[x+76,842],[x+190,1090],[x-190,1090]]));
 teinte('#9a8ae0',.18);halo_(960,560,640,'#ffcf6a',.35);
 C.save();C.textAlign='center';C.textBaseline='middle';C.lineJoin='round';for(const[s,q,c,y]of[['LA COUR',96,'#fff6e0',438],['AUX SECRETS',156,'#ffd24a',560]]){C.font=`800 ${q}px gros`;C.lineWidth=q*.24;C.strokeStyle=TR;C.strokeText(s,960,y);C.fillStyle=c;C.fillText(s,960,y)}C.font='38px titre';C.lineWidth=12;C.strokeText('Derrière chaque porte, une histoire',960,672);C.fillStyle='#fff6e0';C.fillText('Derrière chaque porte, une histoire',960,672);C.restore()};
