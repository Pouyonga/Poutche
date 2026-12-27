# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T)
J=lambda a,b,c,q,rev:dict(a=a,b=b,c=c,q=q,rev=rev)
A=dict(
 ouverture=('s0','s4',dict(b='s1',c='s2',d='s3+0.1')),
 question=('s10','s11',dict(p='s10/w:mots')),
 jeu1=('s24','s30',J('s25','s26','s27','s28','s29')),
 mousseron=('s35','s38',dict(m='s36',f='s37')),
 jeu2=('s38','s43',J('s39','s40','s41','s41:fin+0.15','s42')),
 couvrefeu=('s47-0.4','s49',dict(m='s48')),
 jeu3=('s53','s58:fin+0.2',J('s55','s56','s57','s57:fin+0.15','s58')),
 mortgage=('s59','s61',dict(c='s59/w:coupe-le',m='s59/w:mort',g='s59/w:gage',x='s60')),
 mayday=('s64','s65',dict(m='s64/w:maider+0.35')),
 retour=('s71','s74',dict(a='s71',a2='s71/w:sport',b='s72',b2='s72/w:ticket',c='s73',c2='s73/w:budget')),
 invasion=('s82','s84',dict(tr='s82/w:traverse-0.5',ha='s83/w:Hastings-0.1')),
 gw=('s89','s99',dict(f='s89/w:we-0.35',p='s90',a='s91',a2='s92',b='s93',b2='s94',c='s95',c2='s96',d='s97/w:Guillaume',d2='s98')),
 cent=('s102','s106',dict(q='s104',r='s105')),
 cent2=('s107','s108',dict(a='s107',b='s107/w:and',c='s107/w:you',d='s107/w:I')),
 avant=('s136','s139',dict(a='s136/w:poignée-0.9',b='s138-0.3')),
 deluge=('s142','s144',dict(c='s142+0.1',d='s143')),
 cartons=('s168','s173',dict(a='s169',b='s170',c='s171',d='s172')),
 conclusion=('s206','s209',dict(a='s207',b='s208')),
)
P={}
for n,(a,b,e) in A.items():
    t0=0 if a=='s0' else R(a);P[n]=dict(t0=t0,d=round(R(b)-t0+.45,3),e={k:round(R(v)-t0,3) for k,v in e.items()})
json.dump(P,open('anim/plan.json','w'),indent=0)
print({k:(round(v['t0'],1),round(v['d'],1)) for k,v in P.items()},sum(v['d'] for v in P.values()))
