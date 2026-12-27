const {geoNaturalEarth1,geoMercator,geoAzimuthalEqualArea,geoPath,geoArea,geoGraticule}=require('d3-geo'),t=require('topojson-client'),{chromium}=require('playwright');
const w=require('world-atlas/countries-50m.json');const F=t.feature(w,w.objects.countries).features;const S='/home/user/Poutche/curioscope/C05_heure_chine/assets/';
const by=n=>F.find(f=>f.properties.name===n);const CH=by('China'),FR=by('France'),AF=by('Afghanistan');
const fr0={type:'Feature',geometry:{type:'MultiPolygon',coordinates:FR.geometry.coordinates.filter(p=>p[0][0][0]>-6&&p[0][0][0]<10&&p[0][0][1]>41&&p[0][0][1]<52)}};
console.log('rapport surfaces Chine/métropole',(geoArea(CH)/geoArea(fr0)).toFixed(1));
const base=(p,col)=>F.filter(f=>f.properties.name!=='Antarctica').map(f=>`<path d="${p(f)}" fill="${col[f.properties.name]||'#28436f'}" stroke="#0b1a33" stroke-width="2"/>`).join('');
const svg=(proj,col,extra='',defs='')=>`<svg width="2560" height="1440" style="background:#0b1a33"><defs>${defs}</defs>${base(geoPath(proj),col)}${extra}</svg>`;
const T=(x,y,s,c='#fff',z=70,a='middle')=>`<text x="${x}" y="${y}" font-family="Poppins" font-weight="800" font-size="${z}" fill="${c}" stroke="#0b1a33" stroke-width="16" paint-order="stroke" text-anchor="${a}">${s}</text>`;
const pin=([x,y],c,r=20)=>`<circle cx="${x}" cy="${y}" r="${r*2.2}" fill="${c}" opacity=".25"/><circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="#fff" stroke-width="6"/>`;
const R='#e23c32',Y='#ffd23f',B='#4aa3ff',V='#3fbf74';
const C=geoMercator().center([104,37.5]).scale(1900).translate([1280,720]);const cp=geoPath(C);const ka=C([75.99,39.47]),pe=C([116.4,39.9]),fu=C([134.3,48.36]);
const X=lo=>C([lo,40])[0];const clip=`<clipPath id="ch"><path d="${cp(CH)}"/></clipPath><linearGradient id="n"><stop offset="0" stop-color="#050a1c" stop-opacity=".88"/><stop offset=".28" stop-color="#050a1c" stop-opacity=".75"/><stop offset=".45" stop-color="#050a1c" stop-opacity="0"/></linearGradient>`;
const ed=[73,82.5,97.5,112.5,127.5,136],co=['#7b61ff','#2f8fff','#3fbf74','#ffb02e','#ff6b5e'];
const bandes=(n,lab)=>ed.slice(0,n).map((a,i)=>`<rect x="${X(a)}" y="0" width="${X(ed[i+1])-X(a)}" height="1440" fill="${co[i]}" clip-path="url(#ch)"/>`).join('')+lab.slice(0,n).map((l,i)=>T((X(ed[i])+X(ed[i+1]))/2+[-10,0,0,-70,0][i],[690,640,700,940,455][i],l,'#fff',88)).join('');
const E=geoMercator().center([4,50]).scale(2700).translate([1280,720]);const ep=(a,b)=>E([a,b]);const UK=ep(-1.6,52.6),FRp=ep(2.4,46.7),DE=ep(10.3,51),gm=E([0,50])[0];
const eu=(col,l)=>svg(E,col,`<path d="M${gm} 0V1440" stroke="#fff" stroke-width="6" stroke-dasharray="22 20" opacity=".7"/>`+T(gm+24,90,'Méridien de Greenwich','#fff',46,'start')+l);
const AFp=geoMercator().center([73.5,37.3]).scale(7600).translate([1280,720]);const q=AFp([74.7,37.25]);
const G=geoNaturalEarth1().rotate([-11,0]).fitExtent([[40,60],[2520,1560]],{type:'Sphere'});const G2=geoNaturalEarth1().rotate([-11,0]).fitExtent([[260,110],[2300,1500]],{type:'Sphere'});const g=(a,b)=>G([a,b]);
const Z=[[-149.5,-17.6],[-140,-9],[-135,-23],[-109.2,10.3],[-61.3,15.5],[-53,4],[2.4,46.7],[45.1,-12.8],[55.5,-21.1],[70,-49.3],[165.5,-21.3],[-176.2,-13.3]];
const lab=Object.fromEntries([[0,'Tahiti'],[4,'Antilles'],[5,'Guyane'],[6,'Métropole'],[8,'La Réunion'],[10,'Nouvelle-Calédonie']]);
const fus=n=>{let h='';for(let i=0;i<24;i++){const a=-172.5+15*i;const L=[];for(let y=-85;y<=85;y+=5)L.push(G([a,y]));h+=`<path d="M${L.map(p=>p.join(' ')).join('L')}" fill="none" stroke="#fff" stroke-width="4" opacity=".55"/>`}return h};
// tailles comparées, même échelle, projection équivalente
const sz=(f,c,x,y)=>{const p=geoAzimuthalEqualArea().rotate(c).scale(1880).translate([x,y]);return geoPath(p)(f)};
const M={
kachgar:svg(C,{China:R},pin(ka,Y,24)+T(ka[0]+60,ka[1]-60,'Kachgar',Y,96)+pin(pe,'#fff',18)+T(pe[0],pe[1]-50,'Pékin','#fff',70)),
jour_nuit:svg(C,{China:R},`<rect width="2560" height="1440" fill="url(#n)"/>`+pin(ka,Y,22)+T(ka[0]+70,ka[1]-70,'9 h : nuit','#fff',92)+pin(fu,Y,22)+T(fu[0]+20,fu[1]+110,'9 h : grand jour',Y,84,'end'),clip),
bandes:svg(C,{China:'#2f5fa8'},bandes(5,['1','2','3','4','5']),clip),
bandes1918:svg(C,{China:'#2f5fa8'},bandes(5,['11h30','12h','13h','14h','14h30'].map(x=>x)),clip),
une:svg(C,{China:R},pin(pe,Y,26)+T(pe[0]-60,pe[1]+120,"L'heure de Pékin",Y,110)),
saut:svg(AFp,{China:R,Afghanistan:V},T(AFp([70.2,36.2])[0],AFp([70.2,36.2])[1],'Afghanistan','#fff',80)+T(AFp([70.2,36.2])[0],AFp([70.2,36.2])[1]+120,'8h30',Y,130)+T(AFp([77.3,38.2])[0],AFp([77.3,38.2])[1],'Chine','#fff',80)+T(AFp([77.3,38.2])[0],AFp([77.3,38.2])[1]+120,'12h',Y,130)+pin(q,'#fff',18)),
eu1:eu({'United Kingdom':B,France:'#2f5fa8'},T(UK[0],UK[1],'Londres','#fff',72)+T(UK[0],UK[1]+100,'midi',Y,100)+T(FRp[0],FRp[1],'France','#fff',80)+T(FRp[0],FRp[1]+110,'midi ?',Y,110)),
eu2:eu({'United Kingdom':B,France:V,Germany:V},T(UK[0],UK[1],'Londres','#fff',72)+T(UK[0],UK[1]+100,'midi',Y,100)+T(FRp[0],FRp[1],'France','#fff',80)+T(FRp[0],FRp[1]+110,'13 h',Y,110)+T(DE[0],DE[1],'Berlin','#fff',80)+T(DE[0],DE[1]+110,'13 h',Y,110)),
fuseaux:svg(G,{China:R,France:B},fus()),
france12:svg(G2,{France:B},Z.map((z,i)=>{const p=G2(z);return pin(p,Y,17)+(lab[i]?T(p[0]+(i==10?-60:0),p[1]+(i==6?-46:i==8||i==0?88:i==10?92:-44),lab[i],'#fff',50):'')}).join('')),
taille:`<svg width="2560" height="1440" style="background:#0b1a33"><path d="${sz(CH,[-104,-36],930,760)}" fill="${R}"/><path d="${sz(fr0,[-2.4,-46.6],2050,900)}" fill="${B}"/>${T(930,820,'1 fuseau','#fff',120)}${T(2050,1110,'France métropolitaine','#fff',46)}</svg>`};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2560,height:1440}});const ft=require('fs').readFileSync('/home/user/Poutche/fabrique/polices/Poppins-Black.ttf').toString('base64');
const css=`<style>@font-face{font-family:Poppins;src:url(data:font/ttf;base64,${ft})}*{margin:0}</style>`;
for(const k in M){await p.setContent(css+M[k]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({path:S+'k_'+k+'.png'})}await b.close()})()
