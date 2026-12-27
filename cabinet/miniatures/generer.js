// Miniatures d'essai du cabinet, 1280x720. usage : node generer.js [filtre] [dossier de sortie]
// Principe : un vrai objet énorme, une seule étiquette en carton qui porte les mots. Coin bas droit libre.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const D=__dirname,S=path.join(D,'sources');
const b=f=>`data:image/${f.endsWith('png')?'png':'jpeg'};base64,${fs.readFileSync(path.join(S,f)).toString('base64')}`;
const I=(f,w,x,y,s='')=>`<img src="${b(f)}" style="position:absolute;width:${w}px;left:${x}px;top:${y}px;${s}">`;
const O=(c,s='')=>`<div style="position:absolute;inset:0;background:${c};${s}"></div>`;
// étiquette : x, y (coin haut gauche), largeur, hauteur, angle, lignes [texte, taille, couleur], oeillet à gauche
const TAG=(x,y,w,h,r,l,col='#fffaf0')=>`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;transform:rotate(${r}deg);transform-origin:26px 50%;filter:drop-shadow(0 16px 14px #000a) drop-shadow(0 2px 2px #0008)">
<div style="position:absolute;inset:0;background:${col} url(${b('grain_carton.jpg')});background-blend-mode:multiply;clip-path:path('M ${h*.27} 0 H ${w-12} Q ${w} 0 ${w} 12 V ${h-12} Q ${w} ${h} ${w-12} ${h} H ${h*.27} L 0 ${h*.7} V ${h*.3} Z')"></div>
<div style="position:absolute;left:18px;top:${h/2-20}px;width:40px;height:40px;border-radius:50%;background:#1b1713;border:9px solid #b98a4e;box-sizing:border-box;box-shadow:0 1px 3px #0009"></div>
<div style="position:absolute;left:58px;right:8px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:center;line-height:1.06">${l.map(([t,s,c='#111'])=>`<div class="t" style="font-size:${s}px;color:${c}">${t}</div>`).join('')}</div></div>`;
// ficelle : chemin SVG
const FIC=(d,w=9)=>`<svg style="position:absolute;inset:0;filter:drop-shadow(0 5px 4px #0009)" width="1280" height="720"><path d="${d}" fill="none" stroke="#7d5a30" stroke-width="${w}" stroke-linecap="round"/><path d="${d}" fill="none" stroke="#e2bd86" stroke-width="${w-3}" stroke-dasharray="7 5" stroke-linecap="butt"/></svg>`;
const M=require('./modeles.js')({I,O,TAG,FIC,b});
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1280,height:720}});const font=fs.readFileSync(path.join(S,'Anton-Regular.ttf')).toString('base64');
const out=process.argv[3]||D;
for(const [n,h] of Object.entries(M)){if(process.argv[2]&&!n.includes(process.argv[2]))continue;
await p.setContent(`<style>@font-face{font-family:A;src:url(data:font/ttf;base64,${font})}*{margin:0}body{width:1280px;height:720px;overflow:hidden;position:relative;background:#000;font-family:A;white-space:nowrap}</style>${h}`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(120);
const w=await p.evaluate(()=>[...document.querySelectorAll('.t')].filter(e=>e.scrollWidth>e.parentElement.clientWidth+1).map(e=>e.textContent));if(w.length)console.log(n,'déborde',w);
await p.screenshot({path:path.join(out,n+'.jpg'),type:'jpeg',quality:88})}await br.close()})();
