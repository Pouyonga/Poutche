const T=(t,x,y,s,c='#fff',e='')=>`<div style="position:absolute;left:${x}px;top:${y}px;font-size:${s}px;line-height:1;color:${c};-webkit-text-stroke:${Math.round(s*.085)}px #0b0b0b;paint-order:stroke fill;filter:drop-shadow(0 6px 5px #0008);${e}">${t}</div>`;
const B=(t,x,y,s,bg,c='#fff',r=0)=>`<div style="position:absolute;left:${x}px;top:${y}px;font-size:${s}px;line-height:1;padding:${s*.12}px ${s*.2}px ${s*.16}px;background:${bg};color:${c};transform:rotate(${r}deg);box-shadow:0 8px 14px #0007">${t}</div>`;
const S=(d,c='#ff2a1f',w=14)=>`<svg style="position:absolute;inset:0;filter:drop-shadow(0 5px 4px #0009)" width="1280" height="720"><path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
module.exports=({I,O,TAG,FIC,b})=>{const L=(f,w,x,y,r=0,p=10)=>`<div style="position:absolute;left:${x}px;top:${y}px;background:#fff;padding:${p}px;transform:rotate(${r}deg);box-shadow:0 8px 16px #0008"><img src="${b(f)}" style="display:block;width:${w}px"></div>`;
const TEMU=(w,x,y,r=0)=>`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w}px;border-radius:${w*.18}px;overflow:hidden;border:8px solid #fff;transform:rotate(${r}deg);box-shadow:0 10px 18px #0008"><img src="${b('temu_logo.png')}" style="width:${w*1.36}px;margin:-${w*.2}px"></div>`;
const MOT=(t,w,h,x,y,s,bg,c,ls=0)=>`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:${bg};color:${c};font-size:${s}px;letter-spacing:${ls}px;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 16px #0008">${t}</div>`;
const IM=(f,w,h,x,y,iw)=>`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 16px #0008"><img src="${b(f)}" style="width:${iw}px"></div>`;
return({
parfums:O('radial-gradient(circle at 24% 40%,#5a9a75,#0d2418 72%)')+`<div style="position:absolute;left:30px;top:640px;width:570px;height:50px;border-radius:50%;background:#000b;filter:blur(14px)"></div>`+I('jc1.png',245,22,122,'filter:contrast(1.08) saturate(1.2)')+I('lac.png',405,215,52,'filter:contrast(1.08) saturate(1.2)')
+T('100 €',660,20,205)+T('ENVIRON',1022,256,70,'#ffd400')+T('1 €',670,232,310,'#ffd400')+B('DE PARFUM',664,560,106,'#fff','#111'),
ikea:O('radial-gradient(circle at 72% 35%,#2f8df0,#0a4a97)')+I('homme.png',1220,390,110,'filter:contrast(1.08) saturate(1.1) brightness(1.22) drop-shadow(0 0 22px #0008)')+I('chariot1.png',1010,-60,330,'filter:contrast(1.1) saturate(1.45) brightness(1.55) drop-shadow(0 -4px 26px #000a)')
+L('ikea_logo.jpg',245,26,30,-3,8)+T('JUSTE',322,20,150,'#ffdb00')+T('UN TRUC ?',26,176,165,'#ffdb00'),
ecoles:I('ecoles_tete.jpg',1180,330,-740,'filter:contrast(1.08) saturate(1.2) brightness(1.06)')+O('linear-gradient(90deg,#0b1a44 0,#0b1a44 42%,#0b1a4400 60%)')
+B('ÉCOLE PRIVÉE',28,26,88,'#2f6bff')+T('10 000 €',26,150,172,'#ffd400')+T('/AN',605,196,104,'#ffd400')+T('25 %',26,358,215)+B('EN SALAIRES',32,582,96,'#fff','#111'),
tesla:`<div style="position:absolute;left:0;top:0;width:820px;height:720px;overflow:hidden">`+I('tesla_blanche_rue.jpg',1500,-160,-330,'filter:brightness(.55) blur(5px)')+O('linear-gradient(180deg,#0a1230 0,#0a123088 60%,#0a123000)')+I('tesla_blanche.png',830,-50,318,'filter:contrast(1.1) brightness(1.12) drop-shadow(0 18px 18px #000)')+`<div style="position:absolute;left:84px;top:577px;width:176px;height:60px;background:#f4f4f4;color:#111;font-size:50px;letter-spacing:5px;display:flex;align-items:center;justify-content:center;transform:rotate(1deg)">TESLA</div></div>`
+`<div style="position:absolute;inset:0;background:#fff;clip-path:polygon(812px 0,100% 0,100% 100%,712px 100%)"></div><div style="position:absolute;inset:0;background:#c4121d;clip-path:polygon(820px 0,100% 0,100% 100%,720px 100%)">`+I('tesla_homme.png',1180,560,-90,'filter:contrast(1.06)')+`</div>`
+T('−8 500 €',22,20,190)+B('EN UNE NUIT',28,222,100,'#e31937'),
ubereats:I('ubereats_burger.jpg',900,520,-225,'filter:contrast(1.12) saturate(1.3) brightness(1.06)')+O('linear-gradient(90deg,#06401f 0,#06401f 45%,#06401f00 59%)')
+L('uber.jpg',270,28,24,-3,0)+T('15 €',26,232,150)+B('COMPTOIR',312,256,82,'#fff','#111')+T('22 €',22,430,225,'#ffd400')+B('LIVRÉ',425,480,112,'#ff2a1f'),
assurance:O('radial-gradient(circle at 25% 45%,#ff7a3a,#7a1c02 80%)')+I('assurance_blonde2.png',760,-160,10,'filter:contrast(1.1) saturate(1.15) drop-shadow(0 0 22px #0009)')+I('assurance_casse.png',430,-60,330,'filter:contrast(1.1) brightness(1.15) drop-shadow(0 0 26px #000c)')
+B('ASSURANCE',590,24,92,'#0b0b0b')+T('10 €',585,165,165)+T('PAYÉS',905,190,125)+T('2 €',585,365,240,'#ffe600')+T('RENDUS',905,440,125,'#ffe600'),
lunettes:I('vinted_barbu.jpg',980,440,-10,'filter:contrast(1.08) saturate(1.1)')+O('linear-gradient(90deg,#6b1017 0,#6b1017 41%,#6b101700 60%)')
+IM('lunettes_rayban.jpg',262,190,24,24,252)+T('+',292,48,120)+IM('lunettes_prada.jpg',262,190,360,24,254)
+T('MÊME',24,256,225)+B('FABRICANT',28,508,146,'#ffd400','#111',-2),
temu:O('radial-gradient(circle at 25% 50%,#5a2a10,#160a05 80%)')+I('chargeur.png',830,-255,100,'filter:contrast(1.1) brightness(1.05) drop-shadow(0 26px 24px #000c)')
+TEMU(225,655,430,-4)+T('26 SUR 27',612,30,165,'#ff8a1f')+MOT('CHARGEURS',600,140,618,232,120,'#fff','#111',2)
+`<div style="position:absolute;left:70px;top:235px;font-size:150px;line-height:1;padding:6px 26px 14px;color:#e0140a;border:14px solid #e0140a;border-radius:14px;background:#ffffffd9;transform:rotate(-12deg)">RECALÉS</div>`
})};
