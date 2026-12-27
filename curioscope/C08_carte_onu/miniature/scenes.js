const M=require('./final.js');const {geoMercator,geoPath,F,by,V,R,papier,trou,carte,piece,svg,et,vig,gros,af,vrai}=M;
const gl=gros(by('Greenland'),60);
function monde(S,x,avecAf,lab){const pr=geoMercator().scale(S).center([-41,73]).translate([x,300]),p=geoPath(pr),d=p(gl);const h=p.bounds(gl),cx=(h[0][0]+h[1][0])/2,cy=(h[0][1]+h[1][1])/2;
 const g=vrai(gl,S,cx,cy-10),a=vrai(af,S,x+640,370);console.log('trou',h,'aire trou/piece',p.area(gl)/g.a,'afrique/piece',a.a/g.a,a.b);
 return svg(R(`fill="${V.mer}"`)+carte(p)+papier()+trou(d,'t')+(avecAf?piece(a.d,V.jaune):'')+piece(g.d,avecAf?V.jaune:V.papier,'',8)+vig)+lab}
const by2=n=>by(n);
function japon(S,cen,ang,gap,lab,col){const pr=geoMercator().scale(S).center(cen).angle(ang).translate([640,360]),p=geoPath(pr);const jp=gros(by('Japan'),12);
 const A=pr([137.86,37.04]),B=pr([138.6,35.1]);const bolt=[[A[0]+150,-220],[A[0]-20,A[1]-60],[A[0]+45,A[1]-45],[B[0]-15,B[1]+50],[B[0]+55,B[1]+65],[B[0]-110,960]];console.log(A,B);
 const L=[[-400,-220],...bolt,[-400,960]],Ri=[[1700,-220],...bolt,[1700,960]];const P=a=>'M'+a.map(q=>q.join()).join('L')+'Z';
 const m=c=>R(`fill="${V.mer}"`)+carte(p)+`<path d="${p(jp)}" fill="${c}" stroke="#fff" stroke-width="8" paint-order="stroke" stroke-linejoin="round"/>`+papier([]);
 const bout=(q,id,c,tr)=>`<g transform="${tr}"><g filter="url(#om)"><path d="${P(q)}" fill="#fff" filter="url(#dech)"/></g><mask id="${id}"><path d="${P(q)}" fill="#fff" stroke="#000" stroke-width="16" filter="url(#dech)"/></mask><g mask="url(#${id})">${m(c)}</g></g>`;
 return svg(R(`fill="${V.trou}"`)+bout(L,'ml',col[0],`translate(${-gap} 0) rotate(3 640 720)`.replace('rotate(3','rotate(-3'))+bout(Ri,'mr',col[1],`translate(${gap} 0) rotate(3 640 720)`)+vig)+lab}
