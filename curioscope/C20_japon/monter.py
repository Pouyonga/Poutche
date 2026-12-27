import json
CR=json.load(open('assets/credits.json'));S=[];Y='ambre'
def sc(start,type='video',src=None,els=(),**k):
    d=dict(start=start,type=type)
    if src: d['src']='assets/'+src
    d.update(k); d['elements']=list(els); S.append(d); return d
SR=lambda t:dict(type='source',text=t)
IL=SR('Image d’illustration')
def V(start,src,*els,**k): return sc(start,'video',src+'.mp4',els,**k)
def Fd(start,*els,**k): return sc(start,'fond',None,els,**k)
def A(start,n,*els,**k): return sc(start,'video','a_'+n+'.mp4',els,**k)
def D(start,src,ent,fr,source,**k):
    els=[]
    if fr: els.append(dict(type='papier',at=ent or start,text=fr,pos=[960,k.pop('yfr',925)],size=k.pop('sfr',68),r=-.7))
    source and els.append(SR('Source : '+source))
    k={'largeur':1640,'hauteur':760,'dy':-85,'dy_hl':-85,**k}
    if k.get('zoom_hl'): k['zoom_hl']=min(k['zoom_hl'],k.pop('zmax',1.1))
    if ent: k['entourer']=ent
    if k['largeur']*k.get('zoom_hl',1)<=1900: k['fixe_x']=True   # la page reste centrée : aucune ligne coupée
    return sc(start,'doc',src+'.png',els,**k)
PAP={'ambre':dict(bg=[247,201,72]),'bleu':dict(bg=[110,193,228]),'blanc':{},'rouge':dict(bg=[228,87,46],color=[255,255,255])}
def T(at,text,pos=(960,900),size=110,color='blanc',**k):
    y=min(pos[1],860 if size>105 else 930); return dict(type='papier',at=at,text=text,pos=[pos[0],y],size=size,r=(len(text)%5-2)*.7 or -1,**PAP[color],**k)
def P(start,n,*els,z=(1.0,1.12),c=((.5,.5),(.5,.5)),**k):
    if 'p_'+n not in CR: print('PHOTO MANQUANTE',n); return Fd(start,*els)
    q=CR['p_'+n]; s=q['titre']+' · '+q['musee']
    return sc(start,'photo','p_'+n+'.jpg',[*els,SR(s)],zoom=list(z),centre=[list(x) for x in c],**k)
def lou(at,x=560,h=800,**k): return dict(type='perso',nom='lou',at=at,pos=[x,1090],hauteur=h,parle=True,**k)
def globi(at,x=1340,h=460,y=900,**k): return dict(type='perso',nom='globi',at=at,pos=[x,y],hauteur=h,phase=1.3,**k)
ban=lambda at,k,t:dict(type='bandeau',at=at,kicker=k,title=t)
import sys;sys.path.insert(0,'../../fabrique')
from temps import resolve
_T=json.load(open('timings.json'));_P=json.load(open('anim/plan.json'))
def A2(start,n,*els,**k):   # animation prise en route : reste calée sur la voix
    return A(start,n,*els,debut=round(resolve(start,_T)-_P[n]['t0'],2),**k)
