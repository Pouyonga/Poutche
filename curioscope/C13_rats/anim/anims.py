# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));
def R(r):
    for p in ('','l','d','n'):   # « l'ouest » est un seul mot dans les repères
        try: return resolve(r.replace('w:','w:'+p) if isinstance(r,str) else r,T)
        except KeyError as e: er=e
    raise er
A=dict(
 ouverture=('s0','s3',dict(i='s1/w:interdit',b='s2',c='s2/w:cage')),
 surface=('s4','s6',dict(f='s5/w:France-0.5',r='s5/w:sans',q='s5/w:pourquoi')),
 voisin=('s6','s10',dict(s='s8/w:Saskatchewan-0.3',p='s8/w:plaine',h='s8/w:genre',r='s9')),
 jeu=('s15','s22',dict(c='s17/w:cinq',r='s18')),
 points=('s24','s26',dict(c='s24/w:presque',r='s25')),
 porte=('s28','s33',dict(o='s29',n='s30',s='s31',e='s32',f='s32/w:fermes')),
 foret=('s33','s35',dict(o='s34')),
 coupe=('s37','s40',dict(b='s38',v='s39')),
 alsask=('s41','s45',dict(v='s41/w:Alsask-0.2',a='s42',b='s43',f='s44')),
 marche=('s49','s51',dict(a='s49/w:mille',b='s50')),
 grange=('s51','s55',dict(c='s52',n='s53',a='s54')),
 frontiere=('s56','s64',dict(p='s58',a='s59',b='s60',c='s61',d='s62',e='s63')),
 sacs=('s64','s66',dict(s='s65/w:soixante',b='s65/w:huit')),
 arret=('s69','s72',dict(c='s69/w:cher',r='s70')),
 maire=('s76','s80',dict(p='s77',a='s78',b='s79')),
 poison=('s82','s85',dict(m='s82/w:moins',s='s83/w:strychnine-0.2')),
 zone=('s89','s91',dict(k='s90/w:vingt',f='s90/w:frontière')),
 rue=('s94','s97',dict(l='s95',r='s96')),
 annonce=('s98','s101',dict(p='s99/w:trahi',v='s100')),
 courbe=('s102','s108',dict(a='s103',b='s104',c='s105',z='s106',d='s107')),
 chevy=('s113','s117',dict(r='s114',c='s115',l='s116')),
 cartes=('s120','s142',dict(h='s121/w:huit',c='s125',c2='s127',p='s128',p2='s130',g='s131',g2='s133',q='s137',r='s138',t='s139')),
 frises=('s142','s147',dict(a='s142/w:années',p='s143/w:date',d='s144',f='s145')),
 seule=('s147','s150',dict(m='s148/w:mien')),
 telephone=('s150','s154',dict(q='s152',n='s153')),
 queue=('s156','s159',dict(a='s157',b='s158')),
 tri=('s160','s163',dict(n='s160/w:huit',m='s161',r='s162')),
 villes=('s167','s170',dict(a='s167/w:Paris',b='s167/w:Marseille',c='s167/w:Dakar',g='s168',e='s169')),
 fin=('s170','s172',dict(a='s171')),
)
P={}
for n,(a,b,e) in A.items():
    t0=0 if a=='s0' else R(a);f=lambda v:round(R(v)-t0,3)
    P[n]=dict(t0=t0,d=round(R(b)-t0+.45,3),e={k:f(v) for k,v in e.items()})
json.dump(P,open('anim/plan.json','w'),indent=0)
print({k:round(v['d'],1) for k,v in P.items()},sum(v['d'] for v in P.values()))
for n,v in P.items():
    for k,t in v['e'].items():
        if not -.6<=t<=v['d']+.3: print('HORS CADRE',n,k,t,v['d'])
