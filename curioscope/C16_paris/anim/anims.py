# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T)
A=dict(
 ouverture=(0,'s5',dict(c='s1',p='s2/w:Paris',r='s4/w:surface')),
 periph=('s6','s9',dict(f='s7',n='s7/w:mille',l='s8')),
 paquet=('s9','s13',dict(q='s10',v='s11',i='s12')),
 pari=('s13','s17',dict(p='s14',t='s14/w:Toulouse',s='s15/w:surface',c='s16')),
 carres=('s17','s21',dict(z='s17/w:carrés',a='s18/w:cent',b='s20',g='s20+0.9')),
 palmares=('s22','s26',dict(n='s23/w:plus',a='s24/w:cest',c='s24/w:Camargue',s='s25')),
 lyon=('s26','s30',dict(l='s27/w:Lyon',i='s28',b='s28/w:Bordeaux',c='s29')),
 terrain=('s30','s35',dict(v='s31',q='s32',c='s33',r='s34/w:rue',o='s34/w:école',s='s34/w:bout',t='s34/w:petit')),
 deborde=('s35','s39',dict(h='s36/w:huit',g='s37',l='s38')),
 rue=('s39','s46',dict(n='s40',p='s41/w:Paris',d='s42/w:Boulogne',i='s43',h='s44/w:deux',k='s44/w:Le',w='s45',a='s45/w:Paris',b='s45/w:Boulogne')),
 porte=('s48','s51',dict(f='s49',q='s50')),
 plan=('s51','s58',dict(l='s52/w:celle',r='s53',m='s54',w='s55/w:mur',k='s55/w:long',t='s56',g='s56',y='s57/w:années')),
 octroi=('s58','s62',dict(a='s58/w:sarrête',f='s59/w:fait',v='s60',x='s61')),
 entre=('s62','s67',dict(a='s62/w:largent',g='s62/w:guerre',n='s63',m='s63/w:Montmartre',b='s63/w:Belleville',p='s63/w:Passy',v='s63/w:Vaugirard',l='s64',r='s65',k='s66/w:treize',h='s66/w:trois')),
 glacis=('s70','s72',dict(r='s71/w:règle',a='s71/w:larmée')),
 vote=('s75','s77',dict(n='s75/w:non',d='s75/w:neuf',o='s76')),
 annexion=('s77','s80',dict(d='s77/w:onze',c='s78',x='s79/w:double')),
 numeros=('s80','s84',dict(p='s81/w:beaux',t='s81/w:treizième',w='s82/w:lordre')),
 avance=('s92','s98',dict(u='s93',z='s94/w:Zone',b='s94/w:bois',v='s94/w:Vincennes',q='s95',a='s96',n='s97')),
 assis=('s98','s101',dict(p='s98+0.3',n='s99',a='s100/w:assis')),
 berlin=('s101','s104',dict(t='s102/w:treize')),
 choix=('s104','s107',dict(v='s105',s='s105/w:lÉtat',c='s106')),
 deux=('s107','s110',dict(d='s107/w:les',r='s108')),
 elus=('s113','s115',dict(v='s113/w:vraies',g='s114')),
 tuyaux=('s116','s118',dict(g='s116/w:gaz',p='s116/w:pompes',m='s117')),
 maires=('s121','s123',dict(e='s122',n='s122/w:mille')),
 decoupe=('s123','s128',dict(s='s124/w:région',v='s125',p='s126',a='s127/w:quatrevingtdouze',b='s127/w:quatrevingttreize',c='s127/w:quatrevingtquatorze')),
 metropole=('s128','s130',dict(l='s129')),
 bilan=('s130','s132',dict(m='s131',f='s132')),
 freins=('s132','s133',dict(v='s132/w:villes',s='s132/w:État')),
 retour=('s133','s136',dict(h='s134',p='s135',m='s135/w:moins')),
)
P={}
for n,(a,b,e) in A.items():
    t0=R(a);P[n]=dict(t0=t0,d=round(R(b)-t0+.45,3),e={k:round(R(v)-t0,3) for k,v in e.items()})
json.dump(P,open('anim/plan.json','w'),indent=0)
print({k:round(v['d'],1) for k,v in P.items()},sum(v['d'] for v in P.values()))
