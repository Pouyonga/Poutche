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
PAP={'ambre':dict(bg=[255,224,74],color=[58,29,63]),'blanc':dict(bg=[255,245,234],color=[58,29,63]),'rouge':dict(bg=[228,61,34],color=[255,255,255])}
def T(at,text,pos=(960,900),size=110,color='blanc',**k):
    y=min(pos[1],860 if size>105 else 930); return dict(type='papier',at=at,text=text,pos=[pos[0],y],size=size,r=(len(text)%5-2)*.7 or -1,**PAP[color],**k)
def P(start,n,*els,z=(1.0,1.12),c=((.5,.5),(.5,.5)),**k):
    q=CR['p_'+n]; s=q['titre']+' · '+q['musee']
    return sc(start,'photo','p_'+n+'.jpg',[*els,SR(s)],zoom=list(z),centre=[list(x) for x in c],**k)
def lou(at,x=560,h=800,**k): return dict(type='perso',nom='lou',at=at,pos=[x,1090],hauteur=h,parle=True,**k)
def globi(at,x=1340,h=460,y=900,**k): return dict(type='perso',nom='globi',at=at,pos=[x,y],hauteur=h,phase=1.3,**k)
ban=lambda at,k,t:dict(type='bandeau',at=at,kicker=k,title=t)
LB='L. Lambeau, « Bercy », 1910 (archive.org)';LV='L. Lambeau, « Vaugirard », 1912 (archive.org)';SE='rapport du Sénat n° 262, 2008'
import sys;sys.path.insert(0,'../../fabrique')
from temps import resolve
_T=json.load(open('timings.json'));_P=json.load(open('anim/plan.json'))
def A2(start,n,*els,**k):   # animation prise en route : reste calée sur la voix
    return A(start,n,*els,debut=round(resolve(start,_T)-_P[n]['t0'],2),**k)
