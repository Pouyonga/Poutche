# Contrôle gratuit : transcription locale (faster-whisper) réplique par réplique, à comparer au texte.
import json,soundfile as sf,re
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
import numpy as np
m=WhisperModel('small',compute_type='int8',cpu_threads=4);x,r=sf.read('voix.wav');x=resample_poly(x,1,3).astype(np.float32)
for l in json.load(open('lignes.json')):
    y=np.pad(x[int((l['debut']-.1)*16000):int((l['fin']+.2)*16000)],8000);s,_=m.transcribe(y,language='fr',beam_size=3);s=list(s)
    print(l['sc'],l['i'],l['qui'][:4],'|',l['texte'],'\n      >',' '.join(q.text for q in s),round(np.mean([q.avg_logprob for q in s] or [-9]),2))
