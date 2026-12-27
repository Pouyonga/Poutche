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
K=lambda start,n,*els,**k:P(start,'k_'+n+'.png',*els,**{'z':(1.0,1.06),**k})
CC='Carte simplifiée CurioScope'
# --- ouverture
V('s0','m46119',T('s0/w:neuf','9 h du matin',(960,200),130,Y),T('s1/w:nuit','Il fait nuit ?!',(960,370),130))
V('s2','m39196',T('s2/w:pôle','Pôle Nord ? Non !',(960,900),110,Y),assombrir=.2)
K('s3','kachgar',SR(CC),c=((.35,.45),(.2,.4)),z=(1.0,1.18))
D('s4','d_gais','s4/w:dix','Lever du soleil à Kachgar : 10 h 17','Source : Gaisma, horaires du soleil à Kachgar (Kashi), décembre et janvier',zoom_hl=1.1)
K('s5','jour_nuit',SR(CC))
P('s6','p_mur.jpg',T('s6','À l’ouest',(480,300),84),T('s6','À l’est',(1440,300),84),T('s6/w:exactement','9 h',(480,500),230),T('s6/w:exactement','9 h',(1440,500),230,Y),z=(1.0,1.06))
V('s7','m31042',T('s7/w:immense','Un pays immense…',(960,170),92),assombrir=.3)
V('s7/w:seule','m13312',T('s7/w:seule','une seule heure ?',(960,900),110,Y),impact=True)
V('s8','m24206',T('s9/w:France','Et en France ?!',(470,300),92,Y))
Fd('s10',lou('s10+0.05'),globi('s11'),T('s10+0.1','Lou',(560,150),70,Y),T('s11','Globi',(1340,300),70,Y))
# --- comment ça marche
V('s13','m28892',ban('s13+0.2','Pour comprendre','Comment marche l’heure ?'),impact=True)
V('s14','m29351',T('s14/w:vingt-quatre','1 tour = 24 heures',(1390,860),84,Y))
V('s15','m34314',T('s15/w:midi','midi ici…',(420,250),92,Y),T('s15/w:nuit','nuit là-bas',(420,370),92))
V('s16','m50794',T('s16/w:vingt-quatre','24 tranches',(960,540),150),assombrir=.4)
K('s16/w:fuseaux','fuseaux',T('s16/w:horaires','24 fuseaux horaires',(960,990),76,Y),T('s17/w:heure','1 tranche = 1 heure de différence',(960,80),64),SR(CC))
K('s18','bandes',T('s18/w:cinq','5 tranches !',(400,930),110,Y),SR(CC))
# --- l'histoire
D('s20','d_five','s20/w:cinq','« le pays s’étend sur cinq fuseaux horaires »','Source : Wikipédia (anglais), Time in China',zoom_hl=1.1)
D('s21','d_1918','s21/w:observatoire','1918 : « diviser le pays en cinq fuseaux »','Source : CLI, école de chinois (Guilin)',zoom_hl=1.05)
K('s21/w:cinq','bandes1918',T('s21/w:cinq','Au même instant, 5 heures différentes',(960,80),70),SR(CC+' : fuseaux de 1918'))
V('s22','m4437',T('s22/w:bazar','Le bazar !',(960,540),170,Y),assombrir=.4)
V('s23','m23372',T('s23/w:guerre','La guerre civile',(960,170),110))
V('s24','m31010',T('s24/w:mille','1949',(960,900),190,Y),assombrir=.2)
V('s25','m28660',T('s25/w:pays','réunir un pays immense',(960,900),92))
K('s26','une',SR(CC),impact=True)
V('s27','m28611',T('s27','1 pays',(560,900),120),T('s27/w:une','1 heure',(1360,900),120,Y))
D('s28','d_unity','s28/w:donnée','« pour promouvoir l’unité nationale »','Source : CLI, école de chinois (Guilin)',zoom_hl=1.1)
# --- la frontière
V('s29','m51689',ban('s29+0.2','Résultat','Une frontière folle'),impact=True)
K('s30','saut',SR(CC),z=(1.0,1.25),c=((.5,.5),(.58,.5)))
Fd('s31',dict(type='compteur',at='s31',value=3.5,decimals=1,suffix=' h',pos=[960,470],size=280,color=Y),T('s31/w:trois','+ 3 heures 30 en un seul pas',(960,720),72))
D('s32','d_saut','s32','« Le plus grand changement d’heure à une frontière »','Source : Business Insider, juin 2019',zoom_hl=1.05)
# --- vivre avec
V('s33','m11164',T('s33+0.9','Et à l’ouest ?',(960,900),110,Y))
V('s34','m50754',T('s34/w:tout','Tout est décalé',(960,170),100),debut=2,assombrir=.2)
Fd('s35',dict(type='tableau',at='s35',kicker='La même vie, deux heures plus tard',title='À la montre officielle',colonnes=['','Pékin','Xinjiang'],premiere=.3,lignes=[dict(cells=['On se lève','8 h','10 h'],at='s35/w:lève',fort=True),dict(cells=['Soleil au plus haut (janvier)','12 h 20','15 h'],at='s36/w:soleil')],y=430,hauteur=130),SR('Sources : Wikipédia (Xinjiang Time) ; calcul solaire pour Pékin et Kachgar, 6 janvier'))
V('s37','m6850',T('s37/w:trois','Midi… à 15 h !',(960,900),130,'blanc'),assombrir=.25)
D('s38','d_xt','s38/w:heure#2','L’heure du Xinjiang : « deux heures de moins que Pékin »','Source : Wikipédia (anglais), Xinjiang Time',zoom_hl=1.1)
V('s40','m28896',T('s40/w:midi','Rendez-vous à midi…',(960,170),92),T('s40/w:midi#2','midi de qui ?',(960,900),130,Y),assombrir=.2)
V('s41','m39782',T('s41/w:Apple','2014 : Apple s’emmêle',(1330,170),72,Y),assombrir=.25)
D('s42','d_apple','s42/w:changé','L’heure changée « silencieusement » sur les iPhone','Source : Wikipédia (anglais), Xinjiang Time',zoom_hl=1.1)
V('s43','m50753',T('s43/w:deux','2 heures trop tard !',(960,170),110,Y),assombrir=.25)
# --- la montre
V('s44','m3653',T('s44/w:sérieux','Très sérieux…',(1300,900),110),assombrir=.3,impact=True)
D('s45','d_hrw','s45/w:arrêté','« emmené pour avoir réglé sa montre » sur l’heure locale','Source : Human Rights Watch, 9 septembre 2018 (témoignage)',zoom_hl=1.1)
V('s46','m26532',T('s46/w:soleil','le soleil…',(960,300),110),assombrir=.2)
V('s47','m28612',T('s47/w:pouvoir','le pouvoir',(960,900),130,Y),assombrir=.2)
# --- et la France
V('s48','m31671',ban('s48+0.2','Et chez nous ?','L’heure de la France'),impact=True)
K('s49','eu1',SR(CC))
V('s51','m4079',T('s51/w:Londres','La même heure que Londres ?',(960,930),84,Y),debut=2)
V('s52','m30462',T('s52/w:quarante','1940',(960,200),180,Y),T('s52/w:occupe','la France occupée',(960,360),76),assombrir=.4)
K('s52/w:impose','eu2',SR(CC+' (heure d’hiver)'))
D('s53','d_paris','s53','« La France occupée passe à l’heure allemande »','Source : Ville de Paris, paris.fr',zoom_hl=1.08)
D('s54','d_1945','s54/w:gardé','14 août 1945 : « une heure de décalage »','Source : Ville de Paris, paris.fr',zoom_hl=1.08)
Fd('s55',dict(type='tableau',at='s55',kicker='À Paris',title='Le soleil est au plus haut à…',colonnes=['','Heure de la montre'],premiere=.45,lignes=[dict(cells=['En hiver (6 janvier)','12 h 56'],at='s55/w:treize'),dict(cells=['En été (9 juillet)','13 h 55'],at='s55/w:quatorze',fort=True)],y=430,hauteur=130),globi('s55+0.3',x=1660,h=300,y=1020),SR('Calcul solaire CurioScope, vérifié avec sunrise-sunset.org'))
V('s56','m4348',T('s56','Pas à midi !',(960,540),150,Y),assombrir=.35)
# --- dernière surprise
V('s57','m21607',T('s58/w:quel','Quel pays a le plus',(960,170),84),T('s58/w:fuseaux','de fuseaux horaires ?',(960,290),84,Y),assombrir=.25,impact=True)
V('s59','m22506',T('s59','La Russie ?',(1350,300),110))
V('s60','m4442',T('s60','Les États-Unis ?',(960,900),110),assombrir=.42)
V('s61','m4353',T('s62/w:France','La France !',(620,300),150,Y))
D('s62+0.55','d_guin','s62+0.9','La France a « 12 fuseaux horaires »','Source : Guinness World Records',zoom_hl=1.08)
Fd('s63+0.6',dict(type='barres',at='s63+0.6',kicker='Record du monde',title='Nombre de fuseaux horaires',items=[dict(label='France',value=12,decimals=0,unit='',at='s63+0.6'),dict(label='Russie et États-Unis (chacun)',value=11,decimals=0,unit='',at='s63+0.9'),dict(label='Chine',value=1,decimals=0,unit='',at='s63+1.2')]),SR('Source : Guinness World Records'))
K('s63/w:Tahiti','france12',SR('Carte CurioScope, d’après Guinness World Records'),z=(1.0,1.08))
K('s64','taille',T('s64/w:dix-sept','17 fois plus grande',(1570,170),62,Y),SR('Même échelle ; hors territoires d’outre-mer'))
# --- réponse
Fd('s66',dict(type='etapes',at='s66',y=300,items=[dict(text='Un pays large de cinq fuseaux',at='s66+0.2',n='1'),dict(text='1949 : un nouveau pouvoir à Pékin',at='s66/w:Chine',n='2'),dict(text='Une seule heure pour tous',at='s66/w:seule',n='3')]),globi('s66+0.3',x=1660,h=330,y=1010))
V('s67','m13312',T('s67/w:uni','un pays bien uni',(960,900),110),debut=9,impact=True)
V('s68','m31629',T('s68/w:soleil','plutôt que le soleil',(960,900),100,Y),debut=4)
Fd('s69',lou('s69',x=480),globi('s69+0.3',x=1560,h=300,y=1040),T('s69/w:lever','Le soleil ?',(1220,300),96,Y),T('s69/w:même','La même heure ?',(1220,440),96,B))
V('s71','m22066',T('s71/w:samedi','À samedi !',(960,900),130,Y),debut=6,assombrir=.3)
json.dump(dict(accent=[255,210,63],fond=[16,38,74],rendu=dict(sat=1.08,con=1.05,bri=1.0),vignette=90,grain=.02,fondu=.3,musique=dict(serie=1,plan=[[0,'tension'],['s13','enquete'],['s29','tension'],['s33','enquete'],['s44','tension'],['s48','enquete'],['s66','conclusion']]),scenes=S),open('scenes.json','w'),ensure_ascii=False,indent=1)
