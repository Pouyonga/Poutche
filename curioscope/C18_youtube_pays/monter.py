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
PAP={'ambre':dict(bg=[255,201,79],color=[43,20,48]),'blanc':dict(bg=[251,241,220],color=[43,20,48]),'rouge':dict(bg=[232,96,76],color=[255,243,228]),'menthe':dict(bg=[168,220,192],color=[23,61,43])}
def T(at,text,pos=(960,900),size=110,color='blanc',**k):
    y=min(pos[1],860 if size>105 else 930); return dict(type='papier',at=at,text=text,pos=[pos[0],y],size=size,r=(len(text)%5-2)*.7 or -1,**PAP[color],**k)
def P(start,n,*els,z=(1.0,1.12),c=((.5,.5),(.5,.5)),**k):
    q=CR['ph_'+n]; s=q['titre']+' · '+q['musee']
    return sc(start,'photo','ph_'+n+'.jpg',[*els,SR(s)],zoom=list(z),centre=[list(x) for x in c],**k)
def lou(at,x=560,h=800,**k): return dict(type='perso',nom='lou',at=at,pos=[x,1090],hauteur=h,parle=True,**k)
def globi(at,x=1340,h=460,y=900,**k): return dict(type='perso',nom='globi',at=at,pos=[x,y],hauteur=h,phase=1.3,**k)
ban=lambda at,k,t:dict(type='bandeau',at=at,kicker=k,title=t)
YL='Aide YouTube, liste des pays du Programme Partenaire';YA='Aide YouTube, liste des annonceurs';RT='RTBF, 17 juin 2026';SP='SenePlus, 6 octobre 2026, d’après Le Monde'
AD='Google AdSense, moyens de paiement par pays';BE='Bailiwick Express (Jersey), 12 mars 2026';AF='Google Africa Blog, août 2013';N='rouge';O='menthe'
import sys;sys.path.insert(0,'../../fabrique')
from temps import resolve
_T=json.load(open('timings.json'));_P=json.load(open('anim/plan.json'))
def A2(start,n,*els,**k):   # animation prise en route : reste calée sur la voix
    return A(start,n,*els,debut=round(resolve(start,_T)-_P[n]['t0'],2),**k)
