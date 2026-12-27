import json
S=[];Y='ambre'
def sc(start,type='video',src=None,els=(),**k):
    d=dict(start=start,type=type)
    if src: d['src']='assets/'+src
    d.update(k); d['elements']=list(els); S.append(d); return d
def V(start,src,*els,**k): return sc(start,'video',src+'.mp4',els,**k)
def Fd(start,*els,**k): return sc(start,'fond',None,els,**k)
def D(start,src,ent,fr,source,**k):
    els=[]
    if fr: els.append(dict(type='cartouche',at=ent or start,text=fr,pos=[960,k.pop('yfr',935)],size=k.pop('sfr',46)))
    if source: els.append(dict(type='source',text=source))
    k={'largeur':1560,'hauteur':800,'dy':-40,**k}
    if ent: k['entourer']=ent
    return sc(start,'doc',src+'.png',els,**k)
def T(at,text,pos=(960,540),size=90,color='blanc',**k): return dict(type='texte',at=at,text=text,pos=list(pos),size=size,color=color,weight='black',**k)
def lou(at,x=560,h=800,**k): return dict(type='perso',nom='lou',at=at,pos=[x,1090],hauteur=h,parle=True,**k)
def globi(at,x=1340,h=460,y=900,**k): return dict(type='perso',nom='globi',at=at,pos=[x,y],hauteur=h,phase=1.3,**k)
def tel(at,*items,**k): return dict(type='telephones',at=at,items=list(items),**k)
def it(x,at,label,clips,couleur=Y,**k): return dict(x=x,at=at,label=label,couleur=couleur,clips=[[c[0],f'assets/{c[1]}.mp4',c[2]] for c in clips],**k)
B=[37,220,225]; RG=[255,86,96]
ban=lambda at,k,t:dict(type='bandeau',at=at,kicker=k,title=t)

