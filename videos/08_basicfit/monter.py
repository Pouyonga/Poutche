# Écrit scenes.json (montage de la vidéo 08).
import json
S=[]; BF='Photo : Basic-Fit'
def add(t,start,el=(),**k): d=dict(type=t,start=start,**k); d['elements']=list(el); S.append(d)
def T(at,text,y=880,size=72,w='black',c='blanc',x=960,a='mm',**k): return dict(type='texte',at=at,text=text,pos=[x,y],size=size,weight=w,color=c,anchor=a,**k)
def K(at,text,y,x=960,a='mm',**k): return dict(type='texte',at=at,text=text,pos=[x,y],size=34,weight='kicker',color='ambre',track=6,anchor=a,**k)
def C(at,text,y=930,size=60,**k): return dict(type='cartouche',at=at,text=text,pos=[k.pop('x',960),min(y,925)],size=size,**k)
def SRC(t): return dict(type='source',text=t)
def V(start,src,debut=0,el=(),som=.3,**k): add('video',start,el,src=f'assets/{src}.mp4',debut=debut,assombrir=som,sat=.82,bri=.9,**k)
def P(start,src,el=(),som=.3,zoom=(1.0,1.15),centre=((.5,.5),(.5,.5)),credit=BF,**k): add('photo',start,el,src=f'assets/{src}.jpg',assombrir=som,zoom=list(zoom),centre=[list(c) for c in centre],credit=credit,**k)
def D(start,src,el=(),fond='facade_orange',**k): add('doc',start,el,src=f'assets/{src}.png',fond=f'assets/{fond}.jpg',**k)
def F(start,el=(),fond='bf_racks',**k): add('fond',start,el,fond=f'assets/{fond}.jpg',**k)
IP='Source : Basic-Fit, présentation aux investisseurs, octobre 2026'; AR='Source : Basic-Fit, rapport annuel 2025'; HOME='Capture : basic-fit.com/fr-fr, 21 décembre 2026'
CALC=' · Calcul : L’Envers du Business'
def secret(s,n,titre,src,**k): P(f's{s}-0.2',src,[K(f's{s}',f'SECRET N°{n}',430),T(f's{s}+0.5',titre,560,104)],som=.58,impact=True,**k)

# accroche
P(0,'facade_orange',[K('s0','1ER JANVIER',800),T('s2','« Cette année, je me mets au sport. »',890,72)],som=.28,zoom=(1.0,1.18),centre=((.5,.4),(.5,.3)))
V('s3-0.2','salle_homme',0,[T('s5/w:une','Une fois,',860,72,x=560),T('s5/w:deux','deux fois,',860,72,x=960),T('s5/w:trois','trois fois…',860,72,x=1380)],som=.2)
V('s6-0.2','salle_vide',0,[T('s6','… et puis plus du tout.',880,84)],som=.35)
V('s7-0.2','canape_jambes',0,[T('s7/w:lui','L’abonnement, lui, continue.',900,80,c='ambre')],som=.25)
D('s8-0.2','doc_dormants',[C('s10','LES ABONNÉS DORMANTS',955,72),SRC(IP)],hauteur=800,largeur=1600,dy=-50,entourer='s10-0.6',impact=True)
V('s11-0.2','machine_vide',0,[T('s11','Combien sont-ils ?',400,72,w='bold'),T('s12','Combien rapportent-ils ?',520,72,w='bold'),T('s13','Tout le modèle repose sur eux ?',640,72,w='bold')],som=.55)
P('s14-0.2','facade_nl',[T('s14','On a ouvert les comptes.',900,80)],som=.25,zoom=(1.0,1.2),centre=((.5,.5),(.42,.35)))

