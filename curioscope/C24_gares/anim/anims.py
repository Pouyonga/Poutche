# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T)
A=dict(
 course=(0,'s3',dict(h='s1/w:huit',p='s2/w:porte',q='s2/w:sept')),
 question=('s6','s7',dict(m='s6/w:mentaient')),
 choix=('s7','s11',dict(t='s8',r='s9',p='s9/w:pas',d='s10')),
 promesse=('s11','s13',dict(m='s11/w:manque')),
 trois=('s13','s17',dict(r='s14',d='s15',x='s15/w:part',t='s16')),
 comptepas=('s23','s24',dict(c='s23/w:compte')),
 coupe=('s24','s27',dict(d='s24/w:vrai',p='s24/w:façade',r='s25/w:retarde',m='s26/w:ment',s='s26/w:train')),
 midis=('s31','s35',dict(n='s32/w:Nice',p='s33/w:Paris',b='s34/w:Brest')),
 lignes=('s36','s38',dict(h='s37/w:lheure')),
 brest=('s38','s48',dict(c='s40',g='s41',q='s42',u='s43',r='s44',s='s45',a='s46/w:midi',v='s46/w:parti',n='s47',j='s47/w:déjeuner')),
 deux=('s48','s50',dict(v='s48/w:ville',p='s48/w:Paris',b='s49')),
 loi91=('s50','s56',dict(c='s51',n='s52',m='s54')),
 jambes=('s61','s63',dict(j='s62/w:donner',a='s62/w:voyageurs')),
 reveil=('s63','s69',dict(a='s63/w:avancé',g='s64',d='s65',i='s66',r='s68')),
 accelere=('s72','s73',dict(h='s72/w:vois',a='s72/w:accélères')),
 rouen=('s77','s84',dict(c='s78/w:cinq',l='s79',r='s80/w:Rouen',s='s81/w:lheure',m='s83/w:Marseille',i='s83/w:Lille',b='s83/w:Brest',h='s83/w:partait')),
 trou=('s88','s95',dict(e='s88/w:enlève',v='s89',m='s91',c='s92',g='s93')),
 meridien=('s95-0.6','s98',dict(n='s95/w:neuf',e='s96',s='s97')),
 projets=('s101','s106',dict(g='s101/w:Grinitch',x='s102',a='s103',v='s104/w:votent',s='s105',t='s105/w:treize')),
 ondes=('s107','s110',dict(r='s107/w:radio',p='s108',g='s109')),
 lourdes=('s111','s113',dict(l='s111/w:Lourdes')),
 reste=('s113','s118',dict(n='s114/w:neuf',c='s115/w:cinq',q='s115/w:quatre',v='s116')),
 nuit=('s121','s136',dict(a=0,r0=0,stop='s121/w:arrête',tic='s123:fin+0.45',pas=0,fin2='s126/w:arrête',q4='s128',tic2='s132:fin+0.5',pas2=0,rep='s133/w:repartent',m3='s133',nf='s134',qt='s134/w:quatre',cinq='s135')),
 guichet=('s131','s132:fin+0.1',dict(m='s132')),
 recommence=('s138','s145',dict(c='s139',h='s140/w:huit',p='s141/w:porte',q='s142/w:huit',o='s143',x='s144')),
 sept=('s147','s150',dict(h='s147/w:huit',a='s148/w:sept',s='s149')),
 attend=('s151','s152:fin+1.6',dict(m='s152')),
)
P={}
for n,(a,b,e) in A.items():
    t0=R(a);P[n]=dict(t0=t0,d=round(R(b)-t0+.45,3),e={k:round(R(v)-t0,3) for k,v in e.items() if v!=0})
P['nuit']['e'].update(a=0,r0=0,pas=1.0,pas2=1.0)
N=P['nuit'];t0=R('s132:fin+0.1');P['nuit2']=dict(t0=t0,d=round(R('s136')-t0+.45,3),e=dict(N['e'],t0=round(t0-N['t0'],3)))  # même scène, plus serrée
json.dump(P,open('anim/plan.json','w'),indent=0)
print({k:round(v['d'],1) for k,v in P.items()},sum(v['d'] for v in P.values()))
