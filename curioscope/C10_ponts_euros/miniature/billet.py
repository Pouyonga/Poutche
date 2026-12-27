# Miniature C10 : vrai billet de 50 euros, fichier officiel SPECIMEN 72 dpi de la BCE (serie Europe).
# Regle BCE/2013/10, art. 2 : « specimen » en diagonale, jamais masque ni deforme. Usage : python3 billet.py sortie.jpg
import sys
from PIL import ImageEnhance,Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import numpy as np,cv2
import os,math
D=os.path.dirname(os.path.abspath(__file__))+'/'
P=D+'../../polices/Bricolage-800-etroit.ttf'
F=lambda s:ImageFont.truetype(P,s)
W,H=1280,720
def fond(c):
    a=np.ones((H,W,3))*np.array(c,float)
    n=np.random.default_rng(4).normal(0,1,(H,W));n=cv2.GaussianBlur(n,(0,0),1.2)*3
    a*=1+n[...,None]*.045
    for x in(320,640,960):a[:,x:x+50]*=1+.13*np.linspace(1,0,50)[None,:,None];a[:,x-40:x]*=1-.07*np.linspace(0,1,40)[None,:,None]
    a[360:400]*=1+.1*np.linspace(1,0,40)[:,None,None]
    return Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGBA')
def bord(im,b,col='#fff'):
    p=b+4;c=Image.new('RGBA',(im.width+2*p,im.height+2*p));c.paste(im,(p,p))
    m=c.getchannel('A').point(lambda v:255*(v>100))
    m=m.filter(ImageFilter.GaussianBlur(b*.55)).point(lambda v:max(0,min(255,(v-18)*12)))
    r=Image.new('RGBA',c.size,col);r.putalpha(m);r.alpha_composite(c);return r
def pose(S,im,x,y,r=0,om=1):
    q=Image.new('RGBA',(im.width+6,im.height+6),im.getpixel((im.width//2,2))[:3]+(0,));q.paste(im,(3,3));im=q
    if r:im=im.rotate(r,Image.BICUBIC,expand=True)
    a=Image.new('L',S.size);a.paste(im.getchannel('A'),(x+8,y+16));a=a.filter(ImageFilter.GaussianBlur(13)).point(lambda v:int(v*.55*om))
    o=Image.new('RGBA',S.size,'#061024');o.putalpha(a);S.alpha_composite(o)
    t=Image.new('RGBA',S.size);t.paste(im,(x,y));S.alpha_composite(t)
def texte(t,s,c,b=14):
    f=F(s);x0,y0,x1,y1=f.getbbox(t,stroke_width=b);i=Image.new('RGBA',(x1-x0,y1-y0))
    ImageDraw.Draw(i).text((-x0,-y0),t,font=f,fill=c,stroke_width=b,stroke_fill='#fff');return i
def etiq(ls,s,bg='#FFF9EA'):
    f=F(s);bb=[f.getbbox(t) for t,_ in ls];w=max(b[2]-b[0] for b in bb);h=int(s*.76)
    p=int(s*.17);i=Image.new('RGBA',(w+2*p,h*len(ls)+int(p*1.7)),bg);d=ImageDraw.Draw(i)
    for k,(t,c) in enumerate(ls):d.text((p-bb[k][0],p+k*h+int(s*.68)),t,font=f,fill=c,anchor='ls')
    return i
def fleche(pts,ep,col='#E0260F'):
  K=2;S=Image.new('RGBA',(W*K,H*K));p=[]
  (a,b,c)=pts
  for k in range(401):
    t=k/400;p.append(tuple(((1-t)**2*a[j]+2*t*(1-t)*b[j]+t*t*c[j])*K for j in(0,1)))
  an=math.atan2(p[-1][1]-p[-12][1],p[-1][0]-p[-12][0]);L=ep*2.3*K
  def tr(d,e,c_):
    q=p[:-40]
    r=(ep/2+e)*K
    for x,y in q:d.ellipse((x-r,y-r,x+r,y+r),fill=c_)
    X,Y=p[-1];g=e*K*1.9
    tip=(X+math.cos(an)*g,Y+math.sin(an)*g);bx,by=X-math.cos(an)*(L+e*K),Y-math.sin(an)*(L+e*K);w=L*.72+g
    d.polygon([tip,(bx-math.sin(an)*w,by+math.cos(an)*w),(bx+math.sin(an)*w,by-math.cos(an)*w)],fill=c_)
  d=ImageDraw.Draw(S);tr(d,9,'#fff');tr(d,0,col);return S.resize((W,H),Image.LANCZOS)

R=Image.open(D+'b50_actuel_specimen.tif').convert('RGB')
def bil(w):
  i=R.resize((w,int(R.height*w/R.width)),Image.LANCZOS)
  a=np.asarray(i,float)/255;hs=a.max(2)-a.min(2);l=a.mean(2);y,x=np.mgrid[:i.height,:i.width]
  m=((hs<.30)&(l<.80)&(y>i.height*.05)&(y<i.height*.52)&(x>w*.07)&(x<w*.70)).astype('float32')
  m[(((x-616)/170)**2+((y-300)/198)**2<1)&(x>500)]=0   # l'interieur de l'arche reste clair
  # le mot specimen (gris neutre) et son lisere restent intacts
  q=((hs<.075)&(l>.44)&(l<.62)).astype('uint8');q=cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((5,5),'uint8'))
  n,lab,st,_=cv2.connectedComponentsWithStats(q)
  mot=np.isin(lab,[k for k in range(1,n) if st[k,4]>500]).astype('uint8');mot=cv2.dilate(mot,np.ones((15,15),'uint8'))
  m*=np.clip((900-x)/130,0,1).astype('float32')   # pile droite adoucie
  m=cv2.GaussianBlur(m,(0,0),4);m=(m*(1-cv2.GaussianBlur(mot.astype('float32'),(0,0),1.5)))[...,None];m[mot>0]=0
  a=a*(1-m)+(a*np.array([.66,.60,.70]))*m   # pont renforce pour se lire en petit
  i=Image.fromarray((a.clip(0,1)*255).astype('uint8'))
  return ImageEnhance.Contrast(ImageEnhance.Color(i).enhance(1.25)).enhance(1.08).convert('RGBA')
S=fond((23,179,193));pose(S,bord(bil(1190),9),24,-8,0)
pose(S,fleche(((1150,84),(1000,84),(790,84)),38),0,0)
pose(S,etiq([("C'EST OÙ ?",'#0E1B3D')],180,'#FFD23F'),22,524,2)
S.convert('RGB').save(sys.argv[1],quality=94)
