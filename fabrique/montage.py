import math
# Moteur de montage « documentaire » : 1920x1080, 30 i/s, piloté par <dossier>/scenes.json.
# usage : python3 montage.py <dossier_video> [--apercu 4.9 12 30]   (aperçus PNG dans <dossier>/apercus/)
#         python3 montage.py <dossier_video>                         (vidéo finale <dossier>/video.mp4)
# Voir FICHE.md pour le format de scenes.json.
import sys, os, re, json, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from temps import resolve
D = sys.argv[1]; P = lambda *a: os.path.join(D, *a)
TIM = json.load(open(P('timings.json'))); SPEC = json.loads(open(P('scenes.json')).read().replace('\u202f', '\u00a0').replace('\\u202f', '\u00a0'))
W, H = SPEC.get('format', [1920, 1080]); FPS = 30   # "format": [1080, 1920] pour un Short vertical
DUR = sf.info(P('voice.wav')).duration; N = int(DUR * FPS)
R = lambda ref: resolve(ref, TIM)
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'polices', '')   # Poppins : police officielle de la chaîne
FONTS = {'black': 'Poppins-Black.ttf', 'bold': 'Poppins-Bold.ttf', 'semibold': 'Poppins-SemiBold.ttf',
         'medium': 'Poppins-Medium.ttf', 'kicker': 'Poppins-SemiBold.ttf', 'petit': 'Poppins-Medium.ttf'}
SECOURS = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
ECH = .92   # Poppins est plus large que l'ancienne police : même encombrement à l'écran, les anciens montages restent valables
_fc = {}
def F(w, s):
    k = (w, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + FONTS[w], max(1, round(s * ECH)))
    return _fc[k]
COL = {'blanc': (244, 242, 238), 'ambre': (232, 176, 75), 'gris': (160, 158, 152), 'clair': (225, 222, 215), 'rouge': (226, 60, 50)}
# Couleur d'accent du sujet : "marque": "vinted" ou "accent": [r, v, b] à la racine de scenes.json. Elle remplace l'ambre partout ("ambre" = accent).
# Toujours une teinte claire et lisible sur fond noir, proche de la marque ; le reste (fond sombre, texte blanc) ne change jamais.
MARQUES = {'vinted': (45, 190, 190), 'basicfit': (255, 128, 32), 'lidl': (255, 214, 10), 'costco': (240, 72, 78), 'nike': (255, 96, 32), 'banques': (84, 160, 255), 'gifi': (255, 210, 20), 'medicaments': (52, 211, 120)}
if SPEC.get('marque') and SPEC['marque'] not in MARQUES: sys.exit(f"marque inconnue : {SPEC['marque']} (l'ajouter à MARQUES ou utiliser \"accent\")")
COL['ambre'] = tuple(SPEC.get('accent') or MARQUES.get(SPEC.get('marque'), COL['ambre']))
C = lambda c: COL.get(c, c) if isinstance(c, str) else tuple(c)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def prog(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def eo(x): return 1 - (1 - x) ** 3
def eio(x): return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
BLACK = Image.new('RGB', (W, H))

# ---------- images ----------
def grade(im, sat=.8, con=1.08, bri=.92, warm=0., bw=False):
    im = im.convert('RGB')
    if bw: im = ImageOps.grayscale(im).convert('RGB')
    im = ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(sat)).enhance(con)).enhance(bri)
    a = np.asarray(im).astype(np.float32); l = a.mean(2, keepdims=True) / 255
    a += (1 - l) * np.array([-6, 2, 8]) + l * np.array([8 + warm, 3, -6])
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def cover(im, w, h):
    s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s + .5), int(im.height * s + .5)), Image.LANCZOS)
    x = (im.width - w) // 2; y = (im.height - h) // 2; return im.crop((x, y, x + w, y + h))
SCL = 1.3
_img = {}
def photo(src, **g):
    k = (src, json.dumps(g, sort_keys=True))
    if k not in _img: _img[k] = cover(grade(Image.open(P(src)), **g), int(W * SCL), int(H * SCL))
    return _img[k]
_blur = {}
def blurbg(src=None):
    if src not in _blur:
        if not src and SPEC.get('fond_image'): _blur[src] = Image.open(os.path.join(D, SPEC['fond_image'])).convert('RGB').resize((W, H)); return _blur[src]   # fond en matière (papier)
        if not src and SPEC.get('fond'): _blur[src] = Image.new('RGB', (W, H), tuple(SPEC['fond'])); return _blur[src]
        im = Image.open(P(src)) if src else Image.new('RGB', (W, H), (20, 20, 24))
        _blur[src] = cover(grade(im, sat=.3, bri=.35), W, H).filter(ImageFilter.GaussianBlur(28))
    return _blur[src]
def kb(img, t, a, b, z0, z1, c0, c1):
    p = eio(prog(t, a, b)); z = z0 + (z1 - z0) * p; cx = c0[0] + (c1[0] - c0[0]) * p; cy = c0[1] + (c1[1] - c0[1]) * p
    bw, bh = img.size; cw, ch = bw / z, bh / z
    x0 = clamp(cx * bw - cw / 2, 0, bw - cw); y0 = clamp(cy * bh - ch / 2, 0, bh - ch)
    return img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
