# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T)
A=dict(
 trou=('s0','s1',dict(afr='s0/w:lAfrique')),
 quatorze=('s1/w:environ','s2',{}),
 algerie=('s2','s3',{}),
 morph=('s8','s11',dict(m='s9')),
 voyage=('s27','s33',dict(cut='s27/w:découpe',go='s28/w:glisser',fin='s29',fond='s30',seize='s32/w:seize')),
 algerie2=('s33','s34',{}),
 duel1=('s37','s42',dict(b='s38',rev='s39',map='s41')),
 duel2=('s42','s46',dict(b='s43',rev='s44',map='s45')),
 duel3=('s46','s50',dict(b='s47',rev='s48',map='s49+2')),
 remplit=('s50','s57',dict(us='s51/w:États-Unis',ch='s52',ind='s53',ue='s54',reste='s56')),
 paires=('s57','s63',dict(a='s58',b='s60',c='s62',c2='s62/w:quatre')),
 ballons=('s66','s69',dict(m='s67')),
 cap=('s78','s82',dict(trait='s78/w:traces',angle='s78/w:mesures',go='s80',fin='s81')),
 courbe=('s82','s84',dict(c='s82/w:ton')),
 etire=('s84','s86',dict(m='s84/w:étirer')),
 peau=('s98','s102',dict(d='s99',e='s100',f='s101')),
 pole=('s107','s111',dict(m='s108')),
 peters=('s118','s120',dict(m='s118+0.8')),
 peters2=('s121','s124',{}),
 equal=('s127','s129',dict(m='s127+0.3')),
 togo=('s134','s136',dict(f='s135')),
 route=('s139','s142',dict(a='s139/w:Lomé',b='s140',c='s141')),
 eckert=('s177','s179',dict(m='s178')),
 classe=('s183','s184',{}),
 declic=('s188','s192',dict(p='s189',r='s190',clac='s191/w:gonflé')),
)
P={}
for n,(a,b,e) in A.items():
    t0=0 if a=='s0' else R(a);P[n]=dict(t0=t0,d=round(R(b)-t0+.45,3),e={k:round(R(v)-t0,3) for k,v in e.items()})
json.dump(P,open('anim/plan.json','w'),indent=0)
print({k:(round(v['t0'],1),round(v['d'],1)) for k,v in P.items()},sum(v['d'] for v in P.values()))
