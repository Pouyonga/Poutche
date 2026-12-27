# maquettes de la miniature : vraies photos (Zedel 1912, Matthew Paul Argall, CC BY 4.0 ; panneau, satguru, CC BY 2.0) sur papier découpé
import sys,random,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops,ImageEnhance
W,H=1920,1080;FO='../../../fabrique/polices/Bricolage-Condense.ttf';rn=random.Random(4)
pap=Image.open('../anim/papier.png').convert('L')
def carton(c):return ImageChops.multiply(Image.new('RGB',(W,H),c),Image.merge('RGB',[pap.point(lambda v:min(255,int(v*1.12)))]*3))
def ombre(o,a,dx=14,dy=22,f=20,k=.6):
    d=Image.new('L',(W,H),0);d.paste(a,(dx,dy));o.paste((25,14,8),(0,0),d.filter(ImageFilter.GaussianBlur(f)).point(lambda v:int(v*k)))
def colle(o,im,x,y,l=9):
    a=Image.new('L',(W,H),0);a.paste(im.split()[3],(x,y));b=a.filter(ImageFilter.MaxFilter(2*l+1)).filter(ImageFilter.GaussianBlur(1.5));ombre(o,b);o.paste((255,252,244),(0,0),b);t=Image.new('RGB',(W,H));t.paste(im.convert('RGB'),(x,y));o.paste(t,(0,0),a)
def poly(o,P,c,j=4,l=7,om=True):
    def d(k,g):
        Q=[]
        for (a,b),(u,v) in zip(P,P[1:]+P[:1]):
            n=max(1,int(math.hypot(u-a,v-b)/18));Q+=[(a+(u-a)*i/n+rn.uniform(-j,j),b+(v-b)*i/n+rn.uniform(-j,j)) for i in range(n)]
        m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon(Q,fill=255);return m.filter(ImageFilter.MaxFilter(2*g+1)) if g else m
    m=d(0,0);b=m.filter(ImageFilter.MaxFilter(2*l+1)) if l else m
    if om:ombre(o,b,10,16,14,.55)
    o.paste((255,252,244),(0,0),b);o.paste(carton(c),(0,0),m)
def et(o,t,X,Y,S,r,bg,c):
    f=ImageFont.truetype(FO,S);w=f.getlength(t)+S*.42;h=S*1.02;q=math.radians(r);R=lambda x,y:(X+x*math.cos(q)-y*math.sin(q),Y+x*math.sin(q)+y*math.cos(q))
    poly(o,[R(-w/2,-h/2),R(w/2,-h/2),R(w/2,h/2),R(-w/2,h/2)],bg,4,6)
    k=Image.new('L',(int(w)+80,int(h)+80),0);ImageDraw.Draw(k).text((k.width/2,k.height/2+S*.03),t,font=f,fill=255,anchor='mm');k=k.rotate(-r,expand=True,resample=Image.BICUBIC);o.paste(c,(int(X-k.width/2),int(Y-k.height/2)),k)
def fl(o,P,c,e=60):
    a,b=P[-2],P[-1];q=math.atan2(b[1]-a[1],b[0]-a[0]);L_,R_=[],[]
    for i,p in enumerate(P):
        u=P[min(i+1,len(P)-1)];v=P[max(i-1,0)];g=math.atan2(u[1]-v[1],u[0]-v[0])+math.pi/2;L_.append((p[0]+e*math.cos(g),p[1]+e*math.sin(g)));R_.append((p[0]-e*math.cos(g),p[1]-e*math.sin(g)))
    t=(b[0]+2.6*e*math.cos(q),b[1]+2.6*e*math.sin(q));z=lambda s:(b[0]+2.1*e*math.cos(q+s),b[1]+2.1*e*math.sin(q+s))
    poly(o,L_+[z(math.pi/2),t,z(-math.pi/2)]+R_[::-1],c,2,9)
def car(w):
    z=Image.open('../assets/zedel.png').convert('RGBA');z=z.resize((w,round(w*z.height/z.width)),Image.LANCZOS);a=z.split()[3];r=ImageEnhance.Contrast(ImageEnhance.Color(z.convert('RGB')).enhance(1.25)).enhance(1.08);r.putalpha(a);return r