const faux=['bal n. m. Réunion où l’on danse, le soir, dans une salle ou sur une place.','fête n. f. Moment de joie partagé avec des amis, de la musique et un repas.','rire v. Montrer sa gaieté par un mouvement de la bouche et par des sons.','danser v. Bouger son corps en suivant le rythme d’une musique.','joie n. f. Sentiment vif de plaisir, de bonheur ou de satisfaction.','soir n. m. Fin du jour, moment qui vient avant la nuit.'];
function page(){let h='';for(let c=0;c<3;c++){h+=`<div style="position:absolute;left:${40+c*420}px;top:-30px;width:380px;font:400 30px/1.32 'DejaVu Serif',serif;font-stretch:normal;color:#2a2118;text-align:justify">${[...Array(12)].map((_,i)=>{const s=faux[(i+c*2)%6],k=s.indexOf(' ');return `<p style="margin-bottom:12px"><b>${s.slice(0,k)}</b>${s.slice(k)}</p>`}).join('')}</div>`}return `<div style="position:absolute;inset:0;background:#F6E7C1;overflow:hidden"><div style="filter:blur(1px);opacity:.62">${h}</div></div>`}
const T=(s,y,x)=>`<text x="640" y="${y}" font-size="${s}" text-anchor="middle" textLength="1200" lengthAdjust="spacingAndGlyphs" ${x}>S’ENJAILLER</text>`;
function abiLettres(cols){const s=330,y=430;return page()+svg(papier([])+`<clipPath id="m">${T(s,y,'')}</clipPath>`+T(s,y,'fill="none" stroke="#fff" stroke-width="16" stroke-linejoin="round"')+`<g clip-path="url(#m)">${cols}<g transform="translate(12 18)">${T(s,y,'fill="none" stroke="#2b0a00" stroke-width="22" opacity=".6" filter="url(#fl)"')}</g></g>`+vig)+et(30,535,150,'NÉ À <b>ABIDJAN</b>')}
function abiBande(){return page()+svg(papier([])+`<g filter="url(#dech)"><rect x="20" y="215" width="1240" height="300" fill="#fff"/></g><g filter="url(#dech)"><rect x="30" y="225" width="1220" height="280" fill="${V.trou}"/></g><rect x="30" y="225" width="1220" height="70" fill="#5a0a00" opacity=".6" filter="url(#fl)"/><g transform="translate(0 -95) rotate(-5 640 360)" filter="url(#om)"><g filter="url(#dech)"><rect x="10" y="225" width="1260" height="280" fill="${V.papier}"/></g>${T(300,472,`fill="${V.encre}"`)}</g>`+vig)+et(30,545,140,'NÉ À ABIDJAN',-2,`background:${V.jaune}`)}

function monde2(S,x,cAf,cP,yA,lab,fl=''){const pr=geoMercator().scale(S).center([-41,73]).translate([x,318]),p=geoPath(pr),d=p(gl),h=p.bounds(gl),cx=(h[0][0]+h[1][0])/2-6,cy=(h[0][1]+h[1][1])/2+8;
 const g=vrai(gl,S,cx,cy),a=vrai(af,S,985,yA);console.log('trou',h,'rapports',p.area(gl)/g.a,a.a/g.a,a.b);
 return svg(R(`fill="${V.mer}"`)+carte(p)+papier()+trou(d,'t')+piece(a.d,cAf)+piece(g.d,cP,'',9)+fl+vig)+lab}
// eclair : bords gauche et droit distincts, pointe en bas ; Honshu coupe a la vraie frontiere (Itoigawa - Fuji-gawa)
function japon2(S,cen,ang,tr,g,o){const pr=geoMercator().scale(S).center(cen).angle(ang).translate(tr),p=geoPath(pr),jp=gros(by('Japan'),12);
 const A=pr([137.86,37.04]),B=pr([138.6,35.1]);console.log('frontiere',A,B);const P=a=>'M'+a.map(q=>q.join()).join('L')+'Z';
 // reperes : ligne centrale c(y) passant par A et B
 const ya=A[1],yb=B[1],xm=(A[0]+B[0])/2,ym=(ya+yb)/2;
 const Lg=[[xm-g+165,-300],[xm-g-36,ym+156],[xm-g+84,ym+156],[xm-170,1000]],Rd=[[xm+g+250,-300],[xm+g-16,ym+104],[xm+g+128,ym+104],[xm-130,860],[xm-170,1000]];
 const m=c=>R(`fill="${o.mer}"`)+carte(p)+`<path d="${p(jp)}" fill="${c}" stroke="#fff" stroke-width="12" paint-order="stroke" stroke-linejoin="round"/>`+papier([]);
 const bout=(q,id,c,dx)=>`<g><g filter="url(#om)"><path d="${P(q)}" fill="#fff" filter="url(#dech)"/></g><mask id="${id}"><path d="${P(q)}" fill="#fff" stroke="#000" stroke-width="14" filter="url(#dech)"/></mask><g mask="url(#${id})"><g transform="translate(${dx} 0)">${m(c)}</g></g></g>`;
 return svg(R(`fill="${V.trou}"`)+bout([[-400,-300],...Lg,[-400,1000]],'ml',o.o,-g)+bout([[1700,-300],...Rd,[1700,1000]],'mr',o.e,g)+R('fill="url(#vig)" opacity=".7"'))+o.lab}
