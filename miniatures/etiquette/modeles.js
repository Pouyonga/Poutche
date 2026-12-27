// une fiche par vidéo ; I image, O voile, TAG étiquette, FIC ficelle
module.exports=({I,O,TAG,FIC,b})=>({
parfums:I('flacon.jpg',2350,-60,-455,'filter:contrast(1.18) saturate(1.45)')+O('radial-gradient(circle at 32% 60%,#0000 35%,#0009)')
+TAG(690,200,550,370,4,[['FAIT',175],['PAR QUI ?',130,'#b3261e']])+FIC('M 480 250 C 560 170 660 260 716 382',11),
ikea:O('radial-gradient(circle at 50% 45%,#1f73d8,#0a3f93)')+I('chariot1.png',1190,30,30,'filter:contrast(1.14) saturate(1.35) brightness(1.18) drop-shadow(0 24px 20px #0009)')
+TAG(520,14,740,220,3,[['JUSTE UN TRUC ?',106]],'#ffdb00'),
ecoles:I('livre.jpg',1620,-330,-70,'filter:contrast(1.1) saturate(1.15) brightness(1.04)')
+TAG(700,320,560,280,4,[['25 %',165],['POUR LES SALAIRES',62,'#b3261e']])+FIC('M 660 280 C 690 330 700 400 726 470',11),
tesla:I('tesla_fond.jpg',1700,-230,-330,'filter:brightness(.42) saturate(.6) blur(6px)')+I('tesla.png',1240,20,110,'filter:contrast(1.08) brightness(1.08) drop-shadow(0 26px 22px #000)')
+TAG(16,40,700,260,-3,[['−8 500 €',160],['EN JANVIER 2023',56,'#b3261e']]),
ubereats:I('sacvert.jpg',1500,-190,-60,'filter:contrast(1.08) saturate(1.15) brightness(1.08)')
+TAG(600,270,650,320,4,[['30 %',185],['POUR QUI ?',98]])+FIC('M 660 110 C 740 180 660 330 626 420',11),
assurance:O('radial-gradient(circle at 35% 40%,#ff7a3a,#c93508)')+I('tel.png',900,-60,-60,'filter:contrast(1.1) brightness(1.1) drop-shadow(0 24px 26px #0009)')
+TAG(600,240,660,300,4,[['2 € SUR 10',130],['REVIENNENT AUX CLIENTS',54,'#b3261e']])+FIC('M 560 200 C 640 210 645 300 628 370',11),
lunettes:I('barbu.jpg',1420,0,-10,'filter:contrast(1.06) saturate(1.1)')
+TAG(12,440,470,250,-4,[['340 €',165],['EN MOYENNE',54,'#b3261e']])+FIC('M 420 96 C 330 260 50 380 40 560',11),
temu:O('radial-gradient(circle at 40% 40%,#fff,#cfd6df)')+I('temu_boite.png',800,-20,-250,'filter:contrast(1.08) saturate(1.15) drop-shadow(0 26px 26px #0008)')
+TAG(570,60,690,310,4,[['26 SUR 27',150],['CHARGEURS RECALÉS',72,'#b3261e']]),
});
