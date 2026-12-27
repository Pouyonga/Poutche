# Miniature C12 : vraie page de titre du Larousse pour tous (1909) + peinture au pinceau tracée poil par poil (aucune police, aucune image IA)
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
rg=np.random.default_rng(12);W,H=2560,1440
t=Image.open('../sources/larousse1909_titre.jpg').convert('RGB')
import cv2
x0,y0,w=60,270,2500;h=int(w*9/16);im=t.crop((x0,y0,x0+w,y0+h)).resize((W,H),Image.LANCZOS)
im=im.filter(ImageFilter.UnsharpMask(3,60,2));a=np.asarray(im).copy()
def efface(X0,Y0,X1,Y1,d=11):   # petites lignes imprimées retirées : elles gênaient la lecture en petit
    global a
    g=a[Y0:Y1,X0:X1].astype(np.float32).min(2);b=cv2.GaussianBlur(cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((71,71))),(0,0),30);m=np.zeros((H,W),np.uint8);m[Y0:Y1,X0:X1]=((b-g)>16)*255
    m=cv2.dilate(m,np.ones((d,d)));q=cv2.inpaint(a,m,9,cv2.INPAINT_TELEA).astype(np.float32);k=cv2.GaussianBlur(m,(0,0),2)[...,None]/255
    G=a[1050:1150,2050:2450].astype(np.float32);G-=cv2.GaussianBlur(G,(0,0),12);G=np.clip(G,-5,5);G=np.concatenate([G,G[:,::-1]],1);G=np.tile(np.concatenate([G,G[::-1]],0),(8,4,1))[:H,:W]
    a=np.clip(a*(1-k)+(q+G)*k,0,255).astype(np.uint8)
