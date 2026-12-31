// Miniature v2 du Pacifique : image satellite NASA (globe.py) + avions sur de vraies liaisons. node pac.js <globe.jpg> <sortie.png> <variante>
const M=require('./v2_final.js'),fs=require('fs');const {V,css,svg,et}=M;const {geoOrthographic,geoInterpolate}=require('d3-geo');
const {chromium}=require('playwright');
const L={tyo:[140.4,35.8],osa:[135.2,34.4],sel:[126.5,37.5],pek:[116.6,40],sha:[121.8,31.1],hkg:[113.9,22.3],tpe:[121.2,25.1],mnl:[121,14.5],lax:[-118.4,33.9],sfo:[-122.4,37.6],sea:[-122.3,47.4],hnl:[-157.9,21.3]};
const av='M0 -50C7 -50 9 -38 9 -28L9 -12L48 14L48 24L9 12L7 34L20 44L20 51L0 46L-20 51L-20 44L-7 34L-9 12L-48 24L-48 14L-9 -12L-9 -28C-9 -38 -7 -50 0 -50Z';
const G=JSON.parse(process.env.G||'[-160,2,620,640,400]');
const pr=geoOrthographic().rotate([-G[0],-G[1]]).scale(G[2]).translate([G[3],G[4]]);
const RT=[['tyo','sfo'],['tyo','lax'],['sel','sea'],['osa','sfo'],['tyo','hnl'],['mnl','sfo'],['mnl','hnl'],['hnl','lax'],['hnl','sfo'],['tpe','lax'],['osa','hnl'],['hkg','sfo']],A=[],P=[];
for(let n=0;n<20000&&A.length<17;n++){const [a,b]=RT[n%12],t=((n*0.754877)%1)*.9+.05,u=pr(geoInterpolate(L[a],L[b])(t)),x=(u[0]-G[3])/G[2],y=(u[1]-G[4])/G[2];if(x*x+y*y<.86&&u[1]>54&&u[0]>70&&u[0]<1210&&u[1]<330&&P.every(q=>Math.hypot(q[0]-u[0],q[1]-u[1])>101)){A.push([a,b,t]);P.push(u)}}console.log(A.length);
const pl=(k,c)=>A.map(([a,b,t])=>{const i=geoInterpolate(L[a],L[b]),u=pr(i(t)),v=pr(i(t+.01)),r=Math.atan2(v[1]-u[1],v[0]-u[0])*180/Math.PI+90;return `<g filter="url(#om)" transform="translate(${u}) rotate(${r}) scale(${k})"><path d="${av}" fill="${c}" stroke="#0E1B3D" stroke-width="8" stroke-linejoin="round" paint-order="stroke"/></g>`}).join('');
const S={a:()=>svg(pl(1.0,V.jaune))+et(388,428,225,'ET ICI <b>?</b>',-2),b:()=>svg(pl(1.0,'#fff'))+et(388,428,225,'ET ICI ?',-2,`background:${V.jaune}`)};
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1.5});
const g=fs.readFileSync(process.argv[2]).toString('base64');await p.setContent(css+`<img src="data:image/jpeg;base64,${g}" style="position:absolute;inset:0;width:1280px;height:720px">`+S[process.argv[4]]());await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[3]});await b.close()})();
