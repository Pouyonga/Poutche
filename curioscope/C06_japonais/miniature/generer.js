// miniature : python3 visage.py puis node generer.js ; image Mixkit 41350
const {chromium}=require('playwright'),fs=require('fs');const b64=f=>fs.readFileSync(f).toString('base64');const PO='/home/user/Poutche/miniatures/polices/';
const an=fs.readdirSync(PO).find(f=>/anton/i.test(f));const N='/tmp/claude-0/s/197924899783/scratchpad/c6/';
const css=`@font-face{font-family:A;src:url(data:font/ttf;base64,${b64(PO+an)})}*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;position:relative;font-family:A;background:#f6f1e7}`;
const F=`data:image/png;base64,${b64(N+'sujet.png')}`;
const st=(c,w=16)=>`-webkit-text-stroke:${w}px ${c};paint-order:stroke fill;`;
const tx=(l,t,s,c,x,ex='')=>`<div style="position:absolute;left:${l}px;top:${t}px;font-size:${s}px;line-height:1.12;color:${c};white-space:nowrap;${st('#0b0b0f')}${ex}">${x}</div>`;
const sol=(x,y,r)=>`<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,#fffdf8,#efe6d6)"></div><div style="position:absolute;left:${x-r}px;top:${y-r}px;width:${2*r}px;height:${2*r}px;border-radius:50%;background:radial-gradient(circle at 45% 40%,#f0263f,#d3102b)"></div>`;
const su=(l,t,w)=>`<img src="${F}" style="position:absolute;left:${l}px;top:${t}px;width:${w}px;filter:drop-shadow(0 0 5px #fff) drop-shadow(0 0 4px #fff) drop-shadow(0 6px 22px rgba(0,0,0,.45))">`;
const M={final:sol(850,330,335)+su(292,-4,1290)+tx(34,20,186,'#fff','ZÉRO')+tx(34,524,168,'#FFD23F','RÉGIME <span style="color:#fff">?!</span>')};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1.5});for(const k in M){await p.setContent(`<style>${css}</style>${M[k]}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:N+`mini_${k}.png`})}await b.close()})()
