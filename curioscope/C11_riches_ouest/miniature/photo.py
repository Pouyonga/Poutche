# miniature C11 en vraie photo : maison double de Bedford (No Swan So Fine, CC BY 4.0), déchirée en deux
# usage : python3 photo.py maison_bedford.jpg ../../polices/Bricolage-800-etroit.ttf sortie.jpg (police de CurioScope, jamais Anton)
import sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
SRC,FONT,OUT=sys.argv[1:4];W,H=1920,1080;rng=np.random.default_rng(5)
im=cv2.imread(SRC);im=im[215:215+1013,60:60+1801];im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4)
im=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),3),-.35,0).astype(np.float32)/255
u=(im*255).astype(np.uint8)
mk=np.zeros((H,W),np.uint8)
for X,Y in((315,877),(1623,881)):mk[Y-14:Y+14,X-16:X+16]=255   # numéros de rue effacés
u=cv2.inpaint(u,mk,5,cv2.INPAINT_TELEA);im=u.astype(np.float32)/255
h_,w_=u.shape[:2];gc=np.full((h_,w_),cv2.GC_PR_FGD,np.uint8);gc[:70]=cv2.GC_BGD;gc[620:]=cv2.GC_FGD;gc[330:,330:1600]=cv2.GC_FGD
pt=cv2.resize(u,(960,540));mg=cv2.resize(gc,(960,540),interpolation=cv2.INTER_NEAREST);cv2.grabCut(pt,mg,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
sky=((mg==0)|(mg==2)).astype(np.uint8);n,lab=cv2.connectedComponents(sky);sky=np.isin(lab,[v for v in np.unique(lab[:4]) if v]).astype(np.float32);sky=cv2.resize(sky,(W,H),interpolation=cv2.INTER_LINEAR);z=np.zeros((H,W),np.float32);cv2.fillPoly(z,[np.array([[0,380],[128,380],[128,440],[108,480],[92,680],[0,690]])],1);sky=np.maximum(sky,z*(cv2.erode(u.min(2),np.ones((3,3)))>158));sky=cv2.GaussianBlur(sky,(0,0),1.6)[...,None]
# côté clair : lumière chaude, ciel plus bleu ; côté sombre : même photo, éteinte
cl=np.clip(np.power(im,.78)*np.array([.80,1.0,1.12]),0,1);cl=np.clip((cl-.5)*1.12+.56,0,1)
t=np.linspace(0,1,H)[:,None,None]*2;ciel=np.clip(np.array([.93,.62,.16])*(1-t)+np.array([.98,.86,.55])*t+(im-cv2.GaussianBlur(im,(0,0),90))*.9,0,1);cl=cl*(1-sky)+ciel*sky
g=im.mean(2,keepdims=True);so=np.clip((g*.75+im*.25)*np.array([.62,.46,.42]),0,1);so=so*(1-sky)+so*.55*sky
P=lambda a:Image.fromarray((a[...,::-1]*255).astype(np.uint8))
bord=[(W/2-20+30*np.sin(y/95)+rng.uniform(-9,9),y) for y in range(-20,H+21,9)]
def cote(g,dx):
    m=Image.new('L',(W,H),0);p=[(a+dx,b) for a,b in bord];q=[(-50,H+50),(-50,-50)] if g else [(W+50,H+50),(W+50,-50)];ImageDraw.Draw(m).polygon(p+q,fill=255);return m
o=Image.new('RGB',(W,H),(214,30,22))
for g,a in((1,cl),(0,so)):
    s=cote(g,-22 if g else 22);om=Image.new('L',(W,H),0);om.paste(s.filter(ImageFilter.GaussianBlur(16)));o=Image.composite(Image.new('RGB',(W,H),(60,5,5)),o,om.point(lambda v:int(v*.8)))
    o.paste(Image.new('RGB',(W,H),(250,248,242)),(0,0),s);o.paste(P(a),(0,0),cote(g,-36 if g else 36))
def et(t,X,Y,S,r,bg,c,px=.16,py=.10,plaque=False):
    global o
    f=ImageFont.truetype(FONT,S)
    try:f.set_variation_by_axes([800])
    except Exception:pass
    b=f.getbbox(t);w,h=b[2]-b[0],b[3]-b[1];A,B=int(w+2*px*S),int(h+2*(py+.05)*S);k=Image.new('RGBA',(A+80,B+80),(0,0,0,0));d=ImageDraw.Draw(k);d.rectangle([40,40,40+A,40+B],fill=bg)
    if plaque:d.rectangle([40,40,40+A,40+B],fill=(22,92,62));d.rectangle([51,51,29+A,29+B],fill=(255,255,255));d.rectangle([56,56,24+A,24+B],fill=bg)   # plaque de rue émaillée
    d.text((40+px*S-b[0],40+(B-h)/2-b[1]),t,font=f,fill=c)
    gr=rng.normal(0,5,(B+80,A+80,1));z=np.array(k).astype(float);z[...,:3]=np.clip(z[...,:3]+gr,0,255);k=Image.fromarray(z.astype(np.uint8)).rotate(r,expand=True,resample=Image.BICUBIC)
    x0,y0=int(X-k.width/2),int(Y-k.height/2);sh=Image.new('L',(W,H),0);sh.paste(k.split()[3],(x0+10,y0+20));sh=sh.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*.65));o=Image.composite(Image.new('RGB',(W,H),(0,0,0)),o,sh);o.paste(k,(x0,y0),k)

et('€€€',455,330,400,4,(255,249,234),(14,27,61));et('€',1480,330,410,-4,(255,249,234),(14,27,61));et('MÊME VILLE',800,925,240,-2,(255,210,63),(14,27,61))
o.resize((1280,720),Image.LANCZOS).save(OUT,quality=94)
