# Musique d'ambiance documentaire (originale, générée) + mixage avec la voix (ducking, -14 LUFS).
# + bruitages synchronisés avec l'image (voir sons.py).
# usage : python3 musique.py <dossier_video>   (lit voice.wav, timings.json, scenes.json ; écrit mix.wav)
import sys, os, json, subprocess, numpy as np, soundfile as sf
from scipy import signal
D = sys.argv[1]; SR = 44100
v, _ = sf.read(os.path.join(D, 'voice.wav'), dtype='float32'); N = len(v); DUR = N / SR
TIM = json.load(open(os.path.join(D, 'timings.json')))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from temps import resolve; import sons
SC = json.load(open(os.path.join(D, 'scenes.json')))
rng = np.random.default_rng(3); tt = np.arange(N) / SR
def lp(x, f, o=2): return signal.sosfilt(signal.butter(o, f, 'low', fs=SR, output='sos'), x, axis=0)
def hp(x, f, o=2): return signal.sosfilt(signal.butter(o, f, 'high', fs=SR, output='sos'), x, axis=0)
def mtof(m): return 440 * 2 ** ((m - 69) / 12)
PROG = [[50,57,62,65],[46,53,58,62],[41,48,53,57],[45,52,57,61],[43,50,55,58],[46,53,58,62],[38,45,50,53],[45,52,57,61]]
# un accord par paragraphe
pstart = {}
for s in TIM: pstart.setdefault(s['para'], s['start'])
starts = [0.0] + [pstart[p] - 0.3 for p in sorted(pstart)[1:]] + [DUR]
pad = np.zeros((N, 2))
for k in range(len(starts) - 1):
    ch = PROG[k % len(PROG)]
    a = int(starts[k] * SR); b = min(N, int((starts[k + 1] + 1.5) * SR)); n = b - a
    if n <= 0: continue
    t = np.arange(n) / SR; env = np.minimum(1, t / 1.2) * np.clip((n / SR - t) / 1.5, 0, 1)
    for m in ch:
        for det, pan in [(-0.08, .2), (0.08, .8)]:
            f = mtof(m) * 2 ** (det / 12); ph = rng.uniform(0, 6.28)
            saw = sum(np.sin(2 * np.pi * f * h * t + ph * h) / h for h in range(1, 7))
            pad[a:b, 0] += saw * env * (1 - pan) * .05; pad[a:b, 1] += saw * env * pan * .05
pad = lp(pad, 900, 3) * (0.8 + 0.2 * np.sin(2 * np.pi * tt / 7))[:, None]
beat = 60 / 70; pulse = np.zeros(N)
for bt in np.arange(0.6, DUR - 2, beat):
    i = int(bt * SR); n = int(.5 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * np.cumsum(48 * np.exp(-t * 6) + 38) / SR) * np.exp(-t * 7); j = min(N, i + n); pulse[i:j] += s[:j - i] * .35
piano = np.zeros(N); notes = [74, 72, 69, 77, 76, 74, 69, 72]
for q, bt in enumerate(np.arange(2.0, DUR - 3, beat * 4)):
    i = int(bt * SR); n = int(3 * SR); t = np.arange(n) / SR; f = mtof(notes[q % 8])
    s = sum(np.sin(2 * np.pi * f * h * t) * np.exp(-t * (1.2 + h * .9)) / h ** 1.3 for h in range(1, 6)); j = min(N, i + n); piano[i:j] += s[:j - i] * .09
ir = rng.standard_normal(int(2.5 * SR)) * np.exp(-np.arange(int(2.5 * SR)) / SR * 2.2); ir = lp(ir, 4000); ir /= np.sqrt((ir ** 2).sum())
pw = signal.fftconvolve(piano, ir)[:N] * 1.5
imp = np.zeros(N)
for sc in SC['scenes']:
    if not sc.get('impact'): continue
    i = int(max(0, resolve(sc['start'], TIM) - .4) * SR); n = int(2 * SR); t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * (55 * np.exp(-t * 3) + 30) * t) * np.exp(-t * 2.5); air = lp(rng.standard_normal(n), 2500) * np.exp(-t * 4) * .15
    j = min(N, i + n); imp[i:j] += (boom * .5 + air)[:j - i]
mus = pad + np.stack([pulse + piano * .6 + pw * .5 + imp] * 2, 1); mus[:, 0] += piano * .2; mus[:, 1] += pw * .2
mus *= (np.minimum(1, tt / 1.0) * np.clip((DUR - tt) / 2.5, 0, 1))[:, None]; mus = hp(mus, 30); mus /= np.abs(mus).max()
envv = lp(np.convolve(np.abs(v), np.ones(int(.08 * SR)) / (.08 * SR), 'same'), 4); duck = 1 - .45 * np.clip(envv / .05, 0, 1)
mix = mus * .28 * duck[:, None] + np.stack([v, v], 1)
mix += sons.piste(SC, TIM, N, SR)
sf.write(os.path.join(D, 'mix_pre.wav'), mix.astype(np.float32), SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(D, 'mix_pre.wav'), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', os.path.join(D, 'mix.wav')], check=True)
print(f'mix : {DUR:.1f} s')
