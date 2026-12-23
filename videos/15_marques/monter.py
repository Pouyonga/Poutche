# Montage de la vidéo Marques disparues. Écrit scenes.json.
import json,os
A='assets/'; S=[]
def tx(at,t,pos=(960,900),size=76,weight='black',color='blanc',**k): return dict(type='texte',at=at,text=t,pos=list(pos),size=size,weight=weight,color=color,**k)
def kick(at,t,pos=(960,300),**k): return tx(at,t,pos,34,'kicker','ambre',track=6,**k)
def src(t): return dict(type='source',text=t)
def car(at,t,pos=(960,915),size=60,**k): return dict(type='cartouche',at=at,text=t,pos=list(pos),size=size,**k)
def ban(at,k,t): return dict(type='bandeau',at=at,kicker=k,title=t)
def sc(type,start,f=None,el=(),**k):
    d=dict(type=type,start=start,**k)
    if f: d['fond' if type=='fond' else 'src']=A+f
    d['elements']=list(el); S.append(d)
def vid(start,f,debut,el=(),noir=.12,**k): sc('video',start,f'v_{f}.mp4',el,debut=debut,**{**dict(sat=.9,bri=.92,assombrir=noir),**k})
def doc(start,f,ent,el=(),fond='fond2',**k):
    d=dict(fond=f'{A}ph_{fond}.jpg',largeur=1560,hauteur=660,dy=-60); d.update(k)
    if ent: d['entourer']=ent
    sc('doc',start,f+'.png',el,**d)
def pho(start,f,el=(),noir=.0,**k): sc('photo',start,f'ph_{f}.jpg',el,**{**dict(zoom=[1.0,1.1],sat=1,bri=1,con=1),**({'assombrir':noir} if noir else {}),**k})
def fnd(start,f,el=(),**k): sc('fond',start,f'ph_{f}.jpg',el,**k)
def chap(n,s,titre): fnd(f'{s}-0.3','fond',[kick(s,f'SUSPECT N°{n}',(960,430)),tx(s+'+0.3',titre,(960,560),104,son='aucun')],impact=True)
GR=[150,158,154]
B='Source : Cafom, communiqué du 16 mars 2026'
S1='Source : Cafom, résultats semestriels, 30 juin 2026'
H='Source : Cafom, communiqué du 30 mars 2026'
AM='Source : Amica S.A., rapport n° 12/2026, 29 juin 2026 (en polonais, traduit par nos soins)'
AP='Source : appareils-menagers.net, revu le 19 septembre 2026'
TH='Source : mythomson.com, relevé en décembre 2026'
CL='Source : clubic.com, 29 juillet 2026'
JD='Source : Le Journal des Entreprises'
QC='Source : quechoisir.org, 16 décembre 2025'
AV='Source : avcesar.com, 5 août 2026'
LT='Source : letemps.ch'

