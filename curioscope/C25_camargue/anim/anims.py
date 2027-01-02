# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T)
A=dict(
 ouvre=(0,'s3',dict(r='s2-0.1',g='s2/w:Grande-Motte-0.3',n='s2/w:huit-0.35')),
 vol=('s3','s4',dict(s='s3/w:Saintes-Maries-0.1')),
 saintes=('s4','s7',dict(q='s4/w:quarante-0.1',r='s5',n='s6-0.1')),
 question=('s7','s8',dict(v='s7/w:vide-0.5',g='s7/w:Grande-Motte-0.3',k='s7/w:trente-0.1')),
 parc=('s8','s11',dict(d='s9',a='s10',v='s10/w:vide-0.3')),
 essais=('s11','s12',dict(v='s11/w:vivre-0.1',c='s11/w:cultiver-0.1',s='s11/w:vendre-0.1')),
 jeu=('s12','s18',dict(m='s13',a='s14',b='s15',c='s16',t='s17',x='s17/w:secondes')),
 rate=('s18','s20',dict(e='s19/w:pieds-0.3')),
 profil=('s20','s24',dict(g='s20/w:altitudes-0.5',r='s21/w:deux-0.1',m='s22/w:moins-0.1',v='s23/w:zéro-0.4')),
 assiette=('s24','s27',dict(b='s24/w:boue-0.3',t='s25/w:trottoir-0.2',d='s26',a='s26/w:assiette-0.2')),
 plage=('s27','s31',dict(m='s28',g='s28/w:grignote-0.3',w='s29',a='s29/w:A-0.1',p='s30')),
 bilan=('s35','s36',dict(x='s35/w:difficile-0.1')),
 digues=('s36','s41',dict(m='s37+0.1',r='s38/w:digues-0.3',a='s39/w:labri-0.1')),
 sel=('s42','s49',dict(n='s42/w:salée-0.3',c='s43/w:crues-0.2',p='s44',o='s45/w:soleil-0.2',s='s47/w:remonte-0.3',r='s47/w:pousse-0.5')),
 vigne=('s52','s55',dict(i='s53/w:phylloxéra-0.1',w='s54/w:lhiver-0.1',n='s54/w:noie-0.1')),
 domaines=('s59','s62',dict(c='s59/w:coûte-0.1',p='s60',g='s61/w:très-0.1')),
 saline=('s70','s72',dict(v='s70/w:marais-0.1',h='s71')),
 voisins=('s73','s79',dict(n='s74',v='s74/w:douce',s='s75',e='s76/w:seul-0.1',d='s78/w:diluer-0.2')),
 mission=('s89','s94',dict(e='s91/w:filent-0.1',m='s93')),
 pilote=('s94','s98',dict(s='s95',m='s96',e='s97')),
 quiz=('s101','s109',dict(d='s102',c='s104/w:droite+0.5',r='s105',h='s106/w:champs-0.2')),
 chantier=('s109','s113',dict(d='s110',r='s111',p='s112')),
 limite=('s123','s131',dict(q='s124+0.1',z='s126-0.3',p='s126/w:Port-Camargue-0.1',s='s127/w:Saintes-Maries-0.2',l='s128')),
 fos=('s131','s135',dict(f='s132',v='s133',a='s133/w:pétroliers-0.2')),
 trois=('s135','s145',dict(g='s136',u='s137',c='s138',q='s139',v='s140',k='s144')),
 tue=('s164','s166',dict(l='s165')),
 vent=('s166','s169',dict(p='s167/w:vent-0.2',k='s167/w:trente-0.1',q='s168')),
 crues=('s178','s182-0.2',dict(a='s179',b='s180',c='s181')),
 creux=('s184','s186',dict(c='s184')),
 fin=('s190','s193:fin+0.9',dict(k='s191/w:trente-0.1',g='s192/w:choisi-0.1',c='s193/w:gardé-0.1')),
)
P={}
for n,(a,b,e) in A.items():
    t0=R(a);P[n]=dict(t0=t0,d=round(R(b)-t0+.3,3),e={k:round(R(v)-t0,3) for k,v in e.items()})
json.dump(P,open('anim/plan.json','w'),indent=0);print({k:round(v['d'],1) for k,v in P.items()})
