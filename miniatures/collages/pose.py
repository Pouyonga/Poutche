import sys,os;from PIL import Image,ImageFilter,ImageEnhance,ImageDraw
W,H=1280,720;E=ImageEnhance
def fond(f,w,x,y,flou=0,lum=1,sat=1,rot=0):
    i=Image.open(f).convert('RGB')
    if rot:i=i.rotate(rot,expand=True)
    i=i.resize((w,i.height*w//i.width),3).crop((x,y,x+W,y+H))
    if flou:i=i.filter(ImageFilter.GaussianBlur(flou))
    return E.Color(E.Brightness(i).enhance(lum)).enhance(sat)
def ombre(b,p,x,y,dx,dy,fl,op):
    a=Image.new('L',b.size);a.paste(p.split()[3],(x+dx,y+dy));a=a.filter(ImageFilter.GaussianBlur(fl)).point(lambda v:int(v*op));b.paste((0,0,0),(0,0),a)
def vig(b,op=.55,cx=.6,cy=.45):
    m=Image.radial_gradient('L').resize((int(W*1.7),int(H*1.9)));x=int(m.width/2-cx*W);y=int(m.height/2-cy*H);m=m.crop((x,y,x+W,y+H)).point(lambda v:int(max(0,v-60)*op));b.paste((0,0,0),(0,0),m)
def obj(f,w,lum=1.1,con=1.1,sat=1.2,rot=0):
    p=Image.open(f).convert('RGBA');p=p.crop(p.split()[3].getbbox());a=p.split()[3];c=E.Color(E.Contrast(E.Brightness(p.convert('RGB')).enhance(lum)).enhance(con)).enhance(sat);c.putalpha(a)
    if rot:c=c.rotate(rot,expand=True,resample=3)
    return c.resize((w,c.height*w//c.width),3)
# écoles
b=fond('re/b100.jpg',1500,60,200,2.5,1.0,1.2);vig(b,.45)
p=Image.open('re/mains.png').convert('RGBA');a=p.split()[3];c=E.Color(E.Contrast(E.Brightness(p.convert('RGB')).enhance(1.25)).enhance(1.05)).enhance(1.2);c.putalpha(a);p=c.transpose(0)
k=.82;p=p.resize((int(p.width*k),int(p.height*k)),3);
import numpy as np
n=np.asarray(p).astype(float);w=p.width;U=520;d=W-w;V=U-d;t=np.arange(W)/U;r=2-U/V;src=np.where(np.arange(W)>=U,np.arange(W)-d,V*(r*t+(1-r)*t*t)).clip(0,w-1.001);j=src.astype(int);f=(src-j)[None,:,None]
q=Image.fromarray((n[:,j]*(1-f)+n[:,j+1]*f).astype('uint8'),'RGBA');p=q
x,y=0,-8;ombre(b,p,x,y,16,24,22,.8);b.paste(p,(x,y),p);b.save('re/e1.png')
# imprimante
b=fond('re/b500.jpg',1500,140,60,1.5,.95,1.15);vig(b,.6,.65)
p=obj('re/hp2.png',610,1.06,1.04,1.1);x,y=610,42
ombre(b,p,x,y,-10,34,26,.8);ombre(b,p,x,y,4,14,8,.6);b.paste(p,(x,y),p);b.save('re/i1.png')