class Video:
    def __init__(s, src, off=0., g=None, w=0, h=0): s.w, s.h = w or W, h or H; s.src, s.off, s.g, s.p, s.i = P(src), off, g or {}, None, -1
    ouverts = []   # les clips déjà passés sont refermés : sinon la mémoire se remplit sur les vidéos longues
    def _open(s):
        if s.p: s.p.kill(); s.p.wait()
        if s in Video.ouverts: Video.ouverts.remove(s)
        while len(Video.ouverts) >= 8: v = Video.ouverts.pop(0); v.p.kill(); v.p.wait(); v.p = None
        Video.ouverts.append(s)
        s.p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-ss', str(s.off), '-stream_loop', '-1', '-i', s.src, '-vf',
            f'scale={s.w}:{s.h}:force_original_aspect_ratio=increase,crop={s.w}:{s.h},fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL); s.i = -1
    def frame(s, k):
        if s.p is None or k <= s.i: s._open()
        elif Video.ouverts[-1] is not s: Video.ouverts.remove(s); Video.ouverts.append(s)
        while s.i < k:
            buf = s.p.stdout.read(s.w * s.h * 3); s.i += 1
            if len(buf) < s.w * s.h * 3: s._open(); continue
            s.last = buf
        im = Image.frombytes('RGB', (s.w, s.h), s.last)
        return grade(im, **s.g) if s.g else im

# ---------- texte (sprites en cache) ----------
_spr = {}
def sprite(text, w, size, col, track=0, shadow=True):
    k = (text, w, size, col, track, shadow)
    if k in _spr: return _spr[k]
    f = F(w, size); fs = ImageFont.truetype(SECOURS, max(1, round(size * ECH))); d0 = ImageDraw.Draw(Image.new('L', (1, 1)))
    fl = lambda c: fs if c in '→←↑↓✓✗' else f   # signes absents de Poppins
    if any(fl(c) is fs for c in text) and not track: track = .01   # dessin lettre par lettre
    tw = sum(d0.textlength(c, font=fl(c)) + track for c in text) - track if track else d0.textlength(text, font=f)
    asc, desc = f.getmetrics(); pad = 30
    im = Image.new('RGBA', (int(tw) + 2 * pad, asc + desc + 2 * pad), (0, 0, 0, 0))
    def draw(dd, fill, dx=0, dy=0):
        x = pad + dx
        if track:
            for c in text: dd.text((x, pad + dy + (asc if fl(c) is fs else 0)), c, font=fl(c), fill=fill, anchor='ls' if fl(c) is fs else 'la'); x += dd.textlength(c, font=fl(c)) + track
        else: dd.text((x, pad + dy), text, font=f, fill=fill)
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); draw(ImageDraw.Draw(sh), (0, 0, 0, 180), 2, 3)
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    draw(ImageDraw.Draw(im), col + (255,))
    _spr[k] = (im, pad, asc); return _spr[k]
def put(lay, text, xy, w='bold', size=60, col='blanc', anchor='lm', alpha=1., track=0, dy=0, shadow=True):
    if alpha <= 0 or not text: return 0
    im, pad, asc = sprite(text, w, size, C(col), track, shadow)
    tw = im.width - 2 * pad; th = im.height - 2 * pad
    x, y = xy; y += dy
    x -= {'l': 0, 'm': tw / 2, 'r': tw}[anchor[0]]
    y -= {'t': 0, 'm': asc * .665, 'b': asc, 's': asc}[anchor[1]]
    if alpha < 1:
        im = im.copy(); a = im.getchannel('A').point(lambda v: int(v * alpha)); im.putalpha(a)
    lay.alpha_composite(im, (int(x - pad), int(y - pad))); return tw
def ap(t, a, out=None, d=.45):
    v = eo(prog(t, a, a + d))
    if out is not None: v *= 1 - prog(t, out, out + .35)
    return v

# ---------- éléments ----------
def el_texte(lay, e, t):
    a = R(e['at']); o = R(e['out']) if 'out' in e else None; p = ap(t, a, o)
    put(lay, e['text'], e.get('pos', [960, 540]), e.get('weight', 'bold'), e.get('size', 60), e.get('color', 'blanc'),
        e.get('anchor', 'mm'), p, e.get('track', 0), (1 - p) * 24)
def el_compteur(lay, e, t):
    a = R(e['at']); o = R(e['out']) if 'out' in e else None; p = ap(t, a, o)
    if p <= 0: return
    v = e['value'] * eo(prog(t, a, a + e.get('duree', 1.3))); dec = e.get('decimals', 0)
    s = e.get('prefix', '') + f"{v:,.{dec}f}".replace(',', ' ').replace('.', ',') + e.get('suffix', '')
    pos = e.get('pos', [960, 500]); f = F('black', e.get('size', 150)); d = ImageDraw.Draw(lay)
    d.text((pos[0] + 3, pos[1] + 4), s, font=f, fill=(0, 0, 0, int(150 * p)), anchor=e.get('anchor', 'mm'))
    d.text((pos[0], pos[1] + (1 - p) * 24), s, font=f, fill=C(e.get('color', 'blanc')) + (int(255 * p),), anchor=e.get('anchor', 'mm'))
