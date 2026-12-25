# Recadre les photos du créateur en 1920x1080 et relie les clips. nom:(début du fichier,cx,cy,largeur)
import glob,os
from PIL import Image
P={'neon':('da1c185b',.5,.45,1),'barbu':('d8e1c3bd',.5,.24,1),'verte':('2f1177e4',.5,.5,1),'noire':('405998cc',.5,.5,1),'blonde':('b646f1b0',.5,.3,1),'fine':('d685f9d7',.5,.5,1),'laser':('84e58dd4',.5,.35,1),'ecaille':('527bd282',.5,.5,1),'famille':('3003b0b7',.5,.4,1),'fond':('f404d931',.8,.45,.6),'mur':('765f5037',.5,.4,1),'cliente':('f404d931',.5,.4,1)}
for n,(f,cx,cy,z) in P.items():
    im=Image.open(f'photos/{f}.jpg').convert('RGB');W,H=im.size;w=min(W,H*16/9)*z;h=w*9/16
    x=min(max(cx*W-w/2,0),W-w);y=min(max(cy*H-h/2,0),H-h);im.crop((int(x),int(y),int(x+w),int(y+h))).resize((1920,1080),Image.LANCZOS).save(f'assets/ph_{n}.jpg',quality=93)
for v in glob.glob('mixkit/v_*.mp4'):
    d='assets/'+os.path.basename(v)
    if not os.path.exists(d): os.link(v,d)
