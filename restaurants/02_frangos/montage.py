# Pub Frango's. usage : python3 montage.py apercu <planche.jpg> t1 t2 ... | python3 montage.py rendu <son.wav> <sortie.mp4>
# 25 i/s, comme les rushes : aucune image inventée par interpolation.
import sys, subprocess, cv2, numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, D = 1080, 1920, 25, 20.0
# début, fin, clip, départ dans le clip, centre x (0-1), centre y, zoom début, zoom fin, exposition, haut assombri
PLANS = [(0, 2.8, 'feu', 5.0, .46, .5, 1.0, 1.05, .80, 0),
         (2.8, 5.8, 'retourne', 3.6, .44, .5, 1.0, 1.05, .92, .55),
         (5.8, 7.0, 'pince', 3.6, .47, .5, 1.08, 1.11, 1.0, .2),
         (7.0, 8.8, 'fumee', 3.4, .47, .66, 1.25, 1.29, .82, .35),
         (8.8, 11.8, 'macro', 8.0, .52, .45, 1.10, 1.20, .95, .5),
         (11.8, 14.0, 'grille', 7.0, .50, .5, .75, .77, 1.05, 0),
         (14.0, 20, 'braises', 6.0, .49, .5, 1.0, 1.06, .85, 0)]
TEXTES = [(12.35, 14.0, 'la sauce maison', 62, 400, 4, 1), (14.5, 16.5, 'pastel de nata', 62, 400, 4, 1),
          (16.9, 20, "Frango’s", 176, 850, 0, 1), (18.0, 20, 'SARTROUVILLE', 40, 1055, 16, .85),
          (17.2, 20, 'Projet de démonstration non officiel, images d’illustration', 27, 1500, 1, .72)]
FINE = subprocess.run(['fc-match', '-f', '%{file}|%{index}', 'Inter Display:light'], capture_output=True, text=True).stdout.split('|')
def police(t): return ImageFont.truetype(FINE[0], t, index=int(FINE[1]) & 0xffff)
def calque(txt, taille, y, esp):
    f = police(taille); l = [f.getlength(c) for c in txt]; L = sum(l) + esp * (len(txt) - 1); im = Image.new('L', (W, H)); d = ImageDraw.Draw(im); x = (W - L) / 2
    if not esp: d.text((W / 2, y), txt, 255, f, anchor='ma')
    else:
        for c, w in zip(txt, l): d.text((x, y), c, 255, f); x += w + esp
    return np.asarray(im, np.float32)[..., None] / 255
TX = [(a, b, calque(t, s, y, e), o) for a, b, t, s, y, e, o in TEXTES]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.hypot((xx / W - .5) * 1.1, (yy / H - .5) * .95)
VIG = (1 - .55 * np.clip((r - .28) / .42, 0, 1) ** 1.6)[..., None]; HAUT = np.clip(1 - yy / (H * .5), 0, 1)[..., None]
def lire(p):
    c = cv2.VideoCapture(f'assets/{p[2]}.mp4'); c.set(cv2.CAP_PROP_POS_MSEC, p[3] * 1000); return c
