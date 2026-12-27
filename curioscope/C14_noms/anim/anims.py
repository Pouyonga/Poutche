import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));
def R(r):
    for p in ('','l','d','n','t'):   # « l'ouest » est un seul mot dans les repères
        try: return resolve(r.replace('w:','w:'+p) if isinstance(r,str) else r,T)
        except KeyError as e: er=e
    raise er
A=dict(
 ouverture=('s0','s5',dict(a='s1/w:Ndiaye',b='s2',c='s3',z='s4/w:dix')),
 mali=('s5','s7',dict(a='s6',f='s6/w:sous')),
 titre=('s7','s8',dict(a='s7',b='s7/w:Diarra',c='s7/w:Traoré',q='s7/w:partout')),
 arbre=('s8','s10/w:historien-0.2',dict(b='s9',s='s10')),
 invites=('s11-0.5','s12',dict(g='s11/w:invités')),
 lien=('s12','s15',dict(l='s12/w:lien',n='s13/w:nom',t='s14')),
 jeu=('s15','s25',dict(a='s16/w:Ndiaye',b='s16/w:Diop',c='s16/w:Kane',d='s16/w:Ba',g='s16/w:Sô',h='s16/w:Barry',r='s20/w:retournée',s='s23',o='s24/w:Sidibé')),
 paire=('s25','s27',dict(v='s26/w:voyageur')),
 pays=('s27','s30',dict(s='s28/w:Sidibé',m='s29',d='s29/w:Diallo')),
 seize=('s30','s36',dict(a='s31',f='s32',m='s32/w:Martin',n='s33',v='s35')),
 voyageur=('s40','s44',dict(e='s41',n='s43/w:Traoré')),
 portes=('s47','s52',dict(a='s48',v='s49',d='s50/w:Dembélé',k='s51/w:Koné',i='s51/w:Diarra')),
 accueil=('s56','s58',dict(o='s56/w:ouvre',l='s57')),
 route=('s59','s61',dict(h='s60/w:haoussa',a='s60/w:Touré',b='s60/w:Cissé',c='s60/w:Fofana')),
 valent=('s65','s66',dict(v='s65/w:valaient')),
 reste=('s66','s68',dict(g='s67/w:garder')),
 quatre=('s68','s70',dict(z='s69/w:naissance')),
 dixla=('s71','s73',dict(q='s72/w:viennent')),
 blanc1=('s73','s74',dict()),
 blanc2=('s75','s77',dict()),
 echo=('s81','s84',dict(a='s81',b='s82')),
 fou=('s84','s86/w:traiter',dict(c='s85')),
 cousins=('s87','s89',dict(p='s88/w:parenté')),
 couple2=('s93','s96',dict(d='s93/w:Diarra',t='s93/w:Traoré',s='s94',o='s95/w:ouvrent')),
 equiv=('s96','s100',dict(p='s97',o='s98/w:Ouédraogo',d='s99/w:Diallo')),
 rang=('s103','s105',dict(r='s103/w:rang',e='s104/w:équivalent')),
 coin=('s108','s109',dict()),
 retourne=('s109','s117',dict(n='s110/w:Ndiaye',d='s110/w:Diop',m='s111/w:Diarra',t='s111/w:Traoré',k='s112',a='s113',a2='s114',b='s115',b2='s116')),
 dixonze=('s120','s122',dict(l='s120/w:équivalent',d='s121',o='s121/w:onze')),
 rail=('s122','s130',dict(b='s123/w:Bagayoko',s='s124/w:Sissoko',f='s125',r='s126',z='s128',d='s129')),
 frontiere=('s130','s132',dict(g='s131/w:gens',p='s131/w:place')),
 tableau=('s132','s138',dict(k='s133/w:Diallo',b='s134/w:Diakité',s='s135/w:Sidibé',y='s136/w:Sangaré')),
 varie=('s142','s143',dict(v='s142/w:région')),
 colle=('s143','s145',dict(p='s144/w:papiers')),
 apostrophe=('s146/w:orthographe','s147',dict(a='s146/w:apostrophe')),
 clan=('s152','s154',dict(c='s153/w:clan')),
 dixla2=('s157','s159',dict(q='s158')),
 couronne=('s159','s165',dict(r='s160/w:Ndiadiane',c='s161',n='s162/w:aucune',v='s163')),
 fin=('s165','s170',dict(a='s166',q='s167')),
)
P={}
for n,(a,b,e) in A.items():
    t0=0 if a=='s0' else R(a);f=lambda v:round(R(v)-t0,3)
    P[n]=dict(t0=t0,d=round(R(b)-t0+.45,3),e={k:f(v) for k,v in e.items()})
json.dump(P,open('anim/plan.json','w'),indent=0)
print({k:round(v['d'],1) for k,v in P.items()},sum(v['d'] for v in P.values()))
