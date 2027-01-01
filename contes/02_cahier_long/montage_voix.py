# Assemble anciennes et nouvelles répliques -> voix.wav, lignes.json, film/timing.js, sous_titres.srt
import json,re,subprocess,os,numpy as np,soundfile as sf
from texte import TXT
SR=48000;ICI=os.path.dirname(os.path.abspath(__file__));O='../00_test/'
OL={f"{l['sc']}.{l['i']}":l for l in json.load(open(O+'lignes.json'))};OY,_=sf.read(O+'voix.wav')
# début (s) de chaque réplique suivante dans les prises, repéré à l'écoute automatique
COUPE=dict(premier_soir=[4.2,7.7,14.1],cliente=[13.6,15.75],visite=[4.4],tabouret=[13.2,14.9],portail=[18.7,20.8,24.8],feu=[19.9,25.7],aveu=[3.5,9.8,12.6],matin=[4.9],fin=[14.5])
# silence après chaque réplique ; .6 par défaut
AP={'accroche.0':.9,'accroche.1':2.2,'deuil.0':.6,'deuil.1':.45,'deuil.2':.6,'deuil.3':.7,'deuil.4':1.3,'deuil.5':1.9,'premier_soir.0':.8,'premier_soir.1':1.2,'premier_soir.2':.9,'premier_soir.3':1.8,'apprendre.0':.9,'apprendre.1':.9,'apprendre.3':1.6,
'cliente.0':1.0,'cliente.1':1.3,'cliente.2':1.9,'visite.0':.5,'visite.2':1.0,'visite.3':.9,'visite.4':1.9,'tabouret.0':1.1,'tabouret.1':.8,'tabouret.2':2.3,'chiffre.0':.9,'chiffre.1':.7,'chiffre.2':2.0,
'portail.0':1.5,'portail.1':1.0,'portail.2':.8,'portail.3':2.2,'feu.0':.6,'feu.2':.6,'feu.3':2.8,'feu.4':1.0,'feu.5':.6,'feu.6':3.4,'page.0':2.6,'page.1':1.5,'page.2':2.0,'aveu.0':.9,'aveu.1':.9,'aveu.2':1.5,'aveu.3':.8,'aveu.4':1.1,'aveu.5':.9,'aveu.6':2.8,
'matin.0':.5,'matin.1':.8,'matin.2':.7,'matin.3':1.3,'matin.4':1.9,'fin.0':1.5,'fin.1':4.5}
def dec(f):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
n=SR//100
def env(y):return np.array([np.sqrt((y[j:j+n]**2).mean()) for j in range(0,len(y)-n,n)])
def creux(e,o):  # milieu du plus long silence juste avant l'instant o
    a=max(0,int((o-1.3)*100));b=int((o+.2)*100);s=e[a:b]<np.percentile(e,97)*.05;best=(0,b);c=0
    for i,v in enumerate(list(s)+[False]):
        if v:c+=1
        else:
            if c>best[0]:best=(c,a+i-c//2)
            c=0
    print('   coupe',o,'->',best[1]/100,'silence',best[0]/100);return best[1]/100
out=[np.zeros(int(.8*SR))];cur=.8;L=[]
for nom,s in TXT:
    new=[i for i,r in enumerate(s) if r[0]=='+']
    if new:
        x=dec(f'voix/{nom}_a.mp3');e=env(x);al=json.load(open(f'voix/{nom}_a.json'))
        B=[0]+[creux(e,o) for o in COUPE.get(nom,[])]+[len(x)/SR];assert len(B)==len(new)+1,nom
    for i,r in enumerate(s):
        if r[0]=='=':
            l=OL[r[1]];q=l['qui'];z=OY[int(l['debut']*SR):int(l['fin']*SR)].copy();txt=l['texte'];mots=[[round(a-l['debut']+cur,3),round(b-l['debut']+cur,3),w] for a,b,w in l['mots']]
        else:
            q=r[1];txt=re.sub(r'\[[^\]]*\]\s*','',r[2]).strip();k=new.index(i);y=x[int(B[k]*SR):int(B[k+1]*SR)];e2=env(y);v=e2>np.percentile(e2,97)*.045;v=np.convolve(v,np.ones(9),'same')>0;ix=np.where(v)[0]
            mx=.75 if '[pause]' in r[2] or '…' in r[2] else .42;seg=[];j=ix[0]
            while j<=ix[-1]:
                j2=j
                while j2<=ix[-1] and v[j2]==v[j]:j2+=1
                seg.append((j,j2) if v[j] or (j2-j)/100<=mx else (j,j+int(mx*100)));j=j2
            z=np.concatenate([y[A*n:Z*n]*np.minimum(1,np.minimum(np.arange((Z-A)*n)/240,np.arange((Z-A)*n)[::-1]/240)) for A,Z in seg]);T=1.06 if q=='CONTEUR' else 1.04
            z=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={T}','-f','f32le','-'],input=z.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).astype(float)
            act=env(z);rr=np.sqrt((act[act>act.max()*.1]**2).mean());z*=10**(-19/20)/rr;z=np.tanh(z*1.15)/1.15
            # mots : au prorata des signes, calés sur les silences (suffisant pour sous-titres et gestes)
            W=txt.split();poids=[len(w)+(3 if w[-1] in '.?!…' else 1.5 if w[-1]==',' else .6) for w in W];c=np.cumsum([0]+poids)/sum(poids)*len(z)/SR;mots=[[round(cur+c[j],3),round(cur+c[j+1]-.02,3),w] for j,w in enumerate(W)]
        d=len(z)/SR;L.append(dict(id=f'{nom}.{i}',qui=q,debut=round(cur,3),fin=round(cur+d,3),texte=txt,mots=mots));g=AP.get(f'{nom}.{i}',.6);out+=[z,np.zeros(int(g*SR))];cur+=d+g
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
            p=min((i for i,ch in enumerate(t) if ch==' ' and not t[i+1] in '?!»:' and t[i-1]!='«'),key=lambda i:abs(i-len(t)/2));t=t[:p]+'\n'+t[p+1:]
        fin=c[-1][1]+.35
        if k+1<len(bl):fin=min(fin,bl[k+1][1][0][0]-.04)
        f.write(f"{k+1}\n{ts(c[0][0])} --> {ts(max(fin,c[0][0]+.8))}\n{t}\n\n")
E=env(np.concatenate([y,np.zeros(SR)]));ev=[]
for i in range(int(cur*25)+1):
    t=i/25;l=next((l for l in L if l['debut']<=t<=l['fin'] and l['qui']!='CONTEUR'),None);ev.append(float(E[int(t*100):int(t*100)+5].mean()) if l else 0)
ev=np.clip(np.array(ev)/np.percentile([v for v in ev if v>.005],90),0,1)**.8
os.makedirs('film',exist_ok=True);open('film/timing.js','w').write('window.LG='+json.dumps({l['id']:[l['debut'],l['fin'],l['qui']] for l in L})+f';window.DUREE={round(cur,2)};window.BOU='+json.dumps([round(float(v),2) for v in ev])+';')
print('DURÉE',round(cur,2),int(cur//60),round(cur%60))
for l in L:print(l['id'],l['qui'][:4],l['debut'],round(l['fin']-l['debut'],1))