# histoire
P('s16-0.3','moos',[K('s16','ANCIEN JOUEUR DE TENNIS',430,x=1330),T('s17','René Moos',540,110,x=1330),T('s17+0.4','patron de Basic-Fit',650,56,x=1330,w='bold',c='clair')],som=.1,zoom=(1.0,1.1),centre=((.4,.45),(.35,.4)),impact=True)
P('s18-0.2','bf_espace',[K('s18','1984',400),T('s18/w:gérer','Des clubs de tennis',500,80),T('s19','+ des salles de sport',620,80,c='ambre')],som=.5)
P('s20-0.2','facade_parking',[K('s20','2010',760),T('s21','28 clubs',870,120)],som=.35,zoom=(1.0,1.2),centre=((.5,.5),(.62,.4)))
F('s23-0.2',[K('s23','AUJOURD’HUI, LE GROUPE',220),dict(type='stats',y=480,items=[dict(at='s23/w:compte',value=2246,suffix='',label='clubs en Europe',barre=False),dict(at='s23/w:millions',value=6.25,decimals=2,suffix=' M',label='d’abonnements',barre=False)]),T('s24','France : 902 clubs, n°1 du groupe',830,68,w='bold',c='ambre'),SRC(IP+' (clubs par pays au 30 juin 2026)')],fond='facade_nl')
D('s25-0.2','doc_4sem',[C('s25/w:vingtcinq','À partir de 24,99 €',890,72),SRC(HOME)],hauteur=560,largeur=1650,dy=-90,entourer='s25/w:vingtcinq')

# secret 1
secret(27,1,'La salle qui ne se remplit jamais','bf_racks')
D('s28-0.2','doc_club',[C('s28/w:mille','3 035 abonnés par salle, en moyenne',955,64),SRC(IP)],hauteur=800,largeur=1600,dy=-50,entourer='s28/w:mille',impact=True)
P('s30-0.2','facade_parking',[T('s30','3 000 personnes = une petite ville',900,72)],som=.35,zoom=(1.3,1.1),centre=((.6,.45),(.5,.5)))
V('s31-0.2','salle_vide',7,[T('s32','Moi non plus.',880,80,c='ambre')],som=.25)
D('s33-0.2','doc_visites',[C('s34/w:une','1,2 visite par semaine',900,80),SRC(AR+', p. 64 (clubs Basic-Fit)')],largeur=1450,hauteur=420,dy=-110,entourer='s34',impact=True)
F('s35-0.2',[T('s36','3 035 abonnés',300,76,w='bold'),T('s36/w:virgule','× 1,2 visite par semaine',420,76,w='bold'),T('s36/w:semaine','÷ 7 jours',540,76,w='bold'),dict(type='compteur',at='s36/w:environ',value=520,prefix='≈ ',suffix=' passages par jour',pos=[960,740],size=120,color='ambre'),SRC('Source : Basic-Fit (rapport 2025, présentation d’octobre 2026)'+CALC)])
P('s37-0.2','app_affluence',[K('s37','DANS L’APPLI BASIC-FIT',380,x=1390),T('s37+0.3','L’affluence, heure',480,64,x=1390,w='bold'),T('s37+0.6','par heure',560,64,x=1390,w='bold')],som=0,zoom=(1.0,1.06),credit='Visuel : application Basic-Fit')
V('s38-0.2','salle_vide',3,[T('s38/w:huit','Plus de 8 abonnés sur 10',800,92),T('s38/w:viennent-0.3','ne viennent pas ce jour-là.',905,72,w='bold',c='ambre'),SRC('Calcul : 520 passages pour 3 035 abonnés, en comptant une visite par personne')],som=.45)
V('s39-0.2','machine_vide',0,som=.15)
F('s40-0.2',[dict(type='barres',at='s40',kicker='PASSAGES PAR JOUR, POUR UNE SALLE MOYENNE',title='Et si tout le monde tenait sa résolution ?',items=[dict(at='s40+0.8',value=520,decimals=0,label='Aujourd’hui : 1,2 visite par semaine',color='gris'),dict(at='s41',value=1300,decimals=0,label='Si chacun venait 3 fois par semaine')]),SRC('Calcul : L’Envers du Business, d’après les chiffres de Basic-Fit')],fond='bf_velo')
V('s42-0.2','elliptique',0,[T('s42','Même salle.',820,76),T('s43','Mêmes machines.',920,76)],som=.3)
V('s44-0.2','canape_journal',1,[T('s44/w:buffet','Le buffet à volonté',790,92),T('s45/w:presque','où presque personne ne mange à volonté.',895,60,w='bold',c='ambre')],som=.4)

