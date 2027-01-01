# Voix : UNE seule demande pour tout le texte, puis découpe par paragraphe -> voice.wav + timings.json (même format que fabrique/voix.py)
import json,os,re,base64,subprocess,urllib.request,numpy as np,soundfile as sf
c=json.load(open('script.json'));P=c['paragraphs'];T='\n\n'.join(P);SR=44100;f='cache_voix.json'
if not(os.path.exists(f) and json.load(open(f))['text']==T):
    assert not os.path.exists(f) or os.environ.get('REFAIRE'),'texte changé : REFAIRE=1 pour payer une nouvelle prise'
    r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{c['voice_id']}/with-timestamps?output_format=mp3_44100_192",data=json.dumps(dict(text=T,model_id=c['model_id'],voice_settings=c['voice_settings'],language_code='fr')).encode(),headers={'Content-Type':'application/json','xi-api-key':'dummy'})
    d=json.load(urllib.request.urlopen(r,timeout=560));d['text']=T;json.dump(d,open(f,'w'))
d=json.load(open(f));a=d['alignment'];ch=''.join(a['characters']);cs,ce=a['character_start_times_seconds'],a['character_end_times_seconds']
x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','pipe:0','-ac','1','-ar',str(SR),'-f','f32le','pipe:1'],input=base64.b64decode(d['audio_base64']),capture_output=True,check=True).stdout,np.float32)
assert ch==T,(len(ch),len(T),[i for i in range(min(len(ch),len(T))) if ch[i]!=T[i]][:3])
out=[np.zeros(int(.3*SR),np.float32)];cur=.3;S=[];p=0
for i,t in enumerate(P):
    i0,i1=p,p+len(t)-1;p+=len(t)+2
    s0=max(0,cs[i0]-.06);nx=cs[p] if p<len(cs) else len(x)/SR;e1=min(ce[i1]+.18,max(ce[i1]+.02,nx-.03))
    g=x[int(s0*SR):int(e1*SR)].copy();n=int(.012*SR);g[:n]*=np.linspace(0,1,n);g[-n*2:]*=np.linspace(1,0,n*2);off=cur-s0
    for m in re.finditer(r'[^.!?…]+[.!?…]+(?:\s?»)?[.]?|[^.!?…]+$',t):
        b=m.start()+len(m.group())-len(m.group().lstrip());e=m.end()-1
        if e<=b:continue
        w=[[cs[i0+b+k.start()]+off,ce[i0+b+k.end()-1]+off,k.group()] for k in re.finditer(r'\S+',t[b:e+1])]
        S.append(dict(text=t[b:e+1].strip(),para=i,start=w[0][0],end=w[-1][1],words=w))
    q=c['pauses'][i];out+=[g,np.zeros(int(q*SR),np.float32)];cur+=len(g)/SR+int(q*SR)/SR
y=np.concatenate(out+[np.zeros(SR,np.float32)]);k=c['tempo']
y=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','pipe:0','-af',f'atempo={k}','-f','f32le','pipe:1'],input=y.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32)
r3=lambda v:round(v/k,3)
for s in S:s.update(start=r3(s['start']),end=r3(s['end']),words=[[r3(a),r3(b),w] for a,b,w in s['words']])
sf.write('voice.wav',y,SR);json.dump(S,open('timings.json','w'),ensure_ascii=False,indent=0)
subprocess.run('ffmpeg -y -loglevel error -i voice.wav -b:a 128k voix.mp3',shell=True)
print(f'{len(y)/SR:.1f} s',len(S),'phrases')
for i,s in enumerate(S):print(f"s{i} {s['start']:.1f} {s['text'][:60]}")
