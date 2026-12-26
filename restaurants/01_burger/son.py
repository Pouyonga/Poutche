# Bande-son 100 % synthétisée ici (aucun échantillon externe, donc aucun droit à payer). 120 bpm : les coupes tombent sur les temps.
# usage : python3 son.py <sortie.wav>
import sys, numpy as np, soundfile as sf
from scipy import signal
SR, D = 48000, 20.0; N = int(SR * D); rng = np.random.default_rng(3); mus = np.zeros(N); fx = np.zeros(N)
def f(x, a, b=None, t='low'): return signal.sosfilt(signal.butter(2, [a, b] if b else a, 'band' if b else t, fs=SR, output='sos'), x)
def tps(d): return np.arange(int(d * SR)) / SR
def pose(b, x, t, g=1.):
    i = int(t * SR); j = min(N, i + len(x))
    if j > i: b[i:j] += x[:j - i] * g
def kick(d=.38, f0=48, f1=150): t = tps(d); return np.sin(2 * np.pi * (f0 * t + (f1 - f0) * .035 * (1 - np.exp(-t / .035)))) * np.exp(-t / .13)
def clap(): t = tps(.22); n = f(rng.standard_normal(len(t)), 900, 5000); return n * (np.exp(-t / .06) + .7 * np.exp(-((t - .012) / .004) ** 2)) * .6
def hat(o=False): t = tps(.2 if o else .05); return f(rng.standard_normal(len(t)), 7500, t='high') * np.exp(-t / (.07 if o else .014)) * .5
def basse(m, d): t = tps(d); h = 440 * 2 ** ((m - 69) / 12); x = signal.sawtooth(2 * np.pi * h * t) * .5 + np.sin(2 * np.pi * h * t); return f(np.tanh(1.6 * x), 650) * np.minimum(1, t / .004) * np.exp(-t / .22)
def accord(ms, d=.16):
    t = tps(d); x = sum(signal.square(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * t, .3) + .5 * np.sin(4 * np.pi * 440 * 2 ** ((m - 69) / 12) * t) for m in ms)
    return f(x, 400, 3200) * np.minimum(1, t / .003) * np.exp(-t / .06) / 3
B = .5; LIG = [(0, 0), (.75, 0), (1.5, 12), (2, 3), (2.75, 5), (3.25, 7), (3.5, 10)]; FOND = [28, 28, 33, 31]
for b in range(40):
    T = b * B; plein = b >= 6 and not 18 <= b < 20 and b < 38
    if plein:
        pose(mus, kick(), T, .85)
        if b % 2: pose(mus, clap(), T, .55)
        for k, g in ((0, .5), (.25, .3), (.5, .8), (.75, .35)): pose(mus, hat(k == .5), T + k * B + (.012 if k in (.25, .75) else 0), .32 * g)
    elif b < 6: pose(mus, kick(), T, .6); pose(mus, hat(), T + .25, .2)
    if b % 4 == 0:
        r = FOND[(b // 4) % 4]
        for k, n in LIG:
            tt = T + k * B
            if tt < 19 and not 9 <= tt < 10: pose(mus, basse(r + n, .3), tt, .5 if tt >= 3 else .33)
        for k in (.5, 1.75, 2.5, 3.5):
            tt = T + k * B
            if 3 <= tt < 19 and not 9 <= tt < 10: pose(mus, accord([r + 36, r + 39, r + 43, r + 46]), tt, .3)
pose(mus, basse(28, 1.) , 19, .7); pose(mus, accord([64, 67, 71, 74], .9), 19, .35)
# bruitages
def impact(): t = tps(.9); return kick(.9, 38, 130) * 1.2 + f(rng.standard_normal(len(t)), 1800) * np.exp(-t / .07)
def souffle(d=.35): t = tps(d); n = rng.standard_normal(len(t)); e = np.sin(np.pi * (t / d) ** 1.6) ** 2; return (f(n, 500, 1800) * (1 - t / d) + f(n, 1800, 6000) * t / d) * e
def gresil(d):
    n = int(d * SR); x = f(rng.standard_normal(n), 3500, 11000) * .22 * (1 + .5 * f(rng.standard_normal(n), 9) / .02 * .1)
    for _ in range(int(d * 70)): c = int(rng.uniform(0, n - 900)); k = int(rng.uniform(80, 500)); x[c:c + k] += f(rng.standard_normal(k), 2500, t='high') * np.exp(-np.arange(k) / k * 5) * rng.uniform(.3, 1.3)
    e = np.minimum(1, np.minimum(np.arange(n) / (.03 * SR), (n - np.arange(n)) / (.25 * SR))); return x * e
def splat(): t = tps(.25); return f(rng.standard_normal(len(t)), 250, 1400) * np.exp(-t / .05) + np.sin(2 * np.pi * (180 * t - 260 * t * t)) * np.exp(-t / .06) * .6
def pop(h=700): t = tps(.09); return np.sin(2 * np.pi * (h * t + 2500 * t * t)) * np.exp(-t / .025)
def ding(): t = tps(1.2); return sum(np.sin(2 * np.pi * h * t) * np.exp(-t / d) * g for h, d, g in ((1568, .35, 1), (3136, .2, .4), (4704, .1, .2)))
pose(fx, impact(), 0, .7)
for t in (1., 2.): pose(fx, souffle(.25), t - .2, .5)
for t in (3., 5., 7., 9., 10., 16.): pose(fx, souffle(), t - .3, .7)
pose(fx, impact(), 3., .35); pose(fx, gresil(2.3), 4.95, .55); pose(fx, impact(), 5.05, .45)
for t in (7.35, 7.75, 8.3): pose(fx, splat(), t, .4)
for t in (9., 9.25, 9.5): pose(fx, splat(), t + .1, .7); pose(fx, kick(), t + .1, .6)
pose(fx, impact(), 9.85, .6); pose(fx, impact(), 10, .8)
pose(fx, pop(500), 10.4, .4); pose(fx, pop(650), 10.65, .4); pose(fx, impact(), 11.5, .7); pose(fx, ding(), 11.5, .28); pose(fx, pop(800), 13., .4)
pose(fx, impact(), 16, .5); pose(fx, pop(600), 17.5, .4); pose(fx, pop(900), 18.5, .5); pose(fx, ding(), 18.55, .2)
x = np.tanh(1.1 * (mus * .75 + fx * .75))
L = np.zeros((N, 2)); r = int(.011 * SR); haut = f(x, 2500, t='high'); L[:, 0] = x + .15 * np.roll(haut, r); L[:, 1] = x - .15 * np.roll(haut, r)
L[-int(.35 * SR):] *= np.linspace(1, 0, int(.35 * SR))[:, None]
sf.write(sys.argv[1], L / np.abs(L).max() * .89, SR)
