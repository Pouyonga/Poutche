// cartes et montages d'images de la vidéo C06 (à lancer depuis un dossier où d3-geo, topojson-client et world-atlas sont installés)
const {geoMercator,geoPath,geoInterpolate}=require('d3-geo'),t=require('topojson-client'),{chromium}=require('playwright'),fs=require('fs');
const w=require('world-atlas/countries-50m.json');const F=t.feature(w,w.objects.countries).features;const S='/home/user/Poutche/curioscope/C06_japonais/assets/',N='/tmp/claude-0/s/197924899783/scratchpad/c6/';
const R='#e23c32',Y='#ffd23f',B='#4aa3ff';
const T=(x,y,s,c='#fff',z=70,a='middle')=>`<text x="${x}" y="${y}" font-family="Poppins" font-weight="800" font-size="${z}" fill="${c}" stroke="#0b1a33" stroke-width="16" paint-order="stroke" text-anchor="${a}">${s}</text>`;
const pin=([x,y],c,r=20)=>`<circle cx="${x}" cy="${y}" r="${r*2.2}" fill="${c}" opacity=".25"/><circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="#fff" stroke-width="6"/>`;
const svg=(p,col,x)=>{const g=geoPath(p);return `<svg width="2560" height="1440" style="background:#0b1a33">${F.map(f=>`<path d="${g(f)||''}" fill="${col[f.properties.name]||'#28436f'}" stroke="#0b1a33" stroke-width="2"/>`).join('')}${x}</svg>`};
const arc=(p,a,b)=>{const q0=p(a),q1=p(b);const mx=(q0[0]+q1[0])/2,my=Math.min(q0[1],q1[1])-260;return `<path d="M${q0} Q${mx} ${my} ${q1}" fill="none" stroke="${Y}" stroke-width="14" stroke-dasharray="34 24"/>`};
const H=geoMercator().rotate([-170,0]).center([0,28]).scale(1350).translate([1280,720]);const jp=H([137,36]),hw=H([-157,20.8]);
const O=geoMercator().center([133.5,33.8]).scale(3300).translate([1280,720]);const ok=O([127.9,26.5]),tk=O([139.7,35.7]);
const P=geoMercator().rotate([-190,0]).center([0,12]).scale(560).translate([1280,760]);const l1=P([139.7,35.7]),l2=P([-118.4,34]),l3=P([151.2,-33.9]),l4=P([-70.7,-33.4]);
const im=(f,x,y,s,l)=>`<div style="position:absolute;left:${x}px;top:${y}px;width:${s}px;text-align:center"><div style="width:${s}px;height:${s}px;border-radius:50%;overflow:hidden;border:16px solid #fff;box-shadow:0 20px 60px #0009;background:url(data:image/jpeg;base64,${fs.readFileSync(N+'fr_'+f+'.jpg').toString('base64')}) center/cover"></div><div style="font:800 64px Poppins;color:#fff;margin-top:16px">${l}</div></div>`;
const fond='<div style="position:absolute;inset:0;background:radial-gradient(#1d4480,#0b1a33)"></div>';
const fl=(x,y,r)=>`<div style="position:absolute;left:${x}px;top:${y}px;transform:rotate(${r}deg);font:800 190px Poppins;color:${Y};line-height:1">→</div>`;
const M={hawai:svg(H,{Japan:R},arc(H,[140,36.5],[-157,21.5])+pin(jp,'#fff',22)+T(jp[0]+30,jp[1]-120,'Japon','#fff',110)+pin(hw,Y,26)+T(hw[0],hw[1]+150,'Hawaï',Y,120)),
oki:svg(O,{Japan:R},pin(tk,'#fff',18)+T(tk[0]+50,tk[1]+90,'Tokyo','#fff',74,'start')+`<circle cx="${ok[0]}" cy="${ok[1]}" r="105" fill="none" stroke="${Y}" stroke-width="14"/>`+pin(ok,Y,18)+T(ok[0]+150,ok[1]+40,'Okinawa',Y,130,'start')),
pacif:svg(P,{},T(P([-160,2])[0],P([-160,2])[1],'Océan Pacifique','#fff',110)+T(P([-160,-22])[0],P([-160,-22])[1]+30,'?',Y,330)),
plats:fond+im('soupe',90,130,560,'Soupe')+im('riz',710,130,560,'Riz')+im('poisson',1310,130,560,'Poisson')+im('leg',1930,130,560,'Légumes')+`<div style="position:absolute;left:0;top:930px;width:2560px;text-align:center;font:800 130px Poppins;color:${Y}">de petits plats, pas un gros</div>`,
triangle:fond+im('soupe',1040,40,470,'Soupe')+im('riz',330,760,470,'Riz')+im('poisson',1760,760,470,'Poisson')+fl(1560,430,48)+fl(1180,960,180)+fl(780,500,-48)+''};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2560,height:1440}});const ft=fs.readFileSync('/home/user/Poutche/fabrique/polices/Poppins-Black.ttf').toString('base64');
const css=`<style>@font-face{font-family:Poppins;src:url(data:font/ttf;base64,${ft})}*{margin:0;box-sizing:border-box}</style>`;
for(const k in M){await p.setContent(css+M[k]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);await p.screenshot({path:S+'k_'+k+'.png'})}await b.close()})()
