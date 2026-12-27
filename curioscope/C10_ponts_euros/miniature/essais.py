# Essais de miniature C10 (images du dépôt seulement, rien de généré par IA)
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import numpy as np,cv2
D='/home/user/Poutche/curioscope/C10_ponts_euros/';O='/tmp/claude-0/s/722502799654/scratchpad/c10mini/'
P='/home/user/Poutche/curioscope/polices/Bricolage-800-etroit.ttf'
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
ri=Image.open(D+'miniature/ri.png').convert('RGBA');ri=ri.crop(ri.getbbox())
def pont(w):return bord(ri.resize((w,int(ri.height*w/ri.width)),Image.LANCZOS),9)
TV=[('TROP','#0E1B3D'),('VRAI','#D92A0F')]
# A : l'actuelle nettoyée (plus de double rouge, 50€ entier)
def A():
    S=fond((23,179,193));pose(S,texte('50€',430,'#FF8A1F'),30,22)
    pose(S,pont(1080),14,300,2);pose(S,etiq(TV,205),835,16,-3);return S
# B : un billet de papier stylisé (pas une reproduction : ni motif, ni étoile, ni carte), le vrai pont en sort
def B():
    S=fond((23,179,193));n=Image.new('RGBA',(1130,590),'#FF8A1F');d=ImageDraw.Draw(n)
    d.rectangle((22,22,1107,567),outline='#FFD9A0',width=8)
    pose(S,bord(n,10),20,16,2)
    pose(S,texte('50€',360,'#FFF9EA',0),95,82,2)
    pose(S,pont(1040),14,330,2);pose(S,etiq(TV,200),832,14,-3);return S
# C : le pont construit aux Pays-Bas, derrière le billet SPECIMEN qui l'a inspiré
def C():
    p=Image.open(D+'assets/w20.png').convert('RGB').crop((0,20,796,468)).resize((W,H),Image.LANCZOS)
    a=np.asarray(p,float);g=a.mean(2,keepdims=True);p=Image.fromarray(((g+(a-g)*1.45)*1.12).clip(0,255).astype('uint8'))
    S=p.convert('RGBA');b=Image.open(D+'assets/b20.jpg').convert('RGBA');b=b.resize((640,int(204*640/377)),Image.LANCZOS)
    pose(S,bord(b,8),300,345,3);pose(S,etiq([('IL EXISTE','#D92A0F')],200),20,14,2);return S
for n,f in(('A',A),('B',B),('C',C)):f().convert('RGB').save(O+f'essai_{n}.jpg',quality=93)
