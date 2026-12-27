# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T)
A=dict(
 ouv=(0,'s4',dict(b='s1/w:Belgique',p='s2',a='s3/w:mille')),
 question=('s5','s6',dict(s='s5/w:soixantedix',p='s5/w:septante')),
 croyance=('s6','s8',dict(s='s6/w:septante',f='s7/w:France',p='s7/w:perdu',b='s7/w:Belges')),
 pliee=('s10','s12',dict(d='s10/w:déplier',v='s10/w:village',m='s11/w:main')),
 dictee=('s12','s22',dict(b='s12/w:bout',p='s15',s='s16',x='s17',d='s18',six='s18/w:six',c='s19/w:changer',be='s20',st='s20/w:septantehuit',e1='s21/w:sept',e2='s21/w:huit',po='s21/w:pose')),
 faute=('s23','s27',dict(a='s24/w:soixante',a2='s24/w:écrivent',b='s25/w:dixhuit',b2='s25/w:écrivent',p='s26/w:soixantedixhuit',q='s26/w:piège')),
 robot=('s33','s35',dict(a='s33/w:dixun',b='s33/w:dixdeux',c='s33/w:dixtrois',d='s33/w:dixquatre',r='s34/w:robot')),
 velo=('s38','s41',dict(s='s38',r='s38/w:petites',q='s39',z='s40/w:aucun')),
 pari=('s41','s49',dict(q='s42',a='s43',b='s44',c='s45',k='s46:fin',r='s47',e='s48/w:octante',f='s48/w:huitante')),
 carte80=('s50','s52',dict(v='s50/w:Vaud',f='s50/w:Fribourg',w='s50/w:Valais',g='s51/w:Genève',q='s51/w:quatrevingts',l='s51/w:Lille')),
 dizaines=('s52','s54',dict(a='s52/w:septante',b='s52/w:quatrevingts',c='s52/w:nonante',s='s53',r='s53/w:réguliers')),
 batons=('s54','s56',dict(q='s54/w:quatre',l='s55')),
 liste=('s56','s60',dict(a='s57',a2='s57/w:cent',b='s58',b2='s58/w:cent',c='s59')),
 points=('s61/w:quinze-0.9','s64',dict(q='s61/w:quinze',c='s62',r='s63')),
 gaulois=('s64','s67',dict(g='s64/w:Gaulois',t='s65/w:tort',q='s66/w:sait',i='s66/w:linventer')),
 latin=('s72','s73',dict(s='s72/w:septante',l='s72/w:septuaginta')),
 livres=('s73','s77',dict(m='s74',s='s75',b='s75/w:bondit',r='s76/w:retombe')),
 duante=('s79/w:invente','s85',dict(v='s79/w:vingt',d='s81/w:duante',a='s82',b='s83',c='s84')),
 ticket=('s85','s87',dict(b='s86/w:duante',f='s86/w:fin')),
 depliee=('s91','s95',dict(e='s92/w:Edmond',p='s92/w:parcourt',c='s93',q='s94',s='s94/w:soixantedix')),
 carte=('s96','s105',dict(b='s97',n='s98/w:Normandie',p='s98/w:Paris',x='s98/w:Bordeaux',l='s98/w:Limoges',j='s99/w:jaune',be='s100/w:Belgique',t='s101/w:trou',v='s102/w:Vosges',fc='s102/w:FrancheComté',s='s103/w:Suisse',sa='s103/w:Savoie',ly='s103/w:Lyon',m='s104/w:Marseille',py='s104/w:Pyrénées')),
 deux=('s105','s109',dict(l='s105/w:livres',c='s105/w:carte',d='s106',r='s107/w:rare',m='s108/w:mot')),
 frontiere=('s110','s113',dict(f='s110/w:frontière',m='s111',i='s112')),
 recul=('s113','s114',dict(q='s113/w:reculer')),
 enfants=('s114','s122',dict(a='s115',b='s116',j='s117',s='s118/w:septante',e='s119',f='s120',fs='s120/w:soixantedix',d='s120/w:doute',u='s121',us='s121/w:septante')),
 clotures=('s123','s124',dict(c='s123/w:ces',e='s123/w:écoles')),
 annee=('s125','s127',dict(a='s125/w:mille',b='s126')),
 colonnes=('s128','s131',dict(a='s128/w:soixantedix',b='s128/w:quatrevingts',c='s128/w:quatrevingtdix',s='s129',d='s129/w:septante',e='s129/w:octante',f='s129/w:nonante',o='s130')),
 afrique=('s132','s133/w:Constitution',dict(s='s133/w:Sénégal')),
 conclusion=('s135','s137',dict(s='s135/w:soixantedix',e='s136/w:lécole',v='s136/w:villages')),
 rentree=('s139','s140',dict(r='s139/w:rechercher',d='s139/w:débuter')),
 nombre=('s143','s147',dict(n='s143/w:nombre',a='s144',b='s145',m='s146/w:maître')),
 fin=('s147','s148:fin+5',dict(n='s147/w:nombre',e='s148/w:lécole')),
)
P={}
for n,(a,b,e) in A.items():
    t0=R(a);P[n]=dict(t0=t0,d=round(R(b)-t0+.45,3),e={k:round(R(v)-t0,3) for k,v in e.items()})
json.dump(P,open('anim/plan.json','w'),indent=0)
print({k:round(v['d'],1) for k,v in P.items()},round(sum(v['d'] for v in P.values())))
