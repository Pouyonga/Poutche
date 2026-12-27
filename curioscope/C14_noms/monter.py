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
    if fr: els.append(dict(type='cartouche',at=ent or start,text=fr,pos=[960,k.pop('yfr',935)],size=k.pop('sfr',50)))
    els.append(SR('Source : '+source))
    k={'largeur':1640,'hauteur':760,'dy':-85,'dy_hl':-85,**k}
    if k.get('zoom_hl'): k['zoom_hl']=min(k['zoom_hl'],k.pop('zmax',1.15))
    if ent: k['entourer']=ent
    if k['largeur']*k.get('zoom_hl',1)<=1900: k['fixe_x']=True   # la page reste centrée : aucune ligne coupée
    return sc(start,'doc',src+'.png',els,**k)
def T(at,text,pos=(960,900),size=110,color='blanc',**k): return dict(type='texte',at=at,text=text,pos=list(pos),size=size,color=color,weight='black',**k)
C=lambda at,t:dict(type='cartouche',at=at,text=t,pos=[960,880],size=96)
def P(start,n,*els,z=(1.0,1.12),c=((.5,.5),(.5,.5)),**k):
    q=CR['p_'+n]; s=q['titre']+' · '+q['musee']
    return sc(start,'photo','p_'+n+'.jpg',[*els,SR(s)],zoom=list(z),centre=[list(x) for x in c],**k)
def lou(at,x=560,h=800,**k): return dict(type='perso',nom='lou',at=at,pos=[x,1090],hauteur=h,parle=True,**k)
def globi(at,x=1340,h=460,y=900,**k): return dict(type='perso',nom='globi',at=at,pos=[x,y],hauteur=h,phase=1.3,**k)
ban=lambda at,k,t:dict(type='bandeau',at=at,kicker=k,title=t)
BT='Bakary Traoré, « Espaces commerciaux… », Science et technique, 2011'
CK='Chérif Keïta, « Stories untold », Africa Is a Country, 17 juin 2024'
SM='Source : Étienne Smith, 2006 (enquête à Dakar, Diourbel, Bignona et Ziguinchor)'
LO='Sénégal, loi n° 74-57 du 28 novembre 1974'; IN='Insee, fichier des noms de famille'
import sys;sys.path.insert(0,'../../fabrique')
from temps import resolve
_T=json.load(open('timings.json'));_P=json.load(open('anim/plan.json'))
def A2(start,n,*els,**k):   # animation prise en route : reste calée sur la voix
    return A(start,n,*els,debut=round(resolve(start,_T)-_P[n]['t0'],2),**k)
