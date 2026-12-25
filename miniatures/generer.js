// Miniatures 1280x720 : photo pleine largeur + texte énorme. usage : node miniatures/generer.js [filtre] [marque]
// Couleurs : celles de la marque (miniatures/couleurs.json), d'après l'argument ou le début du nom (ikea_A_... -> ikea) ; sinon jaune et rouge.
// Le coin bas droit reste libre (YouTube y affiche la durée).
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const D=__dirname,b=f=>`data:image/jpeg;base64,${fs.readFileSync(path.join(D,'sources',f)).toString('base64')}`;
// photo : fichier, largeur affichée, décalage x/y, réglages ; ombre : côté assombri ; t : lignes de texte [texte, taille, classe]
const P=(f,w,x,y,s='saturate(1.3) contrast(1.12) brightness(1.08)')=>`<img src="${b(f)}" style="position:absolute;width:${w}px;left:${x}px;top:${y}px;filter:${s}">`;
const O=c=>`<div style="position:absolute;inset:0;background:${c}"></div>`;
const T=(x,y,l,r=0)=>`<div style="position:absolute;left:${x}px;top:${y}px;transform:rotate(${r}deg);transform-origin:0 0">${l.map(([t,s,c='j'])=>`<div class="${c}" style="font-size:${s}px">${t}</div>`).join('')}</div>`;
const G='linear-gradient(90deg,rgba(0,0,0,.88) 0,rgba(0,0,0,.6) 38%,transparent 62%)',B='linear-gradient(0deg,rgba(0,0,0,.92) 0,rgba(0,0,0,.65) 35%,transparent 62%)';
const croix=(x,y,w,h)=>`<svg style="position:absolute;left:${x}px;top:${y}px;filter:drop-shadow(0 6px 10px #000)" width="${w}" height="${h}" viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M6 6L94 94M94 6L6 94" stroke="#f01820" stroke-width="13" stroke-linecap="round"/></svg>`;
const cercle=(x,y,w,h)=>`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;border:14px solid #f01820;border-radius:50%;box-shadow:0 4px 16px #000a"></div>`;
// panneau penché avec bord blanc : x, y, largeur, hauteur, photo, largeur affichée, décalages
const PAN=(x,y,w,h,f,pw,px,py)=>`<div style="position:absolute;left:${x}px;top:${y-14}px;width:${w}px;height:${h+14}px;background:#fff;clip-path:polygon(24px 0,100% 0,calc(100% - 24px) 100%,0 100%)"><div style="position:absolute;inset:0 7px 8px 7px;overflow:hidden;clip-path:polygon(24px 0,100% 0,calc(100% - 24px) 100%,0 100%)">${P(f,pw,px,py+14,'saturate(1.25) contrast(1.08) brightness(1.12)')}</div></div>`;
// plaque penchée avec le logo Vinted : x, y, largeur, angle ; trait rouge qui barre un prix : x, y, longueur
const LOGO=(x,y,w,r)=>`<img src="${b('vinted_logo.jpg')}" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;transform:rotate(${r}deg);border:8px solid #fff;box-shadow:0 10px 26px #000b">`;
const BARRE=(x,y,w)=>`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:18px;background:#f01820;transform:rotate(-14deg);box-shadow:0 4px 10px #000a"></div>`;
const IK=(x,y,w,r)=>`<img src="${b('ikea_logo.jpg')}" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;transform:rotate(${r}deg);border:8px solid #fff;box-shadow:0 10px 26px #000b">`;
const DUEL=P('gifi_nuit.jpg',1560,-560,-205,'contrast(1.08) brightness(1.15)')+`<div style="position:absolute;inset:0;background:#fff;clip-path:polygon(680px 0,100% 0,100% 100%,590px 100%)"></div><div style="position:absolute;inset:0;clip-path:polygon(692px 0,100% 0,100% 100%,602px 100%)">${P('action_cliente.jpg',1730,95,-392,'contrast(1.08) saturate(1.15) brightness(1.08)')}</div>`;
// fond uni prolongeant celui du studio ; portrait fondu à gauche : fichier, largeur, décalages, début du fondu (%) ; étiquette penchée
const FOND=c=>O(c);
const PORT=(f,w,x,y,m,s='saturate(1.2) contrast(1.08) brightness(1.15)')=>`<div style="position:absolute;inset:0;-webkit-mask-image:linear-gradient(90deg,transparent ${x/12.8}%,#000 ${x/12.8+m}%)">${P(f,w,x,y,s)}</div>`;
const TAG=(f,x,y,w,r)=>`<img src="${b(f)}" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;transform:rotate(${r}deg);border-radius:14px;box-shadow:0 12px 30px #000b">`;
// V15 : friche assombrie, visage détouré (x, y, largeur), carte logo penchée (fichier, x, y, largeur, angle)
const FRICHE=P('marques_usine.jpg',1400,-60,-30,'saturate(.75) contrast(1.15) brightness(.72)')+O('linear-gradient(90deg,rgba(0,0,0,.72) 0,rgba(0,0,0,.4) 45%,transparent 75%)');
const HOMME=(x,y,w)=>`<img src="data:image/png;base64,${fs.readFileSync(path.join(D,'sources','marques_homme.png')).toString('base64')}" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;filter:saturate(1.25) contrast(1.08) brightness(1.12) drop-shadow(0 0 5px #fff) drop-shadow(0 0 5px #fff) drop-shadow(0 0 26px #000b)">`;
const CARTE=(f,x,y,w,r)=>`<img src="${b(f)}" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;transform:rotate(${r}deg);border-radius:10px;box-shadow:0 10px 26px #000c">`;
// produit détouré (PNG) : fichier, largeur, x, y, rotation
const PR=(f,w,x,y,r=0)=>`<img src="data:image/png;base64,${fs.readFileSync(path.join(D,'sources',f)).toString('base64')}" style="position:absolute;width:${w}px;left:${x}px;top:${y}px;transform:rotate(${r}deg);filter:saturate(1.15) brightness(1.08) drop-shadow(0 0 5px #fff) drop-shadow(0 12px 16px #000b)">`;
const ENC=P('imprimantes_encre.jpg',1400,-60,-30,'saturate(1.3) contrast(1.05) brightness(.8)')+O('linear-gradient(0deg,rgba(20,0,14,1) 8%,rgba(20,0,14,.75) 38%,transparent 66%)');
const TV=(w,x,y)=>`<div style="position:absolute;inset:0;background:radial-gradient(circle at 30% 30%,#7a0a12,#120204 70%)"></div>`+P('netflix_ecran.jpg',w,x,y,'saturate(1.25) contrast(1.15) brightness(.95)')+O('linear-gradient(90deg,transparent 53%,rgba(30,2,5,1) 59%)')+O('linear-gradient(0deg,#120204 40%,rgba(18,2,4,.9) 48%,transparent 57%)');
const PERS=(f,w,x,y)=>`<img src="data:image/png;base64,${fs.readFileSync(path.join(D,'sources',f)).toString('base64')}" style="position:absolute;width:${w}px;left:${x}px;top:${y}px;filter:saturate(1.25) contrast(1.1) brightness(1.15) drop-shadow(0 0 22px rgba(255,40,50,.75))">`;
const M={
 // V07 Costco et V09 Soldes (nouvelles versions) : portraits Burst sur leur fond de studio, marque montrée à part (panneau, étiquette)
 costco_D_stop:FOND('#04284a')+PORT('costco_homme.jpg',1500,165,-110,24)+O('linear-gradient(90deg,rgba(2,20,44,.75) 0,transparent 45%)')+PAN(-20,0,640,290,'costco_logo.jpg',1500,-480,-272)+T(38,318,[['PAYER POUR',122],['ENTRER ?!',122,'r']]),
 soldes_D_doute:FOND('#0c5470')+PORT('soldes_doute.jpg',1330,215,-40,22,'saturate(1.08) contrast(1.08) brightness(1.15)')+TAG('soldes_tag.jpg',75,-22,265,-8)+T(38,408,[['BONNE',138],['AFFAIRE ?',138]]),
 costco_A_payer:P('costco_soir.jpg',2150,-365,-255)+O(B)+T(45,320,[['PAYER POUR',140,'b'],['ENTRER ?!',185]]),
 costco_B_centimes:`<div style="position:absolute;inset:0;-webkit-mask-image:linear-gradient(#000 45%,transparent 66%)">${P('costco_logo.jpg',2100,-420,-370)}</div>`+O(B)+T(45,365,[['2 CENTIMES',205],['DE MARGE PAR DOLLAR',74,'r']]),
 costco_C_cartes:P('costco_soir.jpg',2150,-365,-255)+O(B)+T(45,365,[['5,9 MILLIARDS $',185],['JUSTE AVEC UNE CARTE',74,'r']]),
 // V11 Banques : personnages tirés de clips Mixkit (licence gratuite), enseignes en panneaux séparés (collage assumé)
 banques_A_taux:P('banques_choc.jpg',1500,-150,-70,'saturate(1.15) contrast(1.1) brightness(1.5)')+O('linear-gradient(270deg,rgba(0,10,40,1) 0,rgba(0,10,40,.92) 42%,transparent 60%)')+PAN(620,0,336,290,'banques_bnp.jpg',560,-28,-8)+PAN(944,0,336,290,'banques_sg.jpg',2150,-930,-215)+T(625,298,[['0,05 %',205],['C’EST TOUT ?!',96,'r']]),
 banques_B_553:P('banques_appel.jpg',1420,-100,-60,'saturate(1.2) contrast(1.1) brightness(1.15)')+O('linear-gradient(270deg,rgba(0,10,40,1) 0,rgba(0,10,40,.92) 42%,transparent 60%)')+PAN(600,0,238,220,'banques_bnp.jpg',620,-32,-15)+PAN(826,0,238,220,'banques_sg.jpg',2950,-1500,-335)+PAN(1052,0,238,220,'banques_bourso.jpg',1500,-138,-315)+T(650,210,[['553',235],['MILLIARDS €',122,'b'],['QUI EN PROFITE ?',70,'r']]),
 banques_C_quipaie:P('banques_homme.jpg',1400,-20,-40,'saturate(1.2) contrast(1.15) brightness(1.25)')+O('linear-gradient(90deg,rgba(0,10,40,1) 0,rgba(0,10,40,.9) 38%,transparent 56%)')+PAN(-10,0,316,270,'banques_bnp.jpg',530,-28,-8)+PAN(294,0,316,270,'banques_sg.jpg',2000,-862,-198)+T(40,280,[['QUI PAIE ?',200],['VOUS, SANS LE VOIR',76,'r']]),
 // V06 Vinted (nouvelle version) : couple d'après le clip d'illustration ; enseigne = lettres relevées sur la photo du siège
 vinted_A_deja:P('vinted_couple.jpg',1400,-80,-68,'saturate(1.25) contrast(1.1) brightness(1.3)')+O('linear-gradient(0deg,rgba(0,20,24,.95) 0,rgba(0,20,24,.55) 22%,transparent 36%)')+LOGO(955,26,300,3)+T(40,532,[['DÉJÀ EN VENTE ?!',150]]),
 vinted_B_etiquette:P('vinted_pull.jpg',1500,-330,-60,'saturate(1.25) contrast(1.08) brightness(1.1)')+O('linear-gradient(270deg,rgba(0,20,24,.96) 0,rgba(0,20,24,.88) 40%,transparent 60%)')+LOGO(790,40,420,-3)+T(690,205,[['5 €',140,'b']])+BARRE(680,285,215)+T(690,335,[['5,95 €',205]])+T(690,575,[['HORS LIVRAISON',76,'r']]),
 // V12 GiFi : duel nuit / jour, sources préparées par gifi_nuit.py
 gifi_A_duel:DUEL+T(35,318,[['TOUS',178,'b'],['PARTIS ?',178]]),
 gifi_B_ici:DUEL+T(35,400,[['PARTIS…',172]])+T(672,430,[['ICI !',150]]),
 gifi_C_nuit:P('gifi_nuit.jpg',1750,-400,-160,'saturate(1.15) contrast(1.1) brightness(1.15)')+O('linear-gradient(0deg,rgba(0,0,0,.8) 0,transparent 45%)')+T(45,440,[['OÙ SONT-ILS ?',205]]),
 // V14 Médicaments : photo de plaquette détourée (vraie photo, marque et lot effacés), vraies flammes, vraie pharmacie
 // ski : couleurs « neige et ciel » ; le masque reflète le prix (A), prix géant (B), siège vide (C)
ski_A_reflet:P('ski_masque.jpg',2333,-560,-440,'saturate(1.35) contrast(1.15) brightness(1.2)')+O('radial-gradient(ellipse 330px 190px at 860px 260px,transparent 60%,rgba(30,120,240,.38) 100%)')+`<div style="position:absolute;left:622px;top:158px;font-size:205px;line-height:1;color:#fff;transform:rotate(4deg) skewX(-4deg);text-shadow:0 0 26px #fff9,0 6px 10px #0009">84 €</div>`+T(40,60,[['POUR',165,'b'],['QUI ?',215]]),
ski_D_journee:P('ski_masque.jpg',2333,-560,-440,'saturate(1.35) contrast(1.15) brightness(1.2)')+O('radial-gradient(ellipse 330px 190px at 860px 260px,transparent 60%,rgba(30,120,240,.38) 100%)')+`<div style="position:absolute;left:622px;top:158px;font-size:205px;line-height:1;color:#fff;transform:rotate(4deg) skewX(-4deg);text-shadow:0 0 26px #fff9,0 6px 10px #0009">84 €</div>`+T(40,60,[['LA',150,'b'],['JOURNÉE',150],['DE SKI ?!',92,'r']]),
ski_B_geant:P('ski_masque.jpg',1660,-140,-310,'saturate(1.4) contrast(1.15) brightness(1.2)')+O('linear-gradient(90deg,rgba(10,90,220,.75) 0,rgba(30,130,240,.45) 35%,transparent 62%)')+T(40,90,[['84 €',270]])+T(40,420,[['LA JOURNÉE ?!',92,'r']]),
ski_C_siege:P('ski_siege.jpg',2100,-820,-330,'saturate(1.25) contrast(1.1) brightness(1.1)')+O(G)+T(40,110,[['84 €',250],['ET VIDE ?',130,'b']]),
// V18 roses : femme déçue avec une seule rose (A), rose sur la table (B), bouquet dans le noir (C)
roses_A_banc:'<div style="position:absolute;inset:0;background:#2a0610"></div>'+P('roses_banc.jpg',1010,330,-140,'saturate(1.25) contrast(1.1) brightness(1.05)')+O('linear-gradient(90deg,#2a0610 0,#2a0610 26%,rgba(42,6,16,.75) 38%,transparent 54%)')+T(40,90,[['74 €',290]])+T(40,430,[['DONT 15 €',120,'b'],['DE FLEURS ?!',92,'r']]),
roses_B_table:P('roses_table.jpg',1500,-60,-130,'saturate(1.35) contrast(1.12) brightness(1.08)')+O('linear-gradient(270deg,rgba(42,6,16,.95) 0,rgba(42,6,16,.8) 32%,transparent 52%)')+T(730,70,[['74 €',250]])+T(730,360,[['15 € DE',130,'b'],['FLEURS',110,'r']]),
roses_C_triste:P('roses_triste.jpg',1500,60,-90,'saturate(1.35) contrast(1.12) brightness(1.9)')+O('linear-gradient(90deg,rgba(42,6,16,.95) 0,rgba(42,6,16,.6) 36%,transparent 52%)')+T(40,90,[['74 €',290]])+T(40,400,[['15 € DE',130,'b'],['FLEURS',110,'r']]),
// V19 parfums : visuels publiés par Interparfums (rapport annuel 2025, à créditer)
parfums_A_lacoste:'<div style="position:absolute;inset:0;background:linear-gradient(120deg,#3a1466,#16052c)"></div>'+PAN(-46,0,676,760,'parfums_lacoste.jpg',622,34,-140)+T(668,22,[['100 €',245,'b']])+T(668,284,[['1 €',265]])+T(668,560,[['DE PARFUM',92,'r']]),
// V20 IKEA : photo du sac bleu publiée par ikea.com, logo relevé sur le plan officiel du magasin de Caen (à créditer)
ikea_A_truc:P('ikea_sac.jpg',850,-62,-6,'saturate(1.35) contrast(1.12) brightness(1.08)')+`<div style="position:absolute;inset:0;background:linear-gradient(160deg,#ffe23a,#ffc800);clip-path:polygon(782px 0,100% 0,100% 100%,690px 100%)"></div>`+IK(905,38,315,3)+T(762,232,[['JUSTE UN',134,'b'],['TRUC ?!',164,'r']]),
medicaments_A_brules:P('medicaments_feu.jpg',1280,0,0,'saturate(1.15) contrast(1.05)')+O('linear-gradient(90deg,rgba(0,0,0,.8) 0,rgba(0,0,0,.45) 36%,transparent 55%)')+T(40,110,[['PAS',185,'b'],['PÉRIMÉS',172]])+T(40,560,[['ET POURTANT BRÛLÉS',84,'r']]),
 medicaments_B_vingt:P('medicaments_vingt.jpg',1280,0,0,'saturate(1.2) contrast(1.05)')+T(40,70,[['8 PRESCRITS',138,'b'],['20 VENDUS',160]])+T(40,560,[['QUI PAIE LE RESTE ?',76,'r']]),
 medicaments_C_boite:P('medicaments_pharmacie.jpg',1280,0,0,'saturate(1.25) contrast(1.1) brightness(1.15)')+O('linear-gradient(90deg,rgba(0,0,0,.85) 0,rgba(0,0,0,.6) 36%,transparent 56%)')+T(40,250,[['TOUT PAYÉ,',130,'b'],['PAS FINI',165]])+T(40,590,[['NORMAL ?',74,'r']]),
 // V13 Netflix : visage détouré (photo fournie), vraie télé avec le mot NETFLIX (orange ramené au rouge)
 iphone_A_choc:P('iphone_dos.jpg',1330,-50,-160,'saturate(1.15) contrast(1.05) brightness(1.6)')+O('linear-gradient(0deg,rgba(2,6,20,1) 18%,rgba(2,6,20,.6) 42%,transparent 62%)')+PERS('iphone_homme.png',860,560,54).replace('rgba(255,40,50,.75)','rgba(90,180,255,.9)')+T(36,330,[['1 119 €',130,'b'],['+ 1 239 €',190]]),
 iphone_B_paye:P('iphone_dos.jpg',1330,-50,-160,'saturate(1.15) contrast(1.05) brightness(1.6)')+O('linear-gradient(0deg,rgba(2,6,20,1) 18%,rgba(2,6,20,.6) 42%,transparent 62%)')+PERS('iphone_homme.png',860,560,54).replace('rgba(255,40,50,.75)','rgba(90,180,255,.9)')+T(36,300,[['PAYÉ',160,'b'],['2 FOIS',190]]),
 iphone_C_dos:P('iphone_dos.jpg',1500,-60,-90,'saturate(1.3) contrast(1.12) brightness(1.45)')+O('linear-gradient(0deg,rgba(2,6,20,.9) 5%,transparent 60%)')+T(40,330,[['ET CE N’EST',130,'b'],['PAS FINI',190]]),
 imprimantes_A_encre:ENC+PERS('netflix_choc.png',830,560,-6).replace('rgba(255,40,50,.75)','rgba(255,70,170,.9)')+PR('imprimante_cartouches.png',560,20,14,-4)+T(36,400,[['102 €',245]]),
 imprimantes_B_duel:ENC+PR('imprimante_blanche.png',480,40,40,-4)+PR('imprimante_cartouches.png',640,590,20,3)+T(110,470,[['70 €',190,'b']])+T(600,430,[['102 €',245]]),
 imprimantes_C_visage:ENC+PERS('netflix_choc.png',800,590,0).replace('rgba(255,40,50,.75)','rgba(255,70,170,.9)')+PR('imprimante_blanche.png',330,20,20,-5)+T(350,60,[['70 €',150,'b']])+PR('imprimante_cartouches.png',400,10,350,-4)+T(330,420,[['102 €',200]]),
 netflix_A_plaid:TV(850,-52,-50)+PERS('netflix_plaid.png',900,520,-10)+T(36,318,[['8,99 €',128,'b'],['14,99 €',208]])+BARRE(24,384,360),
 netflix_B_choc:TV(900,-40,-60)+PERS('netflix_choc.png',800,530,-5)+T(36,330,[['+67 %',235]])+T(40,590,[['ET VOUS RESTEZ',84,'r']]),
 netflix_C_encore:TV(900,-40,-60)+PERS('netflix_plaid.png',900,520,-10)+T(36,340,[['ENCORE',150,'b'],['+ CHER ?',165]]),
 // V15 Marques disparues : visage détouré (vraie photo), usine à l'abandon (illustration), vrais logos
 marques_A_usine:FRICHE+HOMME(500,-10,1120)+CARTE('marques_vedette.jpg',400,186,290,5)+CARTE('marques_brandt.jpg',34,34,540,-4)+T(34,318,[['0 USINE',222,'b']])+T(38,585,[['VENDU 18,6 M€',84,'r']]),
 marques_B_nom:FRICHE+HOMME(560,0,1040)+CARTE('marques_brandt.jpg',45,45,600,-3)+T(38,330,[['ON VEND',150,'b'],['QUE LE NOM',165]]),
 marques_C_trio:FRICHE+HOMME(120,-5,1040)+CARTE('marques_brandt.jpg',20,60,400,-7)+CARTE('marques_thomson.jpg',860,60,400,6)+CARTE('marques_vedette.jpg',25,270,380,5)+T(200,470,[['QUI SE CACHE LÀ ?',150]]),
 // V16 Marques de distributeur : vrais pots des fiches Rappel Conso (même usine FR 59.165.030), photo d'illustration pour le visage
 mdd_A_usine:P('mdd_choc.jpg',2560,-575,-262,'saturate(1.2) contrast(1.1) brightness(1.22)')+O('linear-gradient(270deg,rgba(4,16,60,1) 0,rgba(4,16,60,.97) 50%,rgba(4,16,60,.55) 60%,transparent 68%)')+PR('mdd_laitiere.png',338,520,38,-4)+PR('mdd_casino.png',318,944,34,4)+T(872,95,[['=',150]])+T(530,385,[['MÊME USINE',154]])+T(536,580,[['POURQUOI PAYER PLUS ?',58,'r']]),
 // V22 Écoles de commerce, V23 Coca-Cola, V25 Uber Eats : vraies photos (Pexels), vraies bouteilles (Open Food Facts)
 ecoles_A_pere:P('ecoles_pere.jpg',1500,-60,-190,'saturate(1.25) contrast(1.1) brightness(1.08)')+O(G)+T(36,120,[['10 000 €',215],['POUR ÇA ?!',178,'b'],['ÉCOLE DE COMMERCE',72,'r']]),
 ecoles_B_tete:P('ecoles_tete.jpg',1420,60,-1080,'saturate(1.25) contrast(1.1) brightness(1.1)')+O(G)+T(36,120,[['10 000 €',215],['POUR ÇA ?!',178,'b'],['ÉCOLE DE COMMERCE',72,'r']]),
 ecoles_C_profs:P('ecoles_pere.jpg',1700,-140,-250,'saturate(1.25) contrast(1.1) brightness(1.08)')+O(G)+T(36,130,[['25 %',270],['POUR LES PROFS',125,'b'],['ET LE RESTE ?',84,'r']]),
 coca_A_double:O('radial-gradient(circle at 70% 45%,#ff2a30 0,#c40008 55%,#6a0004 100%)')+PR('coca_125.png',255,700,-60,-5)+PR('coca_carrefour.png',235,985,-20,5)+T(40,110,[['2 FOIS',215],['+ CHER',215],['POUR QUOI ?',92,'r']]),
 coca_B_femme:P('coca_femme.jpg',1500,-130,-480,'saturate(1.3) contrast(1.12) brightness(1.35)')+O(G)+T(36,130,[['+95 %',255],['ELLE PAIE',150,'b'],['QUOI ?',90,'r']]),
 coca_C_femme_duo:P('coca_femme.jpg',1500,100,-480,'saturate(1.3) contrast(1.12) brightness(1.4)')+O('linear-gradient(90deg,rgba(90,0,4,.98) 0,rgba(90,0,4,.85) 34%,transparent 56%)')+PR('coca_125.png',178,40,40,-4)+PR('coca_carrefour.png',165,270,60,4)+T(470,420,[['+95 %',215]]),
 // V24 Tesla : homme détouré (photo fournie), vraie Tesla rouge ou blanche
 tesla_A_rouge:P('tesla_rouge.jpg',1500,-330,-60,'saturate(1.3) contrast(1.15) brightness(1.1)')+O('linear-gradient(0deg,rgba(20,0,4,.96) 6%,rgba(20,0,4,.55) 40%,transparent 62%)')+PERS('tesla_homme.png',760,560,40).replace('rgba(255,40,50,.75)','rgba(255,255,255,.55)')+T(30,410,[['−8 500 €',190],['EN UNE NUIT',86,'r']]),
 tesla_B_blanche:O('linear-gradient(115deg,#f01f3f 0,#a3061f 55%,#3a0009 100%)')+PR('tesla_blanche.png',830,-50,292)+PERS('tesla_homme.png',790,575,14).replace('rgba(255,40,50,.75)','rgba(0,0,0,.6)').replace('contrast(1.1) brightness(1.15)','contrast(1.05) brightness(.97)')+T(28,34,[['−8 500 €',222]]),
 tesla_C_rayures:P('tesla_rouge.jpg',1400,-300,-20,'saturate(1.3) contrast(1.15) brightness(1.05)')+O('linear-gradient(0deg,rgba(20,0,4,.96) 6%,rgba(20,0,4,.5) 40%,transparent 62%)')+PERS('tesla_rayures.png',900,500,120).replace('rgba(255,40,50,.75)','rgba(255,255,255,.55)')+T(30,410,[['−8 500 €',190],['EN UNE NUIT',86,'r']]),
 ubereats_A_decu:P('ubereats_decu.jpg',1500,-130,-330,'saturate(1.2) contrast(1.1) brightness(1.08)')+O(G)+T(36,150,[['30 %',270],['CACHÉS',190,'b']]),
 ubereats_B_burger:P('ubereats_burger.jpg',1450,60,-420,'saturate(1.25) contrast(1.1) brightness(1.08)')+O(G)+T(36,120,[['15 €',240],['OU 22 € ?',170,'b'],['MÊME BURGER',84,'r']]),
 ubereats_C_sac:P('ubereats_sac.jpg',1100,250,-480,'saturate(1.25) contrast(1.1) brightness(1.25)')+O(G)+T(36,150,[['+20 %',250],['AVANT LES FRAIS',110,'b']]),
 coca_D_duel:P('coca_femme.jpg',1290,205,-370,'saturate(1.1) contrast(1.06) brightness(1.5)')+O('linear-gradient(90deg,rgba(150,0,8,1) 0,rgba(150,0,8,.92) 32%,transparent 58%)')+PR('coca_125.png',196,34,22,-4)+PR('coca_carrefour.png',182,262,44,4)+T(452,395,[['+95 %',182]])+T(462,585,[['POUR QUOI ?',84,'r']]),
 coca_E_femme:P('coca_femme.jpg',1560,10,-560,'saturate(1.1) contrast(1.06) brightness(1.5)')+O('linear-gradient(90deg,rgba(150,0,8,1) 0,rgba(150,0,8,.9) 36%,transparent 60%)')+T(36,120,[['+95 %',255],['MÊME GOÛT ?',135],['LE VRAI PRIX',84,'r']]),
 ubereats_D_homme:O('linear-gradient(90deg,#063d22 0,#0b5a34 45%,#c3cbc4 75%)')+PORT('ubereats_homme.jpg',1130,370,-370,22)+T(36,40,[['30 %',290],['CACHÉS',178,'b']])+T(40,570,[['DANS VOTRE BURGER',72,'r']]),
 ubereats_E_logo:O('linear-gradient(90deg,#063d22 0,#0b5a34 45%,#c3cbc4 75%)')+PORT('ubereats_homme.jpg',1130,380,-340,22)+CARTE('ubereats_logo.jpg',40,30,380,-4)+T(36,250,[['30 %',230],['CACHÉS',165,'b']]),
 ecoles_D_classe:O('#0a1c46')+PORT('ecoles_tete.jpg',1130,330,-870,14,'saturate(1.25) contrast(1.1) brightness(1.08)')+O('linear-gradient(90deg,rgba(6,24,70,.97) 0,rgba(6,24,70,.86) 36%,transparent 58%)')+T(36,95,[['10 000 €',200],['PAR AN',150,'b'],['POUR 25 % DE PROFS',66,'r']]),
 ecoles_E_large:O('#0a1c46')+PORT('ecoles_tete.jpg',960,400,-690,14,'saturate(1.25) contrast(1.1) brightness(1.08)')+O('linear-gradient(90deg,rgba(6,24,70,.97) 0,rgba(6,24,70,.86) 36%,transparent 58%)')+T(36,110,[['10 000 €',205],['POUR ÇA ?!',170,'b'],['ÉCOLE DE COMMERCE',72,'r']]),
 ecoles_F_ou:O('#0a1c46')+PORT('ecoles_tete.jpg',1060,395,-790,14,'saturate(1.25) contrast(1.1) brightness(1.08)')+O('linear-gradient(90deg,rgba(6,24,70,.97) 0,rgba(6,24,70,.86) 36%,transparent 58%)')+T(36,110,[['10 000 €',205],['PARTIS OÙ ?',148,'b'],['ÉCOLE DE COMMERCE',72,'r']]),
 shein_A_milliards:P('shein_colis.jpg',1300,-10,-75)+O('linear-gradient(0deg,#000 0,#000 8%,rgba(0,0,0,.6) 34%,transparent 52%)')+T(45,385,[['41,8 MILLIARDS $',178],['AVEC ÇA ?!',84,'r']]),
 shein_B_100:P('shein_colis.jpg',1300,-170,0)+O('linear-gradient(270deg,#000 0,#000 12%,rgba(0,0,0,.6) 38%,transparent 60%)')+T(810,60,[['100',300],['PIÈCES',150,'b'],['LE SECRET',74,'r']]),
 gta_A_rembourse:P('gta_couple.jpg',1420,-30,-40)+O('linear-gradient(90deg,rgba(20,0,40,.85) 0,rgba(20,0,40,.5) 36%,transparent 52%)')+T(40,130,[['DÉJÀ',185,'b'],['RENTABLE ?',138],['AVANT SA SORTIE',68,'r']]),
 gta_B_casse:P('gta_couple.jpg',1700,-320,-40,'blur(16px) brightness(.45)')+`<div style="position:absolute;right:0;top:0;width:720px;height:720px;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 16%)">${P('gta_masques.jpg',800,-40,-15)}</div>`+T(40,120,[['+1',290],['MILLIARD $',142,'b'],['EN PRÉCOMMANDES',66,'r']]),
 mcdo_A_pas_ca:`<div style="position:absolute;left:0;top:0;width:634px;height:720px;overflow:hidden">${P('burger.jpg',1180,-290,-20,'saturate(1.2) brightness(1.15)')}</div><div style="position:absolute;left:646px;top:0;width:634px;height:720px;overflow:hidden">${P('mcdo_resto.jpg',2350,-225,-375)}</div>`+`<div style="position:absolute;left:634px;top:0;width:12px;height:720px;background:#fff"></div>`+croix(100,70,430,420)+O('linear-gradient(0deg,rgba(0,0,0,.85) 0,transparent 40%)')+T(135,515,[['PAS ÇA',138,'b']])+T(840,515,[['ÇA !',138]]),
 mcdo_B_loyer:P('mcdo_resto.jpg',1900,-270,-305)+O(B)+T(45,365,[['10 MILLIARDS $',190],['DE LOYERS',96,'r']]),
 blackfriday_A_pas_toi:P('bf_vitrine.jpg',1700,0,-215)+O('linear-gradient(270deg,rgba(0,0,0,.55),transparent 60%)')+T(640,90,[['QUI GAGNE ?',98,'r']])+'<!--bas-->'+T(640,215,[['PAS TOI',210]]),
 blackfriday_B_un_sur_trois:P('bf_vitrine.jpg',2600,-650,-1005)+O('linear-gradient(0deg,rgba(0,0,0,.92) 0,rgba(0,0,0,.65) 40%,transparent 66%)')+T(45,395,[['1 PROMO SUR 3',165],['EST FAUSSE',92,'r']]),
};
const COUL=JSON.parse(fs.readFileSync(D+'/couleurs.json'));
if(process.argv[3]&&!COUL[process.argv[3]]){console.error('marque inconnue, à ajouter dans couleurs.json :',process.argv[3]);process.exit(1)}
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1280,height:720}});const font=fs.readFileSync(D+'/polices/Anton-Regular.ttf').toString('base64');
fs.mkdirSync(D+'/finales',{recursive:true});
for(const [n,h] of Object.entries(M)){if(process.argv[2]&&!n.includes(process.argv[2]))continue;
const [cj,cb,ct]=COUL[process.argv[3]]||COUL[n.split('_')[0]]||COUL.defaut;
await p.setContent(`<style>@font-face{font-family:A;src:url(data:font/ttf;base64,${font})}*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;position:relative;background:#000;font-family:A;white-space:nowrap}
.j,.b{line-height:1.08;-webkit-text-stroke:14px #000;paint-order:stroke fill;filter:drop-shadow(0 6px 8px #000c)}.j{color:${cj}}.b{color:#fff}.r{display:table;background:${cb};color:${ct};line-height:1.1;padding:4px 20px 8px;margin-top:14px;box-shadow:0 6px 14px #0009}</style>${h}`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(80);
const w=await p.evaluate(()=>[...document.querySelectorAll('.j,.b,.r')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return [e.textContent,Math.round(q.right),Math.round(q.bottom)]}).filter(a=>a[1]>1250||a[2]>715));
if(w.length)console.log(n,'déborde',JSON.stringify(w));
await p.screenshot({path:`${D}/finales/${n}.jpg`,type:'jpeg',quality:93})}await br.close()})();
