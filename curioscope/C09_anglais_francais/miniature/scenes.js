const M=require('./final.js');const {geoMercator,geoPath,F,by,V,R,papier,trou,carte,piece,svg,et,vig,gros}=M;
const BL='#1F3FBF',RO='#E1261C';
const gb0=gros(by('United Kingdom'),30),gb={type:'Feature',geometry:{type:'MultiPolygon',coordinates:[gb0.geometry.coordinates.slice().sort((a,b)=>b[0].length-a[0].length)[0]]}};
// A : la Grande-Bretagne en bleu blanc rouge, sortie de la carte
function A(S,cx,cy,r,lab,o={}){const pr=geoMercator().scale(S).center([-2.6,54.6]).translate([cx,cy]).angle(o.a||0),p=geoPath(pr),d=p(gb),b=p.bounds(gb),w=(b[1][0]-b[0][0])/3;
 const st=`<clipPath id="g"><path d="${d}"/></clipPath>`;const bande=`<g clip-path="url(#g)"><rect x="${b[0][0]}" y="-200" width="${w}" height="1200" fill="${BL}"/><rect x="${b[0][0]+w}" y="-200" width="${w}" height="1200" fill="#fff"/><rect x="${b[0][0]+2*w}" y="-200" width="${w+9}" height="1200" fill="${RO}"/></g>`;
 return svg(st+R(`fill="${V.mer}"`)+carte(p,{'France':o.fr||V.terre})+papier()+`<g transform="${r}">`+piece(d,'#fff','',14)+bande+`<path d="${d}" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="round"/></g>`+vig)+lab}
// C : le drapeau britannique déchiré, le drapeau français dessous
const uj=(x,y,w,h)=>`<svg x="${x}" y="${y}" width="${w}" height="${h}" viewBox="0 0 60 30" preserveAspectRatio="none"><clipPath id="q"><path d="M30,15h30v15zv15h-30zh-30v-15zv-15h30z"/></clipPath><rect width="60" height="30" fill="#012169"/><path d="M0,0L60,30M60,0L0,30" stroke="#fff" stroke-width="6"/><path d="M0,0L60,30M60,0L0,30" clip-path="url(#q)" stroke="#D8122B" stroke-width="4"/><path d="M30,0V30M0,15H60" stroke="#fff" stroke-width="10"/><path d="M30,0V30M0,15H60" stroke="#D8122B" stroke-width="6"/></svg>`;
function C(lab,pts,o={}){const P='M'+pts.map(q=>q.join()).join('L')+'Z';
 return svg(`<rect width="430" height="720" fill="${BL}"/><rect x="427" width="427" height="720" fill="#fff"/><rect x="853" width="430" height="720" fill="${RO}"/>`+papier([])+
 `<g transform="${o.t||''}"><g filter="url(#om)"><path d="${P}" fill="#fff" filter="url(#dech)"/></g><mask id="m"><path d="${P}" fill="#fff" stroke="#000" stroke-width="22" filter="url(#dech)"/></mask><g mask="url(#m)">${uj(-60,-40,1400,800)}${papier()}</g></g>`+vig)+lab}
// B : l'étiquette du mot, cousue
const B=()=>svg(R(`fill="${V.mer}"`)+papier())+et(60,40,300,'BUDGET',-3)+et(330,360,190,'<b>BOUGETTE</b>',3,`background:${V.jaune}`);
// D : une bulle (la langue) : drapeau britannique déchiré, drapeau français dessous
function D(lab,o={}){const b='M150 60H1130Q1220 60 1220 150V480Q1220 570 1130 570H470L300 700L330 570H150Q60 570 60 480V150Q60 60 150 60Z';
 const pts=o.pts||[[-100,-100],[1400,-100],[1400,60],[1010,190],[700,300],[380,370],[-100,520]],P='M'+pts.map(q=>q.join()).join('L')+'Z';
 return svg(`<clipPath id="b"><path d="${b}"/></clipPath>`+R(`fill="${o.fond||V.mer}"`)+papier()+`<g filter="url(#om)"><path d="${b}" fill="#fff" stroke="#fff" stroke-width="22" stroke-linejoin="round"/></g><g clip-path="url(#b)"><rect width="450" height="720" fill="${BL}"/><rect x="450" width="390" height="720" fill="#fff"/><rect x="840" width="450" height="720" fill="${RO}"/>${papier([])}<g filter="url(#om)"><path d="${P}" fill="#fff" filter="url(#dech)"/></g><mask id="m"><path d="${P}" fill="#fff" stroke="#000" stroke-width="22" filter="url(#dech)"/></mask><g mask="url(#m)">${uj(60,60,1160,510)}${papier([])}</g></g>`+vig)+lab}
module.exports={
 c3:()=>C(et(150,268,190,'MADE IN <b>FRANCE</b>',-3),[[-100,-100],[1400,-100],[1400,150],[1000,240],[700,350],[330,420],[-100,560]]),
 d1:()=>D(et(130,420,175,'MADE IN <b>FRANCE</b>',-3)),
 d2:()=>D(et(130,420,175,'MADE IN <b>FRANCE</b>',-3),{fond:V.jaune}),
 d3:()=>D(et(24,556,150,'MADE IN <b>FRANCE</b>',-2),{fond:V.jaune}),
 a1:()=>A(2650,700,385,'',et(24,24,150,'MADE IN<br><b>FRANCE</b>')),
 a2:()=>A(2800,790,400,'rotate(6 790 380)',et(24,40,165,'MADE IN<br><b>FRANCE</b>')),
 c1:()=>C(et(60,250,185,'MADE IN <b>FRANCE</b>',-3),[[-100,-100],[760,-100],[700,120],[770,300],[690,480],[750,820],[-100,820]]),
 c2:()=>C(et(24,560,130,'MADE IN <b>FRANCE</b>',-2),[[-100,-100],[1400,-100],[1400,60],[1000,170],[700,330],[330,420],[-100,560]]),
 b1:B};
