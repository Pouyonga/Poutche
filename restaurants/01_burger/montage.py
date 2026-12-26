# Montage de la démo burger : 1080x1920, 30 i/s, 20 s.
# usage : python3 montage.py apercu <dossier> t1 t2 ...   |   python3 montage.py rendu <son.wav> <sortie.mp4>
import cv2, numpy as np, sys, os, math, subprocess, glob, multiprocessing as mp
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1)
W, H, FPS, DUREE = 1080, 1920, 30, 20.0
ACC, JAUNE, BLANC, NOIR = (255, 122, 26), (255, 197, 49), (255, 246, 230), (20, 11, 7)
PRIX, ADRESSE = '14,90 €', '12 rue des Braises, Lyon'
P = lambda n: '../../fabrique/polices/Poppins-%s.ttf' % n; ANTON = '../../miniatures/polices/Anton-Regular.ttf'
def lire(n):
    i = cv2.imread('assets/' + n, -1); a = i[:, :, 3:] / 255. if i.shape[2] == 4 else None
    c = i[:, :, :3].astype(np.float32); return np.dstack([c * a, a * 255]).astype(np.float32) if a is not None else c   # alpha prémultiplié
photo = lire('burger.jpg'); nu = lire('sans_cheddar.jpg')
_m = np.zeros((1080, 1920), np.uint8); cv2.fillPoly(_m, [np.array([(1010, 690), (1072, 690), (1068, 735), (1052, 760), (1026, 760), (1012, 735)])], 255); cv2.fillPoly(_m, [np.array([(1268, 680), (1316, 680), (1314, 724), (1284, 722)])], 255)
nu = cv2.inpaint(nu.astype(np.uint8), _m, 7, cv2.INPAINT_TELEA).astype(np.float32)   # bouts de coulures sur la salade
bord = np.ones((1080, 1, 1), np.float32); bord[960:, 0, 0] = np.linspace(1, 0, 120); photo *= bord; nu *= bord
ched, burger = lire('cheddar.png'), lire('burger.png')
C = [lire(n + '.png') for n in ('c1_pain_bas', 'c2_steak_cheddar', 'c3_garniture', 'c4_pain_haut')]
# mie toastée sous le pain du haut (cachée sur la photo d'origine)
_s = np.zeros((1080, 1920, 4), np.float32); _y, _x = np.mgrid[0:1080, 0:1920].astype(np.float32); _d = np.sqrt(((_x - 958) / 487) ** 2 + ((_y - 414) / 46) ** 2)
_n = cv2.GaussianBlur(np.random.default_rng(1).normal(0, 1, (1080, 1920)).astype(np.float32), (0, 0), 3); _n /= _n.std()
_a = np.clip((1 - _d) * 30, 0, 1); _t = np.clip(1.25 - _d ** 3 * .75 + _n * .13, .2, 1.5) * np.clip((_y - 350) / 80, .55, 1); _s[:, :, :3] = np.float32([42, 98, 165]) * (_t * _a)[..., None]; _s[:, :, 3] = _a * 255
_b = C[3][:, :, 3:] / 255; PAIN = _s * (1 - _b) + C[3]
table = photo.copy(); tab_src = photo[790:, :330].mean(1, keepdims=True)
table[:790] = photo[:790, :60].mean((0, 1)); table[790:] = cv2.GaussianBlur(np.tile(photo[790:, 10:250], (1, 8, 1))[:, :1920], (0, 0), 1.2)   # ardoise vide
frites, cola, logo = lire('frites.png') * np.float32([.95, 1.2, 1.28, 1]), lire('cola.png'), lire('logo.png')
gril = [cv2.resize(cv2.imread(g), (W, H), interpolation=cv2.INTER_CUBIC) for g in sorted(glob.glob('assets/gril/*.jpg'))]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
vig = (1 - .5 * np.clip((((xx - W / 2) / 900) ** 2 + ((yy - H * .55) / 1250) ** 2), 0, 1.3) ** 1.2)[..., None]
rng = np.random.default_rng(5)
def bruit(oct=((9, 5), (18, 10), (36, 20), (72, 40))):
    a = np.zeros((2400, W), np.float32)
    for k, (h, w) in enumerate(oct): g = rng.random((h, w)).astype(np.float32); g = np.vstack([g, g[:1]]); a += cv2.resize(g, (W, 2401), interpolation=cv2.INTER_CUBIC)[:2400] / 2 ** k
    a = (a - a.min()) / (a.max() - a.min()); return np.clip((a - .48) / .4, 0, 1) ** 1.3
