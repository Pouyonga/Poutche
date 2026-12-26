# cartes satellite de la vidéo C07. Fond : NASA Blue Marble (npm three-globe), à donner en argument.
# usage : python3 cartes.py assets/terre_nasa.jpg assets   (recrée les k_*.png, non enregistrés)
import cv2,sys,os,numpy as np
from math import *
from PIL import Image,ImageDraw,ImageFont,ImageFilter
IM=cv2.imread(sys.argv[1]);OUT=sys.argv[2];HH,WW=IM.shape[:2];W,H=2560,1440
FT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../fabrique/polices/Poppins-Black.ttf')
Y=(255,210,63);B=(255,255,255);R=(255,72,62);C=(120,215,255)
def fond(lon,lat):
    a=cv2.remap(IM,(((lon+180)%360)/360*(WW-1)).astype(np.float32),((90-lat)/180*(HH-1)).astype(np.float32),cv2.INTER_CUBIC).astype(np.float32)
    return cv2.cvtColor(np.clip((a/255)**.82*255*1.08,0,255).astype(np.uint8),cv2.COLOR_BGR2RGB)
class Merc:   # lon0 = centre ; ech = degrés de longitude sur la largeur ; lat au centre
    def __init__(s,lon0,lat0,larg):
        s.l0=lon0;s.k=W/radians(larg);s.y0=log(tan(pi/4+radians(lat0)/2))
        X,V=np.meshgrid(np.arange(W),np.arange(H));lon=lon0+np.degrees((X-W/2)/s.k);lat=np.degrees(2*np.arctan(np.exp(s.y0-(V-H/2)/s.k))-pi/2)
        s.im=Image.fromarray(fond(lon,lat))
    def p(s,la,lo):
        d=(lo-s.l0+540)%360-180;return (W/2+radians(d)*s.k,H/2-(log(tan(pi/4+radians(la)/2))-s.y0)*s.k)
class Globe:
    def __init__(s,la0,lo0,r=640,cx=W/2,cy=H/2):
        s.a,s.o,s.r,s.cx,s.cy=radians(la0),radians(lo0),r,cx,cy
        X,V=np.meshgrid(np.arange(W),np.arange(H));x=(X-cx)/r;y=-(V-cy)/r;q=x*x+y*y;m=q<=1;z=np.sqrt(np.clip(1-q,0,1))
        lat=np.arcsin(np.clip(y*cos(s.a)+z*sin(s.a),-1,1));lon=s.o+np.arctan2(x,z*cos(s.a)-y*sin(s.a))
        a=fond(np.degrees(lon),np.degrees(lat)).astype(np.float32)*(.35+.75*z**.6)[...,None]
        rng=np.random.default_rng(3);bg=np.zeros((H,W,3),np.float32)+(8,14,30);
        for _ in range(500):bg[rng.integers(H),rng.integers(W)]=rng.integers(90,255)
        halo=np.exp(-np.clip(np.sqrt(q)-1,0,9)*16)[...,None]*np.array([60,140,255]);bg+=halo*.8
        al=np.clip((1-np.sqrt(q))*r,0,1)[...,None];s.im=Image.fromarray(np.clip(a*al+bg*(1-al),0,255).astype(np.uint8))
    def p(s,la,lo):
        la,lo=radians(la),radians(lo)-s.o;c=sin(s.a)*sin(la)+cos(s.a)*cos(la)*cos(lo)
        return None if c<0 else (s.cx+s.r*cos(la)*sin(lo),s.cy-s.r*(cos(s.a)*sin(la)-sin(s.a)*cos(la)*cos(lo)))
def gc(a,b,n=140):
    v=lambda la,lo:np.array([cos(radians(la))*cos(radians(lo)),cos(radians(la))*sin(radians(lo)),sin(radians(la))])
    a,b=v(*a),v(*b);w=acos(a@b);o=[]
    for i in range(n+1):
        t=i/n;q=(sin((1-t)*w)*a+sin(t*w)*b)/sin(w);o.append((degrees(asin(q[2])),degrees(atan2(q[1],q[0]))))
    return o
def cercle(c,km,n=120):
    la,lo=map(radians,c);d=km/6371;o=[]
    for i in range(n+1):
        b=2*pi*i/n;l2=asin(sin(la)*cos(d)+cos(la)*sin(d)*cos(b));o.append((degrees(l2),degrees(lo+atan2(sin(b)*sin(d)*cos(la),cos(d)-sin(la)*sin(l2)))))
    return o