efface(560,570,2010,790);efface(300,890,2300,1010);efface(780,1120,1700,1200);efface(780,1260,1820,1390)
a=a.astype(np.float32)/255*np.array([1.05,1.0,.86],np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);grain=np.zeros_like(a)
def bruit(s,k):return np.asarray(Image.fromarray((rg.random((H//s+2,W//s+2))*255).astype(np.uint8)).resize((W,H),Image.BICUBIC)).astype(np.float32)/255*k
# lettres à main levée : points dans une case 1 x 1
G={"'":[[(.55,-.02),(.45,.12),(.3,.26)]]}|dict(L=[[(.14,-.01),(.11,.5),(.14,1.0)],[(.1,.99),(.5,.98),(.95,.95)]],R=[[(.12,0),(.1,.5),(.13,1.03)],[(.02,.03),(.55,-.02),(.88,.18),(.72,.42),(.14,.52)],[(.35,.5),(.6,.75),(.98,1.03)]],S=[[(.9,.1),(.55,-.02),(.14,.16),(.3,.42),(.72,.58),(.86,.82),(.5,1.02),(.05,.88)]],A=[[(.04,1.02),(.28,.45),(.5,-.03)],[(.48,-.02),(.7,.5),(.97,1.03)],[(.17,.67),(.5,.62),(.84,.64)]],B=[[(.12,0),(.1,.5),(.14,1.0)],[(.02,.03),(.5,-.03),(.8,.14),(.7,.37),(.15,.48)],[(.15,.47),(.7,.47),(.95,.7),(.75,.95),(.04,1.0)]],I=[[(.5,-.02),(.47,.5),(.52,1.03)]],
D=[[(.14,-.01),(.11,.5),(.15,1.0)],[(.0,.02),(.55,.0),(.93,.3),(.88,.75),(.5,1.0),(.03,1.0)]],J=[[(.72,-.03),(.7,.5),(.62,.88),(.35,1.03),(.05,.82)]],N=[[(.1,1.03),(.12,.5),(.1,-.01)],[(.09,.0),(.45,.5),(.87,1.0)],[(.86,1.02),(.88,.5),(.9,-.06)]],
M=[[(.04,1.0),(.1,.5),(.16,0)],[(.16,0),(.33,.35),(.5,.68)],[(.5,.68),(.68,.3),(.85,-.02)],[(.85,0),(.92,.5),(.97,1.03)]],E=[[(.14,0),(.12,.5),(.14,1.0)],[(.1,.02),(.5,.0),(.88,-.03)],[(.13,.49),(.45,.47),(.75,.48)],[(.1,1.0),(.5,.98),(.92,.97)]])
def courbe(p,n=260):
    p=np.array(p,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];u=np.linspace(0,d[-1],n)
    if len(p)<3:return np.c_[np.interp(u,d,p[:,0]),np.interp(u,d,p[:,1])]
    from scipy.interpolate import PchipInterpolator as Q
    return np.c_[Q(d,p[:,0])(u),Q(d,p[:,1])(u)]
def lisse(n,s):
    v=np.convolve(rg.normal(0,1,n+4*s),np.hanning(2*s+1),'same')[2*s:2*s+n];return v/(v.std()+1e-6)
C=np.zeros((H,W),np.float32)
def trait(p,e,sec=.55):
    global C
    q=courbe(p);n=len(q);q=q+np.c_[lisse(n,60),lisse(n,60)]*e*.045
    d=np.gradient(q,axis=0);d/=np.hypot(*d.T)[:,None]+1e-6;nn=np.c_[-d[:,1],d[:,0]];nn=nn*.75+np.array([.5,.35])*.25   # pinceau plat, un peu tourné
    lar=e*(1+.10*lisse(n,70))*np.interp(np.linspace(0,1,n),[0,.03,.12,.9,1],[.75,.95,1.06,.98,.82])
    couche=Image.new('L',(W,H));dr=ImageDraw.Draw(couche);m=int(e/2.4)
    for k in range(m):
        o=(k+rg.random())/m-.5;i0=int(max(0,rg.normal(0,5)));i1=n-int(abs(rg.normal(0,1))*n*.028)-(int(n*.03) if abs(o)>.42 else 0)
        P=q+nn*(o*lar)[:,None];enc_=1-np.linspace(0,1,n)**2.2*sec*rg.random()*1.25+.10*lisse(n,25)
        if rg.random()<.10+.15*(abs(o)>.4):enc_-=np.linspace(0,1,n)*.75
        for j in range(i0,i1-4,4):
            v=enc_[j]
            if v<.38:continue
            dr.line([tuple(P[j]),tuple(P[min(j+4,n-1)])],fill=int(255*min(1,.72+.3*v)),width=int(rg.integers(3,6)))
    C=np.maximum(C,np.asarray(couche.filter(ImageFilter.GaussianBlur(.9))).astype(np.float32)/255)
def mot(m,x,y,hh,ll,ec,e,rot=-.035):
    for i,c in enumerate(m):
        lw=ll*(.34 if c=='I' else .22 if c=="'" else .78 if c=='J' else 1.12 if c=='M' else 1);dy=rg.normal(0,hh*.022);k=1+rg.normal(0,.025)
        for s in G[c]:trait([(x+px*lw,y+dy+(x+px*lw-1200)*rot+py*hh*k) for px,py in s],e*(1+rg.normal(0,.04)))
        x+=lw+ec
    return x
import sys
if len(sys.argv)<2:mot("S'ENJAILLER",95,720,560,196,34,82)
else:
 mot('ABIDJAN',110,640,640,285,60,125)
if 0:
 mot('NE',150,585,205,185,60,54);trait([(500,548),(535,515),(575,490)],42)
 mot('A',690,585,205,195,50,54);trait([(735,480),(775,508),(812,540)],42)
 mot('ABIDJAN',110,870,470,285,60,114)
for _ in range(9):   # éclaboussures
    X,Y=rg.uniform(100,2300),rg.uniform(620,1400);r=abs(rg.normal(0,5))+2;d=Image.new('L',(W,H));ImageDraw.Draw(d).ellipse((X-r,Y-r*.9,X+r,Y+r),fill=235);C=np.maximum(C,np.asarray(d).astype(np.float32)/255)
C=np.clip(C*(1.03-.10*bruit(5,1)),0,1)
gx=np.gradient(np.asarray(Image.fromarray((C*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2))).astype(np.float32)/255,axis=0)+0
vert=np.array([.0,.38,.21],np.float32)*(1+.22*bruit(38,1)[...,None]-.10)+np.clip(-gx*1.6,-.12,.16)[...,None]
omb=np.asarray(Image.fromarray((C*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))).astype(np.float32)/255;omb=np.roll(omb,(6,4),(0,1))
a*=(1-.16*omb*(1-C))[...,None]
a=a*(1-C[...,None]*.97)+vert*C[...,None]*.97+(grain*.35)*C[...,None]
a*=(1.04-.20*(((xx-W*.45)/W)**2+((yy-H*.45)/H)**2))[...,None]
o=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).resize((1280,720),Image.LANCZOS);o.save('C12_miniature_pinceau.jpg',quality=94)
f=Image.new('RGB',(1280,1000),'#0f0f0f');f.paste(o,(0,0));f.paste(o.resize((320,180),Image.LANCZOS),(20,760));f.paste(o.resize((168,94),Image.LANCZOS),(380,760));f.save('/tmp/claude-0/s/261772280566/scratchpad/min%s.jpg'%len(sys.argv))
