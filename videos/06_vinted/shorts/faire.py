# Deux Shorts verticaux tirés de la voix de la vidéo. usage : python3 faire.py  -> S1/ et S2/ (voice.wav, timings.json, scenes.json), puis musique.py et montage.py
import json,os,re,numpy as np,soundfile as sf
T=json.load(open('../timings.json')); y,sr=sf.read('../voice.wav')
def T_(at,text,yy,size,c='blanc',w='black',**k): return dict(type='texte',at=at,text=text,pos=[540,yy],size=size,weight=w,color=c,**k)
ST=dict(type='soustitres',at=0,pos=[540,1330],size=88,max=16)
def vid(s,src,a,*e,**k): return dict(type='video',start=s,src=f'../assets/{src}.mp4',sat=.85,bri=.9,assombrir=a,elements=[*e,ST],**k)
def ph(s,src,z,c,a,*e,**k): return dict(type='photo',start=s,src=f'../assets/{src}.jpg',zoom=z,centre=c,assombrir=a,elements=[*e,ST],**k)
def doc(s,*e,**k): return dict(type='doc',start=s,src='../assets/doc_5e.png',fond='../assets/ph_siege_nuit.jpg',largeur=760,hauteur=820,dy=-230,elements=[*e,ST],**k)
VC='Source : Vinted, communiqué du 9 avril 2026'
src=lambda t:dict(type='texte',at=0,text=t,pos=[540,1500],size=30,weight='petit',color='clair',son='aucun')
C=[[.5,.5],[.505,.38]]
S={
'S1':([7,8,9,10,11,12,53,54,55,61,62,63,64],[
 vid(0,'v_tel',.15,T_('s7','Vendeur : 0 €',1120,130,'ambre')),
 vid('s9-0.15','v_couple',.3,T_('s10','Gratuit ?',1130,170,'ambre'),impact=True),
 vid('s11-0.1','v_colis',.3,T_('s11/w:paie','Quelqu’un paie.',420,120)),
 ph('s12-0.1','ph_siege_nuit',[1.0,1.35],C,.15,T_('s12/w:encaisse','à tous les coups',480,110,'ambre')),
 vid('s53-0.1','v_cadeau',.5,T_('s54/w:cinq','5 %',430,210),T_('s54/w:soixante','+ 0,70 €',650,170,'ambre'),T_('s55','payé par l’acheteur',800,72,w='bold'),src('Source : centre d’aide Vinted (en général)')),
 doc('s61-0.1',T_('s61/w:cinq','5,00 €',185,110,out='s62'),T_('s62/w:cinq','5,95 €',185,130,'ambre',out='s64-0.1'),T_('s64','+ 19 %',185,150,'ambre'),src('Capture : vinted.fr, décembre 2026'),entourer='s62'),
]),
'S2':([13,14,83,84,99,100,101,102,107,108],[
 ph(0,'ph_siege_nuit',[1.5,1.1],C,.2,T_('s13/w:dix','10,8 milliards €',480,118,'ambre'),src(VC)),
 vid('s14-0.1','v_couple',.3,T_('s14/w:gardé','Combien ?',1130,170,'ambre'),impact=True),
 vid('s83-0.1','v_colis',.45,T_('s83/w:cent','100 € échangés',430,120),T_('s84/w:dix','10 € pour Vinted',600,116,'ambre'),src(VC+' (calcul : 1,1 ÷ 10,8 Md€)')),
 ph('s99-0.1','ph_siege',[1.0,1.3],C,.55,T_('s99/w:soixante','62 millions €',480,140),T_('s99/w:soixante','de bénéfice net en 2025',610,60,w='bold',son='aucun'),src(VC)),
 ph('s101-0.1','ph_siege_nuit',[1.35,1.7],C,.5,T_('s101','Sur 100 € vendus…',430,96),T_('s102/w:cinquante','0,57 €',650,230,'ambre'),src(VC+' (calcul : 62 M€ ÷ 10,8 Md€)'),impact=True),
 vid('s107-0.1','v_femme',.35,T_('s108/w:peu','Gagner peu…',1010,120),T_('s108/w:incontourn','être partout.',1150,120,'ambre')),
])}
for n,(ids,sc) in S.items():
    os.makedirs(n,exist_ok=True); out=[np.zeros(int(.12*sr))]; cur=.12; tim=[]
    for j,i in enumerate(ids):
        s=T[i]; a=max(s['start']-.05,T[i-1]['end']+.01); suiv=T[i+1]['start']-.03; b=min(s['end']+.12,suiv) if j+1==len(ids) or ids[j+1]!=i+1 else T[i+1]['start']-.05
        if j+1<len(ids) and ids[j+1]==i+1: b=min(b,s['end']+.55)
        g=y[int(a*sr):int(b*sr)].copy(); f=int(.012*sr); g[:f]*=np.linspace(0,1,f); g[-f:]*=np.linspace(1,0,f); d=cur-a
        tim.append(dict(text=s['text'],para=s['para'],start=s['start']+d,end=s['end']+d,words=[[p+d,q+d,w] for p,q,w in s['words']]))
        out.append(g); cur+=len(g)/sr; p=.0 if j+1<len(ids) and ids[j+1]==i+1 else .22; out.append(np.zeros(int(p*sr))); cur+=p
    out.append(np.zeros(int(1.6*sr))); sf.write(n+'/voice.wav',np.concatenate(out),sr); json.dump(tim,open(n+'/timings.json','w'),ensure_ascii=False)
    m=lambda r: re.sub(r'(^|(?<=\W))s(\d+)(?=[:/+\-]|$)',lambda x:'s'+str(ids.index(int(x[2]))),r) if isinstance(r,str) else r
    def fix(o):
        for k,v in list(o.items()):
            if k in('at','out','start','entourer'): o[k]=m(v)
        for e in o.get('elements',[]): fix(e) if e is not ST else 0
    [fix(x) for x in sc]
    json.dump(dict(format=[1080,1920],fondu=.25,scenes=sc),open(n+'/scenes.json','w'),ensure_ascii=False,indent=1); print(n,round(cur+1.6,1),'s')