def P(start,src,*els,z=(1.0,1.12),c=((.5,.5),(.5,.5)),**k): return sc(start,'photo',src,els,zoom=list(z),centre=[list(x) for x in c],**k)
SR=lambda t:dict(type='source',text=t)
# --- ouverture
P('s0','p_salis.jpg',SR('Cathédrale de Salisbury, John Constable, vers 1825 (Metropolitan Museum)'),z=(1.0,1.25),c=((.5,.5),(.6,.45)),debut=0)
D('s1','d_tombe','s1+0.4','« né le 13 mai 1683, mort le 19 février de la même année »','Source : université de Nottingham, « Historical Year and the Civil Year »',zoom_hl=1.3)
V('s3','m48540',T('s3','Mort avant d’être né ?',(960,540),120,Y),assombrir=.3)
P('s5','p_nef.jpg',T('s5/w:aucune','Aucune erreur',(960,540),120),SR('Intérieur de la cathédrale de Salisbury, 1858 (Metropolitan Museum)'),bri=1.5)
V('s6','m39822',T('s6/w:pourquoi','Pourquoi',(960,470),90),T('s6/w:premier','le 1er janvier ?',(960,610),130,Y),assombrir=.35)
V('s7','m46101',T('s7/w:rien','Rien de spécial dans le ciel',(960,900),80))
V('s9','m22752',T('s9','Quelqu’un l’a choisi.',(960,540),110,Y),assombrir=.4)
Fd('s10',lou('s10+0.05'),globi('s11'),T('s10+0.1','Lou',(560,150),70,Y),T('s11','Globi',(1340,300),70,Y))
# --- 1. les mois
V('s13','m17412',ban('s13+0.2','Premier indice','Il est caché dans le nom des mois'),impact=True)
Fd('s14',dict(type='tableau',at='s14',kicker='Regarde bien',title='Un nombre dans chaque nom',colonnes=['Le mois','Le nombre caché'],premiere=.55,lignes=[dict(cells=['SEPTembre','7'],at='s14/w:sept'),dict(cells=['OCTObre','8'],at='s15'),dict(cells=['NOVembre','9'],at='s16'),dict(cells=['DÉCembre','10'],at='s17')],y=430,hauteur=115))
P('s18','p_mois.jpg',T('s18/w:douzième','12e mois ?!',(360,540),84,Y),SR('Page de calendrier, XIIIe siècle (Metropolitan Museum)'))
V('s19','m11122',T('s19/w:départ','L’année a changé de départ',(960,900),84,Y))
D('s20','d_ngmars','s20/w:mars','« l’année commençait en mars »','Source : National Geographic, 1er mars 2023',zoom_hl=1.12)
Fd('s21',dict(type='tableau',at='s21',kicker='Compte à partir de mars',title='Tout redevient logique',colonnes=['Mois','Avec mars en premier','Aujourd’hui'],premiere=.34,lignes=[dict(cells=['Mars','1er','3e'],at='s21+0.1'),dict(cells=['Septembre','7e','9e'],at='s22',fort=True),dict(cells=['Décembre','10e','12e'],at='s22/w:septième')],y=470,hauteur=130))
P('s23','p_semer.jpg',T('s23/w:sème','On sème',(960,900),90,Y),SR('Les travaux des mois, broderie, XVIIe siècle (Metropolitan Museum)'),z=(1.25,1.45),c=((.4,.5),(.55,.5)))
P('s23/w:repart','p_guerrier.jpg',T('s24/w:guerre','Mars, dieu de la guerre',(960,900),84,Y),SR('Guerrier, relief romain, IIe siècle (Art Institute of Chicago)'),z=(1.0,1.15))
V('s25','m3370',T('s26/w:nom','Des mois sans nom',(960,540),110),assombrir=.2)
P('s27','p_janustemple.jpg',ban('s27+0.2','Plus tard','Rome ajoute janvier'),SR('Temple de Janus, Piranèse, 1748 (Art Institute of Chicago)'),sat=.9,bri=.8)
P('s28/w:Janus','p_janus.jpg',T('s28/w:Janus','Janus',(960,110),110,Y),T('s29/w:arrière','le passé',(300,560),84),T('s29/w:avant','l’avenir',(1620,560),84),SR('Pièce romaine, 225-214 avant J.-C. (Art Institute of Chicago)'),z=(1.0,1.06))
V('s31','m1759',T('s33','L’administration !',(960,540),140,Y),assombrir=.4)
# --- 2. Rome
P('s34','p_consuls.jpg',T('s34/w:consuls','Les consuls',(960,900),100,Y),SR('Sénateurs et soldats romains, dessin (Art Institute of Chicago)'),sat=.9,bri=.72,impact=True)
D('s35','d_153','s35/w:entrée','153 av. J.-C. : entrée en poste « au 1er janvier »','Source : History.com, « When the New Year Wasn’t in January »',zoom_hl=1.12)
D('s36','d_hispania','s36+0.3','« à la suite de la révolte en Hispanie »','Source : Wikipédia (anglais), New Year’s Day',zoom_hl=1.12)
P('s37','p_cesar.jpg',T('s37/w:Jules','Jules César',(300,540),76,Y),SR('Jules César, gravure, vers 1633 (Art Institute of Chicago)'),z=(1.05,1.25),c=((.5,.4),(.5,.3)))
P('s38','p_cesarpiece.jpg',T('s38/w:retard','Du retard !',(330,540),84,Y),SR('Denier à l’effigie de César, 42 avant J.-C. (Art Institute of Chicago)'),z=(1.0,1.1))
Fd('s38/w:quatre',dict(type='compteur',at='s38/w:quatre',value=445,suffix=' jours',pos=[960,480],size=230,color=Y),T('s38/w:quatre+0.3','l’année la plus longue de Rome',(960,680),64),SR('Source : Wikipédia (anglais), Julian calendar'))
D('s38/w:jours','d_445','s38/w:jours+0.2','« l’an 46 av. J.-C. a duré 445 jours »','Source : Wikipédia (anglais), Julian calendar')
# --- 3. Moyen Âge
V('s40','m31973',ban('s42','Moyen Âge','Le 1er janvier perd sa place'),impact=True)
P('s43','p_heures.jpg',T('s43/w:sacré','Un jour sacré',(960,960),84,Y),SR('Livre d’heures, vers 1420 (Art Institute of Chicago)'))
P('s44','p_nativ.jpg',T('s44/w:Lyon','Lyon',(400,470),90),T('s44/w:Noël','Noël',(400,600),130,Y),SR('La Nativité, Fra Bartolomeo, 1504-1507 (Art Institute of Chicago)'))
P('s45','p_annon.jpg',T('s45+0.1','Ailleurs',(330,470),84),T('s45/w:vingt-cinq','25 mars',(330,600),104,Y),SR('L’Annonciation, 1490-1495 (Art Institute of Chicago)'))
P('s46','p_paques.jpg',T('s46+0.1','Ailleurs encore',(330,470),64),T('s46/w:Pâques','Pâques',(330,600),110,Y),SR('La Résurrection, vers 1619-1620 (Art Institute of Chicago)'))
V('s47','m34706',T('s47/w:change','Pâques change de date',(960,540),110,Y),assombrir=.3)
Fd('s48',dict(type='barres',at='s48',kicker='Quand l’année commence à Pâques',title='Une année… élastique',unit=' jours',items=[dict(label='Pâques 1558 à Pâques 1559',value=350,decimals=0,unit=' jours',at='s48/w:trois'),dict(label='Pâques 1559 à Pâques 1560',value=385,decimals=0,unit=' jours',at='s48/w:trois#2')]),SR('Calcul CurioScope, dates de Pâques du calendrier julien'))
P('s49','carte_france.png',z=(1.0,1.18),c=((.5,.5),(.5,.52)),sat=1.1,bri=1.1)
D('s49/w:changes','d_hero2','s49/w:changes+0.3','« à Lyon, le 25 décembre ; ailleurs encore, Pâques »','Source : Herodote.net, 9 août 1564',zoom_hl=1.12)
P('s50','p_charles.jpg',T('s50+0.2','1564',(1540,330),150,Y),T('s50/w:Charles','Charles IX',(1540,500),100),T('s50/w:adolescent','14 ans',(1540,640),84,B),SR('Charles IX, style de François Clouet, vers 1561 (Metropolitan Museum)'),z=(1.0,1.12),c=((.4,.4),(.4,.35)),bri=1.25,impact=True)
D('s51','d_hero','s51/w:toute','L’édit « fixe au 1er janvier le début de l’année »','Source : Herodote.net, 9 août 1564',zoom_hl=1.12)
V('s52','m35891',T('s52/w:poisson','Le poisson d’avril ?',(960,540),120,Y),assombrir=.3)
V('s52/w:moqué','m29435',T('s53','Jolie histoire…',(960,430),84),T('s54','pas prouvée',(960,570),120,Y),assombrir=.3)
D('s55','d_poisson','s55/w:quinze','Un poème de 1508 parle déjà d’un « poisson d’avril »','Source : National Geographic, 31 mars 2026',zoom_hl=1.12)
# --- 4. l'énigme
P('s56','carte_uk.png',z=(1.0,1.3),c=((.5,.5),(.46,.38)),sat=1.1,bri=1.1,impact=True)
D('s57','d_lady','s57/w:garde','Jusqu’en 1751, l’année anglaise commence « le 25 mars »','Source : université de Nottingham',zoom_hl=1.12)
V('s58','m48574',T('s58/w:mille','1752',(960,540),200,Y),assombrir=.3)
P('s59','p_salis.jpg',z=(1.5,1.7),c=((.6,.4),(.62,.38)))
P('s60','frise1.png',z=(1.0,1.0)); P('s61','frise2.png',z=(1.0,1.0)); P('s62/w:lannée','frise3.png',z=(1.0,1.0))
S[-1]['start']='s62/w:lannée'
P('s63','frise4.png',z=(1.0,1.0))
D('s64','d_mars25','s64+0.2','« l’année allait de mars à mars »','Source : université de Nottingham',zoom_hl=1.3)
D('s65','d_282','s65/w:deux','1751 : « une année courte, de seulement 282 jours »','Source : Historic UK',zoom_hl=1.12)
# --- 5. aujourd'hui
V('s66','m4155',ban('s66+0.2','Et aujourd’hui ?','Le monde entier est-il d’accord ?'),impact=True)
P('s68','carte_nouvelan.png',z=(1.1,1.5),c=((.6,.42),(.66,.42)),sat=1.1,bri=1.1)
D('s69/w:avec','d_eth','s69/w:treize','« L’année éthiopienne dure 13 mois »','Source : Africanews, 12 septembre 2019',zoom_hl=1.12)
V('s70','m19161',T('s70/w:deux','2019',(960,540),260,'blanc'),assombrir=.35)
V('s71','m25185',T('s71/w:Révolution','La Révolution',(960,460),90),T('s71/w:septembre','nouvel an le 22 septembre',(960,600),90,Y),assombrir=.35)
D('s72','d_rep','s72+0.3','« Napoléon l’a déclaré aboli » le 1er janvier 1806','Source : Wikipédia (anglais), calendrier républicain',zoom_hl=1.12)
P('s72/w:douzaine','p_napo.jpg',T('s72/w:douzaine','Fini en 1806',(290,540),70,Y),SR('Napoléon Ier, tapisserie d’après Gérard, 1808-1811 (Metropolitan Museum)'))
# --- réponse
V('s73','m28889',T('s73/w:premier','Le 1er janvier ?',(960,540),130,Y),assombrir=.25)
V('s74','m14428',T('s74/w:ciel','Pas le ciel ✗',(960,540),110),assombrir=.2)
Fd('s75',dict(type='etapes',at='s75',y=330,items=[dict(text='Deux consuls pressés (153 av. J.-C.)',at='s75/w:deux',n='1'),dict(text='Un général qui aimait l’ordre (César)',at='s75/w:général',n='2'),dict(text='Un roi de 14 ans (Charles IX)',at='s75/w:roi',n='3')]),globi('s75+0.3',x=1660,h=360,y=980))
Fd('s76',lou('s76',x=480),globi('s76+0.3',x=1560,h=300,y=1040),T('s76+0.2','Et toi, quel jour ?',(1220,250),92,Y),T('s77','Au printemps ?',(1220,400),72),T('s78','À la rentrée ?',(1220,520),72),T('s79/w:anniversaire','À ton anniversaire ?',(1220,640),72))
V('s81','m51539',T('s81','Bonne année !',(960,540),170,Y),assombrir=.15)
V('s82','mcafe',globi('s82+0.1',x=960,h=460,y=1000,content=True),T('s82','La prochaine fois',(960,170),64),T('s82/w:café','Café ou thé ?',(960,310),130,Y),assombrir=.35)
json.dump(dict(accent=[255,210,63],fond=[16,38,74],rendu=dict(sat=1.08,con=1.05,bri=1.0),vignette=90,grain=.02,fondu=.3,musique=dict(serie=1,plan=[[0,'tension'],['s13','enquete'],['s40','tension'],['s56','enquete'],['s73','conclusion']]),scenes=S),open('scenes.json','w'),ensure_ascii=False,indent=1)