def trait(M,P,c=Y,w=12,tirets=None,halo=True):
    q=[M.p(*x) if len(x)==2 and not isinstance(x[0],np.ndarray) else x for x in P];segs=[];cur=[]
    for x in q:
        if x is None or (cur and abs(x[0]-cur[-1][0])>W/2):
            if len(cur)>1:segs.append(cur)
            cur=[] if x is None else [x]
        else:cur.append(x)
    if len(cur)>1:segs.append(cur)
    if tirets:
        n=[]
        for s in segs:
            f=[];L=0;on=True;acc=[s[0]]
            for a,b in zip(s,s[1:]):
                D=hypot(b[0]-a[0],b[1]-a[1]);k=max(1,int(D/4))
                for i in range(1,k+1):
                    pt=(a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k);acc.append(pt);L+=D/k
                    if L>=tirets:
                        if on:n.append(acc)
                        on=not on;acc=[pt];L=0
        segs=n
    if halo:
        l=Image.new('L',(W,H));d=ImageDraw.Draw(l)
        for s in segs:d.line(s,fill=150,width=w+16,joint='curve')
        M.im.paste((0,0,0),(0,0),l.filter(ImageFilter.GaussianBlur(9)))
    l=Image.new('L',(W*2,H*2));d=ImageDraw.Draw(l)
    for s in segs:d.line([(x*2,y*2) for x,y in s],fill=255,width=w*2,joint='curve')
    M.im.paste(c,(0,0),l.resize((W,H),3))
def pt(M,la,lo,c=B,r=16):
    x,y=M.p(la,lo);l=Image.new('L',(W*2,H*2));d=ImageDraw.Draw(l);e=lambda k:(2*(x-k),2*(y-k),2*(x+k),2*(y+k))
    d.ellipse(e(r+7),fill=255);M.im.paste((10,16,34),(0,0),l.resize((W,H),3));l=Image.new('L',(W*2,H*2));ImageDraw.Draw(l).ellipse(e(r),fill=255);M.im.paste(c,(0,0),l.resize((W,H),3))
