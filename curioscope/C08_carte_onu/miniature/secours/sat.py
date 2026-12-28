import numpy as np,sys
from PIL import Image,ImageEnhance
from scipy.ndimage import map_coordinates
Image.MAX_IMAGE_PIXELS=None
im=np.asarray(Image.open('bm.jpg').convert('RGB')).astype(float);H,W,_=im.shape;print(W,H)
# projection equivalente de Lambert, S px par radian
def lam(lon0,lat0,S,w,h,out,sat,br,con):
    x,y=np.meshgrid((np.arange(w)-w/2)/S,-(np.arange(h)-h/2)/S);r=np.hypot(x,y)+1e-9;c=2*np.arcsin(np.clip(r/2,0,1));p=np.radians(lat0)
    la=np.arcsin(np.cos(c)*np.sin(p)+y*np.sin(c)*np.cos(p)/r);lo=np.radians(lon0)+np.arctan2(x*np.sin(c),r*np.cos(p)*np.cos(c)-y*np.sin(p)*np.sin(c))
    X=((np.degrees(lo)+180)%360)/360*W-.5;Y=(90-np.degrees(la))/180*H-.5
    o=np.stack([map_coordinates(im[...,k],[Y,X],order=3,mode='nearest') for k in range(3)],-1)
    i=Image.fromarray(np.clip(o,0,255).astype('uint8'))
    for E,v in((ImageEnhance.Color,sat),(ImageEnhance.Brightness,br),(ImageEnhance.Contrast,con),(ImageEnhance.Sharpness,1.8)):i=E(i).enhance(v)
    i.save(out,quality=95)
c=eval(open('centres.json').read())
lam(*c['af'],1040,1500,1500,'af.jpg',1.3,1.32,1.08)
lam(*c['gl'],1600,1300,1300,'gl.jpg',.8,.93,1.1)
