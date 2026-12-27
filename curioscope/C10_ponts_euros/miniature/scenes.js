const M=require('./final.js'),fs=require('fs');const {V,R,papier,svg,et,vig}=M;
const J=JSON.parse(fs.readFileSync(__dirname+'/ri.json')),img='data:image/png;base64,'+fs.readFileSync(__dirname+'/ri.png').toString('base64');
const d='M'+J.contour.map(p=>p.join()).join('L')+'Z';
// pont : pièce de papier soulevée ; trou rouge dessous
function pont(k,x,y,r,hx,hy,hr){return `<g transform="translate(${hx} ${hy}) rotate(${hr}) scale(${k})"><path d="${d}" fill="${V.trou}" stroke="#fff" stroke-width="${16/k}" stroke-linejoin="round" paint-order="stroke"/><clipPath id="h"><path d="${d}"/></clipPath><g clip-path="url(#h)"><path d="${d}" transform="translate(30 60)" fill="none" stroke="#5a0a00" stroke-width="150" opacity=".55" filter="url(#fl)"/></g></g>`+
 `<g filter="url(#om)"><g transform="translate(${x} ${y}) rotate(${r}) scale(${k})"><path d="${d}" fill="#fff" stroke="#fff" stroke-width="${17/k}" stroke-linejoin="round"/><image href="${img}" width="3180" height="1330"/></g></g>`}
const gros=(t,x,y,s,c,o='')=>`<text x="${x}" y="${y}" font-size="${s}" fill="${c}" ${o}>${t}</text>`;
const F=(c,x)=>svg(R(`fill="${c}"`)+papier()+x+vig);
const O='#F07A13';
module.exports={
 a:()=>F('#FFF0CC',`<g style="mix-blend-mode:multiply">${gros('50 €',30,400,470,O)}</g>`+pont(.33,120,235,-5,150,265,0))+et(800,40,150,'TROP <b>VRAI</b>',3),
 b:()=>F(V.mer,gros('50 €',40,395,470,'#FFB01F','stroke="#fff" stroke-width="14" paint-order="stroke"')+pont(.36,20,225,-6,60,262,0))+et(770,44,160,'TROP <b>VRAI</b>',3),
 c:()=>F(V.mer,pont(.385,10,150,-4,40,215,0))+et(40,20,190,'50 €',-4,`background:${O};color:#fff`)+et(690,30,180,'TROP <b>VRAI</b>',3),
 e:()=>F(O,`<g opacity=".95">${gros('50 €',26,420,500,'#FFD9A0')}</g>`+pont(.36,30,225,-6,70,264,0))+et(770,44,160,'TROP <b>VRAI</b>',3),
};
const B=(c,o,l,s=190)=>F(c,gros('50€',30,372,440,o,'stroke="#fff" stroke-width="14" paint-order="stroke"')+pont(.375,15,232,-5,55,285,0))+et(925,l==='<b>FAUX</b>'?0:18,s,'TROP<br><b>VRAI</b>',3,'line-height:.84');
Object.assign(module.exports,{f:()=>B(V.mer,'#FF8A1F'),g:()=>B('#0E1B3D','#FF8A1F'),h:()=>B('#FFF0CC','#F07A13'),i:()=>B(V.mer,'#FFD23F')});
module.exports.final=()=>F(V.mer,gros('50€',34,356,420,'#FF8A1F','stroke="#fff" stroke-width="14" paint-order="stroke"')+pont(.352,14,226,-5,60,268,0))+et(958,14,172,'TROP<br><b>VRAI</b>',3,'line-height:.84');
// fond de la miniature sans le pont ni l'étiquette, pour l'ouverture animée
module.exports.ouv=()=>{const [a]=pont(.352,14,226,-5,60,268,0).split('<g filter="url(#om)">');return F(V.mer,gros('50€',34,356,420,'#FF8A1F','stroke="#fff" stroke-width="14" paint-order="stroke"')+a)};
module.exports.ouv0=()=>F(V.mer,'');
