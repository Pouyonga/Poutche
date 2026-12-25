# visage (Mixkit 46379) : fond vert d'eau retiré, moitié gauche éclairée « nuit », moitié droite « plein soleil »
import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
S='/tmp/claude-0/s/197924899783/scratchpad/an/'
i=Image.open(S+'g_c.jpg').convert('RGB');a=np.asarray(i).astype(float)/255
r,g,b=a[...,0],a[...,1],a[...,2]
key=np.minimum(g,b)-r                      # fond : vert d'eau, donc rouge faible
m=1-np.clip((key-.03)/.09,0,1)
l,n=nd.label(m>.5);s=nd.sum(m>.5,l,range(1,n+1));m=m*nd.binary_dilation(l==1+int(np.argmax(s)),iterations=2)
f=nd.binary_fill_holes(m>.5);
m=np.asarray(Image.fromarray((np.clip(m,0,1)*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.3)))/255.
a[...,1]=np.minimum(g,np.maximum(r,b)*.97+.01);sp=np.clip(b-r,0,1);a[...,2]=b-sp*(a.mean(2)<.75)*.8*(m<.98)
im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).filter(ImageFilter.UnsharpMask(3,90,2));a=np.asarray(im)/255.
H,W=m.shape;cx=int(W*.4925)
L=a.mean(2,keepdims=True)
nuit=np.clip((L*.75+a*.25)**1.15*np.array([.4,.62,1.05])*1.0,0,1)
jour=np.clip((a**.88)*np.array([1.2,1.06,.84])*1.08,0,1)
x=np.clip((np.arange(W)-cx)/8+.5,0,1)[None,:,None];o=nuit*(1-x)+jour*x
Image.fromarray(np.dstack([(o*255).astype('uint8'),(m*255).astype('uint8')])).save(S+'face5.png');print(W,H,cx)
