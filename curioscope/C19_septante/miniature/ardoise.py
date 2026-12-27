# vraie ardoise photographiée (P. A. Dohnálek, CC BY-SA 3.0 cz) : détourée, tournée, raccourcie. python3 miniature/ardoise.py ardoise_face.jpg
import sys,numpy as np
from PIL import Image,ImageFilter,ImageEnhance,ImageDraw
im=Image.open(sys.argv[1]).convert('RGB');o=im.crop((203,208,1066,1312));W,H=o.size
m=Image.new('L',(W*2,H*2),0);ImageDraw.Draw(m).rounded_rectangle((8,8,W*2-10,H*2-10),200,fill=255);o.putalpha(m.resize((W,H)).filter(ImageFilter.GaussianBlur(1)))
o=o.rotate(90,expand=True);W,H=o.size;cut=190;bw=40;h=H//2-cut//2;r=Image.new('RGBA',(W,H-cut));r.paste(o.crop((0,H//2+cut//2,W,H)),(0,h))
a=np.array(r).astype(float);t=np.array(o.crop((0,0,W,h+bw))).astype(float);a[:h]=t[:h]
for i in range(bw):a[h+i]=t[h+i]*(1-i/bw)+a[h+i]*(i/bw)
r=Image.fromarray(a.clip(0,255).astype('uint8'));al=r.split()[3];c=r.convert('RGB').filter(ImageFilter.MedianFilter(3))
c=ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(c).enhance(1.18)).enhance(1.14)).enhance(1.08).resize((2208,(H-cut)*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,80,2));c.putalpha(al.resize(c.size));c.save('assets/x_vraie_ardoise.png')