def el_bandeau(lay, e, t):
    a = R(e['at']); o = R(e['out']) if 'out' in e else None; p = ap(t, a, o, .6)
    if p <= 0: return
    om = Image.new('RGBA', (W, H), (0, 0, 0, 0)); om.paste((8, 9, 12), (0, 0, W, H)); om.putalpha(OMBRE.point(lambda v: int(v * p))); lay.alpha_composite(om)   # ombre : lisible sur une image claire
    x, y = 120, H - 230; ImageDraw.Draw(lay).rectangle((x, y, x + 6, y + 118), fill=COL['ambre'] + (int(255 * p),))
    put(lay, e.get('kicker', ''), (x + 34, y + 22), 'kicker', 30, 'ambre', 'lm', ap(t, a + .05, o), 6)
    put(lay, e['title'], (x + 34, y + 82), 'bold', 54, 'blanc', 'lm', ap(t, a + .2, o))
def el_etapes(lay, e, t):
    dimt = R(e['dim_at']) if 'dim_at' in e else 1e9; fade = 1 - .45 * prog(t, dimt, dimt + .4)
    for i, it in enumerate(e['items']):
        a = R(it['at']); p = ap(t, a); y = e.get('y', 280) + i * 130
        put(lay, it.get('n', f"{i+1:02d}"), (130, y), 'black', 64, 'ambre', 'lm', p * fade)
        put(lay, it['text'], (250, y), 'bold', 58, 'blanc', 'lm', p * fade)
def el_stats(lay, e, t):
    items = e['items']; n = len(items); d = ImageDraw.Draw(lay); y = e.get('y', 600)
    for i, it in enumerate(items):
        a = R(it['at']);
        if t < a: continue
        cx = W / 2 + (i - (n - 1) / 2) * e.get('ecart', 760); p = eo(prog(t, a, a + 1.1))
        el_compteur(lay, {'at': a, 'value': it['value'], 'prefix': it.get('prefix', ''), 'suffix': it.get('suffix', ' %'), 'decimals': it.get('decimals', 0), 'pos': [cx, y], 'size': 170, 'duree': 1.1}, t)
        put(lay, it['label'].upper(), (cx, y + 120), 'kicker', 34, 'ambre', 'mm', ap(t, a + .15), 6)
        if it.get('barre', True) and it.get('suffix', ' %').strip() == '%':
            bx = cx - 260; d.rounded_rectangle((bx, y + 180, bx + 520, y + 192), 6, fill=(255, 255, 255, 40))
            d.rounded_rectangle((bx, y + 180, bx + int(520 * it['value'] / 100 * p), y + 192), 6, fill=COL['ambre'] + (255,))
def el_barres(lay, e, t):
    d = ImageDraw.Draw(lay); a0 = R(e['at']) if 'at' in e else 0
    put(lay, e.get('kicker', ''), (160, 200), 'kicker', 34, 'ambre', 'lm', ap(t, a0), 6)
    put(lay, e.get('title', ''), (160, 262), 'bold', 56, 'blanc', 'lm', ap(t, a0 + .2))
    mx = max(it['value'] for it in e['items']); MAXW = e.get('largeur', 1250)
    for i, it in enumerate(e['items']):
        a = R(it['at'])
        if t < a: continue
        y = e.get('y', 470) + i * 200; p = eo(prog(t, a, a + 1.2)); wv = int(MAXW * it['value'] / mx * p)
        put(lay, it['label'], (160, y - 40), 'semibold', 40, 'clair', 'lm', ap(t, a))
        d.rectangle((160, y, 160 + max(wv, 1), y + 90), fill=C(it.get('color', 'ambre')) + (255,))
        dec = it.get('decimals', 1); s = f"{it['value']*p:,.{dec}f}".replace(',', ' ').replace('.', ',') + it.get('unit', '')
        f = F('black', 64); d.text((160 + wv + 30, y + 45), s, font=f, fill=COL['blanc'] + (int(255 * ap(t, a + .3)),), anchor='lm')
def el_citation(lay, e, t):
    a = R(e['at']); o = R(e['out']) if 'out' in e else None; p = ap(t, a, o, .7)
    if p <= 0: return
    put(lay, '«', (W / 2, 330), 'black', 160, 'ambre', 'mm', p)
    lines = e['text'].split('\n')
    for i, l in enumerate(lines): put(lay, l, (W / 2, 470 + i * 80), 'semibold', 62, 'blanc', 'mm', p, dy=(1 - p) * 20)
    if e.get('author'): put(lay, e['author'], (W / 2, 470 + len(lines) * 80 + 40), 'kicker', 30, 'gris', 'mm', ap(t, a + .4, o), 5)
def el_cartouche(lay, e, t):
    """texte ambre sur bande noire : lisible par-dessus un document"""
    a = R(e['at']); o = R(e['out']) if 'out' in e else None; p = ap(t, a, o)
    if p <= 0: return
    x, y = e.get('pos', [960, 900]); sz = e.get('size', 64); w = F('black', sz).getlength(e['text']) / 2 + 44; h = sz * .85; dy = (1 - p) * 24
    ImageDraw.Draw(lay).rounded_rectangle((x - w, y - h + dy, x + w, y + h + dy), 10, fill=(12, 12, 14, int(238 * p)))
    put(lay, e['text'], (x, y), 'black', sz, e.get('color', 'ambre'), 'mm', p, dy=dy, shadow=False)
def el_source(lay, e, t):
    w = F('petit', 28).getlength(e['text']); ImageDraw.Draw(lay).rounded_rectangle((104, H - 92, 136 + w, H - 42), 6, fill=(12, 12, 14, 170))   # lisible aussi sur un document
    put(lay, e['text'], (120, H - 56), 'petit', 28, (215, 213, 207), 'ls', .92, shadow=False)
