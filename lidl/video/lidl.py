# V05 Lidl, style 2 premium. Temps « Z(section, t) » = temps de la voix d'origine (words.json) décalé du générique et des cartes de chapitre.
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../style2")); sys.path.insert(0, os.path.join(HERE, "../../shein/video"))
from gfx2 import *
from gfx import stamp
import gfx2
from shein import put, pin, bob, lab, src, bar, cache, store, factory, phone, sting, number_card, PINK
from PIL import Image, ImageDraw

BLUE2 = (40, 90, 200)
gfx2.BGS["blue"] = ((70, 120, 230), (130, 170, 255))
D = {1: 0.0, 2: 3.9, 3: 5.3, 4: 6.7, 5: 8.1, 6: 9.5, 7: 10.9, 8: 12.3, 9: 13.7, 10: 13.7}
def Z(n, x): return x + D[n]
VOICE_END = 307.71 + D[10]
END0 = round(VOICE_END + .6, 2)
TOTAL = END0 + 10.0

# ---------- icônes (style autocollant, contour épais) ----------
def ic(key, w, ratio, draw):
    def mk():
        def f(d, W_, H_): draw(d, W_ / 300)
        return sticker(f, w, int(w * ratio))
    return cache((key, w), mk)

def ketchup(w):
    def dr(d, s):
        d.rounded_rectangle((95 * s, 10 * s, 205 * s, 70 * s), int(14 * s), fill=PAPER, outline=INK, width=int(8 * s))
        d.rounded_rectangle((60 * s, 60 * s, 240 * s, 440 * s), int(60 * s), fill=RED2, outline=INK, width=int(9 * s))
        d.rounded_rectangle((85 * s, 190 * s, 215 * s, 330 * s), int(16 * s), fill=PAPER, outline=INK, width=int(6 * s))
        d.ellipse((125 * s, 225 * s, 175 * s, 275 * s), fill=CORAL)
    return ic("ketchup", w, 1.5, dr)

def pasta(w, col=SUN):
    def dr(d, s):
        d.rounded_rectangle((30 * s, 20 * s, 270 * s, 380 * s), int(26 * s), fill=SKY, outline=INK, width=int(9 * s))
        d.rounded_rectangle((70 * s, 110 * s, 230 * s, 300 * s), int(20 * s), fill=PAPER, outline=INK, width=int(6 * s))
        for i in range(5): d.line(((90 + i * 30) * s, 130 * s, (100 + i * 30) * s, 280 * s), fill=col, width=int(12 * s))
    return cache(("pasta", w, col), lambda: sticker(lambda d, W_, H_: dr(d, W_ / 300), w, int(w * 1.33)))

def shelf(w, full=True):
    def mk():
        def f(d, W_, H_):
            s = W_ / 600
            d.rectangle((10 * s, 10 * s, 590 * s, 490 * s), fill=PAPER, outline=INK, width=int(9 * s))
            for r in range(3):
                y = (150 + r * 160) * s
                d.rectangle((10 * s, y, 590 * s, y + 16 * s), fill=INK)
                n = 12 if full else 3
                for c in range(n):
                    if full: x0, ww = 26 + c * 46, 38
                    else: x0, ww = 70 + c * 170, 120
                    hh = (90 + (c * 37 + r * 11) % 40) if full else 118
                    col = [RED2, SKY, SUN, MINT, CORAL, GRAPE, PINK][(c + r * 3) % 7] if full else [SUN, SKY, CORAL][(c + r) % 3]
                    d.rounded_rectangle((x0 * s, y - hh * s, (x0 + ww) * s, y - 4 * s), int(8 * s), fill=col, outline=INK, width=int(5 * s))
        return sticker(f, w, int(w * .83))
    return cache(("shelf", w, full), mk)

def truck(w):
    def dr(d, s):
        d.rounded_rectangle((10 * s, 40 * s, 200 * s, 170 * s), int(10 * s), fill=SKY, outline=INK, width=int(8 * s))
        d.rounded_rectangle((200 * s, 80 * s, 290 * s, 170 * s), int(14 * s), fill=SUN, outline=INK, width=int(8 * s))
        d.rectangle((225 * s, 95 * s, 275 * s, 125 * s), fill=PAPER, outline=INK, width=int(5 * s))
        for x in (60, 240): d.ellipse(((x - 28) * s, 145 * s, (x + 28) * s, 201 * s), fill=INK)
    return ic("truck", w, .7, dr)

def bin_(w):
    def dr(d, s):
        d.rounded_rectangle((40 * s, 40 * s, 260 * s, 80 * s), int(12 * s), fill=GREEN2, outline=INK, width=int(8 * s))
        d.polygon([(60 * s, 80 * s), (240 * s, 80 * s), (220 * s, 330 * s), (80 * s, 330 * s)], fill=MINT, outline=INK, width=int(8 * s))
        for x in (115, 150, 185): d.line((x * s, 120 * s, x * s, 290 * s), fill=INK, width=int(7 * s))
    return ic("bin", w, 1.15, dr)

def tag(w, txt, col=PAPER, fg=INK):
    def mk():
        L = Image.new("RGBA", (w, int(w * .5)), (0, 0, 0, 0)); d = ImageDraw.Draw(L); h = L.height
        d.polygon([(h * .4, 4), (w - 4, 4), (w - 4, h - 4), (h * .4, h - 4), (4, h / 2)], fill=col, outline=INK, width=7)
        d.ellipse((h * .22, h / 2 - 9, h * .22 + 18, h / 2 + 9), fill=INK)
        sz = int(h * .5)
        while sz > 10 and font("anton", sz).getlength(txt) > w - h * .4 - 40: sz -= 2
        d.text((h * .4 + (w - h * .4) / 2, h / 2), txt, font=font("anton", sz), fill=fg, anchor="mm")
        return L
    return cache(("tag", w, txt, col, fg), mk)

def recipe(w):
    def dr(d, s):
        d.rectangle((20 * s, 10 * s, 280 * s, 380 * s), fill=PAPER, outline=INK, width=int(8 * s))
        d.text((150 * s, 60 * s), "RECETTE", font=font("anton", int(48 * s)), fill=INK, anchor="mm")
        for i in range(6): d.line((50 * s, (120 + i * 42) * s, (250 - (i % 2) * 60) * s, (120 + i * 42) * s), fill=(200, 195, 185), width=int(10 * s))
    return ic("recipe", w, 1.3, dr)

def bottle(w, col=SKY):
    def mk():
        def f(d, W_, H_):
            s = W_ / 300
            d.rounded_rectangle((115 * s, 5 * s, 185 * s, 60 * s), int(10 * s), fill=GRAPE, outline=INK, width=int(7 * s))
            d.rounded_rectangle((70 * s, 50 * s, 230 * s, 470 * s), int(50 * s), fill=col, outline=INK, width=int(9 * s))
            d.rectangle((70 * s, 200 * s, 230 * s, 300 * s), fill=PAPER, outline=INK, width=int(6 * s))
        return sticker(f, w, int(w * 1.6))
    return cache(("bottle", w, col), mk)

def can(w):
    def dr(d, s):
        d.rounded_rectangle((60 * s, 20 * s, 240 * s, 380 * s), int(30 * s), fill=CORAL, outline=INK, width=int(9 * s))
        d.line((60 * s, 80 * s, 240 * s, 80 * s), fill=INK, width=int(6 * s)); d.line((60 * s, 320 * s, 240 * s, 320 * s), fill=INK, width=int(6 * s))
        d.text((150 * s, 200 * s), "SODA", font=font("anton", int(56 * s)), fill=PAPER, anchor="mm")
    return ic("can", w, 1.33, dr)

def choco(w):
    def dr(d, s):
        d.rounded_rectangle((20 * s, 20 * s, 280 * s, 180 * s), int(14 * s), fill=(120, 62, 30), outline=INK, width=int(9 * s))
        for r in range(2):
            for c in range(4): d.rounded_rectangle(((40 + c * 60) * s, (40 + r * 65) * s, (90 + c * 60) * s, (95 + r * 65) * s), int(8 * s), fill=(150, 85, 45), outline=INK, width=int(4 * s))
    return ic("choco", w, .67, dr)

