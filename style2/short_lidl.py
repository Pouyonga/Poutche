# Short vertical Lidl (« Moins de choix = moins cher »). Usage : python3 short_lidl.py sortie.mp4 [--preview t...]
# Réutilise la voix déjà générée (s1 + s2) : aucun crédit ElevenLabs.
import os, sys, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import short_shein as SS
from short_shein import SW, SH, FPS, frame, audio, put, pin, lab
from gfx2 import *
sys.path.insert(0, os.path.join(HERE, "../lidl/video"))
from lidl import ketchup, pasta, shelf, store, tag, truck, bin_
SS.VO = os.path.join(HERE, "../lidl/voix")

# audio : s1 [0 ; 22,6] puis s2 en entier à partir de 22,9 (s2 commence à 29,96 dans la timeline d'origine)
A = [("s1", 0.0, 22.6, 0.0), ("s2", 0.0, 41.3, 22.9)]
def M(orig): return 22.9 + (orig - 29.96)
DUR = M(29.96 + 41.3) + 2.4

def sc(img, t):
    if t < 4.9:
        pop_word(img, 540, 640, fmt(140 * eo(prog(t, 0, 1.4)), 0), t, 0, 320, INK, PAPER, -3)
        lab(img, 540, 900, "MILLIARDS D'€", t, .88, 120, PAPER, INK, 2); lab(img, 540, 1080, "encaissés par Lidl", t, 2.52, 70, INK, PAPER, -1)
        mascot(img, 780, 1500, t, 320, "surpris"); return "sun"
    if t < 11.4:
        n = int(9 * eo(prog(t, 5.0, 1.0)))
        for i in range(n): put(img, store(220), 240 + (i % 3) * 300, 420 + (i // 3) * 260, 1, pin(t, 5.0 + i * .1), (i * 17) % 10 - 5)
        lab(img, 540, 1260, "+ DE 12 000 MAGASINS", t, 5.4, 90, PAPER, INK, -2)
        if t >= 8.6: put(img, tag(700, "MOINS CHER", MINT), 540, 1520, 1, pin(t, 9.48), -5)
        return "sun"
    if t < 16.6:
        lab(img, 540, 560, "MOINS BONNE", t, 13.32, 130, INK, PAPER, -3); lab(img, 540, 720, "QUALITÉ ?", t, 13.5, 130, INK, PAPER, 3)
        if t >= 14.4: lab(img, 540, 1000, "ILS ÉCRASENT", t, 14.8, 110, PAPER, CORAL, 2); lab(img, 540, 1150, "LES FOURNISSEURS ?", t, 15.12, 90, PAPER, CORAL, -2)
        mascot(img, 540, 1500, t, 280, "fache" if t > 14.8 else "neutre"); return "coral"
    if t < M(29.96):
        lab(img, 540, 330, "LE VRAI SECRET ?", t, 16.6, 110, PAPER, INK, -2)
        put(img, shelf(700, False), 540, 860, 1, pin(t, 19.2), 2)
        if t >= 21.87: lab(img, 540, 1300, "ce qui N'EST PAS", t, 21.87, 100, INK, SUN, -2); lab(img, 540, 1450, "dans le rayon", t, 22.1, 80, PAPER, INK, 2)
        return "sky"
    if t < M(37.51):
        lab(img, 540, 330, "UN HYPERMARCHÉ", t, M(29.96), 110, PAPER, INK, -2)
        put(img, shelf(800, True), 540, 800, 1, pin(t, M(30.6)), -2)
        lab(img, 540, 1200, "DES DIZAINES DE MILLIERS", t, M(32.52), 80, INK, PAPER, 2); lab(img, 540, 1330, "DE PRODUITS", t, M(33.08), 80, INK, PAPER, -2)
        if t >= M(34.44): lab(img, 540, 1550, "10 KETCHUPS · 20 PÂTES", t, M(34.6), 72, PAPER, RED2, -2)
        return "paper"
    if t < M(48.63):
        lab(img, 540, 330, "CHEZ LIDL FRANCE", t, M(37.51), 110, PAPER, INK, -2)
        if t >= M(39.88): pop_word(img, 540, 620, "≈ " + fmt(3600 * eo(prog(t, M(40.0), 1.4)), 0), t, M(39.88), 220, INK, PAPER, -3); lab(img, 540, 820, "produits alimentaires", t, M(40.6), 70, PAPER, INK, 2)
        if t >= M(41.88): put(img, ketchup(220), 330, 1180, 1, pin(t, M(41.88)), -5); lab(img, 330, 1450, "1 KETCHUP", t, M(42.12), 70, PAPER, RED2, -2)
        if t >= M(43.3):
            for i in range(3): put(img, pasta(120), 750 + (i - 1) * 125, 1180, 1, pin(t, M(43.3) + i * .12), (i - 1) * 6)
            lab(img, 750, 1450, "2-3 PÂTES", t, M(43.56), 70, INK, SUN, 2)
        if t >= M(46.92): lab(img, 540, 1680, "LE CŒUR DU MODÈLE", t, M(47.28), 90, PAPER, INK, -3)
        return "sky"
    if t < M(58.84):
        lab(img, 540, 330, "1 KETCHUP", t, M(48.63), 120, PAPER, INK, -2); lab(img, 540, 490, "× 1 600 MAGASINS", t, M(50.8), 100, INK, SUN, 2)
        k = int(24 * eo(prog(t, M(52.56), 1.4)))
        for i in range(k): put(img, ketchup(80), 220 + (i % 6) * 128, 760 + (i // 6) * 130, 1, pin(t, M(52.56) + i * .03, .2), 0)
        if t >= M(52.26): lab(img, 540, 1360, "DES QUANTITÉS ÉNORMES", t, M(53.04), 80, INK, PAPER, -2)
        if t >= M(54.6): put(img, tag(520, "PRIX ↓", CORAL, PAPER), 540, 1600, 1, pin(t, M(55.08)), -6)
        return "sun"
    if t < M(66.2):
        lab(img, 540, 330, "ET AUSSI…", t, M(58.84), 110, PAPER, INK, -2)
        for i, (fn, w_, t0) in enumerate([(truck, "CAMIONS + SIMPLES", 60.32), (lambda w: shelf(w, False), "RAYONS + SIMPLES", 62.12), (bin_, "MOINS DE GASPI", 64.84)]):
            if t >= M(t0) - .2:
                put(img, fn(260), 300, 640 + i * 400, 1, pin(t, M(t0) - .2), 0); lab(img, 700, 640 + i * 400, w_, t, M(t0), 64, INK, PAPER, (-2, 2, -2)[i])
        return "grape"
    if t < DUR - 2.4:
        lab(img, 540, 640, "MOINS CHER", t, M(66.2), 120, PAPER, None, 0); lab(img, 540, 800, "MALGRÉ LE CHOIX ?", t, M(67.72), 110, PAPER, None, 0)
        if t >= M(69.08): lab(img, 540, 1080, "NON :", t, M(69.08), 110, SUN, None, 0); lab(img, 540, 1260, "GRÂCE À LUI.", t, M(70.2), 150, NIGHT, SUN, -3)
        return "night"
    lab(img, 540, 760, "4 AUTRES SECRETS", t, DUR - 2.3, 100, PAPER, None, 0); lab(img, 540, 900, "DANS LA VIDÉO ↓", t, DUR - 2.0, 110, SUN, None, 0)
    mascot(img, 540, 1300, t, 320, "clin"); return "night"

if __name__ == "__main__":
    out = sys.argv[1]
    if "--preview" in sys.argv:
        for ts in sys.argv[sys.argv.index("--preview") + 1:]: frame(sc, float(ts)).save(f"{out}_{ts}.png")
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{SW}x{SH}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-pix_fmt", "yuv420p", out + ".v.mp4"], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)): p.stdin.write(frame(sc, n / FPS).tobytes())
    p.stdin.close(); p.wait()
    chocs = [.88, M(47.28), M(70.2)]
    pops = [5.4, 9.48, 13.32, 14.8, M(34.6), M(41.88), M(43.3), M(60.32), M(62.12), M(64.84)]
    audio(A, DUR, out + ".a.wav", chocs, pops)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", out + ".v.mp4", "-i", out + ".a.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-af", "loudnorm=I=-14:TP=-1.5", "-shortest", "-movflags", "+faststart", out], check=True)
    os.remove(out + ".v.mp4"); os.remove(out + ".a.wav"); print("ok", out, round(DUR, 1))
