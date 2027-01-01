# Assemble les voix déjà enregistrées pour l'essai « jeu7 » (aucune dépense) ; écrit env7.js et son7.wav
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
L={f"{l['sc']}.{l['i']}":l for l in json.load(open('../00_test/lignes.json'))};y,sr=sf.read('../00_test/voix.wav')
pl=[('kossi','04.1',.5,.45),('ayoko1','04.2',.3,.7),('afi','05.1',.55,.75),('ayoko2','05.2',.5,1.6)];t=0;Q=[];seg=[]
for n,k,a,b in pl:
    s=y[int((L[k]['debut']-.03)*sr):int((L[k]['fin']+.05)*sr)];seg.append((t+a,s));d=t;t=round((t+a+len(s)/sr+b)*25)/25;Q.append(dict(n=n,d=d,f=t))
v=np.zeros(int(t*sr))
for a,s in seg:i=int(a*sr);v[i:i+len(s)]+=s[:len(v)-i]
E=np.array([np.sqrt((v[max(0,int((i/25-.03)*sr)):int((i/25+.04)*sr)]**2).mean()) for i in range(round(t*25))]);E=np.clip(E/np.percentile(E[E>.005],90),0,1)**.8
open('env7.js','w').write('window.PLANS7='+json.dumps(Q)+';window.ENV7='+json.dumps([round(float(x),2) for x in E]))
r=np.random.default_rng(5);n=sosfilt(butter(2,[200,1400],'band',fs=sr,output='sos'),r.standard_normal(len(v)));n*=10**(-46/20)/np.sqrt((n**2).mean());x=v*.95+n;x[-9600:]*=np.linspace(1,0,9600);sf.write('son7.wav',np.clip(x,-.97,.97),sr);print(Q)