function abi2(o){const TT=(t,s,x,y,l,at)=>`<text x="${x}" y="${y}" font-size="${s}" text-anchor="middle" textLength="${l}" lengthAdjust="spacingAndGlyphs" ${at}>${t}</text>`;
 return page()+svg(papier([])+`<g filter="url(#dech)"><rect x="28" y="190" width="1224" height="414" fill="#fff"/></g><g filter="url(#dech)"><rect x="40" y="200" width="1200" height="392" fill="${V.trou}"/></g><path d="M40 200H1240V300L40 400Z" fill="#5a0a00" opacity=".55" filter="url(#fl)"/>`+TT('NÉ À ABIDJAN',o.s2,640,o.y2,o.l2,`fill="${o.c2}" style="filter:drop-shadow(0 5px 0 #7d1200) drop-shadow(0 8px 10px #0006)"`)
 +`<g transform="rotate(${o.r} 640 200)" filter="url(#om)"><g filter="url(#dech)"><rect x="-6" y="30" width="1292" height="306" fill="${V.papier}"/></g>${TT('S’ENJAILLER',335,640,303,1200,`fill="${V.encre}"`)}</g>`+vig)}
const fle=`<g filter="url(#om)" transform="translate(0 0)"><path d="M520 590C500 480 440 400 345 322" fill="none" stroke="${V.encre}" stroke-width="34" stroke-linecap="round"/><path d="M302 286L388 300L332 366Z" fill="${V.encre}" stroke="${V.encre}" stroke-width="22" stroke-linejoin="round"/><path d="M520 590C500 480 440 400 345 322" fill="none" stroke="${V.jaune}" stroke-width="20" stroke-linecap="round"/><path d="M302 286L388 300L332 366Z" fill="${V.jaune}" stroke="${V.jaune}" stroke-width="8" stroke-linejoin="round"/></g>`;
const labC=et(24,566,128,'SA VRAIE TAILLE',-2,`background:${V.jaune}`);
const fond1=(S,x,y,leger)=>{const pr=geoMercator().scale(S).center([-41,73]).translate([x,y]),p=geoPath(pr);return [p,R(`fill="${V.mer}"`)+(leger?`<g opacity=".55">${carte(p)}</g>`:carte(p))+papier()]};
function v1(){const [p,f]=fond1(405,300,322,true),d=p(gl),h=p.bounds(gl),cx=(h[0][0]+h[1][0])/2-6,cy=(h[0][1]+h[1][1])/2+8;const g=vrai(gl,405,cx,cy-20),a=vrai(af,405,975,345);return svg(f+trou(d,'t')+piece(a.d,'#0F9D74')+piece(g.d,V.jaune,'',10)+fle+vig)+labC}
function v2(){const S=300,pr=geoMercator().scale(S).translate([655,660]),p=geoPath(pr),d=p(gl),h=p.bounds(gl);const cx=(h[0][0]+h[1][0])/2-4,cy=(h[0][1]+h[1][1])/2;const g=vrai(gl,S,cx,cy);return svg(R(`fill="${V.mer}"`)+carte(p,{})+papier()+trou(d,'t')+piece(p(af),'#0F9D74','',6)+piece(g.d,V.jaune,'',7)+vig)+et(40,520,150,'SA VRAIE<br>TAILLE',-2,`background:${V.jaune}`)}
function v3(){const S=440,a=vrai(af,S,880,362),g=vrai(gl,S,905,300);const pr=geoMercator().scale(300).center([-41,73]).translate([240,300]),p=geoPath(pr);return svg(R(`fill="${V.mer}"`)+papier()+trou(p(gl),'t')+piece(a.d,'#0F9D74')+piece(g.d,V.jaune,'',9)+vig)+et(24,566,128,'SA VRAIE TAILLE',-2,`background:${V.jaune}`)}
const fl2=(d,h)=>`<g filter="url(#om)"><path d="${d}" fill="none" stroke="${V.encre}" stroke-width="36" stroke-linecap="round"/><path d="${h}" fill="${V.encre}" stroke="${V.encre}" stroke-width="24" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="#fff" stroke-width="21" stroke-linecap="round"/><path d="${h}" fill="#fff" stroke="#fff" stroke-width="8" stroke-linejoin="round"/></g>`;
function v4(o=.4){const S=432,a=vrai(af,S,930,372),g=vrai(gl,S,975,300);const pr=geoMercator().scale(385).center([-41,73]).translate([262,285]),p=geoPath(pr);return svg(R(`fill="${V.mer}"`)+`<g opacity="${o}">${carte(p)}</g>`+papier()+trou(p(gl),'t')+piece(a.d,'#0F9D74')+piece(g.d,V.jaune,'',11)+fl2('M285 240C420 130 640 110 835 215','M885 250L800 262L850 172Z')+vig)+et(24,566,128,'SA VRAIE TAILLE',-2,`background:${V.jaune}`)}
module.exports={v4,v5:()=>v4(0),v1,v2,v3,
 c5:()=>monde2(425,265,'#0F9D74',V.jaune,365,labC,fle),
 c6:()=>monde2(425,265,'#0F9D74',V.jaune,365,labC),
 c7:()=>monde2(425,265,'#7A3FF2',V.jaune,365,labC),
 c8:()=>monde2(425,265,V.papier,V.jaune,365,labC,fle),
 j6:()=>japon2(2330,[137.9,36.9],-20,[655,392],58,{mer:'#A9DEE0',o:'#2B4BB3',e:'#FFC21A',lab:et(24,24,150,'JAMAIS<br><b>RÉPARÉ</b>')}),
 a6:()=>abi2({r:-4,s2:222,y2:566,l2:1060,c2:'#fff'}),
 c3:()=>monde2(425,265,'#F5A623',V.jaune,392,et(24,566,128,'SA VRAIE TAILLE',-2,`background:${V.jaune}`)),
 c4:()=>monde2(425,265,V.terre,V.jaune,392,et(24,566,128,'SA VRAIE TAILLE',-2,`background:${V.jaune}`)),
 j3:()=>japon2(2650,[137.9,36.9],-22,[660,400],62,{mer:'#A9DEE0',o:'#2B4BB3',e:'#FFC21A',lab:et(24,26,150,'JAMAIS<br><b>RÉPARÉ</b>')}),
 j4:()=>japon2(2350,[137.9,36.9],-10,[660,395],62,{mer:V.mer,o:V.papier,e:V.jaune,lab:et(24,26,150,'JAMAIS<br><b>RÉPARÉ</b>')}),
 a4:()=>abi2({r:-4,s2:235,y2:560,l2:1080,c2:'#fff'}),
 a5:()=>abi2({r:-4,s2:235,y2:560,l2:1080,c2:V.jaune}),
 c1:()=>monde(400,300,true,et(24,560,130,'SA <b>VRAIE</b> TAILLE')),
 c2:()=>monde(400,640,false,et(24,560,130,'SA <b>VRAIE</b> TAILLE')),
 j1:()=>japon(2050,[137.6,38],0,70,et(26,30,140,'JAMAIS<br><b>RÉPARÉ</b>'),['#2B4BB3',V.jaune]),
 j2:()=>japon(2300,[137.2,37.3],-28,70,et(26,30,140,'JAMAIS<br><b>RÉPARÉ</b>'),['#2B4BB3',V.jaune]),
 a1:()=>abiLettres(R(`fill="${V.trou}"`)),
 a2:()=>abiLettres('<rect width="440" height="720" fill="#FF7A00"/><rect x="440" width="400" height="720" fill="#fff"/><rect x="840" width="440" height="720" fill="#009A4E"/>'),
 a3:abiBande};
