# Recadre les photos en 1920x1080 et relie les clips Mixkit.
import glob,os
from PIL import Image
P={'bleu':('casse_bleu',.5,.5,1),'portefeuille':('casse_portefeuille',.5,.5,1),'route':('casse_route',.5,.5,1),'rue':('choc_rue',.5,.35,1),'rousse':('choc_rousse',.5,.4,1),'blonde':('choc_blonde',.5,.3,1)}
for n,(f,cx,cy,z) in P.items():
    im=Image.open(f'assets/{f}.jpg').convert('RGB');W,H=im.size;w=min(W,H*16/9)*z;h=w*9/16
    x=min(max(cx*W-w/2,0),W-w);y=min(max(cy*H-h/2,0),H-h);im.crop((int(x),int(y),int(x+w),int(y+h))).resize((1920,1080),Image.LANCZOS).save(f'assets/ph_{n}.jpg',quality=93)
for v in glob.glob('mixkit/v_*.mp4'):
    d='assets/'+os.path.basename(v)
    if not os.path.exists(d): os.link(v,d)
