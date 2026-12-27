import cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R=np.random.default_rng(7);W,H=1920,1080
ANT='/home/user/Poutche/miniatures/polices/Anton-Regular.ttf';PM='f/permanent-marker.ttf';RS='f/rock-salt.ttf'
def bruit(h,w,s):
    n=R.normal(0,1,(int(h/s)+2,int(w/s)+2)).astype(np.float32);n=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC);return n/(n.std()+1e-6)
def page(f,x,y,w):
    im=cv2.imread(f);h=round(w*9/16);im=im[y:y+h,x:x+w];im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)/255
    im=np.clip(im+(im-cv2.GaussianBlur(im,(0,0),2.5))*.6,0,1);return im
def texte(t,font,S,X,Y,rot=0,jit=0,esp=0,box=(H,W)):
    """masque d'un texte écrit lettre par lettre, avec petites irrégularités"""
    f=ImageFont.truetype(font,S);m=Image.new('L',(box[1],box[0]),0);tot=sum(f.getlength(c)+esp for c in t);x=X-tot/2
    for c in t:
        k=Image.new('L',(S*2,S*2),0);ImageDraw.Draw(k).text((S*.5,S*.2),c,font=f,fill=255);s=1+R.uniform(-jit,jit)*.012
        k=k.resize((int(S*2*s),int(S*2*s))).rotate(R.uniform(-jit,jit),resample=Image.BICUBIC);m.paste(255,(int(x-S*.5),int(Y-S*.9+R.uniform(-jit,jit)*S*.006)),k);x+=f.getlength(c)+esp
    m=m.rotate(rot,resample=Image.BICUBIC,center=(X,Y));return np.asarray(m).astype(np.float32)/255
def onde(m,a=3,s=40):
    h,w=m.shape;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);return cv2.remap(m,xx+bruit(h,w,s)*a,yy+bruit(h,w,s)*a,cv2.INTER_LINEAR)
def encre(im,m,col,op=.93):
    """encre de feutre : se multiplie avec le papier, bord plus chargé, passes visibles"""
    m=onde(m,2.2,30);m=np.clip(m+bruit(H,W,2)*.10*(m>.1)*(m<.95),0,1);d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)
    ch=.86+.14*np.exp(-d/5)+bruit(H,W,60)*.035+bruit(H,W,1.6)*.02;a=np.clip(m*ch*op,0,1)[...,None];c=np.array(col[::-1],np.float32)/255
    return im*(1-a)+im*c*a*1.0
def trait(pts,ep):
    m=np.zeros((H,W),np.float32);pts=np.array(pts,float);n=400;t=np.linspace(0,len(pts)-1,n);xs=np.interp(t,range(len(pts)),pts[:,0]);ys=np.interp(t,range(len(pts)),pts[:,1])
    xs=cv2.GaussianBlur(xs.reshape(1,-1),(0,0),12).ravel();ys=cv2.GaussianBlur(ys.reshape(1,-1),(0,0),12).ravel()
    for i in range(n):cv2.ellipse(m,(int(xs[i]),int(ys[i])),(int(ep*.5),int(ep*.62)),25,0,360,1,-1,cv2.LINE_AA)
    return m
def lumiere(im,k=.28):
    yy,xx=np.mgrid[0:H,0:W];g=1.06-k*(xx/W*.55+yy/H*.45)**1.6;return np.clip(im*g[...,None],0,1)
def etiquette(im,lignes,bg,fg,X,Y,w,h,rot,font=ANT,dechire=True):
    """papier collé : bord déchiré, fibre, pli, ombre"""
    P=70;k=np.zeros((h+2*P,w+2*P),np.float32);k[P:P+h,P:P+w]=1
    if dechire:
        e=np.zeros_like(k);xx=np.arange(w+2*P);yy=np.arange(h+2*P)
        ht=P+bruit(1,w+2*P,55)[0]*5+bruit(1,w+2*P,6)[0]*1.0;hb=P+h+bruit(1,w+2*P,48)[0]*6+bruit(1,w+2*P,6)[0]*1.0;gl=P+bruit(1,h+2*P,50)[0]*5+bruit(1,h+2*P,6)[0]*1.0;gr=P+w+bruit(1,h+2*P,50)[0]*5+bruit(1,h+2*P,6)[0]*1.0
        G=np.mgrid[0:h+2*P,0:w+2*P];k=((G[0]>ht[None])&(G[0]<hb[None])&(G[1]>gl[:,None])&(G[1]<gr[:,None])).astype(np.float32)
    k=cv2.GaussianBlur(k,(0,0),1);inn=cv2.erode(k,np.ones((9,9)));inn=np.clip(inn+bruit(*k.shape,5)*.18*((k-inn)>.0),0,1)*k
    c=np.array(bg[::-1],np.float32)/255;fib=np.array([.88,.94,.96],np.float32);pap=c*inn[...,None]+fib*(1-inn[...,None])
    pap=pap*(1+bruit(*k.shape,1.4)[...,None]*.022+bruit(*k.shape,90)[...,None]*.03)
    for (x0,s) in((.31,.10),(.72,-.07)):
        d=(np.mgrid[0:h+2*P,0:w+2*P][1]-(P+w*x0+np.linspace(-20,25,h+2*P)[:,None]));pap*=(1+s*np.exp(-np.abs(d)/7)*np.sign(d+.1))[...,None]
    y=P
    for (t,S,yc) in lignes:
        m=texte(t,font,S,P+w/2,P+yc,0,.0,0,k.shape);m=onde(m,.35,60)*np.clip(1.0-(bruit(*k.shape,2.2)>2.9)*.5,0,1);m=cv2.GaussianBlur(m,(0,0),.7)[...,None]
        pap=pap*(1-m)+pap*0+np.array(fg[::-1],np.float32)/255*m*(1+bruit(*k.shape,1.5)[...,None]*.03)+pap*0 if True else pap
    M=cv2.getRotationMatrix2D((k.shape[1]/2,k.shape[0]/2),rot,1);M[0,2]+=X-k.shape[1]/2;M[1,2]+=Y-k.shape[0]/2
    a=cv2.warpAffine(k,M,(W,H));p=cv2.warpAffine(np.clip(pap,0,1),M,(W,H),flags=cv2.INTER_CUBIC)
    sh=np.roll(cv2.GaussianBlur(a,(0,0),16),(16,12),(0,1))*.5+np.roll(cv2.GaussianBlur(a,(0,0),4),(4,3),(0,1))*.3
    im=im*(1-np.clip(sh,0,.8)[...,None]);a=a[...,None];return im*(1-a)+p*a
def fin(im,o):
    im=np.clip(im+bruit(H,W,1)[...,None]*.012,0,1);cv2.imwrite(o,cv2.resize((im*255).astype(np.uint8),(1280,720),interpolation=cv2.INTER_AREA),[1,95])
def efface(im,x0,y0,x1,y1):
    u=(im*255).astype(np.uint8);mk=np.zeros((H,W),np.uint8);z=im[y0:y1,x0:x1].mean(2);b=cv2.GaussianBlur(z,(0,0),25);mk[y0:y1,x0:x1]=((b-z)>.035)*255;mk=cv2.dilate(mk,np.ones((7,7)));return cv2.inpaint(u,mk,7,cv2.INPAINT_TELEA).astype(np.float32)/255