BZ=lambda p,q,r,n=16:[((1-t)**2*p[0]+2*t*(1-t)*q[0]+t*t*r[0],(1-t)**2*p[1]+2*t*(1-t)*q[1]+t*t*r[1]) for t in [i/n for i in range(n+1)]]
BL,RO,CR,EN,JA=(38,74,140),(208,44,34),(255,250,236),(28,26,30),(250,196,40)
def tric(o):poly(o,[(-60,-60),(640,-60),(640,1140),(-60,1140)],BL,6,0,False);poly(o,[(1290,-60),(1990,-60),(1990,1140),(1290,1140)],RO,6,0,False)
def A():
    o=carton(JA);colle(o,car(1230),700,-20);fl(o,BZ((760,820),(480,860),(330,760)),RO,62);et(o,'À GAUCHE ?',430,250,215,-4,RO,CR);return o
def B():
    o=carton(CR);tric(o);colle(o,car(1190),745,14,12);fl(o,BZ((740,470),(560,270),(330,330)),JA,92);et(o,'À GAUCHE ?',520,850,262,-4,JA,EN);return o
def C():
    o=carton(CR);tric(o);s=Image.open(sys.argv[1]).convert('RGB').resize((3072,2304),Image.LANCZOS);m=Image.new('L',s.size,0);d=ImageDraw.Draw(m);d.rounded_rectangle((288*3+4,188*3+4,783*3-4,545*3-4),100,fill=255);d.rectangle((504*3,540*3,563*3,2304),fill=255);s.putalpha(m);s=s.crop((860,560,2356,2304)).rotate(3,expand=True,resample=Image.BICUBIC);s=s.resize((int(s.width*.72),int(s.height*.72)));colle(o,s,470,20,11);et(o,'EN FRANCE ?',900,935,235,-3,JA,EN);return o
def Z():   # route tricolore : l'auto est à gauche de la route
    o=carton((94,150,190));poly(o,[(-60,560),(1980,500),(1980,1140),(-60,1140)],(126,150,84),8,6);poly(o,[(-420,1140),(760,470),(1160,470),(2340,1140)],(118,112,108),5,10)
    for a,b in((0,.12),(.2,.4),(.52,.98)):y=lambda t:470+670*t**1.3;g=lambda t:8+44*t;poly(o,[(960-g(a),y(a)),(960+g(a),y(a)),(960+g(b),y(b)),(960-g(b),y(b))],CR,2,0)
    colle(o,car(1010),-10,110);et(o,'EN FRANCE ?!',1390,210,190,3,RO,CR);return o
PH=sys.argv[1].rsplit('/',1)[0]
def renault(w):
    r=Image.open(PH+'/f32217172195.jpg').convert('RGB').resize((3072,2049),Image.LANCZOS);P=[(116,345),(120,332),(140,324),(158,322),(165,316),(215,308),(262,310),(285,318),(300,285),(330,265),(425,240),(430,222),(480,207),(493,207),(486,88),(468,80),(476,64),(560,45),(640,31),(770,20),(805,14),(966,42),(963,235),(930,262),(955,266),(973,298),(978,340),(968,385),(938,419),(908,412),(893,388),(640,485),(622,478),(545,440),(512,468),(506,535),(472,598),(425,636),(365,650),(312,632),(278,592),(262,525),(262,488),(248,492),(217,547),(185,535),(178,515),(150,490),(153,408),(125,404)]
    m=Image.new('L',r.size,0);ImageDraw.Draw(m).polygon([(a*3,b*3) for a,b in P],fill=255)
    v=Image.new('L',r.size,0);[ImageDraw.Draw(v).polygon([(a*3,b*3) for a,b in q],fill=255) for q in([(490,82),(652,68),(652,205),(560,185),(492,207)],[(664,62),(795,50),(800,178),(664,176)],[(822,60),(880,60),(884,205),(822,180)],[(888,62),(953,62),(950,178),(888,180)])]
    cl_=ImageChops.multiply(v,ImageChops.darker(ImageChops.darker(*r.split()[:2]),r.split()[2]).point(lambda q:255 if q>150 else 0)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5));m=ImageChops.subtract(m,cl_)   # vitres : le mur blanc du musée enlevé
    r=ImageEnhance.Brightness(ImageEnhance.Color(r).enhance(1.35)).enhance(1.3);r.putalpha(m.filter(ImageFilter.GaussianBlur(2)));r=r.crop((340,35,2945,1960));return r.resize((w,round(w*r.height/r.width)),Image.LANCZOS)