def el_tag(lay, e, t):
    put(lay, e.get('text', "IMAGE D'ILLUSTRATION"), (W - 60, 60), 'petit', 22, (220, 218, 212), 'rs', .6, 3, shadow=False)
def el_final(lay, e, t):
    """une phrase en deux couleurs : 'avant' en blanc, 'fin' en ambre (apparaît à 'at_fin')"""
    a = R(e['at']); p = ap(t, a)
    if p <= 0: return
    w1 = sprite(e['avant'], 'black', e.get('size', 96), COL['blanc'])[0].width - 60
    w2 = sprite(e['fin'], 'black', e.get('size', 96), COL['ambre'])[0].width - 60
    x = W / 2 - (w1 + w2) / 2; y = e.get('y', H / 2 + 50)
    put(lay, e['avant'], (x, y), 'black', e.get('size', 96), 'blanc', 'lm', p, dy=(1 - p) * 24)
    put(lay, e['fin'], (x + w1, y), 'black', e.get('size', 96), 'ambre', 'lm', ap(t, R(e['at_fin'])))
def el_soustitres(lay, e, t):
    """mots affichés par petits groupes, calés sur la voix (Shorts)"""
    for s in TIM:
        if not (s['start'] - .05 <= t <= s['end'] + .35): continue
        g, cur = [], []
        for w in s['words']:
            if re.sub(r'\W', '', w[2]) == '' and cur: cur[-1] = [cur[-1][0], w[1], cur[-1][2] + ' ' + w[2]]; continue
            if cur and len(' '.join(x[2] for x in cur + [w])) > e.get('max', 17): g.append(cur); cur = []
            cur = cur + [list(w)]
        if cur: g.append(cur)
        k = max((i for i, c in enumerate(g) if c[0][0] - .05 <= t), default=0); txt = ' '.join(x[2] for x in g[k])
        sz = e.get('size', 92)
        put(lay, txt, e.get('pos', [W // 2, int(H * .7)]), 'black', sz, e.get('color', 'blanc'), 'mm', eo(prog(t, g[k][0][0] - .05, g[k][0][0] + .08)))
        return
def el_tableau(lay, e, t):
    """tableau comparatif : les lignes arrivent une à une, "fort": true met la ligne en ambre"""
    d = ImageDraw.Draw(lay); a0 = R(e['at']); x0, x1 = e.get('x', [160, W - 160]); y = e.get('y', 400); hl = e.get('hauteur', 104); tc = e.get('taille', 42)   # taille : corps des cellules
    put(lay, e.get('kicker', ''), (x0, 190), 'kicker', 32, 'ambre', 'lm', ap(t, a0), 6)
    put(lay, e.get('title', ''), (x0, 252), 'bold', 54, 'blanc', 'lm', ap(t, a0 + .15))
    n = len(e['colonnes']); w0 = e.get('premiere', .4) * (x1 - x0)
    def bord(j): return x0 + 24 if j == 0 else x0 + w0 + (x1 - x0 - w0) * j / (n - 1) - 24   # 1re colonne à gauche, chiffres alignés à droite
    for j, c in enumerate(e['colonnes']): put(lay, c, (bord(j), y - 34), 'kicker', round(30 * tc / 42), 'gris', 'lm' if j == 0 else 'rm', ap(t, a0 + .3), 2)
    for i, l in enumerate(e['lignes']):
        a = R(l['at']); p = ap(t, a); yy0 = y + i * hl
        if p <= 0: continue
        fond = COL['ambre'] + (int(46 * p),) if l.get('fort') else (255, 255, 255, int((16 if i % 2 else 26) * p))
        lay.paste(Image.new('RGBA', (int(x1 - x0), hl - 8), fond), (int(x0), int(yy0)))
        if l.get('fort'): d.rectangle((x0, yy0, x0 + 6, yy0 + hl - 9), fill=COL['ambre'] + (int(255 * p),))
        for j, c in enumerate(l['cells']):
            put(lay, str(c), (bord(j), yy0 + hl / 2 - 2), 'semibold' if j == 0 else 'black', tc, 'ambre' if l.get('fort') and j else 'blanc', 'lm' if j == 0 else 'rm', p, dy=(1 - p) * 14)
def el_courbe(lay, e, t):
    """courbe qui se trace dans le temps ; points : [{"label": "2021", "value": 245}, ...], l'axe part de zéro"""
    a = R(e['at']); p = eio(prog(t, a + .4, a + .4 + e.get('duree', 3.0))); al = ap(t, a)
    if al <= 0: return
    d = ImageDraw.Draw(lay); x0, y0, x1, y1 = e.get('cadre', [200, 400, W - 260, 850]); pts = e['points']; n = len(pts); dec = e.get('decimals', 0)
    put(lay, e.get('kicker', ''), (160, 190), 'kicker', 32, 'ambre', 'lm', al, 6); put(lay, e.get('title', ''), (160, 252), 'bold', 54, 'blanc', 'lm', ap(t, a + .15))
    lo = min(0, min(q['value'] for q in pts)); hi = max(0, max(q['value'] for q in pts)); Y = lambda v: y1 - (v - lo) / ((hi - lo) or 1) * (y1 - y0)
    d.line((x0 - 20, Y(0), x1 + 20, Y(0)), fill=(255, 255, 255, int(90 * al)), width=2)
    xy = [(x0 + (x1 - x0) * i / (n - 1), Y(q['value'])) for i, q in enumerate(pts)]; pos = p * (n - 1); k = int(pos)
    tr = xy[:k + 1]
    if k < n - 1: f = pos - k; tr = tr + [(xy[k][0] + (xy[k + 1][0] - xy[k][0]) * f, xy[k][1] + (xy[k + 1][1] - xy[k][1]) * f)]
    if len(tr) > 1 and p > 0:
        aire = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(aire).polygon(tr + [(tr[-1][0], Y(0)), (tr[0][0], Y(0))], fill=COL['ambre'] + (38,)); lay.alpha_composite(aire)
        d.line(tr, fill=COL['ambre'] + (255,), width=7, joint='curve')
    for i, q in enumerate(pts):
        put(lay, q['label'], (xy[i][0], y1 + 50), 'medium', 32, 'gris', 'mm', al)
        v = clamp((pos - i) * 4 + 1) if p > 0 else 0
        if v <= 0: continue
        r = 10; d.ellipse((xy[i][0] - r, xy[i][1] - r, xy[i][0] + r, xy[i][1] + r), fill=COL['blanc'] + (int(255 * v),))
        put(lay, f"{q['value']:,.{dec}f}".replace(',', ' ').replace('.', ',') + e.get('unit', ''), (xy[i][0], xy[i][1] - (48 if q['value'] >= 0 else -48)), 'black', 40, 'ambre' if i == n - 1 else 'blanc', 'mm', v)
def el_repartition(lay, e, t):
    """une somme découpée en parts (« où vont tes 100 € ») : chaque part apparaît quand la voix la cite"""
    d = ImageDraw.Draw(lay); a0 = R(e['at']); x0, x1 = 160, W - 160; y = e.get('y', 480); h = 150; tot = e.get('total', sum(i['value'] for i in e['items'])); dec = e.get('decimals', 0)
    put(lay, e.get('kicker', ''), (x0, 190), 'kicker', 32, 'ambre', 'lm', ap(t, a0), 6); put(lay, e.get('title', ''), (x0, 252), 'bold', 54, 'blanc', 'lm', ap(t, a0 + .15))
    lay.paste(Image.new('RGBA', (x1 - x0, h), (255, 255, 255, int(28 * ap(t, a0)))), (x0, y)); x = x0; pal = ['ambre', (176, 172, 163), (122, 119, 112), (84, 82, 78)]
    for i, it in enumerate(e['items']):
        a = R(it['at']); w = (x1 - x0) * it['value'] / tot; p = eo(prog(t, a, a + .9)); c = C(it.get('color', pal[i % 4])); al = ap(t, a + .2)
        if p > 0: d.rectangle((x, y, x + max(2, w * p - 4), y + h), fill=c + (255,))
        ly = y + h + 80 + i * 72   # légende en liste : lisible même quand une part est minuscule
        if al > 0:
            d.rectangle((x0, ly - 16, x0 + 32, ly + 16), fill=c + (int(255 * al),))
            put(lay, it['label'], (x0 + 60, ly), 'semibold', 40, 'blanc', 'lm', al)
            put(lay, f"{it['value']:,.{dec}f}".replace(',', ' ').replace('.', ',') + e.get('unit', ' €'), (x1, ly), 'black', 44, 'ambre' if c == COL['ambre'] else 'blanc', 'rm', al)
        x += w
# personnages (CurioScope) : la bouche suit la voix, les yeux clignent, léger balancement
_pers, _env = {}, []
def voix_niveau(t):
    if not _env:
        y, sr = sf.read(P('voice.wav'), dtype='float32'); p = sr // FPS; e = np.sqrt((y[:len(y) // p * p].reshape(-1, p) ** 2).mean(1)); _env.append(e / np.percentile(e, 95))
    e = _env[0]; return float(e[min(len(e) - 1, max(0, int(t * FPS)))])
def el_perso(lay, e, t):
    """{"type":"perso","nom":"lou","at":…,"out":…,"pos":[x,bas],"hauteur":760,"parle":true,"cote":"bas"}"""
    a = R(e['at']); o = R(e['out']) if 'out' in e else None
    p = eo(prog(t, a, a + .55)) * (1 - (eio(prog(t, o, o + .4)) if o is not None else 0))
    if p <= 0: return
    n = voix_niveau(t) if e.get('parle') else 0; b = 'ouvert' if n > .62 or e.get('content') else 'mi' if n > .28 else 'ferme'
    y = 'clos' if (t + e.get('phase', 0)) % 3.7 < .14 else 'ouvert'; h = e.get('hauteur', 760); k = (e['nom'], y, b, h)
    if k not in _pers:
        im = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'curioscope', 'persos', f'{e["nom"]}_{y}_{b}.png')); _pers[k] = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    im = _pers[k]; ph = t + e.get('phase', 0); ang = (3.0 if e['nom'] == 'globi' else .9) * np.sin(ph * 2.1); im = im.rotate(ang, Image.BICUBIC, center=(im.width / 2, im.height))
    bob = (12 if e['nom'] == 'globi' else 3) * np.sin(ph * 2.6); x, yb = e['pos']; yy_ = int(yb - h + bob + (1 - p) * (h + 60)); xx_ = int(x - im.width / 2)
    if yy_ < H: lay.alpha_composite(im.crop((0, 0, im.width, min(im.height, H - yy_))), (max(0, xx_), max(0, yy_)))
_tel = {}
def el_telephones(lay, e, t):
    """téléphones dessinés avec de vrais clips dedans ; items : {x, at, label, couleur, clips:[[t, src, debut], …], eteint, heure}"""
    d = ImageDraw.Draw(lay); h = e.get('hauteur', 800); w = int(h * .5); y0 = e.get('y', 150); b = 14
    for i, it in enumerate(e['items']):
        a = R(it['at']); p = ap(t, a, d=.6)
        if p <= 0: continue
        x0 = int(it['x'] - w / 2); y = int(y0 + (1 - p) * 140); c = C(it.get('couleur', 'ambre'))
        d.rounded_rectangle((x0 - b, y - b, x0 + w + b, y + h + b), 62, fill=(8, 9, 12, int(255 * p)), outline=c + (int(255 * p),), width=6)
        cl = it['clips']; j = max([m for m, q in enumerate(cl) if R(q[0]) <= t] or [0]); k = (id(it), j)
        if k not in _tel: _tel[k] = (Video(cl[j][1], cl[j][2], {'sat': 1.1, 'bri': 1.0}, w // 2 * 2, h // 2 * 2), Image.new('L', (w // 2 * 2, h // 2 * 2), 0)); ImageDraw.Draw(_tel[k][1]).rounded_rectangle((0, 0, w - 1, h - 1), 48, fill=255)
        v, m = _tel[k]; im = v.frame(max(0, int((t - max(a, R(cl[j][0]) if j else a)) * FPS))).convert('RGB'); q = 0
        if 'eteint' in it: q = eio(prog(t, R(it['eteint']), R(it['eteint']) + .35)); im = Image.blend(im, Image.new('RGB', im.size), .97 * q)
        lay.paste(im, (x0, y), m.point(lambda z: int(z * p)))
        d.rounded_rectangle((x0 + w / 2 - 52, y + 16, x0 + w / 2 + 52, y + 42), 13, fill=(5, 5, 7, int(255 * p)))
        if q < 1 and p == 1:   # boutons de l'application (dessin neutre)
            al = int(235 * (1 - q)); cx = x0 + w - 44; cy = y + h - 250; pul = 1 + .12 * max(0, np.sin(t * 5)); r = 13 * pul
            d.ellipse((cx - 2 * r + 1, cy - r, cx + 1, cy + r), fill=(255, 70, 90, al)); d.ellipse((cx - 1, cy - r, cx + 2 * r - 1, cy + r), fill=(255, 70, 90, al)); d.polygon([(cx - 1.9 * r, cy + .5 * r), (cx + 1.9 * r, cy + .5 * r), (cx, cy + 2.3 * r)], fill=(255, 70, 90, al))
            d.rounded_rectangle((cx - 22, cy + 62, cx + 22, cy + 94), 12, fill=(255, 255, 255, al)); d.polygon([(cx - 12, cy + 92), (cx + 2, cy + 92), (cx - 14, cy + 106)], fill=(255, 255, 255, al)); d.polygon([(cx - 20, cy + 158), (cx - 20, cy + 134), (cx + 22, cy + 146)], fill=(255, 255, 255, al))
        if q > 0 and it.get('heure'): put(lay, it['heure'], (it['x'], y + h / 2), 'black', 84, 'blanc', 'mm', q)
        if it.get('barre'): bq = ap(t, R(it['barre'])); L = w * .42 * bq; cy = y + h / 2; [d.line((it['x'] - s_ * L, cy - L, it['x'] + s_ * L, cy + L), fill=(235, 60, 50, int(255 * bq)), width=26) for s_ in (1, -1)] if bq > 0 else None
        put(lay, it.get('label', ''), (it['x'], y0 - 62), 'black', 58, it.get('couleur', 'ambre'), 'mm', p)
_pap = {}
def el_papier(lay, e, t):
    """étiquette en papier déchiré (police Bricolage) : at, text, pos, size, color = encre, bg = papier, r = angle ; animée à 12 images par seconde"""
    a = R(e['at']); o = R(e['out']) if 'out' in e else 1e9
    if t < a or t >= o: return
    k = (e['text'], e.get('size', 110), str(e.get('bg')), str(e.get('color')), e.get('r', -1.5))
    if k not in _pap:
        import random
        f = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'polices', 'Bricolage-Condense.ttf'), k[1]); g = random.Random(len(k[0]) * 7 + k[1])
        w = f.getlength(k[0]) + k[1] * .5; h = k[1] * 1.2; m = 40; im = Image.new('RGBA', (int(w) + 2 * m, int(h) + 2 * m), (0, 0, 0, 0))
        def bord(j, d):
            P = []
            for (x0, y0), (x1, y1) in (((0, 0), (w, 0)), ((w, 0), (w, h)), ((w, h), (0, h)), ((0, h), (0, 0))):
                n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 20)); P += [(m + x0 + (x1 - x0) * i / n + g.uniform(-j, j) + (d if x0 + x1 > w else -d) * (y0 != y1), m + y0 + (y1 - y0) * i / n + g.uniform(-j, j) + (d if y0 + y1 > h else -d) * (x0 != x1)) for i in range(n)]
            return P
        s_ = Image.new('RGBA', im.size, (0, 0, 0, 0)); B = bord(3.5, 3); ImageDraw.Draw(s_).polygon([(x + 5, y + 8) for x, y in B], fill=(30, 18, 8, 150)); im.alpha_composite(s_.filter(ImageFilter.GaussianBlur(6)))
        d = ImageDraw.Draw(im); d.polygon(B, fill=(255, 250, 238, 255)); d.polygon(bord(3, -1), fill=C(e.get('bg', [251, 243, 226])) + (255,))
        d.text((m + w / 2, m + h * .5), k[0], font=f, fill=C(e.get('color', [42, 37, 35])) + (255,), anchor='mm'); _pap[k] = im.rotate(-k[4], resample=Image.BICUBIC, expand=True)
    im = _pap[k]; q = int((t - a) * 12); z = (1.22, 1.08, .97)[q] if q < 3 else 1
    if z != 1: im = im.resize((int(im.width * z), int(im.height * z)), Image.BICUBIC)
    x, y = e.get('pos', [960, 540]); X, Y = int(x - im.width / 2), int(y - im.height / 2); cx, cy = max(0, -X), max(0, -Y)
    lay.alpha_composite(im, (max(0, X), max(0, Y)), (cx, cy, min(im.width, cx + W - max(0, X)), min(im.height, cy + H - max(0, Y))))
