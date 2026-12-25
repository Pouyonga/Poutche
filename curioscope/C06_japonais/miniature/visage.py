# sujet détouré (Mixkit 41350, image à 6,6 s) : objets du décor et reflets verts retirés, couleurs réveillées
import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
S='/tmp/claude-0/s/197924899783/scratchpad/c6/'
i=Image.open(S+'cut_6.6.png');a=np.asarray(i).astype(float)/255;m=a[...,3].copy();a=a[...,:3].copy()
Y,X=np.mgrid[:m.shape[0],:m.shape[1]]
m[(X>560)&(X<700)&(Y>455)&(Y<625-(X-560)*.25)]=0          # entonnoir
o=nd.binary_opening(m>.5,iterations=9);m[(X>1300)&(Y>330)&(Y<600)&~nd.binary_dilation(o,iterations=5)]=0                              # antenne
m=np.clip((m-.25)/.6,0,1)
l,n=nd.label(m>.3);s=nd.sum(m>.3,l,range(1,n+1));m*=nd.binary_dilation(l==1+int(np.argmax(s)),iterations=3)|((X<720)&(Y>300)&(Y<470)&(m>.3))
r,g,b=a[...,0],a[...,1],a[...,2]
bord=nd.binary_dilation(m<.9,iterations=14);a[...,1]=np.where(bord,np.minimum(g,np.maximum(r,b)),g)
m=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)))/255.
L=a.mean(2,keepdims=True);a=np.clip((L+(a-L)*1.32),0,1)**.80;a=np.clip((a-.5)*1.12+.53,0,1)*np.array([1.03,1,.97])
im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).filter(ImageFilter.UnsharpMask(3,90,2))
im.putalpha(Image.fromarray((m*255).astype('uint8')));im.save(S+'sujet.png')
