# Insert breathing pauses between sentences; write voice.wav + timings.json (sentence + word times)
import json, subprocess, numpy as np, soundfile as sf
SR=44100
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','voix_nicolas.mp3','-ac','1','-ar',str(SR),'raw.wav'],check=True)
x,_=sf.read('raw.wav',dtype='float32')
d=json.load(open('voix_nicolas.json')); t=d['text']; a=d['al']
cs,ce=a['character_start_times_seconds'],a['character_end_times_seconds']
lines=json.load(open('script.json'))
LEAD=0.6; GAPS=[0.55,0.7,0.45,0.5,0.35,0.8,0.5,0.75]
out=[np.zeros(int(LEAD*SR),np.float32)]; cur=LEAD; pos=0; res=[]
bounds=[]
for l in lines:
    i=t.index(l,pos); j=i+len(l)-1; bounds.append((i,j)); pos=j
for k,(i,j) in enumerate(bounds):
    s=cs[i]; e=ce[j]
    s0 = s if k==0 else (ce[bounds[k-1][1]]+s)/2
    e1 = ce[j]+0.12 if k==len(bounds)-1 else (e+cs[bounds[k+1][0]])/2
    seg=x[int(s0*SR):int(e1*SR)]
    off=cur-s0
    words=[]; w0=None
    for c in range(i,j+1):
        if t[c]!=' ' and w0 is None: w0=c
        if (t[c]==' ' or c==j) and w0 is not None:
            we=c if t[c]!=' ' else c-1
            words.append((round(cs[w0]+off,3),round(ce[we]+off,3),t[w0:we+1])); w0=None
    res.append(dict(text=lines[k],start=round(s+off,3),end=round(e+off,3),words=words))
    out.append(seg); cur+=len(seg)/SR
    if k<len(GAPS): out.append(np.zeros(int(GAPS[k]*SR),np.float32)); cur+=GAPS[k]
y=np.concatenate(out+[np.zeros(int(2.5*SR),np.float32)])
sf.write('voice.wav',y,SR); json.dump(res,open('timings.json','w'),ensure_ascii=False,indent=0)
for r in res: print(f"{r['start']:6.2f}-{r['end']:6.2f} {r['text'][:50]}")
print('total',len(y)/SR)
