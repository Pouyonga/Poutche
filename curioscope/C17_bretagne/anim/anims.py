# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T)
A=dict(
 ouverture=('s0','s1',{}),
 titre=('s2','s3',dict(b='s2/w:Bretagne',g='s2/w:GrandeBretagne',q='s2/w:laquelle')),
 york=('s3','s6',dict(n='s4/w:New',c='s4/w:copie',d='s5',x='s5/w:copié')),
 pasnotre=('s7','s8',dict(p='s7/w:pas')),
 duel=('s8','s11',dict(a='s9/w:voyage',q='s10')),
 jeu=('s12','s16',dict(b='s13/w:Britannia',a='s13/w:Armorique',p='s13/w:Petite',o='s14',c='s15/w:mets+0.6')),
 armorique=('s16','s20',dict(m='s17/w:devant',c='s18',n='s19')),
 britannia=('s20','s22',dict(m='s21/w:Armorique')),
 refus=('s22','s24',dict(r='s23/w:regarde+0.5')),
 regle=('s25','s28',dict(p='s26/w:petite',n='s26/w:nôtre',i='s27/w:lIrlande')),
 irlande=('s28','s29',{}),
 lanotre=('s31','s33',dict(n='s32')),
 poete=('s34','s37',dict(a='s34/w:Anglais',p='s35',b='s35/w:Bretons',n='s36')),
 taille=('s37','s39',dict(h='s38/w:huit')),
 congo=('s40','s42',dict(b='s40/w:Brazzaville',k='s40/w:Kinshasa',m='s41')),
 jacques=('s43','s44/w:proclame',dict(r='s43/w:Jacques',s='s43/w:lÉcosse',g='s43/w:lAngleterre',u='s44/w:seul')),
 disque=('s49','s54',dict(q='s51',h='s52',r='s53')),
 deuxhymnes=('s54','s57',dict(g='s54',b='s54/w:breton',m='s56')),
 deuxhymnes2=('s57','s59',dict(g='s54',b='s54',m='s54',x='s57/w:mille',y='s58/w:Une')),
 jumeaux=('s64','s67',dict(e='s62',g='s64/w:deux',c='s66')),
 sansfleche=('s69','s72',dict(f='s71')),
 frise=('s80','s82',dict(a='s80',v='s80/w:rien',g='s80/w:trois',z='s81/w:avant')),
 cesar=('s83','s86',dict(v='s83/w:Vannes',r='s84/w:Rennes',b='s85')),
 surlile=('s88','s89',dict(c='s88/w:allé',l='s88/w:Pourtant')),
 bourges=('s89','s95',dict(d='s90/w:débarque',m='s90/w:douze',o='s93',f='s94/w:senfuit')),
 encore=('s98','s100',dict(b='s98',a='s99/w:Armorique')),
 traverse=('s102','s105',dict(d='s102/w:voir',p='s103/w:Bretons',r='s104/w:carte')),
 reponse=('s105','s108',dict(i='s105/w:lîle',m='s106',y='s107/w:copie')),
 saxons=('s110','s112',dict(s='s110/w:arrivent',c='s111/w:Cornouailles',d='s111/w:Devon',l='s111/w:deux')),
 chefs=('s114','s115',dict(n='s114/w:voisins')),
 flotte=('s116','s119',dict(f='s116/w:foule',p='s116/w:poignée',m='s118')),
 bleu=('s123','s124',dict(r='s123/w:Rennes',b='s123/w:Brest',l='s123/w:Londres')),
 llydaw=('s124','s126/w:essaie',dict(m='s125/w:autre',v='s129')),
 finale=('s127','s129',dict(e='s128/w:face')),
)
P={}
for n,(a,b,e) in A.items():
    t0=R(a);P[n]=dict(t0=t0,d=round(R(b)-t0+.45,3),e={k:round(R(v)-t0,3) for k,v in e.items()})
json.dump(P,open('anim/plan.json','w'),indent=0)
print({k:round(v['d'],1) for k,v in P.items()},sum(v['d'] for v in P.values()))