def icecream(w):
    def dr(d, s):
        d.polygon([(90 * s, 180 * s), (210 * s, 180 * s), (150 * s, 400 * s)], fill=(235, 180, 100), outline=INK, width=int(8 * s))
        d.ellipse((70 * s, 60 * s, 230 * s, 210 * s), fill=PINK, outline=INK, width=int(8 * s))
        d.ellipse((110 * s, 10 * s, 190 * s, 90 * s), fill=PAPER, outline=INK, width=int(7 * s))
    return ic("ice", w, 1.36, dr)

def coffee(w):
    def dr(d, s):
        d.rounded_rectangle((40 * s, 80 * s, 220 * s, 280 * s), int(24 * s), fill=PAPER, outline=INK, width=int(9 * s))
        d.arc((190 * s, 120 * s, 280 * s, 230 * s), 270, 90, fill=INK, width=int(14 * s))
        d.ellipse((60 * s, 80 * s, 200 * s, 120 * s), fill=(110, 60, 30))
        for x in (90, 130, 170): d.arc(((x - 20) * s, 0, (x + 20) * s, 70 * s), 90, 270, fill=INK, width=int(6 * s))
    return ic("coffee", w, 1.0, dr)

def nuts(w):
    def dr(d, s):
        d.rounded_rectangle((30 * s, 30 * s, 270 * s, 300 * s), int(30 * s), fill=SUN, outline=INK, width=int(9 * s))
        for x, y in [(90, 120), (160, 110), (210, 170), (110, 200), (180, 240)]: d.ellipse(((x - 30) * s, (y - 22) * s, (x + 30) * s, (y + 22) * s), fill=(190, 130, 70), outline=INK, width=int(5 * s))
    return ic("nuts", w, 1.1, dr)

def carton(w):
    def dr(d, s):
        d.rectangle((20 * s, 90 * s, 280 * s, 260 * s), fill=(215, 165, 105), outline=INK, width=int(8 * s))
        for i in range(4): d.rounded_rectangle(((40 + i * 60) * s, 20 * s, (90 + i * 60) * s, 120 * s), int(8 * s), fill=[RED2, SKY, SUN, MINT][i], outline=INK, width=int(5 * s))
        d.rectangle((20 * s, 90 * s, 280 * s, 150 * s), fill=(235, 190, 130), outline=INK, width=int(8 * s))
    return ic("carton", w, .9, dr)

def clock(w):
    def dr(d, s):
        d.ellipse((10 * s, 10 * s, 290 * s, 290 * s), fill=PAPER, outline=INK, width=int(10 * s))
        d.line((150 * s, 150 * s, 150 * s, 60 * s), fill=INK, width=int(12 * s)); d.line((150 * s, 150 * s, 215 * s, 150 * s), fill=RED2, width=int(10 * s))
        d.ellipse((135 * s, 135 * s, 165 * s, 165 * s), fill=INK)
    return ic("clock", w, 1.0, dr)

def drill(w):
    def dr(d, s):
        d.rounded_rectangle((30 * s, 40 * s, 230 * s, 130 * s), int(30 * s), fill=SKY, outline=INK, width=int(8 * s))
        d.rectangle((230 * s, 70 * s, 290 * s, 100 * s), fill=(180, 180, 195), outline=INK, width=int(6 * s))
        d.polygon([(90 * s, 120 * s), (150 * s, 120 * s), (130 * s, 260 * s), (70 * s, 260 * s)], fill=SKY, outline=INK, width=int(8 * s))
        d.rounded_rectangle((55 * s, 240 * s, 150 * s, 290 * s), int(10 * s), fill=INK)
    return ic("drill", w, 1.0, dr)

def fryer(w):
    def dr(d, s):
        d.rounded_rectangle((40 * s, 30 * s, 260 * s, 310 * s), int(60 * s), fill=PAPER, outline=INK, width=int(9 * s))
        d.rounded_rectangle((80 * s, 150 * s, 220 * s, 270 * s), int(20 * s), fill=(60, 60, 70), outline=INK, width=int(6 * s))
        d.ellipse((125 * s, 70 * s, 175 * s, 120 * s), fill=CORAL, outline=INK, width=int(5 * s))
    return ic("fryer", w, 1.1, dr)

def robot(w):
    def dr(d, s):
        d.rounded_rectangle((40 * s, 170 * s, 260 * s, 320 * s), int(30 * s), fill=PAPER, outline=INK, width=int(9 * s))
        d.polygon([(80 * s, 40 * s), (220 * s, 40 * s), (240 * s, 175 * s), (60 * s, 175 * s)], fill=(200, 210, 225), outline=INK, width=int(8 * s))
        d.rounded_rectangle((70 * s, 15 * s, 230 * s, 50 * s), int(10 * s), fill=GRAPE, outline=INK, width=int(6 * s))
        d.rounded_rectangle((90 * s, 210 * s, 210 * s, 280 * s), int(12 * s), fill=INK); d.text((150 * s, 245 * s), "12:00", font=font("anton", int(40 * s)), fill=MINT, anchor="mm")
    return ic("robot", w, 1.1, dr)

