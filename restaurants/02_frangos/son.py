# Bande-son : voix ElevenLabs recalée, feu et grésillement (ElevenLabs), guitare synthétisée ici. usage : python3 son.py <sortie.wav>
import sys, json, subprocess, numpy as np, soundfile as sf
from scipy import signal
SR = 48000; D = 20.; N = int(SR * D); rng = np.random.default_rng(4)
def lit(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def pose(b, x, t, g=1.):
    i = int(t * SR); j = min(N, i + len(x)); b[i:j] += x[:j - i] * g
def filt(x, f, t): return signal.sosfilt(signal.butter(2, f, t, fs=SR, output='sos'), x)
# voix : chaque phrase est placée sur son plan
v = lit('audio/voix_marcel.mp3'); a = json.load(open('audio/voix_marcel.json')); T = ''.join(a['characters']); voix = np.zeros(N)
REPL = [('Écoute.', 1.3), ('Un poulet mariné aux épices du Portugal.', 3.0), ('Grillé.', 5.95), ('Sans se presser.', 7.2), ('Doré dehors.', 9.0), ('Tendre dedans.', 10.35),
        ('Et là', 11.85), ('la sauce maison.', 12.45), ('Garde une place pour le pastel de nata.', 14.25), ("Frango's.", 17.0), ('À Sartrouville.', 18.15)]
for i, (p, t) in enumerate(REPL):
    k = T.index(p); s = a['character_start_times_seconds'][k]; e = a['character_end_times_seconds'][k + len(p) - 1]
    lo = a['character_end_times_seconds'][T.index(REPL[i - 1][0]) + len(REPL[i - 1][0]) - 1] if i else 0
    x = v[int(max(lo, s - .12) * SR):int((e + .22) * SR)].copy(); x *= np.minimum(1, np.minimum(np.arange(len(x)) / (.012 * SR), np.arange(len(x))[::-1] / (.09 * SR)))
    act = np.where(np.abs(x) > .02)[0]; x = x[max(0, act[0] - int(.04 * SR)):min(len(x), act[-1] + int(.16 * SR))]; pose(voix, x, t)
    fin = t + len(x) / SR; suite = REPL[i + 1][1] if i + 1 < len(REPL) else D; print(f'{t:5.2f}-{fin:5.2f} {p}', 'CHEVAUCHE' if fin > suite else '')
voix = filt(voix, 75, 'high'); voix /= np.abs(voix).max(); voix = np.tanh(1.6 * voix) / np.tanh(1.6)
# ambiances, coupées sur l'image
def env(pts): return np.interp(np.arange(N) / SR, *zip(*pts))
def boucler(x):
    x = x / np.sqrt((x ** 2).mean()); L = int(.5 * SR); f = np.ones(len(x)); f[:L] = np.sin(np.linspace(0, np.pi / 2, L)); f[-L:] = f[:L][::-1]; y = np.zeros(N + len(x)); p = 0
    while p < N: y[p:p + len(x)] += x * f; p += len(x) - L
    return y[:N]
feu = boucler(lit('audio/feu.mp3')) * env([(0, 0), (.15, 1), (2.78, 1), (2.82, .35), (11.78, .3), (11.82, 1), (16, .9), (18.5, .35), (19.9, 0)])
gre = boucler(lit('audio/gresille.mp3')) * env([(0, 0), (2.78, 0), (2.82, 1), (5.78, .7), (5.82, 1.1), (7, .8), (8.78, .7), (8.82, .9), (11.76, .6), (11.82, 0), (20, 0)])
# guitare nylon (Karplus-Strong), la mineur, très espacée
def corde(m, d=3.2, g=1.):
    f = 440 * 2 ** ((m - 69) / 12); P = SR / f - .5; n = int(P); b = filt(rng.standard_normal(n), 2600, 'low'); b -= b.mean(); x = np.zeros(int(d * SR)); x[:n] = b; r = .9965
    c = P - n; al = (1 - c) / (1 + c)
    y = signal.lfilter([1], np.concatenate([[1, al], np.zeros(n - 1), [-.5 * r * al, -.5 * r * (1 + al), -.5 * r]]) if n > 3 else [1], np.convolve(x, [1, al])[:len(x)])
    y *= np.exp(-np.arange(len(y)) / SR / 1.3); return y / np.abs(y).max() * g
gui = np.zeros(N)
for t, ns in ((2.8, (45, 57, 60, 64)), (5.8, (41, 57, 60, 65)), (8.8, (43, 55, 59, 62)), (11.8, (40,)), (14., (45, 57, 60, 64)), (17., (45, 52, 57, 61, 64))):
    for i, m in enumerate(ns):
        pas = .28 if t < 16 else .045; pose(gui, corde(m, g=.9 if i == 0 else .6), t + i * pas)
        if t < 16 and i and t != 11.8: pose(gui, corde(ns[len(ns) - i], g=.4), t + (len(ns) - 1 + i) * pas)
def salle(x, d, s): h = np.random.default_rng(s).standard_normal(int(d * SR)) * np.exp(-np.arange(int(d * SR)) / SR / (d / 5)); h = filt(h, 4500, 'low'); return signal.fftconvolve(x, h / np.sqrt((h ** 2).sum()))[:N]
grave = np.zeros(N)
for t in (2.8, 11.8, 17.): q = np.arange(int(1.4 * SR)) / SR; pose(grave, np.sin(2 * np.pi * (42 * q + 1.5 * (1 - np.exp(-q / .05)))) * np.exp(-q / .4) * np.minimum(1, q / .005), t)
e = np.sqrt(signal.sosfiltfilt(signal.butter(1, 4, fs=SR, output='sos'), voix ** 2).clip(0)); duck = 1 - .5 * np.clip(e / .12, 0, 1)
fond = lambda s: duck * (feu * .05 + gre * .045 + gui * .13 + salle(gui, 1.6, s) * .045 + grave * .22) + salle(voix, .5, s + 5) * .025
out = np.stack([voix * .62 + fond(1), voix * .62 + fond(2)], 1); out[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]
sf.write('audio/_s.wav', out / max(1, np.abs(out).max()), SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'audio/_s.wav', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', str(SR), sys.argv[1]], check=True)
