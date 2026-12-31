// Miniature v3 : la même Chine, nuit à l'ouest, jour à l'est, 9 h partout. node v3.js <dossier de sortie> [noms]
const M=require('./v2_final.js');const {geoMercator,geoPath,F,by,V,css,R,papier,carte,svg,et,vig,gros}=M;
const {chromium}=require('playwright');
const N='#14205C',N2='#0B1440';
function base(o){const pr=geoMercator().scale(o.S).center([103.5,36.8]).translate(o.t),p=geoPath(pr),d=p(gros(by('China'),12));console.log('chine',p.bounds(by('China')),'kachgar',pr([75.99,39.47]),'pekin',pr([116.4,39.9]));
 const X=o.x,cut=`M${X+70} -200L${X+20} 180L${X+45} 300L${X-10} 470L${X-60} 920`,g=cut+'L-300 920L-300 -200Z';
 const et5=(x,y,r)=>`<path transform="translate(${x} ${y})" d="M0 ${-r}L${r*.24} ${-r*.24}L${r} 0L${r*.24} ${r*.24}L0 ${r}L${-r*.24} ${r*.24}L${-r} 0L${-r*.24} ${-r*.24}Z" fill="#FFF3C4"/>`;
 const lune=`<g filter="url(#om)" transform="translate(${o.l}) scale(${o.lk||1})"><path d="M30 -78A80 80 0 1 0 78 34A64 64 0 0 1 30 -78Z" fill="#FFF3C4" stroke="#fff" stroke-width="7" stroke-linejoin="round"/></g>`;
 const ray=[...Array(12)].map((_,i)=>`<path d="M-14 -78L0 -118L14 -78Z" transform="rotate(${i*30})" fill="#FF7A1A" stroke="#fff" stroke-width="7" stroke-linejoin="round" paint-order="stroke"/>`).join('');
 const sol=`<g filter="url(#om)" transform="translate(${o.s}) scale(${o.sk||1})">${ray}<circle r="66" fill="#FF7A1A" stroke="#fff" stroke-width="7"/></g>`;
 const h=(x,y,c,s=o.h)=>`<text x="${x}" y="${y}" font-size="${s}" fill="${c}" text-anchor="middle" letter-spacing="-6">9<tspan dx="16">H</tspan></text>`;
 return svg(`<clipPath id="g"><path d="${g}"/></clipPath><clipPath id="c"><path d="${d}"/></clipPath>`+R(`fill="${V.mer}"`)+`<g opacity=".38">${carte(p)}</g>`
 +`<g clip-path="url(#g)">${R(`fill="${N2}" opacity=".90"`)}</g>`+papier()
 +(o.et||[]).map(a=>et5(...a)).join('')
 +`<g filter="url(#om)"><path d="${d}" fill="#FFD02B" stroke="#fff" stroke-width="14" stroke-linejoin="round" paint-order="stroke"/></g><g clip-path="url(#c)"><g clip-path="url(#g)">${R(`fill="${o.n||'#2B3FA8'}"`)}</g><path d="${cut}" fill="none" stroke="#fff" stroke-width="8"/><g style="mix-blend-mode:multiply">${R('filter="url(#fibre)" opacity=".16"')}</g></g>`
 +lune+sol+h(...o.a,'#fff')+h(...o.b,V.encre)+vig)+(o.lab||'')}
const o1={S:940,t:[668,372],x:600,l:'105 118',s:'1160 560',sk:1.1,h:285,a:[362,452],b:[815,482],n:'#2F49C9',et:[[60,300,16],[215,60,18],[470,70,14],[70,480,14],[200,640,20],[430,680,13]]};
const S={f:()=>base({...o1,S:850,t:[655,372],x:600,h:258,a:[432,437],b:[768,474],s:'1136 440',sk:1.08,et:[[60,300,16],[215,60,18],[470,60,14],[70,480,14]],lab:et(24,574,120,'MÊME PAYS',-2,`background:${V.papier}`)})};
(async()=>{const o=process.argv[2],b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1.5});
for(const n of process.argv.length>3?process.argv.slice(3):Object.keys(S)){await p.setContent(css+S[n]());await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${o}/v3_${n}.png`})}await b.close()})();
