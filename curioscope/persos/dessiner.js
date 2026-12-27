// Lou et Globi, redessinés d'après les anciennes miniatures de CurioScope. usage : node dessiner.js  -> PNG transparents
const {chromium}=require('playwright'),path=require('path');
const O='#2b1410';
const oeil=(x,y,r,m,dx=0)=>m==='clos'?`<path d="M${x-r*.8} ${y+4} q${r*.8} ${-r*.95} ${r*1.6} 0" fill="none" stroke="${O}" stroke-width="7" stroke-linecap="round"/>`
 :`<ellipse cx="${x}" cy="${y}" rx="${r*.82}" ry="${r}" fill="#fff" stroke="${O}" stroke-width="5"/><circle cx="${x+dx}" cy="${y+3}" r="${r*.52}" fill="#4a2413"/><circle cx="${x+dx}" cy="${y+3}" r="${r*.3}" fill="#160a06"/><circle cx="${x+dx+r*.2}" cy="${y-r*.2}" r="${r*.18}" fill="#fff"/>`;
const bouche=(x,y,s,m)=>({ferme:`<path d="M${x-26*s} ${y} q${26*s} ${24*s} ${52*s} 0" fill="none" stroke="${O}" stroke-width="7" stroke-linecap="round"/>`,
 ouvert:`<path d="M${x-28*s} ${y-6*s} q${28*s} ${-6*s} ${56*s} 0 q${-4*s} ${44*s} ${-28*s} ${44*s} q${-24*s} 0 ${-28*s} ${-44*s}z" fill="#6d1a1f" stroke="${O}" stroke-width="6" stroke-linejoin="round"/><path d="M${x-22*s} ${y-5*s} q${22*s} ${-4*s} ${44*s} 0 l${-2*s} ${9*s} h${-40*s}z" fill="#fff"/><path d="M${x-15*s} ${y+28*s} q${15*s} ${-15*s} ${30*s} 0 q${-15*s} ${14*s} ${-30*s} 0" fill="#e8737a"/>`,
 mi:`<ellipse cx="${x}" cy="${y+5*s}" rx="${15*s}" ry="${12*s}" fill="#6d1a1f" stroke="${O}" stroke-width="6"/>`})[m];