def rue(n,box,c):
    b=Image.open(PH+'/'+n).convert('L');b=b.crop(box).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60,2));from PIL import ImageOps as O;return O.colorize(O.autocontrast(b,1),*c)
def D():
    o=rue('f9319624923.jpg',(0,72,1024,648),((40,24,18),(255,226,176)));colle(o,renault(1080),900,330,8);colle(o,car(1010),-20,215,8);et(o,'À GAUCHE ?',960,165,270,-2,RO,CR);return o
def incl(im,r):return im.rotate(r,expand=True,resample=Image.BICUBIC)
def etoile(o,X,Y,R1,R2,n,c):poly(o,[(X+(R1 if k%2==0 else R2)*(1+.12*((k*7)%3-1))*math.cos(k*math.pi/n+.1),Y+(R1 if k%2==0 else R2)*(1+.12*((k*7)%3-1))*math.sin(k*math.pi/n+.1)) for k in range(2*n)],c,3,8)
def face(o,c1,c2,t='À GAUCHE ?'):
    etoile(o,985,640,430,205,11,c1);colle(o,incl(renault(1120),3),905,300,11);colle(o,incl(car(1060),-3),-95,185,11);et(o,t,1010,150,300,-2,c2,CR);return o
def G():
    b=rue('f9319624923.jpg',(0,72,1024,648),((120,74,40),(255,238,200))).filter(ImageFilter.GaussianBlur(3));return face(b,JA,RO)
def I():
    o=carton(CR);tric(o);return face(o,JA,EN)
def J():
    b=rue('f9319624923.jpg',(0,72,1024,648),((28,66,120),(214,232,244))).filter(ImageFilter.GaussianBlur(3));return face(b,JA,RO)
def duel(c1,c2,cl2,t='À GAUCHE ?'):
    o=carton(c1);k=[tuple(int(v*.93) for v in c1)][0]
    for a in range(0,360,30):q=math.radians(a+4);p=math.radians(a+19);poly(o,[(985,640),(985+2400*math.cos(q),640+2400*math.sin(q)),(985+2400*math.cos(p),640+2400*math.sin(p))],k,3,0,False)
    colle(o,incl(renault(1130),3),900,290,12);colle(o,incl(car(1070),-3),-95,175,12);et(o,t,1040,155,310,-2,c2,cl2);return o
K=lambda:duel(JA,RO,CR)
L=lambda:duel(RO,CR,EN)
M=lambda:duel((247,120,40),EN,CR)
def tour(o,X,Y,h,c):
    k=h/300;L_=[(-70,0),(-52,-60),(-30,-120),(-20,-170),(-9,-240),(-4,-285),(0,-312)];P=[(X+a*k,Y+b*k) for a,b in L_]+[(X-a*k,Y+b*k) for a,b in L_[::-1][1:]]
    P+=[(X+x*k,Y+y*k) for x,y in((44,0),(36,-28),(18,-46),(0,-50),(-18,-46),(-36,-28),(-44,0))];poly(o,P,c,1.5,6)
    for y,w,e in((-62,60,9),(-122,37,8),(-240,14,7)):poly(o,[(X-w*k,Y+y*k-e*k/2),(X+w*k,Y+y*k-e*k/2),(X+w*k,Y+y*k+e*k/2),(X-w*k,Y+y*k+e*k/2)],c,1,0,False)