GRAD = Image.fromarray(np.tile((np.clip(1.25 - np.linspace(0, 1, W) * 1.7, 0, 1) * 235).astype(np.uint8), (H, 1)), 'L')
OMBRE = Image.fromarray(np.tile((np.clip((np.arange(H) - (H - 420)) / 260, 0, 1)[:, None] * 205).astype(np.uint8), (1, W)), 'L')
EL = dict(texte=el_texte, papier=el_papier, compteur=el_compteur, bandeau=el_bandeau, etapes=el_etapes, stats=el_stats, barres=el_barres,
          citation=el_citation, source=el_source, tag=el_tag, final=el_final, soustitres=el_soustitres, cartouche=el_cartouche,
          tableau=el_tableau, courbe=el_courbe, repartition=el_repartition, perso=el_perso, telephones=el_telephones)

# ---------- scènes ----------
_docs = {}
def doc_card(src, maxw, maxh=520, net=1):   # net : résolution multipliée (texte net quand on zoome)
    maxw, maxh, m = int(maxw * net), int(maxh * net), int(34 * net); k = (src, maxw, maxh)
    if k not in _docs:
        d = Image.open(P(src)).convert('RGB'); s = maxw / d.width; d = d.resize((maxw, int(d.height * s)), Image.LANCZOS)
        if d.height > maxh: s2 = maxh / d.height; d = d.resize((int(d.width * s2), maxh), Image.LANCZOS)
        meta = json.load(open(P(src[:-4] + '.json'))) if os.path.exists(P(src[:-4] + '.json')) else {}
        web = meta.get('vraie_capture') or src.endswith('_titre.png')   # vraie capture de site : le bord prend la couleur de la page
        card = Image.new('RGB', (d.width + 2 * m, d.height + 2 * m), d.getpixel((2, d.height - 3)) if web else (250, 248, 243)); card.paste(d, (m, m))
        _docs[k] = (card, meta.get('hl'))
    return _docs[k]