def image(p, src, k, rng):
    a, b, _, _, cx, cy, z0, z1, ex, haut = p; n = max(1, round((b - a) * FPS)); z = z0 + (z1 - z0) * k / n
    h, w = src.shape[:2]; ch = h / z; cw = ch * W / H; x = np.clip(cx * w - cw / 2, 0, w - cw); y = np.clip(cy * h - ch / 2, 0, h - ch); s = W / cw
    if ch > h:   # plan élargi : le haut du cadre se fond dans le noir et laisse la place au texte
        y = h - ch; src = (src * np.clip(np.arange(h) / 130, 0, 1)[:, None, None] ** 1.5).astype(np.uint8)
    im = cv2.warpAffine(src, np.float32([[s, 0, -x * s], [0, s, -y * s]]), (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_CONSTANT if ch > h else cv2.BORDER_REFLECT)
    im = cv2.addWeighted(im, 1.45, cv2.GaussianBlur(im, (0, 0), 2.2), -.45, 0).astype(np.float32) / 255
    g = im.mean(2, keepdims=True); froid = 0
    if haut:   # masque des zones bleues et grises, très adouci pour ne pas montrer les carrés de compression
        q = cv2.GaussianBlur(cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 7); m = np.clip((q[..., 0] - q[..., 2]) * 5 + .45, 0, 1)
        froid = cv2.resize(cv2.GaussianBlur(m, (0, 0), 6), (W, H))[..., None]; lisse = cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC)
        flou = np.clip(froid * 1.6 - .5, 0, 1) * (p[2] == 'retourne') * np.clip((.42 - yy / H) / .12 , 0, 1)[..., None]; im = im + (lisse - im) * flou; g = im.mean(2, keepdims=True)
    if p[2] != 'macro': im = im + (g * .55 * np.float32([.88, .95, 1.08]) - im) * froid          # neutralise les fonds bleus, garde les tons chauds
    if p[2] == 'macro': froid = froid * np.clip((.36 - yy / H) / .1, 0, 1)[..., None]; im = im * np.float32([.72, .93, 1.06]) + (g * .55 - im) * froid
    im = im * ex * np.float32([.86, .97, 1.07]) * (1 - haut * HAUT) * (1 - (.75 if p[2] == 'macro' else 0) * np.clip((yy / H - .76) / .22, 0, 1)[..., None])
    im = np.clip(im, 0, 1.2); im = im / (1 + .12 * im ** 3); im = im + .55 * (im * im * (3 - 2 * np.clip(im, 0, 1)) - im)   # courbe : noirs profonds
    im = im * VIG
    gr = cv2.resize(rng.standard_normal((H // 2, W // 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    return im + gr * .016
def finir(im, t):
    if t >= 16: im = im * np.clip((17 - t) / 1., 0, 1) ** 1.5
    for a, b, m, o in TX:
        if a <= t < b:
            k = min(1, (t - a) / .6); k = k * k * (3 - 2 * k)
            if t < 17 and b < 17: k *= min(1, (b - t) / .4)
            if t > 19.4: k *= max(0, (19.96 - t) / .56)
            im = im * (1 - m * k * o) + m * k * o * np.float32([.88, .94, .97])
    return (np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)
def une(t):
    p = next(p for p in PLANS if p[0] <= t < p[1]); k = round((t - p[0]) * FPS); c = lire(p)
    for _ in range(k + 1): ok, f = c.read()
    return finir(image(p, f, k, np.random.default_rng(k)), t)
def rendre(a): p, f, k, i = a; return finir(image(p, f, k, np.random.default_rng(i)), i / FPS).tobytes()
if sys.argv[1] == 'apercu':
    L = [cv2.resize(une(float(t)), (405, 720), interpolation=cv2.INTER_AREA) for t in sys.argv[3:]]
    while len(L) % 5: L.append(np.zeros_like(L[0]))
    cv2.imwrite(sys.argv[2], np.vstack([np.hstack(L[i:i + 5]) for i in range(0, len(L), 5)]))
else:
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', sys.argv[2], '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
        '-maxrate', '14M', '-bufsize', '24M', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str(D), sys.argv[3]], stdin=subprocess.PIPE)
    def taches():
        i = 0
        for p in PLANS:
            c = lire(p); k = 0
            while i < round(p[1] * FPS):
                ok, f = c.read(); assert ok, p; yield p, f, k, i; i += 1; k += 1
    cv2.setNumThreads(1); n = 0
    with Pool() as pool:   # une image par cœur
        for b in pool.imap(rendre, taches(), chunksize=2): ff.stdin.write(b); n += 1
    ff.stdin.close(); assert ff.wait() == 0; print(n, 'images')
