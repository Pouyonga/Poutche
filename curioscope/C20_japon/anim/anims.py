# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T)
A=dict(
 achats=('s5','s6',dict(a='s5/w:Tokyo',o='s5/w:Osaka')),
 seisme=('s74','s76',dict(s='s74/w:séisme',c='s75')),
 pont=('s1-0.6','s2',dict(p='s1/w:plus')),
 ile=('s9','s11',dict(i='s9/w:île',r='s9/w:réglé',q='s10')),
 hertz=('s20','s27',dict(p='s21/w:Paris',d='s21/w:Dakar',a='s21/w:Abidjan',t='s22/w:Tokyo',o='s23/w:Osaka',h='s24/w:Tahiti',m='s25/w:deux',b='s26')),
 transfo=('s28','s31',dict(c='s29:fin',s='s30:fin')),
 compte=('s35','s39',dict(d='s35/w:horloges',m='s36',c='s37/w:comptant',f='s38')),
 horloges=('s39','s49',dict(x='s48/w:calcul',d='s40',p='s41+0.5',u='s42',w='s43',o='s44',z='s45',j='s46',k='s47')),
 levier=('s51','s54',dict(s='s52',c='s52/w:cinquante',p='s53',b='s53/w:bascules')),
 four=('s55/w:fours','s58',dict(f='s55/w:fours',r='s55/w:six',q='s55/w:retard')),
 desordre=('s60','s64',dict(o='s61',t='s62',v='s62/w:vingtcinq',c='s63')),
 reseaux=('s64','s68',dict(a='s64/w:allemandes',b='s64/w:américaines',g='s65',c='s66',k='s66/w:cinq',q='s67/w:qui')),
 zigzag=('s68','s70',dict(z='s69/w:vraie')),
 poteaux=('s70/w:poteau','s72',dict(s='s71')),
 converti=('s79','s82',dict(b='s80',c='s81/w:converti')),
 verres=('s82','s86',dict(m='s83',p='s84',v='s85')),
 quartiers=('s86','s90',dict(d='s87/w:délestage',j='s88',h='s88',c='s89')),
 boutons=('s90','s96',dict(a='s92',b='s93',c='s94',q='s95')),
 rameurs=('s96','s100',dict(a='s97/w:cinquante',b='s97/w:soixante',t='s98',c='s98/w:sécurités',m='s99')),
 train=('s101','s104',dict(b='s102/w:soixante',c='s103')),
 debit=('s105','s111',dict(d='s106',t='s107',p='s109',n='s110/w:novembre')),
 bouton3=('s111','s114',dict(p='s113')),
 kyushu=('s114','s122',dict(d='s116',p='s117',f='s119',x='s120')),
 payer=('s118','s119',dict(a='s118/w:compagnie',b='s118/w:usines',c='s118/w:mines',d='s118/w:lÉtat')),
 plan46=('s125','s131',dict(u='s128/w:rythme',x='s129')),
 manque=('s131','s135',dict(m='s132',a='s132/w:largent',b='s132/w:matériel',c='s132/w:bras')),
 usines=('s135','s138',dict(b='s137')),
 facture=('s141','s146',dict(e='s142/w:cinquantehuit',h='s143',c='s144/w:compagnies',u='s145',m='s145/w:maisons')),
 quarante=('s146','s147',dict(q='s146/w:quarante')),
 reponse=('s148','s151',dict(m='s148/w:moins',n='s149',b='s150',t='s150/w:branché')),
 retour=('s153/w:mairie','s156',dict(h='s155')),
)
P={}
for n,(a,b,e) in A.items():
    t0=R(a);P[n]=dict(t0=t0,d=round(R(b)-t0+.45,3),e={k:round(R(v)-t0,3) for k,v in e.items()})
json.dump(P,open('anim/plan.json','w'),indent=0)
print({k:round(v['d'],1) for k,v in P.items()},sum(v['d'] for v in P.values()))