# secret 2
secret(46,2,'L’abonné qui ne coûte rien','bf_espace')
P('s47-0.2','bf_racks',[K('s48','OUVRIR UN CLUB',400),dict(type='compteur',at='s48/w:million-0.4',value=1.33,decimals=2,suffix=' M€',pos=[960,540],size=170),SRC(AR+', p. 25 (investissement initial moyen d’un club ouvert en 2025)')],som=.55,zoom=(1.15,1.0))
P('s49-0.2','bf_relax',[T('s49/w:loyer','Loyer',850,72,x=480),T('s49/w:lélectricité','Électricité',850,72,x=960),T('s49/w:machines','Machines',850,72,x=1440)],som=.4)
D('s50-0.2','doc_staff',[C('s51/w:trois','≈ 3 temps pleins par club',900,72),SRC(AR+', p. 18')],largeur=1500,hauteur=420,dy=-110,entourer='s51')
V('s52-0.2','salle_homme',5,[T('s52/w:vide','Vide ou pleine,',800,80),T('s52/w:facture','même facture.',900,80,c='ambre')],som=.35)
D('s53-0.2','doc_1500',[C('s54/w:mille','À l’équilibre dès 1 500 abonnés',955,64),SRC(IP+' (« cash flow breakeven »)')],hauteur=780,largeur=1500,dy=-50,entourer='s54/w:commence',zoom_hl=1.7,dy_hl=-90)
P('s55-0.2','facade_nl',[T('s55','Et après ?',560,120)],som=.6)
D('s56-0.2','doc_zero',[SRC(IP+', p. 31')],hauteur=820,largeur=1700,dy=-30,impact=True)
D('s58-0.2','doc_zero',[C('s58/w:zéro','ZÉRO COÛT SUPPLÉMENTAIRE',900,76),SRC(IP+', p. 31')],hauteur=820,largeur=1700,dy=-30,entourer='s58+0.3',zoom_hl=2.6,dy_hl=-120)
D('s59-0.2','doc_zero2',[C('s59/w:largent','« de l’argent pur, à un coût marginal proche de zéro »',930,52),SRC(IP+', p. 31 (traduit de l’anglais)')],hauteur=820,largeur=1700,dy=-30,entourer='s59+0.4',zoom_hl=3,dy_hl=-90)
D('s60-0.2','doc_150',[T('s60','300 €',300,72,x=400),T('s61','× 300 abonnés',300,72,x=900),T('s62','× 1 700 clubs',300,72,x=1480),T('s63/w:plus','= plus de 150 millions d’euros',840,96,c='ambre'),SRC(IP+', p. 31 (résultat brut d’exploitation attendu)')],largeur=1700,hauteur=420,dy=30,entourer='s63/w:plus')
P('s64-0.2','bf_espace',[T('s64','Sans pousser un seul mur.',880,84)],som=.35,zoom=(1.2,1.0))

