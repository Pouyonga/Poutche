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
PAP={'ambre':dict(bg=[246,198,55]),'blanc':{},'rouge':dict(bg=[225,75,50],color=[255,255,255])}
def T(at,text,pos=(960,900),size=110,color='blanc',**k):
    y=min(pos[1],860 if size>105 else 930); return dict(type='papier',at=at,text=text,pos=[pos[0],y],size=size,r=(len(text)%5-2)*.7 or -1,**PAP[color],**k)
def P(start,n,*els,z=(1.0,1.12),c=((.5,.5),(.5,.5)),**k):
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
CB='M. Coumert, Mémoires de la SHAB, 2013 (shabretagne.com)'
LL='texte latin, thelatinlibrary.com';AR='archontology.org, titre royal de 1604';HA='Ptolémée, « Almageste », traduction Halma, 1813'
# --- ouverture : la preuve avant 8 secondes, la question avant 13
A('s0','ouverture')
D('s1','w_bede','s1+0.7','« … venus d’Armorique »','Bède, « Histoire ecclésiastique », I, 1 (trad. anglaise, Project Gutenberg)',zoom_hl=1.12)
P('s1/w:venaient','sat',T('s1/w:venaient','VENUS D’EN FACE',(960,900),120,Y),z=(1.0,1.12),c=((.5,.5),(.45,.55)))
A('s2','titre')
A('s3','york')
D('s6','h_petite','s6/w:petite','Vers l’an 150, en Égypte',HA,zoom_hl=1.08)
A('s7','pasnotre')
A('s8','duel')
Fd('s11',lou('s11+0.03',x=430),globi('s11+0.1',x=1500),T('s11/w:trouver','À TOI !',(960,430),210,Y))
# --- le jeu
A('s12','jeu')
A('s16','armorique')
D('s18','w_cesar','s18/w:longue','« appelées armoricaines »','César, « Guerre des Gaules », VII, 75 ('+LL+')',zoom_hl=1.1)
A2('s19','armorique')
A('s20','britannia')
A('s22','refus')
D('s24','h_petite','s24/w:Ptolémée','Ptolémée, au IIe siècle',HA,zoom_hl=1.1)
A('s25','regle',graphique=True)
A('s28','irlande')
P('s29','titre',T('s29/w:Ivernia','IVERNIA = IRLANDE',(960,1000),92,Y),z=(1.0,1.2),c=((.5,.5),(.45,.53)))
P('s30','irl1750',lou('s30+0.05',x=1560,h=760),z=(1.0,1.12))
# --- grande et petite
A('s31','lanotre')
D('s33','g_sach','s33/w:Sachez','Gautier d’Arras, XIIe siècle','« Ille et Galeron », édition Foerster',zoom_hl=1.06,sfr=60)
A('s34','poete')
A('s37','taille')
P('s39','congo',T('s39/w:deux','DEUX CONGO',(960,930),130,Y),z=(1.0,1.18),c=((.5,.5),(.35,.55)))
A('s40','congo')
P('s42','piece',T('s42/w:titre','« MA. BRI. » = GRANDE-BRETAGNE',(1130,110),84,Y),z=(1.0,1.55),c=((.5,.5),(.36,.62)))
A('s43','jacques')
D('s44/w:proclame','w_1604','s44/w:GrandeBretagne','« Roi de Grande-Bretagne »',AR,zoom_hl=1.12)
D('s45','w_1604b','s45/w:France','…« de France et d’Irlande »',AR,zoom_hl=1.12)
D('s47','g_deux','s47/w:livres','Déjà quatre siècles plus tôt','« Ille et Galeron », édition Foerster',zoom_hl=1.06)
P('s48','sat',T('s48/w:commencé','ALORS, QUI ?',(960,540),170,Y),z=(1.3,1.1),c=((.45,.6),(.5,.5)))
# --- l'oreille
A('s49','disque')
A('s54','deuxhymnes')
A('s57','deuxhymnes2',SR('Air : James James ; paroles bretonnes : Taldir (sources en description)'))
A('s59','sansfleche',dict(type='tableau',at='s59+0.05',kicker='L’air est né au pays de Galles. Et le nom ?',title='Deux textes, deux sens',hauteur=190,y=450,taille=58,premiere=.42,colonnes=['Le texte','Le voyage'],lignes=[dict(at='s60/w:deux',cells=['Le moine, vers 731','de la France vers l’île']),dict(at='s60/w:sens',cells=['L’autre texte','de l’île vers la France'],fort=True)]),debut=0,assombrir=.6)
Fd('s61',globi('s61+0.03',x=520,h=640,y=960),lou('s61+0.1',x=1480,h=900),T('s61/w:indice','UN INDICE ?',(960,190),170,Y))
P('s62','trois',T('s63+0.1','LIS-LES !',(960,1000),100,Y),z=(1.0,1.06))
A('s64','jumeaux')
D('s67','l_remarq','s67/w:remarquable','Joseph Loth, linguiste','J. Loth, 1890, cité par J.-Y. Plourin, SHAB, 2017',zoom_hl=1.1)
A2('s68','jumeaux')
A('s69','sansfleche')
# --- les deux textes
A('s72','duel',debut=5.9)
D('s73','c_bede','s73+0.2','Le moine : Bède, en 731',CB,zoom_hl=1.06)
D('s74','w_bedelat','s74/w:ut','« ut fertur »','Bède, I, 1 ('+LL+')',zoom_hl=1.12)
D('s75','c_bede','s75+0.1',None,CB,zoom_hl=1.12)
S[-1]['elements'].append(T('s75/w:quon-0.2','« À CE QU’ON RAPPORTE »',(960,925),96,Y))
D('s77','y_hay','s77/w:Étienne','Pasquier : l’île tient son nom de nos Bretons','D. Hay, 1956 (Society of Antiquaries of Scotland), citant É. Pasquier',zoom_hl=1.12,sfr=58)
D('s78','c_an2','s79','L’autre texte : les Annales',CB,zoom_hl=1.06)
D('s79/w:grande','c_annales','s79/w:habitants','« traversa la mer »',CB,zoom_hl=1.06)
A('s80','frise',SR('Annales : version remaniée, début du IXe siècle'),graphique=True)
D('s82','w_cesar','s82/w:César','Jules César, vers 50 avant J.-C.','César, « Guerre des Gaules », VII, 75 ('+LL+')',zoom_hl=1.1,sfr=62)
A('s83','cesar')
D('s86','w_liste','s86','CHERCHE « BRITANNI »','César, « Guerre des Gaules », VII, 75 ('+LL+')',zoom_hl=1.1)
A('s88','surlile')
A('s89','bourges')
D('s90/w:moins','w_jord','s90/w:historien','« douze mille », d’après Jordanès','Jordanès, « Histoire des Goths » ('+LL+')',zoom_hl=1.12)
A2('s91','bourges')
A('s95','bourges',dict(type='etapes',at='s95',y=430,items=[dict(text='Vers 50 avant J.-C. : aucun Breton dans la liste',at='s95+0.05',n='1'),dict(text='Vers 470 : un roi breton passe… à Bourges',at='s95+0.45',n='2'),dict(text='567 : ?',at='s96/w:cinq',n='3')]),debut=0,assombrir=.6)
D('s96/w:interdisent','c_concile','s96/w:breton','Tours, en 567',CB,zoom_hl=1.08)
A('s98','encore')
D('s100','c_greg','s100/w:Grégoire',None,CB,zoom_hl=1.05)
D('s101','w_gregoire','s101/w:prince','« Brittanias petiit » : il gagna les Bretagnes','Grégoire de Tours, « Histoires », IV, 20 ('+LL+')',zoom_hl=1.15,sfr=60,impact=True)
# --- moment fort
A('s102','traverse')
A('s105','reponse',impact=True)
# --- pourquoi
D('s108','w_larousse','s109/w:Larousse','« les obligèrent à émigrer »','larousse.fr, article « Bretagne » (l’île)',zoom_hl=1.1)
A('s110','saxons')
D('s112','c_fuir','s112/w:croit','« pas de raison de fuir »',CB,zoom_hl=1.08)
D('s113','c_groupe','s113/w:puissant','L’hypothèse de Magali Coumert',CB,zoom_hl=1.08)
A('s114','chefs')
A('s115','sansfleche',dict(type='tableau',at='s115+0.02',kicker='Les historiens ne sont pas d’accord',title='Combien sont-ils venus ?',hauteur=190,y=450,taille=58,premiere=.5,colonnes=['Grande migration','Petit groupe'],lignes=[dict(at='s115+0.3',cells=['l’explication classique','l’hypothèse de M. Coumert'])]),debut=3,assombrir=.6)
A('s116','flotte')
Fd('s119',lou('s119+0.03',x=470,h=1010),T('s119/w:nom','« BRETON » = ?',(1330,470),160,Y))
D('s120','w_bleu','s120/w:teignent','« tous les Bretons se teignent »','César, « Guerre des Gaules », V, 14 ('+LL+')',zoom_hl=1.12)
P('s121','terres',T('s121/w:gens','« LES GENS PEINTS » ?',(960,800),130,Y),T('s122','pas certain',(960,965),70),z=(1.0,1.12),c=((.5,.5),(.5,.6)))
A('s123','bleu')
# --- fin
A('s124','llydaw')
P('s126/w:essaie','llydaw',T('s126/w:dire','« LLYDAW » = BRETAGNE',(960,1000),92,Y),z=(1.0,1.35),c=((.5,.5),(.55,.48)))
A('s127','finale')
Fd('s129',lou('s129+0.02',x=430),globi('s129+0.1',x=1500),T('s129/w:nom','ET CHEZ TOI ?',(960,400),150,Y),T('s130','Raconte-moi !',(960,580),90))
P('s130+2.4','terres',z=(1.12,1.0),c=((.5,.6),(.5,.5)))
json.dump(dict(accent=[246,198,55],fond=[21,97,106],fond_image='assets/fond.png',volume_bruitages=.75,rendu=dict(sat=1.02,con=1.03,bri=1.0),vignette=60,grain=.015,fondu=.2,musique=dict(muet=[['s51+0.4','s53']],serie=1,plan=[[0,'enquete'],['s12','tension'],['s24','enquete'],['s43','tension'],['s53','enquete'],['s72','tension'],['s88','enquete'],['s100','tension'],['s108','enquete'],['s123','conclusion']]),scenes=S),open('scenes.json','w'),ensure_ascii=False,indent=1)