F1, F2 = bruit(), bruit()
GR = rng.normal(0, 1, (H + 64, W + 64)).astype(np.float32); GR = cv2.GaussianBlur(GR, (0, 0), .7) * 5
ease = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
liss = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, x)))
def ressort(x, d=.32): return 0. if x <= 0 else 1 - math.exp(-6.5 * x / d) * math.cos(9 * x / d)
def place(fond, im, s, cx, cy, X, Y, rot=0, op=1.):   # pose im (point cx,cy) en (X,Y), échelle s
    c, z = s * math.cos(rot), s * math.sin(rot); M = np.float32([[c, -z, X - c * cx + z * cy], [z, c, Y - z * cx - c * cy]])
    w = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC if s > 1 else cv2.INTER_AREA if s < .4 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    if im.shape[2] == 3: return np.maximum(w, 0)
    return fond * (1 - np.clip(w[:, :, 3:], 0, 255) / 255 * op) + np.maximum(w[:, :, :3], 0) * op
def fumee(im, t, force, y0, y1, teinte=(190, 200, 215)):
    a = np.roll(F1, -int(t * 330) % 2400, 0)[:H] * np.roll(F2, -int(t * 210 + 900) % 2400, 0)[:H, ::-1]
    m = np.clip((yy - y0) / 350, 0, 1) * np.clip((y1 - yy) / 350, 0, 1) * np.exp(-((xx - W / 2) / 420) ** 2)
    k = (a * m * force)[..., None]; return im * (1 - k) + np.float32(teinte) * k
