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
PAP={'ambre':dict(bg=[255,213,74]),'blanc':{},'rouge':dict(bg=[180,57,43],color=[255,255,255])}
def T(at,text,pos=(960,900),size=110,color='blanc',**k):
    y=min(pos[1],860 if size>105 else 930); return dict(type='papier',at=at,text=text,pos=[pos[0],y],size=size,r=(len(text)%5-2)*.7 or -1,**PAP[color],**k)
def P(start,n,*els,z=(1.0,1.12),c=((.5,.5),(.5,.5)),**k):
    q=CR['p_'+n]; s=q['titre']+' · '+q['musee']
    return sc(start,'photo','p_'+n+'.jpg',[*els,SR(s)],zoom=list(z),centre=[list(x) for x in c],**k)
def lou(at,x=560,h=800,**k): return dict(type='perso',nom='lou',at=at,pos=[x,1090],hauteur=h,parle=True,**k)
def globi(at,x=1340,h=460,y=900,**k): return dict(type='perso',nom='globi',at=at,pos=[x,y],hauteur=h,phase=1.3,**k)
ban=lambda at,k,t:dict(type='bandeau',at=at,kicker=k,title=t)
O45='Instructions officielles, décembre 1945, brochure Vuibert, p. 45'
PG='J. Palsgrave, 1530, réimpression de 1852, p. 368'
AT='M. Avanzi et A. Thibault, revue Langages, 2019'
BL_='M. Avanzi, francaisdenosregions.com, 2024'
TL='Trésor de la langue française (cnrtl.fr), « octante »'
import sys;sys.path.insert(0,'../../fabrique')
from temps import resolve
_T=json.load(open('timings.json'));_P=json.load(open('anim/plan.json'))
def A2(start,n,*els,**k):   # animation prise en route : reste calée sur la voix
    return A(start,n,*els,debut=round(resolve(start,_T)-_P[n]['t0'],2),**k)
