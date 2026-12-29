const {geoOrthographic,geoMercator,geoPath}=require('d3-geo'),t=require('topojson-client'),fs=require('fs');
const {chromium}=require('playwright');
const w=require('world-atlas/countries-50m.json'),land=t.feature(w,w.objects.land);
const V={mer:'#17B3C1',terre:'#FFF0CC',trait:'#C49A5A',trou:'#FF3D1F',encre:'#0E1B3D',jaune:'#FFD23F',papier:'#FFF9EA'};
const defs=`<defs>
<filter id="fibre" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".55 .4" numOctaves="4" seed="9" result="n"/><feDiffuseLighting in="n" lighting-color="#fff" surfaceScale="1.1" diffuseConstant="1.05"><feDistantLight azimuth="225" elevation="58"/></feDiffuseLighting></filter>
<filter id="om" filterUnits="userSpaceOnUse" x="-100" y="-100" width="1000" height="1000"><feDropShadow dx="6" dy="10" stdDeviation="5" flood-color="#061024" flood-opacity=".45"/><feDropShadow dx="14" dy="28" stdDeviation="20" flood-color="#061024" flood-opacity=".5"/></filter>
<filter id="fl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="16"/></filter>
<filter id="dech" filterUnits="userSpaceOnUse" x="-50" y="-50" width="900" height="900"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="3" seed="3"/><feDisplacementMap in="SourceGraphic" scale="13" xChannelSelector="R" yChannelSelector="G"/></filter></defs>`;
const fib=`<g style="mix-blend-mode:multiply"><rect width="800" height="800" filter="url(#fibre)" opacity=".5"/></g>`;
const bg=c=>`<rect width="800" height="800" fill="${c}"/>`;
const map=(o,s=230,tr=[380,560])=>`<path d="${geoPath(geoMercator().scale(s).translate(tr))(land)}" fill="${V.terre}" stroke="${V.trait}" stroke-width="2" opacity="${o}"/>`;
function globe(x,y,r,sea,ld,rot=[-12,-12],b=14){const p=geoPath(geoOrthographic().rotate(rot).scale(r).translate([x,y]).clipAngle(90));
 return `<g filter="url(#om)"><circle cx="${x}" cy="${y}" r="${r+b}" fill="#fff"/><circle cx="${x}" cy="${y}" r="${r}" fill="${sea}"/><path d="${p(land)}" fill="${ld}"/></g>`}
// crochet du point d'interrogation, trait epais
const Q='M262 292 C262 150 360 108 424 108 C520 108 586 176 586 262 C586 380 418 372 418 500';
const crochet=(d,c,l,b=26)=>`<g filter="url(#om)"><g filter="url(#dech)"><path d="${d}" fill="none" stroke="#fff" stroke-width="${l+b}"/><path d="${d}" fill="none" stroke="${c}" stroke-width="${l}"/></g></g>`;
const S={
 a:()=>bg(V.mer)+map(.45)+fib+crochet(Q,V.jaune,112)+globe(418,640,78,V.encre,V.jaune),
 b:()=>bg(V.encre)+fib+crochet(Q,V.jaune,112)+globe(418,640,78,V.mer,V.terre),
 // loupe : le globe est la lentille
 c:()=>bg(V.jaune)+fib+`<g filter="url(#om)"><path d="M560 560L900 900" stroke="#fff" stroke-width="152"/><path d="M560 560L900 900" stroke="${V.trou}" stroke-width="122"/></g><g filter="url(#om)"><circle cx="370" cy="370" r="298" fill="#fff"/><circle cx="370" cy="370" r="282" fill="${V.encre}"/><circle cx="370" cy="370" r="238" fill="#fff"/></g>`+(()=>{const p=geoPath(geoOrthographic().rotate([-14,-18]).scale(228).translate([370,370]).clipAngle(90));return `<circle cx="370" cy="370" r="228" fill="${V.mer}"/><path d="${p(land)}" fill="${V.terre}" stroke="${V.trait}" stroke-width=".8"/><path d="M205 330A175 175 0 0 1 300 208" fill="none" stroke="#fff" stroke-width="24" stroke-linecap="round" opacity=".9"/>`})()+`<g style="mix-blend-mode:multiply"><rect width="800" height="800" filter="url(#fibre)" opacity=".25"/></g>`,
 // globe plein cadre, trou en ? dechire
 d:()=>{const p=geoPath(geoOrthographic().rotate([-10,-10]).scale(345).translate([400,400]).clipAngle(90));const q='M285 330 C285 215 350 180 408 180 C480 180 530 230 530 298 C530 390 402 385 402 485';
  return bg(V.encre)+`<circle cx="400" cy="400" r="362" fill="#fff"/><circle cx="400" cy="400" r="345" fill="${V.mer}"/><path d="${p(land)}" fill="${V.terre}"/>`+fib+crochet(q,V.trou,96,28)+`<g filter="url(#om)"><g filter="url(#dech)"><circle cx="402" cy="596" r="72" fill="#fff"/><circle cx="402" cy="596" r="58" fill="${V.trou}"/></g></g>`}};
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:800,height:800}});
for(const n in S){await p.setContent(`<style>*{margin:0}body{background:#000}</style><svg width="800" height="800">${defs}${S[n]()}</svg>`);await p.screenshot({path:n+'.png'})}
const im=n=>'data:image/png;base64,'+fs.readFileSync(n).toString('base64');
const old='data:image/jpeg;base64,'+fs.readFileSync('/root/.claude/uploads/5012b245-0b3a-58cf-aa80-594729900626/84df4769-image.jpg').toString('base64');
await p.setViewportSize({width:620,height:420});
const A=s=>`<div style="width:${s}px;height:${s}px;border-radius:50%;overflow:hidden;position:relative;display:inline-block"><img src="${old}" style="position:absolute;width:${900*s/168}px;left:${-35*s/168}px;top:${-227*s/168}px"></div>`;
const I=(n,s)=>`<img src="${im(n+'.png')}" style="width:${s}px;border-radius:50%">`;
await p.setContent(`<body style="margin:10px;background:#0f0f0f">`+[230,72,36].map(s=>`<div style="margin:14px">${A(s)}${["c"].map(n=>' '+I(n,s)).join(' ')}</div>`).join(''));
await p.screenshot({path:'planche.png'});await b.close()})();