BR = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(260, 700), rng.uniform(1.6, 5), rng.uniform(0, 6.3)) for _ in range(70)]
def braises(im, t, n=30, force=1.):
    g = np.zeros((H // 2, W // 2, 3), np.float32)
    for x, y, v, r, p in BR[:n]:
        Y = (y - v * t) % (H + 100) - 50; X = x + 45 * math.sin(t * 2.2 + p); e = .55 + .45 * math.sin(t * 9 + p * 3)
        cv2.line(g, (int(X / 2), int(Y / 2)), (int((X - 5 * math.cos(t * 2.2 + p)) / 2), int((Y + v * .03) / 2)), (20 * e, 120 * e, 255 * e), max(1, int(r / 2)), cv2.LINE_AA)
    g = g + cv2.GaussianBlur(g, (0, 0), 5) * 1.6; return im + cv2.resize(g, (W, H)) * force
def halo(X, Y, r, col, f): return (np.exp(-(((xx - X) / r) ** 2 + ((yy - Y) / r) ** 2)) * f)[..., None] * np.float32(col[::-1])
# ---------- textes
def bloc(txt, taille, col, police=ANTON, contour=0, fond=None, marge=(0, 0), rayon=0):
    f = ImageFont.truetype(police, taille); x0, y0, x1, y1 = f.getbbox(txt, stroke_width=contour); o = 46
    w, h = x1 - x0 + 2 * marge[0], y1 - y0 + 2 * marge[1]; a = Image.new('RGBA', (w + 2 * o, h + 2 * o)); om = Image.new('L', a.size); d = ImageDraw.Draw(om)
    pos = (o + marge[0] - x0, o + marge[1] - y0)
    if fond: d.rounded_rectangle((o, o + 10, o + w, o + h + 10), rayon, fill=170)
    else: d.text((pos[0], pos[1] + 9), txt, font=f, fill=235, stroke_width=contour + 3, stroke_fill=235)
    om = cv2.GaussianBlur(np.array(om), (0, 0), 11); a = Image.fromarray(np.dstack([np.zeros(om.shape + (3,), np.uint8), om])); d = ImageDraw.Draw(a)
    if fond: d.rounded_rectangle((o, o, o + w, o + h), rayon, fill=fond + (255,))
    d.text(pos, txt, font=f, fill=col + (255,), stroke_width=contour, stroke_fill=NOIR + (255,))
    n = np.array(a).astype(np.float32); al = n[:, :, 3:] / 255; return np.dstack([n[:, :, 2::-1] * al, al * 255])
CACHE = {}
def T(*a, **k):
    c = (a, tuple(sorted(k.items())))
    if c not in CACHE: CACHE[c] = bloc(*a, **k)
    return CACHE[c]
def texte(im, b, X, Y, t, t0, rot=0, depart=1.7, d=.22, t1=None, pulse=0):
    if t < t0 or (t1 and t >= t1): return im
    u = (t - t0) / d; s = 1 + (depart - 1) * (1 - ease(u)) + pulse; h, w = b.shape[:2]
    return place(im, b, s, w / 2, h / 2, X, Y, rot, min(1, u * 2.5 + .25))
def lignes(im, t, L, y, inter):
    for i, (txt, taille, col, t0) in enumerate(L): im = texte(im, T(txt, taille, col, contour=7), W / 2, y + i * inter, t, t0)
    return im
def coule(k):   # cheddar : longueur des coulures = k(x) fois l'original
    x = np.arange(1920, dtype=np.float32); K = np.clip(k(x), .02, 3); K = cv2.GaussianBlur(K[None], (0, 0), 14)[0]
    Y = np.arange(1080, dtype=np.float32)[:, None]; A = 528.
    my = np.where(Y > A, A + (Y - A) / K[None], np.repeat(Y, 1920, 1)); return cv2.remap(ched, np.tile(x, (1080, 1)), my.astype(np.float32), cv2.INTER_LINEAR)
def burger_coule(q):
    w = coule(lambda x: (.12 + .95 * np.clip(q * 1.5 - .35 * (1 + np.sin(x * .021 + 1)) / 2 - .1, 0, 1) ** .8)); a = np.clip(w[:, :, 3:], 0, 255) / 255; return nu * (1 - a) + w[:, :, :3]
def demo(im, op=.62): b = T('DÉMO · RESTAURANT FICTIF · IMAGES D’ILLUSTRATION', 23, BLANC, police=P('Medium')); return place(im, b, 1, b.shape[1] / 2, b.shape[0] / 2, W / 2, 196, 0, op)
SEC = [t for t in (0., 3., 5.05, 9.1, 9.35, 9.6, 9.85, 10., 11.5, 16.)]
def secousse(t):
    a = sum(16 * math.exp(-(t - s) / .09) for s in SEC if 0 <= t - s < .5); return a * math.sin(t * 95), a * math.cos(t * 77)
def scene(t):
    im = np.zeros((H, W, 3), np.float32); dx, dy = secousse(t)
    if t < 3:      # gros plan, zoom rapide sur chaque temps fort
        z = [(0, 1.02, 960, 520), (1., 1.5, 1010, 560), (2., 2.05, 1040, 600)]; k = min(2, int(t)); _, s, cx, cy = z[k]; s0, x0, y0 = z[k - 1][1:] if k else (2.6, 1000, 560)
        u = ease((t - k) / .3); S = (s0 + (s - s0) * u) * (1 + .05 * (t - k)); cx, cy = x0 + (cx - x0) * u, y0 + (cy - y0) * u
        im = place(im, photo, S, cx, cy, W / 2 + dx, 1210 + dy); im = fumee(im, t, .5, 500, 1500); im = braises(im, t, 26, .8)
        im *= 1 - .62 * np.clip((900 - yy) / 420, 0, 1)[..., None]
        im = im * vig; im = lignes(im, t, [('NE REGARDE PAS', 150, BLANC, .0), ('CETTE VIDÉO', 150, BLANC, .7), ('SI TU AS FAIM.', 176, JAUNE, 1.55)], 360, 196)
    elif t < 5:    # pain
        u = t - 3; S = 1.0 + .08 * u if u < 1 else 1.9 + .12 * (u - 1); cx = 960 if u < 1 else 850 + 170 * (u - 1); cy = 270 if u < 1 else 250
        im += halo(540, 1080, 620, (150, 62, 14), .75); y = 1060 - (1 - ressort(u, .5)) * 900
        im = place(im, PAIN, S, cx, cy, W / 2 + dx, y + dy, .05 * math.sin(u * 2.4 + .5) * (u < 1)); im *= 1 - .9 * np.clip((yy - 1230) / 330, 0, 1)[..., None] * (u >= 1)
        im += (np.exp(-((xx + yy * .35 - (u % 1) * 2300 + 150) / 130) ** 2) * .22)[..., None] * im   # reflet qui passe
        for i in range(34):   # graines de sésame
            q = u - i * .045
            if q > 0: x = (i * 397) % W; cv2.ellipse(im, (int(x + 30 * math.sin(q * 5 + i)), int(-60 + 1500 * q + 500 * q * q + (i * 131) % 260)), (13, 7), (i * 57 + q * 500) % 360, 0, 360, (150, 212, 245), -1, cv2.LINE_AA)
        im = fumee(im, t, .45, 500, 1500); im = im * vig; im = lignes(im, t, [('PAIN', 215, BLANC, 3.), ('TOASTÉ.', 260, JAUNE, 3.25)], 395, 265)
    elif t < 7:    # steak sur le gril
        u = t - 5; q = min(u * 30, len(gril) - 1.001); a = int(q); g = gril[a] * np.float32(1 - q + a) + gril[a + 1] * np.float32(q - a)
        S = 1.0 + .22 * ease((u - 1) / .2) * (u >= 1) + .1 * (1 - ease(u / .25)); im = place(im, g.astype(np.float32), S, 540, 1000, W / 2 + dx, 1000 + dy)
        im = fumee(im, t * 1.3, .95, 150, 1150); im = braises(im, t, 70, 1.25); im *= 1 - .45 * np.clip((760 - yy) / 400, 0, 1)[..., None]
        im = im * vig; im = lignes(im, t, [('STEAK', 235, BLANC, 5.), ('MINUTE.', 260, JAUNE, 5.25)], 395, 265)
    elif t < 9:    # cheddar qui coule
        u = t - 7; S = 1.38 + .07 * u + .3 * ease((u - 1) / .2) * (u >= 1); cx = 985 if u < 1 else 1040
        im = place(im, burger_coule(liss(u / 1.45)), S, cx, 600, W / 2 + dx, 1130 + dy); im = fumee(im, t, .4, 500, 1500); im = braises(im, t, 18, .7)
        im *= 1 - .7 * np.clip((900 - yy) / 330, 0, 1)[..., None]; im = im * vig; im = lignes(im, t, [('CHEDDAR', 235, BLANC, 7.), ('QUI COULE.', 235, JAUNE, 7.25)], 395, 265)
    elif t < 10:   # empilage
        im = place(im, table, .9, 960, 560, W / 2 + dx, 1090 + dy); im += halo(540, 950, 560, (120, 48, 10), .6)
        for i, c in enumerate(C):
            q = (t - 9 - i * .25) / .1
            if q > 0: y = (1 - min(1, q) ** 2) * -1100; e = 0 if q < 1 else 14 * math.exp(-(q - 1) / .8) * math.sin((q - 1) * 3); im = place(im, c, .9, 960, 560, W / 2 + dx, 1090 + y + e + dy)
        im = braises(im, t, 40) * vig
    elif t < 16:   # menu complet et prix
        u = t - 10; S = .66 * (1 + .012 * u) + .5 * (1 - ease(u / .25)); Y = 1230; px = 8 * math.sin(u * .8)
        im = place(im, table, .72, 960, 864, W / 2 + dx, Y + 200 + dy); im += halo(540, 1010, 640, (150, 58, 12), .8)
        f = ressort(u - .35, .5); c = ressort(u - .6, .5); hf, wf = frites.shape[:2]; hc, wc = cola.shape[:2]
        im = place(im, frites, 620 / wf, wf / 2, hf * .82, 235 - (1 - f) * 700 + px * .5, Y + 160)
        im = place(im, cola, 560 / wc, wc / 2, hc * .85, 872 + (1 - c) * 700 + px * .5, Y + 165)
        im *= 1 - (.75 * np.exp(-((yy - (Y + 168)) / 24) ** 2) * ((xx < 420) * f + (xx > 700) * c))[..., None]
        im = place(im, burger, S, 960, 864, W / 2 + px + dx, Y + 235 + dy); im = fumee(im, t, .3, 700, 1450); im = braises(im, t, 20, .6)
        im *= 1 - .45 * np.clip((800 - yy) / 400, 0, 1)[..., None]
        im = im * vig; im = texte(im, T('LE MENU COMPLET', 142, BLANC, contour=7), W / 2, 318, t, 10.15)
        im = texte(im, T(PRIX, 300, NOIR, fond=JAUNE, marge=(48, 34), rayon=36), W / 2, 625, t, 11.5, rot=-.035, depart=2.6, pulse=.025 * max(0, math.sin((t - 11.5) * math.pi * 2)) * (t > 12))
        im = texte(im, T('CE MIDI', 118, BLANC, fond=(232, 51, 15), marge=(36, 22), rayon=26), 805, 838, t, 13., rot=.05)
        for i, m in enumerate(('BURGER', '+ FRITES', '+ BOISSON')): im = texte(im, T(m, 72, BLANC, contour=5), (225, 520, 838)[i], 1580, t, 10.25 + i * .25)
    else:          # signature
        u = t - 16; im[:] = (10, 14, 26); im += halo(540, 640, 720, (170, 60, 10), .55 + .06 * math.sin(u * 6)); im = braises(im, t, 60)
        s = .98 * (1 + .6 * (1 - ease(u / .25))) * (1 + .012 * math.sin(u * 3)); im = place(im, logo, s, 450, 450, W / 2 + dx, 690 + dy)
        im = texte(im, T('TA TABLE T’ATTEND.', 132, JAUNE, contour=6), W / 2, 1210, t, 16.6)
        im = texte(im, T(ADRESSE, 46, BLANC, police=P('SemiBold')), W / 2, 1335, t, 17.1, depart=1.2)
        ap = math.exp(-((t - 18.55) / .07) ** 2); bt = T('RÉSERVER', 92, BLANC, fond=(232, 51, 15), marge=(120, 38), rayon=88)
        im = texte(im, bt, W / 2, 1475, t, 17.5, depart=.4, pulse=.03 * math.sin((t - 17.5) * math.pi * 2) - .1 * ap)
        r = (t - 18.55) / .5
        if 0 < r < 1: o = im.copy(); cv2.ellipse(o, (540, 1475), (int(330 + 190 * r), int(95 + 130 * r)), 0, 0, 360, (80, 170, 255), 9, cv2.LINE_AA); im = im * r + o * (1 - r)
        if t > 17.9:   # doigt remplacé par un curseur rond
            m = liss((t - 17.9) / .6); o = im.copy(); cv2.circle(o, (int(900 - 190 * m), int(1660 - 160 * m)), int(44 - 10 * ap), (255, 255, 255), -1, cv2.LINE_AA); im = im * .35 + o * .65
    im = np.clip(im, 0, None)
    e = min([t - s for s in (0., 3., 5., 7., 10., 16.) if t >= s]); im = im + 150 * math.exp(-e / .045) * (t > .1)   # éclair de coupe
    im = demo(im); n = int(round(t * FPS)); a, b = (n * 37) % 64, (n * 23) % 64
    return np.clip(im + GR[a:a + H, b:b + W, None], 0, 255).astype(np.uint8)
def image(n): return scene(n / FPS)
if __name__ == '__main__':
    if sys.argv[1] == 'apercu':
        ts = [float(x) for x in sys.argv[3:]]
        with mp.Pool(4) as p: r = p.map(scene, ts)
        for t, i in zip(ts, r): cv2.imwrite(f'{sys.argv[2]}/ap_{t:05.2f}.jpg', i)
        k = [cv2.resize(i, (432, 768), interpolation=cv2.INTER_AREA) for i in r]; k += [k[0] * 0] * (-len(k) % 4)
        cv2.imwrite(sys.argv[2] + '/planche.jpg', np.vstack([np.hstack(k[i:i + 4]) for i in range(0, len(k), 4)]), [1, 88])
    else:
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', sys.argv[2], '-af', 'loudnorm=I=-14.5:TP=-2:LRA=9,aresample=192000,alimiter=limit=0.76:level=false:attack=2:release=60', '-ar', '48000',
              '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-maxrate', '14M', '-bufsize', '28M', '-c:a', 'aac', '-b:a', '192k', '-t', str(DUREE), '-movflags', '+faststart', sys.argv[3]], stdin=subprocess.PIPE)
        with mp.Pool(4) as p:
            for i in p.imap(image, range(int(DUREE * FPS)), 4): ff.stdin.write(i.tobytes())
        ff.stdin.close(); sys.exit(ff.wait())
