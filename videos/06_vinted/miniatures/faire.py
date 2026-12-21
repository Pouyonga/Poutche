# Miniatures V06 : enseigne néon tirée de la photo du siège, un seul bandeau. usage : python3 faire.py (depuis miniatures/)
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H=1280,720; Z=3
s=Image.open('../assets/ph_siege.jpg'); b0=(800,400,1220,590); c=s.crop(b0)
r=np.asarray(c).astype(np.float32)[...,0]/255; m=np.clip((r-.60)/.1,0,1)
k=np.zeros_like(m); k[32:156,28:392]=1; m=m*k
mk=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).resize((c.width*6,c.height*6),Image.LANCZOS).filter(ImageFilter.GaussianBlur(13)).point(lambda v:max(0,min(255,(v-112)*8)))
def neon(im,cx,cy,w,force=1.):
    q=mk.resize((w,int(w*mk.height/mk.width)),Image.LANCZOS); L=Image.new('L',(W,H)); L.paste(q,(cx-q.width//2,cy-q.height//2))
    a=np.asarray(im.convert('RGB')).astype(np.float32)/255; g=lambda x:np.asarray(L.filter(ImageFilter.GaussianBlur(x))).astype(np.float32)[...,None]/255
    a=a*(1-.55*g(30)); a+=g(10)*np.array([.1,.85,.85])*.9*force+g(45)*np.array([.02,.6,.65])*1.2*force+g(130)*np.array([.0,.32,.36])*force
    M=g(.6); core=np.asarray(L.filter(ImageFilter.GaussianBlur(5))).astype(np.float32)[...,None]/255
    a=a*(1-M)+(np.array([.35,.95,.93])*(1-core)+np.array([1,1,1])*core)*M
    return Image.fromarray((a.clip(0,1)*255).astype(np.uint8))
F=lambda z:ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf",z)
def bande(im,t,bg,fg,zm=172):
    z=zm
    while F(z).getlength(t)>1130: z-=3
    w=int(F(z).getlength(t))+80; h=int(z*1.24); b=Image.new('RGBA',(w,h),bg+(255,)); ImageDraw.Draw(b).text((w//2,h//2),t,font=F(z),fill=fg,anchor='mm')
    b=b.rotate(1.6,expand=True,resample=Image.BICUBIC); x,y=(W-b.width)//2,H-b.height-28
    sh=Image.new('RGBA',(W,H)); q=Image.new('RGBA',b.size,(0,0,0,235)); q.putalpha(b.split()[3]); sh.paste(q,(x+6,y+12)); sh=sh.filter(ImageFilter.GaussianBlur(12))
    im=im.convert('RGBA'); im.alpha_composite(sh); im.alpha_composite(b,(x,y)); return im.convert('RGB')
def cadre(src,b,bri,sat,con=1.1):
    i=Image.open(src).convert('RGB').crop(b).resize((W,H),Image.LANCZOS); return ImageEnhance.Contrast(ImageEnhance.Color(ImageEnhance.Brightness(i).enhance(bri)).enhance(sat)).enhance(con)
def vig(i,f=.55):
    y,x=np.mgrid[-1:1:H*1j,-1:1:W*1j]; return Image.fromarray((np.asarray(i)*(1-f*np.clip(x**2*.7+y**2*.6-.2,0,1))[...,None]).astype(np.uint8))
JA,NO,RO,BL=(255,214,0),(12,12,14),(222,28,34),(255,255,255)
N=Image.open('../assets/ph_siege_nuit.jpg'); d=N.crop((760,575,1260,765)); mm=Image.new('L',d.size,0); ImageDraw.Draw(mm).rectangle((25,20,475,170),fill=255); N.paste(d,(760,395),mm.filter(ImageFilter.GaussianBlur(12))); N.save('/tmp/nuit_sans.png')   # on efface l'enseigne d'origine
A=cadre('/tmp/nuit_sans.png',(560,310,1460,816),1.35,1.25); A=neon(vig(A),640,215,1010)
A=bande(A,'1,1 MILLIARD €',JA,NO); A.save('V06-miniature-A.jpg',quality=94)
B=cadre('../assets/7.jpg',(60,560,1960,1629),.72,1.2,1.15); B=neon(vig(B,.6),640,190,900)
B=bande(B,'QUI ENCAISSE ?',RO,BL); B.save('V06-miniature-B.jpg',quality=94)
import os
if os.path.exists('couple.jpg'):
    C=vig(cadre('couple.jpg',(0,0)+Image.open('couple.jpg').size,1.08,1.2),.5); C=bande(C,'0 € DE FRAIS ?',JA,NO,118); C.save('V06-miniature-C.jpg',quality=94)
