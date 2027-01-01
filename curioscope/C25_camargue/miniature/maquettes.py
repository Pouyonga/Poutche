# maquettes de miniature : python3 miniature/maquettes.py sortie
import sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
O=sys.argv[1];F=lambda s:ImageFont.truetype('../polices/Bricolage-800-etroit.ttf',s);W,H=1280,720
def ph(n,x0,y0,x1,w,h,sat=1.25,br=1.05,con=1.1,net=80):
    im=Image.open(f'photos/{n}.jpg').convert('RGB');L=(x1-x0)*im.width;im=im.crop((int(x0*im.width),int(y0*im.height),int(x1*im.width),int(min(im.height,y0*im.height+L*h/w)))).resize((w,h),Image.LANCZOS)
    for E,v in((ImageEnhance.Color,sat),(ImageEnhance.Brightness,br),(ImageEnhance.Contrast,con)):im=E(im).enhance(v)
    return im.filter(ImageFilter.UnsharpMask(2,net,2))
def et(im,t,x,y,w,bg,fg,a=2.5):
    s=int(100*w/F(100).getlength(t));f=F(s);L=f.getlength(t)+s*.4;h=s*1.12;k=Image.new('RGBA',(int(L)+80,int(h)+80),(0,0,0,0));o=Image.new('RGBA',k.size,(0,0,0,0))
    ImageDraw.Draw(o).rectangle((44,52,40+L+4,40+h+12),fill=(0,0,0,150));k.alpha_composite(o.filter(ImageFilter.GaussianBlur(12)));d=ImageDraw.Draw(k);d.rectangle((40,40,40+L,40+h),fill=bg);d.text((40+L/2,40+h*.53),t,font=f,fill=fg,anchor='mm')
    k=k.rotate(a,resample=Image.BICUBIC,expand=True);im.paste(k,(int(x-k.width/2),int(y-k.height/2)),k)
R=(226,69,47);N=(30,26,34);BL=(255,255,255);J=(255,214,64)
def moust(w,teinte=((28,12,6),(255,205,140)),flip=False):
    g=cv2.imread('photos/moustique.jpg',0)[150:2900];m=(cv2.GaussianBlur(g,(0,0),3)>15).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))
    n,l,st,_=cv2.connectedComponentsWithStats(m);m=(l==1+st[1:,4].argmax()).astype(np.uint8)
    v=(g/255.)**.62;a,b=np.array(teinte[0]),np.array(teinte[1]);c=(a+(b-a)*v[...,None]).astype(np.uint8);im=Image.fromarray(np.dstack([c,cv2.GaussianBlur(cv2.erode(m,np.ones((5,5)))*255,(0,0),2)]))
    im=im.resize((w,int(w*im.height/im.width)),Image.LANCZOS);return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
def pose(im,k,x,y):
    o=Image.new('RGBA',k.size,(0,0,0,0));o.putalpha(k.split()[3].filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.55)));im.paste(o,(x+14,y+22),o);im.paste(k,(x,y),k)
VIL=lambda w=636:ph('gm_ciel',.665,.43,.915,w,720,1.6,1.1,1.35)
FLA=lambda w=636,x0=.17,x1=.81:ph('flamant',x0,.0,x1,w,720,1.3,1.08,1.1)
DK=((14,10,12),(235,190,140))
def deux(t,u,ba=(40,150,90)):
    im=Image.new('RGB',(W,H),'white');im.paste(VIL(),(0,0));im.paste(FLA(),(644,0));et(im,t,205,590,290,ba,BL);et(im,u,870,590,290,R,BL,-2.5);return im
def a():return deux('OUI','NON')
def b():return deux('VILLE','VIDE',J and (51,70,95))
def c():
    im=ph('marais',0,.02,1,W,H,1.5,1.15,1.15).filter(ImageFilter.GaussianBlur(2));pose(im,moust(1200,DK),60,-30);et(im,'ON L’A GARDÉ',330,600,520,R,BL);return im
def d():   # le flamant barre la route devant la ville
    im=ph('gm_ciel',.3,.30,1,W,H,1.5,1.1,1.25).filter(ImageFilter.GaussianBlur(1));return im
def e():
    im=ph('flamant',0,.0,1,W,H,1.3,1.06,1.1);et(im,'VILLE',190,120,300,(51,70,95),BL);et(im,'INTERDITE',290,300,480,R,BL,2.5);return im
def flam(x1=.82,y=.0):return ph('flamant',0,y,x1,W,H,1.14,1.1,1.06)
def f():im=ph('flamant',0,0,.80,W,H,1.15,1.18,1.05,25);et(im,'PAS',160,108,212,R,BL,3);et(im,'ICI !',155,286,196,BL,N,3);return im
def g():im=flam();et(im,'VILLE',185,130,255,BL,N,3);et(im,'REFUSÉE',200,300,300,R,BL,3);return im
def h():im=flam(.86);et(im,'PAS DE VILLE',255,590,390,BL,N,3);et(im,'ICI !',180,120,250,R,BL,3);return im
L=[]
for n in 'fgh':
    im=globals()[n]();im.save(f'{O}/mi_{n}.jpg',quality=92);L.append(im)
S=Image.new('RGB',(1300,1290),'#181818')
for i,im in enumerate(L):S.paste(im.resize((640,360)),(5+650*(i%2),5+370*(i//2)))
for i,im in enumerate(L):S.paste(im.resize((168,94),Image.LANCZOS),(5+i*190,1130))
S.save(O+'/mi.jpg')