# secret 3
secret(65,3,'Les dormants','facade_orange')
D('s66-0.2','doc_dormants_def',[SRC(IP+', p. 8')],hauteur=820,largeur=1700,dy=-20)
D('s67-0.2','doc_dormants_def',[C('s67/w:pied','Pas venu depuis plus de 6 mois',900,72),SRC(IP+', p. 8')],hauteur=820,largeur=1700,dy=-20,entourer='s67+0.6',zoom_hl=2.7,dy_hl=-120)
V('s68-0.2','canape_jambes',1,[T('s68','6 mois.',780,110),T('s69','Et qui paie toujours.',900,72,c='ambre')],som=.35)
D('s70-0.2','doc_dormants',[C('s71','11,1 %  =  1 abonné sur 9',950,80),SRC(IP+', p. 8')],hauteur=820,largeur=1700,dy=-20,entourer='s70+0.8',zoom_hl=1.9,dy_hl=-90,impact=True)
F('s73-0.2',[K('s73','11,1 % DE 5,19 MILLIONS D’ABONNÉS',330),dict(type='compteur',at='s73/w:environ',value=575000,prefix='≈ ',suffix=' personnes',pos=[960,500],size=150),T('s74','Plus que la ville de Lyon',680,72,w='bold',c='ambre'),SRC('Source : Basic-Fit, octobre 2026 ; population de Lyon : Insee'+CALC)],fond='facade_parking')
V('s75-0.2','salle_vide',9,[T('s75','Combien ça rapporte ?',480,96),T('s76','Basic-Fit ne le dit pas.',610,64,w='semibold',c='clair')],som=.55)
F('s77-0.2',[T('s77/w:chiffre','575 000 dormants',310,76,w='bold'),T('s77/w:trois','× 300 € par an',430,76,w='bold'),dict(type='compteur',at='s78/w:cent',value=170,prefix='≈ ',suffix=' M€ par an',pos=[960,640],size=160,color='ambre'),T('s79','Ordre de grandeur, pas un chiffre officiel',800,46,w='semibold',c='clair'),SRC('300 € par an : tarif moyen retenu par Basic-Fit (octobre 2026)'+CALC)])
D('s80-0.2','doc_net',[C('s81','Bénéfice net 2025 : 14,3 M€',925,64),SRC(AR+', p. 20 (en millions d’euros)')],hauteur=760,largeur=1300,dy=-105,entourer='s80/w:bénéfice',impact=True)
F('s82-0.2',[dict(type='barres',at='s82',kicker='EN MILLIONS D’EUROS PAR AN',title='Douze fois le bénéfice',items=[dict(at='s82+0.3',value=170,decimals=0,unit=' M€',label='Ce que paieraient les dormants (estimation)'),dict(at='s82/w:bénéfice',value=14.3,decimals=1,unit=' M€',label='Bénéfice net de Basic-Fit en 2025',color='gris')]),SRC('Source : Basic-Fit, rapport annuel 2025 et présentation d’octobre 2026'+CALC)],fond='bf_homme')
P('s83-0.2','bf_velo',[T('s84','Tous paient les mêmes murs.',890,72)],som=.35,centre=((.5,.35),(.5,.3)))
V('s85-0.2','salle_vide',5,[T('s85/w:partaient','S’ils partaient tous…',480,84),T('s86','… le bénéfice de l’an dernier aurait disparu.',610,64,w='bold',c='ambre')],som=.55)

# pourquoi on paie
V('s87-0.2','canape_journal',0,[T('s87','Pourquoi on continue à payer ?',890,80)],som=.35,impact=True)
D('s88-0.2','doc_etude',[C('s89/w:payer','« Payer pour ne pas aller à la salle »',955,60),SRC('Source : S. DellaVigna et U. Malmendier, American Economic Review, juin 2006')],hauteur=760,largeur=1500,dy=-60,entourer='s89')
F('s90-0.2',[K('s90','ABONNEMENT AU MOIS : 4,3 VISITES PAR MOIS',250),dict(type='stats',y=500,items=[dict(at='s91/w:dixsept',value=17,prefix='+ de ',suffix=' $',label='la séance avec l’abonnement',barre=False),dict(at='s92',value=10,suffix=' $',label='la séance avec un carnet',barre=False)],ecart=860),SRC('Source : DellaVigna et Malmendier, 2006 · clubs de sport américains')],fond='bf_femme')
V('s93-0.2','elliptique',4,[T('s93','8 abonnés sur 10',800,96),T('s93/w:payant','auraient économisé en payant à la séance.',905,56,w='bold',c='ambre'),SRC('Source : DellaVigna et Malmendier, 2006 (6 premiers mois, contrats mensuels)')],som=.45)
V('s94-0.2','salle_vide',0,[K('s94','ENTRE LA DERNIÈRE SÉANCE ET LA RÉSILIATION',400),T('s94/w:plus','Plus de 2 mois',530,120),T('s96','payés pour rien.',660,80,c='ambre'),SRC('Source : DellaVigna et Malmendier, 2006 (2,31 mois en moyenne)')],som=.55)
P('s97-0.2','bf_homme',[T('s97/w:lexcès','L’excès de confiance',880,92)],som=.4,centre=((.5,.35),(.5,.25)))
P('s98-0.2','bf_femme',[T('s98','On n’achète pas une salle de sport.',790,64,w='bold'),T('s99','On achète la personne qu’on espère devenir.',890,64,c='ambre')],som=.4,centre=((.5,.35),(.5,.25)))