# --- ouverture : la page française de 1945
A('s0','ouv')
D('s4','i_sept','s4/w:septante',None,O45,zoom_hl=1.12)
A('s5','question')
A('s6','croyance')
D('s8','g_never','s8/w:linverse','Un Anglais, en 1530',PG,zoom_hl=1.05)
D('s9','g_never','s9+0.1','« le peuple n’emploie jamais septante »',PG,zoom_hl=1.12)
A('s10','pliee')
# --- le jeu du stylo
A('s12','dictee')
D('s22','e_6018','s22/w:écrire','« 6018 »','P. Barrouillet et al., 2004',zoom_hl=1.12,sfr=110)
A('s23','faute')
D('s27','e_6018','s27/w:petits','Moins d’erreurs chez les petits Belges','P. Barrouillet et al., 2004',zoom_hl=1.08)
D('s28','i_sept',None,None,O45)
D('s30','i_dixun','s31/w:Dixun','« dix-un, au lieu de onze »',O45,zoom_hl=1.1)
A('s33','robot')
D('s35','i_theo','s36/w:noms','Juste après, dans la même page',O45,zoom_hl=1.12)
D('s37','i_courant','s37/w:notre','« notre français courant »',O45,zoom_hl=1.12)
A('s38','velo')
P('s39','classe',T('s39/w:maîtres','COMBIEN DE MAÎTRES ?',(960,900),120,Y),z=(1.0,1.12),c=((.5,.5),(.38,.4)))
A2('s40','velo')
# --- le pari
A('s41','pari')
D('s49','a_zero','s49/w:cent','Octante : aucun de ces 165 Belges',AT,zoom_hl=1.12)
A('s50','carte80')
A('s52','dizaines',analyse=True)
A('s54','batons')
A('s56','liste',analyse=True)
P('s60','porche',T('s60/w:QuinzeVingts','LES QUINZE-VINGTS',(960,935),120,Y),z=(1.0,1.18),c=((.5,.5),(.5,.2)))
P('s61','q1567',z=(1.0,1.1))
A('s61/w:quinze-0.9','points')
A('s64','gaulois')
D('s65','a_tort','s65/w:tort','« souvent attribué, à tort »',AT,zoom_hl=1.12)
A2('s66','gaulois')
A('s67','pliee',T('s67/w:retournons','PAS ENCORE !',(960,935),130,Y),debut=8.3)
D('s68','g_never','s70','1. Le peuple ne dit jamais septante',PG,zoom_hl=1.1)
D('s71','g_lerned','s71/w:savants','2. Les savants s’en servent',PG,zoom_hl=1.12)
A('s72','latin')
A('s73','livres',analyse=True)
P('s77','vaugelas',T('s77/w:Vaugelas','1647',(330,260),170,Y),z=(1.0,1.03))
D('s77/w:appuie','v_dire','s77/w:faut','« Hors de là, il faut toujours dire soixante-dix »','Vaugelas, Remarques sur la langue françoise, 1647, p. 420',largeur=1500,zoom_hl=1.08,sfr=62,dy=-20,dy_hl=20)
P('s78','condorcet',T('s79/w:Condorcet-0.3','CONDORCET',(1480,935),120,Y),z=(1.0,1.14),c=((.5,.5),(.5,.3)))
A('s79/w:invente','duante')
A('s85','ticket')
P('s87','salon',T('s87/w:savants','UN MOT DE SAVANTS ?',(960,935),120,Y),z=(1.0,1.18),c=((.5,.5),(.5,.35)))
P('s88','garlaban',T('s88/w:Marcel','CHEZ MARCEL PAGNOL',(960,935),120,Y),z=(1.0,1.2),c=((.5,.5),(.5,.3)))
D('s89','w_pagnol','s89/w:plus','Pagnol, Le Château de ma mère','Wiktionnaire, « septante »',zoom_hl=1.12)
# --- la carte
A('s91','depliee')
P('s95','sons',T('s96','ILLISIBLE ? ON L’ALLUME',(960,935),110,Y),z=(1.0,1.2),c=((.5,.5),(.5,.3)))
A('s96+1.6','carte',analyse=True,debut=1.6)
A('s105','deux')
D('s109','a_heredi','s109/w:hérité','En Provence, un mot « héréditaire »',AT,zoom_hl=1.12)
A('s110','frontiere')
A('s113','recul')
A('s114','enfants')
D('s122','a_educ','s122/w:systèmes','La réponse de Mathieu Avanzi',AT,zoom_hl=1.12)
A('s123','clotures')
# --- l'indice de 1979
D('s124','w_tlfi',None,None,TL)
A('s125','annee')
D('s127','w_tlfi','s127/w:instantanément','« on savait instantanément »',TL,zoom_hl=1.12)
A('s128','colonnes')
D('s131','w_tlfi2','s131+0.2','La Croix, 17-18 novembre 1979',TL,zoom_hl=1.08)
A('s132','afrique')
D('s133/w:Constitution','s_75','s133/w:soixantequinze','Constitution du Sénégal, article 28','version de 2018 (OMS)',zoom_hl=1.12)
P('s134','kigali',T('s134/w:Rwanda','AU RWANDA',(960,935),130,Y),z=(1.0,1.12))
D('s134/w:Belgique','w_rwanda','s134/w:septante',None,'Base de données lexicographiques panfrancophone (bdlp.org)',zoom_hl=1.05)
# --- la réponse
A('s135','conclusion',impact=True)
D('s137','i_sept','s138','La page du début',O45,zoom_hl=1.12)
A('s139','rentree')
D('s140','w_julien','s141/w:SaintJulien','56 % à Saint-Julien',BL_+' (enquête Internet)',zoom_hl=1.12)
D('s142','a_age','s142/w:âgé','« plus le participant est âgé… »',AT+' (enquête en France)',zoom_hl=1.12)
A('s143','nombre')
P('s146','pupitres',T('s146/w:maître','TON PREMIER MAÎTRE…',(960,935),110,Y),z=(1.0,1.15),c=((.5,.5),(.3,.6)))
A('s147','fin')
json.dump(dict(accent=[255,213,74],fond=[34,38,44],fond_image='assets/fond.png',volume_bruitages=.75,rendu=dict(sat=1.02,con=1.03,bri=1.0),vignette=50,grain=.012,fondu=.2,musique=dict(serie=2,plan=[[0,'enquete'],['s12','tension'],['s28','enquete'],['s41','tension'],['s54','enquete'],['s77','tension'],['s88','enquete'],['s97','tension'],['s113','enquete'],['s135','conclusion']]),scenes=S),open('scenes.json','w'),ensure_ascii=False,indent=1)
