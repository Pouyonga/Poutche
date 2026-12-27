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
def T(at,text,pos=(960,865),size=110,color='blanc',**k): return dict(type='texte',at=at,text=text,pos=list(pos),size=size,color=color,weight='black',**k)
def P(start,n,*els,z=(1.0,1.12),c=((.5,.5),(.5,.5)),**k):
    q=CR['p_'+n]; s=q['titre']+' · '+q['musee']
    return sc(start,'photo','p_'+n+'.jpg',[*els,SR(s)],zoom=list(z),centre=[list(x) for x in c],**k)
def lou(at,x=560,h=800,**k): return dict(type='perso',nom='lou',at=at,pos=[x,1090],hauteur=h,parle=True,**k)
def globi(at,x=1340,h=460,y=900,**k): return dict(type='perso',nom='globi',at=at,pos=[x,y],hauteur=h,phase=1.3,**k)
ban=lambda at,k,t:dict(type='bandeau',at=at,kicker=k,title=t)
AB='alberta.ca, gouvernement de l’Alberta';AG='fiche Agdex 682-1, Alberta Agriculture, 1989';W3='The Wildlife Society (wildlife.org)'
import sys;sys.path.insert(0,'../../fabrique')
from temps import resolve
_T=json.load(open('timings.json'));_P=json.load(open('anim/plan.json'))
def A2(start,n,*els,**k):   # animation prise en route : reste calée sur la voix
    return A(start,n,*els,debut=round(resolve(start,_T)-_P[n]['t0'],2),**k)