_vids = {}
def scene_frame(sc, t, a, b):
    typ = sc.get('type', 'photo'); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    g = dict(SPEC.get('rendu', {})) if typ != 'fond' else {}; g |= {k: sc[k] for k in ('sat', 'con', 'bri', 'warm', 'bw') if k in sc}
    if typ == 'photo':
        z = sc.get('zoom', [1.0, 1.15]); c = sc.get('centre', [[.5, .5], [.5, .5]])
        img = kb(photo(sc['src'], **g), t, a, b + .5, z[0], z[1], c[0], c[1])
    elif typ == 'video':
        k = id(sc)
        if k not in _vids: _vids[k] = Video(sc['src'], sc.get('debut', 0), g)
        img = _vids[k].frame(max(0, int((t - a) * FPS)))
    else:
        img = blurbg(sc.get('fond')).copy()
    if sc.get('assombrir'): img = Image.blend(img, BLACK, sc['assombrir'])
    if sc.get('degrade_gauche'): img = Image.composite(BLACK, img, GRAD.point(lambda v: int(v * eo(prog(t, a + .2, a + .8)))))
    if typ == 'doc':
        card, hl = doc_card(sc['src'], sc.get('largeur', 1500), sc.get('hauteur', 520), net := max(1, min(3, sc.get('zoom_hl', 1))))
        p = eio(prog(t, a, b)); s = 1 + .06 * p
        q = eio(prog(t, R(sc['entourer']) - .1, R(sc['entourer']) + .9)) if (hl and 'entourer' in sc and sc.get('zoom_hl')) else 0
        s *= 1 + (sc.get('zoom_hl', 1) - 1) * q   # zoom sur la ligne surlignée (lisible sur téléphone)
        cw, ch = int(card.width * s / net), int(card.height * s / net)
        apr = ap(t, a + .1, d=.6); up = eio(prog(t, R(sc['monter']), R(sc['monter']) + .7)) * sc.get('monter_px', 300) if 'monter' in sc else 0
        y = int(H / 2 - ch / 2 + sc.get('dy', 0) - up + (1 - apr) * 40); x = int(W / 2 - cw / 2)
        if q:
            hx = 34 * s + (hl['x'] + hl['w'] / 2) * (cw - 68 * s); hy = 34 * s + (hl['y'] + hl['h'] / 2) * (ch - 68 * s)
            x = int(x + (0 if sc.get('fixe_x') else W / 2 - hx - x) * q); y = int(y + (H / 2 + sc.get('dy_hl', 0) - hy - y) * q)
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((x + 10, y + 16, x + cw + 10, y + ch + 22), fill=(0, 0, 0, int(170 * apr)))
        lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
        vx0, vy0, vx1, vy1 = max(0, x), max(0, y), min(W, x + cw), min(H, y + ch)   # on ne calcule que la partie visible
        if vx1 > vx0 and vy1 > vy0:
            fx, fy = card.width / cw, card.height / ch
            cl = card.resize((vx1 - vx0, vy1 - vy0), Image.BICUBIC, box=((vx0 - x) * fx, (vy0 - y) * fy, (vx1 - x) * fx, (vy1 - y) * fy), reducing_gap=2.0).convert('RGBA')
            cl.putalpha(int(255 * apr)); lay.alpha_composite(cl, (vx0, vy0))
        if hl and 'entourer' in sc:
            pe = ap(t, R(sc['entourer']), d=.4); inner_h = ch - 68 * s
            ry = y + 34 * s + hl['y'] * inner_h; rh = hl['h'] * inner_h
            rx = x + 34 * s + hl['x'] * (cw - 68 * s); rw = hl['w'] * (cw - 68 * s)
            ImageDraw.Draw(lay).rounded_rectangle((rx - 14, ry - 8, rx + rw + 14, ry + rh + 8), 6, outline=COL['ambre'] + (int(255 * pe),), width=5)
    if sc.get('illustration'): el_tag(lay, {}, t)
    if sc.get('credit'): put(lay, sc['credit'], (W - 60, H - 40), 'petit', 20, (210, 208, 202), 'rs', .7, shadow=False)
    for e in sc.get('elements', []): EL[e['type']](lay, e, t)
    img = img.convert('RGBA'); img.alpha_composite(lay); return img.convert('RGB')

