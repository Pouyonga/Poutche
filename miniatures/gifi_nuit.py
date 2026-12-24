# V12 GiFi : façade de jour (Wikimedia, Coignières) -> scène de nuit, enseigne éteinte ; Action éclairci. Effets de lumière seulement.
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
A='../videos/12_gifi/assets/'; K=2
def ouvre(n):
    q=Image.open(A+n).convert('RGB'); return q.resize((q.width*K,q.height*K),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.5,80,2))
def masque(im,polys,flou):
    m=Image.new('L',im.size); d=ImageDraw.Draw(m)
    for p in polys: d.polygon([(x*1.28*K,y*1.28*K) for x,y in p],fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(flou))).astype(np.float32)[...,None]/255
im=ouvre('ph_gifi_face.jpg'); f=np.asarray(im).astype(np.float32)/255; H,W=f.shape[:2]
g=f.mean(-1,keepdims=True); b,r=f[...,2:],f[...,:1]
ciel=np.clip((b-r-.18)*5,0,1)*(np.linspace(0,1,H)[:,None,None]<.32)
ciel=np.asarray(Image.fromarray((ciel[...,0]*255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)[...,None]/255
nuit=(f*.45+g*.55)**1.25*np.array([.30,.38,.60])
yy=np.linspace(0,1,H)[:,None,None]
nuit=nuit*(1-ciel)+ciel*np.array([.02,.035,.09])*(1+yy*3)
ens=masque(im,[[(383,205),(478,205),(518,136),(545,136),(588,205),(665,195),(668,318),(640,325),(405,325),(383,300)]],6)
tour=masque(im,[[(322,135),(717,135),(742,545),(305,500)]],8)
nuit=nuit*(1-tour)+tour*((f*.75+g*.25)**1.2*np.array([.50,.36,.42]))
slo=masque(im,[[(378,324),(668,318),(668,362),(378,362)]],4); nuit=nuit*(1-slo*.82)
out=nuit*(1-ens)+ens*np.clip((f*.9+g*.1)**1.1*np.array([.86,.74,.70]),0,1)
Image.fromarray((out.clip(0,1)*255).astype('uint8')).save('sources/gifi_nuit.jpg',quality=93)
# Action : photo libre CC BY-SA 4.0 de « Fiver, der Hellseher » (Leipzig, 20 septembre 2025, Wikimedia Commons)
q=Image.open(A+'ph_action_leipzig.jpg').convert('RGB'); u=q.width/500
Z=lambda *v:tuple(round(x*u) for x in v)
b=q.crop(Z(190,283,350,284)).resize((round(168*u),round(29*u))); q.paste(b,Z(188,305))   # texte allemand de l'affiche effacé
q=q.resize((1500,round(q.height*1500/q.width)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,110,2))
c=np.asarray(q).astype(np.float32)/255; c=np.clip(c**.78*1.05,0,1); l=c.mean(-1,keepdims=True); c=np.clip(l+(c-l)*1.25,0,1)
Image.fromarray((c*255).astype('uint8')).save('sources/action_jour.jpg',quality=92)
