Object.assign(SC,{tetes(t){fillR('#b98a5a');const n=['afi','ayoko','kossi','enfant'];n.forEach((k,j)=>{for(let i=0;i<7;i++)pos(150+i*270,180+j*255,.56,0,()=>tete(k,PERSOS[k],t,-1.57+i*.523,{...REPOS,bouche:i%3*.4}))})},
corps(t){fillR('#b98a5a');['afi','ayoko','kossi'].forEach((k,j)=>{for(let i=0;i<5;i++)pantin(k,t,{x:130+j*640+i*135,y:520,z:.26,a:-1.2+i*.6})});for(let i=0;i<4;i++){pantin('kossi',t,{x:150+i*210,y:1040,z:.26,a:1.35,pas:i/4});pantin('afi',t,{x:1080+i*230,y:1040,z:.26,a:1.45,pas:i/4,cours:1,foulee:330})}}});
SC.bras=t=>{fillR('#c99a68');['afi','ayoko','kossi'].forEach((k,j)=>{const H=[{},{md:{p:[.6,480,300],pose:'ouverte'},mg:{p:[1.1,640,160]}},{md:{p:[1,150,210],pose:'paume'}},{md:{p:[-.1,470,170],pose:'plat'}},{mg:{p:[.5,560,330],pose:'tient'},md:{p:[.5,560,330],pose:'tient'}},{md:{p:[.9,330,430],pose:'index'}}];H.forEach((h,i)=>pantin(k,t,{x:170+i*315,y:640+j*350-(j==2?10:0),z:.37,a:[0,.6,1.2,.35,1.4,-.9][i],...h}))})};
SC.assis=t=>{fillR('#c99a68');['afi','ayoko','enfant'].forEach((k,j)=>[0,.6,1.35,-.9,3.1].forEach((a,i)=>pantin(k,t,{x:130+j*640+i*130,y:520,z:.24,a,assis:1,mg:{p:[.5,690,300]},md:{p:[.5,690,300]}})));[0,.5,1.2,-.7,3.1].forEach((a,i)=>pantin('kossi',t,{x:200+i*330,y:1060,z:.3,a,pas:i/5,foulee:200}))};
SC.tous=t=>{fillR('#c99a68');Object.keys(PERSOS).forEach((k,i)=>{const X=90+(i%11)*175;pantin(k,t,{x:X,y:520,z:.28,a:.5});pantin(k,t,{x:X,y:1050,z:.28,a:3.05,pas:i/9,foulee:190})})};
const D_=k=>LG[k][0],FI=k=>LG[k][1];
let CM=null;const cam=(cx,cy,z,f)=>{C.save();C.translate(W/2,H/2);C.scale(z,z);C.translate(-cx,-cy);CM=C.getTransform();f();C.restore()},monde=f=>{C.save();C.setTransform(CM);f();C.restore()};
const qui=(t,q)=>q.some(k=>t>D_(k)-.05&&t<FI(k)+.1);
// jeu commun : bouche, hochements sur les mots, clignements, petites dérives
function joue(nom,t,o,rep){const p=qui(t,rep),e=p?env(t):0,b=p?BOU[Math.round(t*25)]||0:0,g=nom.length;return{cli:clin(t,g),...o,bouche:p?cl(b*1.05):o.bouche||0,rond:.5+.5*br(t*5.3+g),tang:(o.tang||0)+.16*(e-.25*(p?1:0))+.03*br(t*.9+g),ta:(o.ta||0)+.05*br(t*.7+g*3)+(p?.05*br(t*2.3):0),pench:(o.pench||0)+.035*br(t*.8+g*5),sourcil:(o.sourcil||0)+e*.9}}
const secoue=(t,t0,a=14,d=.45)=>t<t0||t>t0+d?[0,0]:[a*Math.sin((t-t0)*70)*(1-(t-t0)/d)**2,a*.7*Math.cos((t-t0)*83)*(1-(t-t0)/d)**2];

