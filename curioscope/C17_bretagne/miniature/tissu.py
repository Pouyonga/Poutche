# drapeaux en tissu : dessin plat -> plis (déformation), lumière calculée sur le relief, trame de toile. python3 miniature/tissu.py
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates,gaussian_filter
rng=np.random.default_rng(7)
def uk(w,h,v,hz):
    im=Image.new('RGB',(w,h),(16,44,128));d=ImageDraw.Draw(im);cx,cy=w*.5,h*hz
    R=(204,20,44);B=(246,244,238)
    for a,b in[((0,0),(w,h)),((w,0),(0,h))]:d.line([a,(cx,cy),b],fill=B,width=int(v*1.35),joint='curve')
    for a,b in[((0,0),(w,h)),((w,0),(0,h))]:d.line([a,(cx,cy),b],fill=R,width=int(v*.5),joint='curve')
    d.rectangle([cx-v*.92,0,cx+v*.92,h],fill=B);d.rectangle([0,cy-v*.92,w,cy+v*.92],fill=B)
    d.rectangle([cx-v*.55,0,cx+v*.55,h],fill=R);d.rectangle([0,cy-v*.55,w,cy+v*.55],fill=R);return im
def herm(d,X,Y,s):
    P=lambda L:[(X+a*s,Y+b*s) for a,b in L]
    d.polygon(P([(0,-14),(3,2),(8,16),(17,30),(6,26),(0,36),(-6,26),(-17,30),(-8,16),(-3,2)]),fill=(20,20,24))
    for a,b in((0,-25),(-11,-14),(11,-14)):d.ellipse([X+(a-6)*s,Y+(b-6)*s,X+(a+6)*s,Y+(b+6)*s],fill=(20,20,24))
def bzh(w,h):
    im=Image.new('RGB',(w,h),(246,244,238));d=ImageDraw.Draw(im)
    for i in range(0,9,2):d.rectangle([0,i*h/9,w,(i+1)*h/9],fill=(22,22,27))
    d.rectangle([0,0,w*.4,h*5/9],fill=(246,244,238))
    for r,n in enumerate((4,3,4)):
        for i in range(n):herm(d,w*.4*(i+.5+(.5 if n==3 else 0))/4,h*5/9*(r+.5)/3-4,w/760)
    return im
def etoffe(im,sortie,ang,pas,amp):
    a=np.asarray(im,float)/255;h,w,_=a.shape;Y,X=np.mgrid[0:h,0:w].astype(float);u=X*np.cos(ang)+Y*np.sin(ang);v=-X*np.sin(ang)+Y*np.cos(ang)
    br=gaussian_filter(rng.normal(size=(h,w)),70);br/=abs(br).max();b2=gaussian_filter(rng.normal(size=(h,w)),22);b2/=abs(b2).max()
    ph=u/pas*2*np.pi+br*3.4+np.sin(v/260)*.8;z=np.sin(ph)+.45*np.sin(2.1*ph+1.3+br*2);z=np.sign(z)*np.abs(z)**1.25*amp+b2*amp*.55
    gy,gx=np.gradient(z);c=np.stack([map_coordinates(a[...,k],[Y+gy*20,X+gx*20],order=1,mode='nearest') for k in range(3)],-1)
    nz=1/np.sqrt(1+gx**2+gy**2);L=np.array([-.55,-.55,.63]);L/=np.linalg.norm(L);lum=np.clip(-gx*nz*L[0]-gy*nz*L[1]+nz*L[2],0,1)/L[2]
    tr=.5+.25*np.sin(X*2*np.pi/3.2)*np.cos(Y*np.pi/3.2)+.25*np.sin(Y*2*np.pi/3.2)*np.cos(X*np.pi/3.2);tr=.9+.16*tr+rng.normal(size=(h,w))*.018
    o=c*(.34+.7*lum[...,None])*tr[...,None]+np.clip(lum-1.12,0,1)[...,None]*.35
    Image.fromarray((np.clip(o,0,1)*255).astype('uint8')).save(sortie,quality=95)
etoffe(uk(760,1240,112,.6),'miniature/t_uk.jpg',.35,250,9)
etoffe(bzh(1000,700),'miniature/t_bzh.jpg',.2,230,10)
# papier à dessin turquoise, grain rond et quelques fibres (pas de stries)
n=gaussian_filter(rng.normal(size=(720,1280)),1.1);n/=n.std();m=gaussian_filter(rng.normal(size=(720,1280)),3.2);m/=m.std();big=gaussian_filter(rng.normal(size=(720,1280)),120);big/=abs(big).max()
Z=n*.6+m;gy,gx=np.gradient(Z);l=1+(-gx-gy)*.075+big*.05
Y,X=np.mgrid[0:720,0:1280];r=np.clip(np.hypot((X-600)/900,(Y-300)/560),0,1)[...,None]**1.6
base_=np.array([58,199,192])*(1-r)+np.array([14,122,130])*r
Image.fromarray(np.clip(base_*l[...,None],0,255).astype('uint8')).save('miniature/t_papier.jpg',quality=95)
g=np.clip(236*(1+(-gx-gy)*.055),0,255);Image.fromarray(np.dstack([g]*3).astype('uint8')).resize((1920,1080)).save('miniature/t_grain.jpg',quality=95)
