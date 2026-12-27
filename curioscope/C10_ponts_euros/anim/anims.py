# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T)
A=dict(
 ouverture=('s0','s1/w:caché',dict(v='s0/w:Venise',p='s1/w:mille')),
 refaire=('s3','s4',dict(r='s3/w:refaire')),
 question=('s4','s5',dict(f='s4/w:faux')),
 cinq=('s5','s7',dict(a='s5/w:journaliste',i='s6/w:même')),
 sept_a=('s10','s12-0.3',dict(a='s10',s='s11')),
 billet=('s12','s17',dict(p='s13/w:porte',d='s14/w:pont',n='s15/w:nom',r='s16')),
 jeu=('s46','s54',dict(g='s47',d='s48',m='s49/w:manque',c='s51',r='s52')),
 rialto=('s65','s71',dict(t='s66/w:toit-0.2',b='s67/w:boutiques-0.3',c='s68/w:rambarde-0.3',a='s69/w:arche',p='s70/w:exactement-0.3')),
 tombent=('s71','s73',dict(n='s72/w:pont',g='s72/w:Neuilly+0.15')),
 inde=('s80','s83',dict(v='s80+0.6',i='s81',h='s82')),
 mystere=('s83','s89',dict(b='s84',s='s86',m='s88')),
 repare=('s104','s107',dict(p='s104/w:pilier',c='s105',a='s106/w:aqueduc')),
 code=('s107','s117',dict(r='s108',v=['s109','s110','s111','s112','s113','s114','s115'],x='s116/w:fabrique')),
 quiz=('s117','s126',dict(p='s118',q='s119',a='s121',b='s123',c='s124',d='s125')),
 jaloux=('s130','s141',dict(s='s131',q='s132',c='s133/w:choisis',e='s134/w:tour',b='s135/w:monument',f='s136/w:pourquoi',n='s137/w:moins',p='s138/w:piège',x='s139/w:content',y='s140')),
 spij=('s156','s158',dict(r='s156/w:Pays-Bas+0.2',s='s157')),
 sept_b=('s165','s169',dict(a='s165',s='s168/w:traverser')),
 meme=('s177','s181',dict(a='s178/w:aucun',t='s179-0.1',m='s180')),
 fin=('s194','s199',dict(a='s194/w:quitter',p='s197-0.2',m='s198')),
)
P={}
for n,(a,b,e) in A.items():
    t0=0 if a=='s0' else R(a);f=lambda v:round(R(v)-t0,3)
    P[n]=dict(t0=t0,d=round(R(b)-t0+.45,3),e={k:([f(q) for q in v] if isinstance(v,list) else f(v)) for k,v in e.items()})
P['sept_b']['e']['m']=1
json.dump(P,open('anim/plan.json','w'),indent=0)
print({k:(round(v['t0'],1),round(v['d'],1)) for k,v in P.items()},sum(v['d'] for v in P.values()))
