// miniature C07 : node generer.js <dossier de travail avec mi/, t/ et k_ocean_mini.png>
const {chromium}=require('playwright'),fs=require('fs');const b64=f=>fs.readFileSync(f).toString('base64');const PO='/home/user/Poutche/miniatures/polices/',N=process.argv[2]+'/';
const an=fs.readdirSync(PO).find(f=>/anton/i.test(f));const I=(f)=>`data:image/${f.endsWith('png')?'png':'jpeg'};base64,${b64(N+f)}`;
const css=`@font-face{font-family:A;src:url(data:font/ttf;base64,${b64(PO+an)})}*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;position:relative;font-family:A;background:#02060f}i{position:absolute;inset:0;display:block}img{position:absolute}`;
const tx=(l,t,s,c,x,ex='')=>`<div style="position:absolute;left:${l}px;top:${t}px;font-size:${s}px;line-height:1.12;color:${c};white-space:nowrap;-webkit-text-stroke:14px #05070d;paint-order:stroke fill;filter:drop-shadow(0 8px 18px rgba(0,0,0,.7));${ex}">${x}</div>`;
const im=(f,l,t,w,ex='')=>`<img src="${I(f)}" style="left:${l}px;top:${t}px;width:${w}px;${ex}">`;
const g=(b)=>`<i style="background:${b}"></i>`;
const mer=im('t/44372_2.jpg',-140,360,1560,'height:520px;filter:brightness(1.5) contrast(1.25) saturate(1.2)');
const ciel=im('t/9704_2.jpg',-60,-150,1400,'filter:sepia(.5) hue-rotate(170deg) saturate(1.9) brightness(.8) contrast(1.25)');
const lueur=(x,y)=>g(`linear-gradient(180deg,transparent 40%,rgba(170,215,245,.5) 50%,transparent 60%)`)+g(`radial-gradient(ellipse 620px 330px at ${x}px ${y}px,rgba(225,243,255,.95),rgba(120,190,240,.45) 45%,transparent 75%)`);
const av=(l,t,w,r)=>im('mi/avion.png',l,t,w,`transform:rotate(${r}deg);filter:drop-shadow(0 0 16px rgba(5,15,35,.55))`);
const bords=g('radial-gradient(ellipse at 56% 46%,transparent 48%,rgba(0,4,14,.82) 100%)');
const M={
 // scène : l'avion s'enfonce seul dans l'orage, au-dessus de l'océan
 E:ciel+mer+lueur(700,350)+av(20,20,1330,-7)+bords+tx(34,8,176,'#fff','INTERDIT <span style="color:#ff3b30">?</span>'),
 F:ciel+mer+lueur(930,330)+av(470,70,900,-8)+bords+im('mi/h_2.4_c.png',-360,40,1240,'filter:contrast(1.18) brightness(1.1) saturate(1.05) drop-shadow(0 0 12px rgba(140,210,255,.8))')+tx(560,6,170,'#fff','INTERDIT <span style="color:#ff3b30">?</span>'),
 G:ciel+mer+lueur(860,300)+av(330,70,1080,-8)+bords+tx(34,8,176,'#fff','PERSONNE')+tx(34,196,176,'#ff3b30','N’Y VA'),
 // retenue : H
 H:g('#0c1c30')+im('t/9704_2.jpg',-200,-90,1560,'transform:scaleX(-1);filter:sepia(.5) hue-rotate(170deg) saturate(1.3) brightness(.95) contrast(1.15)')+mer
  +g('linear-gradient(180deg,transparent 40%,rgba(255,190,110,.55) 49%,rgba(255,150,70,.28) 56%,transparent 72%)')
  +g('radial-gradient(ellipse 640px 330px at 900px 335px,rgba(255,244,214,1),rgba(255,186,92,.85) 32%,rgba(255,120,50,.35) 62%,transparent 85%)')
  +im('mi/avion.png',225,72,1200,'transform:rotate(-8deg);filter:saturate(.62) brightness(1.12) contrast(1.12) drop-shadow(0 0 3px rgba(255,214,150,.9)) drop-shadow(0 14px 22px rgba(3,10,26,.6))')
  +g('radial-gradient(ellipse at 64% 50%,transparent 55%,rgba(0,4,14,.7) 100%)')+g('linear-gradient(180deg,rgba(0,8,26,.55),transparent 32%)')+tx(34,8,176,'#fff','INTERDIT <span style="color:#ff3b30;margin-left:-14px">?</span>')
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1.5});for(const k in M){await p.setContent(`<style>${css}</style>${M[k]}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:N+`mini_${k}.png`})}await b.close()})()
