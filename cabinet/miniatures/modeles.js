// une fiche par sujet ; I image, O voile, TAG étiquette, FIC ficelle
module.exports=({I,O,TAG,FIC,b})=>({
renault:`<div style="position:absolute;inset:0;transform:translate(30px,0)">`+I('clio_orange.jpg',1500,-130,-190,'filter:brightness(.34) saturate(.4) contrast(1.15) blur(3px)')+I('clio_orange_detour.png',1500,-130,-190,'filter:contrast(1.1) saturate(1.2) brightness(1.14)')+`</div>`+O('linear-gradient(90deg,#000 0,#0000 10%)')
+TAG(22,376,770,270,-4,[['PAS À VOUS',160]])
+FIC('M 292 188 C 200 230 70 330 50 505',11),
permis:I('tole_nuit.jpg',2295,-290,-150,'filter:brightness(1.05) contrast(1.06)')
+`<div style="position:absolute;left:30px;top:46px;width:628px;height:628px;border-radius:50%;overflow:hidden;box-shadow:0 20px 34px #000d,0 0 0 5px #cfcfcf"><img src="${b('disque_a.jpg')}" style="width:100%"><div style="position:absolute;inset:0;background:linear-gradient(125deg,#fff0 45%,#0003 100%);box-shadow:inset -8px -10px 18px #0004;border-radius:50%"></div></div>`
+TAG(618,52,640,270,4,[['1 967 €',196]])
+FIC('M 560 150 C 590 80 660 90 650 188',11),
perrier:I('casier_ouvert.jpg',1390,-90,-30)+O('#0000')
+I('per_goutte.png',318,190,-26,'filter:contrast(1.08) saturate(1.2) brightness(1.14) drop-shadow(0 0 26px #000c)')
+TAG(452,60,806,270,3,[['<span style="font-size:96px;vertical-align:10px">«</span> DISSIMULÉS <span style="font-size:96px;vertical-align:10px">»</span>'.replace(/> D/,'>\u2009D').replace(/S </,'S\u2009<'),127]])
+FIC('M 352 84 C 410 60 470 90 482 190',11),
});
