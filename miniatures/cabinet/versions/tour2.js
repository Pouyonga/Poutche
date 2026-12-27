const T=(t,x,y,s,c='#fff',e='')=>`<div style="position:absolute;left:${x}px;top:${y}px;font-size:${s}px;line-height:1;color:${c};-webkit-text-stroke:${Math.round(s*.085)}px #0b0b0b;paint-order:stroke fill;filter:drop-shadow(0 6px 5px #0008);${e}">${t}</div>`;
const B=(t,x,y,s,bg,c='#fff',r=0)=>`<div style="position:absolute;left:${x}px;top:${y}px;font-size:${s}px;line-height:1;padding:${s*.12}px ${s*.2}px ${s*.16}px;background:${bg};color:${c};transform:rotate(${r}deg);box-shadow:0 8px 14px #0007">${t}</div>`;
const S=(d,c='#ff2a1f',w=14)=>`<svg style="position:absolute;inset:0;filter:drop-shadow(0 5px 4px #0009)" width="1280" height="720"><path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
module.exports=({I,O,TAG,FIC,b})=>{const L=(f,w,x,y,r=0,p=10)=>`<div style="position:absolute;left:${x}px;top:${y}px;background:#fff;padding:${p}px;transform:rotate(${r}deg);box-shadow:0 8px 16px #0008"><img src="${b(f)}" style="display:block;width:${w}px"></div>`;
return({
parfums:O('radial-gradient(circle at 28% 45%,#3b6b4f,#0b1d14 70%)')+I('jc1.png',262,2,95,'filter:contrast(1.08) saturate(1.2) drop-shadow(0 18px 18px #000a)')+I('lac.png',420,205,60,'filter:contrast(1.08) saturate(1.2) drop-shadow(0 22px 22px #000b)')
+T('100 €',660,18,240)+T('1 €',660,268,270,'#ffd400')+B('DE PARFUM',662,548,104,'#fff','#111'),
ikea:O('radial-gradient(circle at 70% 40%,#1c77d6,#083d80)')+I('chariot1.png',930,-120,250,'filter:contrast(1.14) saturate(1.35) brightness(1.2) drop-shadow(0 22px 20px #0009)')+I('homme.png',1080,430,190,'filter:contrast(1.1) saturate(1.15) brightness(1.18) drop-shadow(0 0 22px #0008)')
+L('ikea_logo.jpg',250,24,30,-3,8)+T('JUSTE UN TRUC ?',322,28,146,'#ffdb00'),
ecoles:I('ecoles_tete.jpg',1180,330,-740,'filter:contrast(1.08) saturate(1.15)')+O('linear-gradient(90deg,#0b1a44 0,#0b1a44 38%,#0b1a4400 62%)')
+B('ÉCOLE PRIVÉE',30,28,78,'#2f6bff')+T('10 000 €',28,150,205)+T('2 500 €',28,385,190,'#ffd400')+B('DE SALAIRES',34,592,84,'#fff','#111'),
tesla:I('tesla_blanche_rue.jpg',1500,-160,-250,'filter:contrast(1.1) brightness(.6) blur(6px)')+I('tesla_blanche.png',860,-40,325,'filter:contrast(1.1) brightness(1.1) drop-shadow(0 18px 18px #000)')+I('tesla_homme.png',800,640,60,'filter:contrast(1.06) drop-shadow(0 0 24px #000a)')
+T('53 490 €',26,10,165)+S('M 22 112 L 610 82','#ff2a1f',11)+T('30 000 €',26,185,175,'#ff4b3a')+B('REVENDUE',26,600,96,'#ff2a1f','#fff',-2),
ubereats:I('ubereats_burger.jpg',900,440,-215,'filter:contrast(1.1) saturate(1.2) brightness(1.03)')+O('linear-gradient(90deg,#053018 0,#053018 38%,#05301800 56%)')
+L('uber.jpg',250,28,22,-3,0)+T('15 €',28,205,165)+B('COMPTOIR',318,238,88,'#fff','#111')+T('22 €',28,400,250,'#ffd400')+B('LIVRÉ',468,500,125,'#ff2a1f'),
assurance:O('radial-gradient(circle at 70% 45%,#ff7a3a,#c02f06)')+I('assurance_casse.png',760,-150,-20,'filter:contrast(1.1) brightness(1.1) drop-shadow(0 24px 26px #0009)')
+T('10 €',555,34,215)+B('PAYÉS',930,96,112,'#0b0b0b')+T('2 €',555,330,285,'#ffe600')+B('RENDUS',930,436,104,'#0b0b0b'),
lunettes:I('vinted_barbu.jpg',980,350,-40,'filter:contrast(1.08) saturate(1.1)')+O('linear-gradient(90deg,#5b0f14 0,#5b0f14 32%,#5b0f1400 54%)')
+L('lunettes_rayban.jpg',235,24,36,0,10)+T('=',290,28,150)+`<div style="position:absolute;left:376px;top:36px;width:270px;height:143px;background:#fff;box-shadow:0 8px 16px #0008;display:flex;align-items:center;justify-content:center"><img src="${b('lunettes_prada.jpg')}" style="width:246px"></div>`
+T('MÊME',24,275,215)+B('FABRICANT ?',28,520,128,'#ffd400','#111',-2),
temu:O('radial-gradient(circle at 40% 55%,#ff8a1f,#e24f00)')+I('chargeur.png',900,-30,150,'filter:contrast(1.12) brightness(1.06) drop-shadow(0 30px 26px #0009)')
+`<div style="position:absolute;left:28px;top:24px;width:230px;height:230px;border-radius:36px;overflow:hidden;box-shadow:0 10px 18px #0007"><img src="${b('temu_logo.png')}" style="width:250px;margin:-10px"></div>`
+T('26 SUR 27',430,24,205)+B('RECALÉS',690,470,165,'#fff','#d5130a',-4)
})};
