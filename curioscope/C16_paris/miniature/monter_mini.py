# miniature C16 : python3 miniature/monter_mini.py <dossier des originaux> <sortie>
import cv2,numpy as np,sys,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S,OUT=sys.argv[1]+'/',sys.argv[2];W,H=1280,720;F='../polices/Bricolage-800-etroit.ttf'
C=lambda p:Image.open(p).convert('RGBA')
def persp(im,w,h,pince=.12):      # plan posé à plat, vu de biais
    a=np.array(im);H0,W0=a.shape[:2];M=cv2.getPerspectiveTransform(np.float32([[0,0],[W0,0],[W0,H0],[0,H0]]),np.float32([[w*pince,0],[w*(1-pince),0],[w,h],[0,h]]))
    pre=a.astype(np.float32);al=pre[...,3:]/255;pre[...,:3]*=al;o=cv2.warpPerspective(cv2.GaussianBlur(pre,(0,0),W0/w*.45),M,(w,h),flags=cv2.INTER_AREA);A=np.maximum(o[...,3:],1)/255;o[...,:3]=np.clip(o[...,:3]/A,0,255);return Image.fromarray(o.astype(np.uint8))
def ombre(base,im,xy,d=(0,10),fl=12,op=.5):
    m=Image.new('L',base.size,0);m.paste(im.getchannel('A'),(xy[0]+d[0],xy[1]+d[1]));m=m.filter(ImageFilter.GaussianBlur(fl)).point(lambda v:int(v*op));base.paste((30,14,8),(0,0),m)
def socle(base,im,xy,ep=16,c=(214,150,92)):       # tranche épaisse sous le plan
    al=np.array(im.getchannel('A'));al[:int(al.shape[0]*.3)]=0;al=Image.fromarray(al)
    for i in range(ep,0,-1):
        k=.62+.3*(1-i/ep);base.paste(tuple(int(v*k) for v in c),(xy[0],xy[1]+i),al)
    base.alpha_composite(im,xy)
