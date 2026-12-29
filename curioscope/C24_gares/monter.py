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
PAP={'ambre':dict(bg=[240,190,85]),'bleu':dict(bg=[51,70,95],color=[255,255,255]),'blanc':{},'rouge':dict(bg=[226,69,47],color=[255,255,255])}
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
BL='bleu';RO='rouge'
GU='Guide Marchal, 1907';GA='J. Gapaillard, Pour la Science, 2011';BA='L. Baillaud, RHCF, 2006'
W=dict(largeur=1700,hauteur=790,dy=-60,dy_hl=-60)
# --- ouverture : une porte, deux heures, la preuve
A('s0','course')
D('s3+0.1','r_cinq','s4/w:cinq','« Cinq minutes » d’écart, noir sur blanc',GU,zoom_hl=1.12)
P('s5+0.1','gare_lazare',T('s5/w:exprès-0.1','FAIT EXPRÈS',(960,900),150,RO),z=(1.0,1.1))
A('s6','question')
A('s7','choix')
A('s11','promesse')
A('s13','trois')
D('s17','r_code','s17/w:monde-0.2','« Code du voyageur »',GU,zoom_hl=1.1)
D('s18+0.4','r_exacte','s19/w:marquent-0.1','« Marquent seuls l’heure exacte »',GU,zoom_hl=1.12)
P('s20','facade1',T('s20/w:façade','LA FAÇADE ?',(420,880),120),z=(1.0,1.35),c=((.5,.5),(.5,.55)))
D('s21-0.35','r_rens','s21/w:renseignement-0.3','« À titre de renseignement »',GU,zoom_hl=1.12)
D('s22','r_resp','s22/w:compagnie','Responsabilité : « ne saurait être engagée »',GU,zoom_hl=1.1)
A('s23','comptepas')
A('s24','coupe')
Fd('s27',dict(type='tableau',at='s27+0.05',kicker='',title='Combien d’heures dans une seule gare ?',hauteur=170,y=330,taille=62,premiere=.55,colonnes=['',''],lignes=[dict(at='s28',cells=['Avant 1891','3 heures']),dict(at='s29',cells=['Après la 1re loi','2 heures']),dict(at='s30',cells=['Après la 2e loi','1 heure'],fort=True)]))
# --- chaque ville a son midi
A('s31','midis')
P('s35','fiacre',T('s35/w:gêne-0.2','À CHEVAL : AUCUN SOUCI',(960,900),110),z=(1.0,1.12),c=((.5,.5),(.5,.6)))
A2('s36','lignes')
A('s38','brest')
A('s48','deux')
A('s50','loi91')
# --- la raison
Fd('s56',dict(type='tableau',at='s56+0.05',kicker='',title='Le retard du quai',hauteur=170,y=330,taille=62,premiere=.6,colonnes=['',''],lignes=[dict(at='s57',cells=['Les autres réseaux','5 min']),dict(at='s58',cells=['Le réseau du Nord','3 min']),dict(at='s59/w:tout',cells=['Tout le monde, en 1887','5 min'],fort=True)]),SR('Source : '+BA))
D('s60-0.35','d_vox','s60','1887 : la même date, chez d’autres auteurs','voxbaguette.com',zoom_hl=1.12)
A2('s61','jambes')
A('s63','reveil')
P('s69','valise',T('s69/w:marche-0.3','ÇA MARCHE ENCORE ?',(960,900),120),z=(1.0,1.1))
D('s70','d_cook','s70/w:prévenus-0.2','« 5 minutes slower » : 5 minutes de retard','Scientific American Reference Book',zoom_hl=1.12)
P('s71','monet',T('s71/w:avis','À MON AVIS : OUI',(960,900),130),z=(1.0,1.15),c=((.5,.5),(.55,.6)))
A('s72','accelere')
Fd('s73',lou('s73+0.05',x=480),globi('s73+0.1',x=1440),T('s73/w:lidée-0.2','QUI A EU L’IDÉE ?',(960,130),130),T('s74/w:aucun','AUCUN NOM TROUVÉ',(960,310),120,RO))
Fd('s75',dict(type='tableau',at='s75+0.05',kicker='',title='Pourquoi cinq minutes ?',hauteur=190,y=370,taille=64,premiere=.6,colonnes=['',''],lignes=[dict(at='s75+0.2',cells=['Pour toi : te faire courir','trouvé']),dict(at='s75/w:compagnie-0.2',cells=['Pour la compagnie','à minuit'],fort=True)]))
# --- l'heure de Rouen
A2('s77','rouen')
P('s80/w:Rouen+0.3','rouen',T('s81/w:lheure+0.1','« L’HEURE DE ROUEN »',(960,900),120,Y),z=(1.0,1.18),c=((.5,.5),(.42,.5)))
A2('s82','rouen')
# --- la loi au mot manquant
D('s84','r_titre','s85/w:Journal-0.1','« Journal officiel », mars 1911','fac-similé, '+GA,zoom_hl=1.04)
D('s86','r_loi','s87/w:lheure','La loi entière : une phrase','Journal officiel, fac-similé, '+GA,zoom_hl=1.05)
A('s88','trou')
A2('s95','meridien')
D('s98','r_titre','s98/w:fuseaux-0.3','« Fuseaux horaires » : le titre, lui, le dit','Journal officiel, fac-similé, '+GA,zoom_hl=1.05,sfr=62)
P('s99-0.1','greenwich',T('s99+0.1','GREENWICH : ABSENT',(960,900),130,RO),z=(1.0,1.1))
A2('s101-0.4','projets')
D('s101/w:ose-0.1','r_dev','s101/w:Grinitch-0.2','« Le méridien de Greenwich »',GA,zoom_hl=1.08)
A2('s102-0.1','projets')
D('s103+0.6','r_boud','s103/w:fâche-0.6','« Évite adroitement de mentionner Greenwich »',GA,zoom_hl=1.08)
P('s104','depute',T('s104/w:discuter-0.3','ADOPTÉ SANS DISCUTER',(960,900),120),z=(1.0,1.12))
A2('s105','projets')
D('s106','r_eiffel','s106/w:tour-0.2','La tour Eiffel débloque tout',GA,zoom_hl=1.08)
A('s107','ondes')
D('s110','d_lourdes','s110/w:Londres','« L’heure de Lourdes »','Retronews, le site de presse de la BnF',zoom_hl=1.12)
A('s111','lourdes')
A('s113','reste')
# --- la nuit
D('s118','d_matin','s118/w:mars','L’heure des gares, dans la presse','Le Matin, 11 mars 1911, recopié sur webastro.net',zoom_hl=1.12)
D('s119','d_histo','s119/w:horlogers','« 9 minutes et 21 secondes »','La Vie du Rail, historail.fr',zoom_hl=1.12)
D('s120','d_retro','s120/w:montre-0.2','« Des gens sortaient leurs montres »','Retronews, le site de presse de la BnF',zoom_hl=1.06)
A('s121','nuit')
D('s129','r_recl','s130/w:réclamations','« Prévenir d’éventuelles réclamations »',GA,zoom_hl=1.1)
A('s131','guichet')
A('s132:fin+0.1','nuit2')
Fd('s136',dict(type='tableau',at='s136+0.05',kicker='',title='Pourquoi les gares mentaient ?',hauteur=190,y=370,taille=62,premiere=.5,colonnes=['',''],lignes=[dict(at='s136/w:attrapes-0.2',cells=['Pour toi','attraper ton train']),dict(at='s137',cells=['Pour elles','pas de réclamation'],fort=True)]))
# --- aujourd'hui
A('s138','recommence')
D('s145','d_sncf','s145/w:deux','« 2 minutes avant le départ »','SNCF Connect, page lue le 29 décembre 2026',zoom_hl=1.12)
A2('s147','sept')
P('s150','reveil',T('s150/w:ment-0.1','IL MENT DE COMBIEN ?',(960,900),120,Y),z=(1.0,1.12))
A('s151','attend')
json.dump(dict(accent=[240,190,85],fond=[91,31,43],fond_image='assets/fond.png',volume_bruitages=.6,rendu=dict(sat=1.02,con=1.03,bri=1.0),vignette=45,grain=.015,fondu=.2,sons_sup='sons_sup.wav',baisse=[['s120:fin','s133+0.3']],musique=dict(serie=2,plan=[[0,'tension'],['s31','enquete'],['s56','enquete'],['s84','tension'],['s113','tension'],['s138','conclusion']]),scenes=S),open('scenes.json','w'),ensure_ascii=False,indent=1)
