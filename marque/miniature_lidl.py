# Miniature Lidl (1280x720) : rayon qui déborde vs un seul ketchup sous les projecteurs, « MOINS = MOINS CHER » (« 10× PLUS » : un hypermarché a des dizaines de milliers de références contre ≈ 3 600), mascotte Sou.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../style2")); sys.path.insert(0, os.path.join(HERE, "../black_friday/video")); sys.path.insert(0, os.path.join(HERE, "../lidl/video"))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import gfx, gfx2
from style import font, draw_text, YELLOW, RED, WHITE, GREEN
from lidl import shelf, ketchup, tag
W, H = 1280, 720
OUT = sys.argv[1] if len(sys.argv) > 1 else "miniature.png"

yy, xx = np.mgrid[0:H, 0:W]
base = np.array((14, 12, 24), float)[None, None, :].repeat(H, 0).repeat(W, 1)
def glow(cx, cy, r, col, k):
    g = np.clip(1 - np.hypot(xx - cx, yy - cy) / r, 0, 1) ** 2 * k
    return g[..., None] * (np.array(col, float) - base)
arr = base + glow(250, 420, 480, (90, 90, 130), .5) + glow(640, 430, 360, (255, 220, 120), .75) + glow(1050, 380, 520, (30, 150, 80), .45)
img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")

def shadowed(L, x, y, a=.55, blur=14):
    m = blur * 3; big = Image.new("RGBA", (L.width + 2 * m, L.height + 2 * m), (0, 0, 0, 0)); big.paste(L, (m, m))
    sh = Image.new("RGBA", big.size, (0, 0, 0, 0)); sh.putalpha(big.getchannel("A").point(lambda v: int(v * a)))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)), (x - m + 10, y - m + 14)); img.alpha_composite(big, (x - m, y - m))

S = shelf(440, True).rotate(4, resample=Image.BICUBIC, expand=True)
S = Image.blend(Image.new("RGBA", S.size, (0, 0, 0, 0)), S, .85)
shadowed(S, 20, 210)
draw_text(img, (250, 640), "10× PLUS", font("anton", 80), WHITE, anchor="mm", stroke=6, stroke_fill=(0, 0, 0))
K = ketchup(190).rotate(-8, resample=Image.BICUBIC, expand=True)
shadowed(K, 560, 230)
shadowed(tag(270, "1 SEUL", (80, 220, 160)).rotate(10, resample=Image.BICUBIC, expand=True), 400, 520)
draw_text(img, (1250, 40), "LIDL", font("anton", 170), WHITE, anchor="ra", stroke=8, stroke_fill=(0, 0, 0), shadow=(6, 10, 12, .9))
draw_text(img, (1250, 250), "MOINS =", font("anton", 120), WHITE, anchor="ra", stroke=8, stroke_fill=(0, 0, 0), shadow=(6, 10, 12, .9))
draw_text(img, (1250, 400), "MOINS CHER", font("anton", 130), GREEN, anchor="ra", stroke=8, stroke_fill=(0, 0, 0), shadow=(6, 10, 12, .9))
L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gfx2.mascot(L, 520, 150, 0.5, 150, "clin"); img.alpha_composite(L)
img.convert("RGB").save(OUT, quality=95)
img.convert("RGB").resize((320, 180), Image.LANCZOS).save(OUT.replace(".png", "_mobile.png"))
print("ok")
