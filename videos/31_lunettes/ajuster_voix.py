# Après voix.py : replace les guillemets fermants, et ramène à 0,75 s (1 s avant un chapitre) les silences trop longs.
import json,numpy as np,soundfile as sf
T=json.load(open('timings.json'));y,sr=sf.read('voice.wav')
for a,b in zip(T,T[1:]):
    if b['text'].startswith('»'):
        b['text']=b['text'][1:].strip();a['text']+=' »';w=b['words'][0]
        if w[2]=='»': b['words'].pop(0)
        else: w[2]=w[2].lstrip('» ')
        b['start']=b['words'][0][0]
W=[w for s in T for w in s['words']];cuts=[]
for a,b in zip(W,W[1:]):
    g=b[0]-a[1]
    if g>1.05: cuts.append((a[1]+.5,b[0]-.4));print('silence',round(a[1],1),a[2],round(g,2))
def m(t): return round(t-sum(min(max(t-c,0),d-c) for c,d in cuts),3)
keep=[];p=0
for c,d in cuts: keep.append(y[int(p*sr):int(c*sr)]);p=d
keep.append(y[int(p*sr):])
n=int(.012*sr)
for k in keep[:-1]: k[-n:]*=np.linspace(1,0,n)
for k in keep[1:]: k[:n]*=np.linspace(0,1,n)
sf.write('voice.wav',np.concatenate(keep),sr)
for s in T:
    s['words']=[[m(a),m(b),w] for a,b,w in s['words']];s['start']=s['words'][0][0];s['end']=s['words'][-1][1]
json.dump(T,open('timings.json','w'),ensure_ascii=False,indent=0);print(round(sum(map(len,keep))/sr,1),'s')
