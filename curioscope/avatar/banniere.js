const {geoNaturalEarth1,geoAzimuthalEqualArea,geoCentroid,geoPath}=require('d3-geo'),t=require('topojson-client'),fs=require('fs');
const {chromium}=require('playwright');
const w=require('world-atlas/countries-50m.json'),land=t.feature(w,w.objects.land),F=t.feature(w,w.objects.countries).features;
const V={mer:'#17B3C1',terre:'#FFF0CC',trait:'#C49A5A',trou:'#FF3D1F',encre:'#0E1B3D',jaune:'#FFD23F',papier:'#FFF9EA'};
const font=fs.readFileSync(process.env.POLICE||'B.ttf').toString('base64');
const {geoArea}=require('d3-geo');
const polys=(f,min)=>{const c=f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates;const a=c.map(q=>geoArea({type:'Polygon',coordinates:q}));const m=Math.max(...a);return {type:'Feature',geometry:{type:'MultiPolygon',coordinates:c.filter((_,i)=>a[i]>m*min)}}};
const by=(n,min)=>polys(F.find(f=>f.properties.name===n),min);
// Afrique : la plus grande terre au sud de Suez, via fusion des pays
const AF="Algeria,Angola,Benin,Botswana,Burkina Faso,Burundi,Cameroon,Central African Rep.,Chad,Congo,Dem. Rep. Congo,Côte d'Ivoire,Djibouti,Egypt,Eq. Guinea,Eritrea,eSwatini,Ethiopia,Gabon,Gambia,Ghana,Guinea,Guinea-Bissau,Kenya,Lesotho,Liberia,Libya,Madagascar,Malawi,Mali,Mauritania,Morocco,Mozambique,Namibia,Niger,Nigeria,Rwanda,S. Sudan,Senegal,Sierra Leone,Somalia,Somaliland,South Africa,Sudan,Tanzania,Togo,Tunisia,Uganda,W. Sahara,Zambia,Zimbabwe".split(',');
const af=polys({geometry:t.merge(w,w.objects.countries.geometries.filter(g=>AF.includes(g.properties.name)))},.01);
const piece=(f,S,x,y,c,r=0,b=11)=>{const k=geoCentroid(f),d=geoPath(geoAzimuthalEqualArea().rotate([-k[0],-k[1]]).scale(S).translate([x,y]))(f);return `<g filter="url(#om)" transform="rotate(${r} ${x} ${y})"><path d="${d}" fill="${c}" stroke="#fff" stroke-width="${b}" stroke-linejoin="round" paint-order="stroke"/></g>`};
const france=by('France',.01);france.geometry.coordinates=france.geometry.coordinates.filter(c=>c[0][0][0]>-10&&c[0][0][0]<15&&c[0][0][1]>35);
const W=2560,H=1440,R=x=>`<rect width="${W}" height="${H}" ${x}/>`;
const uni='filterUnits="userSpaceOnUse" x="0" y="0" width="2560" height="1440"';
const defs=`<defs><filter id="fibre" ${uni}><feTurbulence type="fractalNoise" baseFrequency=".55 .4" numOctaves="4" seed="9" result="n"/><feDiffuseLighting in="n" lighting-color="#fff" surfaceScale="1.1" diffuseConstant="1.05"><feDistantLight azimuth="225" elevation="58"/></feDiffuseLighting></filter>
<filter id="om" ${uni}><feDropShadow dx="5" dy="8" stdDeviation="4" flood-color="#061024" flood-opacity=".45"/><feDropShadow dx="12" dy="22" stdDeviation="16" flood-color="#061024" flood-opacity=".5"/></filter>
<filter id="dech" ${uni}><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="4" seed="3"/><feDisplacementMap in="SourceGraphic" scale="16" xChannelSelector="R" yChannelSelector="G"/></filter>
<linearGradient id="pl"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset=".49" stop-color="#000" stop-opacity=".18"/><stop offset=".5" stop-color="#fff" stop-opacity=".4"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>`;
const T=(s,x,y,l,z,c)=>`<text x="${x}" y="${y}" font-size="${z}" textLength="${l}" lengthAdjust="spacingAndGlyphs" fill="${c}">${s}</text>`;
const bande=(x,y,l,h,c)=>`<g filter="url(#om)"><rect x="${x}" y="${y}" width="${l}" height="${h}" fill="${c}" filter="url(#dech)"/></g>`;
const svg=`<svg width="${W}" height="${H}">${defs}${R(`fill="${V.mer}"`)}<path d="${geoPath(geoNaturalEarth1().rotate([-10,0]).scale(500).translate([1280,800]))(land)}" fill="${V.terre}" stroke="${V.trait}" stroke-width="2" opacity=".42"/>
<g style="mix-blend-mode:multiply">${R('filter="url(#fibre)" opacity=".5"')}</g>${[427,853,1707,2133].map(x=>`<rect x="${x-45}" width="90" height="${H}" fill="url(#pl)" opacity=".7"/>`).join('')}
${piece(france,1650,262,722,V.trou,-5)}${piece(by('Japan',.02),950,2300,720,V.papier,4)}
${piece(af,268,1868,720,'#0F9D74')}${piece(by('Greenland',.01),268,1868,650,V.jaune,0,7)}
<g transform="rotate(-2 1120 720)">${bande(540,556,1090,178,V.papier)}${T('LE MONDE EST BIZARRE',572,696,1026,150,V.encre)}
${bande(620,742,900,134,V.jaune)}${T('ON T’EXPLIQUE POURQUOI',650,846,840,106,V.encre)}</g></svg>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:W,height:H}});
await p.setContent(`<style>@font-face{font-family:B;src:url(data:font/ttf;base64,${font})}*{margin:0}text{font-family:B;font-weight:800}</style>${svg}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:'banniere_curioscope.jpg',type:'jpeg',quality:93});
const im='data:image/jpeg;base64,'+fs.readFileSync('banniere_curioscope.jpg').toString('base64');
const cut=(l,vw)=>`<div style="width:${l}px;height:${l*423/vw}px;margin:12px 0;border-radius:12px;background:url(${im}) center/${l*2560/vw}px"></div>`;
await p.setViewportSize({width:1240,height:1010});
await p.setContent(`<body style="margin:12px;background:#0f0f0f;color:#fff;font:20px sans-serif">Ordinateur${cut(1210,2560)}Téléphone${cut(400,1546)}Télévision<br><img src="${im}" style="width:900px;margin-top:12px">`);
await p.screenshot({path:'apercu_banniere.png'});await b.close()})();
