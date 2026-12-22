// Miniatures V09. usage : node faire.js (depuis miniatures/)
const {chromium}=require('playwright'),fs=require('fs');
const b=f=>`data:image/jpeg;base64,${fs.readFileSync(f).toString('base64')}`;
const P=(f,w,x,y,s='saturate(1.35) contrast(1.12) brightness(1.06)',e='')=>`<img src="${b(f)}" style="position:absolute;width:${w}px;left:${x}px;top:${y}px;filter:${s};${e}">`;
const O=c=>`<div style="position:absolute;inset:0;background:${c}"></div>`;
const T=(x,y,l)=>`<div style="position:absolute;left:${x}px;top:${y}px">${l.map(([t,s,c='j'])=>`<div class="${c}" style="font-size:${s}px">${t}</div>`).join('')}</div>`;
const G='linear-gradient(90deg,rgba(0,0,0,.9) 0,rgba(0,0,0,.62) 40%,transparent 60%)';
const FL='blur(9px) saturate(1.2) brightness(1.02)';
const POLY='polygon(16.9% 21.3%,84.4% 21.9%,86.6% 91.4%,19.5% 96.8%,15.2% 93.3%)';
const sac=(w,x,y,r)=>`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w}px;transform:rotate(${r}deg);filter:drop-shadow(0 18px 22px #000b)"><img src="${b('src_sac.jpg')}" style="position:absolute;width:100%;clip-path:${POLY};filter:saturate(1.25) contrast(1.08)"><svg viewBox="0 0 100 100" style="position:absolute;inset:0" fill="none" stroke="#fff" stroke-width="1.5"><path d="M39 21.8C38 11 40 6.5 46 6.2C53 6 56 11 57 21.8"/><path d="M34 21.6C34 9 36 5 43 4.6"/></svg></div>`;
const G2='linear-gradient(90deg,rgba(0,0,0,.86) 0,rgba(0,0,0,.6) 40%,transparent 64%)';
const M={
 'V09-miniature-A':P('src_70.jpg',1500,-110,-60,FL)+O(G2)+sac(800,560,-62,5)+T(45,120,[['QUI',215,'b'],['PAIE ?',215],['LA PREUVE',88,'r']]),
 'V09-miniature-B':P('src_entrepot.jpg',1500,-60,-60,'saturate(1.35) contrast(1.12) brightness(1.12)')+O(G2)+T(45,130,[['LE VRAI',185,'b'],['GAGNANT',185],['DES INVENDUS',84,'r']]),
 'V09-miniature-C':P('src_70.jpg',1500,-110,-60,FL)+O(G2)+`<img src="${b('src_tag.jpg')}" style="position:absolute;width:400px;left:765px;top:45px;transform:rotate(7deg);border-radius:14px;filter:drop-shadow(0 18px 22px #000b) saturate(1.2)">`+T(45,120,[['IL RESTE',165,'b'],['2,84 €',255],['AU MAGASIN',84,'r']]),
};
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1280,height:720}});const font=fs.readFileSync('../../../miniatures/polices/Anton-Regular.ttf').toString('base64');
for(const [n,h] of Object.entries(M)){await p.setContent(`<style>@font-face{font-family:A;src:url(data:font/ttf;base64,${font})}*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;position:relative;background:#000;font-family:A;white-space:nowrap}
.j,.b{line-height:1.08;-webkit-text-stroke:14px #000;paint-order:stroke fill;filter:drop-shadow(0 6px 8px #000c)}.j{color:#ffde00}.b{color:#fff}.r{display:table;background:#e8141c;color:#fff;line-height:1.1;padding:4px 20px 8px;margin-top:14px;box-shadow:0 6px 14px #0009}</style>${h}`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:n+'.jpg',type:'jpeg',quality:93})}await br.close()})()
