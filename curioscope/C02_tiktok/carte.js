const {geoNaturalEarth1,geoMercator,geoPath}=require('d3-geo'),t=require('topojson-client'),{chromium}=require('playwright');
const w=require('world-atlas/countries-50m.json');const F=t.feature(w,w.objects.countries).features;
const S='/home/user/Poutche/curioscope/C02_tiktok/assets/';
function svg(proj,col,extra=''){const p=geoPath(proj);return `<svg width="2560" height="1440" style="background:#0b1a33">${F.filter(f=>f.properties.name!=='Antarctica').map(f=>`<path d="${p(f)}" fill="${col[f.properties.name]||'#28436f'}" stroke="#0b1a33" stroke-width="2"/>`).join('')}${extra}</svg>`}
const T=(x,y,s,c='#fff',z=64)=>`<text x="${x}" y="${y}" font-family="Poppins" font-weight="800" font-size="${z}" fill="${c}" stroke="#0b1a33" stroke-width="14" paint-order="stroke" text-anchor="middle">${s}</text>`;
const pin=([x,y],c,r=20)=>`<circle cx="${x}" cy="${y}" r="${r*2.2}" fill="${c}" opacity=".25"/><circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="#fff" stroke-width="6"/>`;
(async()=>{const G=geoNaturalEarth1().rotate([-11,0]).fitExtent([[40,60],[2520,1560]],{type:'Sphere'});
const R='#e23c32',Y='#ffd23f',B='#4aa3ff';const c=G([104,35]),u=G([-99,39]),f=G([2.5,47]),pk=G([116.4,39.9]);
const M={carte_douyin:svg(G,{China:R},pin(pk,'#fff',14)+T(pk[0],pk[1]-50,'Pékin')),
carte_monde:svg(G,{China:R,'United States of America':B,France:Y},T(c[0],c[1]+20,'Douyin')+T(u[0],u[1]+20,'TikTok US')+pin(f,Y)+T(f[0]-10,f[1]-60,'Ton TikTok',Y)),
carte_hk:(()=>{const P=geoMercator().center([112.5,24]).scale(5200).translate([1280,720]);const h=P([114.17,22.32]);return svg(P,{China:'#a8322c','Hong Kong':Y,Taiwan:'#28436f'},pin(h,Y,24)+T(h[0]+20,h[1]+130,'Hong Kong',Y,92)+T(P([110,27])[0],P([110,27])[1],'Chine','#fff',110))})()};
const b=await chromium.launch();const p=await b.newPage({viewport:{width:2560,height:1440}});const fs=require('fs');const ft=n=>fs.readFileSync(`/home/user/Poutche/fabrique/polices/${n}`).toString('base64');
for(const k in M){await p.setContent(`<style>@font-face{font-family:Poppins;font-weight:800;src:url(data:font/ttf;base64,${ft('Poppins-Black.ttf')})}body{margin:0}</style>${M[k]}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:S+k+'.png'})}
await b.close()})()
