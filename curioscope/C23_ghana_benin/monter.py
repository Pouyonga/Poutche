import json
CR=json.load(open('assets/credits.json'));S=[];B='bleu';R='rouge';N='encre'
def sc(start,type='video',src=None,els=(),**k):
    d=dict(start=start,type=type)
    if src: d['src']='assets/'+src
    d.update(k); d['elements']=list(els); S.append(d); return d
SR=lambda t:dict(type='source',text=t)
IL=SR('Image d’illustration')
def V(start,src,*els,**k): return sc(start,'video',src+'.mp4',els,**k)
def Fd(start,*els,**k):
    if any(e.get('type')=='tableau' for e in els): return sc(start,'photo','fond_encre.png',els,zoom=[1.0,1.0],sujet='fond_'+start,**k)
    return sc(start,'fond',None,els,**k)
def A(start,n,*els,**k): return sc(start,'video','a_'+n+'.mp4',els,**k)
def D(start,src,ent,fr,source,**k):
    els=[]
    if fr: els.append(dict(type='papier',at=ent or start,text=fr,pos=[960,k.pop('yfr',925)],size=k.pop('sfr',72),r=-.7,**PAP['encre']))
    source and els.append(SR('Source : '+source))
    k={'largeur':1640,'hauteur':760,'dy':-85,'dy_hl':-85,**k}
    if k.get('zoom_hl'): k['zoom_hl']=min(k['zoom_hl'],k.pop('zmax',1.1))
    if ent: k['entourer']=ent
    if k['largeur']*k.get('zoom_hl',1)<=1900: k['fixe_x']=True   # la page reste centrée : aucune ligne coupée
    return sc(start,'doc',src+'.png',els,**k)
PAP={'blanc':dict(bg=[247,241,228],color=[27,32,54]),'bleu':dict(bg=[46,63,148],color=[247,241,228]),'rouge':dict(bg=[217,58,38],color=[247,241,228]),'encre':dict(bg=[27,32,54],color=[247,241,228])}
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

HA='Parlement britannique, débat du 11 décembre 1956 (Hansard)';JO='MyJoyOnline, 3 août 2020, d’après un livre';CI='Citi Newsroom, 5 mars 2026';MJ='rapport du 22 juin 1894, Digithèque MJP';WK='Wikipédia'
def D2(start,mid,src,ent,fr,source,**k):   # le vrai site d'abord, puis la phrase
    D(start,src+'_titre',None,None,source); D(mid,src,ent,fr,source,**{'zoom_hl':1.1,**k})