def etiquette(base,t,cx,cy,taille,r=-4,bg=(255,224,74),fg=(35,20,40)):
    f=ImageFont.truetype(F,taille);b=f.getbbox(t);w,h=b[2]-b[0],b[3]-b[1];px,py=int(taille*.2),int(taille*.16);s=2
    f=ImageFont.truetype(F,taille*s);im=Image.new('RGBA',((w+2*px)*s,(h+2*py)*s),(0,0,0,0));d=ImageDraw.Draw(im)
    rng=np.random.default_rng(4);X,Y=im.size;j=lambda n:rng.integers(-3*s,3*s,n)
    n=26;xs=np.linspace(0,X,n);pts=[(x,5*s+q) for x,q in zip(xs,j(n))]+[(x,Y-5*s+q) for x,q in zip(xs[::-1],j(n))];d.polygon(pts,fill=bg)
    d.text((px*s-b[0]*s,py*s-b[1]*s),t,font=f,fill=fg);im=im.rotate(r,expand=True,resample=Image.BICUBIC);im=im.resize((im.width//s,im.height//s),Image.LANCZOS)
    xy=(int(cx-im.width/2),int(cy-im.height/2));ombre(base,im,xy,(4,9),9,.45);base.alpha_composite(im,xy)
def fin(b,n):
    z=np.array(b.convert('RGB')).astype(float)+cv2.GaussianBlur(np.random.default_rng(1).normal(0,7,(H,W)),(0,0),.7)[...,None];Image.fromarray(np.clip(z,0,255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(1.4,60,2)).save(OUT+n+'.jpg',quality=95)
plan,tour=C('miniature/plan.png'),C('miniature/tour.png')
_a=np.array(tour).astype(float);_a[...,:3]=np.clip((_a[...,:3]-120)*1.2+88,0,255);k=cv2.erode(cv2.morphologyEx(_a[...,3],cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)),np.ones((3,3),np.uint8));v=np.maximum(_a[...,3],k*.62)[...,None];f=_a[...,3:]/255;_a[...,:3]=_a[...,:3]*f+np.array([46,30,26])*(1-f);_a[...,3]=v[...,0];tour=Image.fromarray(_a.astype(np.uint8))
_p=np.array(plan);_se=np.int32([(1240,1020),(1195,960),(1135,890),(1075,820),(1005,745),(950,692),(895,660),(825,630),(765,596),(695,556),(625,516),(565,497),(495,492),(415,494),(365,526),(315,586),(245,666),(190,746),(140,836),(120,870)])
_l=np.zeros(_p.shape[:2],np.uint8);_r=np.random.default_rng(6)      # Seine encrée : largeur et bords irréguliers
_u=np.concatenate([np.linspace(_se[i],_se[i+1],24,endpoint=False) for i in range(len(_se)-1)]).astype(float);_u=cv2.GaussianBlur(_u.astype(np.float32),(1,0),1,sigmaY=14,borderType=cv2.BORDER_REPLICATE)
_w=13.5+2.6*np.sin(np.linspace(0,17,len(_u)))+cv2.GaussianBlur(_r.normal(0,5,(len(_u),1)).astype(np.float32),(1,0),1,sigmaY=3)[:,0]
for (x_,y_),w_ in zip(_u,_w):cv2.circle(_l,(int(x_*16),int(y_*16)),int(max(7,w_)*16),255,-1,cv2.LINE_AA,4)
_l=np.array(cv2.GaussianBlur(_l,(0,0),1.3)/255.*.9)[...,None]
_h=cv2.cvtColor(_p[...,:3],cv2.COLOR_RGB2HSV).astype(float);_h[...,1]*=1.22;_q=cv2.cvtColor(np.clip(_h,0,255).astype(np.uint8),cv2.COLOR_HSV2RGB).astype(float);_q=np.clip((_q-150)*1.12+146,0,255)
_p[...,:3]=(_q*(1-_l)+np.clip(np.array([34,108,190])+(_q.mean(2,keepdims=True)-cv2.GaussianBlur(_q.mean(2),(0,0),6)[...,None])*.35,0,255)*_l).astype(np.uint8);plan=Image.fromarray(_p)
def ville(base,cx,cy,w,ht,ep=16,h=None,py=.55):    # plan + tour ; (cx,cy) = pied de la tour
    h=h or int(w*.47);p=persp(plan,w,h);_n=np.array(p);_t=int(np.where(_n[...,3].max(1)>0)[0][0]);_n[:_t+4,:,3]=0;p=Image.fromarray(_n);xy=(int(cx-w*.36),int(cy-h*py));ombre(base,p,xy,(8,ep+14),16,.6);socle(base,p,xy,ep)
    t=tour.resize((int(tour.width*ht/tour.height),ht),Image.LANCZOS)
    # ombre portée, couchée vers nous et à droite, seulement sur le plan ; puis contact sombre sous chaque pied
    oh=int(ht*.30);o=np.array(t.getchannel('A').resize((t.width,oh)).transpose(Image.FLIP_TOP_BOTTOM));dx=int(ht*.30);M=np.float32([[1,dx/oh,0],[0,1,0]]);o=cv2.GaussianBlur(cv2.warpAffine(o,M,(t.width+dx+20,oh)),(0,0),2.2)
    m=np.zeros((H,W),np.uint8);X,Y=int(cx-t.width/2),int(cy-7);hh=min(H-Y,oh);m[Y:Y+hh,X:X+o.shape[1]]=o[:hh];pl=np.zeros((H,W),np.uint8);a_=np.array(p.getchannel('A'));yy=min(h,H-xy[1]);pl[xy[1]:xy[1]+yy,xy[0]:xy[0]+w]=a_[:yy];base.paste((48,22,20),(0,0),Image.fromarray((m*.52*(pl/255.)).astype(np.uint8)))
    q=Image.new('L',base.size,0);d=ImageDraw.Draw(q)
    for f0,f1 in((-.5,-.34),(.34,.5)):d.ellipse([cx+f0*t.width,cy-5,cx+f1*t.width,cy+2],fill=165)
    base.paste((26,12,10),(0,0),q.filter(ImageFilter.GaussianBlur(1.8)))
    base.alpha_composite(t,(int(cx-t.width/2),int(cy-ht)))
def paume():
    im=cv2.imread(S+'fl_main.jpg');m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.int32([(446,238),(530,226),(634,248),(620,492),(480,478)])],255);m=cv2.dilate(m,np.ones((13,13),np.uint8));ys,xs=np.where(m>0);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;src=im.copy();DX,DY=150,205;p=im[y0+DY:min(767,y1+DY),x0+DX:x1+DX][:,::-1];p=cv2.resize(p,(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC);src[y0:y1,x0:x1]=p;im=cv2.seamlessClone(src[y0:y1,x0:x1],im,m[y0:y1,x0:x1],(int((x0+x1)//2),int((y0+y1)//2)),cv2.NORMAL_CLONE)
    z=1.32;im=cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC);y0=38;im=im[y0:y0+H,0:W];b=Image.fromarray(im[...,::-1]).convert('RGBA');return b
def pince():      # vraie main qui pince la tour (Vincent Lock, Flickr, CC BY 2.0)
    im=cv2.imread(S+'fl_pince.jpg');im=im[:400,:600];g=np.full(im.shape[:2],cv2.GC_BGD,np.uint8)
    main=np.int32([(300,0),(505,0),(560,60),(568,130),(560,222),(535,228),(525,190),(490,215),(465,175),(430,160),(300,150)]);manche=np.int32([(0,0),(290,0),(315,60),(305,110),(230,200),(110,270),(100,340),(60,355),(0,390)])
    cv2.fillPoly(g,[main],cv2.GC_PR_FGD);cv2.fillPoly(g,[manche],cv2.GC_PR_FGD);cv2.fillPoly(g,[np.int32([(330,10),(480,10),(500,70),(430,130),(320,120)])],cv2.GC_FGD);cv2.fillPoly(g,[np.int32([(0,10),(270,10),(280,80),(200,180),(80,240),(40,320),(0,340)])],cv2.GC_FGD)
    cv2.grabCut(im,g,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);a=((g==1)|(g==3)).astype(np.uint8)*255;a=cv2.GaussianBlur(a,(0,0),1.2)
    return Image.fromarray(np.dstack([im[...,::-1],a]))
def fond(c1,c2):
    y,x=np.mgrid[0:H,0:W];d=np.clip(((x-W*.45)**2/(W*.75)**2+(y-H*.45)**2/(H*.85)**2),0,1)[...,None];rng=np.random.default_rng(2)
    b=np.array(c1)*(1-d)+np.array(c2)*d+cv2.GaussianBlur(rng.normal(0,9,(H,W)),(0,0),.8)[...,None];return Image.fromarray(np.clip(b,0,255).astype(np.uint8)).convert('RGBA')
if __name__=='__main__':
    b=paume();_v=np.array(b).astype(float);g=_v[...,:3].mean(2,keepdims=True);_v[...,:3]=np.clip(g+(_v[...,:3]-g)*.92+14,0,255);b=Image.fromarray(_v.astype(np.uint8));ville(b,650,508,745,496,8,385,.64);etiquette(b,'SI PETITE ?',966,108,152);fin(b,'m1')
    b=fond((150,208,196),(84,158,150));ville(b,610,560,560,400,16,250,.55);h=pince();h=h.resize((int(h.width*1.15),int(h.height*1.15)),Image.LANCZOS);b.alpha_composite(h,(610-int(520*1.15),160-int(195*1.15)) if False else (12,0),(0,64));etiquette(b,'SI PETITE ?',1000,130,150);fin(b,'m2')
    b=fond((247,205,96),(226,160,40));G=json.load(open('anim/geo.json'));A=np.array(G['arles']);c=(A.max(0)+A.min(0))/2;k=690/(A[:,1].max()-A[:,1].min());m=Image.new('RGBA',(W,H));ImageDraw.Draw(m).polygon([(420+(x-c[0])*k,360-(y-c[1])*k) for x,y in A],fill=(196,72,40,255));ombre(b,m,(0,0));b.alpha_composite(m)
    P=np.array(G['gla']);w=int((P[:,0].max()-P[:,0].min())*k);p=plan.resize((w,int(plan.height*w/plan.width)),Image.LANCZOS);ombre(b,p,(400,330),(3,6),6);b.alpha_composite(p,(400,330));etiquette(b,'SI PETITE ?',950,150,150);fin(b,'m3')
