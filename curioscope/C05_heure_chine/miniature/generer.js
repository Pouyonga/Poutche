// miniature : python3 visage.py puis node generer.js ; images Mixkit (visage 46379, Grande Muraille 28660 et 20806, étoiles 46119)
const {chromium}=require('playwright'),fs=require('fs');const b64=f=>fs.readFileSync(f).toString('base64');const PO='/home/user/Poutche/miniatures/polices/';
const an=fs.readdirSync(PO).find(f=>/anton/i.test(f));const N='/tmp/claude-0/s/197924899783/scratchpad/an/';
const css=`@font-face{font-family:A;src:url(data:font/ttf;base64,${b64(PO+an)})}*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;position:relative;font-family:A;background:#123}`;
const j=f=>`data:image/jpeg;base64,${b64(N+f)}`,F=`data:image/png;base64,${b64(N+'face5.png')}`;
const st='-webkit-text-stroke:16px #0b0b0f;paint-order:stroke fill;';
const im=(s,l,t,w,f='',x='')=>`<img src="${s}" style="position:absolute;left:${l}px;top:${t}px;width:${w}px;filter:${f||'none'};${x}">`;
const tx=(l,t,s,c,x,ex='')=>`<div style="position:absolute;left:${l}px;top:${t}px;font-size:${s}px;line-height:1.12;color:${c};white-space:nowrap;${st}${ex}">${x}</div>`;
const pan=(l,inner)=>`<div style="position:absolute;left:${l}px;top:0;width:640px;height:720px;overflow:hidden">${inner}</div>`;
const mur=(o)=>pan(0,im(j('jour2.jpg'),-120,-110,1500,'brightness(.24) saturate(.5) hue-rotate(170deg) contrast(1.15)')+im(j('nuit1.jpg'),-60,-130,1150,'grayscale(1) contrast(1.6) brightness(1.5)','mix-blend-mode:screen;clip-path:inset(0 0 42% 0);opacity:.95')+`<div style="position:absolute;inset:0;background:linear-gradient(#081a5a,#0a1c4a);mix-blend-mode:color;opacity:.75"></div>`)
+pan(640,im(j('jour2.jpg'),-560,-110,1500,'brightness(1.3) saturate(1.7) contrast(1.05)')+`<div style="position:absolute;inset:0;background:radial-gradient(circle at 78% 30%,rgba(255,225,90,.95),rgba(255,190,40,.45) 28%,transparent 62%)"></div>`);
const W=1080,face=im(F,640-W*.4925,-46,W,'drop-shadow(0 0 16px rgba(0,0,0,.55))');
const M={mur:mur(),
a:mur()+face+tx(34,20,250,'#fff','9H')+tx(1004,20,250,'#FFD23F','9H')+tx(150,566,142,'#fff','MÊME PAYS <span style="color:#FFD23F">?!</span>'),
b:mur()+face+tx(24,20,190,'#fff','9H00')+tx(930,20,190,'#FFD23F','9H00')+tx(64,548,152,'#fff','EN <span style="color:#FF4438">CHINE</span> ?!')};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1.5});for(const k in M){await p.setContent(`<style>${css}</style>${M[k]}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.screenshot({path:N+`mini5_${k}.png`})}await b.close()})()
