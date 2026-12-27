# matières faites pour cette vidéo : ardoise essuyée et cahier à grands carreaux -> anim/ardoise.png, anim/cahier.png, assets/fond.png
import numpy as np
from PIL import Image,ImageFilter,ImageDraw
W,H=1920,1080;r=np.random.default_rng(19)
def bruit(w,h,ex,ey):
    a=r.random((max(2,h//ey),max(2,w//ex))).astype(np.float32);return np.asarray(Image.fromarray((a*255).astype(np.uint8)).resize((w,h),Image.BICUBIC),dtype=np.float32)/255-.5
# ardoise : pierre gris-bleu, veines, traces d'éponge et poussière de craie
g=np.zeros((H,W),np.float32);
for ex,ey,k in((480,300,10),(160,120,7),(40,30,4),(6,5,4),(2,2,5)):g+=bruit(W,H,ex,ey)*k
im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im)
for _ in range(46):   # coups d'éponge
    x,y=r.uniform(-200,W),r.uniform(0,H);L=r.uniform(300,900);a=r.uniform(-.35,.1);w=int(r.uniform(40,130))
    P=[(x+L*t,y+L*t*a+60*np.sin(t*3+x)) for t in np.linspace(0,1,24)];d.line(P,fill=int(r.uniform(6,20)),width=w,joint='curve')
for _ in range(26):   # gestes ronds du chiffon
    x,y,R=r.uniform(-100,W+100),r.uniform(-100,H+100),r.uniform(140,420);a=r.uniform(0,360);d.arc((x-R,y-R*.7,x+R,y+R*.7),a,a+r.uniform(60,170),fill=int(r.uniform(9,24)),width=int(r.uniform(18,70)))
sm=np.asarray(im.filter(ImageFilter.GaussianBlur(22)),dtype=np.float32)*(1+bruit(W,H,130,9)*.38)
fin=np.asarray(Image.fromarray(((r.random((H,W))>.9985)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)),dtype=np.float32)*.5
v=47+g+sm+fin
yy,xx=np.mgrid[0:H,0:W];vig=1-.22*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2
A=np.stack([v*.93,v*1.02,v*1.09],-1)*vig[...,None];Image.fromarray(np.clip(A,0,255).astype(np.uint8)).save('anim/ardoise.png');Image.fromarray(np.clip(A,0,255).astype(np.uint8)).save('assets/fond.png')
# cahier Seyès : carreau de 8 mm = 96 px, interlignes de 2 mm, marge rouge
c=Image.new('RGB',(W,H),(250,248,240));d=ImageDraw.Draw(c);K=96
for y in range(12,H,K//4):
    fort=(y-12)%K==0;d.line((0,y,W,y),fill=(176,168,214) if fort else (216,226,238),width=3 if fort else 2)
for X in range(204,W,K):d.line((X,0,X,H),fill=(192,185,222),width=2)
d.line((204,0,204,H),fill=(222,96,110),width=5)
n=np.asarray(c,dtype=np.float32)+(bruit(W,H,300,240)*10+bruit(W,H,3,3)*9)[...,None];n[...,2]-=3
Image.fromarray(np.clip(n,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)).save('anim/cahier.png')
