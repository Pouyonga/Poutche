# Voix off ElevenLabs, paragraphe par paragraphe (vidéos longues), avec pauses et timings mot à mot.
# usage : python3 voix.py <dossier_video>   (lit <dossier>/script.json, écrit voice.wav + timings.json)
# script.json : {"voice_id": "...", "paragraphs": ["phrase. phrase.", ...], "pauses": [0.6, ...] (optionnel)}
import json, sys, os, time, http.client, base64, io, subprocess, urllib.request, numpy as np, soundfile as sf
D = sys.argv[1]; cfg = json.load(open(os.path.join(D, 'script.json')))
VOICE = cfg.get('voice_id', 'aQROLel5sQbj1vuIVi6B')   # « Nicolas Petit », narration FR
MODEL = cfg.get('model_id', 'eleven_multilingual_v2')   # "eleven_v3" accepte des balises de jeu : [pause], [curious], [whispers]…
SETTINGS = cfg.get('voice_settings', {"stability": 0.45, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True})
SR = 44100; paras = cfg['paragraphs']; pauses = cfg.get('pauses') or [0.6] * len(paras)
cache = os.path.join(D, 'cache_voix'); os.makedirs(cache, exist_ok=True)

def tts(i, text):
    f = os.path.join(cache, f'p{i:03d}.json')
    if os.path.exists(f):
        d = json.load(open(f))
        if d.get('text') == text and d.get('model', 'eleven_multilingual_v2') == MODEL and d.get('voice', VOICE) == VOICE: return d
    body = {"text": text, "model_id": MODEL, "voice_settings": SETTINGS}
    if MODEL == "eleven_v3": body["language_code"] = "fr"
    else:
        if i > 0: body["previous_text"] = paras[i - 1][-400:]
        if i + 1 < len(paras): body["next_text"] = paras[i + 1][:400]
    r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_192",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "xi-api-key": "dummy"})
    for essai in range(4):   # coupures réseau : on réessaie
        try: d = json.load(urllib.request.urlopen(r, timeout=90)); break
        except (OSError, http.client.HTTPException):
            if essai == 3: raise
            time.sleep(2 ** essai)
    d['text'] = text; d['model'] = MODEL; d['voice'] = VOICE
    json.dump(d, open(f, 'w')); return d

def decode(b64):
    p = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', 'pipe:0', '-ac', '1', '-ar', str(SR), '-f', 'f32le', 'pipe:1'],
                       input=base64.b64decode(b64), capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32)

import re
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as ex: list(ex.map(lambda x: tts(*x), enumerate(paras)))   # remplit le cache en parallèle
LEAD = 0.6; out = [np.zeros(int(LEAD * SR), np.float32)]; cur = LEAD; sentences = []
import re
for i, text in enumerate(paras):
    d = tts(i, text); x = decode(d['audio_base64']); a = d['alignment']
    ch, cs, ce = a['characters'], a['character_start_times_seconds'], a['character_end_times_seconds']
    t = ''.join(ch)
    t = re.sub(r'\[[^\]]*\]\s*', lambda m: ' ' * len(m.group()), t)   # balises v3 : pas dans les sous-titres
    # trim leading/trailing silence of the paragraph
    s0 = max(0, cs[0] - 0.05); e1 = ce[-1] + 0.15; seg = x[int(s0 * SR):int(e1 * SR)]; off = cur - s0
    # sentences + words
    for m in re.finditer(r'[^.!?…]+[.!?…]+["»]?|[^.!?…]+$', t):
        i0 = m.start() + (len(m.group()) - len(m.group().lstrip())); i1 = m.end() - 1
        if i1 <= i0: continue
        words = []
        for w in re.finditer(r'\S+', t[i0:i1 + 1]):
            a0 = i0 + w.start(); a1 = i0 + w.end() - 1
            words.append([round(cs[a0] + off, 3), round(ce[a1] + off, 3), w.group()])
        sentences.append(dict(text=t[i0:i1 + 1].strip(), para=i, start=words[0][0], end=words[-1][1], words=words))
    out.append(seg); cur += len(seg) / SR
    p = pauses[i] if i < len(pauses) else 0.6
    out.append(np.zeros(int(p * SR), np.float32)); cur += p
y = np.concatenate(out + [np.zeros(int(2.0 * SR), np.float32)])
TEMPO = cfg.get('tempo', 1.0)   # accélère toute la voix (ex. 1.06) sans changer la hauteur
if TEMPO != 1.0:
    p = subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', 'pipe:0', '-af', f'atempo={TEMPO}',
                        '-f', 'f32le', 'pipe:1'], input=y.astype(np.float32).tobytes(), capture_output=True, check=True)
    y = np.frombuffer(p.stdout, np.float32)
    for s_ in sentences:
        s_['start'] = round(s_['start'] / TEMPO, 3); s_['end'] = round(s_['end'] / TEMPO, 3)
        s_['words'] = [[round(a / TEMPO, 3), round(b / TEMPO, 3), w] for a, b, w in s_['words']]
sf.write(os.path.join(D, 'voice.wav'), y, SR)
json.dump(sentences, open(os.path.join(D, 'timings.json'), 'w'), ensure_ascii=False, indent=0)
print(f"voix : {len(y)/SR:.1f} s, {len(sentences)} phrases")
for k, s in enumerate(sentences): print(f"s{k:<3} {s['start']:7.2f}  {s['text'][:70]}")
