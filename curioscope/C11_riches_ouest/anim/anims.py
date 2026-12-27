# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));
def R(r):
    for p in ('','l','d','n'):   # « l'ouest » est un seul mot dans les repères
        try: return resolve(r.replace('w:','w:'+p) if isinstance(r,str) else r,T)
        except KeyError as e: er=e
    raise er
A=dict(
 ouverture=('s0','s4',dict(l='s0/w:Londres',p='s1',n='s2',m='s3/w:même#2')),
 question=('s4','s5',dict(o='s4/w:riches',p='s4/w:pauvres',q='s4/w:pourquoi')),
 villes70=('s8','s10',dict(a='s8/w:soixante',i='s9/w:coupable',v='s9/w:invisible')),
 test=('s12','s17',dict(o='s14',c='s16/w:trois+0.75')),
 paris=('s19','s23',dict(s='s19/w:ouest-0.2',n='s21/w:nord-0.2',u='s22/w:personne')),
 penche=('s23','s27',dict(a='s24',b='s25',m='s26/w:même')),
 manch=('s34','s35',dict()),
 nordest=('s36','s37',dict(n='s36/w:nord')),
 compte=('s42','s46',dict(a='s42/w:comptent-0.2',r='s45/w:plus')),
 temoin=('s48','s53',dict(r='s51',n='s52/w:phalène')),
 cherche=('s53','s59',dict(o='s55-0.4',c='s56/w:secondes+0.4',la='s57')),
 suie=('s59','s63',dict(s='s60/w:noircit',c='s61/w:cible',n='s62/w:sombre')),
 cent=('s68','s69',dict(s='s68/w:soixante')),
 maisons=('s72','s80',dict(d='s75/w:distance',q='s77',g='s78/w:gauche',r='s78/w:droite',c='s78/w:droite+0.6',j='s79+0.4')),
 complice=('s83','s85',dict(c='s84/w:complice')),
 vent=('s85','s89',dict(o='s85/w:ouest',a='s86',b='s87/w:lest',n='s88/w:nord')),
 pese=('s90-0.3','s94',dict(a='s90/w:six',b='s91/w:trente',c='s92')),
 partir=('s95','s97',dict(a='s95/w:payer-0.3',b='s96')),
 temps=('s99','s104',dict(a='s101',r='s101/w:ressemblent',b='s102',p='s103/w:pauvres-0.3')),
 efface=('s110','s112',dict(a='s111/w:disparu')),
 revient=('s115','s117',dict(p='s116/w:papillons')),
 melange=('s117','s119',dict(m='s117/w:mélanger',n='s118')),
 reste=('s121','s122',dict(d='s121/w:dessin-0.2')),
 prix=('s122','s124',dict(q='s123/w:quarante')),
 pasville=('s124','s126',dict(v='s125')),
 rue=('s128','s134',dict(a='s129/w:moins',b='s130/w:moins',f='s131',r='s132',v='s133')),
 bloque=('s137','s141',dict(a='s138/w:rapprochés',b='s139/w:bloqués',p='s140/w:point')),
 memoire=('s141','s144',dict(m='s141/w:mémoire',v='s142/w:vent',s='s143')),
 gateau=('s145','s151',dict(n='s146',g='s147',u='s148/w:part-0.2',t='s149/w:travail',l='s149/w:logements',r='s149/w:transports',h='s150/w:histoire')),
 parisvent=('s151','s155',dict(o='s152/w:ouest',s='s152/w:sept',p='s153/w:piste')),
 doigt=('s156','s161',dict(a='s158/w:Abidjan',b='s158/w:Dakar',c='s158/w:Bruxelles',d='s158/w:Lyon',v='s159',u='s160')),
 londres=('s170','s175',dict(c='s170/w:Chelsea',w='s171/w:Whitehall',b='s172/w:là',o='s173',r='s174/w:cent')),
 fin=('s177','s180',dict(f='s178/w:partie',v='s179')),
)
P={}
for n,(a,b,e) in A.items():
    t0=0 if a=='s0' else R(a);f=lambda v:round(R(v)-t0,3)
    P[n]=dict(t0=t0,d=round(R(b)-t0+.45,3),e={k:f(v) for k,v in e.items()})
json.dump(P,open('anim/plan.json','w'),indent=0)
print({k:round(v['d'],1) for k,v in P.items()},sum(v['d'] for v in P.values()))