# retournement
P('s100-0.2','facade_orange',[T('s101/w:coupable','Coupable ?',560,130)],som=.55,zoom=(1.3,1.1),centre=((.5,.2),(.5,.3)))
V('s102-0.2','canape_jambes',0,[T('s103','C’est plus compliqué que ça.',890,80,c='ambre')],som=.3)
D('s104-0.2','doc_dormants',[C('s105/w:quatorze','14,9 %  début 2024',945,72,x=560),C('s106/w:onze','11,1 %  aujourd’hui',945,72,x=1370),SRC(IP+', p. 8')],hauteur=820,largeur=1700,dy=-20,entourer='s104+1',zoom_hl=1.9,dy_hl=-90,impact=True)
P('s107-0.2','bf_corde',[T('s107','Et Basic-Fit s’en félicite.',890,76)],som=.35,centre=((.5,.3),(.5,.22)))
V('s108-0.2','machine_vide',0,[T('s108','Se réjouir de perdre des clients',480,72,w='bold'),T('s108/w:paient','qui paient sans rien coûter ?',590,72,w='bold',c='ambre')],som=.55)
V('s109-0.2','canape_journal',3,[T('s109/w:ouvre','Un dormant ouvre son relevé…',800,68,w='bold'),T('s110','… et s’en va.',900,84,c='ambre')],som=.38)
P('s111-0.2','app_badges',[K('s111','UN ABONNÉ QUI VIENT',420,x=1390),T('s111/w:reste','reste.',540,130,x=1390,c='ambre')],som=0,zoom=(1.0,1.06),credit='Visuel : application Basic-Fit')
D('s112-0.2','doc_retention',[C('s112/w:clé','La clé : le faire venir régulièrement',890,64),SRC(AR+', p. 22')],largeur=1550,hauteur=460,dy=-110,entourer='s112/w:garder')
F('s113-0.2',[dict(type='stats',y=470,items=[dict(at='s113/w:vingtquatre',value=24,suffix=' mois',label='durée moyenne',barre=False),dict(at='s114/w:environ',value=600,prefix='≈ ',suffix=' €',label='par abonné',barre=False)],ecart=860),T('s115','Chaque mois gagné compte.',810,64,w='bold',c='ambre'),SRC(AR+' ; revenu moyen de 25,64 € par mois (octobre 2026)'+CALC)],fond='bf_squat')
V('s116-0.2','canape_jambes',2,[T('s116','Pas celui qui ne vient jamais.',890,68,w='bold')],som=.35)
P('s117-0.2','bf_squat',[T('s117','Ni celui qui vient tous les jours.',890,68,w='bold')],som=.35,centre=((.5,.3),(.5,.22)))
V('s118-0.2','salle_homme',2,[T('s118','Celui qui vient juste assez',480,88),T('s119','pour ne pas résilier.',600,88,c='ambre')],som=.5)

