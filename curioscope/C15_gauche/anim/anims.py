# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T)
A=dict(
 ouverture=('s2','s6',dict(n='s3',f='s4',a='s4/w:mille',q='s5',g='s5/w:gauche')),
 voisins=('s10','s12',dict(d='s10/w:Allemagne',b='s10/w:Belgique',e='s10/w:Espagne',s='s10/w:Suisse',r='s10/w:droite',f='s11')),
 jeu=('s18','s30',dict(g='s20/w:gauche',m='s21/w:maintenant',f='s23',s='s24/w:sortir',o='s25',a='s27',v='s29/w:vois')),
 bascule=('s37/w:faire','s39',dict(v='s37/w:voitures',c='s37/w:charrettes',h='s37/w:chevaux',q='s38')),
 cocher=('s41','s44',dict(f='s42',d='s43',p='s43/w:pas')),
 bazar=('s56','s59',dict(g='s58')),
 train=('s64','s68',dict(g='s64/w:gauche')),
 demo=('s77','s84',dict(v='s78',f='s79',t='s80',r='s81/w:restée',d='s83/w:déporter')),
 vote=('s85','s89',dict(q='s87',u='s88')),
 baudry=('s89/w:cas','s93',dict(p='s91',q='s92')),
 ghana=('s95','s98',dict(a='s96',g='s96/w:gauche',c='s97/w:Côte',t='s97/w:Togo',b='s97/w:Burkina',d='s97/w:droite')),
 aflao=('s98','s101',dict(g='s99',b='s100/w:pays')),
 pousse=('s114','s119',dict(v='s115/w:pousser',n='s116',m='s116/w:majorité',p='s118/w:pousse')),
 reprends=('s119','s123',dict(d='s120/w:doubles',s='s121',v='s122')),
 cases=('s138','s142',dict(l='s139',n='s141/w:disent')),
 trafic=('s50','s54',dict(t='s51',a='s51/w:soixantecinq',b='s52',c='s53/w:huit')),
 taxis=('s71','s76',dict(b='s72',p='s74/w:bat',g='s75/w:larrangent')),
 place=('s68','s69',{}),
 enfin=('s151','s153',dict(f='s152/w:bouger')),
 deplace=('s126','s127',dict(p='s126/w:exemple')),
 legendes=('s59','s60',dict(o='s59',c='s59/w:chevaliers',n='s59/w:Napoléon')),
 cheval=('s144','s145',{}),
 siege=('s156','s157',dict(s='s156/w:siège')),
)
P={}
for n,(a,b,e) in A.items():
    t0=R(a);P[n]=dict(t0=t0,d=round(R(b)-t0+.45,3),e={k:round(R(v)-t0,3) for k,v in e.items()})
json.dump(P,open('anim/plan.json','w'),indent=0)
print({k:round(v['d'],1) for k,v in P.items()},sum(v['d'] for v in P.values()))
