# Transcription locale de prises entières, avec l'instant de chaque mot (les bornes annoncées par l'API sont parfois décalées).
import sys,subprocess,json,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8',cpu_threads=4)
for f in sys.argv[1:]:
    y=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'voix/{f}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    print('##',f,[(round(s['start_time_seconds'],1),round(s['end_time_seconds'],1)) for s in json.load(open(f'voix/{f}.json'))['voice_segments']])
    for s in m.transcribe(y,language='fr',word_timestamps=True)[0]:print('  ',' '.join(f"{w.word.strip()}@{w.start:.1f}" for w in s.words),round(s.avg_logprob,2))
