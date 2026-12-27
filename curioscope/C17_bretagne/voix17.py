# Voix de la vidéo 17 : Victoire (ElevenLabs, graphie phonétique) + l'hymne gallois de 1899 (son d'époque) ; écrit voice.wav et timings.json
import json,os,time,base64,subprocess,urllib.request,re,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
c=json.load(open('script.json'));SR=44100;T=c['tempo'];os.makedirs('cache_voix',exist_ok=True)
def tts(i):
    t=c['voix'][i];f=f'cache_voix/{abs(hash_(t))}.json'
    if os.path.exists(f):return json.load(open(f))
    b=dict(text=t,model_id=c['model_id'],voice_settings=c['voice_settings'],language_code='fr')
    r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{c['voice_id']}/with-timestamps?output_format=mp3_44100_192",data=json.dumps(b).encode(),headers={'Content-Type':'application/json','xi-api-key':'dummy'})
    for e in range(4):
        try:d=json.load(urllib.request.urlopen(r,timeout=90));break
        except OSError:
            if e==3:raise
            time.sleep(2**e)
    json.dump(d,open(f,'w'));return d
import zlib
def hash_(t):return zlib.crc32(t.encode())
def ff(args,data=None):return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*args,'-ac','1','-ar',str(SR),'-f','f32le','-'],input=data,capture_output=True,check=True).stdout,np.float32)
n=len(c['paragraphs']);V=[i for i in range(n) if not c['clip'][i]]
with ThreadPoolExecutor(4) as x:list(x.map(tts,V))
out=[np.zeros(int(.25*SR),np.float32)];cur=.25;S=[]
def phrases(i,mots):
    k=0
    for m in re.finditer(r'[^.!?…]+[.!?…]+(?: ?["»])*|[^.!?…]+$',c['paragraphs'][i]):
        w=m.group().split()
        if not w:continue
        q=mots[k:k+len(w)];k+=len(w)
        S.append(dict(text=m.group().strip(),para=i,lui=bool(c['clip'][i]),start=q[0][0],end=q[-1][1],words=[[a,b,z] for (a,b),z in zip(q,w)]))
    assert k==len(mots),(i,k,len(mots))
for i in range(n):
    if c['clip'][i]:
        seg=ff(['-i',f"sons/{c['clip'][i]}.wav"]);w=c['paragraphs'][i].split();L=np.cumsum([0]+[len(x)+1 for x in w])/sum(len(x)+1 for x in w)*len(seg)/SR
        mots=[(round(cur+L[k],3),round(cur+L[k+1],3)) for k in range(len(w))]
    else:
        d=tts(i);a=d['alignment'];ch=''.join(a['characters']);cs,ce=a['character_start_times_seconds'],a['character_end_times_seconds']
        x=ff(['-i','-'],base64.b64decode(d['audio_base64']));s0=max(0,cs[0]-.05);seg=x[int(s0*SR):int((ce[-1]+.15)*SR)]
        seg=ff(['-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={T}'],seg.astype(np.float32).tobytes())
        mots=[(round(cur+(cs[m.start()]-s0)/T,3),round(cur+(ce[m.end()-1]-s0)/T,3)) for m in re.finditer(r'\S+',ch)]
    phrases(i,mots);p=c['pauses'][i];out+=[seg,np.zeros(int(p*SR),np.float32)];cur+=len(seg)/SR+int(p*SR)/SR
y=np.concatenate(out+[np.zeros(int(7.0*SR),np.float32)]);sf.write('voice.wav',y,SR);json.dump(S,open('timings.json','w'),ensure_ascii=False,indent=0)
print(round(len(y)/SR,1),'s')
for k,s in enumerate(S):print(f"s{k} {s['start']:.2f} {'LUI ' if s['lui'] else ''}{s['text'][:75]}")