# cadrages des étiquettes : zoom et centre (début, fin)
ZN,CN=(1.0,2.1),((.45,.5),(.40,.24));ZH,CH_=(1.1,2.2),((.5,.45),(.465,.486));
B='bleu';RO='rouge'
SB='SBS News, télévision de Shizuoka';AS='ASCII.jp, 2021';JT='The Japan Times';FD='Agence japonaise des pompiers (FDMA)'
SE='ministère japonais de l’Économie (METI), 2011';KA='KAKEN, base japonaise de la recherche';CH='Chubu Electric Power';OC='OCCTO, septembre 2026'
KY='Kyushu Electric Power';OS='A. Kajima, école d’ingénieurs de Kitakyushu, 2016'
# --- ouverture
P('s0','pont_traversee',z=(1.0,1.25),c=((.5,.5),(.5,.42)))
A('s1-0.6','pont')
P('s2','pont_fuji',T('s2/w:même','UNE SEULE VILLE',(960,900),130),z=(1.0,1.18),c=((.5,.5),(.45,.3)))
D('s3','d_sbs','s3+0.35','« Deux sortes d’électricité »',SB,zoom_hl=1.12)
P('s4','pont_large',T('s4/w:deux','DEUX ÉLECTRICITÉS ?',(960,540),170,Y),z=(1.25,1.0),c=((.6,.45),(.5,.5)),assombrir=.3)
A('s5','achats')
D('s6','d_taito','s6+0.4','Tokyo : « l’origine du 50 hertz »','arrondissement de Taito, Tokyo',zoom_hl=1.12)
P('s8','poteau',z=(1.0,1.08))
A('s9','ile')
# --- le jeu de l'étiquette
P('s11','etiquette_nec',T('s13','CELUI-LÀ !',(960,930),130),z=(1.0,1.12))
P('s15','etiquette_nec2',T('s15/w:H','CHERCHE « Hz »',(960,985),110,out='s17'),T('s17+0.05','50/60 Hz',(960,900),190,RO),z=ZN,c=CN)
D('s18','d_apple','s18/w:accepte','« de 50 à 60 Hz »','Apple, assistance',zoom_hl=1.12)
P('s19','etiquette_hp',T('s19/w:hertz','« HERTZ »',(960,130),130),z=ZH,c=CH_)
A('s20','hertz')
P('s27','transfo',z=(1.0,1.1),c=((.5,.5),(.55,.5)))
A2('s29','transfo')
P('s31','prise_jp',T('s31/w:pays','CHANGER DE PAYS',(960,930),120),z=(1.0,1.15))
P('s32','pont_entree',T('s32/w:trottoir','DE TROTTOIR ?',(960,930),130,out='s33'),T('s33+0.1','DE RIVE !',(960,930),170,Y),z=(1.0,1.18),c=((.5,.5),(.55,.45)))
Fd('s34',lou('s34+0.05',x=480),globi('s34+0.1',x=1480),T('s34+0.15','60 − 50 = 10',(960,130),160),T('s34/w:vraiment-0.3','ET ALORS ?',(960,330),120,RO))
# --- les horloges
P('s35','horloge_seiko',T('s35/w:horloges','UNE VIEILLE HORLOGE',(960,930),120),z=(1.0,1.15))
A2('s36','compte')
A('s39','horloges')
Fd('s49',dict(type='tableau',at='s49+0.05',kicker='',title='Si tu changes de rythme',hauteur=175,y=400,taille=54,premiere=.44,colonnes=['','Ce que dit la compagnie'],lignes=[dict(at='s49+0.1',cells=['Télé, ordinateur','rien à faire']),dict(at='s49/w:prévient-0.4',cells=['Ventilateur, mixeur','ça marche autrement']),dict(at='s49/w:clients',cells=['Lave-linge, horloge','pas tel quel'],fort=True)]),SR('Source : '+CH+' (vérifier chaque appareil)'))
D('s50','d_chuden','s50+0.3','Lave-linge, minuteries, horloges, micro-ondes : pièce à changer',CH,sfr=60,zoom_hl=1.15,zmax=1.15)
D('s51','d_ascii_titre',None,'Un vieux réveil japonais',AS)
A2('s52','levier')
Fd('s54',lou('s54+0.05'),globi('s54+0.1'),T('s54/w:arrivé','ET CHEZ TOI ?',(960,130),130))
D('s55','d_entsoe_titre',None,'6 mars 2018 : 25 pays','ENTSO-E, réseau électrique européen')
A('s55/w:fours','four')
D('s56','d_entsoe','s56/w:courant','« près de six minutes »','ENTSO-E, 6 mars 2018',zoom_hl=1.12)
A2('s57','four')
P('s58','horloge_copal',T('s58/w:règle','ÇA SE RÈGLE',(960,930),130),z=(1.0,1.12))
P('s59','rue_poteaux',T('s59/w:pays','ET UN PAYS ?',(960,930),150),z=(1.0,1.12))
# --- le désordre du début
A('s60','desordre')
D('s61','r_osaka','s61/w:cent','Osaka, 1889 : 125 hertz','Institut des ingénieurs électriciens du Japon (IEEJ)',zoom_hl=1.12)
A2('s62','desordre')
A('s64','reseaux')
D('s67','d_jt','s67/w:imaginé','« Qui aurait pu l’imaginer ? »',JT,zoom_hl=1.12)
A('s68','zigzag')
D('s70','d_jtown','s70/w:Sakae+0.2','« Chez moi 50, chez le voisin 60 ? »','J-Town Net, 2022',zoom_hl=1.1)
A('s70/w:poteau','poteaux')
P('s72','rue_poteaux',z=(1.35,1.2),c=((.5,.7),(.5,.6)))
P('s73','tokyo',T('s73/w:manque','ET S’IL EN MANQUE ?',(960,930),130),z=(1.0,1.12))
# --- mars 2011
A('s74','seisme')
D('s76','r_manque','s76/w:comptes','Il manque 10 millions de kW : 10 gigawatts',SE,zoom_hl=1.12,sfr=62)
Fd('s77+0.6',dict(type='barres',at='s77+0.6',kicker='',title='Région de Tokyo, à l’heure de pointe',largeur=1050,y=430,items=[dict(at='s77+0.65',label='Il en faudrait',value=41,unit=' GW',color=[247,201,72]),dict(at='s77/w:manquer',label='Il y en a',value=31,unit=' GW',color=[110,193,228])]),SR('Source : '+SE))
D('s78','r_reacteur','s78+0.3','1 gigawatt : « un réacteur »','Institut de technologie de Muroran',zoom_hl=1.12)
A('s79','converti')
A('s82','verres')
A('s86','quartiers')
D('s88','r_dix','s88/w:Dix+0.2','Dix jours en tout',FD,zoom_hl=1.12)
D('s88/w:trois','r_trois','s88/w:heures','Trois heures maximum',SE,zoom_hl=1.12)
D('s89','r_tokyo','s89/w:centre','Les 23 arrondissements de Tokyo, sauf exceptions',SE,zoom_hl=1.12,sfr=62)
# --- les trois boutons
A('s90','boutons')
A('s96','rameurs')
D('s100','r_sakuma','s100/w:mille','La première du genre au monde','J-POWER, station de Sakuma',zoom_hl=1.12)
P('s101','shinkansen2',T('s101/w:train','MÊME LE TRAIN !',(960,150),130),z=(1.6,2.0),c=((.4,.8),(.6,.82)))
D('s102','r_jr','s102/w:soixante','60 hertz sur toute la ligne','JR Central, 28 mai 2021',zoom_hl=1.12)
A2('s103','train')
A('s105','debit')
A2('s108+0.7','debit')
D('s110','r_2031','s110/w:novembre','Novembre 2031',OC,zoom_hl=1.12)
A('s111','bouton3')
# --- Kyushu
A('s114','kyushu')
D('s116','r_kyushu','s116/w:gouvernement','13 décembre 1949 : « décision du gouvernement »',OS,zoom_hl=1.12,sfr=62)
P('s117','kyushu',z=(1.0,1.12))
A('s118','payer')
D('s119','d_kyuden','s119/w:juin','1960 : c’est terminé',KY,zoom_hl=1.12)
A2('s120','kyushu')
A('s122','ile',debut=4.2)
# --- le plan oublié
D('s123','d_kaken_titre',None,None,None)
S[-1]['elements'].append(T('s124/w:plan','UN PLAN !',(960,560),200,RO)); S[-1]['impact']=True
A('s125','plan46')
P('s126','ruines2',z=(1.0,1.12))
A2('s127','plan46',T('s127/w:même','AUTANT TOUT REFAIRE !',(700,930),96,B))
A2('s128','plan46')
D('s130','d_kaken','s130/w:explique','« L’argent, le matériel et les bras »',KA,zoom_hl=1.12)
A2('s132','manque')
Fd('s133+0.4',dict(type='tableau',at='s133+0.45',kicker='',title='Le même bouton',hauteur=190,y=450,taille=60,premiere=.36,colonnes=['','La décision','Le résultat'],lignes=[dict(at='s133+0.5',cells=['Une île, Kyushu','1949','fini en 1960'],fort=True),dict(at='s134-0.3',cells=['Tout le pays','plan de 1946','jamais appliqué'])]))
D('s134+0.9','d_kakenlast','s134/w:dernier','« Le dernier » plan pour tout le pays',KA,zoom_hl=1.12)
P('s135','ville_pont_aerien',T('s135/w:riche','LE JAPON S’ENRICHIT',(960,930),120),z=(1.0,1.15))
A2('s136','usines')
# --- la facture
D('s138','d_nikkei_titre',None,'Mars 2012','Nikkei, 7 mars 2012')
Fd('s139/w:lest',lou('s139/w:lest+0.05'),globi('s140+0.05'),T('s140','À TON AVIS ?',(960,130),150))
D('s141','d_nikkei','s141+0.2','« Environ 10 000 milliards de yens »','Nikkei, 7 mars 2012',zoom_hl=1.12)
A2('s142','facture')
Fd('s143',dict(type='tableau',at='s143+0.05',kicker='',title='Et par habitant ?',hauteur=175,y=400,taille=58,premiere=.42,colonnes=['',''],lignes=[dict(at='s143+0.05',cells=['La facture','58 milliards d’euros']),dict(at='s143+0.4',cells=['Les habitants','123 millions']),dict(at='s143/w:quatre',cells=['Chacun','plus de 450 euros'],fort=True)]),SR('Calcul CurioScope, cours du 24 décembre 2026'))
A2('s144','facture')
D('s146','d_sbs40','s146+0.3','« Plus de 40 ans »',SB,zoom_hl=1.12)
A2('s146/w:quarante','quarante')
P('s147','pont_entree',T('s147/w:pourquoi','ALORS, POURQUOI ?',(960,930),130,Y),z=(1.25,1.1),c=((.6,.5),(.5,.5)))
A('s148','reponse')
# --- retour au pont
P('s151','pont_large',T('s152','400 MÈTRES',(960,930),150),z=(1.0,1.2),c=((.5,.5),(.45,.45)))
A2('s153/w:mairie','retour')
P('s156','etiquette_hp',T('s156/w:chargeur','ET LE TIEN ?',(960,130),130),z=(1.9,2.3),c=((.465,.47),(.465,.486)))
P('s157','pont_fuji',T('s157','50',(560,250),220,B),T('s157/w:soixante','60',(960,250),220,Y),T('s157/w:deux','LES DEUX ?',(1430,250),130),T('s158/w:commentaire','EN COMMENTAIRE',(960,930),130),z=(1.18,1.0),c=((.45,.3),(.5,.5)))
json.dump(dict(accent=[247,201,72],fond=[58,24,52],fond_image='assets/fond.png',volume_bruitages=.7,rendu=dict(sat=1.02,con=1.03,bri=1.0),vignette=60,grain=.015,fondu=.2,sons_sup='sons_sup.wav',baisse=[['s29:fin-0.5','s31+0.2'],['s41+0.3','s42']],musique=dict(serie=3,plan=[[0,'enquete'],['s34','tension'],['s60','enquete'],['s74','tension'],['s90','enquete'],['s123','tension'],['s135','enquete'],['s147','conclusion']]),scenes=S),open('scenes.json','w'),ensure_ascii=False,indent=1)
