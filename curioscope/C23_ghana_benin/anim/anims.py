# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T)
A=dict(
 etiquette=(0,'s2',dict(f='s0/w:empire-0.9')),
 question=('s5','s6',dict(r='s5/w:royaume')),
 erreur=('s6','s7',dict(e='s6/w:erreur')),
 indice=('s8','s10',dict(d='s8/w:décret')),
 jeu=('s10','s15',dict(l='s11/w:létiquette',p='s12/w:pays',s='s13/w:Sahara',o='s14')),
 pose=('s15','s17',dict(m='s15/w:Mauritanie',l='s15/w:Mali',b='s16/w:Burkina',i='s16/w:michemin')),
 mesure=('s17','s21',dict(g='s18/w:ruines',k='s18/w:mille')),
 varsovie=('s19','s20',{}),
 majeste=('s23','s25',dict(m='s24')),
 wagadou=('s25','s26',dict(s='s25/w:Soninkés',w='s25/w:Wagadou')),
 or_=('s26','s27',dict(e='s26/w:Espagne')),
 villes=('s29','s30',dict(v='s29/w:grande',m='s29/w:douze',d='s29/w:dizaine',r='s29/w:ville#2')),
 saut=('s32','s34',dict(s='s32/w:nom',k='s32/w:mille',d='s33/w:député',n='s33/w:voulait')),
 goldcoast=('s34','s37',dict(c='s34/w:colonie',g='s35/w:Gold',o='s35/w:Côte',v='s36')),
 akans=('s40','s42',dict(a='s40/w:peuple',q='s41/w:tous')),
 vote72=('s47','s49',dict(v='s47/w:soixante',z='s47/w:zéro',o='s48/w:lopposition')),
 debat=('s49','s53',dict(d='s50/w:député')),
 ancetres=('s56','s57',dict(p='s56/w:pays',a='s56/w:ancêtres')),
 parti=('s59','s61',dict(p='s60/w:parti')),
 urne=('s61','s63',dict(v='s61',q='s62',a='s62/w:Gold',b='s62/w:Ghana')),
 gagne=('s63','s64',dict(g='s63/w:Ghana')),
 couches=('s76','s79',dict(c='s77/w:trois',d='s78/w:décret')),
 dahomey=('s79','s80/w:palais-0.3',dict(d='s79/w:Dahomey',r='s80/w:royaume')),
 echange=('s81','s82',dict(q='s81/w:quitte',v='s81/w:celui')),
 royaumes=('s88/w:Or','s89',dict(p='s88/w:Porto-Novo',n='s88/w:Nikki')),
 jeu2=('s97','s98',dict(p='s97',o='s97')),
 benincity=('s98','s100',dict(c='s99/w:Benin',k='s99/w:trois',p='s99/w:Porto-Novo')),
 decolle=('s105','s111',dict(b='s107-0.75',c='s108',r='s109-0.55')),
 ans82=('s112','s113',dict(a='s112/w:deux')),
 efface=('s113','s114',dict(e='s113/w:lefface')),
 colle=('s117','s117/w:éviter',dict(a='s117/w:colle',d='s117/w:décolle')),
 avis=('s118','s120',dict(m='s119/w:pas')),
 golfe=('s128','s130',dict(m='s129',g='s129/w:golfe',p='s130+9')),
 mali=('s132','s135',dict(e='s133/w:empire',d='s134/w:dessus')),
 federation=('s135','s137',dict(s='s136/w:Sénégal')),
 reponse=('s138','s141',dict(a='s139/w:NKrouma',l='s139/w:lointain',b='s140/w:nom')),
 qualites=('s141','s142',dict(p='s141/w:plus',g='s141/w:glorieux')),
 devenir=('s142','s145',dict(o='s143/w:où',d='s144',v='s144/w:devenir')),
 cheztoi=('s145','fin',dict(n='s145/w:nom',c='s145/w:comment')),
)
import soundfile as sf;FIN=sf.info('voice.wav').duration
P={}
for n,(a,b,e) in A.items():
    try:t0=R(a) if a else 0;P[n]=dict(t0=t0,d=round((FIN+2 if b=='fin' else R(b))-t0+.35,3),e={k:round(R(v)-t0,3) for k,v in e.items()})
    except Exception as x:print('ERR',n,repr(x))
json.dump(P,open('anim/plan.json','w'),ensure_ascii=False,indent=0);print(len(P),round(sum(p['d'] for p in P.values())))