// ---------- scène 1 : l'oncle et le cahier
const TY=696;
function tableB(t,im){const j=im?Math.sin((t-119.72)*60)*5*Math.exp(-(t-119.72)*7):0;C.save();C.translate(0,j);ombreSol(1100,1062,260,20,.5);for(const x of[925,1258]){const p=ch([[x,TY+20],[x+24,TY+20],[x+20,1060],[x+4,1060]]);F(p,'#5b3220');M(p,ch([[x+13,TY],[x+40,TY],[x+40,1070],[x+13,1070]]),'#1e0c10',.5,5);bord(p,3)}const f=ch([[918,TY+14],[1290,TY+14],[1290,TY+44],[918,TY+44]]);F(f,'#6b3a22');M(f,ch([[1120,TY],[1300,TY],[1300,TY+60],[1160,TY+60]]),'#1e0c10',.45,16);bord(f,3);const s=ch([[926,TY-16],[1280,TY-16],[1302,TY+15],[904,TY+15]]);F(s,'#a5683c');for(const y of[-6,4])tr([[918-y,TY+y],[1100,TY+y+1],[1288+y,TY+y]],1.8,{c:'#6b3a22'});bord(s,3.4);
 pile(1216,TY+4,74,4,5,15);C.restore();return j}
const cahierX=t=>990+cle(t,[[0,0],[118.55,-10,.3],[118.95,-24,.3],[119.25,-38,.3]])*(1)+0;
function cahierPlat(x,y){const p=ch([[x-36,y-11],[x+34,y-11],[x+42,y+9],[x-44,y+9]]);F(ch([[x-44,y+9],[x+42,y+9],[x+42,y+16],[x-44,y+16]]),'#e9d8b4');bord(ch([[x-44,y+9],[x+42,y+9],[x+42,y+16],[x-44,y+16]]),2);F(p,'#8f3527');F(ch([[x-36,y-11],[x-26,y-11],[x-32,y+9],[x-44,y+9]]),'#2c1a24');F(ch([[x-12,y-7],[x+18,y-7],[x+21,y+1],[x-13,y+1]]),'#e9d8b4');bord(p,2.6)}
// tissu plié entre les deux mains
function etoffe(g,d){const h=26,x0=Math.min(g[0],d[0]),x1=Math.max(g[0],d[0]),m=(x0+x1)/2,p=P([[x0-6,g[1]-2,1],[m,Math.max(g[1],d[1])+8],[x1+6,d[1]-2,1],[x1+10,TY+6,1],[m,TY+11],[x0-10,TY+6,1]],8);F(p,'#1f6a66');C.save();C.clip(p);C.fillStyle='#f0b24c';for(let i=0;i<9;i++)for(let k=0;k<4;k++){C.beginPath();C.ellipse(x0+(i+.5*(k&1))*(x1-x0)/8,TY-44+k*15,4,7,.5,0,TAU);C.fill()}C.restore();M(p,P([[m,TY-80],[x1+20,TY-80],[x1+20,TY+20],[m+10,TY+20]]),'#0c2836',.5,8);bord(p,3)}
function visite(t){const t0=106.5,im=t>119.72,X=t=>{const u=cl((t-t0-.1)/3.0);return lerp(-80,876,u-.12*Math.sin(u*Math.PI*2)/Math.PI*1.0)+cle(t,[[0,0],[119.76,-64,.34]])},kx=X(t),v=(X(t+.04)-X(t-.04))/.08,kv=cl(Math.abs(v)/190);
 // caméra : plans et petits mouvements continus
 const pl=[[0,()=>{const u=cl((t-t0)/3.2);return[lerp(900,930,u),lerp(560,600,u),lerp(1.02,1.12,ss(0,1,u))]}],[109.62,()=>{const u=ss(0,4.4,t-109.6);return[lerp(985,965,u),lerp(512,500,u),lerp(1.56,1.72,u)]}],[114.02,()=>{const u=t-114;return[1130,482,1.92+u*.03]}],[115.72,()=>{const u=ss(0,3.8,t-115.7);return[lerp(935,965,u),lerp(505,520,u),lerp(1.68,1.84,u)]}],[119.60,()=>{const u=t-119.6;return[1010,540,1.62+u*.045]}]];
 let P_;for(const[a,f]of pl)if(t>=a)P_=f;const[cx,cy,z]=P_(),[sx,sy]=secoue(t,119.72,9);
 cam(cx+sx,cy+sy,z,()=>{d('cour',t,960,540,1,0);
  // Ayoko : plie ses pagnes, puis surveille, puis frappe
  const pli_=u=>{const k=.5-.5*Math.cos(cl(u)*Math.PI*2);return k};let fo=0;for(const s of[106.3,107.25,114.55,116.0,117.0])if(t>s&&t<s+.95)fo=pli_((t-s)/.95);
  const gH=[1098+fo*52,TY-12-fo*46],dH=[1196-fo*8,TY-12-fo*10],frappe=t>119.28;
  const gA=frappe?cle(t,[[0,gH],[119.28,[1088,540],.34],[119.64,[cahierX(t)+6,TY-5],.11]]):gH,al=cle(t,[[0,.06],[108.2,.0],[114.0,.05],[115.9,.10],[119.28,-.05,.3],[119.62,.52,.16],[121.3,.44,.6]]);
  const ay=joue('ayoko',t,{x:1196,y:1036,z:.42,a:cle(t,[[0,-.55],[108.3,-.8,.5],[115.9,-.6,.5],[119.3,-.95,.3]]),brasDevant:1,
   ta:cle(t,[[0,.1],[108.0,-.25,.45],[111.2,-.05,.5],[112.6,-.25,.4],[114.15,-.45,.2],[114.45,.05,.2],[114.75,-.35,.2],[115.05,-.1,.25],[115.9,.15,.4],[118.55,-.2,.35],[119.28,-.25,.2]]),
   tang:cle(t,[[0,.34],[107.9,-.04,.4],[115.85,.32,.4],[118.5,.22,.3],[119.25,.05,.2],[119.9,-.06,.3]]),bas:cle(t,[[0,.9],[107.9,0,.3],[115.85,.85,.3],[118.5,.5,.2],[119.2,0,.2]]),regard:cle(t,[[0,0],[108,-.5,.3],[118.5,-.8,.2],[119.3,-.45,.2]]),
   colere:cle(t,[[0,.25],[109.9,.5],[113.0,.8],[119.2,1,.2]]),oeil:cle(t,[[0,.95],[113,.82],[119.3,1.08,.2],[120.6,.85,.5]]),lean:al,lag:cle(t,[[0,0],[119.3,1.5,.25],[119.66,-3,.2],[120,0,.6]]),pend:Math.sin(t*9)*(t>119.6?Math.exp(-(t-119.6)*2)*2:.15),lagB:cle(t,[[0,0],[119.3,1,.2],[119.65,-1.2,.2],[120.1,0,.6]]),
   mg:{ecran:gA,an:frappe?(t<119.66?-.5:.35):.55,pose:'plat'},md:{ecran:dH,an:.95,pose:'plat'},avant:()=>monde(()=>{tableB(t,im);if(!frappe||1)etoffe(t>119.28?gH:gA,dH);cahierPlat(cahierX(t),TY-4)})},['visite.2','visite.4']);
  ombreSol(1200,1046,150,20);pantin('ayoko',t,ay);
  // Kossi
  const sw=Math.sin((kx+80)/322*TAU),re=[1.1,772,20],ge=o=>o.map((q,i)=>q+(i==1?6:i==2?8:.03)*br(t*2.1+i*3));
  const loin=cle(t,[[0,re],[107.5,[1.0,170,300],.5],[109.0,re,.5],[109.75,[.9,500,300],.45],[110.25,[1.0,760,330],.4],[111.35,[.75,470,330],.45],[112.45,[.15,440,170],.4],[113.6,re,.7],[116.3,[.9,560,260],.5],[117.6,[.8,600,200],.5],[119.74,[1.35,250,250],.22],[120.9,[1.15,420,230],.6],[121.9,re,.7]]),frot=t>111.5&&t<112.4?Math.sin(t*34)*14:0;
  const pres=t<115.72?{p:cle(t,[[0,[1.1,772,20]],[110.9,[1.25,560,60],.5],[112.3,re,.6]]),pose:'plat'}:{ecran:cle(t,[[0,[890,650]],[116.4,[925,640],.7],[117.3,[950,TY-44],.6],[118.2,[968,TY-9],.35],[118.7,[958,TY-9],.3],[119.02,[944,TY-9],.3],[119.3,[930,TY-9],.3],[119.74,[915,520],.2],[121.0,[850,650],.7]]),pose:t>119.74&&t<121?'paume':'tient',an:t>119.74&&t<121?-1.1:t>117.3&&t<119.74?.3:undefined};
  if(kv>.05&&pres.p)pres.p=[pres.p[0],pres.p[1],pres.p[2]+sw*190*kv];const lp=[loin[0],loin[1]+frot+(t>107.7&&t<108.9?Math.sin(t*15)*22:0),loin[2]-(t<107.5?sw*190*kv:0)];
  const ko=joue('kossi',t,{x:kx,y:1046,z:.42,a:cle(t,[[0,1.38],[109.3,1.0,.5],[119.74,1.15,.3]]),pas:(kx+80)/322,foulee:lerp(20,230,kv),
   ta:cle(t,[[0,-.05],[110.2,-.2],[111.3,.1],[115.85,-1.55,.45],[116.65,.1,.45],[118.3,.15],[119.74,.05]]),tang:cle(t,[[0,-.04],[107.7,.12,.3],[108.2,-.06,.3],[110.2,.16,.3],[110.9,-.05],[116.6,.10],[118.3,.3,.5],[119.72,-.22,.18],[121.2,.06,.6]]),
   pench:cle(t,[[0,0],[109.8,.07],[111.2,-.05],[112.4,.06],[116.7,.10],[119.74,-.06,.2]]),lean:cle(t,[[0,.03],[109.4,0],[110.2,.12,.4],[111.2,-.04,.4],[112.5,-.08,.4],[116.5,.20,.8],[117.6,.36,.8],[119.72,-.24,.24],[121,-.05,.7]]),
   sourire:cle(t,[[0,.8],[112,1],[115.9,.3],[117,.9],[119.72,-.5,.15]]),souci:cle(t,[[0,0],[119.72,1,.15]]),oeil:cle(t,[[0,.95],[112.3,.8],[116.7,.78],[119.72,1.5,.12],[120.7,1.05,.5]]),regard:cle(t,[[0,.4],[115.85,-.7,.3],[116.65,.5,.3],[117.6,.3]]),bas:cle(t,[[0,0],[110.2,.35,.3],[111,0],[117.6,.6,.4],[118.5,.2,.2],[119,.6,.2],[119.72,0,.12]]),biais:-5,plie:cle(t,[[0,0],[119.72,.18,.16],[120.1,.02,.5]]),
   mg:pres,md:{p:ge(lp),pose:t>111.3&&t<112.4?'poing':t>107.6&&t<109||t>109.75&&t<110.25||t>119.74&&t<121.6?'paume':'plat',an:t>119.74&&t<121?-1.2:t>110.25&&t<111.3?.05:undefined}},['visite.1','visite.3']);
  ombreSol(kx+10,1054,120,18);pantin('kossi',t,ko);
  if(im&&t<120.5){const u=(t-119.72)/.78;C.save();C.globalAlpha=.5*(1-u);C.fillStyle='#f0c890';C.filter='blur(4px)';for(let i=0;i<14;i++){const an=-Math.PI*hash(i),r=30+u*130*(.5+hash(i+4));C.beginPath();C.ellipse(980+Math.cos(an)*r,TY+Math.sin(an)*r*.45,10+u*16,7+u*10,0,0,TAU);C.fill()}C.restore()}
 });
 C.save();for(let i=0;i<26;i++){C.globalAlpha=.2+.14*Math.sin(t*1.5+i);C.fillStyle='#ffdca0';C.beginPath();C.arc((hash(i)*W+t*(8+hash(i+4)*16))%W,hash(i+20)*H+Math.sin(t*.7+i)*16,1.5+hash(i+7)*2.5,0,TAU);C.fill()}C.restore();
 const n=1-ss(t0,t0+.35,t);if(n>0)fillR(`rgba(8,3,8,${n})`)}