# --- ouverture
A('s0','ouverture')
A('s5','mali')
A('s7','titre',impact=True)
A('s8','arbre')
D('s10/w:historien-0.2','e_titre','s10/w:Traoré','Un historien : Bakary Traoré',BT,zoom_hl=1.1)
A('s11-0.5','invites')
A('s12','lien')
A('s15','jeu')
A('s25','paire')
A('s27','pays')
A('s30','seize')
D('s36','d_insee',None,'Les naissances en France',IN+' (1891-2000)')
Fd('s38-0.3',dict(type='courbe',at='s38-0.2',duree=5.5,kicker='Naissances en France',title='TRAORÉ',unit='',decimals=0,points=[dict(label=l,value=v) for l,v in (('1951-60',35),('1961-70',142),('1971-80',864),('1981-90',2873),('1991-2000',2752))]),SR('Source : '+IN+', métropole et outre-mer'))
# --- le voyageur
A('s40','voyageur',impact=True)
P('s44','marche',C('s45','« TON NOM ? »'),z=(1.0,1.12),assombrir=.15)
A('s47','portes')
D('s52','e_dembele','s52+0.2','« conduit chez des Dembélé »',BT,zoom_hl=1.12)
D('s53','e_passeport','s53+0.3','« Ces noms sont plus que des passeports »',BT,zoom_hl=1.12)
P('s54','dupont',C('s55','L’HÔTEL, C’EST PAR LÀ'),z=(1.0,1.2))
A('s56','accueil')
P('s58','niger',C('s58/w:vend','IL VEND !'),z=(1.0,1.2))
A('s59','route')
D('s61','e_jamu','s63-0.3','« ceux-ci adoptaient le jamu… »',BT,zoom_hl=1.12)
A('s65','valent')
A('s66','reste')
A('s68','quatre')
D('s70','e_titre','s70/w:étude','La seule étude claire que j’ai trouvée',BT,zoom_hl=1.1)
A('s71','dixla')
A('s73','blanc1')
D('s74','e_gai','s74+0.5','« des esclaves adoptaient le nom de leur maître » (traduit)','Paolo Gaibazzi, Revue européenne des migrations internationales, 2013 (Haute-Gambie)',zoom_hl=1.12,sfr=44)
A('s75','blanc2')
# --- saluer, plaisanter
Fd('s77',lou('s77+0.05'),globi('s77+0.15'),T('s77+0.1','COMMENT ON SE SALUE ?',(960,130),110,Y))
D('s78','d_sant','s79','« sant » : le nom, et remercier','université de Boston, cours de wolof',zoom_hl=1.12)
D('s80','d_salut','s80+0.3','Répéter le nom : plus de respect','Five College Center, salutations au Sénégal',zoom_hl=1.12)
A('s81','echo',lou('s81+0.05',x=560,h=620),globi('s81+0.1',x=1360,h=420,y=1010))
A('s84','fou')
D('s86/w:traiter','d_360','s86/w:traiter+0.2','« un Ndiaye peut traiter un Diop de fou »','Le360 Afrique',zoom_hl=1.12)
A('s87','cousins')
D('s89','d_unesco','s91-0.6','Inscrite le 2 décembre 2026','Burkina24, 2 décembre 2026',zoom_hl=1.12)
Fd('s91',dict(type='tableau',at='s91+0.05',kicker='Patrimoine de l’UNESCO',title='La parenté à plaisanterie',hauteur=170,y=440,taille=62,premiere=.5,colonnes=['Pays','Dans le dossier'],lignes=[dict(at='s91+0.1',cells=['Niger','depuis 2014']),dict(at='s91/w:Mali',cells=['Mali, Burkina Faso','depuis 2026']),dict(at='s92+0.1',cells=['Sénégal','non, mais on y plaisante'],fort=True)]),SR('Source : UNESCO, décision 21.COM 7.B.56'))
A('s93','couple2')
# --- l'équivalent
A('s96','equiv')
D('s100','e_guerre','s102/w:vieille','« vieilles aristocraties guerrières du Mali »',BT,zoom_hl=1.12)
A('s103','rang')
D('s105','e_wolof','s107-0.2','« ce seraient les Diouf ou les Diop »',BT,zoom_hl=1.12)
A('s108','coin')
A('s109','retourne',impact=True)
D('s117','d_keita','s118','Traoré → Diop, Diarra → Ndiaye',CK,zoom_hl=1.12)
A('s120','dixonze')
A('s122','rail')
P('s124','senegal',C('s124/w:Sissoko-0.2','SISSOKO'),z=(1.0,1.15))
D('s124/w:pour-0.1','d_sissoko','s124/w:clan-0.8','Bagayoko et Sissoko : le même clan',CK,zoom_hl=1.12)
A2('s125-0.1','rail')
A('s130','frontiere')
A('s132','tableau')
Fd('s138',lou('s138+0.05'),globi('s138+0.15'),T('s138+0.1','C’EST NORMAL',(960,130),110,Y),SR(SM))
Fd('s140',T('s140+0.05','« AFFAIRE DE VIEUX »',(960,300),130),globi('s140',x=640,h=460,y=960),lou('s141',x=1280,h=620),SR(SM))

A('s142','varie')
# --- les papiers
A('s143','colle')
D('s145','d_carte','s145/w:cartes','« l’identité est devenue fixe » (traduit)',CK,zoom_hl=1.12)
D('s146','e_loi','s146/w:loi','Loi sénégalaise de 1974',LO,zoom_hl=1.1)
A('s146/w:lorthographe','apostrophe')
D('s147','e_lettre','s147+0.4','Une loi sur « la transcription des noms propres »','Sénégal, lettre du président Senghor, 1974',zoom_hl=1.12)
D('s148-0.2','e_bouches','s148+0.4','« peu d’aptitude qu’ont les bouches françaises »',LO+', exposé des motifs',zoom_hl=1.12)
Fd('s150',dict(type='barres',at='s150+0.1',kicker='Naissances en France, 1991-2000',title='N’DIAYE OU NDIAYE ?',items=[dict(at='s150+0.4',value=756,label='N’Diaye',unit='',decimals=0,color='ambre'),dict(at='s151/w:sans-0.3',value=676,label='Ndiaye',unit='',decimals=0)]),SR('Source : '+IN+' (et 78 « N Diaye » avec une espace)'))
# --- la réponse
A('s152','clan',impact=True)
Fd('s154',globi('s154+0.02',x=1580,h=430,y=820),dict(type='etapes',at='s154',y=380,items=[dict(text='Ton père te le donne',at='s154+0.05',n='1'),dict(text='Un invité a pu le laisser',at='s155',n='2'),dict(text='Ailleurs, on pouvait le traduire',at='s156',n='3')]))
A('s157','dixla2')
A('s159','couronne')
A('s165','fin')
Fd('s170',lou('s170+0.02'),globi('s170+0.1'),T('s170+0.2','AVEC QUEL NOM PLAISANTES-TU ?',(960,130),100,Y),T('s172','Écris-le-moi !',(1290,985),76))
json.dump(dict(accent=[255,122,92],fond=[35,43,107],rendu=dict(sat=1.03,con=1.02,bri=1.0),vignette=60,grain=.015,fondu=.2,musique=dict(serie=3,plan=[[0,'tension'],['s15','enquete'],['s40','tension'],['s58','enquete'],['s73','tension'],['s77','enquete'],['s96','enquete'],['s109','tension'],['s122','enquete'],['s143','tension'],['s152','conclusion']]),scenes=S),open('scenes.json','w'),ensure_ascii=False,indent=1)