# --- ouverture : le lieu, la preuve, la carte
P('s0','oisans',z=(1.0,1.12))
D('s0/w:quatrevingt','w_insee','s0/w:quatrevingt+0.35',None,'Insee, 17 décembre 2026',zoom_hl=1.1)
A2('s1','ouverture',impact=True)
P('s5','eiffel',T('s5/w:petite','SI PETITE ?',(960,930),170,Y),z=(1.25,1.0),c=((.5,.35),(.5,.5)))
A('s6','periph')
D('s7','s_periph','s7/w:mille','Périphérique : fini en 1973',SE,zoom_hl=1.12)
A2('s8+0.4','periph')
A('s9','paquet')
# --- le pari
A('s13','pari')
A('s17','carres',impact=True,analyse=True)
P('s21','toulouse',T('s21/w:denvoyer','À ENVOYER À UN PARISIEN',(960,930),110,Y),z=(1.0,1.12))
A('s22','palmares',analyse=True)
D('s23-0.4','w_geo','s23/w:compté+0.3','Le fichier officiel des communes','geo.api.gouv.fr, décembre 2026',zoom_hl=1.05)
A2('s23/w:quatrevingts-0.1','palmares')
A('s26','lyon',analyse=True)
A('s30','terrain',analyse=True)
A('s35','deborde',analyse=True)
# --- la ligne invisible
A('s39','rue')
D('s46','w_lc2','s46/w:ladresse','24, rue Nungesser-et-Coli, 75016 Paris','fondationlecorbusier.fr',zoom_hl=1.12)
D('s47','w_palissy','s47/w:Boulogne','Ministère de la Culture : à Boulogne','base Palissy, pop.culture.gouv.fr',zoom_hl=1.12)
A2('s48+0.45','porte')
# --- le vieux plan
A('s51','plan',impact=True)
D('s57','plan1845',None,None,'plan Andriveau-Goujon, 1845 (BnF)')
S[-1]['elements'].append(T('s57/w:mille','ANNÉES 1840',(960,930),110,Y))
P('s57/w:capitale-0.1','mur',z=(1.0,1.12),c=((.5,.5),(.42,.45)))
A('s58','octroi')
A('s62','entre')
P('s63','montmartre',T('s63/w:Montmartre','MONTMARTRE',(480,180),110,Y),z=(1.0,1.12),c=((.5,.5),(.55,.45)))
A2('s63/w:Passy+0.5','entre')
P('s67','haus',T('s67/w:avaler','ON AVALE TOUT !',(960,930),130,Y),z=(1.0,1.12),c=((.5,.5),(.45,.45)))
D('s68','l_loi','s69+0.2','Loi du 16 juin 1859',LB,zoom_hl=1.12,impact=True)
A2('s70/w:pente-0.5','glacis')
Fd('s72',lou('s72+0.02',x=520),globi('s72+0.1',x=1420),T('s72/w:avis','VOTRE AVIS ?',(960,180),150,Y))
D('s73','l_radi','s73/w:François',None,LV,zoom_hl=1.12)
D('s74+0.1','bal',None,None,'Paul Gavarni, « Le bal masqué », 1834, Art Institute of Chicago (CC0)')
A('s75','vote')
D('s75/w:vingtsept-0.2','l_vote','s75/w:vingtsept',None,LV,zoom_hl=1.12)
A2('s76','vote')
D('s77','l_supp','s77/w:disparaissent',None,LB,zoom_hl=1.12)
D('s78','l_treize','s78/w:autres','13 autres : coupées en deux',LB,zoom_hl=1.12)
A2('s79','annexion')
D('s80','plan1860',None,None,'plan Andriveau-Goujon, 1860')
S[-1]['elements'].append(T('s80/w:numéros','20 ARRONDISSEMENTS',(960,930),110,Y))
A2('s81','numeros')
D('s82','l_bouissin','s82/w:écrit','« et le XIIIe serait le XVIe »',LB,zoom_hl=1.12)
A2('s83/w:seizième','numeros')
D('s84','w_fourcaut','s85','« pourquoi on s’est arrêté là »','Annie Fourcaut, France Culture (transcription P. Mansat)',zoom_hl=1.12,sfr=62)
# --- apres 1860
P('s86','mur',T('s86/w:mur','LE MUR ?',(1330,190),150,'rouge'),z=(1.5,1.3),c=((.42,.4),(.42,.42)))
D('s87','s_mur','s87/w:deux',None,SE,zoom_hl=1.1)
P('s88','zonier',T('s88/w:Zone','LA ZONE',(430,190),160,Y),z=(1.0,1.18),c=((.5,.5),(.55,.55)))
P('s90','goyon',T('s90/w:raser','PREMIER COUP DE PIOCHE',(1430,930),84,Y),z=(1.0,1.2),c=((.5,.5),(.42,.5)))
Fd('s91',globi('s91+0.02',x=960,h=520,y=900),T('s91/w:rien','PLUS DE MUR !',(960,190),150,Y))
A('s92','avance')
P('s98','periph',z=(1.0,1.12))
A2('s98/w:grande','assis')
A('s101','berlin',analyse=True)
A('s104','choix')
A('s107','deux')
# --- la réponse
D('s110','w_const','s111/w:nomme','Constitution de 1852, article 57','conseil-constitutionnel.fr',zoom_hl=1.12)
A('s113','elus')
Fd('s115',lou('s115+0.05',x=330,h=700),T('s115+0.3','Henri Sellier, maire de Suresnes :',(1130,200),70),T('s115/w:organiser-0.6','« Départementalisation ne saurait vouloir dire,',(1130,390),66),T('s115/w:organiser-0.3','pour la banlieue, annexion',(1130,510),96,Y),T('s115/w:organiser','ou absorption par Paris. »',(1130,640),96,Y),SR('Cité par E. Bellanger, books.openedition.org/psorbonne/2418'))
A('s116','tuyaux')
D('s116/w:gaz-0.2','s_gaz','s116/w:pompes+0.2',None,SE,zoom_hl=1.12)
A2('s117+0.5','tuyaux')
D('s118','s_volonte','s119/w:volonté','L’État se méfie',SE,zoom_hl=1.12,impact=True)
P('s120','r1848',T('s120/w:révoltée','1830, 1848, 1871…',(960,130),110,Y),z=(1.0,1.15),c=((.5,.5),(.4,.6)))
A('s121','maires')
D('s123','s_1964','s123/w:contraire',None,'texte adopté par le Sénat, 1964 (senat.fr)',zoom_hl=1.12)
A2('s124+0.5','decoupe')
A('s128','metropole')
# --- fin
A('s130','bilan',impact=True)
A('s132','freins')
A('s133','retour')
Fd('s136',lou('s136+0.02'),globi('s136+0.1'),T('s136/w:plus','PLUS GRANDE QUE PARIS ?',(960,140),120,Y),T('s137/w:écrismoi','Écris le nom de ta ville !',(1290,985),76))
json.dump(dict(accent=[255,224,74],fond=[58,29,63],fond_image='assets/fond.png',volume_bruitages=.75,rendu=dict(sat=1.02,con=1.03,bri=1.0),vignette=40,grain=.012,fondu=.2,musique=dict(serie=2,plan=[[0,'tension'],['s13','enquete'],['s39','tension'],['s54','enquete'],['s72','tension'],['s86','enquete'],['s104','tension'],['s118','enquete'],['s130','conclusion']]),scenes=S),open('scenes.json','w'),ensure_ascii=False,indent=1)
