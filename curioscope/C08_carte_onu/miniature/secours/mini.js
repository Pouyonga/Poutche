const M=require('./final.js');const {geoPath,F,V,css,defs,svg,vig,gros,af,by,geoMercator}=M;const {geoCentroid,geoAzimuthalEqualArea,geoArea}=require('d3-geo');const fs=require('fs');
const gl=gros(by('Greenland'),60),ca=geoCentroid(af),cg=geoCentroid(gl);
fs.writeFileSync('centres.json',JSON.stringify({af:ca,gl:cg}));
if(process.argv[2]!=='c'){
const u=f=>'data:image/jpeg;base64,'+fs.readFileSync(f).toString('base64');const A=u('af.jpg'),G=u('gl.jpg');
// n : piece satellite, S px par radian (meme S = meme echelle vraie)
function sat(f,c,src,S0,w,S,x,y,id,b,rot=0){const p=geoPath(geoAzimuthalEqualArea().rotate([-c[0],-c[1]]).scale(S).translate([0,0]).precision(.1)),d=p(f),k=S/S0*w;console.log(id,p.area(f)|0,p.bounds(f).flat().map(n=>n|0).join());
 return `<g transform="translate(${x} ${y}) rotate(${rot})"><clipPath id="${id}"><path d="${d}"/></clipPath><path d="${d}" fill="#fff" stroke="#fff" stroke-width="${b}" stroke-linejoin="round" filter="url(#om)"/><image href="${src}" x="${-k/2}" y="${-k/2}" width="${k}" height="${k}" clip-path="url(#${id})"/></g>`}
const a=(S,x,y,b=12)=>sat(af,ca,A,1040,1500,S,x,y,'ia',b),g=(S,x,y,b=8,r=0)=>sat(gl,cg,G,1600,1300,S,x,y,'ig',b,r);
const bg=(c1,c2,cx='68%')=>`<div style="position:absolute;inset:0;background:radial-gradient(circle at ${cx} 48%,${c1},${c2} 75%)"></div>`;
const tx=(x,y,s,h,st='')=>`<div style="position:absolute;left:${x}px;top:${y}px;font-size:${s}px;line-height:.84;letter-spacing:-.02em;white-space:nowrap;color:#fff;text-shadow:0 6px 0 #0006,0 10px 24px #0008;${st}">${h}</div>`;
const L={
D:()=>bg('#2b62e0','#07102e')+svg(a(497,932,338)+g(497,120,142,8))+tx(215,92,98,'GROENLAND')+tx(34,262,232,'14 FOIS',`color:${V.jaune}`)+tx(38,478,163,'PLUS<br>GRANDE'),
E:()=>bg('#2b62e0','#07102e')+svg(a(497,932,338)+g(497,120,142,8))+tx(215,92,98,'GROENLAND')+tx(34,285,250,'14 FOIS',`color:${V.jaune}`)+tx(38,530,150,'PLUS GRANDE'),
A:()=>bg('#2456c9','#07102e')+svg(a(505,900,350)+g(505,560,190))+tx(36,250,330,'14×',`color:${V.jaune}`)+tx(40,560,128,'PLUS GRANDE'),
B:()=>bg('#ff5a36','#a81400')+svg(a(515,900,352)+g(515,150,180,9))+tx(36,345,300,'14 FOIS',`color:${V.jaune};font-size:215px`)+tx(38,540,142,'PLUS GRANDE'),
C:()=>bg('#2456c9','#07102e','50%')+svg(g(1330,265,300,13)+a(425,960,300))+tx(545,180,300,'=',`color:${V.jaune}`)+tx(40,575,150,'MÊME TAILLE ?',`color:${V.jaune}`)};
module.exports=L;
const {chromium}=require(require('child_process').execSync('npm root -g').toString().trim()+'/playwright');
(async()=>{const b=await chromium.launch();await Promise.all(process.argv.slice(2).map(async n=>{const p=await b.newPage({viewport:{width:1280,height:720}});await p.setContent(css+L[n]());await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:n+'.png'})}));await b.close()})()}