def volant(o,X,Y,R0):
    m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m);d.ellipse((X-R0,Y-R0*.86,X+R0,Y+R0*.86),fill=255);d.ellipse((X-R0*.83,Y-R0*.70,X+R0*.83,Y+R0*.70),fill=0)
    for a in(205,335):d.line((X,Y,X+R0*.9*math.cos(math.radians(a)),Y+R0*.78*math.sin(math.radians(a))),fill=255,width=int(R0*.12))
    b=m.filter(ImageFilter.MaxFilter(13));ombre(o,b,8,18,16,.6);o.paste((255,252,244),(0,0),b);o.paste(carton((44,40,40)),(0,0),m)
def main_(o,X,Y,k,r):
    P=[(-46,-38),(-30,-52),(-8,-58),(14,-54),(38,-44),(52,-14),(50,30),(34,62),(-30,62),(-52,24)];q=math.radians(r);R=lambda x,y:(X+k*(x*math.cos(q)-y*math.sin(q)),Y+k*(x*math.sin(q)+y*math.cos(q)))
    poly(o,[R(-40,40),R(44,40),R(70,260),R(-66,260)],(40,62,88),4,7);poly(o,[R(*p) for p in P],(140,88,48),3,7)
    for x in(-24,0,24):o.paste((92,54,28),(0,0),(lambda m:(ImageDraw.Draw(m).line([R(x,-44),R(x+2,-4)],fill=255,width=int(5*k)),m)[1])(Image.new('L',(W,H),0)))
def paysage(ciel,champ,vx,hz,bas):
    o=carton(ciel);poly(o,[(-60,hz),(1980,hz-8),(1980,1140),(-60,1140)],champ,8,7);poly(o,[(bas[0],1140),(vx-34,hz),(vx+34,hz),(bas[1],1140)],(104,100,100),4,10)
    mx=(bas[0]+bas[1])/2
    for a,b in((.04,.10),(.17,.27),(.38,.56),(.72,1)):p=lambda t,g:(vx+(mx-vx)*t+g*(5+36*t),hz+(1140-hz)*t);poly(o,[p(a,-1),p(a,1),p(b,1),p(b,-1)],CR,1,0,False)
    return o
def scene(ciel,champ,ct,et_):
    o=paysage(ciel,champ,800,430,(-900,2300));tour(o,330,440,400,ct)
    colle(o,incl(car(1010),-2),850,-10,12);fl(o,BZ((900,800),(640,800),(420,610)),JA if ciel!=JA else CR,78)
    volant(o,1330,1330,470);main_(o,985,1035,1.35,-28);main_(o,1675,1035,1.35,28)
    et(o,'À GAUCHE ?',480,900,250,-3,*et_);return o
N=lambda:scene((255,196,60),(96,132,70),(150,60,34),(RO,CR))
O_=lambda:scene((246,120,60),(70,104,76),(70,34,40),(CR,EN))
Q=lambda:scene((214,232,238),(104,142,78),(80,70,72),(RO,CR))
def voie(o,c):   # flèche couchée sur la voie de gauche
    poly(o,[(150,1060),(520,1060),(640,730),(735,730),(620,545),(405,730),(495,730)],c,4,12)
def scene2(tri,ct):
    o=paysage((255,196,60),(96,132,70),860,400,(-560,2380))
    if tri:
        for a,b,c in((-60,640,(38,74,148)),(640,1280,CR),(1280,1980,(206,44,36))):poly(o,[(a,-60),(b,-60),(b,404),(a,404)],c,3,0,False)
        poly(o,[(-60,398),(1980,392),(1980,440),(-60,440)],(96,132,70),8,0)
        poly(o,[(826,400),(894,400),(1010,470),(700,470)],(104,100,100),2,0,False)
    voie(o,JA)
    colle(o,incl(car(1230),-2),775,20,14)
    et(o,'À GAUCHE ?',505,180,252,-3,*ct);return o
