# instants des animations, calés sur la voix -> anim/plan.json
import sys,json,numpy as np,soundfile as sf;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));y,sr=sf.read('voice.wav')
def R(r,b=None):
    er=None
    for p in ('','l','d','s','m','n'):
        try:
            v= resolve(r.replace('w:','w:'+p) if isinstance(r,str) else r,T)
            if b is None or v<=b+.01:return v
        except KeyError as e:er=e
    raise er or KeyError(r)
def env(a,b,n=90):
    s=y[int(a*sr):int(b*sr)];v=np.array([np.sqrt((q**2).mean()) for q in np.array_split(s,n)]);return [round(float(q),2) for q in v/v.max()]
def lui(i,j):return ('s%d'%i,'s%d'%(j+1),dict(_l=(i,j)))
A=dict(
 lui0=('s0','s2',dict(_l=(0,0))),carte0=('s3','s5',dict(q='s4',d='s4/w:ton')),titre=('s5','s6',{}),
 page1=('s6','s12',dict(a='s7',b='s8',d='s9/w:enjaler',g='s10',r='s11')),
 page2=('s14','s17',dict(m='s14/w:deuxième',g='s15',r='s16/w:roi')),
 quiz=('s18','s27',dict(u='s20',a='s22',b='s23',c='s24',d='s25',l='s26')),quiz2=('s30','s32',dict(g='s30/w:gaou',n='s31/w:naïf')),
 lui1=lui(32,33),carte1=('s42','s45',dict(n='s43',i='s44',o='s44/w:officielle',s='s44/w:soixantaine')),
 assemble=('s46','s48',dict(a='s46/w:assemblent')),lui2=lui(48,48),bras=('s49','s54',dict(b='s50/w:dioula',h='s51/w:homme',t='s52/w:ami')),
 maquis=('s55','s58',dict(m='s55',f='s56/w:forêt',r='s57')),resto=('s59','s61',dict(d='s59/w:dehors',p='s59/w:poisson',u='s59/w:musique')),
 serrure=('s64','s68',dict(p='s65/w:langage',c='s66/w:tout',s='s67/w:changer')),djor=('s69','s70',dict(d='s69/w:djor')),lui3=lui(70,71),
 djor2=('s72','s79',dict(t='s72/w:comprend',c='s74/w:nom',n='s75',k='s76',f='s77',r='s78')),
 tomb=('s79','s85',dict(a='s80',q='s81',c='s82',f='s83')),traverse=('s87','s89',dict(t='s88/w:trace')),
 annee=('s98','s102',dict(a='s99',b='s100',c='s101')),palier=('s103','s108',dict(a='s104',b='s105',n='s107/w:prouver-1')),
 bulle=('s109','s112',dict(j='s110/w:enjaille-0.2',r='s111')),porte=('s114','s118',dict(c='s116/w:comité',r='s117')),
 deux=('s122','s127',dict(a='s123',p='s124',l='s125',q='s125/w:ligne')),page3=('s127','s132',dict(p='s129/w:page',v='s129/w:vide',y='s130/w:enjoy',o='s131')),
 joie=('s136','s138',dict(j='s137')),page4=('s138','s146',dict(a='s139',b='s140',c='s141/w:enjôlement',g='s142',i='s143',o='s145/w:oublié')),
 angl=('s146','s147',dict(n='s146/w:nobles')),roi=('s150','s152',dict(p='s151')),
 chaine=('s152','s157',dict(a='s153',b='s154',c='s155/w:Abidjan',d='s156',v='s156/w:vieux')),jaille=('s162','s163',dict(j='s162/w:jaille')),
 onde1=('s164','s167',dict(i='s164/w:vrai',l='s165/w:liste',f='s166/w:phrases')),lui4=lui(167,168),
 page5=('s169','s174',dict(a='s170/w:enjablure',b='s170/w:enjaler',r='s170/w:rien',m='s171/w:mot',v='s172')),lui5=lui(175,177),
)
P={}
for n,(a,b,e) in A.items():
    t0=0 if a=='s0' else R(a);d=round(R(b)-t0+.45,3)
    if '_l' in e:
        i,j=e['_l'];v0,v1=T[i]['start'],T[j]['end'];E=dict(m=[round(w[0]-t0,3) for s in T[i:j+1] for w in s['words'] if w[2] not in('!','?')],v=env(v0,v1),v0=round(v0-t0,3),dv=(v1-v0)/90)
    else:E={k:round(R(v,R(b))-t0,3) for k,v in e.items()}
    if n=='onde1':E['v']=env(T[167]['start'],T[168]['end'],80)
    P[n]=dict(t0=t0,d=d,e=E)
json.dump(P,open('anim/plan.json','w'),indent=0);print({k:round(v['d'],1) for k,v in P.items()},round(sum(v['d'] for v in P.values())))