def cart(w, fill=0.0):
    def mk():
        def f(d, W_, H_):
            s = W_ / 400
            n = int(fill * 8)
            for i in range(n):
                x0 = 90 + (i % 4) * 62; y0 = 60 - (i // 4) * 60
                d.rounded_rectangle((x0 * s, y0 * s, (x0 + 54) * s, (y0 + 90) * s), int(8 * s), fill=[RED2, SKY, SUN, MINT, CORAL, GRAPE, PINK, SUN][i], outline=INK, width=int(5 * s))
            d.line((10 * s, 20 * s, 70 * s, 20 * s), fill=INK, width=int(12 * s))
            d.polygon([(60 * s, 60 * s), (380 * s, 60 * s), (340 * s, 220 * s), (100 * s, 220 * s)], fill=PAPER, outline=INK, width=int(9 * s))
            for x in range(110, 360, 50): d.line((x * s, 70 * s, (x - 5) * s, 215 * s), fill=INK, width=int(4 * s))
            d.line((100 * s, 220 * s, 110 * s, 260 * s), fill=INK, width=int(9 * s)); d.line((110 * s, 260 * s, 330 * s, 260 * s), fill=INK, width=int(9 * s))
            for x in (130, 310): d.ellipse(((x - 24) * s, 262 * s, (x + 24) * s, 310 * s), fill=INK)
        return sticker(f, w, int(w * .8))
    return cache(("cart", w, int(fill * 8)), mk)

def plane(w):
    def dr(d, s):
        d.rounded_rectangle((20 * s, 90 * s, 290 * s, 140 * s), int(25 * s), fill=PAPER, outline=INK, width=int(8 * s))
        d.polygon([(120 * s, 100 * s), (190 * s, 100 * s), (130 * s, 10 * s), (100 * s, 10 * s)], fill=SKY, outline=INK, width=int(7 * s))
        d.polygon([(120 * s, 130 * s), (190 * s, 130 * s), (130 * s, 220 * s), (100 * s, 220 * s)], fill=SKY, outline=INK, width=int(7 * s))
        d.polygon([(30 * s, 95 * s), (60 * s, 95 * s), (40 * s, 40 * s), (20 * s, 40 * s)], fill=SUN, outline=INK, width=int(6 * s))
    return ic("plane", w, .77, dr)

def flatpack(w):
    def dr(d, s):
        d.polygon([(20 * s, 90 * s), (200 * s, 30 * s), (280 * s, 70 * s), (100 * s, 130 * s)], fill=(235, 190, 130), outline=INK, width=int(7 * s))
        d.polygon([(20 * s, 90 * s), (100 * s, 130 * s), (100 * s, 180 * s), (20 * s, 140 * s)], fill=(210, 160, 100), outline=INK, width=int(7 * s))
        d.polygon([(100 * s, 130 * s), (280 * s, 70 * s), (280 * s, 120 * s), (100 * s, 180 * s)], fill=(190, 140, 85), outline=INK, width=int(7 * s))
        d.line((240 * s, 180 * s, 290 * s, 230 * s), fill=INK, width=int(10 * s)); d.polygon([(230 * s, 170 * s), (250 * s, 160 * s), (260 * s, 190 * s)], fill=INK)
    return ic("flat", w, .8, dr)

def stock(w):
    def dr(d, s):
        d.rounded_rectangle((10 * s, 10 * s, 290 * s, 220 * s), int(20 * s), fill=PAPER, outline=INK, width=int(8 * s))
        d.line([(40 * s, 180 * s), (100 * s, 120 * s), (150 * s, 150 * s), (210 * s, 70 * s), (260 * s, 90 * s)], fill=GREEN2, width=int(12 * s), joint="curve")
    return ic("stock", w, .77, dr)

def donut(img, x, y, r, frac, col, t, t0, label):
    p = eio(prog(t, t0, 1.2)) * frac
    a = eo(prog(t, t0 - .3, .3))
    if a <= 0: return
    box = (x - r, y - r, x + r, y + r)
    shape(img, box, lambda d, ox, oy, w, h: (d.ellipse((ox, oy, ox + w, oy + h), fill=PAPER + (255,), outline=INK + (255,), width=8),
                                             d.pieslice((ox + 8, oy + 8, ox + w - 8, oy + h - 8), -90, -90 + 360 * p, fill=col + (255,)),
                                             d.ellipse((ox + r * .45, oy + r * .45, ox + w - r * .45, oy + h - r * .45), fill=PAPER + (255,), outline=INK + (255,), width=8)), a)
    T(img, x, y, label, "anton", int(r * .42), INK, "mm", a)

def cross(img, x, y, sz, t, t0, col=RED2, wd=22):
    strike_line(img, x - sz, y - sz, x - sz + 2 * sz * eo(prog(t, t0, .25)), y - sz + 2 * sz * eo(prog(t, t0, .25)), 1, col, wd)
    strike_line(img, x + sz, y - sz, x + sz - 2 * sz * eo(prog(t, t0 + .12, .25)), y - sz + 2 * sz * eo(prog(t, t0 + .12, .25)), 1, col, wd)

def night(img, t, t0): rrect(img, (0, 0, W, H), 0, NIGHT, eo(prog(t, t0, .3)))
def cam(t, t0, d, k=.03): return 1.0 + k * eo(prog(t, t0, d))

# ---------- habillage ----------
def secret_card(img, t, t0, num, title, col):
    pop_word(img, 960, 380, f"SECRET N°{num}" if num else "ET MAINTENANT…", t, t0, 76, PAPER, INK, -3)
    pop_word(img, 960, 560, title, t, t0 + .15, 124, INK, col, 2)
    mascot(img, 1600, 840, t, 200, "clin", look=(-1, -1), alpha=eo(prog(t, t0 + .2, .3)))
    return 1.0 + .06 * eo(prog(t, t0, 1.4)), 0, 0, 0

# ================= 1. ouverture =================
def s_open(img, t):
    if t < 4.9:
        pop_word(img, 960, 400, fmt(140 * eo(prog(t, 0, 1.4)), 0), t, 0.0, 320, INK, PAPER, -3)
        lab(img, 960, 640, "MILLIARDS D'EUROS", t, .88, 96, PAPER, INK, 2)
        lab(img, 960, 800, "encaissés par Lidl l'an dernier", t, 2.52, 52, INK, PAPER, -1)
        mascot(img, 1680, 860, t, 230, "surpris", look=(-1, -1))
        sx, sy = shake(t, .88, 14); return cam(t, 0, 5, .04), sx, sy, 0
    if t < 7.9:
        n = int(12 * eo(prog(t, 5.0, 1.2)))
        for i in range(n): put(img, store(150), 260 + (i % 6) * 280, 300 + (i // 6) * 220 + bob(t, i, 5, 3), 1, pin(t, 5.0 + i * .1, .3), (i * 17) % 10 - 5)
        lab(img, 960, 800, "+ DE 12 000 MAGASINS", t, 5.4, 100, PAPER, INK, -2)
        if t >= 6.72: lab(img, 960, 950, "dans 31 pays", t, 6.72, 60, INK, SUN, 2)
        return cam(t, 4.9, 3), 0, 0, 0
    if t < 11.4:
        put(img, tag(620, "MOINS CHER", MINT), 960, 470 + bob(t, 0, 8, 3), 1, pin(t, 9.48), -6)
        lab(img, 960, 760, "que presque tout le monde", t, 10.0, 64, PAPER, INK, 2)
        mascot(img, 300, 820, t, 200, "content")
        return cam(t, 7.9, 3.5), 0, 0, 0
    if t < 16.6:
        lab(img, 960, 170, "ALORS ON SE DIT…", t, 11.4, 70, PAPER, INK)
        lab(img, 960, 420, "MOINS BONNE QUALITÉ ?", t, 13.32, 110, INK, PAPER, -3)
        if t >= 14.4: lab(img, 960, 650, "ILS ÉCRASENT LES FOURNISSEURS ?", t, 14.8, 90, PAPER, CORAL, 2)
        mascot(img, 1700, 880, t, 190, "fache" if t > 14.8 else "neutre")
        return cam(t, 11.4, 5.2), 0, 0, 0
    if t < 22.8:
        lab(img, 960, 140, "LE VRAI SECRET EST AILLEURS", t, 16.6, 76, PAPER, INK)
        put(img, shelf(560, True), 560, 560, 1, pin(t, 19.24), -2)
        put(img, shelf(560, False), 1360, 560, 1, pin(t, 21.4), 2)
        if t >= 21.87: lab(img, 1360, 920, "… dans ce qui N'Y EST PAS", t, 21.87, 60, INK, SUN, -2)
        if t >= 20.36: lab(img, 560, 920, "pas dans le rayon…", t, 20.36, 50, PAPER, INK, 2)
        return cam(t, 16.6, 6.2), 0, 0, 0
    lab(img, 960, 300, "À LA FIN DE CETTE VIDÉO, TU SAURAS :", t, 22.8, 60, PAPER, INK)
    lab(img, 960, 480, "1. comment Lidl arrive à être moins cher", t, 25.2, 62, INK, SUN, -2)
    lab(img, 960, 640, "2. pourquoi personne n'arrive à le copier", t, 27.56, 62, INK, CORAL, 2)
    mascot(img, 1660, 870, t, 210, "clin" if t > 28.4 else "content")
    return cam(t, 22.8, 7.2), 0, 0, 0

# ================= 2. moins de choix =================
def s_hyper(img, t):
    lab(img, 960, 110, "UN HYPERMARCHÉ CLASSIQUE", t, Z(2, 30.0), 70, PAPER, INK)
    put(img, shelf(640, True), 560, 560, 1, pin(t, Z(2, 30.6)), -2)
    lab(img, 560, 930, "DES DIZAINES DE MILLIERS DE PRODUITS", t, Z(2, 32.52), 50, INK, PAPER, 2)
    n = int(10 * eo(prog(t, Z(2, 34.44), .9)))
    for i in range(n): put(img, ketchup(70), 1170 + i * 62, 330 + (i % 2) * 20, 1, pin(t, Z(2, 34.44) + i * .06, .25), (i * 13) % 16 - 8)
    if t >= Z(2, 34.44): lab(img, 1450, 500, "10 KETCHUPS", t, Z(2, 34.6), 60, PAPER, RED2, -3)
    m = int(20 * eo(prog(t, Z(2, 35.85), .9)))
    for i in range(m): put(img, pasta(56), 1140 + (i % 10) * 64, 660 + (i // 10) * 90, 1, pin(t, Z(2, 35.85) + i * .03, .25), (i * 19) % 14 - 7)
    if t >= Z(2, 35.85): lab(img, 1450, 900, "20 MARQUES DE PÂTES", t, Z(2, 36.0), 56, INK, SUN, 2)
    mascot(img, 1780, 160, t, 140, "surpris" if t > Z(2, 34.5) else "neutre")
    return cam(t, Z(2, 30), 7.5), 0, 0, 0

def s_lidlshelf(img, t):
    lab(img, 960, 110, "CHEZ LIDL FRANCE, EN ALIMENTAIRE", t, Z(2, 37.51), 64, PAPER, INK)
    v = 3600 * eo(prog(t, Z(2, 40.0), 1.4))
    if t >= Z(2, 39.88):
        pop_word(img, 560, 430, "≈ " + fmt(v, 0), t, Z(2, 39.88), 220, INK, PAPER, -3)
        lab(img, 560, 640, "produits en rayon permanent", t, Z(2, 40.6), 50, PAPER, INK, 2)
    if t >= Z(2, 41.88):
        put(img, ketchup(180), 1170, 470 + bob(t, 0, 8, 3), 1, pin(t, Z(2, 41.88)), -5)
        lab(img, 1170, 760, "1 SEUL KETCHUP", t, Z(2, 42.12), 54, PAPER, RED2, -2)
    if t >= Z(2, 43.3):
        for i in range(3): put(img, pasta(110), 1620 + (i - 1) * 115, 470 + bob(t, i, 6, 3), 1, pin(t, Z(2, 43.3) + i * .12), (i - 1) * 6)
        lab(img, 1620, 760, "2 OU 3 PÂTES", t, Z(2, 43.56), 54, INK, SUN, 2)
    if t >= Z(2, 45.11):
        lab(img, 560, 790, "CE N'EST PAS UN DÉFAUT…", t, Z(2, 45.11), 56, PAPER, INK, -1)
        if t >= Z(2, 46.92): stamp(img, 1300, 930, "LE CŒUR DU MODÈLE", RED2, 80, -4, eo(prog(t, Z(2, 47.28), .2)), lerp(1.6, 1, eo(prog(t, Z(2, 47.28), .25))))
    mascot(img, 200, 880, t, 150, "content" if t > Z(2, 41.9) else "neutre")
    src(img, t, Z(2, 40.4), "fiche corporate Lidl France")
    sx, sy = shake(t, Z(2, 47.28), 12); return cam(t, Z(2, 37.5), 11), sx, sy, 0

def s_volume(img, t):
    lab(img, 960, 110, "1 SEUL KETCHUP × 1 600 MAGASINS", t, Z(2, 48.63), 66, PAPER, INK)
    n = int(40 * eo(prog(t, Z(2, 50.6), 1.2)))
    for i in range(n): put(img, store(70), 140 + (i % 10) * 80, 260 + (i // 10) * 80, 1, 1, 0)
    if t >= Z(2, 52.26):
        k = int(30 * eo(prog(t, Z(2, 52.56), 1.4)))
        for i in range(k): put(img, ketchup(54), 1120 + (i % 10) * 64, 680 - (i // 10) * 90, 1, pin(t, Z(2, 52.56) + i * .03, .2), 0)
        lab(img, 1420, 830, "DES QUANTITÉS ÉNORMES", t, Z(2, 53.04), 58, INK, SUN, -2)
    if t >= Z(2, 54.6):
        y = lerp(700, 840, eio(prog(t, Z(2, 57.24), .7)))
        put(img, tag(340, "PRIX ↓", CORAL, PAPER), 520, y, 1, pin(t, Z(2, 55.08)), -8)
        lab(img, 520, 990, "le prix de chaque bouteille baisse", t, Z(2, 56.44), 44, PAPER, INK, 2)
    mascot(img, 1780, 170, t, 140, "surpris" if t > Z(2, 53.6) else "content")
    sx, sy = shake(t, Z(2, 57.88), 10); return cam(t, Z(2, 48.6), 10.2), sx, sy, 0

def s_simple(img, t):
    lab(img, 960, 110, "MOINS DE PRODUITS, C'EST AUSSI…", t, Z(2, 58.84), 66, PAPER, INK)
    for i, (fn, a, b, t0, col) in enumerate([(truck, "DES CAMIONS", "plus simples à remplir", Z(2, 60.32), SKY),
                                               (lambda w: shelf(w, False), "DES RAYONS", "plus simples à gérer", Z(2, 62.12), SUN),
                                               (bin_, "MOINS DE GASPILLAGE", "moins de produits jetés", Z(2, 64.84), MINT)]):
        if t < t0 - .2: continue
        x = 400 + i * 560; p = pin(t, t0 - .2)
        rrect(img, (x - 240, 250, x + 240, 860), 40, col, min(1, p), outline=INK + (255,), width=8)
        put(img, fn(260), x, 480 + bob(t, i, 6, 3), 1, p, (-4, 3, -2)[i])
        T(img, x, 700, a, "anton", 54, INK, "mm", min(1, p)); T(img, x, 770, b, "semi", 34, INK, "mm", min(1, p))
    mascot(img, 960, 960, t, 120, "content")
    return cam(t, Z(2, 58.8), 7.4), 0, 0, 0

def s_punch2(img, t):
    night(img, t, Z(2, 66.2))
    lab(img, 960, 420, "Lidl ne vend pas moins cher MALGRÉ le peu de choix.", t, Z(2, 66.2), 66, PAPER, None, 0)
    if t >= Z(2, 69.08): lab(img, 960, 600, "IL VEND MOINS CHER GRÂCE À LUI.", t, Z(2, 69.08), 104, NIGHT, SUN, -3)
    mascot(img, 1650, 880, t, 170, "clin" if t > Z(2, 69.5) else "neutre")
    sx, sy = shake(t, Z(2, 70.2), 12); return cam(t, Z(2, 66.2), 5, .04), sx, sy, 0

# ================= 3. marques propres =================
def s_labels(img, t):
    lab(img, 960, 110, "REGARDE LES ÉTIQUETTES", t, Z(3, 72.76), 70, PAPER, INK)
    donut(img, 620, 560, 300, .83, CORAL, t, Z(3, 76.17), "83 %")
    if t >= Z(3, 78.25): lab(img, 1320, 420, "DE MARQUES PROPRES", t, Z(3, 78.25), 76, PAPER, INK, -2)
    if t >= Z(3, 79.56):
        for i, nm in enumerate(["MARQUE A", "MARQUE B", "MARQUE C"]):
            put(img, tag(300, nm, [SUN, SKY, MINT][i]), 1180 + i * 170, 640 + i * 70, 1, pin(t, Z(3, 79.66) + i * .15), (-8, 4, -3)[i])
        lab(img, 1320, 920, "introuvables ailleurs", t, Z(3, 80.45), 50, INK, PAPER, 2)
    mascot(img, 200, 230, t, 150, "surpris" if t > Z(3, 76.3) else "neutre", look=(1, 1))
    src(img, t, Z(3, 76.0), "fiche corporate Lidl France (part variable selon les sources : 77 à 90 %)")
    sx, sy = shake(t, Z(3, 77.05), 10); return cam(t, Z(3, 72.7), 9), sx, sy, 0

def s_brandcost(img, t):
    lab(img, 960, 110, "LE PRIX D'UNE GRANDE MARQUE", t, Z(3, 81.96), 66, PAPER, INK)
    parts = [("PRODUIT", Z(3, 82.05), PAPER, 220), ("PUB TÉLÉ", Z(3, 83.45), SKY, 120), ("MARKETING", Z(3, 84.89), GRAPE, 100),
             ("MARGE DE LA MARQUE", Z(3, 86.25), SUN, 110), ("MARGE DU SUPERMARCHÉ", Z(3, 87.45), CORAL, 120)]
    y = 900
    for name, t0, col, h in parts:
        p = eio(prog(t, t0, .4))
        if p <= 0: break
        hh = h * p
        rrect(img, (640, y - hh, 1280, y), 14, col, 1, outline=INK + (255,), width=7)
        if p > .5: T(img, 960, y - hh / 2, name, "anton", 46, INK, "mm", 1)
        y -= hh + 6
    if t >= Z(3, 88.81): lab(img, 1600, 400, "TOI, TU PAIES TOUT ÇA", t, Z(3, 88.81), 52, PAPER, RED2, 4)
    mascot(img, 300, 820, t, 190, "fache" if t > Z(3, 87.4) else "neutre", look=(1, 0))
    return cam(t, Z(3, 81.9), 8), 0, 0, 0

def s_tender(img, t):
    lab(img, 960, 110, "AVEC SA PROPRE MARQUE…", t, Z(3, 89.93), 66, PAPER, INK)
    put(img, recipe(240), 300, 520 + bob(t, 0, 6, 3), 1, pin(t, Z(3, 91.77)), -6)
    lab(img, 300, 820, "LIDL ÉCRIT LA RECETTE", t, Z(3, 91.77), 46, INK, SUN, 2)
    win = t >= Z(3, 99.72); swap = t >= Z(3, 102.49)
    for i in range(3):
        t0 = Z(3, 94.37) + i * .2
        if t < t0: continue
        x = 820 + i * 380
        dim = 1.0 if not win or i == 1 or (swap and i == 2) else .45
        put(img, factory(260), x, 460 + bob(t, i, 6, 3), dim, pin(t, t0), 0)
        if i == 1 and swap: cross(img, x, 460, 120, t, Z(3, 102.49))
    if t >= Z(3, 94.97) and not win: lab(img, 1200, 720, "EN CONCURRENCE", t, Z(3, 95.17), 70, PAPER, INK, -2)
    if t >= Z(3, 97.05): lab(img, 1200, 860, "meilleur prix + bonne qualité", t, Z(3, 97.65), 50, INK, PAPER, 2)
    if win and not swap: stamp(img, 1200, 680, "CONTRAT !", GREEN2, 100, -6, eo(prog(t, Z(3, 99.72), .2)), lerp(1.6, 1, eo(prog(t, Z(3, 99.72), .25))))
    if swap: lab(img, 1580, 690, "→ UNE AUTRE !", t, Z(3, 103.61), 70, INK, MINT, 4)
    mascot(img, 1780, 170, t, 140, "content" if win else "neutre")
    return cam(t, Z(3, 89.9), 15), 0, 0, 0

def s_further(img, t):
    lab(img, 960, 420, "MAIS POUR CERTAINS PRODUITS…", t, Z(3, 105.0), 80, PAPER, INK)
    lab(img, 960, 600, "LIDL EST ALLÉ ENCORE PLUS LOIN", t, Z(3, 106.22), 90, INK, SUN, -2)
    mascot(img, 960, 860, t, 200, "surpris" if t > Z(3, 107.1) else "neutre")
    return cam(t, Z(3, 105), 3.2, .05), 0, 0, 0

# ================= 4. ses usines =================
def s_2005(img, t):
    pop_word(img, 480, 330, "2005", t, Z(4, 108.24), 220, INK, PAPER, -4)
    put(img, bottle(160), 480, 700 + bob(t, 0, 4, 9 if t > Z(4, 111.4) else 2), 1, pin(t, Z(4, 109.28)), 8 * math.sin(t * 7) if t > Z(4, 111.4) else 0)
    if t >= Z(4, 109.28): lab(img, 480, 960, "un fournisseur de boissons", t, Z(4, 109.84), 44, PAPER, INK, 2)
    if t >= Z(4, 111.56): lab(img, 760, 560, "EN DIFFICULTÉ", t, Z(4, 111.56), 56, PAPER, RED2, 6)
    if t >= Z(4, 114.48):
        lab(img, 1380, 400, "LE GROUPE DE LIDL", t, Z(4, 114.48), 66, PAPER, INK, -2)
        lab(img, 1380, 530, "entre au capital", t, Z(4, 115.96), 60, INK, SUN, 2)
    if t >= Z(4, 117.6):
        pop_word(img, 1380, 720, "2007", t, Z(4, 117.6), 140, INK, PAPER, -3)
        stamp(img, 1380, 900, "RACHAT TOTAL", RED2, 80, -6, eo(prog(t, Z(4, 118.92), .2)), lerp(1.6, 1, eo(prog(t, Z(4, 118.92), .25))))
    mascot(img, 1780, 150, t, 130, "surpris" if t > Z(4, 111.6) else "neutre")
    sx, sy = shake(t, Z(4, 118.92), 12); return cam(t, Z(4, 108.1), 12.4), sx, sy, 0

def s_prod(img, t):
    lab(img, 960, 110, "AUJOURD'HUI :", t, Z(4, 120.56), 56, PAPER, INK)
    pop_word(img, 960, 250, "SCHWARZ PRODUKTION", t, Z(4, 122.44), 110, INK, SUN, -2)
    items = [(bottle, "EAU", 123.99), (can, "SODAS", 124.96), (choco, "CHOCOLAT", 125.68), (icecream, "GLACES", 126.52),
             (coffee, "CAFÉ", 127.2), (nuts, "FRUITS SECS", 127.76), (pasta, "PÂTES", 128.56)]
    for i, (fn, nm, t0) in enumerate(items):
        t0 = Z(4, t0)
        if t < t0: continue
        x = 220 + i * 247
        put(img, fn(150), x, 540 + bob(t, i, 7, 3), 1, pin(t, t0, .35), (i * 11) % 12 - 6)
        T(img, x, 700, nm, "anton", 42, INK, "mm", eo(prog(t, t0, .3)))
    if t >= Z(4, 129.48): lab(img, 960, 860, "≈ 6 000 SALARIÉS", t, Z(4, 130.04), 90, PAPER, INK, -2)
    if t >= Z(4, 131.6): lab(img, 960, 980, "qui produisent surtout pour les magasins du groupe", t, Z(4, 132.6), 40, INK, PAPER, 1)
    src(img, t, Z(4, 122.6), "Schwarz Produktion ; Lebensmittel Zeitung")
    return cam(t, Z(4, 120.5), 13.7), 0, 0, 0

def s_chain(img, t):
    lab(img, 960, 110, "RÉSULTAT", t, Z(4, 134.25), 76, PAPER, INK)
    xs = [320, 960, 1600]
    put(img, factory(300), xs[0], 470, 1, pin(t, Z(4, 134.3)), 0); T(img, xs[0], 700, "USINE", "anton", 54, INK, "mm", 1)
    put(img, cart(300, .6), xs[2], 470, 1, pin(t, Z(4, 134.5)), 0); T(img, xs[2], 700, "RAYON", "anton", 54, INK, "mm", 1)
    a = eo(prog(t, Z(4, 134.7), .3))
    rrect(img, (760, 380, 1160, 560), 30, CORAL, a, outline=INK + (255,), width=8)
    T(img, 960, 440, "MARGE DU", "anton", 50, INK, "mm", a); T(img, 960, 505, "FOURNISSEUR", "anton", 50, INK, "mm", a)
    if t >= Z(4, 136.44): cross(img, 960, 470, 150, t, Z(4, 136.72))
    if t >= Z(4, 138.08):
        strike_line(img, 480, 800, 480 + 960 * eo(prog(t, Z(4, 138.08), .6)), 800, 1, GREEN2, 20)
        lab(img, 960, 880, "DIRECT", t, Z(4, 138.84), 60, PAPER, GREEN2, -2)
    if t >= Z(4, 139.6):
        night(img, t, Z(4, 139.6))
        lab(img, 960, 480, "LE SUPERMARCHÉ EST DEVENU", t, Z(4, 139.6), 90, PAPER, None, 0)
        lab(img, 960, 650, "SA PROPRE USINE", t, Z(4, 141.28), 130, NIGHT, SUN, -3)
    sx, sy = shake(t, Z(4, 141.48), 12); return cam(t, Z(4, 134.2), 8), sx, sy, 0

# ================= 5. le magasin-machine =================
def s_cartons(img, t):
    lab(img, 960, 110, "LE MAGASIN LUI-MÊME", t, Z(5, 143.68), 70, PAPER, INK)
    put(img, carton(380), 560, 470 + bob(t, 0, 6, 3), 1, pin(t, Z(5, 148.31)), -3)
    if t >= Z(5, 148.31): lab(img, 560, 760, "CARTONS PRÊTS À POSER", t, Z(5, 148.31), 60, INK, SUN, 2)
    for i, (w_, t0, col) in enumerate([("ON OUVRE", 149.91, SKY), ("ON POSE", 150.63, MINT), ("C'EST RANGÉ ✓".replace(" ✓", ""), 151.44, SUN)]):
        lab(img, 1380, 330 + i * 160, w_, t, Z(5, t0), 80, INK, col, (-4, 3, -2)[i])
    if t >= Z(5, 152.37):
        for i in range(5): put(img, pasta(60), 1180 + i * 90, 860, .5, 1, 0)
        strike_line(img, 1140, 860, 1140 + 480 * eo(prog(t, Z(5, 152.47), .3)), 860, 1, RED2, 18)
        lab(img, 1380, 960, "pas de remplissage boîte par boîte", t, Z(5, 152.96), 40, PAPER, INK, 1)
    mascot(img, 200, 900, t, 140, "content")
    return cam(t, Z(5, 142.3), 12.9), 0, 0, 0

def s_clone(img, t):
    lab(img, 960, 110, "TOUS LES MAGASINS SE RESSEMBLENT", t, Z(5, 155.28), 64, PAPER, INK)
    for i in range(4):
        put(img, store(220), 330 + i * 420, 370 + bob(t, i, 4, 3), 1, pin(t, Z(5, 155.44) + i * .12), 0)
    for i, (w_, t0) in enumerate([("MÊME PLAN", 157.33), ("MÊMES RAYONS", 158.16), ("MÊMES MÉTHODES", 159.07)]):
        lab(img, 400 + i * 560, 610, w_, t, Z(5, t0), 56, INK, [SUN, MINT, SKY][i], (-3, 2, -2)[i])
    if t >= Z(5, 160.4):
        put(img, clock(130), 330, 860, 1, pin(t, Z(5, 160.96)), 0)
        lab(img, 560, 860, "1 MINUTE", t, Z(5, 160.96), 56, PAPER, INK, -2)
    if t >= Z(5, 162.63): lab(img, 900, 860, "× DES MILLIERS", t, Z(5, 162.63), 56, INK, PAPER, 2)
    if t >= Z(5, 165.44): pop_word(img, 1440, 860, "= DES MILLIONS D'€", t, Z(5, 165.75), 80, PAPER, GREEN2, -3)
    sx, sy = shake(t, Z(5, 166.12), 12); return cam(t, Z(5, 155.2), 12.2), sx, sy, 0

def s_machine(img, t):
    put(img, store(360), 560, 470, 1, pin(t, Z(5, 167.44)), 0)
    lab(img, 560, 760, "un magasin un peu austère ?", t, Z(5, 167.79), 50, PAPER, INK, 2)
    if t >= Z(5, 170.0): cross(img, 560, 470, 170, t, Z(5, 170.0))
    if t >= Z(5, 170.47):
        lab(img, 1360, 420, "UNE CHAÎNE DE PRODUCTION", t, Z(5, 170.47), 70, INK, SUN, -2)
        lab(img, 1360, 560, "optimisée à la seconde", t, Z(5, 171.59), 60, PAPER, INK, 2)
        put(img, clock(150), 1360, 760, 1, pin(t, Z(5, 172.3)), (t * 120) % 360 * 0)
    mascot(img, 1760, 150, t, 130, "surpris" if t > Z(5, 170.5) else "neutre")
    return cam(t, Z(5, 167.4), 6), 0, 0, 0

# ================= 6. les arrivages =================
def s_aisle(img, t):
    lab(img, 960, 110, "LE RAYON DU MILIEU", t, Z(6, 174.28), 70, PAPER, INK)
    for i, (fn, nm, t0) in enumerate([(drill, "UNE PERCEUSE", 176.76), (fryer, "UNE FRITEUSE", 177.84), (robot, "UN ROBOT DE CUISINE", 179.04)]):
        if t < Z(6, t0) - .1: continue
        x = 400 + i * 560
        put(img, fn(260), x, 470 + bob(t, i, 8, 3), 1, pin(t, Z(6, t0) - .1), (-6, 4, -3)[i])
        T(img, x, 700, nm, "anton", 48, INK, "mm", eo(prog(t, Z(6, t0), .3)))
    if t >= Z(6, 181.48): lab(img, 640, 880, "CHAQUE SEMAINE", t, Z(6, 181.48), 66, PAPER, INK, -2)
    if t >= Z(6, 182.36): lab(img, 1300, 880, "EN QUANTITÉ LIMITÉE", t, Z(6, 182.56), 66, PAPER, RED2, 2)
    mascot(img, 1780, 150, t, 130, "content")
    return cam(t, Z(6, 173.4), 10.5), 0, 0, 0

def s_gone(img, t):
    put(img, shelf(520, t < Z(6, 185.16)), 520, 520, 1, 1, -2)
    if t >= Z(6, 185.16): pop_word(img, 520, 520, "PARTI !", t, Z(6, 185.16), 160, PAPER, RED2, -8)
    if t >= Z(6, 186.28):
        put(img, robot(280), 1360, 440 + bob(t, 0, 10, 4), 1, pin(t, Z(6, 186.52)), 5)
        lab(img, 1360, 720, "« Monsieur Cuisine »", t, Z(6, 186.73), 60, INK, SUN, -2)
        lab(img, 1360, 840, "s'arrache à chaque sortie", t, Z(6, 188.28), 56, PAPER, INK, 2)
    mascot(img, 960, 930, t, 140, "surpris")
    src(img, t, Z(6, 186.5), "La Réclame (interview Lidl France)")
    sx, sy = shake(t, Z(6, 185.16), 14); return cam(t, Z(6, 183.9), 6.3), sx, sy, 0

def s_traffic(img, t):
    if t < Z(6, 198.6):
        lab(img, 960, 110, "CE RAYON N'EST PAS LÀ PAR HASARD", t, Z(6, 190.2), 64, PAPER, INK)
        lab(img, 520, 330, "UNE RAISON DE REVENIR", t, Z(6, 192.76), 62, INK, SUN, -2)
        lab(img, 520, 460, "chaque semaine", t, Z(6, 193.64), 56, PAPER, INK, 2)
        if t >= Z(6, 194.76):
            f = eo(prog(t, Z(6, 196.68), 1.4))
            put(img, cart(420, f), 1350, 520 + bob(t, 0, 5, 3), 1, pin(t, Z(6, 194.76)), 0)
            lab(img, 1350, 840, "… et tu remplis ton caddie", t, Z(6, 196.52), 52, INK, PAPER, -1)
        mascot(img, 300, 820, t, 190, "clin" if t > Z(6, 197) else "content")
        return cam(t, Z(6, 190.2), 8.4), 0, 0, 0
    night(img, t, Z(6, 198.6))
    lab(img, 960, 430, "LA BONNE AFFAIRE ATTIRE.", t, Z(6, 198.6), 100, PAPER, None, 0)
    if t >= Z(6, 200.36): lab(img, 960, 620, "LE CADDIE RAPPORTE.", t, Z(6, 200.36), 120, NIGHT, SUN, -3)
    mascot(img, 1650, 880, t, 170, "clin")
    sx, sy = shake(t, Z(6, 201.12), 12); return cam(t, Z(6, 198.6), 3.4, .04), sx, sy, 0

# ================= 7. le chiffre qui dit tout =================
def s_profit(img, t):
    lab(img, 960, 160, "COMBIEN LIDL GAGNE-T-IL VRAIMENT ?", t, Z(7, 202.2), 70, PAPER, INK)
    if t < Z(7, 207.13): mascot(img, 960, 560, t, 300, "neutre" if t < Z(7, 204.4) else "surpris", look=(0, -1))
    if t >= Z(7, 207.13):
        pop_word(img, 960, 420, "? ? ?", t, Z(7, 207.13), 240, PAPER, NIGHT, -4)
        lab(img, 960, 600, "PERSONNE NE LE SAIT", t, Z(7, 207.34), 80, INK, SUN, 2)
    if t >= Z(7, 208.65):
        a = pin(t, Z(7, 210.49))
        rrect(img, (460, 700, 1460, 980), 34, PAPER, min(1, a), outline=INK + (255,), width=8)
        T(img, 960, 760, "CHIFFRE D'AFFAIRES DU GROUPE SCHWARZ", "anton", 44, INK, "mm", min(1, a))
        if t >= Z(7, 211.71): T(img, 960, 860, fmt(185.6 * eo(prog(t, Z(7, 211.71), 1.4)), 1) + " Md€", "anton", 100, GREEN2, "mm", 1)
        if t >= Z(7, 214.17): T(img, 960, 945, "(Lidl + Kaufland)", "semi", 32, INK, "mm", eo(prog(t, Z(7, 214.17), .3)))
    if t >= Z(7, 207.13): mascot(img, 1760, 160, t, 130, "surpris")
    src(img, t, Z(7, 211.0), "Schwarz Gruppe, exercice 2025 (mars 2025 → février 2026)")
    sx, sy = shake(t, Z(7, 207.13), 14); return cam(t, Z(7, 201.9), 13.5), sx, sy, 0

def s_secret(img, t):
    a = pin(t, Z(7, 215.45))
    rrect(img, (160, 200, 860, 520), 34, PAPER, min(1, a), outline=INK + (255,), width=8)
    T(img, 510, 290, "BÉNÉFICES", "anton", 80, INK, "mm", min(1, a))
    if t < Z(7, 216.05): T(img, 510, 420, "? ? ?", "anton", 100, INK, "mm", min(1, a))
    if t >= Z(7, 215.9): stamp(img, 510, 430, "NON PUBLIÉS", RED2, 70, -6, eo(prog(t, Z(7, 216.05), .2)), lerp(1.6, 1, eo(prog(t, Z(7, 216.05), .25))))
    if t >= Z(7, 217.05):
        put(img, stock(260), 510, 760, 1, pin(t, Z(7, 217.37)), 0); cross(img, 510, 760, 120, t, Z(7, 218.29))
        lab(img, 510, 960, "PAS EN BOURSE", t, Z(7, 218.29), 56, PAPER, INK, 2)
    if t >= Z(7, 219.01):
        put(img, icon_building(220), 1380, 460 + bob(t, 0, 5, 3), 1, pin(t, Z(7, 219.77)), 0)
        lab(img, 1380, 200, "UN RÉSEAU DE FONDATIONS", t, Z(7, 220.17), 60, INK, SUN, -2)
        if t >= Z(7, 221.55): lab(img, 1380, 740, "créé par Dieter Schwarz", t, Z(7, 222.29), 50, PAPER, INK, 2)
    if t >= Z(7, 225.69): lab(img, 1380, 900, "PAS D'ACTIONNAIRES À SATISFAIRE", t, Z(7, 225.69), 54, PAPER, RED2, -2)
    return cam(t, Z(7, 215.4), 12.6), *shake(t, Z(7, 216.05), 10), 0

def s_invest(img, t):
    if t < Z(7, 236.73):
        lab(img, 960, 110, "ALORS LIDL PEUT…", t, Z(7, 228.05), 66, PAPER, INK)
        lab(img, 560, 330, "ACCEPTER UNE MARGE + FAIBLE", t, Z(7, 228.73), 60, INK, SUN, -2)
        if t >= Z(7, 230.29): lab(img, 560, 470, "et RÉINVESTIR MASSIVEMENT", t, Z(7, 230.41), 60, PAPER, INK, 2)
        if t >= Z(7, 232.11):
            pop_word(img, 1380, 420, "≈ 9 Md€", t, Z(7, 232.57), 170, INK, PAPER, -3)
            lab(img, 1380, 600, "investis en un an", t, Z(7, 233.61), 54, PAPER, INK, 2)
        if t >= Z(7, 234.33):
            n = int(10 * eo(prog(t, Z(7, 234.49), 1.0)))
            for i in range(n): put(img, store(110), 360 + i * 130, 820, 1, pin(t, Z(7, 234.49) + i * .08, .25), 0)
            lab(img, 960, 960, "+ 300 MAGASINS (GROUPE)", t, Z(7, 234.49), 56, INK, MINT, -1)
        mascot(img, 1780, 900, t, 140, "content")
        src(img, t, Z(7, 232.4), "Schwarz Gruppe, communiqué exercice 2025")
        return cam(t, Z(7, 228), 8.7), 0, 0, 0
    night(img, t, Z(7, 236.73))
    lab(img, 960, 440, "SON VRAI AVANTAGE ?", t, Z(7, 236.73), 100, PAPER, None, 0)
    pop_word(img, 960, 640, "LA PATIENCE.", t, Z(7, 238.33), 170, NIGHT, SUN, -3)
    mascot(img, 1650, 880, t, 170, "clin")
    sx, sy = shake(t, Z(7, 238.33), 14); return cam(t, Z(7, 236.7), 3, .04), sx, sy, 0

# ================= 8. en France =================
def s_france(img, t):
    lab(img, 960, 110, "ET EN FRANCE ?", t, Z(8, 239.26), 76, PAPER, INK)
    if t >= Z(8, 240.78):
        pop_word(img, 560, 400, "≈ 1 600", t, Z(8, 241.26), 200, INK, PAPER, -3)
        lab(img, 560, 590, "supermarchés", t, Z(8, 241.82), 60, PAPER, INK, 2)
    donut(img, 1360, 480, 250, .087, SKY, t, Z(8, 244.02), "8-9 %")
    if t >= Z(8, 245.3): lab(img, 1360, 800, "du marché, selon les instituts", t, Z(8, 245.82), 46, INK, PAPER, -1)
    mascot(img, 300, 870, t, 160, "content")
    src(img, t, Z(8, 241.0), "Lidl France ; NielsenIQ et UFC-Que Choisir via LSA")
    return cam(t, Z(8, 239.2), 8.2), 0, 0, 0

def s_pressure(img, t):
    lab(img, 960, 110, "MAIS LE MODÈLE N'EST PAS INVINCIBLE", t, Z(8, 247.42), 64, PAPER, INK)
    if t >= Z(8, 249.84):
        a = eo(prog(t, Z(8, 249.84), .4))
        rrect(img, (180, 260, 900, 740), 34, PAPER, a, outline=INK + (255,), width=8)
        T(img, 540, 320, "DEPUIS L'AUTOMNE 2025", "anton", 48, INK, "mm", a)
        p = eio(prog(t, Z(8, 251.42), 1.0))
        if p > 0: strike_line(img, 260, 420, lerp(260, 820, p), lerp(420, 680, p), 1, RED2, 22)
        if t >= Z(8, 251.9): lab(img, 540, 820, "LIDL PERD DU TERRAIN", t, Z(8, 251.9), 60, PAPER, RED2, -2)
    if t >= Z(8, 253.26): lab(img, 1380, 330, "ALDI", t, Z(8, 253.26), 90, INK, SKY, -4)
    if t >= Z(8, 254.64): lab(img, 1380, 500, "LECLERC", t, Z(8, 254.64), 90, INK, SUN, 3)
    if t >= Z(8, 256.22):
        lab(img, 1380, 720, "OBJECTIF : 10 %", t, Z(8, 257.31), 80, PAPER, INK, -2)
        lab(img, 1380, 840, "du marché d'ici 2030", t, Z(8, 258.38), 50, INK, PAPER, 2)
    src(img, t, Z(8, 251.0), "Kantar Worldpanel via CB News")
    return cam(t, Z(8, 247.4), 12.5), 0, 0, 0

def s_dilemma(img, t):
    lab(img, 960, 110, "POUR Y ARRIVER, LIDL AJOUTE DES PRODUITS", t, Z(8, 259.95), 60, PAPER, INK)
    ang = -10 * eio(prog(t, Z(8, 265.1), 1.0))
    a = math.radians(ang)
    cx, cy = 960, 520
    strike_line(img, cx - 500 * math.cos(a), cy - 500 * math.sin(a), cx + 500 * math.cos(a), cy + 500 * math.sin(a), 1, INK, 20)
    rrect(img, (cx - 20, cy, cx + 20, 900), 8, INK, 1)
    lx, ly = cx - 500 * math.cos(a), cy - 500 * math.sin(a); rx, ry = cx + 500 * math.cos(a), cy + 500 * math.sin(a)
    put(img, shelf(300, True), lx, ly - 140, 1, pin(t, Z(8, 260.94)), 0)
    lab(img, lx, ly + 90, "+ DE CHOIX", t, Z(8, 264.8), 54, INK, SUN, -2)
    put(img, tag(300, "MOINS CHER", MINT), rx, ry - 100, 1, pin(t, Z(8, 260.2)), 0)
    if t >= Z(8, 265.58): lab(img, rx, ry + 90, "… un peu moins", t, Z(8, 266.56), 54, PAPER, RED2, 2)
    mascot(img, 960, 960, t, 120, "triste" if t > Z(8, 266.5) else "neutre")
    return cam(t, Z(8, 259.9), 9), 0, 0, 0

# ================= 9. la leçon =================
def s_answer(img, t):
    lab(img, 960, 110, "ALORS, LE VRAI SECRET DE LIDL ?", t, Z(9, 268.98), 70, PAPER, INK)
    lab(img, 960, 250, "pas la moins bonne qualité", t, Z(9, 272.02), 54, PAPER, INK, -1)
    if t >= Z(9, 272.5): strike_line(img, 660, 250, 660 + 600 * eo(prog(t, Z(9, 273.0), .3)), 250, 1, RED2, 16)
    if t >= Z(9, 274.5): lab(img, 960, 380, "IL A SUPPRIMÉ TOUT CE QUI COÛTE CHER", t, Z(9, 274.9), 70, INK, SUN, 2)
    if t >= Z(9, 276.7): lab(img, 960, 480, "et que tu ne vois pas", t, Z(9, 276.94), 46, PAPER, INK, -1)
    for i, (w_, t0) in enumerate([("LE CHOIX INUTILE", 278.26), ("LA PUB DES MARQUES", 279.54), ("LES INTERMÉDIAIRES", 280.98), ("LES MINUTES PERDUES", 282.18)]):
        if t < Z(9, t0): continue
        x, y = 560 + (i % 2) * 800, 660 + (i // 2) * 170
        lab(img, x, y, w_, t, Z(9, t0), 60, INK, PAPER, (-2, 2, 2, -2)[i])
        strike_line(img, x - 300, y, x - 300 + 600 * eo(prog(t, Z(9, t0) + .4, .25)), y, 1, RED2, 14)
    mascot(img, 1800, 1000, t, 100, "clin")
    return cam(t, Z(9, 268.9), 14.5), 0, 0, 0

def s_everywhere(img, t):
    lab(img, 960, 110, "CETTE IDÉE, TU LA RETROUVES PARTOUT", t, Z(9, 283.44), 64, PAPER, INK)
    if t >= Z(9, 285.9):
        put(img, plane(320), 520, 400 + bob(t, 0, 10, 2), 1, pin(t, Z(9, 285.94)), -6)
        lab(img, 520, 600, "RYANAIR", t, Z(9, 285.94), 70, INK, SUN, -2)
        lab(img, 520, 710, "1 seul modèle d'avion", t, Z(9, 286.74), 46, PAPER, INK, 2)
    if t >= Z(9, 288.6):
        put(img, flatpack(320), 1400, 400 + bob(t, 1, 8, 3), 1, pin(t, Z(9, 288.66)), 5)
        lab(img, 1400, 600, "IKEA", t, Z(9, 288.66), 70, INK, SKY, 2)
        lab(img, 1400, 710, "tu montes toi-même tes meubles", t, Z(9, 289.54), 46, PAPER, INK, -2)
    for i, (w_, t0, col) in enumerate([("MOINS DE CHOIX", 291.62, MINT), ("MOINS D'ÉTAPES", 292.74, CORAL), ("MOINS CHER", 293.82, SUN)]):
        if t >= Z(9, t0): lab(img, 420 + i * 540, 900, w_, t, Z(9, t0), 64 if i < 2 else 86, INK, col, (-3, 2, -4)[i])
    sx, sy = shake(t, Z(9, 293.82), 12); return cam(t, Z(9, 283.4), 11.5), sx, sy, 0

def s_final(img, t):
    night(img, t, Z(9, 294.9))
    lab(img, 960, 430, "Le prix bas, c'est ce que tu vois.", t, Z(9, 294.96), 100, PAPER, None, 0)
    if t >= Z(9, 296.98): lab(img, 960, 610, "Ce qu'on a enlevé, c'est ce qui rapporte.", t, Z(9, 296.98), 90, NIGHT, SUN, -2)
    mascot(img, 1650, 880, t, 180, "clin")
    return cam(t, Z(9, 294.9), 4.5, .04), 0, 0, 0

def s_outro(img, t):
    mascot(img, 960, 260, t, 260, "content", wave=1)
    lab(img, 960, 500, "L'ENVERS DU BUSINESS", t, Z(10, 299.5), 100, PAPER, INK)
    if t >= Z(10, 303.66): lab(img, 960, 640, "ABONNE-TOI", t, Z(10, 303.66), 80, PAPER, RED2, -3)
    if t >= Z(10, 304.6):
        lab(img, 960, 800, "TU AS RATÉ SHEIN ?", t, Z(10, 305.06), 50, INK, None, 0)
        lab(img, 960, 910, "la vidéo est juste ici →", t, Z(10, 306.51), 56, INK, SUN, 2)
    return 1.0, 0, 0, 0

def s_end(img, t):
    t0 = END0
    lab(img, 960, 140, "MERCI D'AVOIR REGARDÉ !", t, t0, 80, PAPER, INK)
    a = eo(prog(t, t0, .5))
    for i, txt in enumerate(["vidéo Shein", "vidéo conseillée"]):
        x = 150 + i * 620
        rrect(img, (x, 360, x + 560, 675), 26, PAPER, a, outline=INK + (255,), width=6)
        T(img, x + 280, 520, txt, "bold", 34, (120, 120, 140), "mm", a)
    mascot(img, 1590, 520, t, 280, "content", alpha=a)
    lab(img, 1590, 760, "ABONNE-TOI", t, t0 + .3, 50, PAPER, RED2, 0)
    return 1.0, 0, 0, 0

# cartes : (début, n°, titre, couleur)
CARDS = [(Z(2, 29.96) - 1.4, 1, "MOINS DE CHOIX", SUN), (Z(3, 71.21) - 1.4, 2, "SES PROPRES MARQUES", CORAL),
         (Z(4, 108.12) - 1.4, 3, "IL FABRIQUE LUI-MÊME", MINT), (Z(5, 142.31) - 1.4, 4, "UN MAGASIN-MACHINE", SKY),
         (Z(6, 173.4) - 1.4, 5, "LA RUÉE DES ARRIVAGES", PINK), (Z(7, 201.93) - 1.4, 0, "#", SUN),
         (Z(8, 239.26) - 1.4, None, "ET EN FRANCE ?", SKY), (Z(9, 268.98) - 1.4, None, "LA VRAIE LEÇON", SUN)]
def mk_card(c):
    t0, n, title, col = c
    if n == 0: return lambda img, t: number_card(img, t, t0)
    return lambda img, t: secret_card(img, t, t0, n, title, col)

STING = 29.96
TL = [(0.0, s_open, "sun"), (STING, lambda img, t: sting(img, t, STING), "pink"),
      (CARDS[0][0], mk_card(CARDS[0]), "night"), (Z(2, 29.96), s_hyper, "paper"), (Z(2, 37.4), s_lidlshelf, "sky"), (Z(2, 48.5), s_volume, "sun"),
      (Z(2, 58.7), s_simple, "grape"), (Z(2, 66.1), s_punch2, "night"),
      (CARDS[1][0], mk_card(CARDS[1]), "night"), (Z(3, 71.21), s_labels, "mint"), (Z(3, 81.85), s_brandcost, "sky"), (Z(3, 89.8), s_tender, "paper"), (Z(3, 104.9), s_further, "coral"),
      (CARDS[2][0], mk_card(CARDS[2]), "night"), (Z(4, 108.12), s_2005, "sky"), (Z(4, 120.45), s_prod, "pink"), (Z(4, 134.15), s_chain, "mint"),
      (CARDS[3][0], mk_card(CARDS[3]), "night"), (Z(5, 142.31), s_cartons, "sun"), (Z(5, 155.15), s_clone, "sky"), (Z(5, 167.3), s_machine, "grape"),
      (CARDS[4][0], mk_card(CARDS[4]), "night"), (Z(6, 173.4), s_aisle, "coral"), (Z(6, 183.8), s_gone, "paper"), (Z(6, 190.1), s_traffic, "mint"),
      (CARDS[5][0], mk_card(CARDS[5]), "night"), (Z(7, 201.93), s_profit, "sky"), (Z(7, 215.3), s_secret, "sun"), (Z(7, 227.9), s_invest, "mint"),
      (CARDS[6][0], mk_card(CARDS[6]), "night"), (Z(8, 239.26), s_france, "blue"), (Z(8, 247.3), s_pressure, "paper"), (Z(8, 259.8), s_dilemma, "grape"),
      (CARDS[7][0], mk_card(CARDS[7]), "night"), (Z(9, 268.98), s_answer, "sky"), (Z(9, 283.3), s_everywhere, "pink"), (Z(9, 294.8), s_final, "night"),
      (Z(10, 299.42), s_outro, "sun"), (END0, s_end, "sky")]
