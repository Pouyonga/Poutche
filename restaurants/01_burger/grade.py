# Étalonne les images du gril (braises roses -> orange) : python3 grade.py <dossier_png>
import cv2, glob, os, sys, numpy as np
os.makedirs('assets/gril', exist_ok=True)
for k, g in enumerate(sorted(glob.glob(sys.argv[1] + '/g_*.png'))):
    i = cv2.imread(g).astype(np.float32) * np.float32([.78, .95, 1.06]); b, gg, r = cv2.split(i); m = np.clip((r - 1.2 * gg - 15) / 40, 0, 1) * np.clip((r - 120) / 60, 0, 1) * np.clip((np.arange(len(r))[:, None] / len(r) - .5) / .05, 0, 1); m = m.astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), 1.2)
    gg = gg + m * (r * .43 - gg); b = b * (1 - .93 * m); o = cv2.merge([b, gg, r])
    lum = cv2.GaussianBlur(o * m[..., None], (0, 0), 14); cv2.imwrite(f'{sys.argv[1]}/e_{k:02d}.png', np.clip(o * 1.12 + lum * np.float32([.08, .22, .5]), 0, 255).astype(np.uint8))
# fluidité : 7,5 -> 30 images/s par compensation de mouvement
os.system(f"ffmpeg -y -loglevel error -framerate 7.5 -i {sys.argv[1]}/e_%02d.png -vf minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir -start_number 0 -q:v 2 assets/gril/%02d.jpg")
