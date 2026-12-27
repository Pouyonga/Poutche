# Musique de fond + mixage avec la voix (-14 LUFS) + bruitages synchronisés avec l'image (voir sons.py).
# usage : python3 musique.py <dossier_video>   (lit voice.wav, timings.json, scenes.json ; écrit mix.wav)
# Bibliothèque : fabrique/musiques/<ambiance>_<serie>.mp3 (ElevenLabs, sans voix) ; ambiances tension, enquete, conclusion ; séries 1, 2, 3.
# Sans réglage : la série change selon le numéro de la vidéo, l'ambiance change aux moments "impact", la fin prend « conclusion ».
# Réglage possible à la racine de scenes.json :
#   "musique": {"serie": 2, "plan": [[0, "tension"], ["s27", "enquete"], ["s111", "conclusion"]], "volume": 1.0}
import sys, os, re, json, subprocess, numpy as np, soundfile as sf
from scipy import signal
D = sys.argv[1]; SR = 44100; ICI = os.path.dirname(os.path.abspath(__file__))
v, _ = sf.read(os.path.join(D, 'voice.wav'), dtype='float32'); N = len(v); DUR = N / SR
TIM = json.load(open(os.path.join(D, 'timings.json')))
sys.path.insert(0, ICI); from temps import resolve; import sons
SC = json.load(open(os.path.join(D, 'scenes.json'))); CFG = SC.get('musique', {})
num = re.match(r'\d+', os.path.basename(os.path.abspath(D)))
SERIE = CFG.get('serie') or (int(num.group()) - 1 if num else 0) % 3 + 1

def plan_auto():
    """Un changement d'ambiance par grande partie (45 s au moins) ; les 40 dernières secondes concluent."""
    fin = max(DUR - 40, DUR * .8); p = [[0.0, 'tension']]
    for s in SC['scenes']:
        t = resolve(s['start'], TIM)
        if s.get('impact') and t - p[-1][0] >= 45 and fin - t >= 25: p.append([t, 'enquete' if p[-1][1] == 'tension' else 'tension'])
    proches = [resolve(s['start'], TIM) for s in SC['scenes'] if abs(resolve(s['start'], TIM) - fin) < 15]
    return p + [[min(proches, key=lambda t: abs(t - fin)) if proches else fin, 'conclusion']]
PLAN = [[resolve(t, TIM), a] for t, a in CFG['plan']] if CFG.get('plan') else plan_auto()

def piste(nom):
    """Piste décodée, dynamique resserrée, ramenée à -20 dB RMS (toutes les pistes au même niveau)."""
    f = os.path.join(ICI, 'musiques', f'{nom}_{SERIE}.mp3')
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,dynaudnorm=f=400:g=21:m=6,highpass=f=35', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(r, np.float32).reshape(-1, 2).copy(); x *= .1 / np.sqrt((x ** 2).mean())
    sec = np.sqrt((x[:len(x) // SR * SR].reshape(-1, SR * 2) ** 2).mean(1)); return x[int(np.argmax(sec > .06)) * SR:]      # on saute une introduction trop silencieuse

FI = 3.0                                                     # fondu enchaîné, en secondes
def boucle(x, n):
    """Prolonge la piste jusqu'à n échantillons, en enchaînant fin et début (les 4 dernières secondes, souvent une fin, sont ôtées)."""
    x = x[:-4 * SR]; k = int(FI * SR); r = np.sin(np.linspace(0, np.pi / 2, k))[:, None]; out = x
    while len(out) < n: out = np.concatenate([out[:-k], out[-k:] * r[::-1] + x[:k] * r, x[k:]])
    return out[:n].copy()

mus = np.zeros((N, 2), np.float32)
for i, (t, a) in enumerate(PLAN):
    fin = PLAN[i + 1][0] if i + 1 < len(PLAN) else DUR
    d = max(0, int((t - .4) * SR)); e = min(N, int((fin + .4) * SR)); m = boucle(piste(a), e - d); n = len(m)
    k = min(n // 2, int((2.0 if i == 0 else 1.0) * SR)); s = min(n // 2, int((4.0 if e == N else 1.6) * SR))
    m[:k] *= np.linspace(0, 1, k)[:, None] ** 1.5; m[-s:] *= np.linspace(1, 0, s)[:, None] ** 1.5      # la musique respire avant chaque partie
    mus[d:e] += m
# la musique s'efface sous la voix : 20 dB dessous quand elle parle, 13 dB dessous dans les pauses
pas = int(.01 * SR); env = np.abs(v[:N // pas * pas]).reshape(-1, pas).mean(1); actif = env > .02
niveau = 20 * np.log10(np.sqrt((v[np.repeat(actif, pas).nonzero()[0]] ** 2).mean()))
parle = signal.sosfiltfilt(signal.butter(2, 1.2, 'low', fs=SR / pas, output='sos'), np.convolve(actif, np.ones(40), 'same') > 4)
gain = np.interp(np.arange(N), np.arange(len(parle)) * pas, niveau - 13 - 7 * np.clip(parle, 0, 1)) + 20 + 20 * np.log10(CFG.get('volume', 1.0))
mus *= (10 ** (gain / 20))[:, None]
# facultatif : "baisse": [["s29:fin", "s31"]] coupe presque la musique sur un passage ; "sons_sup": "x.wav" ajoute une piste de sons faite pour la vidéo
for a, b in SC.get('baisse', []): a, b = resolve(a, TIM), resolve(b, TIM); mus *= (1 - .97 * np.clip(np.minimum(np.arange(N) / SR - a, b - np.arange(N) / SR) / .4 + 1, 0, 1))[:, None]
mix = mus + np.stack([v, v], 1) + sons.piste(SC, TIM, N, SR)
if SC.get('sons_sup'): x, _ = sf.read(os.path.join(D, SC['sons_sup']), always_2d=True); n = min(N, len(x)); mix[:n] += x[:n]
sf.write(os.path.join(D, 'mix_pre.wav'), mix.astype(np.float32), SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(D, 'mix_pre.wav'), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', os.path.join(D, 'mix.wav')], check=True)
if '--musique-seule' in sys.argv: sf.write(os.path.join(D, 'musique_seule.wav'), mus, SR)
print('musique : série', SERIE, ', '.join(f'{int(t // 60)}:{int(t % 60):02d} {a}' for t, a in PLAN)); print(f'mix : {DUR:.1f} s')