# --- ouverture
A('s0','ouverture')
D('s3','d_loi','s3/w:site','« Il est illégal de posséder un rat de compagnie »',AB,zoom_hl=1.15,sfr=46)
A('s4','surface',impact=True,analyse=True)
A('s6','voisin')
P('s10','porte',T('s11','UNE PORTE',(960,865),150,Y),z=(1.0,1.25),c=((.5,.5),(.5,.6)))
P('s13','hiver',lou('s13+0.05',x=420),T('s13/w:patrouille','PATROUILLE DES RATS',(1180,840),120,Y),assombrir=.25,z=(1.0,1.1))
A('s15','jeu')
D('s22','d_pop','s23+0.4','« Cela ne veut pas dire que nous n’avons jamais de rats »',AB,zoom_hl=1.12,sfr=44)
A('s24','points')
P('s26','rocher',T('s26/w:brun','LE RAT BRUN',(960,865),130,Y),z=(1.0,1.15),c=((.5,.5),(.5,.55)))
P('s27','spermo',T('s27/w:chez','EUX, ILS SONT CHEZ EUX',(960,865),110,Y),z=(1.12,1.0))
# --- la porte
A('s28','porte')
A('s33','foret')
P('s35','paille',T('s35/w:granges','GRANGES, GRAIN, POUBELLES',(960,540),120,Y),assombrir=.2,z=(1.0,1.12))
D('s36','d_nature','s36/w:survit','« Il ne peut pas survivre en pleine nature »',AB,zoom_hl=1.12,sfr=46)
A('s37','coupe',analyse=True)
# --- 1950
P('s40','plaine',T('s40/w:été','ÉTÉ 1950',(960,240),170,Y),z=(1.0,1.12))
A('s41','alsask')
P('s45','spermo2',T('s45/w:petit','LUI, C’EST UN SPERMOPHILE',(960,865),104,Y),z=(1.0,1.15))
D('s46','d_hist','s47+0.1','Une ferme d’Alberta, près d’Alsask',AB,zoom_hl=1.12)
D('s49','d_1775','s49+0.4','Le rat brun débarque sur la côte est',AB,zoom_hl=1.12,sfr=46)
A2('s49/w:mille-0.3','marche')
A('s51','grange',impact=True)
D('s55','d_15','s55/w:officielle','Un seul couple : 15 000 descendants par an',AB+', conditions idéales',zoom_hl=1.12,sfr=46)
A('s56','frontiere',analyse=True)
# --- l'arsenic
A('s64','sacs')
D('s66','d_inform','s66+0.3','« Certains habitants n’ont pas été informés »',AB,zoom_hl=1.12,sfr=46)
P('s67','vaches',z=(1.0,1.12),assombrir=.2)
D('s68','d_arsenic','s68+0.3','63 600 kg, de juin 1952 à juillet 1953',AB,zoom_hl=1.12,sfr=48)
A('s69','arret')
P('s72','duo',T('s73/w:jamais','JAMAIS VU ICI',(960,865),150,Y),z=(1.0,1.15))
D('s74','d_specimen','s74/w:vrais','« Des spécimens de rats ont été distribués »',AB,zoom_hl=1.12,sfr=46)
A('s76','maire')
D('s80','e_maire','s80/w:changé','« Il a changé d’avis quand on lui a présenté un boisseau de rats »',AG,zoom_hl=1.05,sfr=42)
A('s82','poison')
P('s84','neige',z=(1.0,1.12))
D('s85','e_mache','s86','Un agent mange l’appât pendant la réunion','fiche Agdex 682-1, Alberta Agriculture, 2017',zoom_hl=1.05,sfr=46)
sc('s87','photo','f_rouge.jpg',[globi('s87+0.05',x=960,h=640,y=1000),T('s87/w:jamais','NE FAIS JAMAIS ÇA',(960,190),150,Y)])
# --- la patrouille
A('s89','zone')
P('s91','ruine',T('s92/w:démolit','ON DÉMOLIT',(960,865),150,Y),z=(1.0,1.2))
D('s93','d_creuse','s93/w:creuse-0.4','« Parfois, on déterre les rats »',AB,zoom_hl=1.12)
A('s94','rue')
D('s97','d_lloyd','s97/w:loi','La ville est à cheval sur la frontière',AB,zoom_hl=1.12,sfr=46)
A('s98','annonce')
D('s101','d_plaque','s101/w:propriétaire','Retrouvé grâce à la plaque de la voiture','Works in Progress (worksinprogress.co)',zoom_hl=1.12,sfr=46)
A('s102','courbe',analyse=True)
D('s107','d_stat','s107+0.3','Un demi-siècle pour arriver à zéro',AB+' (statistiques officielles)',zoom_hl=1.05,sfr=50)
P('s108','mont',T('s108+0.2','ENDROITS INFESTÉS',(960,300),84),dict(type='stats',y=560,ecart=400,items=[dict(at=f's108+{.3+.35*i:.2f}',value=v,label=str(a),suffix='') for i,(a,v) in enumerate(((2022,5),(2023,5),(2024,4),(2025,5)))]),T('s109/w:bougé','LA PORTE A BOUGÉ',(960,865),110,Y),z=(1.0,1.12),assombrir=.45)
S[-1]['elements'][-1]['text']='Source : '+AB+' · Photo d’illustration : StockSnap (CC0)'
D('s110','d_hitch','s110/w:cachés','« des auto-stoppeurs dans les véhicules »',W3,zoom_hl=1.3,sfr=46)
P('s111','vanc',dict(type='cartouche',at='s112',text='PRÊT À PARTIR ?',pos=[1250,920],size=90),z=(1.0,1.3),c=((.5,.5),(.25,.4)))
A('s113','chevy')
D('s117','d_recycl','s117/w:recyclage','Des rats dans des centres de recyclage de Calgary',W3,zoom_hl=1.3,sfr=44)
P('s118','rouge',T('s118/w:jamais','JAMAIS GAGNÉ',(960,300),130,Y),z=(1.0,1.1))
# --- le tri
sc('s119','photo','f_vert.jpg',[lou('s119+0.05',x=960),T('s120/w:marché','QU’EST-CE QUI A MARCHÉ ?',(960,130),110,Y)])
D('s121','e_raisons','s121/w:liste','« Les raisons du succès »',AG,zoom_hl=1.05)
A2('s123','cartes')
D('s125+0.2','e_climat','s126/w:genre','Des mois de neige et de gel',AG,zoom_hl=1.05)
A2('s127','cartes')
D('s136-0.15','d_forme','s136','La Saskatchewan « a aussi aidé à la formation »',AB,zoom_hl=1.12,sfr=46)
A2('s137','cartes')
D('s141','e_habitue','s141/w:gens','« Les gens ne se sont jamais habitués à vivre avec les rats »',AG,zoom_hl=1.05,sfr=44,impact=True)
A('s142','frises',analyse=True)
D('s143','d_1963','s143/w:date','Le programme de la Saskatchewan : 1963',AB,zoom_hl=1.12,sfr=46)
A2('s144','frises')
A('s147','seule')
# --- rat ou pas rat
A('s150','telephone')
P('s154','musk2',T('s155/w:bord','AU BORD DE L’EAU',(960,865),120,Y),z=(1.0,1.15),c=((.5,.5),(.45,.5)))
A('s156','queue')
D('s159','d_route','s159/w:route','« C’est probablement un rat musqué »',AB,zoom_hl=1.12)
A('s160','tri',impact=True,analyse=True)
P('s163','spermo',T('s163/w:trompent','ENCORE RATÉ',(960,865),130,Y),z=(1.25,1.1),c=((.4,.5),(.5,.5)))
sc('s164','photo','f_vert.jpg',[lou('s164+0.05'),globi('s164+0.15'),T('s166','ILS APPELLENT QUAND MÊME',(960,130),110,Y)])
A('s167','villes')
A('s170','fin')
sc('s172','photo','f_rouge.jpg',[lou('s172+0.02'),globi('s172+0.1'),T('s172/w:dernier','TON DERNIER RAT ?',(960,130),120,Y),T('s173/w:nom','Écris le nom de ta ville !',(1290,985),76)])
json.dump(dict(accent=[205,235,70],fond=[26,42,38],rendu=dict(sat=1.05,con=1.03,bri=1.0),vignette=60,grain=.015,fondu=.2,musique=dict(serie=3,plan=[[0,'tension'],['s13','enquete'],['s28','tension'],['s40','enquete'],['s51','tension'],['s72','enquete'],['s89','tension'],['s102','enquete'],['s119','enquete'],['s139','tension'],['s150','enquete'],['s167','conclusion']]),scenes=S),open('scenes.json','w'),ensure_ascii=False,indent=1)
