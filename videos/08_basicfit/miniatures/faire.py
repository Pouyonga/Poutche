# Miniatures V08 : photo réelle, plaque Basic-Fit, un seul bandeau. usage : python3 faire.py (depuis miniatures/)
import numpy as np
from PIL import Image,ImageOps,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H=1280,720; JA,NO,RO,BL,OR=(255,214,0),(12,12,14),(222,28,34),(255,255,255),(255,106,0)
l=np.asarray(Image.open('logo.png').convert('RGB')).astype(float); m=np.clip((l[...,0]-l[...,2]-90)/90,0,1); y,x=np.where(m>.5); m=m[max(0,y.min()-2):y.max()+3,max(0,x.min()-2):x.max()+3]
LOGO=Image.fromarray((m*255).astype(np.uint8))
F=lambda z:ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf",z)
def colle(im,b,x,y):
    im=im.convert('RGBA'); sh=Image.new('RGBA',(W,H)); q=Image.new('RGBA',b.size,(0,0,0,235)); q.putalpha(b.split()[3]); sh.paste(q,(x+6,y+12)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12))); im.alpha_composite(b,(x,y)); return im.convert('RGB')
def plaque(im,x,y,w,ang=0):
    q=LOGO.resize((w,int(w*LOGO.height/LOGO.width)),Image.LANCZOS); b=Image.new('RGBA',(w+70,q.height+44),OR+(255,)); b.paste(Image.new('RGBA',q.size,BL+(255,)),(35,22),q)
    return colle(im,ImageOps.expand(b,3,(0,0,0,0)).rotate(ang,expand=True,resample=Image.BICUBIC),x,y)
def bande(im,t,bg,fg,zm=172):
    z=zm
    while F(z).getlength(t)>1130: z-=3
    b=Image.new('RGBA',(int(F(z).getlength(t))+80,int(z*1.24)),bg+(255,)); ImageDraw.Draw(b).text((b.width//2,b.height//2),t,font=F(z),fill=fg,anchor='mm')
    b=ImageOps.expand(b,3,(0,0,0,0)).rotate(1.6,expand=True,resample=Image.BICUBIC); return colle(im,b,(W-b.width)//2,H-b.height-28)
def cadre(src,b,bri,sat,con=1.12,f=.45):
    i=Image.open(src).convert('RGB').crop(b).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2)); i=ImageEnhance.Contrast(ImageEnhance.Color(ImageEnhance.Brightness(i).enhance(bri)).enhance(sat)).enhance(con)
    y,x=np.mgrid[-1:1:H*1j,-1:1:W*1j]; return Image.fromarray((np.asarray(i)*(1-f*np.clip(x**2*.7+y**2*.6-.2,0,1))[...,None]).astype(np.uint8))
def bloc(im,lignes,z,cx,y,bg,fg,pad=34):  # bandeau sur plusieurs lignes, pour laisser libre le coin de la durée YouTube (x > 985 et y > 508)
    f=F(z); w=int(max(f.getlength(t) for t in lignes))+2*pad; lh=int(z*1.08); h=lh*len(lignes)+int(z*.2)
    b=Image.new('RGBA',(w,h),bg+(255,)); d=ImageDraw.Draw(b)
    for i,t in enumerate(lignes): d.text((w//2,int(z*.1)+lh*i+lh//2+int(z*.05)),t,font=f,fill=fg,anchor='mm')
    b=ImageOps.expand(b,3,(0,0,0,0)).rotate(1.6,expand=True,resample=Image.BICUBIC); assert y+b.height<=508,y+b.height; return colle(im,b,cx-b.width//2,y)
A=cadre('fond_canape.png',(660,170,1810,817),.92,1.3); A=plaque(A,655,8,520,-2); bloc(A,['EN PLEINE','SÉANCE'],112,935,220,JA,NO).save('V08-miniature-A.jpg',quality=94)
b=Image.open('fond_salle.png').size; B=cadre('fond_salle.png',(0,int(b[1]*.02),int(b[0]*.98),int(b[1]*1.0)),.85,1.25); B=plaque(B,300,36,600,0); bande(B,'OÙ SONT-ILS ?',RO,BL).save('V08-miniature-B.jpg',quality=94)
C=cadre('../assets/facade_orange.jpg',(90,15,1700,921),1.08,1.3); bande(C,'PAYER POUR RIEN ?',JA,NO).save('V08-miniature-C.jpg',quality=94)
