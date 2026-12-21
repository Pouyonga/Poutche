# YouTube thumbnails 1280x720 for the McDonald's video (3 variants for A/B test)
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import numpy as np
W,H=1280,720; FD="/usr/share/fonts/opentype/inter/"
BLK=lambda s: ImageFont.truetype(FD+"InterDisplay-Black.otf",s)
YEL=(255,214,0); RED=(230,30,35); WHITE=(255,255,255)
def cover(path,zoom=1.0,cx=.5,cy=.5):
    im=Image.open(path).convert('RGB'); s=max(W/im.width,H/im.height)*zoom
    im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    x=int(clamp(cx*im.width-W/2,0,im.width-W)); y=int(clamp(cy*im.height-H/2,0,im.height-H))
    return im.crop((x,y,x+W,y+H))
def clamp(v,a,b): return max(a,min(b,v))
def pop(im,c=1.25,s=1.3,b=1.08): return ImageEnhance.Brightness(ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(c)).enhance(s)).enhance(b)
def txt(d,xy,s,size,fill,anchor='la',stroke=10):
    d.text(xy,s,font=BLK(size),fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=(0,0,0))
def band(d,xy,s,size,bg,fg=WHITE,pad=18,anchor_x='l'):
    f=BLK(size); x,y=xy; w=d.textlength(s,font=f); 
    if anchor_x=='m': x-=w/2+pad
    d.rectangle((x,y,x+w+2*pad,y+size*1.12+pad),fill=bg); d.text((x+pad,y+pad*0.45),s,font=f,fill=fg)
def ring(d,box,col=RED,w=12): d.ellipse(box,outline=col,width=w)
def shade(im,side='left',amt=.75):
    a=np.linspace(1,0,W) if side=='left' else np.linspace(0,1,W)
    m=Image.fromarray((np.tile(np.clip(a*1.4,0,1),(H,1))*255*amt).astype(np.uint8),'L')
    return Image.composite(Image.new('RGB',(W,H)),im,m)

# A : vue aérienne + "10 MILLIARDS DE LOYERS"
im=pop(cover('../mcdo_test/dl/p1.jpg',1.3,.30,.30)); im=shade(im,'left',.8); d=ImageDraw.Draw(im)
ring(d,(700,10,1270,440)); 
txt(d,(50,330),"10 MILLIARDS",112,YEL)
band(d,(50,470),"DE LOYERS",96,RED)
im.save('mcdo_A.jpg',quality=95)

# B : burger barré vs terrain
L=cover('burger.jpg',1.0,.5,.5).crop((0,0,W//2,H)); L=ImageEnhance.Color(L).enhance(.75); L=ImageEnhance.Brightness(L).enhance(1.0)
R=pop(cover('../mcdo_test/dl/p1.jpg',1.5,.47,.27)).crop((W//4,0,W//4+W//2,H))
im=Image.new('RGB',(W,H)); im.paste(L,(0,0)); im.paste(R,(W//2,0)); d=ImageDraw.Draw(im)
d.line((120,140,520,560),fill=RED,width=34); d.line((520,140,120,560),fill=RED,width=34)
d.rectangle((W//2-4,0,W//2+4,H),fill=WHITE)
txt(d,(W*0.25,620),"PAS ÇA",100,WHITE,'mm')
ring(d,(760,90,1220,450),YEL,14)
txt(d,(W*0.75,620),"ÇA.",110,YEL,'mm')
im.save('mcdo_B.jpg',quality=95)

# C : le document 10-K entouré
doc=Image.open('../mcdo_test/doc_rents.png').convert('RGB')
bg=Image.new('RGB',(W,H),(18,18,22))
dw=1500; s=dw/doc.width; doc=doc.resize((dw,int(doc.height*s)),Image.LANCZOS)
import json; m=json.load(open('../mcdo_test/doc_meta.json'))['rents']
src=Image.open('../mcdo_test/doc_rents.png').convert('RGB'); sw,sh=src.size
top=int(sh*(m['y']-1.15*m['h'])); lab=src.crop((80,top,620,sh)); col=src.crop((1780,top,2070,sh)); m={'y':(sh*m['y']-top)/(sh-top),'h':sh*m['h']/(sh-top)}; sh=sh-top
cmp=Image.new('RGB',(lab.width+col.width+40,sh),(255,255,255)); cmp.paste(lab,(0,0)); cmp.paste(col,(lab.width+40,0))
z=1180/cmp.width; cmp=cmp.resize((1180,int(sh*z)),Image.LANCZOS)
dd=ImageDraw.Draw(cmp); ry=cmp.height*(m['y']+m['h']/2)
dd.ellipse((int(cmp.width*.60),int(ry-70),int(cmp.width*.995),int(ry+70)),outline=RED,width=11)
cmp=cmp.rotate(-2,expand=True,fillcolor=(18,18,22),resample=Image.BICUBIC)
bg.paste(cmp,(50,300)); d=ImageDraw.Draw(bg)
txt(d,(50,30),"LA PREUVE",140,YEL)
band(d,(56,190),"McDO = IMMOBILIER",54,RED)
bg=bg.filter(ImageFilter.SHARPEN); bg.save('mcdo_C.jpg',quality=95)
print('ok')
