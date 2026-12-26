const {chromium}=require('playwright'),fs=require('fs');const T=process.argv[2]||'3';
const b64=f=>'data:image/jpeg;base64,'+fs.readFileSync(f).toString('base64');
const font=w=>`@font-face{font-family:P;font-weight:${w[1]};src:url(data:font/ttf;base64,${fs.readFileSync('../../fabrique/polices/Poppins-'+w[0]+'.ttf').toString('base64')})}`;
const F=[['Black',900],['SemiBold',600]].map(font).join('');
const vin=(s,l)=>`<div style="position:relative;width:${s}px;height:${s}px;border-radius:50%;background:conic-gradient(from 20deg,#0b0a0d,#4a4450 8%,#0b0a0d 17%,#0b0a0d 48%,#5a525e 57%,#0b0a0d 67%,#0b0a0d)"><div style="position:absolute;inset:0;border-radius:50%;background:repeating-radial-gradient(circle,rgba(0,0,0,.55) 0 ${s*.004}px,rgba(255,255,255,.05) ${s*.005}px ${s*.009}px)"></div><div style="position:absolute;inset:${s*.2}px;border-radius:50%;background:radial-gradient(circle at 50% 38%,#ffd75e,#ff9a2e 45%,#e8461f 100%);box-shadow:0 0 ${s*.09}px rgba(255,140,40,.75);display:grid;place-items:center">${l}</div></div>`;
(async()=>{const b=await chromium.launch();
let p=await b.newPage({viewport:{width:800,height:800}});
await p.setContent(`<style>${F}body{margin:0;background:#120c16;width:800px;height:800px;display:grid;place-items:center}</style>${vin(780,'<span style="font:900 400px/1 P;color:#160d14;transform:translateY(6px)">S</span>')}`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'avatar.png'});
p=await b.newPage({viewport:{width:2560,height:1440}});
await p.setContent(`<style>${F}body{margin:0;width:2560px;height:1440px;background:#07030f;position:relative;overflow:hidden}
.i{position:absolute;right:400px;top:300px;width:1760px;height:990px;background:url(${b64('c'+T+'.jpg')}) center/cover;-webkit-mask:linear-gradient(90deg,transparent 30%,#000 55%,#000 88%,transparent),linear-gradient(#0000,#000 15%,#000 80%,#0000);-webkit-mask-composite:source-in}
.t{position:absolute;left:547px;top:553px;color:#fff}h1{font:900 168px/1 P;margin:0;color:#ff9a2e;letter-spacing:.01em}p{font:600 43px/1.3 P;margin:14px 0 0}small{font:600 31px/1 P;color:#ffd0a0;display:block;margin-top:18px}</style>
<div class=i></div><div class=t><h1>SOLEYO</h1><p>Vous connaissez la chanson.<br>Pas ce qu'elle cache.</p><small>Mercredi et dimanche, 19 h</small></div>`);
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'banniere.jpg',type:'jpeg',quality:93});await b.close()})()
