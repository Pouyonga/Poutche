# Assemble les prises -> voix.wav, lignes.json, film/timing.js (LG, DUREE, BOU, MOTS), sous_titres.srt. Mots calés sur l'alignement donné par ElevenLabs.
import json,re,subprocess,os,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor as TP
from texte import TXT
SR=48000;n=SR//100;PRISE={}
def ff(x,*a):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error',*a],input=x,capture_output=True).stdout,np.float32).astype(float)
def env(y):return np.array([np.sqrt((y[j:j+n]**2).mean()) for j in range(0,len(y)-n,n)])
def scene(a):
    nom,s=a;f=f'voix/{nom}_{PRISE.get(nom,"a")}';x=ff(None,'-i',f+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-');d=json.load(open(f+'.json'));al=d['alignment'];ch,c0,c1=al['characters'],al['character_start_times_seconds'],al['character_end_times_seconds'];R=[]
    for i,(q,txt,ap) in enumerate(s):
        g=[v for v in d['voice_segments'] if v['dialogue_input_index']==i];t0,t1=min(v['start_time_seconds'] for v in g),max(v['end_time_seconds'] for v in g);a0,a1=min(v['character_start_index'] for v in g),max(v['character_end_index'] for v in g)
        mots=[];w='';b=None;cro=0
        for k in range(a0,a1+1):
            c=ch[k] if k<a1 else ' '
            if c=='[':cro=1
            if cro:
                if c==']':cro=0
                continue
            if c.isspace():
                if w:
                    if mots and not re.search(r'\w',w):mots[-1][2]+=' '+w
                    elif re.search(r'\w',w):mots.append([b,e,w])
                w=''
            else:
                if not w:b=c0[k]
                w+=c;e=c1[k]
        y=x[int(t0*SR):int(t1*SR)];E=env(y);v=E>np.percentile(E,97)*.045;v=np.convolve(v,np.ones(9),'same')>0;ix=np.where(v)[0];mx=.62
        seg=[];j=ix[0]
        while j<=ix[-1]:
            j2=j
            while j2<=ix[-1] and v[j2]==v[j]:j2+=1
            seg.append((j,j2) if v[j] or (j2-j)/100<=mx else (j,j+int(mx*100)));j=j2
        T=1.06 if q=='CONTEUR' else 1.02
        def carte(t):   # temps de la prise -> temps monté
            t=(t-t0)*100;o=0
            for A,Z in seg:
                if t<A:break
                o+=min(t,Z)-A
            return o/100/T
        z=np.concatenate([y[A*n:Z*n]*np.minimum(1,np.minimum(np.arange((Z-A)*n)/240,np.arange((Z-A)*n)[::-1]/240)) for A,Z in seg])
        z=ff(z.astype(np.float32).tobytes(),'-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={T}','-f','f32le','-');ac=env(z);z=z*10**(-19/20)/np.sqrt((ac[ac>ac.max()*.1]**2).mean());z=np.tanh(z*1.15)/1.15
        R.append((f'{nom}.{i}',q,re.sub(r'\[[^\]]*\]\s*','',txt).strip(),ap,z,[[carte(p),carte(r),w] for p,r,w in mots]))
    return R
# respirations en plus (s) : images sans parole
EX={'accroche.2':1.6,'maison.1':1.2,'regle.1':3,'suspects.0':1.5,'suspects.1':1.5,'assiette.0':1.5,'assiette.1':2.5,'conseil.2':1,'piege.0':1.5,'piege.1':3.5,'piege.2':4,'poursuite.0':3.5,'poursuite.1':3.5,'cabane.0':1,'verite.0':1,'verite.1':1.5,'mains.2':1,'mains.3':1.5,'mort.2':2.5,'mort.7':1.5,'mort.8':2,'cle.1':2,'chat.0':1.5,'fin.0':4}
EX={**{s[0]+'.'+str(len(s[1])-1):1.1 for s in TXT},**EX}
out=[np.zeros(int(.5*SR))];cur=.5;L=[]
with TP(4) as ex:S=list(ex.map(scene,TXT))
for s in S:
    for k,q,txt,ap,z,m in s:
        ap+=EX.get(k,0)
        d=len(z)/SR;L.append(dict(id=k,qui=q,debut=round(cur,3),fin=round(cur+d,3),texte=txt,mots=[[round(cur+a,3),round(cur+max(b,a+.05),3),w] for a,b,w in m]));out+=[z,np.zeros(int(ap*SR))];cur+=d+int(ap*SR)/SR
y=np.concatenate(out);sf.write('voix.wav',y,SR);json.dump(L,open('lignes.json','w'),ensure_ascii=False,indent=0)
ts=lambda s:f"{int(s//3600):02}:{int(s%3600//60):02}:{int(s%60):02},{int(round(s%1*1000))%1000:03}"
bl=[]
for l in L:
    c=[];P=[]
    for w in l['mots']:
        c.append(w);t=' '.join(k[2] for k in c)
        if (len(t)>24 and w[2][-1] in '.!?…') or len(t)>62 or (len(t)>44 and w[2][-1]==','):P.append(c);c=[]
    if c:
        if P and len(' '.join(k[2] for k in c))<14:P[-1]+=c
        else:P.append(c)
    bl+=[(l,k,j==0) for j,k in enumerate(P)]
with open('sous_titres.srt','w') as f:
    for k,(l,c,pr) in enumerate(bl):
        t=('– ' if l['qui']!='CONTEUR' and pr else '')+' '.join(w[2] for w in c)
        if len(t)>42:
            p=min((i for i,h in enumerate(t[:-1]) if h==' ' and t[i+1] not in '?!»:…' and t[i-1]!='«'),key=lambda i:abs(i-len(t)/2));t=t[:p]+'\n'+t[p+1:]
        fin=c[-1][1]+.35
        if k+1<len(bl):fin=min(fin,bl[k+1][1][0][0]-.04)
        f.write(f"{k+1}\n{ts(c[0][0])} --> {ts(max(fin,c[0][0]+.8))}\n{t}\n\n")
E=env(np.concatenate([y,np.zeros(SR)]));ev=[]
for i in range(int(cur*25)+1):
    t=i/25;l=next((l for l in L if l['debut']<=t<=l['fin'] and l['qui']!='CONTEUR'),None);ev.append(float(E[int(t*100):int(t*100)+5].mean()) if l else 0)
ev=np.clip(np.array(ev)/np.percentile([v for v in ev if v>.005],90),0,1)**.8
J=lambda o:json.dumps(o,ensure_ascii=False)
open('film/timing.js','w').write('window.LG='+J({l['id']:[l['debut'],l['fin'],l['qui']] for l in L})+f';window.DUREE={round(cur,2)};window.BOU='+J([round(float(v),2) for v in ev])+';const MOTS='+J({l['id']:l['mots'] for l in L})+';')
print('DURÉE',round(cur,2),int(cur//60),round(cur%60))
for l in L:print(l['id'],l['qui'][:4],l['debut'],l['fin'],l['texte'][:60],'|',l['mots'][0][2],l['mots'][-1][2])
