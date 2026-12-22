# Miniatures YouTube 1280x720 (3 modèles), décrites dans <dossier>/miniatures.json.
# usage : python3 miniatures.py <dossier_video>   -> <dossier>/miniatures/<nom>.jpg
# Modèles :
#  "photo_texte" : {"src", "zoom", "centre":[x,y], "ligne1", "ligne2", "cercle":[x0,y0,x1,y1]}   gros texte jaune + bandeau rouge
#  "pas_ca"      : {"gauche", "droite", "zoom_droite", "centre_droite":[x,y], "texte_gauche", "texte_droite", "cercle":[...]}
#  "preuve"      : {"capture", "colonnes":[[x0,x1],[x0,x1]] (pixels de la capture), "titre", "bandeau"}
#  "choc"        : {"src", "cadre":[x0,y0,x1,y1] (fractions de la photo : le sujet), "gros", "petit", "taille"}   sujet net à droite, texte énorme à gauche, sans chevauchement
# Couleurs : "marque": "ikea" sur chaque miniature (voir miniatures/couleurs.json) ; sans marque : jaune et rouge.
import sys, os, json, numpy as np
from PIL import Image, ImageColor, ImageDraw, ImageFont, ImageEnhance, ImageFilter
D = sys.argv[1]; P = lambda *a: os.path.join(D, *a); W, H = 1280, 720
BLK = lambda s: ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-Black.otf", s)
YEL, RED, WHITE = (255, 214, 0), (230, 30, 35), (255, 255, 255)
COUL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'miniatures', 'couleurs.json')))
BANDE, TB = RED, WHITE
def clamp(v, a, b): return max(a, min(b, v))
def cover(path, zoom=1., cx=.5, cy=.5, w=W, h=H):
    im = Image.open(P(path)).convert('RGB'); s = max(w / im.width, h / im.height) * zoom
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    x = int(clamp(cx * im.width - w / 2, 0, im.width - w)); y = int(clamp(cy * im.height - h / 2, 0, im.height - h))
    return im.crop((x, y, x + w, y + h))
def pop(im): return ImageEnhance.Brightness(ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.25)).enhance(1.3)).enhance(1.08)
def txt(d, xy, s, size, fill, anchor='la'): d.text(xy, s, font=BLK(size), fill=fill, anchor=anchor, stroke_width=10, stroke_fill=(0, 0, 0))
def fit(d, s, size, maxw):
    while d.textlength(s, font=BLK(size)) > maxw and size > 40: size -= 4
    return size
def band(d, xy, s, size, pad=18):
    f = BLK(size); x, y = xy; w = d.textlength(s, font=f)
    d.rectangle((x, y, x + w + 2 * pad, y + size * 1.12 + pad), fill=BANDE); d.text((x + pad, y + pad * .45), s, font=f, fill=TB)
def shade_left(im, amt=.8):
    m = Image.fromarray((np.tile(np.clip(np.linspace(1, 0, W) * 1.4, 0, 1), (H, 1)) * 255 * amt).astype(np.uint8), 'L')
    return Image.composite(Image.new('RGB', (W, H)), im, m)
