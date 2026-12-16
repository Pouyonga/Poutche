# Mixage premium Lidl (repris de Shein) : voix aux décalages du montage, musique qui coupe avant les chiffres chocs, montées sur générique et chapitres.
import sys, os, json, subprocess, wave
import numpy as np
SR, LEAD, TOTAL = 48000, 0.3, 332.01
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BF = os.path.join(D, "../black_friday/audio")
def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
db = lambda x: 10 ** (x / 20)
N = int(TOTAL * SR)
voice = np.zeros((N, 2), np.float32)
offs = json.load(open(f"{D}/offsets.json"))
for n, o in offs.items():
    x = load(f"{D}/voix/s{n}.mp3"); i = int((o + LEAD) * SR); voice[i:i + len(x)] += x[:N - i]

A, B = load(f"{BF}/musique_a.mp3"), load(f"{BF}/musique_b.mp3")
xf = 4 * SR
def cross(x, y):
    r = np.linspace(0, 1, xf)[:, None]; return np.concatenate([x[:-xf], x[-xf:] * (1 - r) + y[:xf] * r, y[xf:]])
mus = cross(B, A)[:N]; mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))

env = np.abs(voice).max(1); k = int(.25 * SR)
c = np.concatenate([[0], np.cumsum(env, dtype=np.float64)]); idx = np.arange(N)
env = (c[np.clip(idx + k // 2, 0, N)] - c[np.clip(idx - k // 2, 0, N)]) / k
g = np.where(env > 0.012, db(-19), db(-8)).astype(np.float64)
# coupures avant les chiffres chocs (0,5 s de silence musical puis reprise)
CHOCS = [0.88, 51.18, 82.35, 125.62, 174.22, 194.66, 218.03, 249.23, 307.52]
for t in CHOCS:
    a, b = int((t + LEAD - .55) * SR), int((t + LEAD) * SR); g[a:b] = 0.0
# montées : générique et cartes de chapitre (musique plus forte)
for a_, b_ in [(29.96, 32.46), (32.46, 33.86), (75.11, 76.51), (113.42, 114.82), (149.01, 150.41), (181.5, 182.9), (211.43, 212.83), (250.16, 251.56), (281.28, 282.68), (322.01, 332.01)]:
    g[int((a_ + LEAD) * SR):int((b_ + LEAD) * SR)] = db(-4)
sm = np.convolve(g, np.ones(int(.06 * SR)) / int(.06 * SR), "same") if False else g
# lissage rapide par moyenne glissante (somme cumulée)
w = int(.08 * SR); cg = np.concatenate([[0], np.cumsum(g)]); sm = (cg[np.clip(idx + w // 2, 0, N)] - cg[np.clip(idx - w // 2, 0, N)]) / w
fade = np.ones(N); fade[:int(.4 * SR)] = np.linspace(0, 1, int(.4 * SR)); fade[-int(3 * SR):] = np.linspace(1, 0, int(3 * SR))
out = voice + mus * (sm * fade * db(-6))[:, None]

S = {n: load(f"{BF}/sfx_{n}.mp3") for n in ["whoosh", "impact", "ching", "pop", "tick", "scratch", "riser", "typewriter", "notif"]}
G = {"whoosh": db(-14), "impact": db(-10), "ching": db(-14), "pop": db(-17), "tick": db(-18), "scratch": db(-15), "riser": db(-13), "typewriter": db(-18), "notif": db(-15)}
def add(name, t):
    x = S[name]; i = int((t + LEAD) * SR); j = min(N, i + len(x)); out[i:j] += x[:j - i] * G[name]
TL = [29.96, 32.46, 33.86, 75.11, 76.51, 113.42, 114.82, 149.01, 150.41, 181.5, 182.9, 211.43, 212.83, 250.16, 251.56, 281.28, 282.68, 322.01]
for t in TL: add("whoosh", t - .25)
for t in CHOCS: add("impact", t)
for t in [27.5, 31.16, 73.81, 112.12, 147.71, 180.2, 210.13, 248.86, 279.98]: add("riser", t)
for t in [5.0, 5.4, 6.72, 9.48, 13.32, 14.8, 38.34, 39.75, 45.78, 47.2, 64.22, 66.02, 68.74, 88.75, 90.19, 91.55, 92.75, 130.69, 131.66, 132.38, 133.22, 133.9, 134.46, 135.26, 158.01, 158.73, 159.54, 186.26, 187.34, 188.54, 291.96, 293.24, 294.68, 295.88, 305.32, 306.44]: add("pop", t)
for t in [107.79, 143.42, 286.7]: add("scratch", t)
for t in [105.02, 226.95]: add("notif", t)
for t in [1.5, 61.78, 174.54, 243.47]: add("ching", t)
add("typewriter", 97.07)
peak = np.abs(out).max(); out = np.tanh(out / peak * 1.2) / np.tanh(1.2) * .95
tmp = sys.argv[1] + ".raw.wav"
with wave.open(tmp, "wb") as wv:
    wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), sys.argv[1]], check=True)
os.remove(tmp); print("ok")