SC = SPEC['scenes']; ST = [R(s['start']) for s in SC] + [DUR + 1]; ST[0] = 0.0
XF = SPEC.get('fondu', .5)
yy, xx = np.mgrid[0:H, 0:W]; rr = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
VIG = Image.fromarray((np.clip((rr - .55) / .9, 0, 1) ** 1.6 * SPEC.get('vignette', 200)).astype(np.uint8), 'L')
rng = np.random.default_rng(1)
GRAIN = [Image.fromarray((128 + rng.normal(0, 22, (H // 2, W // 2))).clip(0, 255).astype(np.uint8), 'L').resize((W, H)).convert('RGB') for _ in range(6)]
def frame(t):
    i = max(k for k in range(len(SC)) if ST[k] <= t)
    im = scene_frame(SC[i], t, ST[i], ST[i + 1])
    if i > 0 and t < ST[i] + XF: im = Image.blend(scene_frame(SC[i - 1], t, ST[i - 1], ST[i]), im, eio((t - ST[i]) / XF))
    im = Image.composite(BLACK, im, VIG); im = Image.blend(im, GRAIN[int(t * FPS) % 6], SPEC.get('grain', .06))
    f = min(prog(t, 0, .6), 1 - prog(t, DUR - 1.4, DUR - .2))
    return Image.blend(BLACK, im, clamp(f)) if f < 1 else im

if __name__ == '__main__':
    if '--apercu' in sys.argv:
        os.makedirs(P('apercus'), exist_ok=True); ts = [float(x) for x in sys.argv[sys.argv.index('--apercu') + 1:]]
        ims = []
        for t in ts: im = frame(t); im.save(P('apercus', f'{t:06.2f}.png')); ims.append(im.resize((960, 540)))
        sheet = Image.new('RGB', (1920, 540 * ((len(ims) + 1) // 2)))
        for k, im in enumerate(ims): sheet.paste(im, ((k % 2) * 960, (k // 2) * 540))
        sheet.save(P('apercus', 'planche.png')); print('aperçus :', P('apercus', 'planche.png')); sys.exit()
    # rendu en parallèle : un processus par cœur, un tronçon chacun, puis assemblage avec le son
    if '--troncon' in sys.argv:
        j = sys.argv.index('--troncon'); k0, k1, out = int(sys.argv[j + 1]), int(sys.argv[j + 2]), sys.argv[j + 3]
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
            '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-threads', '2', out], stdin=subprocess.PIPE)
        for k in range(k0, k1):
            p.stdin.write(frame(k / FPS).tobytes())
            if (k - k0) % 300 == 0: print(f'tronçon {k0} : {k - k0}/{k1 - k0}', flush=True)
        p.stdin.close(); sys.exit(p.wait())
    n = os.cpu_count() or 2; b = [N * i // n for i in range(n + 1)]; parts = [os.path.abspath(P(f'troncon_{i}.mp4')) for i in range(n)]
    ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__), D, '--troncon', str(b[i]), str(b[i + 1]), parts[i]]) for i in range(n)]
    if any([p.wait() for p in ps]): sys.exit('échec du rendu')
    liste = P('troncons.txt'); open(liste, 'w').write(''.join(f"file '{x}'\n" for x in parts))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', liste, '-i', P('mix.wav'), '-c:v', 'copy',
        '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', P('video.mp4')], check=True)
    for x in parts + [liste]: os.remove(x)
    print('vidéo :', P('video.mp4'))