os.makedirs(P('miniatures'), exist_ok=True)
for m in json.load(open(P('miniatures.json'))):
    k = m['modele']
    if m.get('marque'):
        if m['marque'] not in COUL: sys.exit(f"marque inconnue : {m['marque']} (l'ajouter dans miniatures/couleurs.json)")
        YEL, BANDE, TB = map(ImageColor.getrgb, COUL[m['marque']])
    else: YEL, BANDE, TB = (255, 214, 0), RED, WHITE
    if k == 'photo_texte':
        c = m.get('centre', [.5, .5]); im = shade_left(pop(cover(m['src'], m.get('zoom', 1.2), c[0], c[1]))); d = ImageDraw.Draw(im)
        if m.get('cercle'): d.ellipse(m['cercle'], outline=RED, width=12)
        s1 = fit(d, m['ligne1'], 112, 760); txt(d, (50, 330), m['ligne1'], s1, YEL)
        if m.get('ligne2'): band(d, (50, 330 + s1 + 30), m['ligne2'], fit(d, m['ligne2'], 96, 700))
    elif k == 'choc':
        src = Image.open(P(m['src'])).convert('RGB'); a, b, c2, e = m['cadre']
        suj = src.crop((int(a * src.width), int(b * src.height), int(c2 * src.width), int(e * src.height)))
        z = max(720 / suj.width, H / suj.height); suj = suj.resize((int(suj.width * z), int(suj.height * z)), Image.LANCZOS)
        ox, oy = (suj.width - 720) // 2, (suj.height - H) // 2; suj = pop(suj.crop((ox, oy, ox + 720, oy + H)))
        im = ImageEnhance.Brightness(cover(m['src'], 1.3).filter(ImageFilter.GaussianBlur(40))).enhance(.3)
        ma = np.tile(np.clip(np.arange(720) / 130, 0, 1), (H, 1)); im.paste(suj, (W - 720, 0), Image.fromarray((ma * 255).astype(np.uint8), 'L')); d = ImageDraw.Draw(im)
        lig = m['gros'].split('\n'); s1 = min(fit(d, l, m.get('taille', 210), 590) for l in lig); y = 330 - len(lig) * s1 * .5
        for l in lig: txt(d, (40, y), l, s1, YEL); y += s1 * 1.02
        band(d, (40, y + 30), m['petit'], fit(d, m['petit'], 84, 560))
    elif k == 'pas_ca':
        L = cover(m['gauche'], 1.0, .5, .5, W // 2, H); L = ImageEnhance.Color(L).enhance(.75)
        c = m.get('centre_droite', [.5, .5]); Rr = pop(cover(m['droite'], m.get('zoom_droite', 1.5), c[0], c[1], W // 2, H))
        im = Image.new('RGB', (W, H)); im.paste(L, (0, 0)); im.paste(Rr, (W // 2, 0)); d = ImageDraw.Draw(im)
        d.line((120, 140, 520, 560), fill=RED, width=34); d.line((520, 140, 120, 560), fill=RED, width=34)
        d.rectangle((W // 2 - 4, 0, W // 2 + 4, H), fill=WHITE)
        if m.get('cercle'): d.ellipse(m['cercle'], outline=YEL, width=14)
        txt(d, (W * .25, 620), m.get('texte_gauche', 'PAS ÇA'), 100, WHITE, 'mm'); txt(d, (W * .75, 620), m.get('texte_droite', 'ÇA.'), 110, YEL, 'mm')
    elif k == 'preuve':
        src = Image.open(P(m['capture'])).convert('RGB'); meta = json.load(open(P(m['capture'][:-4] + '.json'))).get('hl')
        sw, sh = src.size; top = int(sh * (meta['y'] - 1.15 * meta['h'])) if meta else 0
        parts = [src.crop((a, top, b, sh)) for a, b in m['colonnes']]
        cmp = Image.new('RGB', (sum(p.width for p in parts) + 40 * (len(parts) - 1), sh - top), WHITE); x = 0
        for p in parts: cmp.paste(p, (x, 0)); x += p.width + 40
        z = 1180 / cmp.width; cmp = cmp.resize((1180, int(cmp.height * z)), Image.LANCZOS); dd = ImageDraw.Draw(cmp)
        if meta:
            ry = (sh * meta['y'] - top) * z + sh * meta['h'] * z / 2; w0 = parts[0].width * z
            dd.ellipse((int(w0 + 10), int(ry - 70), int(cmp.width - 6), int(ry + 70)), outline=RED, width=11)
        cmp = cmp.rotate(-2, expand=True, fillcolor=(18, 18, 22), resample=Image.BICUBIC)
        im = Image.new('RGB', (W, H), (18, 18, 22)); im.paste(cmp, (50, 300)); d = ImageDraw.Draw(im)
        txt(d, (50, 30), m.get('titre', 'LA PREUVE'), 140, YEL); band(d, (56, 190), m['bandeau'], 54)
    im.save(P('miniatures', m['nom'] + '.jpg'), quality=95); print('miniature :', P('miniatures', m['nom'] + '.jpg'))