R_=lambda:scene2(True,(JA,EN))
S_=lambda:scene2(False,(RO,CR))
def lueur(o,X,Y,r):
    g=Image.new('L',(W,H),0);d=ImageDraw.Draw(g)
    for a in range(0,360,24):
        q=math.radians(a+5);L2=r*(3.1 if a%48==0 else 2.3);d.polygon([(X+r*.9*math.cos(q-.16),Y+r*.9*math.sin(q-.16)),(X+L2*math.cos(q),Y+L2*math.sin(q)),(X+r*.9*math.cos(q+.16),Y+r*.9*math.sin(q+.16))],fill=255)
    b=g.filter(ImageFilter.MaxFilter(9));ombre(o,b,4,8,8,.4);o.paste((255,252,240),(0,0),b);o.paste((255,214,40),(0,0),g)
    c=Image.new('L',(W,H),0);ImageDraw.Draw(c).ellipse((X-r,Y-r,X+r,Y+r),fill=255);o.paste((255,250,214),(0,0),c.filter(ImageFilter.GaussianBlur(5)))
def scene3(bas):
    o=scene2.__wrapped__() if hasattr(scene2,'__wrapped__') else paysage((255,196,60),(96,132,70),900,390,(-420,2420))
    for a,b,c in((-60,640,(38,74,148)),(640,1280,CR),(1280,1980,(206,44,36))):poly(o,[(a,-60),(b,-60),(b,394),(a,394)],c,3,0,False)
    poly(o,[(-60,388),(1980,382),(1980,430),(-60,430)],(96,132,70),8,0);poly(o,[(866,390),(934,390),(1060,470),(730,470)],(104,100,100),2,0,False)
    colle(o,incl(car(1190),-7),720,-20,16)
    fl(o,BZ((1010,1010),(620,1010),(400,610)),JA,105)
    if bas:volant(o,1350,1420,560);main_(o,905,1085,1.5,-34);main_(o,1795,1085,1.5,34)
    et(o,'À GAUCHE ?',480,165,238,-3,RO,CR);return o
def T_():return scene3(True)
def U_():return scene3(False)
def scene4(arrow,ct):
    o=paysage((255,196,60),(96,132,70),900,470,(-420,2420))
    for a,b,c in((-60,520,(30,70,156)),(520,1080,CR),(1080,1980,(214,40,34))):poly(o,[(a,-60),(b,-60),(b,474),(a,474)],c,3,0,False)
    poly(o,[(-60,468),(1980,462),(1980,505),(-60,505)],(96,132,70),8,0);poly(o,[(866,470),(934,470),(1040,540),(760,540)],(104,100,100),2,0,False)
    if arrow:
        fl(o,BZ((520,1250),(620,940),(600,650)),JA,165);et(o,'?',590,830,0,0,JA,EN) if 0 else None
        x=Image.new('RGBA',(W,H),(0,0,0,0));f=ImageFont.truetype('../../../fabrique/polices/Bricolage-Condense.ttf',400);ImageDraw.Draw(x).text((590,895),'?',font=f,fill=EN+(255,),anchor='mm');o.paste(x,(0,0),x)
    colle(o,incl(car(1190),-4),745,-8,16)
    et(o,'FRANCE, 1912',500,190,225,-3,*ct);return o
def V_():return scene4(True,(EN,CR))
def finale():
    o=paysage((255,196,60),(96,132,70),900,500,(-420,2420))
    for a,b,c in((-60,430,(30,70,156)),(430,980,CR),(980,1980,(214,40,34))):poly(o,[(a,-60),(b,-60),(b,504),(a,504)],c,3,0,False)
    poly(o,[(-60,498),(1980,492),(1980,535),(-60,535)],(96,132,70),8,0);poly(o,[(866,500),(934,500),(1040,570),(760,570)],(104,100,100),2,0,False)
    fl(o,BZ((1010,1000),(560,1010),(330,650)),JA,118)
    colle(o,incl(car(1130),-5),775,14,16)
    et(o,'À GAUCHE ?',490,225,250,-3,EN,CR);return o
for n,f in dict(X=finale).items():
    f().resize((1280,720),Image.LANCZOS).save(sys.argv[2]+f'/m_{n}.jpg',quality=94)