SC.visite=visite;

// ---------- scène 2 : « Laisse-le brûler ! »
function feuS(t){const t1=194.62,T0=184.5;
 const AX=t=>430+cle(t,[[0,0],[185.0,-16,.4],[187.4,10,.8],[190,-4,.9],[194.62,20,.25]])+505*cl((t-195.0)/1.4)**1.25,ax=AX(t),run=ss(195.0,195.2,t),ent=ss(195.35,196.35,t);
 const YX=t=>236+cle(t,[[0,-70],[184.55,0,.4],[194.62,-34,.2],[195.0,40,.5],[195.8,92,.7]]),yx=YX(t);
 const pl=[[0,()=>{const u=ss(0,2.6,t-T0);return[lerp(760,690,u),lerp(600,640,u),lerp(1.22,1.42,u)]}],[187.05,()=>{const u=ss(0,4.6,t-187.05);return[lerp(470,500,u),lerp(468,452,u),lerp(1.95,2.35,u)]}],[191.7,()=>{const u=ss(0,2.8,t-191.7);return[lerp(395,400,u),lerp(470,462,u),lerp(1.95,2.15,u)]}],[194.5,()=>{const u=ss(0,1.7,t-194.6);return[lerp(690,800,u),lerp(640,610,u),lerp(1.40,1.25,u)]}]];
 let P_;for(const[a,f]of pl)if(t>=a)P_=f;const[cx,cy,z]=P_(),[sx,sy]=secoue(t,194.62,8),vt=.6+.4*br(t*1.1);
 cam(Math.max(cx+sx,960/z-60),cy+sy+br(t*2)*2,z,()=>{d('feurue',t,960,540,1,0);
  flammes(t,[[800,864,420,330,1],[1160,864,420,360,5],[990,520,760,250,9],[640,300,240,200,13],[1300,290,260,230,17]]);halo(960,620,760,'255,120,40',.28*FL(t));
  const lu=['#ff8a34',1,.62*FL(t)];
  const pr=[340+Math.sin(t*3.1)*5,706+Math.sin(t*2.3)*4],tenu=t<t1;
  // Afi
  const afi=()=>{const o=joue('afi',t,{x:ax,y:lerp(1046,896,ent),z:lerp(.42,.30,ent),a:cle(t,[[0,1.25],[185.1,.95,.5],[187.3,1.3,.6],[191.65,.55,.45],[194.55,1.35,.25]]),lueur:lu,
    ta:cle(t,[[0,0],[185.15,-1.35,.4],[187.0,.05,.6],[189.3,-.5,.6],[190.3,.1,.6],[191.6,-1.3,.45],[194.3,.1,.3]]),tang:cle(t,[[0,0],[185.2,-.05],[188.2,.2,.7],[189.9,-.08,.6],[193.2,.12,.5],[194.4,-.06,.3]]),
    lean:cle(t,[[0,.02],[185.1,-.10,.35],[187.6,.10,.8],[190.2,.03,.8],[192,-.02],[194.5,-.14,.2],[194.68,.22,.18],[194.95,.12,.2]]),plie:cle(t,[[0,.02],[194.5,.12,.2],[194.95,.0,.2]])*(1-run),
    oeil:cle(t,[[0,1],[185.1,1.15,.2],[188,.95],[190.2,1.12],[194.4,1.05]]),souci:cle(t,[[0,.6],[191.6,1],[194.4,.3]]),colere:cle(t,[[0,0],[194.3,.7,.3]]),regard:cle(t,[[0,.4],[185.1,-.5,.2],[187.2,.5],[189.3,-.3,.2],[190.3,.5,.2],[191.6,-.5,.2],[194.3,.5,.2]]),bas:cle(t,[[0,0],[188.3,.5,.4],[189.6,0,.3]]),larme:cl((t-188.5)/5),
    lagJ:-vt*.5-run*1.6,lag:-vt*.3,pend:Math.sin(t*6)*.25-run,
    mg:tenu?{ecran:pr,pose:'poing',an:2.9,brut:1}:t<195.05?{ecran:cle(t,[[0,pr],[194.62,[470,600],.16],[194.9,[440,650],.2]]),pose:'poing'}:undefined,
    md:t<195.05?{p:cle(t,[[0,[1.05,760,40]],[185.2,[.9,520,260],.4],[187.2,[1.05,740,60],.7],[191.75,[-.1,430,140],.4],[193.0,[.7,520,280],.4],[194.1,[.9,640,120],.35]]),pose:t>192.9&&t<194.1?'paume':t>185.2&&t<187?'paume':'plat'}:undefined},['feu.3']);
    if(run>0){o.pas=(ax-450)/300+.15;o.cours=1;o.foulee=150*run}ombreSol(ax,o.y+8,120*o.z/.42,18);pantin('afi',t,o)};
  const ay=()=>{const o=joue('ayoko',t,{x:yx,y:1040,z:.42,a:cle(t,[[0,1.3],[194.62,1.45,.2]]),lueur:lu,ta:cle(t,[[0,0],[187.5,-.1],[190,.08]]),tang:cle(t,[[0,0],[184.9,-.12,.25],[191.8,.10],[194.62,-.2,.2],[195.6,-.12,.4]]),
    lean:cle(t,[[0,.12],[184.9,-.12,.35],[185.9,.06,.4],[186.9,-.06,.5],[189,.02,.8],[194.62,-.26,.18],[194.95,.30,.4],[195.9,.42,.7]]),oeil:cle(t,[[0,1.05],[184.8,1.25,.2],[187.5,1],[194.62,1.45,.12]]),souci:1,colere:cle(t,[[0,.4],[187,.1],[194.6,0]]),bouche:t>194.7?cle(t,[[0,.1],[194.75,.75,.2],[196.4,.45,.6]]):0,regard:.4,plie:cle(t,[[0,0],[194.62,.10,.2],[195.7,.16,.5]]),
    lag:cle(t,[[0,0],[184.9,1.4,.3],[185.5,0,.5],[194.62,2.6,.18],[195.0,-1.6,.3],[195.6,0,.6]])-vt*.4,lagB:cle(t,[[0,0],[194.62,1,.2],[195.1,-1,.4],[196,0,.6]])-vt*.4,lagJ:-vt*.6,pend:Math.sin(t*7)*.3,pas:t>194.9?(yx-206)/300:undefined,foulee:120*ss(194.95,195.2,t),
    mg:tenu?{ecran:[pr[0]-14,pr[1]-4],pose:'poing',an:.25}:{ecran:cle(t,[[0,[330,700]],[194.62,[300,600],.18],[195.0,[yx+185,520],.4],[196,[yx+205,545],.6]]),pose:'paume',an:-.1+br(t*3)*.08},md:{p:cle(t,[[0,[1,640,180]],[184.85,[1.0,420,300],.3],[186.6,[.4,560,200],.5],[194.62,[1.3,330,150],.2],[195.05,[.9,400,420],.45]]),pose:'paume'}},['feu.1']);
    ombreSol(yx,1050,150,20);pantin('ayoko',t,o)};
  if(ent>.35){if(t<196.5)afi();flammes(t,[[840,905,260,190,31],[1090,905,260,200,35]]);if(t>196.15){const k=ss(196.15,196.42,t)*(1-ss(196.7,197.3,t));flammes(t,[[965,880,420,620*k+10,41]]);halo(965,600,900,'255,170,70',.6*k)}ay()}else{afi();ay()}
  braises(70,t,'#ffc060',-100,1050,1700,1050)});
 C.save();C.globalCompositeOperation='screen';fillR(`rgba(255,96,24,${.10*FL(t)})`);C.restore();
 const n=Math.max(1-ss(T0,T0+.3,t),ss(196.9,197.3,t));if(n>0)fillR(`rgba(8,3,8,${n})`)}
SC.feuS=feuS;
