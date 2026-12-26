const {chromium}=require('playwright'),fs=require('fs'),p=require('path');const d=__dirname,B=f=>'data:image/'+(f.endsWith('png')?'png':'jpeg')+';base64,'+fs.readFileSync(p.join(d,f)).toString('base64');
const pol=p.join(d,'../../../miniatures/polices');const an=fs.readdirSync(pol).find(f=>/anton/i.test(f));
const css=`@font-face{font-family:Anton;src:url(data:font/ttf;base64,${fs.readFileSync(p.join(pol,an)).toString('base64')})}*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;position:relative;background:#120a1e;font-family:Anton}.a{position:absolute}.t{position:absolute;color:#fff;line-height:.98;white-space:nowrap;-webkit-text-stroke:14px #000;paint-order:stroke fill;text-shadow:0 8px 18px #000a}.j{color:#ffd23c}`;
const V=`<div class=a style="inset:0;background:radial-gradient(circle at 72% 46%,#b45be8 0,#6a2aa0 28%,#2c1150 62%,#10081c 100%)"></div>`;
const I=(f,l,t,w,x='')=>`<img class=a src="${B(f)}" style="left:${l}px;top:${t}px;width:${w}px;${x}">`;
const O='filter:drop-shadow(6px 0 0 #ffd23c) drop-shadow(-5px 0 0 #ffd23c) drop-shadow(0 5px 0 #ffd23c) drop-shadow(0 -5px 0 #ffd23c) drop-shadow(0 0 26px #ffd23c88);';
const N='filter:drop-shadow(0 0 2px #000) drop-shadow(10px 6px 34px #000d);';
const X=(t,l,y,s,c='j')=>`<div class="t ${c}" style="left:${l}px;top:${y}px;font-size:${s}px">${t}</div>`;
const demi=(l,t,w,p)=>`<div class=a style="left:0;top:0;width:1280px;height:720px;clip-path:inset(0 0 0 ${p}px)">${I('sil.png',l,t,w,O)}</div><div class=a style="left:0;top:0;width:1280px;height:720px;clip-path:inset(0 ${1280-p}px 0 0)">${I('face.png',l,t,w,N)}</div>`;
const L=`<div class=a style="left:640px;top:-60px;width:640px;height:860px;background:linear-gradient(180deg,#f1d6ff99,#d9a0ff22 85%);clip-path:polygon(54% 0,64% 0,104% 100%,8% 100%);filter:blur(9px)"></div>`;
const Q=(t,l,y,s)=>`<div class=a style="left:${l}px;top:${y}px;font-size:${s}px;background:#ffd23c;color:#0d0616;padding:2px 22px 6px;line-height:1.12;white-space:nowrap">${t}</div>`;
const Z=(l,t,w)=>I('micro.png',l,t,w,'filter:drop-shadow(0 0 16px #ffd23caa);');
const R=`<div class=a style="left:640px;top:610px;width:660px;height:170px;border-radius:50%;background:radial-gradient(closest-side,#f6dcffcc,#d9a0ff00)"></div>`;
const K={finale:V+L+R+Z(610,205,690)+I('face.png',-85,-40,760,N)+X('DISPARUE ?',640,18,146)};
(async()=>{const b=await chromium.launch(),g=await b.newPage({viewport:{width:1280,height:720}});for(const k of (process.argv[3]||Object.keys(K).join()).split(',')){await g.setContent(`<style>${css}</style>${K[k]}`);await g.waitForTimeout(300);await g.screenshot({path:p.join(process.argv[2],`mini_${k}.png`)})}await b.close()})()
