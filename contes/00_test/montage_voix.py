# Assemble les répliques choisies : silences internes plafonnés, niveau égalisé réplique par réplique, respirations écrites. -> voix.wav, lignes.json, sous_titres.srt
import json,re,subprocess,numpy as np,soundfile as sf,os
from enregistrer import SC,ICI
SR=48000   # tempo un peu plus vif, sans changer la hauteur
def dec(f):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
PRISE={**{('02',i):'c' for i in range(5)},('05',0):'a',('05',1):'c',('05',2):'c'}   # b par défaut
PRISE.update(json.load(open(ICI+'/prises.json'),object_hook=lambda d:{tuple([k.split('.')[0],int(k.split('.')[1])]):v for k,v in d.items()}) if os.path.exists(ICI+'/prises.json') else {})
# silence après chaque réplique (s)
APRES={('01',0):1.5,('02',0):.5,('02',1):.45,('02',2):.55,('02',3):.55,('02',4):.8,('03',0):.5,('03',1):.7,('03',2):.5,('03',3):.8,('04',0):.4,('04',1):.5,('04',2):.8,('05',0):.6,('05',1):.55,('05',2):1.3,
 ('06',0):.35,('06',1):.6,('06',2):.5,('06',3):4.2,('07',0):2.6,('08',0):1.1,('08',1):.65,('08',2):.65,('08',3):1.35,('09',0):.35,('09',1):.6,('09',2):3.6}
MAXI={('02',2):.6,('05',0):.6,('08',0):.8,('08',3):.6,('09',2):.75,('04',1):.5}
out=[np.zeros(int(.7*SR))];cur=.7;L=[]
for k,l in SC.items():
  for i,(q,t) in enumerate(l):
    TEMPO=1.075 if q=='CONTEUR' else 1.055
    p=PRISE.get((k,i),'b');x=dec(f'{ICI}/voix/{k}_{p}.mp3');d=json.load(open(f'{ICI}/voix/{k}_{p}.json'))
    sg=[s for s in d['voice_segments'] if s['dialogue_input_index']==i];a=int(sg[0]['start_time_seconds']*SR);b=int(sg[-1]['end_time_seconds']*SR);y=x[a:b].astype(float)
    n=SR//100;e=np.array([np.sqrt((y[j:j+n]**2).mean()) for j in range(0,len(y)-n,n)]);pk=np.percentile(e,97);v=e>pk*.045
    v=np.convolve(v,np.ones(9),'same')>0;ix=np.where(v)[0];mx=MAXI.get((k,i),.36);keep=[];j=ix[0]   # coupe les blancs trop longs
    seg=[];
    while j<=ix[-1]:
        j2=j
        while j2<=ix[-1] and v[j2]==v[j]:j2+=1
        seg.append((j,j2) if v[j] or (j2-j)/100<=mx else (j,j+int(mx*100)));j=j2
    al=d['alignment'];T=al['character_start_times_seconds'];TE=al['character_end_times_seconds'];c0=sg[0]['character_start_index'];c1=sg[-1]['character_end_index'];txt=''.join(al['characters'][c0:c1])
    txt2=re.sub(r'\[[^\]]*\]',lambda m:' '*len(m.group()),txt)
    def remap(s):
        u=(s-a/SR)*100;r=0
        for A,B in seg:
            if u<A:break
            r+=min(u,B)-A
        return cur+r/100/TEMPO
    mots=[[round(remap(T[c0+m.start()]),3),round(remap(TE[c0+m.end()-1]),3),m.group()] for m in re.finditer(r'\S+',txt2)]
    z=np.concatenate([y[A*n:B*n]*np.minimum(1,np.minimum(np.arange((B-A)*n)/240,np.arange((B-A)*n)[::-1]/240)) for A,B in seg])
    z=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={TEMPO}','-f','f32le','-'],input=z.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).astype(float)
    act=np.array([np.sqrt((z[j:j+n]**2).mean()) for j in range(0,len(z)-n,n)]);r=np.sqrt((act[act>act.max()*.1]**2).mean());z*=10**(-19/20)/r
    z=np.tanh(z*1.15)/1.15
    L.append(dict(sc=k,i=i,qui=q,debut=round(cur,3),fin=round(cur+len(z)/SR,3),texte=re.sub(r'\[[^\]]*\]\s*','',t).strip(),mots=mots))
    out+=[z,np.zeros(int(APRES[(k,i)]*SR))];cur+=len(z)/SR+APRES[(k,i)]
y=np.concatenate(out);sf.write(ICI+'/voix.wav',y,SR);json.dump(L,open(ICI+'/lignes.json','w'),ensure_ascii=False,indent=0)
# sous-titres : 2 lignes de 42 signes au plus
ts=lambda s:f"{int(s//3600):02}:{int(s%3600//60):02}:{int(s%60):02},{int(round(s%1*1000))%1000:03}"
blocs=[]
for l in L:
    m=l['mots'];cour=[]
    for w in m:
        cour.append(w);s=' '.join(x[2] for x in cour)
        if (len(s)>24 and w[2][-1] in '.!?…') or len(s)>62 or (len(s)>44 and w[2][-1]==','):blocs.append((l,cour));cour=[]
    if cour:
        if len(' '.join(x[2] for x in cour))<14 and blocs and blocs[-1][0] is l:blocs[-1]=(l,blocs[-1][1]+cour)
        else:blocs.append((l,cour))
with open(ICI+'/sous_titres.srt','w') as f:
    for n,(l,c) in enumerate(blocs):
        s=' '.join(x[2] for x in c);s=('– ' if l['qui']!='CONTEUR' and c[0] is l['mots'][0] else '')+s
        if len(s)>42:
            k=min((i for i,ch in enumerate(s) if ch==' ' and not s[i+1] in '?!»:' and s[i-1]!='«'),key=lambda i:abs(i-len(s)/2));s=s[:k]+'\n'+s[k+1:]
        fin=c[-1][1]+.35
        if n+1<len(blocs):fin=min(fin,blocs[n+1][1][0][0]-.04)
        f.write(f"{n+1}\n{ts(c[0][0])} --> {ts(max(fin,c[0][0]+.8))}\n{s}\n\n")
open(ICI+'/film/timing.js','w').write('window.LIGNES='+json.dumps({f"{l['sc']}.{l['i']}":[l['debut'],l['fin']] for l in L})+f';window.MOTS={json.dumps({l["sc"]+"."+str(l["i"]):l["mots"] for l in L},ensure_ascii=False)};window.DUREE={round(cur,2)};')
print('durée',round(cur,2))
for l in L:print(l['sc'],l['i'],l['qui'][:4],l['debut'],l['fin'],l['texte'][:60])