def G(at,x=1650,h=400,y=1060,**k): return globi(at,x=x,h=h,y=y,**k)
# --- ouverture
A('s0','etiquette')
D2('s2','s2/w:mille-0.3','d_ha_royaume','s2/w:ancien','« Un ancien royaume, en territoire français »',HA)
P('s3','bronze3',T('s3+0.1','ET LE BÉNIN ?',(960,900),150,B,out='s4/w:lactuel-0.2'),T('s4/w:lactuel-0.1','C’ÉTAIT AU NIGERIA',(960,900),150,R),z=(1.0,1.15),c=((.5,.5),(.5,.4)))
A('s5','question')
A('s6','erreur')
D('s7','d_jo_braimah','s7/w:protesté-0.6','« Pourquoi le nom d’une nation vaincue ? »',JO,zoom_hl=1.1)
A('s8','indice')
# --- le jeu
A('s10','jeu',G('s10+0.1',x=230))
A('s15','pose')
A('s17','mesure')
A('s19','varsovie')
A2('s20','mesure',T('s20/w:sept-0.2','767 KM JUSQU’À LA FRONTIÈRE',(600,930),88,N))
# --- le vrai Ghana
D('s21','d_ci_titre','s22+0.1','« Ghana » : « le titre du souverain »',CI,zoom_hl=1.1)
A('s23','majeste')
A('s25','wagadou')
A('s26','or_')
D('s27','d_kou_bakri','s28/w:jamais','Al-Bakri « n’est jamais venu »',WK,zoom_hl=1.1)
A('s29','villes')
P('s30','oualata',T('s30/w:pierre-0.2','ICI, OUALATA, UNE AUTRE VILLE',(960,900),105),z=(1.0,1.12))
D('s31-0.6','d_kou_ins','s31+0.1','« Aucune inscription » ne l’identifie',WK,zoom_hl=1.1)
A('s32','saut')
# --- la dispute
A('s34','goldcoast')
D('s37','d_ci_akan','s39/w:autre','J. B. Danquah cherche un autre nom',CI,zoom_hl=1.1)
A('s40','akans',T('s40+0.1','J. B. DANQUAH, AVOCAT',(960,130),120,N))
D('s42','d_ho','s42/w:lancien','« New Ghana », le nouveau Ghana',CI,zoom_hl=1.1)
D('s43','d_ci_preuve','s44/w:preuve','« Pas de lien direct établi »',CI,zoom_hl=1.1)
D('s45','d_jo2_titre',None,None,JO)
S[-1]['elements'].insert(0,T('s45+0.1','1956',(960,900),150,N))
A('s47','vote72')
A('s49','debat')
D('s53','d_jo_braimah','s54','« Une nation battue par nous »',JO,zoom_hl=1.1)
Fd('s55',dict(type='tableau',at='s55+0.05',kicker='',title='Qui a battu l’empire du Ghana ?',hauteur=170,y=360,taille=60,premiere=.42,colonnes=['',''],lignes=[dict(at='s55+0.1',cells=['Le député','le Songhaï, ses ancêtres']),dict(at='s55/w:historiens-0.1',cells=['Les historiens','pas d’accord'])]),SR('Sources : MyJoyOnline, 3 août 2020 ; Wikipédia, « Ghana Empire »'))
A('s56','ancetres')
D('s57','d_jo_conseils','s57/w:conseils','« Trois conseils territoriaux » : Gold Coast',JO,zoom_hl=1.1)
D('s58','d_jo_edusei','s58/w:proposé-0.3','« Les premiers à avoir proposé ce nom »',JO,zoom_hl=1.1)
A('s59','parti')
A('s61','urne',lou('s61+0.05',x=360,h=560),G('s61+0.1',x=1560,h=380))
A('s63','gagne')
D('s64','d_ha_romantic_titre',None,None,HA);D('s64/w:regrettera-0.2','d_ha_romantic','s65/w:romantique-0.2','« Certaines associations romantiques »','John Hall, '+HA,zoom_hl=1.1)
Fd('s66',lou('s66+0.05',x=420,h=760),T('s66/w:répondu','NKRUMAH, 10 JUILLET 1953',(1190,420),110,B),T('s66/w:mille','3 ANS AVANT LE DÉBAT',(1190,620),110))
D('s67','d_jo_romant','s67/w:romantisme-0.2','« … comme une inspiration pour l’avenir »',JO,zoom_hl=1.1)
P('s68','indep',T('s68+0.3','6 MARS 1957',(960,900),170,N),z=(1.0,1.15))
P('s69','timbre',z=(1.0,1.06))
P('s70','gold',z=(1.0,1.08))
P('s71','surcharge',z=(1.0,1.1))
P('s72','timbres2',z=(1.0,1.05))
P('s73','surcharge6',T('s73/w:lancien','LE NOUVEAU NOM SUR L’ANCIEN',(960,910),104,N),z=(1.05,1.0))
P('s74','indep',T('s74+0.1','70 ANS',(960,880),230,R,out='s75'),T('s75','BON ANNIVERSAIRE, LE GHANA !',(960,880),130,R),z=(1.15,1.3),c=((.5,.5),(.5,.42)))
# --- le Bénin
A('s76','couches')
A('s79','dahomey')
P('s80/w:palais-0.3','abomey2',T('s80/w:Abomey-0.1','À ABOMEY',(960,900),150,R),z=(1.0,1.1))
A('s81','echange')
Fd('s82',lou('s82+0.05',x=360,h=430),globi('s82+0.1',x=1600,h=360,y=1050),dict(type='tableau',at='s82+0.1',kicker='',title='Pourquoi changer de nom ?',hauteur=130,y=335,taille=62,premiere=.16,colonnes=['',''],lignes=[dict(at='s83',cells=['1','plus le nom d’un seul royaume']),dict(at='s84',cells=['2','pour la gloire'])]))
Fd('s86',lou('s86+0.05',x=420,h=760),globi('s86+0.1',x=1500,h=460),T('s86/w:trouve','LES DEUX !',(1000,250),230,R))
P('s87','abomey',T('s87/w:Fons-0.1','LE ROYAUME DES FONS',(960,130),120,R),z=(1.0,1.08))
A('s88','royaumes')
D('s89','d_dah','s89+0.4','Bénin : un nom « neutre »',WK,zoom_hl=1.1)
D2('s90','s90/w:nom-0.2','d_af_gloire','s90/w:glorieux-0.3','« Le passé glorieux » de l’Afrique','Elikia M’Bokolo, AfricaMuseum')
Fd('s91',lou('s91+0.05',x=360,h=360),globi('s91+0.1',x=1600,h=310,y=1060),dict(type='tableau',at='s91+0.05',kicker='',title='Où en est l’enquête ?',hauteur=125,y=320,taille=58,premiere=.68,colonnes=['',''],lignes=[dict(at='s91/w:discours',cells=['Discours de Mathieu Kérékou, 1975','pas lu']),dict(at='s93',cells=['Un nom plus large','possible']),dict(at='s93+0.4',cells=['Un nom glorieux','possible'])]))
P('s94','bronze2',T('s95/w:lancien','L’ANCIEN ROYAUME',(960,900),150,R),z=(1.0,1.12),c=((.5,.5),(.5,.4)))
A('s97','jeu2',G('s97+0.1',x=230))
A('s98','benincity')
P('s100','bronze1',T('s100/w:palais','LE DÉCOR DU PALAIS',(960,900),130),z=(1.0,1.1))
D('s101','d_alj','s101/w:soldats','« Les objets ont été volés en 1897 »','Al Jazeera, 21 juin 2025',zoom_hl=1.1)
P('s102','boston',z=(1.0,1.12))
D('s103','d_nl','s103/w:cent-0.2','119 bronzes rendus au Nigeria','Gouvernement des Pays-Bas, 18 juin 2025',zoom_hl=1.1)
P('s104','bronze3',T('s104/w:voisin-0.3','ET LE NOM ?',(960,900),160,B),z=(1.35,1.15),c=((.5,.4),(.5,.45)))
# --- le nom sous le nom
A('s105','decolle')
D('s111','d_mj_1893','s111/w:colonie-0.4','La « colonie du Bénin » : 10 mars 1893','Digithèque MJP, université de Perpignan',zoom_hl=1.1)
A('s112','ans82')
A('s113','efface')
D('s114','d_mj_vocable','s115/w:sapplique','« Aux vastes territoires anglais »',MJ,zoom_hl=1.1)
P('s115/w:territoires','carte_ang',T('s116/w:Nigeria-0.2','AUJOURD’HUI, LE NIGERIA',(960,900),130,R),z=(1.0,1.12))
A('s117','colle')
D('s117/w:éviter','d_mj_erreurs','s117/w:erreurs','« Pour éviter des erreurs géographiques »',MJ,zoom_hl=1.1)
A('s118','avis')
D('s120','d_mj_conquete','s120/w:souvenir-0.3','« Consacrer le souvenir de la conquête »',MJ,zoom_hl=1.1)
P('s121','amazone',T('s121+0.2','DAHOMEY, 1894',(960,900),150,N),z=(1.0,1.1))
Fd('s122',dict(type='tableau',at='s122+0.05',kicker='',title='Dahomey, un seul mot',hauteur=190,y=360,taille=62,premiere=.40,colonnes=['',''],lignes=[dict(at='s122+0.1',cells=['À Paris, en 1894','« le souvenir de la conquête »']),dict(at='s122/w:trophée-0.3',cells=['Au Bénin, aujourd’hui','?'])]),SR('Sources : '+MJ+' ; presidence.bj'))
D2('s123','s123/w:Dahomey-0.3','d_pres','s123/w:résistant-0.5','« Le plus résistant à l’occupation »','présidence du Bénin, presidence.bj')
# --- 1975, le golfe
D('s124','d_trib_titre',None,None,'La Nouvelle Tribune, 30 novembre 2022')
D('s125','d_trib','s125/w:retrouvé-0.1','« Sa première dénomination, le Bénin »','La Nouvelle Tribune, 30 novembre 2022',zoom_hl=1.1)
Fd('s126',lou('s126+0.05',x=420,h=760),T('s126/w:texte-0.1','UN TEXTE DE 1975 ?',(1190,420),130,B),T('s126/w:confirme-0.2','PAS TROUVÉ',(1190,630),150,R))
P('s127','bellin_roy',T('s127/w:français-0.2','UN ROYAUME AFRICAIN',(960,900),130,R),z=(1.0,1.15),c=((.5,.5),(.65,.4)))
A('s128','golfe')
P('s130','bellin_golfe',T('s131/w:cartes-0.2','DÉJÀ ÉCRIT, AU XVIIIe SIÈCLE',(960,900),120,N),z=(1.0,1.35),c=((.5,.5),(.5,.42)))
# --- le Mali, la réponse
A('s132','mali')
A('s135','federation')
D('s137','d_mali','s137+0.2','22 septembre 1960 : « République du Mali »','Digithèque MJP',zoom_hl=1.1)
A('s138','reponse')
A('s141','qualites')
A('s142','devenir')
A('s145','cheztoi')
json.dump(dict(accent=[217,58,38],fond=[227,185,176],fond_image='assets/fond.png',volume_bruitages=.7,rendu=dict(sat=1.03,con=1.03,bri=1.0),vignette=30,grain=.015,fondu=.2,sons_sup='sons_sup.wav',baisse=[['s108:fin-0.2','s111'],['s85:fin','s86+0.2']],musique=dict(serie=3,plan=[[0,'enquete'],['s32','tension'],['s68','conclusion'],['s76','enquete'],['s104','tension'],['s127','enquete'],['s138','conclusion']]),scenes=S),open('scenes.json','w'),ensure_ascii=False,indent=1)
