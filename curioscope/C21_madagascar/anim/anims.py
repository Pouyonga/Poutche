# instants des animations, calés sur la voix -> anim/plan.json
import sys,json;sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T)
A=dict(
 telo=(0,'s3',dict(q='s1',m='s2')),
 traversee=('s6','s8',dict(i='s7')),
 placard=('s11','s13',dict(p='s12/w:placard')),
 soleil=('s13','s19',dict(o='s14/w:lœil',a='s15',j='s15/w:jour',q='s16',d='s16/w:lœil',s='s17',g='s18',p='s18/w:poche')),
 colonnes=('s26','s31',dict(b='s27',g='s28',d='s29',r='s30')),
 vato=('s31-0.3','s32-0.3',dict(v='s31/w:vatou')),volana=('s32-0.3','s33-0.3',dict(v='s32/w:voulana')),lanitra=('s33-0.3','s34-0.3',dict(v='s33/w:lanitch')),
 chiffres=('s34-0.3','s36',dict(a='s34/w:dimi',b='s35/w:fitou')),
 regle=('s36','s48',dict(w='s37',p='s38',h='s39/w:règle',t='s40',wa='s41/w:walou',q1='s42',va='s43',u='s44',wu='s45/w:woulou',q2='s46',vo='s47')),
 jour=('s49','s51',dict(b='s50')),
 emprunt=('s51','s54',dict(l='s52',p='s53/w:tient')),
 cousines=('s54','s58',dict(c='s54/w:cousines',j='s55',r='s57',b='s57/w:Bornéo')),
 distance=('s59','s63',dict(k='s60/w:sept',p='s61',a='s62')),
 replique=('s66','s67',dict(m='s66/w:Madagascar',g='s66/w:Ghana')),
 golfe=('s68','s70',dict(g='s68/w:mer',p='s68/w:peutêtre#2')),
 boussole=('s75','s85',dict(a='s76/w:avaratch',b='s77/w:baratt',o='s79',n='s80',v='s81',w='s81/w:mousson',x='s83')),
 sambo=('s85','s88',dict(s='s85/w:sammbou',m='s86',c='s87/w:commerce')),
 embarque=('s88','s92',dict(b='s88/w:embarqué',q='s89',r='s89/w:passagers',s='s89/w:associés',p='s91')),
 carte=('s92','s106',dict(a='s94',b='s94/w:Ammbatounndrazak',v='s94/w:vatou',c='s95',r='s96',w='s97',f='s98',q='s99',y='s102',n='s103',g='s104')),
 bantou=('s117','s118',dict(b='s117/w:bantoues')),
 poche2=('s122','s124',dict(u='s122/w:un',a='s122/w:dAfrique')),
 tatu=('s133','s136',dict(t='s134/w:tatou',p='s135')),
 apprend=('s136','s139',dict(a='s137')),
 france=('s139','s144',dict(f='s140/w:Francs',g='s140/w:germanique',w='s141/w:guerre',h='s141/w:hache',b='s141/w:bleu',l='s143',n='s143/w:latin')),
 ile=('s144','s161',dict(s='s145',p='s146/w:petit',h='s146/w:hommes',e='s150',i='s152',r='s153/w:ranou',d='s155',q='s157')),
 scenarios=('s161','s167',dict(x='s161/w:lAsie',y='s161/w:lAfrique',a='s162',m='s163/w:mélange',d='s163/w:débarqué',t='s164',l='s165',f='s166')),
 famille=('s173-0.5','s174',dict()),
 poche3=('s174','s183',dict(t='s176/w:matahari',o='s177',j='s178',i='s179',b='s180/w:jumeau',q='s181',a='s182/w:dAfrique')),
 reponse=('s186','s188',dict(m='s186/w:probablement',f='s187',z='s187/w:malgache')),
 vingt=('s188','s190',dict(v='s189')),
 telofin=('s190','s192:fin+1.5',dict(t='s191',c='s192',d='s192/w:trois')),
)
P={}
for n,(a,b,e) in A.items():
    t0=R(a);P[n]=dict(t0=t0,d=round(R(b)-t0+.45,3),e={k:round(R(v)-t0,3) for k,v in e.items()})
json.dump(P,open('anim/plan.json','w'),indent=0)
print({k:round(v['d'],1) for k,v in P.items()},sum(v['d'] for v in P.values()))
