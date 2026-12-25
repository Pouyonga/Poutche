const {chromium}=require('playwright'),fs=require('fs');const b64=f=>fs.readFileSync(f).toString('base64');const PO='/home/user/Poutche/miniatures/polices/';
const an=fs.readdirSync(PO).find(f=>/anton/i.test(f));
const css=`@font-face{font-family:A;src:url(data:font/ttf;base64,${b64(PO+an)})}*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;position:relative;font-family:A;background:#123}`;
const u=f=>`data:image/png;base64,${b64(f)}`;const C=u('carte.png'),A=u('A2c.png'),B=u('b0.png');
const P=JSON.parse(fs.readFileSync('arc.json'));const d='M'+P.map(p=>p.join(' ')).join('L');const [pa,la]=[P[0],P[60]];
const st='-webkit-text-stroke:14px #0b0b0f;paint-order:stroke fill;';
const map=`<img src="${C}" style="position:absolute;inset:0;width:1280px;filter:saturate(1.35) brightness(1.18) contrast(1.05)">`;
const lab=(p,t,dx,dy)=>`<div style="position:absolute;left:${p[0]+dx}px;top:${p[1]+dy}px;transform:translateX(-50%);font-size:52px;color:#fff;-webkit-text-stroke:9px #0b0b0f;paint-order:stroke fill;white-space:nowrap">${t}</div>`;
const dot=p=>`<circle cx="${p[0]}" cy="${p[1]}" r="17" fill="#fff" stroke="#0b0b0f" stroke-width="8"/>`;
const mx=(pa[0]+la[0])/2,my=(pa[1]+la[1])/2;
const routes=(x)=>`<svg style="position:absolute;inset:0" width="1280" height="720"><path d="M${pa}L${la}" stroke="#0b0b0f" stroke-width="23" stroke-dasharray="34 22"/><path d="M${pa}L${la}" stroke="#ff3b30" stroke-width="13" stroke-dasharray="34 22"/><path d="${d}" fill="none" stroke="#0b0b0f" stroke-width="34"/><path d="${d}" fill="none" stroke="#FFD23F" stroke-width="22"/>${dot(pa)}${dot(la)}</svg>`;
const avion=(i,w,r,dx=0,dy=0)=>`<img src="${A}" style="position:absolute;left:${P[i][0]+dx-w/2}px;top:${P[i][1]+dy-w*.21}px;width:${w}px;transform:rotate(${r}deg);filter:saturate(.2) brightness(2.15) contrast(1.2) drop-shadow(0 0 2px #0b0b0f) drop-shadow(0 0 2px #0b0b0f) drop-shadow(0 22px 18px rgba(0,0,0,.65))">`;
const txt=`<div style="position:absolute;left:34px;bottom:2px;font-size:186px;line-height:1.1;color:#fff;white-space:nowrap;${st}">QUEL <span style="color:#FFD23F">DÉTOUR ?!</span></div>`,ombre='<div style="position:absolute;inset:0;background:linear-gradient(0deg,rgba(3,10,30,.8),transparent 34%)"></div>';
const M={a:map+ombre+routes()+avion(27,600,-97,0,14)+lab(pa,'PARIS',14,-94)+lab(la,'LOS ANGELES',-6,-112)+txt,
b:map+ombre+routes()+avion(24,620,-92,0,16)+lab(pa,'PARIS',14,-94)+txt};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1.5});for(const k in M){await p.setContent(`<style>${css}</style>${M[k]}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:`m_${k}.png`})}await b.close()})()
