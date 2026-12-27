const T=(t,x,y,s,c='#fff',e='')=>`<div style="position:absolute;left:${x}px;top:${y}px;font-size:${s}px;line-height:1;color:${c};-webkit-text-stroke:${Math.round(s*.085)}px #0b0b0b;paint-order:stroke fill;filter:drop-shadow(0 6px 5px #0008);${e}">${t}</div>`;
const B=(t,x,y,s,bg,c='#fff',r=0)=>`<div style="position:absolute;left:${x}px;top:${y}px;font-size:${s}px;line-height:1;padding:${s*.12}px ${s*.2}px ${s*.16}px;background:${bg};color:${c};transform:rotate(${r}deg);box-shadow:0 8px 14px #0007">${t}</div>`;
const S=(d,c='#ff2a1f',w=14)=>`<svg style="position:absolute;inset:0;filter:drop-shadow(0 5px 4px #0009)" width="1280" height="720"><path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
module.exports=({I,O,TAG,FIC,b})=>{const L=(f,w,x,y,r=0,p=10)=>`<div style="position:absolute;left:${x}px;top:${y}px;background:#fff;padding:${p}px;transform:rotate(${r}deg);box-shadow:0 8px 16px #0008"><img src="${b(f)}" style="display:block;width:${w}px"></div>`;
const TEMU=(w,x,y,r=0)=>`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w}px;border-radius:${w*.18}px;overflow:hidden;border:8px solid #fff;transform:rotate(${r}deg);box-shadow:0 10px 18px #0008"><img src="${b('temu_logo.png')}" style="width:${w*1.36}px;margin:-${w*.2}px"></div>`;
const MOT=(t,w,h,x,y,s,bg,c,ls=0)=>`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:${bg};color:${c};font-size:${s}px;letter-spacing:${ls}px;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 16px #0008">${t}</div>`;
const IM=(f,w,h,x,y,iw)=>`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 16px #0008"><img src="${b(f)}" style="width:${iw}px"></div>`;
return({
parfums:O('radial-gradient(circle at 24% 45%,#4f8a66,#0d2418 72%)')+I('jc1.png',262,2,95,'filter:contrast(1.08) saturate(1.2) drop-shadow(0 18px 18px #000a)')+I('lac.png',420,195,60,'filter:contrast(1.08) saturate(1.2) drop-shadow(0 22px 22px #000b)')
+T('100 €',668,26,150)+MOT('PAYÉS',230,104,1020,52,84,'#fff','#111')+T('≈',650,275,190,'#ffd400')+T('1 €',765,190,350,'#ffd400')+B('DE PARFUM',668,566,100,'#fff','#111'),
ikea:O('radial-gradient(circle at 72% 35%,#2f8df0,#0a4a97)')+I('homme.png',1180,360,130,'filter:contrast(1.1) saturate(1.15) brightness(1.2) drop-shadow(0 0 22px #0008)')+I('chariot1.png',840,-60,345,'filter:contrast(1.12) saturate(1.35) brightness(1.3) drop-shadow(0 0 26px #000b)')
+L('ikea_logo.jpg',245,26,34,-3,8)+T('JUSTE',318,22,165,'#ffdb00')+T('UN TRUC ?',26,192,178,'#ffdb00'),
ecoles:I('ecoles_pere.jpg',1290,95,-235,'filter:contrast(1.08) saturate(1.1)')+O('linear-gradient(90deg,#0b1a44 0,#0b1a44 43%,#0b1a4400 60%)')
+T('10 000 €',26,22,195)+B('PAYÉS PAR AN',32,230,84,'#fff','#111')+T('25 %',26,375,220,'#ffd400')+B('EN SALAIRES',32,592,88,'#ffd400','#111'),
tesla:O('radial-gradient(circle at 40% 65%,#8f1016,#25060a 75%)')+I('tesla_blanche.png',800,-60,365,'filter:contrast(1.1) brightness(1.12) drop-shadow(0 18px 18px #000)')+I('tesla_homme.png',760,640,40,'filter:contrast(1.06) drop-shadow(0 0 24px #000a)')
+T('53 490 €',28,16,130)+S('M 20 92 L 490 72','#ff2a1f',12)+T('44 990 €',26,148,200,'#ffd400')+MOT('TESLA',215,84,548,34,62,'#e31937','#fff',6)+B('EN UNE NUIT',26,590,92,'#fff','#c4121d',-2),
ubereats:I('ubereats_burger.jpg',860,535,-200,'filter:contrast(1.1) saturate(1.2) brightness(1.05)')+O('linear-gradient(90deg,#06401f 0,#06401f 44%,#06401f00 57%)')
+MOT('<span style="font-family:Poppins,Arial;font-weight:600">Uber <b style="color:#06c167">Eats</b></span>',400,104,28,24,78,'#000','#fff')+T('15 €',28,150,130)+B('COMPTOIR',285,164,86,'#fff','#111')+T('22 €',22,290,290,'#ffd400')+B('LIVRÉ',32,582,104,'#ff2a1f'),
assurance:O('radial-gradient(circle at 70% 45%,#ff7a3a,#c02f06)')+I('assurance_casse.png',700,-190,10,'filter:contrast(1.1) brightness(1.1) drop-shadow(0 24px 26px #0009)')
+B('ASSURANCE',508,22,96,'#0b0b0b')+T('10 €',500,172,195)+T('PAYÉS',868,204,140)+T('2 €',500,400,265,'#ffe600')+T('RENDUS',868,478,140,'#ffe600'),
lunettes:I('vinted_barbu.jpg',980,440,-40,'filter:contrast(1.08) saturate(1.1)')+O('linear-gradient(90deg,#6b1017 0,#6b1017 41%,#6b101700 60%)')
+IM('lunettes_rayban.jpg',285,165,24,24,260)+T('+',318,30,140)+IM('lunettes_prada.jpg',285,165,402,24,255)
+T('MÊME',24,262,235)+B('FABRICANT ?',28,528,136,'#ffd400','#111',-2),
temu:O('radial-gradient(circle at 25% 55%,#ffb03a,#e24f00 75%)')+I('chargeur.png',900,-300,158,'filter:contrast(1.1) brightness(1.05) drop-shadow(0 26px 24px #0009)')
+TEMU(215,26,22,-4)+T('26 SUR 27',618,36,172)+MOT('CHARGEURS',632,140,618,232,128,'#0b0b0b','#fff',3)+B('RECALÉS',628,400,170,'#fff','#d5130a',-4)
})};
