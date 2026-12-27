const {geoMercator,geoPath,geoAzimuthalEqualArea,geoCentroid}=require('d3-geo'),t=require('topojson-client'),fs=require('fs');
const {chromium}=require(require('child_process').execSync('npm root -g').toString().trim()+'/playwright');
const w=require('world-atlas/countries-50m.json'),w1=require('world-atlas/countries-110m.json');
const F=t.feature(w,w.objects.countries).features,by=n=>F.find(f=>f.properties.name===n);
const V={mer:'#17B3C1',terre:'#FFF0CC',trait:'#C49A5A',trou:'#FF3D1F',encre:'#0E1B3D',jaune:'#FFD23F',papier:'#FFF9EA'};
const ff=n=>fs.readFileSync(__dirname+`/node_modules/@fontsource-variable/bricolage-grotesque/files/bricolage-grotesque-${n}-standard-normal.woff2`).toString('base64');
const css=`<style>@font-face{font-family:B;font-weight:200 800;font-stretch:75% 100%;src:url(data:font/woff2;base64,${ff('latin')})}
*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;position:relative;background:${V.mer};font-family:B;font-weight:800;font-stretch:75%}
text{font-family:B;font-weight:800;font-stretch:75%}
.et{position:absolute;background:${V.papier};color:${V.encre};line-height:.92;padding:.07em .16em .13em;white-space:nowrap;letter-spacing:-.015em;box-shadow:0 4px 0 #cdbd92,0 16px 28px #000a}.et b{color:#D92A0F}</style>`;
const defs=`<defs>
<filter id="fibre" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".55 .4" numOctaves="4" seed="9" result="n"/><feDiffuseLighting in="n" lighting-color="#fff" surfaceScale="1.1" diffuseConstant="1.05"><feDistantLight azimuth="225" elevation="58"/></feDiffuseLighting></filter>
<filter id="tache" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".006 .009" numOctaves="4" seed="21"/><feColorMatrix values="0 0 0 0 .30  0 0 0 0 .18  0 0 0 0 .05  .9 .6 0 0 -.62"/></filter>
<filter id="om" x="-60%" y="-90%" width="220%" height="280%"><feDropShadow dx="5" dy="8" stdDeviation="4" flood-color="#061024" flood-opacity=".5"/><feDropShadow dx="16" dy="30" stdDeviation="20" flood-color="#061024" flood-opacity=".6"/></filter>
<filter id="fl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="16"/></filter>
<filter id="dech" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="4" seed="3"/><feDisplacementMap in="SourceGraphic" scale="20" xChannelSelector="R" yChannelSelector="G"/></filter>
<linearGradient id="pl"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset=".49" stop-color="#000" stop-opacity=".18"/><stop offset=".5" stop-color="#fff" stop-opacity=".4"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<radialGradient id="vig" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="#021" stop-opacity="0"/><stop offset="1" stop-color="#021" stop-opacity=".38"/></radialGradient></defs>`;
const R=(x='')=>`<rect x="-200" y="-200" width="1680" height="1120" ${x}/>`;
const papier=(pl=[320,640,960])=>`<g style="mix-blend-mode:multiply">${R('filter="url(#fibre)" opacity=".55"')}</g>${R('filter="url(#tache)" opacity=".35"')}`+pl.map(x=>`<rect x="${x-45}" y="-200" width="90" height="1120" fill="url(#pl)" opacity=".75"/>`).join('')+`<g transform="translate(1480 315) rotate(90)"><rect width="90" height="1680" fill="url(#pl)" opacity=".75"/></g>`;
const trou=(d,id)=>`<clipPath id="${id}"><path d="${d}"/></clipPath><g clip-path="url(#${id})">${R(`fill="${V.trou}"`)}<path d="${d}" transform="translate(14 24)" fill="none" stroke="#5a0a00" stroke-width="44" opacity=".62" filter="url(#fl)"/></g><path d="${d}" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>`;
const carte=(p,o={})=>F.filter(f=>f.properties.name!=='Antarctica').map(f=>`<path d="${p(f)||''}" fill="${o[f.properties.name]||V.terre}" stroke="${V.trait}" stroke-width="2"/>`).join('');
const piece=(d,fill,tr='',b=9)=>`<g transform="${tr}" filter="url(#om)"><path d="${d}" fill="#b98f3a" stroke="#cdbd92" stroke-width="${b}" transform="translate(3 6)"/><path d="${d}" fill="${fill}" stroke="#fff" stroke-width="${b}" stroke-linejoin="round" paint-order="stroke"/></g>`;
const svg=x=>`<svg width="1280" height="720" style="position:absolute;inset:0">${defs}${x}</svg>`;
const et=(x,y,s,h,r=-2,st='')=>`<div class="et" style="left:${x}px;top:${y}px;font-size:${s}px;transform:rotate(${r}deg);${st}">${h}</div>`;
const vig=R('fill="url(#vig)"');
const gros=(f,min)=>({type:'Feature',geometry:{type:'MultiPolygon',coordinates:f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates.filter(c=>c[0].length>=min)}});
// AFRIQUE : contour fusionne, sans frontieres internes
const AF='Algeria,Angola,Benin,Botswana,Burkina Faso,Burundi,Cabo Verde,Cameroon,Central African Rep.,Chad,Comoros,Congo,Dem. Rep. Congo,Côte d\'Ivoire,Djibouti,Egypt,Eq. Guinea,Eritrea,eSwatini,Ethiopia,Gabon,Gambia,Ghana,Guinea,Guinea-Bissau,Kenya,Lesotho,Liberia,Libya,Madagascar,Malawi,Mali,Mauritania,Morocco,Mozambique,Namibia,Niger,Nigeria,Rwanda,S. Sudan,Senegal,Sierra Leone,Somalia,Somaliland,South Africa,Sudan,Tanzania,Togo,Tunisia,Uganda,W. Sahara,Zambia,Zimbabwe'.split(',');
{const m=AF.filter(n=>!by(n));if(m.length)console.log('absents',m)}
const afG=t.merge(w,w.objects.countries.geometries.filter(g=>AF.includes(g.properties.name)));const af={type:'Feature',geometry:{type:'MultiPolygon',coordinates:afG.coordinates.filter(c=>c[0].length>60)}};
// meme echelle vraie : S px par radian a l'equateur ; pieces en projection equivalente
function vrai(f,S,x,y){const c=geoCentroid(f),p=geoPath(geoAzimuthalEqualArea().rotate([-c[0],-c[1]]).scale(S).translate([x,y]).precision(.1));return {d:p(f),a:p.area(f),b:p.bounds(f)}}
module.exports={geoMercator,geoPath,F,by,V,css,defs,R,papier,trou,carte,piece,svg,et,vig,gros,af,vrai};
if(require.main===module)(async()=>{const S={...require('./scenes.js')};const b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:720}});
for(const n of process.argv.slice(2)){await p.setContent(css+S[n]());await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:__dirname+'/../da/'+n+'.png'})}await b.close()})();
