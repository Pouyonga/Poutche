// miniature : node generer.js (écrit mini_*.png) ; portraits : Nationalmuseum, Stockholm (domaine public)
const {chromium}=require('playwright'),fs=require('fs');const b64=f=>fs.readFileSync(f).toString('base64');const PO='/home/user/Poutche/miniatures/polices/';
const an=fs.readdirSync(PO).find(f=>/anton/i.test(f));const A='/home/user/Poutche/curioscope/C04_cafe_the/assets/';
const css=`@font-face{font-family:A;src:url(data:font/ttf;base64,${b64(PO+an)})}*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;position:relative;font-family:A;background:#123}`;
const u=(f)=>`data:image/jpeg;base64,${b64(f)}`;const N='/tmp/claude-0/s/197924899783/scratchpad/an/';const p64=f=>`data:image/png;base64,${b64(f)}`;const C=u(N+'hd4/roi.jpg'),TH=p64(N+'tea4.png'),CF=p64(N+'cof4.png');
const st='-webkit-text-stroke:14px #0b0b0f;paint-order:stroke fill;';
const im=(src,l,t,w,f='',cl='')=>`<img src="${src}" style="position:absolute;left:${l}px;top:${t}px;width:${w}px;filter:${f};clip-path:${cl||'none'}">`;
const pan=(l,w,cl,inner)=>`<div style="position:absolute;left:${l}px;top:0;width:${w}px;height:720px;overflow:hidden;clip-path:${cl}">${inner}</div>`;
const tx=(l,t,s,c,x,ex='')=>`<div style="position:absolute;left:${l}px;top:${t}px;font-size:${s}px;line-height:1.12;color:${c};white-space:nowrap;${st}${ex}">${x}</div>`;
const V='saturate(1.35) brightness(1.18) contrast(1.05)';
const bord='<svg style="position:absolute;inset:0" viewBox="0 0 1280 720"><path d="M452 -5L372 725M828 -5L908 725" stroke="#fff" stroke-width="9"/></svg>';
const fond=pan(0,455,'polygon(0 0,100% 0,82% 100%,0 100%)',im(CF,-655,-190,1700,V))+pan(825,455,'polygon(0 0,100% 0,100% 100%,18% 100%)',im(TH,-508,-190,1640,V))+pan(372,536,'polygon(15% 0,85% 0,100% 100%,0 100%)',im(C,-385,-250,1330,'brightness(1.4) contrast(1.1) saturate(1.3)'))+bord;
const M={
a:fond+tx(28,522,178,'#fff','IL AVAIT <span style="color:#FFD23F">TORT !</span>'),
b:fond+tx(28,522,178,'#fff','LEQUEL <span style="color:#FFD23F">GAGNE ?</span>')};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1.5});for(const k in M){await p.setContent(`<style>${css}</style>${M[k]}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:`mini_${k}.png`})}await b.close()})()
