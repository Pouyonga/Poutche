# Relit chaque réplique enregistrée avec la reconnaissance de la parole, à côté du texte voulu. usage : python3 ecoute.py <prise> [scène ...]
import sys,json,re,os,subprocess,numpy as np
from faster_whisper import WhisperModel
from texte import TXT
m=WhisperModel('small',compute_type='int8',cpu_threads=4);p=sys.argv[1]
for nom,s in TXT:
    f=f'voix/{nom}_{p}'
    if not os.path.exists(f+'.mp3') or (sys.argv[2:] and nom not in sys.argv[2:]):continue
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f+'.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);d=json.load(open(f+'.json'))
    for i,r in enumerate(s):
        g=[q for q in d['voice_segments'] if q['dialogue_input_index']==i]
        if not g:continue
        a,b=g[0]['start_time_seconds'],g[-1]['end_time_seconds'];y=x[int(a*16000):int(b*16000)];t,_=m.transcribe(np.pad(y,4000),language='fr',beam_size=3)
        print(f"{nom}.{i} {r[1][:3]} {b-a:.1f}s\n  voulu   {re.sub(r'.[a-zéèê, ]*] ?','',r[2]) if '[' in r[2] else r[2]}\n  entendu {' '.join(k.text.strip() for k in t)}",flush=True)