def tx(M,xy,t,s=70,c=B,a='mm'):
    ImageDraw.Draw(M.im).text(xy,t,font=ImageFont.truetype(FT,s),fill=c,anchor=a,stroke_width=max(5,s//11),stroke_fill=(9,18,40))
def tp(M,la,lo,t,dx=0,dy=-62,**k):x,y=M.p(la,lo);tx(M,(x+dx,y+dy),t,**k)
def aire(M,P,c,al):
    q=[M.p(*x) for x in P];l=Image.new('L',(W,H));ImageDraw.Draw(l).polygon(q,fill=al);M.im.paste(c,(0,0),l)
def sauve(M,n):M.im.save(f'{OUT}/k_{n}.png')
LAX,TYO,SFO,SYD,SCL,AKL,HNL,KOA=(33.9,-118.4),(35.7,140.4),(37.6,-122.4),(-33.9,151.2),(-33.4,-70.8),(-37,174.8),(21.3,-157.9),(19.7,-156)
NEMO=(-48.88,-123.39);ANC=(61.2,-150);SUV=(-18.1,178.4);BNE=(-27.4,153.1);YVR=(49.2,-123.2);SEL=(37.5,126.5);PVG=(31.1,121.8);HKG=(22.3,113.9);SEA=(47.4,-122.3);EZE=(-34.8,-58.5);PPT=(-17.5,-149.6);IPC=(-27.2,-109.4)
def k_2003():
    M=Merc(-160,0,170);r=gc(AKL,LAX);j=int(len(r)*.46);trait(M,r[j:],B,8,26);trait(M,r[:j+1],Y,14);trait(M,gc(r[j],KOA),R,14)
    for p in(AKL,LAX,KOA):pt(M,*p)
    pt(M,*r[j],R,24);tp(M,*AKL,'Nouvelle-Zélande',dy=95);tp(M,*LAX,'Los Angeles',dy=-70);tp(M,*KOA,'Hawaï',dx=-150,dy=-40);tp(M,*r[j],'moteur éteint',dx=330,dy=20,c=R);sauve(M,'2003')
def k_ocean():M=Globe(-5,-160,660);sauve(M,'ocean')
def k_nemo():
    M=Globe(-48,-123,660);
    for p,n,dx,dy in((( -24.7,-124.8),'Île Ducie',-230,-10),(IPC,'Île de Pâques',260,-30),((-72.9,-126.4),'Antarctique',330,60)):
        trait(M,gc(NEMO,p),B,8,22);pt(M,*p);tp(M,*p,n,dx=dx,dy=dy,s=62)
    pt(M,*NEMO,R,26);tp(M,*NEMO,'Point Nemo',dx=0,dy=80,s=92,c=Y);sauve(M,'nemo')
def k_deux():
    M=Merc(-165,10,225)
    for a in(TYO,SEL,PVG,HKG):
        for b in(LAX,SFO,SEA,YVR):trait(M,gc(a,b),Y,6,halo=False)
    for a,b in((HNL,LAX),(HNL,SFO),(HNL,TYO),(SYD,LAX),(AKL,LAX),(SYD,HNL)):trait(M,gc(a,b),Y,6,halo=False)
    sauve(M,'nord');x,y=M.p(-38,-125);tx(M,(x,y),'?',330,R);sauve(M,'deux')
AIR=[LAX,SFO,SEA,YVR,ANC,(55.2,-162.7),(52.7,174.1),TYO,(43,144),(53,158.6),HNL,KOA,(28.2,-177.4),(19.3,166.6),(13.5,144.8),(7.1,171.3),(1.4,173),SUV,AKL,SYD,BNE,(-22,166.2),(-14.3,-170.7),PPT,IPC,(-9.8,-139),(-43.5,172.5),(-9.4,160),(-9.4,147.2),(10.7,122.5),(14.5,121),PVG,SEL,HKG,(1.99,-157.35),SCL,(-41.4,-73),(-53,-70.9),(-12,-77),(-2.2,-79.9),(8.9,-79.5),(16.8,-99.8),(23.1,-109.7),(-23.4,-70.4),(25,121.2),(-27.5,-58.8),(9.9,-84),(20.5,-103.3),(-0.45,-90.3),(-12.4,130.9),(-16.9,145.7)]
def k_cercles():
    M=Merc(-160,2,175);l=Image.new('L',(W,H));d=ImageDraw.Draw(l)
    for a in AIR:
        q=[M.p(*x) for x in cercle(a,740)]
        if max(x for x,_ in q)-min(x for x,_ in q)<W/2:d.polygon(q,fill=255)
    a=np.asarray(l)/255.;im=np.asarray(M.im).astype(float);t=a[...,None]*np.array([70,220,130])+(1-a[...,None])*np.array([225,30,30]);M.im=Image.fromarray((im*.62+t*.38).astype(np.uint8))
    for a in AIR:
        x,y=M.p(*a)
        if 0<x<W:pt(M,*a,B,9)
    tp(M,-38,-125,'INTERDIT',dy=0,s=150);sauve(M,'cercles')
def k_regle():
    M=Merc(-169,38,165);pl=[LAX,TYO];q=M.p(*LAX),M.p(*TYO)
    for p in pl:pt(M,*p)
    tp(M,*LAX,'Los Angeles',dy=85);tp(M,*TYO,'Tokyo',dy=85);trait(M,[(LAX[0]+(TYO[0]-LAX[0])*i/60,-118.4-101.2*i/60) for i in range(61)],R,12,30);
    for p in pl:pt(M,*p)
    sauve(M,'regle');trait(M,gc(LAX,TYO),Y,16);tp(M,56,-157,'Alaska',dy=-50,s=80);
    for p in pl:pt(M,*p)
    sauve(M,'arc')
def k_ficelle():
    M=Globe(38,-169,660);trait(M,gc(LAX,TYO),Y,16)
    for p in(LAX,TYO):pt(M,*p)
    tp(M,*LAX,'Los Angeles',dx=110,dy=85);tp(M,*TYO,'Tokyo',dx=-110,dy=85);tp(M,64,-152,'Alaska',dy=0,s=62);sauve(M,'ficelle')
def k_ligne():
    M=Merc(-175,17,195);trait(M,[(la,180) for la in range(-60,72,2)],R,12,30);trait(M,gc(HKG,LAX),Y,16)
    for p in(HKG,LAX):pt(M,*p)
    tp(M,*HKG,'1er janvier',dx=120,dy=100,s=88);tp(M,*LAX,'31 décembre',dx=-60,dy=110,s=88,c=Y);sauve(M,'ligne')
def k_vide():
    M=Merc(-133,-30,215);
    for p,n,dx,dy in((SYD,'Australie',-10,-70),(AKL,'Nouvelle-Zélande',60,110),(SCL,'Chili',-150,-10),(EZE,'Argentine',60,95)):pt(M,*p);tp(M,*p,n,dx=dx,dy=dy,s=72)
    sauve(M,'vide')
def k_antar():
    M=Globe(-55,-150,1000,cy=560);trait(M,gc(SCL,SYD),B,9,26)
    a=gc(SCL,(-74.17,-140),80)+gc((-74.17,-140),SYD,80)[1:];trait(M,a,Y,15)
    for p in(SYD,SCL):pt(M,*p)
    tp(M,*SYD,'Sydney',dy=-70,dx=60);tp(M,*SCL,'Santiago',dx=-60,dy=-70);tp(M,-80,-120,'Antarctique',dy=70,s=80);sauve(M,'antar')
def k_1928():
    M=Merc(-165,4,175)
    e=[SFO,HNL,SUV,BNE]
    for a,b in zip(e,e[1:]):trait(M,gc(a,b),Y,14)
    for p,n,dx,dy in((SFO,'Californie',-40,-70),(HNL,'Hawaï',150,20),(SUV,'Fidji',110,20),(BNE,'Australie',40,100)):pt(M,*p);tp(M,*p,n,dx=dx,dy=dy)
    sauve(M,'1928')
def k_hemi():
    M=Merc(10,18,330);x,y=M.p(0,10);a=np.asarray(M.im).astype(float);yy=int(y);a[:yy]=a[:yy]*.7+np.array(Y)*.3;a[yy:]=a[yy:]*.62+np.array([30,90,200])*.3;M.im=Image.fromarray(a.astype(np.uint8));ImageDraw.Draw(M.im).line((0,yy,W,yy),fill=B,width=8)
    sauve(M,'hemi')
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    G=[v for n,v in list(globals().items()) if n.startswith('k_')]
    with ProcessPoolExecutor(4) as e:
        for r in [e.submit(g) for g in G]:r.result()
