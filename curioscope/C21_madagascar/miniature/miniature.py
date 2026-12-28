# Miniature finale : vraie photo « Baobab and rice field » (Zigomar, CC BY-SA 3.0), ciel densifié, mot posé derrière les branches.
import sys;sys.path.insert(0,'miniature')
from maquettes import *
import numpy as np
from scipy import ndimage as nd
def finale(x0,y0,x1,xm,ym,s,n,ec=.10):
    im=Image.open('photos/baobabs.jpg').convert('RGB');w,h=im.size;L=(x1-x0)*w
    im=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y0*h+L*9/16))).resize((2560,1440),Image.LANCZOS).filter(ImageFilter.MedianFilter(3))
    a=np.asarray(im).astype(float);H2,W2=a.shape[:2]
    ref=a[:,int(W2*.55):int(W2*.95)];sky=np.median(ref,1);hz=int(H2*.60)           # couleur du ciel, ligne par ligne
    sky=nd.gaussian_filter1d(sky[:hz],25,axis=0);sky=np.vstack([sky,np.repeat(sky[-1:],H2-hz,0)])[:,None,:]
    L_=nd.gaussian_filter(a,(.8,.8,0));d=np.abs(L_-sky).max(2);chaud=L_[...,0]-L_[...,2];bleu=np.clip((-chaud-6)/26,0,1);clair=(L_.mean(2)>sky.mean(2)-30);d=d*(1-bleu*clair);av=np.clip((d-20)/42,0,1)   # opacité continue de ce qui est devant
    # intérieur du tronc plein ; terre pleine sous l'horizon
    plein=nd.binary_opening(nd.binary_closing(av>.5,iterations=8),iterations=8);sous=np.arange(H2)[:,None]>H2*.225;av=np.maximum(av,nd.gaussian_filter((nd.binary_erosion(plein,iterations=5)&sous).astype(float),2))
    terre=nd.binary_opening(av>.6,np.ones((3,41)));bas=np.arange(H2)[:,None]>H2*.80;av=np.where(bas,1,av)
    y=np.linspace(0,1,H2)[:,None,None];new=np.array((34,98,168))*(1-y)+np.array((112,180,220))*y
    A=av[...,None];out=a+(1-A)*(new-sky)
    # tronc réchauffé, verts plus lumineux
    X=np.arange(W2)[None,:]/W2;arbre=(A[...,0]*((X>.0)&(X<.42))*(np.arange(H2)[:,None]<H2*.90))
    R=nd.gaussian_filter((plein&(X<.42)&(X>.02)).astype(float),6)*(np.arange(H2)[:,None]<H2*.93)
    out=out*(1+R[...,None]*(np.array((1.20,1.10,1.0))-1))
    G=np.clip((a[...,1]-np.maximum(a[...,0],a[...,2]))/40,0,1)[...,None];out=out*(1+G*(np.array((1.05,1.22,.95))-1))
    f=ImageFont.truetype(F,s);T=Image.new('L',(W2,H2),0);D=ImageDraw.Draw(T);b=f.getbbox('ASIE');px=xm*2-b[0];py=ym*2-b[1]
    D.text((px,py),'ASIE',font=f,fill=255);D.text((px+D.textlength('ASIE',f)+s*ec,py),'?',font=f,fill=255)
    print('mot de',xm,'à',(px+D.textlength('ASIE?',f)+s*ec)/2)
    av2=nd.gaussian_filter(nd.grey_erosion(av,size=(4,4)),.8)*(~bas)+bas*av
    out2=a+(1-av2[...,None])*(new-sky);out=np.where((R[...,None]>.02)|bas[...,None],out,out2*.65+out*.35)
    t=np.asarray(T).astype(float)[...,None]/255*(1-A);out=out*(1-t)+255*t
    im=Image.fromarray(np.clip(out,0,255).astype('uint8'));im=ImageEnhance.Contrast(im).enhance(1.05);fin(im,n)
if __name__=='__main__':
    finale(.185,.062,.905,402,60,870,'C21_madagascar')