const boucles=(pts)=>pts.map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}"/>`).join('');
const masse=[[300,190,95],[210,215,80],[395,215,80],[150,290,72],[455,290,72],[300,140,75],[230,150,66],[372,150,66],[118,372,70],[486,372,70],[130,446,58],[476,446,58],[172,480,44],[434,480,44]];
function lou(y,b){return `<svg xmlns="http://www.w3.org/2000/svg" width="620" height="900" viewBox="0 0 620 900"><defs>
<linearGradient id="v" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9be4ff"/><stop offset="1" stop-color="#2f8fd8"/></linearGradient>
<linearGradient id="j" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9a33"/><stop offset="1" stop-color="#ee7a14"/></linearGradient></defs>
<g fill="#5a2712" stroke="${O}" stroke-width="12">${boucles(masse)}</g><g fill="#6e3217">${boucles(masse)}</g>
<g fill="none" stroke="#8d4a26" stroke-width="7" stroke-linecap="round"><path d="M95 360 q18-34 46-22"/><path d="M462 342 q34-10 46 26"/><path d="M112 440 q20-22 40-8"/><path d="M462 432 q22-10 36 14"/><path d="M180 180 q26-34 60-20"/><path d="M366 150 q36-8 50 26"/><path d="M280 98 q22-16 48-2"/></g>
<path d="M262 520 h84 v80 h-84z" fill="#d18f66" stroke="${O}" stroke-width="6"/>
<path d="M120 900 q0-240 90-290 q50-24 92-24 q46 0 96 24 q92 50 92 290z" fill="#fff3dc" stroke="${O}" stroke-width="7"/>
<path d="M222 604 q80 74 164 0 l-20-22 q-62 40-124 0z" fill="#f4dfba" stroke="${O}" stroke-width="5"/>
<path d="M92 900 q-10-236 116-292 q26-12 34 0 q-10 120 12 292z" fill="url(#j)" stroke="${O}" stroke-width="7"/><path d="M518 900 q10-236-116-292 q-26-12-34 0 q10 120-12 292z" fill="url(#j)" stroke="${O}" stroke-width="7"/>
<path d="M152 900 q-6-120 22-176 M458 900 q6-120-22-176" fill="none" stroke="#b9560a" stroke-width="6"/><path d="M236 612 q-10 110 8 288 M374 612 q10 110-8 288" fill="none" stroke="#b9560a" stroke-width="5" stroke-dasharray="14 10"/>
<rect x="394" y="792" width="72" height="62" rx="9" fill="#f58a22" stroke="#b9560a" stroke-width="5"/><path d="M394 812 h72" stroke="#b9560a" stroke-width="5"/>
<g transform="translate(200 768)"><circle r="33" fill="#ffd23f" stroke="${O}" stroke-width="6"/><circle r="22" fill="#fff8e2" stroke="#c99a10" stroke-width="3"/><path d="M0-17 L6 0 L0 17 L-6 0z" fill="#e23c32" transform="rotate(35)"/><circle r="4" fill="${O}"/></g>
<circle cx="172" cy="408" r="25" fill="#e3a57b" stroke="${O}" stroke-width="6"/><circle cx="432" cy="408" r="25" fill="#e3a57b" stroke="${O}" stroke-width="6"/><circle cx="166" cy="446" r="12" fill="#ffd23f" stroke="${O}" stroke-width="4"/><circle cx="438" cy="446" r="12" fill="#ffd23f" stroke="${O}" stroke-width="4"/>
<path d="M176 340 q0-104 126-104 q126 0 126 104 v64 q0 138-126 138 q-126 0-126-138z" fill="#eab088" stroke="${O}" stroke-width="7"/>
<g fill="#6e3217">${boucles([[208,280,36],[258,262,38],[312,256,36],[362,264,38],[400,290,32]])}</g>
<ellipse cx="216" cy="446" rx="29" ry="18" fill="#f08c86" opacity=".6"/><ellipse cx="388" cy="446" rx="29" ry="18" fill="#f08c86" opacity=".6"/>
${oeil(246,400,38,y,2)}${oeil(358,400,38,y,-2)}<path d="M210 344 q32-24 66-6 M328 338 q34-18 66 6" fill="none" stroke="#4b200f" stroke-width="13" stroke-linecap="round"/>
<path d="M296 430 q8 12 16 0" fill="none" stroke="#b9714c" stroke-width="7" stroke-linecap="round"/>${bouche(302,474,1,b)}
<path d="M112 262 q190-104 380 0" fill="none" stroke="${O}" stroke-width="46"/><path d="M112 262 q190-104 380 0" fill="none" stroke="#7b4a26" stroke-width="34"/>
<g stroke="${O}" stroke-width="7"><ellipse cx="234" cy="214" rx="66" ry="53" fill="#d9a441"/><ellipse cx="370" cy="214" rx="66" ry="53" fill="#d9a441"/><rect x="290" y="202" width="24" height="20" fill="#b07c22"/></g>
<ellipse cx="234" cy="214" rx="49" ry="38" fill="url(#v)" stroke="${O}" stroke-width="5"/><ellipse cx="370" cy="214" rx="49" ry="38" fill="url(#v)" stroke="${O}" stroke-width="5"/><path d="M204 208 l26-24 M340 208 l26-24" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".85"/></svg>`}
function globi(y,b){return `<svg xmlns="http://www.w3.org/2000/svg" width="460" height="460" viewBox="0 0 460 460"><defs><radialGradient id="g" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#7cc8ff"/><stop offset=".6" stop-color="#3b8fd6"/><stop offset="1" stop-color="#1f5fa8"/></radialGradient><clipPath id="c"><circle cx="230" cy="220" r="162"/></clipPath></defs>
<path d="M24 250 a214 62 -14 0 1 400 -86" fill="none" stroke="${O}" stroke-width="30" stroke-linecap="round"/><path d="M24 250 a214 62 -14 0 1 400 -86" fill="none" stroke="#e0ad1e" stroke-width="17" stroke-linecap="round"/>
<circle cx="230" cy="220" r="166" fill="url(#g)" stroke="${O}" stroke-width="9"/>
<g clip-path="url(#c)" fill="#5cbf5a" stroke="#2f8a3e" stroke-width="5"><path d="M50 130 q50-80 116-74 q30 14 4 40 q-34 14-30 44 q-22 34-54 26 q-24-6-36-36z"/><path d="M252 48 q70-6 116 48 q30 40 28 86 q-34 14-50-14 q-34-8-40-38 q-40-10-54-44z"/><path d="M70 300 q44-22 74 10 q14 36-14 74 q-60-22-60-84z"/><path d="M296 316 q50-26 92-10 q-14 62-72 78 q-40-26-20-68z"/></g>
<path d="M114 130 q28-46 74-56" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".6"/>
<ellipse cx="138" cy="250" rx="24" ry="14" fill="#ff9aa0" opacity=".6"/><ellipse cx="322" cy="250" rx="24" ry="14" fill="#ff9aa0" opacity=".6"/>
${oeil(180,204,42,y,3)}${oeil(280,204,42,y,-3)}${bouche(230,270,1.05,b)}
<path d="M24 250 q8 78 170 84 q190-6 240-116 q8-34-10-54" fill="none" stroke="${O}" stroke-width="30" stroke-linecap="round"/><path d="M24 250 q8 78 170 84 q190-6 240-116 q8-34-10-54" fill="none" stroke="#ffd23f" stroke-width="17" stroke-linecap="round"/></svg>`}
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:640,height:920},deviceScaleFactor:1.5});
for(const [n,f] of [['lou',lou],['globi',globi]]) for(const y of ['ouvert','clos']) for(const b of ['ferme','mi','ouvert']){await p.setContent(`<body style="margin:0;background:transparent">${f(y,b)}`);await (await p.$('svg')).screenshot({path:path.join(__dirname,`${n}_${y}_${b}.png`),omitBackground:true})}
await br.close()})()