# résilier
D('s120-0.2','doc_dormants',[C('s121/w:trente','Résilier : 30 secondes dans l’appli',955,62),SRC(IP+', p. 8 ; René Moos, conférence du 21 octobre 2026')],hauteur=800,largeur=1600,dy=-50)
P('s122-0.2','moos',[T('s122/w:exprès','Fait exprès,',500,76,x=1330),T('s122/w:créer','pour la confiance',610,76,x=1330,c='ambre'),SRC('Source : René Moos, conférence du 21 octobre 2026')],som=.1,zoom=(1.12,1.0),centre=((.3,.4),(.4,.45)))
F('s123-0.2',[K('s124','EN FRANCE, DEPUIS JUIN 2023',420),T('s124/w:loi','La loi impose',530,88),T('s124/w:résiliation','la résiliation en ligne.',640,88,c='ambre'),SRC('Source : loi du 16 août 2022, décret du 31 mai 2023 (Institut national de la consommation)')],fond='bf_femme')
F('s125-0.2',[K('s125','2023 · DIRECTION DÉPARTEMENTALE DU NORD',330),dict(type='compteur',at='s125/w:soixantehuit',value=68500,suffix=' €',pos=[960,490],size=170),T('s125/w:amende+0.2','d’amende annoncée contre Basic-Fit',640,60,w='bold',son='aucun'),T('s126/w:informés','Clients mal informés sur la résiliation',780,56,w='bold',c='ambre'),SRC('Sources : Économie Matin, 18 juillet 2023 ; Gouache Avocats · clubs du département du Nord')],fond='facade_entree',impact=True)
V('s127-0.2','salle_homme',7,[T('s127','30 secondes pour cliquer',480,80),T('s127/w:partir-0.8','≠ 30 secondes pour partir',600,80,c='ambre')],som=.55)
D('s128-0.2','doc_52',[C('s129','52 SEMAINES OBLIGATOIRES',900,76),SRC(HOME)],hauteur=820,largeur=1650,dy=-30,entourer='s129',zoom_hl=1.35,dy_hl=-60,impact=True)
D('s130-0.2','doc_4sem',[C('s132/w:quatre','Pas par mois : toutes les 4 semaines',890,66),SRC(HOME)],hauteur=560,largeur=1650,dy=-90,entourer='s131',zoom_hl=1.9,dy_hl=-130)
F('s134-0.2',[dict(type='stats',y=430,items=[dict(at='s134/w:douze',value=12,suffix='',label='mois dans l’année',barre=False),dict(at='s135/w:treize',value=13,suffix='',label='paiements dans l’année',barre=False)],ecart=860),T('s137/w:trois','13 × 24,99 € + 19,99 € = 344,86 €',780,80,c='ambre'),SRC('Tarif Comfort et frais d’inscription : basic-fit.com, 21 décembre 2026, hors promotion'+CALC)],fond='facade_parking')
D('s138-0.2','doc_gel',[C('s139/w:barré','Pause : barrée à 24,99 €',925,64,out='s140-0.1'),C('s140','Incluse seulement à 34,99 €',925,64),SRC(HOME)],hauteur=640,largeur=1700,dy=-70,entourer='s138/w:pause')

# bilan
P('s141-0.2','facade_nl',[T('s141','Basic-Fit se gave ?',890,96)],som=.35,impact=True)
F('s143-0.2',[dict(type='barres',at='s143',kicker='BASIC-FIT EN 2025',title='1 € de bénéfice pour 100 € encaissés',items=[dict(at='s143+0.4',value=1420.5,decimals=0,unit=' M€',label='Chiffre d’affaires',color='gris'),dict(at='s144',value=14.3,decimals=1,unit=' M€',label='Bénéfice net')]),SRC(AR+', p. 20')],fond='facade_nl')
P('s146-0.2','bf_racks',[T('s147/w:salles','Salles',850,72,x=480),T('s147/w:loyers','Loyers',850,72,x=960),T('s147/w:machines','Machines',850,72,x=1440)],som=.38,zoom=(1.2,1.0))
P('s148-0.2','facade_nl',[K('s148','DETTE NETTE, FIN 2025',380),dict(type='compteur',at='s148/w:dette',value=1.1,decimals=1,suffix=' milliard €',pos=[960,520],size=150),T('s148/w:racheter','Clever Fit racheté en novembre 2025',690,56,w='bold',c='clair'),SRC(AR+' (hors loyers)')],som=.62,zoom=(1.3,1.1),centre=((.45,.3),(.5,.4)))
P('s149-0.2','facade_orange',[K('s149','NOTRE LECTURE',780),T('s150','Pas une arnaque.',880,100)],som=.35,zoom=(1.2,1.05),centre=((.5,.3),(.5,.4)))
V('s151-0.2','elliptique',0,[T('s151/w:si','Si vous y allez : une bonne affaire.',890,68)],som=.32)
V('s152-0.2','canape_jambes',1,[T('s152','Bonne pour vous…',780,84),T('s153','parce que mauvaise pour votre voisin.',890,64,c='ambre')],som=.38)

