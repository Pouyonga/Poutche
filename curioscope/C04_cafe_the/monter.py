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
RO='Gustave III, Alexandre Roslin (Nationalmuseum, Stockholm)'
def score(at,*l,titre='Le score'): return dict(type='tableau',at=at,kicker='Café contre thé',title=titre,colonnes=['Manche','Café','Thé'],premiere=.5,lignes=[dict(cells=list(c),at=a,fort=f) for c,a,f in l],y=430,hauteur=120)
# --- ouverture
P('s0','p_roi.jpg',T('s0/w:poison','Un poison ?!',(960,900),130,Y),SR(RO),z=(1.0,1.2),c=((.5,.4),(.5,.3)),debut=0,bri=1.15)
D('s1','d_twin','s1/w:jumeaux','« une paire de vrais jumeaux », « condamnés à mort »','Source : Wikipédia (anglais), Gustav III of Sweden’s coffee experiment',zoom_hl=1.12)
V('s2','m47803',T('s2/w:condition','À une condition…',(960,900),100,Y))
V('s3','m43941',T('s3/w:trois','3 pots de café par jour',(960,900),100,Y))
V('s4','m9267',T('s4/w:trois','3 pots de thé par jour',(960,900),100,Y))
V('s5','m48790')
V('s6','m48919',T('s6','Lequel est mort',(620,440),92),T('s6/w:premier','le premier ?',(620,570),120,Y))
P('s8','p_tasses.jpg',T('s8/w:café','Café',(1610,330),110,Y),T('s8/w:thé','Thé',(330,330),110,B),SR('Tasses à thé et à café, vers 1770 (Art Institute of Chicago)'),z=(1.0,1.1))
V('s8/w:lequel','m44956',T('s8/w:meilleur','Le meilleur',(1440,250),104,'blanc'),T('s8/w:santé','pour la santé ?',(1440,380),104,'blanc'),assombrir=.35)
Fd('s9',lou('s9+0.05'),globi('s10'),T('s9+0.1','Lou',(560,150),70,Y),T('s10','Globi',(1340,300),70,Y))
V('s11','m40967',T('s11/w:match','Café contre thé',(960,900),120,Y))
# --- 1. énergie
V('s12','m28883',ban('s12+0.2','Première manche','L’énergie'),impact=True)
D('s13','d_dose','s13/w:café','Café filtre : 90 mg. Thé noir : 50 mg.','Source : EFSA, autorité européenne de sécurité des aliments',zoom_hl=1.12)
V('s15','m20823',T('s15/w:théine','Et la théine ?',(960,900),100,Y))
V('s16','m24363',T('s16','théine = caféine',(960,170),130,Y),assombrir=.2)
Fd('s18',score('s18',(('Énergie','1','0'),'s18/w:point',True)))
# --- 2. sommeil
V('s19','m33550',ban('s19+0.2','Deuxième manche','Le sommeil'),impact=True)
V('s20','m23618',T('s20/w:douze','12 volontaires',(960,900),100,Y))
V('s20/w:six','m31414',T('s20/w:six','6 heures avant de dormir',(960,900),92,Y))
D('s21','d_aasm','s21/w:plus','« plus d’une heure » de sommeil en moins','Source : Académie américaine de médecine du sommeil, 2013',zoom_hl=1.12)
V('s22','m48733',T('s22/w:rendaient','Ils ne le savaient pas !',(960,900),100,Y))
Fd('s23',score('s23',(('Énergie','1','0'),'s23',False),(('Sommeil','0','1'),'s23/w:point',True),(('Total','1','1'),'s24',True)))
# --- 3. vivre plus longtemps
V('s25','m4764',ban('s25+0.2','Troisième manche','Vit-on plus longtemps ?'),impact=True)
D('s26','d_bmj','s26/w:deux','201 analyses passées en revue : l’effet le plus fort à 3 ou 4 tasses','Source : British Medical Journal, 2017',zoom_hl=1.05,sfr=40)
V('s27/w:trois','m43938',T('s27/w:trois','3 à 4 tasses par jour',(960,900),92,Y))
S[-1]['start']='s27'
V('s27/w:risque','m4992',T('s27/w:risque','risque de mourir pendant l’étude',(960,170),64),T('s27/w:dix-sept','−17 %',(960,900),190,Y),assombrir=.4)
V('s28','m48159',T('s28/w:demi-million','498 043 personnes',(960,170),110,Y),T('s28/w:onze','suivies 11 ans',(960,300),76),assombrir=.25)
D('s29','d_nci','s29/w:neuf','Dès 2 tasses de thé : « 9 à 13 % » de risque en moins','Source : Institut national du cancer (États-Unis), 2022',zoom_hl=1.12)
V('s30','m46058',T('s30/w:gagne','Le café gagne ?',(960,540),130,Y),assombrir=.35)
V('s31','m40967',T('s31','Pas si vite !',(960,900),140,Y),debut=3)
Fd('s32',dict(type='tableau',at='s32',kicker='Pourquoi on ne peut pas comparer',title='Deux études très différentes',colonnes=['','Café','Thé'],premiere=.3,lignes=[dict(cells=['Où ?','plusieurs pays','Royaume-Uni'],at='s32/w:études'),dict(cells=['Comment ?','201 analyses','1 seule étude'],at='s32/w:personnes'),dict(cells=['Comparées entre elles ?','non','non'],at='s33',fort=True)],y=430,hauteur=120))
# --- 4. cerveau
V('s34','m9339',ban('s34+0.2','Dernière manche','Le cerveau'),impact=True)
V('s35','m5839',T('s35/w:cent','131 821 Américains',(960,900),92,Y),SR('Source : JAMA, 2026'))
V('s35/w:certains','m36147',T('s35/w:quarante-trois','jusqu’à 43 ans de suivi',(960,900),92,Y))
D('s36','d_sd','s36/w:dix-huit','« 18 % de risque en moins de développer une démence »','Source : ScienceDaily, 18 mars 2026 (étude du JAMA)',zoom_hl=1.12)
V('s36/w:ces','m21449',T('s36/w:mémoire','la mémoire',(960,900),100,Y))
D('s37','d_sd2','s38','« Des résultats semblables » chez les buveurs de thé','Source : ScienceDaily, 18 mars 2026 (étude du JAMA)',zoom_hl=1.12)
Fd('s39',T('s39','Égalité !',(960,540),170,Y))
# --- le piège
V('s40','m23193',T('s40/w:piège','Un piège !',(960,900),150,Y),impact=True)
V('s41','m47783',T('s41/w:observent','Elles observent',(960,900),100,Y))
D('s42','d_psy','s42/w:prouvent','Un lien, mais pas la preuve que le café protège','Source : PsyPost, 10 février 2026',zoom_hl=1.12)
V('s43','m17469',T('s43/w:malade','Il tombe malade…',(960,900),92,Y))
Fd('s44',dict(type='etapes',at='s44',y=300,items=[dict(text='Les malades arrêtent le café',at='s44+0.2',n='1'),dict(text='Il reste surtout des buveurs en bonne santé',at='s44/w:café',n='2'),dict(text='On croit que le café protège…',at='s45',n='3')]),globi('s44+0.3',x=1660,h=330,y=1010))
# --- trois conseils
V('s46','m48385',ban('s46+0.2','Beaucoup plus solide','3 conseils'),impact=True)
V('s47','m44956',T('s47/w:laisse','1. Laisse',(1440,250),110,'blanc'),T('s47/w:refroidir','refroidir',(1440,380),110,'blanc'),debut=7)
Fd('s48',dict(type='compteur',at='s48',value=65,suffix=' °C',pos=[960,470],size=260,color=Y),T('s48/w:cancérogène','au-dessus : cancérogène probable',(960,690),68),SR('Source : Centre international de recherche sur le cancer (OMS), 2016'))
D('s49','d_65','s49/w:chaleur','« C’est la température, plutôt que la boisson »','Source : Organisation panaméricaine de la santé, 15 juin 2016',zoom_hl=1.12)
V('s50','m36091',T('s50/w:repas','2. Pas pendant le repas',(960,900),100,Y))
D('s51','d_fer','s51/w:deux','Fer des végétaux : « une réduction de moitié »','Source : Santé.fr, 11 avril 2024',zoom_hl=1.12)
V('s52','m45086',T('s52','1 heure après : OK',(960,900),100,Y))
V('s53','m4982',T('s53/w:dose','3. La dose',(960,540),130,Y),assombrir=.3)
D('s54','d_400','s54/w:quatre','Adulte en bonne santé : 400 mg par jour au maximum','Source : EFSA',zoom_hl=1.12)
V('s54/w:peu','m4992',T('s54/w:quatre#2','un peu plus de 4 tasses',(960,900),92,Y),debut=6)
V('s55','m47408',T('s55/w:deux','Grossesse : 200 mg',(960,900),100,Y))
D('s56','d_kid','s56/w:dépend','Enfants et ados : « 3 mg par kilo » et par jour','Source : EFSA',zoom_hl=1.05)
Fd('s57',dict(type='barres',at='s57',kicker='Un enfant de 30 kg',title='Sa limite de caféine par jour',items=[dict(label='Limite : 3 mg × 30 kg',value=90,decimals=0,unit=' mg',at='s57'),dict(label='1 tasse de café filtre',value=90,decimals=0,unit=' mg',at='s57/w:seule'),dict(label='1 canette de boisson énergisante (250 ml)',value=80,decimals=0,unit=' mg',at='s58/w:canette')]),SR('Source : EFSA ; calcul CurioScope'))
# --- réponse
P('s59','p_tasses.jpg',T('s59/w:café','Café',(1610,300),120,Y),T('s59/w:thé','Thé',(310,300),110,B),SR('Tasses à thé et à café, vers 1770 (Art Institute of Chicago)'),z=(1.2,1.1),impact=True)
V('s60','m40967',T('s60','Match nul !',(960,540),180,Y),debut=6,assombrir=.35)
Fd('s61',score('s61',(('Énergie','1','0'),'s61',False),(('Sommeil','0','1'),'s61+0.3',False),(('Vie plus longue','=','='),'s61+0.6',False),(('Cerveau','=','='),'s61+0.9',True),titre='Aucun vainqueur'))
V('s62','m25377',T('s62/w:brûlant','pas brûlant',(1420,300),92),T('s62/w:trop','pas trop',(1420,440),92),T('s62/w:soir','pas le soir',(1420,580),92,Y),assombrir=.2)
# --- les jumeaux
V('s63','m23014',T('s63/w:jumeaux','Et les jumeaux ?',(1330,540),90,Y))
V('s64','m17540',T('s64/w:morts','Les médecins : morts',(960,900),92,Y))
P('s65','p_sacre.jpg',T('s65/w:Le','Le roi',(320,470),90),T('s65/w:assassiné','assassiné',(320,600),80,Y),SR('Gustave III en habit de sacre, Alexandre Roslin (Nationalmuseum, Stockholm)'),bri=1.2)
V('s66','m48919',debut=12)
D('s67','d_83','s67','Le buveur de thé « est mort le premier, à 83 ans »','Source : Wikipédia (anglais)',zoom_hl=1.12)
D('s69','d_auth','s69/w:légende','« L’authenticité de l’événement est contestée »','Source : Wikipédia (anglais)',zoom_hl=1.12)
D('s70','d_pop','s70/w:impossible','D’où vient l’histoire ? « Ce n’est pas clair du tout »','Source : Popular Science, 20 novembre 2019',zoom_hl=1.12)
P('s71','p_roi2.jpg',T('s71/w:roi','1 roi',(300,400),80),T('s71/w:deux','2 jumeaux',(300,520),80),T('s71/w:zéro','0 preuve',(300,650),92,Y),SR(RO),bri=1.15)
V('s72','m22999',T('s72/w:vraies','De vraies études',(960,900),100,Y))
Fd('s73',lou('s73',x=480),globi('s73+0.3',x=1560,h=300,y=1040),T('s73/w:café','Café ?',(1220,280),92,Y),T('s73/w:thé','Thé ?',(1220,410),92,B),T('s73/w:chocolat','Chocolat chaud ?',(1220,540),92))
V('s75','m31042',T('s75','La prochaine fois',(960,170),64),T('s75/w:Chine','La Chine',(960,310),130,Y),assombrir=.3)
V('s75/w:immense','m31010',T('s75/w:seule','une seule heure ?!',(960,900),120,Y))
for s in S:
    if s['type']=='video' and any(k in s['src'] for k in ('9267','44956','23618','5839','17469','17540','45086','47783','20823','36091','33550')) and s['elements']: s.setdefault('assombrir',.32)
json.dump(dict(accent=[255,210,63],fond=[16,38,74],rendu=dict(sat=1.08,con=1.05,bri=1.0),vignette=90,grain=.02,fondu=.3,musique=dict(serie=1,plan=[[0,'tension'],['s12','enquete'],['s40','tension'],['s46','enquete'],['s59','conclusion']]),scenes=S),open('scenes.json','w'),ensure_ascii=False,indent=1)
