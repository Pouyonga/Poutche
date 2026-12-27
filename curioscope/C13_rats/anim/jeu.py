from PIL import Image,ImageFilter,ImageEnhance
import numpy as np
g=Image.open('/tmp/claude-0/s/922075397558/scratchpad/ph/loc_big/g9.jpg').convert('L')
print(g.size)
box=(12,250,962,250+534)
b=g.crop(box).resize((1920,1080),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
b=Image.merge('RGB',(b,)*3)
b.save('/tmp/claude-0/s/922075397558/scratchpad/ph/jeu_vide.png')
r=Image.open('anim/rat_jeu.png').convert('RGBA');r=r.crop(r.getbbox())
# nettoyage: masque dur
a=np.array(r).astype(float);al=a[...,3];al=np.clip((al-110)/110,0,1)*255
L=a[...,:3].mean(2)
import sys
X,Y,H=map(int,sys.argv[1:4])
out=np.dstack([L,L,L,al]).astype('uint8');r=Image.fromarray(out,'RGBA');r=r.crop(r.getchannel('A').getbbox())
print(r.size)
r=r.resize((int(r.width*H/r.height),H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5,130,1))
q=np.array(r).astype(float);m=q[...,:3];q[...,:3]=((m-105)*1.15+66);r=Image.fromarray(q.clip(0,255).astype('uint8'),'RGBA')
im=b.copy()
sh=Image.new('L',im.size,0)
from PIL import ImageDraw
ImageDraw.Draw(sh).ellipse((X-6,Y+H-16,X+r.width*0.75,Y+H+10),fill=150);sh=sh.filter(ImageFilter.GaussianBlur(7))
im.paste((12,12,12),mask=sh)
im.paste(r,(X,Y),r.filter(ImageFilter.GaussianBlur(.6)))
n=np.array(im).astype(float);rng=np.random.default_rng(1);n+=rng.normal(0,5,n.shape[:2])[...,None]
im=Image.fromarray(n.clip(0,255).astype('uint8'));im.paste(b.crop((655,500,690,615)),(655,500));im.save('/tmp/claude-0/s/922075397558/scratchpad/ph/jeu.png')
c=im.crop((X-250,Y-200,X+450,Y+300));c.save('/tmp/claude-0/s/922075397558/scratchpad/ph/jeu_z.png')