# accroche
doc(0,'d_ouv','s0+0.2',[car('s0/w:cent','18,6 millions €',size=84),src(B)],largeur=1700,dy=-90)
pho('s1-0.1','mur',[tx('s1/w:reprendre','Quatre noms de votre enfance',(960,935),70)],zoom=[1.0,1.06])
vid('s1/w:reprendre+2.6','ruine',2,[],.05)
vid('s2-0.1','friche',12,[tx('s2/w:aucune','0 usine',(960,770),120,out='s3/w:salarié+0.6'),tx('s3/w:aucun','0 salarié',(960,930),120,color='ambre',son='aucun')],.2)
doc('s4-0.1','w_cam_titre',None,[src(LT)],hauteur=820,dy=-20)
doc('s6-0.1','w_cam','s6/w:on-0.2',[car('s6/w:nom','« On n’a racheté que le nom »',size=62),src(LT+' (propos du président de Celio)')],largeur=1700)
vid('s8-0.1','outlet',2,[tx('s8','Ni magasins, ni équipes')],.2)
pho('s9-0.1','l_thomson',[],zoom=[1.0,1.1])
vid('s10-0.1','nuit_tv',2,[],.1)
doc('s11-0.1','w_part_titre',None,[car('s11/w:loue','Un nom à louer',size=70),src(TH)],hauteur=640)
vid('s12-0.1','femme',.5,[tx('s12/w:cache','Qui se cache derrière ?',(960,930),84)],.05,impact=True)
vid('s13-0.1','billets',5.5,[tx('s13/w:coulé','Pourquoi payer pour ça ?',(960,900),80)],.1)
fnd('s14-0.2','fond',[kick('s14','LES SUSPECTS',(130,240),anchor='lm'),dict(type='etapes',y=400,items=[dict(at='s14',text='Ses usines ?'),dict(at='s15',text='Ses stocks ?'),dict(at='s16',text='Ses magasins ?')])])
doc('s17-0.1','d_titre',None,[src(B)],hauteur=720)
vid('s18-0.1','homme',1,[tx('s18/w:vous','La réponse parle de vous.',(960,920),80)],.1)
# contexte
vid('s19-0.2','cuisine',1,[ban('s19','VOTRE ENFANCE','La cuisine de vos parents')],.15,impact=True)
pho('s20-0.1','l_vedette')
pho('s21-0.1','l_sauter')
pho('s22-0.1','produits',[tx('s22','Et tout le reste',(960,960),64)])
vid('s23-0.1','etude',1,[tx('s24/w:grandi','Vous avez grandi avec.')],.15)
doc('s25-0.1','w_1893','s25/w:mille',[car('s25/w:mille','Thomson : 1893',size=66),src(TH)],largeur=1700)
doc('s26-0.1','w_1947','s26+0.6',[car('s26/w:mille','Vedette : 1947',(960,935),66),src(AP)],largeur=1500,dy=-80)
fnd('s27-0.1','fond2',[kick('s27','LA SURPRISE',(960,330)),tx('s27/w:thomson','Thomson-Brandt',(960,500),150,color='ambre'),tx('s27/w:groupe','26 ans dans le même groupe',(960,660),64,'bold',son='aucun'),src(AP)])
vid('s28-0.1','usa',2,[ban('s28','11 DÉCEMBRE 2025','Le groupe Brandt est liquidé')],.15)
doc('s29-0.1','w_senat','s29',[car('s29/w:sept','700 emplois supprimés',size=68),src('Source : publicsenat.fr, 11 décembre 2025')],largeur=1500)
doc('s30-0.1','w_senat_titre',None,[src('Source : publicsenat.fr, 11 décembre 2025')],hauteur=800,dy=-20)
pho('s31-0.1','mur',[tx('s31/w:nouveau','Un nouveau propriétaire',(960,935),70)],zoom=[1.1,1.0])
doc('s32-0.1','d_titre',None,[car('s33/w:fabricant','Pas un fabricant : un distributeur',(960,935),62),src(B)],hauteur=640,dy=-70)
vid('s34-0.1','inventaire',1,[tx('s34/w:gère','Meubles et électroménager, en outre-mer',size=60)],.2)
# suspect 1
chap(1,'s35','Les usines ?')
vid('s36-0.1','ruine',9,[tx('s37/w:fabriquer','De quoi fabriquer')],.15)
doc('s38-0.1','d_marques','s39/w:marques-0.2',[src(B)],largeur=1700)
doc('s40-0.1','d_186','s40/w:stocks-0.2',[car('s41/w:usines','Les usines n’y sont pas',size=68),src(B)],largeur=1700)
doc('s42-0.1','w_gaz','s42/w:trois-0.3',[src('Source : AFP, lagazettefrance.fr')],largeur=1560)
vid('s44-0.1','friche',2,[tx('s44','Fermées.',(960,900),120)],.15)
doc('s45-0.1','w_36','s46-0.1',[car('s45/w:trentesix','36 offres, aucune industrielle retenue',(960,935),60),src(AP)],largeur=1500,dy=-70)
doc('s47-0.1','d_arpa','s48/w:entreprise-0.2',[ban('s47','SOYONS JUSTES','Des plaques fabriquées en Alsace'),src(B)],largeur=1700,dy=-110)
vid('s49-0.1','usine_air',2,[tx('s50/w:partenaire','Un partenaire extérieur')],.15)
# suspect 2
chap(2,'s51','Les stocks ?')
vid('s52-0.1','inventaire',8,[tx('s52/w:vrai','En partie vrai')],.2)
doc('s54-0.1','d_stocks','s54/w:partis-0.2',[src(S1)],largeur=1700)
pho('s55-0.1','tambours',[tx('s55/w:fois','Vendu une seule fois',(960,920),80)],.2)
doc('s56-0.1','w_500_titre',None,[src('Source : lequotidiendesentreprises.fr, 22 novembre 2026')],hauteur=700)
pho('s57+0.2','ferme2',[ban('s57+0.3','SEPTEMBRE 2022','Camaïeu est liquidé')],zoom=[1.0,1.12])
pho('s58-0.1','ferme',[tx('s58/w:cinq','Plus de 500 magasins',(960,960),80)],.3)
vid('s59-0.1','vetements',.2,[tx('s60','Les vêtements d’un côté.',(960,850),70),tx('s61','Le nom, de l’autre.',(960,950),70,color='ambre',son='aucun')],.25,bri=2.3)
fnd('s62-0.1','fond',[dict(type='barres',at='s62-0.1',kicker='CAMAÏEU, AUX ENCHÈRES',title='Le prix d’un nom seul',items=[dict(at='s62/w:cinq',value=.5,label='Mise à prix',unit=' M€',color=GR),dict(at='s63/w:un',value=1.8,label='Prix final',unit=' M€')]),src(JD+', 7 décembre 2022')])
doc('s64-0.3','w_enchere','s64-0.2',[car('s64','Sans un seul pull',size=66),src(JD)],largeur=1300)
# suspect 3
chap(3,'s65','Les magasins ?')
vid('s66-0.1','couloir',0,[],.0,bri=1.2)
fnd('s67-0.1','fond2',[dict(type='tableau',at='s67-0.1',kicker='APRÈS LA FAILLITE',title='Ce que le repreneur a vraiment pris',premiere=.26,hauteur=125,y=420,colonnes=['Marque','Repris','Magasins'],lignes=[dict(at='s67',cells=['Camaïeu','Le nom','0'],fort=True),dict(at='s68',cells=['San Marina','Nom, site, modèles','0']),dict(at='s71',cells=['Naf Naf','Nom + magasins','12 sur 102'])]),src(JD+' ; Le Temps')])
doc('s72-0.1','w_naf_titre',None,[car('s72/w:rayons','Vendue chez La Halle',(960,955),62),src(JD+', 17 juin 2026')],hauteur=760,dy=-60)
vid('s73-0.1','rue',2,[tx('s73','3 suspects.',(960,430),110),tx('s74','Aucun ne suffit.',(960,580),110,color='ambre',son='aucun')],.45)
pho('s75-0.1','rideau',[tx('s75/w:reste','Qu’est-ce qu’il reste ?',(960,900),86)],.25)
# réponse
fnd('s76-0.4','fond2',[tx('s76/w:mémoire-0.1','Votre mémoire.',(960,540),190,color='ambre',son='impact')],impact=True)
doc('s77-0.1','w_96','s77/w:quatrevingtseize-0.2',[car('s77/w:quatrevingtseize','96 % de notoriété',size=78),src('Source : republikgroup.com, 26 juin 2024')],largeur=1600)
doc('s78-0.1','w_96_titre',None,[src('Source : republikgroup.com, 26 juin 2024')],hauteur=700)
fnd('s79-0.1','fond',[tx('s79/w:quarante','≈ 40 ans pour se faire connaître',(960,430),74),tx('s80/w:un','1,8 M€ aux enchères',(960,590),110,color='ambre'),src(LT+' (Camaïeu, fondé en 1984) ; '+JD[9:])])
doc('s81-0.1','d_noto','s82-0.1',[car('s82/w:forte','« forte notoriété »',size=70),src(B)],largeur=1700)
vid('s83-0.1','couple',.5,[tx('s85','Un souvenir.',(960,900),110)],.15)
vid('s86-0.1','homme',11,[tx('s86','Le vôtre.',(960,930),110,color='ambre')],.25)
doc('s87-0.1','d_habt',None,[src(H)],largeur=1700)
doc('s90-0.1','d_9000','s90/w:neuf-0.2',[src(H)],largeur=1700)
vid('s91-0.1','laptop',1,[tx('s91/w:internet','Reparti… sur internet')],.2)
doc('s92-0.1','d_hab','s92/w:onze-0.4',[car('s92/w:onze','Habitat : 11 millions €',size=70),src(H)],largeur=1700)
fnd('s93-0.1','fond2',[tx('s94/w:cafom','Cafom',(960,500),190,color='ambre'),tx('s95','Vendu à sa filiale Vente-unique.com',(960,680),56,'bold',son='aucun'),src(H)])
vid('s96-0.1','signe2',1,[tx('s97/w:louer','Un souvenir, ça se loue.')],.2)
pho('s98-0.1','l_sauter',[ban('s98','LE CAS SAUTER','Qui le vend aujourd’hui ?')],zoom=[1.1,1.0])
doc('s99-0.1','d_amica0','s99/w:amica-0.2',[car('s99/w:polonais-0.2','Amica, groupe polonais',(960,945),62),src(AM)],largeur=1300,hauteur=700,dy=-80)
vid('s100-0.1','four',1,[tx('s100','Fours, frigos, lave-linge',out='s100/w:jusquen-0.2'),],.15)
doc('s100/w:jusquen-0.1','d_2041','s100/w:jusquen+0.2',[car('s100/w:deux','Jusqu’au 31 décembre 2041',size=64),src(AM)],largeur=1700)
vid('s101-0.1','comptes',2,[tx('s102/w:minimum','Un loyer minimum')],.2)
doc('s103-0.1','d_loyer','s103+0.2',[car('s104/w:cent','Puis 100 000 € par an minimum',(960,945),64),src(AM)],largeur=1600,dy=-90)
vid('s105-0.1','signe2',9,[tx('s105','100 000 € par an',(960,840),90),tx('s106/w:nom','pour un nom',(960,950),70,color='ambre',son='aucun')],.3)
# la preuve
pho('s107-0.2','l_thomson',[],zoom=[1.2,1.05])
fnd('s108-0.1','fond2',[tx('s108','LA PREUVE',(960,540),170,color='ambre',son='aucun')],impact=True)
doc('s109-0.1','w_preuve_titre',None,[src(TH)],hauteur=560,largeur=1700)
doc('s110-0.1','w_preuve','s110+0.4',[kick('s110','LA PREUVE',(960,95)),car('s110/w:seuls','Les licenciés sont « seuls responsables »',(960,930),62),src(TH)],largeur=1640,hauteur=680,dy=-25)
vid('s111-0.1','manger_tv',.2,[tx('s112/w:quelquun','C’est quelqu’un d’autre.')],.15)
pho('s113-0.1','produits',[tx('s113/w:changer','Pas forcément la même société',(960,960),60)],zoom=[1.1,1.0])
doc('s114-0.1','w_part_titre',None,[src(TH)],hauteur=640)
doc('s116-0.1','w_part','s116',[src(TH)],largeur=1700)
vid('s117-0.1','neige2',4,[ban('s117','LA TÉLÉ THOMSON','Parfois, ça tourne mal')],.25)
doc('s118/w:thomson','w_dette_titre',None,[car('s118/w:jusquen','Prolongé jusqu’en 2040…',(960,945),66),src(CL)],largeur=1400,hauteur=720,dy=-60)
vid('s119-0.1','inquiet',1,[tx('s119/w:bilan','… et un dépôt de bilan',size=70)],.2)
doc('s120-0.1','w_dette','s120',[car('s120/w:trentesix','36,6 millions € de dettes',(960,945),66),src(CL)],largeur=1350,dy=-80)
doc('s121-0.1','w_3ans_titre',None,[src(AV)],hauteur=820,dy=-20)
doc('s122-0.1','w_clubic','s122/w:dirige',[car('s123','L’ancien patron',size=74),src(CL)],largeur=1600)
vid('s124-0.1','nuit_tv',9,[tx('s125/w:thomson','Toujours écrit Thomson.')],.15)
# nuance
vid('s126-0.1','reunion',2,[ban('s126','SOYONS JUSTES','Légal, et courant')],.2)
doc('s128+1.2','w_3ans','s128/w:trois-0.4',[car('s128/w:trois','Garantie : 3 ans',size=70),src(AV)],largeur=1500)
vid('s129-0.1','agacee',1,[tx('s130/w:qui','Vous croyez savoir à qui.')],.15)
# calcul personnel
pho('s132-0.2','casse2',[tx('s132/w:casse','Et le jour où ça casse ?',(960,900),90)],.2,impact=True)
pho('s133-0.1','l_brandt',[tx('s134/w:cinq','Un lave-linge à 500 €',(960,930),76)],zoom=[1.0,1.06])
vid('s135-0.1','cuisine',7,[ban('s135','JULIE','Machine achetée en magasin, panne à 14 mois')],.2)
doc('s137-0.1','w_qc','s138-0.1',[car('s138/w:vendeur','C’est le vendeur qui la doit',(960,935),62),src(QC)],largeur=1450,dy=-70)
vid('s139-0.1','canape',2,[tx('s139/w:zéro','0 €',(960,880),190,color='ambre')],.25)
vid('s140-0.1','atelier',2,[ban('s140','MARC','Garantie fabricant de 5 ans, panne à 3 ans')],.2)
doc('s142-0.1','w_qc2','s142/w:disparaît-0.6',[car('s142/w:disparaît','Elle disparaît',size=72),src(QC)],largeur=1350)
fnd('s144-0.1','casse1',[dict(type='tableau',at='s144-0.1',kicker='MÊME MACHINE, MÊME NOM',title='Ce que la panne leur coûte',premiere=.5,hauteur=130,y=430,colonnes=['Profil','Qui garantit ?','À payer'],lignes=[dict(at='s144',cells=['Julie : panne à 14 mois','Le vendeur','0 €']),dict(at='s144+0.6',cells=['Marc : panne à 3 ans','Brandt, liquidé','500 €'],fort=True)]),tx('s144+1.2','Hypothèses : appareil à 500 € ; Marc rachète au lieu de réparer',(960,800),36,'medium','clair',son='aucun'),src('Calcul : L’Envers du Business, d’après Que Choisir')])
# réflexes
vid('s148-0.1','rue',12,[tx('s148/w:trois','Trois réflexes',(960,900),92,color='ambre')],.45,impact=True)
pho('s149-0.1','casse1',[ban('s149','RÉFLEXE N°1','Retournez, cherchez l’adresse')],.15,zoom=[1.0,1.15],centre=[[.5,.5],[.7,.6]])
doc('s151-0.1','w_ue','s151/w:coordonnées',[kick('s151','RÉFLEXE N°1',(960,95)),car('s152','Sur l’appareil, l’emballage ou la notice',(960,935),60),src('Source : règlement (UE) 2023/988, articles 9 et 11, eur-lex.europa.eu')],largeur=1400,hauteur=640,dy=-20)
vid('s153-0.1','ordi',1,[tx('s153/w:vrai','Le vrai responsable')],.2)
vid('s154-0.1','reunion3',2,[ban('s154','RÉFLEXE N°2','Choisissez votre vendeur')],.2)
doc('s156-0.1','w_sp','s156',[car('s156/w:deux','2 ans de garantie légale',(960,935),66),src('Source : service-public.gouv.fr, vérifié le 17 août 2026')],largeur=1600,dy=-70)
vid('s157-0.1','papiers',3,[ban('s157','RÉFLEXE N°3','Qui va payer la garantie ?')],.2)
fnd('s159-0.1','fond',[dict(type='etapes',y=400,items=[dict(at='s159',text='Le magasin ?'),dict(at='s159/w:assureur',text='Un assureur ?'),dict(at='s159/w:marque',text='La marque ?')])])
pho('s160-0.1','seche',[tx('s160/w:coule','Si elle coule…',(960,900),84)],.15)
# chute
vid('s161-0.2','etude',4.6,[tx('s161/w:parents','La marque de vos parents ?',(960,900),84)],.25,impact=True)
fnd('s162-0.1','fond2',[tx('s162/w:confiance','Leur confiance.',(960,540),180,color='ambre',son='impact')])
pho('s163-0.2','l_panneau',[tx('s163','Et chez vous ?',(960,880),100),tx('s165/w:commentaire','Dites-le en commentaire',(960,980),46,'medium','clair')],zoom=[1.0,1.03])
doc('s166-0.1','w_portef',None,[tx('s166/w:abonnezvous','Abonnez-vous',(960,945),76,color='ambre'),src(AP)],hauteur=600,dy=-60)
vid('s167-0.1','brocante',2,[ban('s167','VENDREDI','Les marques de votre supermarché')],.25)
json.dump(dict(marque='marques',scenes=S),open('scenes.json','w'),ensure_ascii=False,indent=1)