# --- ouverture
A('s0','ouv')
A('s6','allume')
P('s7','monaco',T('s7/w:riches','LES PAYS RICHES ?',(960,900),140,Y),z=(1.0,1.14))
Fd('s8',dict(type='barres',at='s8+0.1',kicker='Richesse par habitant, 2025',title='Monaco, tout en haut',items=[dict(at='s8+0.3',value=312317,label='Monaco',unit=' $',decimals=0,color=[255,201,79]),dict(at='s8+0.9',value=147360,label='Luxembourg',unit=' $',decimals=0),dict(at='s8+1.5',value=114829,label='Suisse',unit=' $',decimals=0)]),SR('Source : Banque mondiale, PIB par habitant'))
D('s9','l_zimbabwe','s9/w:Zimbabwe',None,YL,zoom_hl=1.08)
S[-1]['elements'].append(T('s9/w:dans','ZIMBABWE : OUI',(1400,520),110,O))
Fd('s10',lou('s10+0.05',x=520),T('s10/w:nexplique','AUCUNE RAISON OFFICIELLE',(1230,420),92,Y))
D('s11','p_rtbf','s12/w:pas','« pas souhaité faire de commentaire »',RT,zoom_hl=1.1)
A('s13','motif')
# --- le jeu
Fd('s16',lou('s16+0.05',x=420),globi('s16+0.1',x=1500),T('s16/w:jeu','UN JEU',(960,300),190,Y),T('s18','POINTE DU DOIGT',(960,560),100))
A('s19','jeu1')
P('s21','accra',T('s21/w:Accra','ACCRA : OUI',(960,900),150,O),z=(1.0,1.12))
P('s22','abidjan',T('s22/w:non-0.1','ABIDJAN : NON',(960,900),150,N),z=(1.12,1.0))
A('s23','jeu2')
A('s26','jeu3')
P('s29','vaduz',T('s29/w:hasard','TU SAVAIS ?',(960,900),150,Y),z=(1.0,1.15),c=((.5,.5),(.6,.5)))
P('s30','diego',T('s31/w:Diego','DIEGO GARCIA',(960,900),150),z=(1.0,1.3),c=((.5,.5),(.6,.6)))
D('s32','d_biot','s33+0.2','2 000 personnes, une base militaire','biot.gov.io (site du Territoire britannique)',zoom_hl=1.1)
S[-1]['elements'].append(T('s33+2.0','Souveraineté revendiquée par Maurice',(960,800),54))
A('s34','diego')
P('s37','diego',T('s37/w:cuisine','CUISINE DE BASE',(960,900),150,Y),z=(1.6,1.9),c=((.6,.7),(.62,.65)))
P('s38','monaco2',T('s38/w:non-0.1','MONACO : NON',(960,900),160,N),z=(1.0,1.1))
# --- le programme
Fd('s39',globi('s39+0.1',x=1590,h=400,y=1010),dict(type='etapes',at='s39',y=400,items=[dict(text='Le Programme Partenaire : une part de la pub',at='s39/w:Programme',n='1'),dict(text='Des abonnés et du temps de visionnage',at='s40/w:abonnés',n='2')]))
D('s41','d_seuil','s41/w:huit','8 000 heures au lieu de 4 000','Aide YouTube, seuils du Programme Partenaire',zoom_hl=1.12)
P('s42','kigali',T('s42/w:travail','À FORCE DE TRAVAIL',(960,900),120,O),z=(1.0,1.12))
D('s43','d_resid','s43/w:habiter','Il faut résider dans un pays de la liste','Aide YouTube, conditions d’inscription',zoom_hl=1.12)
P('s44','monaco3',T('s44/w:jour','JOUR ET NUIT ?',(960,300),130,Y),T('s44/w:rien-0.3','ÇA NE CHANGE RIEN',(960,900),130,N),z=(1.0,1.12))
# --- extinction
A('s45','ext1');A('s52','ext2');A('s60','ext3',impact=False)
D('s66','d_russie','s67/w:suspendues','Russie : suspendu depuis mars 2022',YL,zoom_hl=1.12)
A('s69','cote')
Fd('s71',lou('s71+0.05',x=420),globi('s71+0.1',x=1500),T('s71/w:décide','QUI DÉCIDE ?',(960,330),150,Y),T('s72/w:richesse','LA RICHESSE',(960,560),110),T('s72/w:tomber','NON',(960,760),150,N))
A('s73','taille')
Fd('s78',globi('s78+0.05',x=1450,h=560,y=1000),T('s78/w:banque','LA BANQUE ?',(700,480),170,Y))
D('s80','pay_haut',None,None,AD)
S[-1]['elements'].append(T('s80/w:pays','PAYS PAR PAYS',(960,925),90,Y))
D('s81','pay_ligne','s82+0.1','Monaco a sa ligne',AD,zoom_hl=1.06)
D('s83','pay_yt','s83/w:chèque','YouTube : chèque oui, transfert électronique oui',AD,zoom_hl=1.12)
Fd('s85',dict(type='tableau',at='s85+0.05',kicker='Absents de la liste, et pourtant…',title='Un moyen de paiement YouTube est prévu',hauteur=125,y=400,taille=52,premiere=.4,colonnes=['','Dans la liste ?','Paiement prévu ?'],lignes=[dict(at='s85/w:Côte',cells=['Côte d’Ivoire','non','oui']),dict(at='s85/w:Cameroun',cells=['Cameroun','non','oui']),dict(at='s85/w:Togo',cells=['Togo','non','oui']),dict(at='s85/w:Bénin',cells=['Bénin','non','oui'])]),SR('Source : '+AD))
Fd('s88',lou('s88+0.05',x=1440),T('s88/w:seule','LA BANQUE N’EXPLIQUE PAS TOUT',(660,430),80,N))
# --- les gens
P('s89','abidjan2',T('s89/w:filme','ON FILME QUAND MÊME',(960,900),120,Y),z=(1.0,1.12))
D('s90','p_himra','s90/w:deux','Himra, rappeur ivoirien','BeNews, 16 septembre 2026',zoom_hl=1.12)
D('s91','p_pulse','s91/w:djai','16 septembre 2026','Pulse Côte d’Ivoire, 17 septembre 2026',zoom_hl=1.1)
Fd('s92',globi('s92+0.05',x=1450,h=560,y=1000),T('s92/w:djai','DJAI = ARGENT',(700,480),150,Y))
P('s93','kigali',T('s93/w:Solange','SOLANGE NISHIMWE, CRÉATRICE',(960,900),92,Y),z=(1.25,1.1),c=((.6,.4),(.5,.5)))
D('s94','p_rwanda','s94/w:longtemps','Janvier 2026, au Rwanda','allAfrica, 15 janvier 2026',zoom_hl=1.12)
Fd('s95',lou('s95+0.05',x=1440,h=930),T('s95/w:zéro-0.1','PAS DANS LA LISTE',(640,330),105),T('s95/w:zéro+0.4','MAIS PAS ZÉRO CENTIME',(640,540),105,Y),T('s96/w:label-0.2','CERTAINS PASSENT PAR UN LABEL',(640,780),70))
D('s97','p_marteau','s97/w:Coup','Coup du marteau, décembre 2023',SP,zoom_hl=1.1)
A2('s97/w:cent-0.15','trous')
D('s99','p_mille','s99/w:rapporté','Moins de 1 000 euros pour ces vues-là',SP,zoom_hl=1.12)
P('s100','abidjan2',T('s100/w:vaut','CE N’EST PAS LE PUBLIC',(960,900),120,N),z=(1.3,1.15),c=((.4,.5),(.5,.5)))
D('s101','p_ecoutes','s101/w:pub','L’argent est venu d’ailleurs',SP,zoom_hl=1.12)
Fd('s102',lou('s102+0.05',x=420),globi('s102+0.1',x=1500),T('s102/w:regarde','OÙ ON TE REGARDE',(960,330),105,Y),T('s102/w:filmes-0.3','OÙ TU FILMES',(960,560),105))
# --- s'allumer
A('s103','rallume')
D('s105','d_afrique','s105/w:programme','Août 2013',AF,zoom_hl=1.12)
A2('s105/w:Ghana-0.25','rallume')
D('s106','d_domaines','s106/w:lancé','D’abord un site local, puis la monétisation',AF,zoom_hl=1.12)
A('s107','rallume2')
D('s107/w:même','d_tanz','s107/w:annonce','Le site et la monétisation, ensemble','Google, 2015 (blog.google)',zoom_hl=1.12)
P('s108','abidjan',T('s108/w:Côte','LA PROCHAINE ?',(960,900),140,Y),z=(1.0,1.18),c=((.5,.5),(.55,.3)))
D('s109','p_sika','s109/w:monétisation','La ministre ivoirienne de la Culture','Sika Finance, 11 décembre 2026',zoom_hl=1.1)
Fd('s110',lou('s110+0.05',x=480),T('s110/w:éteint-0.2','ENCORE ÉTEINT',(1230,400),120,N),T('s110/w:éteint+0.2','27 décembre 2026',(1230,560),70))
Fd('s111',globi('s111+0.1',x=1500,h=520,y=1010),T('s111/w:site-0.1','UN SITE YOUTUBE LOCAL',(720,330),100),T('s111/w:monétisation-0.1','+ LA MONÉTISATION',(720,560),120,Y))
Fd('s112',globi('s112+0.05',x=1450,h=560,y=1000),T('s112/w:liste','QUI D’AUTRE A UNE LISTE ?',(720,330),92),T('s113/w:deuxième','UNE DEUXIÈME LISTE !',(720,560),110,Y))
D('s114','d_marches_titre',None,None,YA)
D('s115','d_marches','s115/w:pays','Pour ceux qui achètent de la pub',YA,zoom_hl=1.1)
A('s116','sup')
D('s123','d_marches','s123/w:lancé','« un site monétisé »',YA,zoom_hl=1.18)
Fd('s124',dict(type='tableau',at='s124+0.05',kicker='Ce qui colle, ce qui ne colle pas',title='Qui est dans la liste ?',hauteur=185,y=450,taille=56,premiere=.4,colonnes=['Piste','Ce que dit la carte'],lignes=[dict(at='s125/w:richesse-0.4',cells=['La richesse','Monaco : non']),dict(at='s125/w:taille-0.2',cells=['La taille','Norfolk : oui, Éthiopie : non']),dict(at='s124+0.4',cells=['Un pays proposé aux annonceurs','191 sur 193'],fort=True)]))
Fd('s126',lou('s126+0.05',x=480,h=1120),T('s126/w:prouver','PAS UNE PREUVE',(1230,380),120,N),T('s127/w:soupçonneux','MAIS LOUCHE',(1230,600),130,Y))
P('s128','nuuk',T('s128/w:Groenland','ET LE GROENLAND ?',(960,900),140,Y),z=(1.0,1.15))
A('s129','cherche')
A('s133','vingt');A('s139','fils');A('s143','fete')
Fd('s147',lou('s147+0.05',x=1440),T('s147/w:lecture','MA LECTURE',(640,380),140,Y),T('s148/w:règle','PAS UNE RÈGLE DE YOUTUBE',(640,600),82,N))
A('s149','jersey')
P('s153','jersey',T('s153/w:journal','UN CRÉATEUR DE JERSEY',(960,900),110,Y),z=(1.0,1.12))
D('s153/w:YouTube-0.2','p_jersey','s153/w:veut','Selon lui, YouTube ne veut pas les payer',BE,zoom_hl=1.12,sfr=60)
D('s154','p_jersey2','s154/w:passent','Les pubs passent quand même',BE,zoom_hl=1.12)
# --- fin
A('s155','synth')
P('s159','nuuk2',T('s159/w:dire-0.3','PAS DE COMMENTAIRE',(960,300),130,N),z=(1.0,1.1))
A('s160','fin')
A('s163','voisin',T('s163/w:ton','ET TON PAYS ?',(330,900),92,Y))
json.dump(dict(accent=[255,201,79],fond=[58,28,62],fond_image='assets/fond.png',volume_bruitages=.7,rendu=dict(sat=1.0,con=1.02,bri=1.0),vignette=40,grain=.012,fondu=.18,musique=dict(serie=3,plan=[[0,'enquete'],['s16','tension'],['s39','enquete'],['s63','conclusion'],['s71','tension'],['s89','conclusion'],['s103','enquete'],['s116','tension'],['s128','enquete'],['s143','conclusion'],['s149','tension'],['s155','conclusion']]),scenes=S),open('scenes.json','w'),ensure_ascii=False,indent=1)
