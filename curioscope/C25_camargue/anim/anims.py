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
)
P={}
for n,(a,b,e) in A.items():
    t0=R(a);P[n]=dict(t0=t0,d=round(R(b)-t0+.3,3),e={k:round(R(v)-t0,3) for k,v in e.items()})
json.dump(P,open('anim/plan.json','w'),indent=0);print({k:round(v['d'],1) for k,v in P.items()})
