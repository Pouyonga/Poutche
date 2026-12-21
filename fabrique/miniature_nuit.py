# Façade Lidl de jour -> scène de nuit, enseigne allumée, un seul bandeau (miniatures V05).
# Les polygones (enseigne, vitres) sont propres à cette photo : à redéfinir pour une autre façade.
# usage : python3 miniature_nuit.py <dossier contenant c/i-000.jpg (façade CMJN)> <dossier_sortie existant>
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
L,O=sys.argv[1:3]
c=Image.open(L+'/c/i-000.jpg'); a=255-np.asarray(c).astype(np.float32)   # CMJN Adobe inversé
if a[:60].mean()<0: pass
def rgb(a): return np.stack([(255-a[...,i])*(255-a[...,3])/255 for i in range(3)],-1)
r1=rgb(a); r2=rgb(255-a); r=r1 if r1[:300].mean()>r2[:300].mean() else r2   # le ciel est clair
y0=505; im=Image.fromarray(r.clip(0,255).astype(np.uint8)).crop((0,y0,1255,y0+706)).resize((1920,1080),Image.LANCZOS)
im=im.filter(ImageFilter.UnsharpMask(2.2,110,2)); im.save(O+'/base.png')
f=np.asarray(im).astype(np.float32)/255; H,W=f.shape[:2]; s=1920/1255
P=lambda pts:[((x*1255/1240)*s,(y*1770/1754-y0)*s) for x,y in pts]
def mask(polys,bl):
    m=Image.new('L',(W,H));d=ImageDraw.Draw(m)
    for p in polys:d.polygon(P(p),fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(bl))).astype(np.float32)[...,None]/255
sign=mask([[(445,657),(722,655),(718,914),(438,912)]],2)
win=mask([[(303,640),(438,655),(436,985),(290,985)],[(752,672),(1172,690),(1172,1320),(692,1318),(694,925),(752,925)],[(470,1000),(690,1000),(690,1320),(470,1310)]],5)
g=f.mean(-1,keepdims=True)
yy=np.linspace(0,1,H)[:,None,None]
night=(f*.55+g*.45)**1.35*np.array([.26,.34,.58])
warm=np.clip(f**.85*np.array([1.25,.86,.42])*.85+np.array([.22,.12,.02]),0,1)
out=night*(1-win)+warm*win
sg=np.clip((f-.5)*1.2+.58,0,1); lum=sg.mean(-1,keepdims=True); sg=np.clip(lum+(sg-lum)*1.35,0,1)
out=out*(1-sign)+sg*sign
def glow(m,b): 
    return np.asarray(Image.fromarray((m[...,0]*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(b))).astype(np.float32)[...,None]/255
out+=glow(sign,90)*(1-sign)*np.array([.42,.34,.05])+glow(win,70)*(1-win)*(1-sign)*np.array([.30,.16,.03])
xx=np.linspace(-1,1,W)[None,:,None]; out*=1-.45*np.clip(xx**2*.7+(yy*2-1)**2*.6-.25,0,1)
B=Image.fromarray((out.clip(0,1)*255).astype(np.uint8))
F=lambda z:ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf",z)
def make(txt,name,bg,fg):
    im=B.copy(); z=236
    while F(z).getlength(txt)>1700: z-=4
    w=int(F(z).getlength(txt)); h=int(z*1.28)
    b=Image.new('RGBA',(w+110,h),bg+(255,)); d=ImageDraw.Draw(b); d.text(((w+110)//2,h//2),txt,font=F(z),fill=fg,anchor='mm')
    b=b.rotate(1.6,expand=True,resample=Image.BICUBIC); x=(W-b.width)//2; y=H-b.height-45
    sh=Image.new('RGBA',b.size); sh.paste((0,0,0,230),mask=b.split()[3]); q=Image.new('RGBA',im.size); q.paste(sh,(x+8,y+14)); im.paste(q.filter(ImageFilter.GaussianBlur(14)),(0,0),q.filter(ImageFilter.GaussianBlur(14)))
    im.paste(b,(x,y),b); im=im.resize((1280,720),Image.LANCZOS); im.save(f'{O}/{name}.jpg',quality=93); return im
A=make("ZÉRO CHOIX ?","V05-miniature-A",(255,214,0),(12,12,14)); C=make("TOUT EST À EUX ?","V05-miniature-B",(226,28,34),(255,255,255))
s=Image.new('RGB',(1290,900),'white'); s.paste(A,(0,0)); s.paste(A.resize((320,180)),(0,720)); s.paste(C.resize((320,180)),(330,720)); s.save(O+'/check.png')
