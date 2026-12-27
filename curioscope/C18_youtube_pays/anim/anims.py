# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T)
A=dict(
 ouv=('s0','s6',dict(g='s1/w:Groenland',d='s2',m='s3',r='s4',mo='s4/w:Moldavie',mn='s4/w:Monténégro',v='s5')),
 allume=('s6','s7',{}),
 motif=('s13','s16',dict(m='s14',g='s15')),
 jeu1=('s19','s21',dict(b='s19/w:Côte',r='s20')),
 jeu2=('s23','s26',dict(a='s24',b='s24/w:Maurice',r='s25')),
 jeu3=('s26','s29',dict(a='s27',b='s27/w:Saint',r='s28')),
 diego=('s34','s37',dict(r='s35',l='s36')),
 ext1=('s45','s52',dict(o='s46',al='s47',et='s48',p='s49',c='s50',h='s50/w:Haïti',a='s51')),
 ext2=('s52','s60',dict(tg='s53',bj='s54',cm='s55',ga='s56',co='s57',mg='s58',q='s59')),
 ext3=('s60','s66',dict(al='s61/w:LAlbanie',an='s61/w:Andorre',sm='s61/w:Saint',mc='s62/w:Monaco',n='s63',h='s64',g='s65/w:Groenland')),
 cote=('s69','s71',dict(c='s69/w:Chine',i='s69/w:Iran',m='s70')),
 taille=('s73','s78',dict(n='s74',v='s75',e='s76',o='s77')),
 trous=('s97','s100',dict(n='s97/w:cent',a='s98',e='s99/w:moins')),
 rallume=('s103','s106',dict(o='s104',d='s105/w:août',g='s105/w:Ghana',n='s105/w:Nigeria',s='s105/w:Sénégal',u='s105/w:lOuganda')),
 rallume2=('s107','s108',dict(t='s107/w:Tanzanie',z='s107/w:Zimbabwe')),
 sup=('s116','s123',dict(p='s117/w:perce',c='s117/w:pose',n='s118/w:cent',m='s118/w:même',o='s119',z='s120',b='s121/w:Biélorussie',g='s121/w:Papouasie')),
 cherche=('s129','s133',dict(a='s130/w:Allemagne',n='s131')),
 vingt=('s133','s139',dict(n='s134',r='s135',v='s136/w:vingthuit',q='s137',i='s138')),
 fils=('s139','s143',dict(n='s140',r='s141',o='s142')),
 fete=('s143','s147',dict(c='s143/w:cousin',m='s144',p='s145',o='s146')),
 jersey=('s149','s153',dict(j='s149/w:Jersey',d='s150/w:Couronne',u='s151',n='s152/w:non')),
 synth=('s155','s159',dict(d='s156',v='s157')),
 fin=('s160','s163',dict(mo='s161/w:Moldavie',mn='s161/w:Monténégro',m='s162')),
 voisin=('s163','s164+99',{}),
)
fin=T[-1]['end']+.9
P={}
for n,(a,b,e) in A.items():
    t0=R(a);t1=fin if b.endswith('+99') else R(b);P[n]=dict(t0=t0,d=round(t1-t0+.45,3),e={k:round(R(v)-t0,3) for k,v in e.items()})
json.dump(P,open('anim/plan.json','w'),indent=0)
print({k:round(v['d'],1) for k,v in P.items()},sum(v['d'] for v in P.values()))