# conseils
P('s154-0.2','bf_sac',[T('s154/w:trois','3 choses à savoir',560,120),T('s154+0.3','AVANT DE SIGNER',430,34,w='kicker',c='ambre',track=6)],som=.58,centre=((.5,.6),(.5,.5)),impact=True)
F('s155-0.2',[K('s155','N°1 · DIVISEZ',240),dict(type='stats',y=480,items=[dict(at='s156/w:six-0.4',value=6.25,decimals=2,suffix=' €',label='1 séance par semaine',barre=False),dict(at='s157/w:vingtsept-0.4',value=27,suffix=' €',label='1 séance par mois',barre=False)],ecart=860),SRC('Tarif Comfort (24,99 € toutes les 4 semaines), hors frais d’inscription'+CALC)],fond='bf_corde')
D('s158-0.2','doc_52',[C('s159/w:dix','Flex : + 9,99 € toutes les 4 semaines',890,62,out='s160-0.1'),C('s160/w:moins','Moins cher si vous arrêtez avant ≈ 8 mois',890,62),SRC(HOME+CALC+' (hors frais d’inscription)')],hauteur=760,largeur=1500,dy=-90)
V('s161-0.2','canape_journal',5,[K('s161','N°3 · UNE ALERTE DANS LE TÉLÉPHONE',760),T('s161/w:mois-0.3','1 mois avant la fin des 52 semaines',860,68)],som=.42)
P('s164-0.2','facade_orange',[T('s164','Basic-Fit ne vend pas du sport.',460,80),T('s165','Il vend un accès.',580,96,c='ambre'),T('s166','Le sport, c’est vous.',710,64,w='bold',c='clair')],som=.58,zoom=(1.0,1.25),centre=((.5,.4),(.5,.25)),impact=True)
V('s167-0.2','machine_vide',0,[T('s167/w:votre','Votre dernière séance, c’était quand ?',890,68)],som=.35)
P('s168-0.2','facade_parking',[T('s168','Abonnez-vous',460,120),T('s169','C’est gratuit, et on a le droit de dormir.',590,56,w='bold',c='clair')],som=.6)
P('s170-0.2','bf_espace',[K('s170','LA PROCHAINE FOIS',400),T('s170/w:soldes','Les soldes',520,130),T('s171/w:qui','Qui gagne vraiment de l’argent ?',670,64,w='bold',c='ambre'),T('s171:fin-0.4','L’ENVERS DU BUSINESS',960,30,w='kicker',c='gris',track=10)],som=.62,credit='')
json.dump({'fondu':.4,'scenes':S},open('scenes.json','w'),ensure_ascii=False,indent=1)
import sys; sys.path.insert(0,'../../fabrique'); from temps import resolve
tim=json.load(open('timings.json')); b=[resolve(s['start'],tim) for s in S]+[tim[-1]['end']]
for i,s in enumerate(S):
    d=b[i+1]-b[i]
    if d<1.4 or d>11: print('durée',round(d,1),s['start'])
    for e in s['elements']:
        for x in [e]+e.get('items',[]):
            if 'at' in x:
                try: t=resolve(x['at'],tim)
                except KeyError as k: print('MOT',s['start'],k); continue
                if not b[i]-.1<=t<b[i+1]: print('hors scène',s['start'],x['at'],round(t,1),b[i],b[i+1])
print(len(S)); open('/tmp/claude-0/s/185904127675/scratchpad/mil.txt','w').write(' '.join(str(round(b[i+1]-.35,2)) for i in range(len(S))))
