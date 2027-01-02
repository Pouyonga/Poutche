# maquettes de miniature : python3 miniature/maquettes.py sortie
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
O=sys.argv[1];F=lambda s:ImageFont.truetype('../polices/Bricolage-800-etroit.ttf',s);W,H=1280,720
R=(226,69,47);N=(30,26,34);BL=(255,255,255);J=(255,214,64)
def ph(n,x,y,L,sat=1.3,br=1.1,con=1.15):
    im=Image.open(f'photos/{n}.jpg').convert('RGB').crop((x,y,x+L,y+int(L*9/16))).resize((W,H),Image.LANCZOS)
    for E,v in((ImageEnhance.Color,sat),(ImageEnhance.Brightness,br),(ImageEnhance.Contrast,con)):im=E(im).enhance(v)
    return im.filter(ImageFilter.UnsharpMask(2,70,2))
def et(im,t,x,y,w,bg,fg,a=2.5):
    s=int(100*w/F(100).getlength(t));f=F(s);L=f.getlength(t)+s*.4;h=s*1.12;k=Image.new('RGBA',(int(L)+80,int(h)+80),(0,0,0,0));o=Image.new('RGBA',k.size,(0,0,0,0))
    ImageDraw.Draw(o).rectangle((44,52,44+L,52+h),fill=(0,0,0,150));k.alpha_composite(o.filter(ImageFilter.GaussianBlur(12)));d=ImageDraw.Draw(k);d.rectangle((40,40,40+L,40+h),fill=bg);d.text((40+L/2,40+h*.53),t,font=f,fill=fg,anchor='mm')
    k=k.rotate(a,resample=Image.BICUBIC,expand=True);im.paste(k,(int(x-k.width/2),int(y-k.height/2)),k)
def echarpe(im,p0,p1,l):   # écharpe de maire : bleu, blanc, rouge, plis légers, franges dorées
    import math
    L=int(math.dist(p0,p1));k=np.zeros((l,L,4),np.uint8);X,Y=np.meshgrid(np.arange(L),np.arange(l))
    c=np.array([(28,52,140),(246,246,244),(214,34,44)])[np.clip(Y*3//l,0,2)].astype(float)
    pl=1+.13*np.sin(Y/l*17+X/170)+.07*np.sin(Y/l*31-X/90)-.18*np.abs(Y/l-.5)
    k[...,:3]=np.clip(c*pl[...,None],0,255);k[...,3]=255
    s=Image.fromarray(k).resize((L,l));g=Image.new('RGBA',(L+80,l+80),(0,0,0,0));g.paste(s,(40,40));o=Image.new('RGBA',g.size,(0,0,0,0));ImageDraw.Draw(o).rectangle((40,52,L+40,l+60),fill=(0,0,0,170));o=o.filter(ImageFilter.GaussianBlur(13));o.alpha_composite(g)
    a=-math.degrees(math.atan2(p1[1]-p0[1],p1[0]-p0[0]));o=o.rotate(a,resample=Image.BICUBIC,expand=True);im.paste(o,(int((p0[0]+p1[0]-o.width)/2),int((p0[1]+p1[1]-o.height)/2)),o)
def ciel(im,h=(70,128,178),b=(196,220,232)):   # le ciel gris devient bleu, le panneau ne change pas
    A=np.asarray(im).astype(float);q=[(-40,118),(-40,118)]
    m=Image.new('L',(W,H),255);d=ImageDraw.Draw(m);d.polygon(PAN,fill=0);m=np.asarray(m.filter(ImageFilter.GaussianBlur(1.2)))/255.
    l=A.mean(2);s=np.clip((l-172)/45,0,1)*m;y=np.linspace(0,1,H)[:,None,None]**.8;g=np.array(h)*(1-y)+np.array(b)*y
    return Image.fromarray((A*(1-s[...,None])+g*(.86+.14*l[...,None]/255)*s[...,None]).clip(0,255).astype(np.uint8))
PAN=[(128,116),(560,172),(545,140),(548,66),(562,56),(830,96),(838,106),(834,182),(826,206),(1164,206),(1178,222),(1172,430),(1150,446),(880,412),(860,420),(860,700),(520,660),(520,400),(140,374),(124,352)]
def base():return ph('panneau_fleury',290,590,1130)
def a():im=ph('panneau_fleury',290,590,1130);et(im,'TON VILLAGE',390,615,600,J,N,2);return im
def b():im=ph('panneau_fleury',290,590,1130);echarpe(im,(-60,420),(700,790),120);et(im,'0 HABITANT',720,560,460,R,BL,-2);return im
def c():im=ph('panneau_fleury',330,560,1040);et(im,'TU ES LE MAIRE',450,615,720,(28,52,140),BL,2);return im
def d():im=ph('boulanger',560,560,1360,1.1,1.25);et(im,'0 HABITANT',330,110,520,R,BL,2);return im
def e():im=ciel(base());echarpe(im,(-80,470),(760,800),150);et(im,'TON VILLAGE',640,560,620,J,N,-2);return im
def f():im=ciel(base());echarpe(im,(-60,560),(1000,735),170);et(im,'TON VILLAGE',420,540,560,J,N,2);return im
def g():im=ciel(base());et(im,'TON VILLAGE',390,590,640,J,N,2);return im
def h():im=ciel(base());ImageDraw.Draw(im).line(PAN+PAN[:1],fill=(255,0,255),width=2);return im
def i():im=ciel(base());echarpe(im,(-90,420),(800,880),165);et(im,'TON VILLAGE',700,538,740,J,N,-2);return im
def j():im=ciel(base());echarpe(im,(-90,500),(1100,790),165);et(im,'TON VILLAGE',690,550,690,J,N,2);return im
def k():im=ciel(base());echarpe(im,(-90,420),(800,880),165);et(im,'0 HABITANT',700,538,710,R,BL,-2);return im
def l():im=ciel(ph('panneau_fleury',330,560,1040)) if 0 else ciel(base());echarpe(im,(-90,420),(800,880),165);et(im,'À TOI !',690,556,500,J,N,-2);return im
def serre(x,y,L):   # recadrage plus serré de la base au ciel bleu, panneau énorme
    im=ciel(base());return im.crop((x,y,x+L,y+int(L*9/16))).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,40,2))
def trait(im,x0,y0,x1,y1,c=R,e=13):   # cercle au feutre
    import math
    o=Image.new('RGBA',(W*2,H*2),(0,0,0,0));d=ImageDraw.Draw(o);cx,cy,a,b=(x0+x1),(y0+y1),(x1-x0),(y1-y0);P=[]
    for k in range(0,395,3):
        t=math.radians(k-110);f=1+.00035*k;P.append((cx+a*f*math.cos(t)+b*.0,cy+b*f*math.sin(t)+a*.10*math.cos(t)))
    d.line(P,fill=c+(255,),width=e*2,joint='curve');o=o.resize((W,H),Image.LANCZOS);im.paste(o,(0,0),o)
def m():im=serre(96,90,1090);trait(im,405,212,962,330);et(im,'TON VILLAGE',520,560,760,BL,N,-2);return im
def n():im=serre(96,90,1090);et(im,'TON VILLAGE',520,560,760,BL,N,-2);return im
def o():im=serre(96,60,1090);trait(im,405,247,962,365);et(im,'À TOI !',330,600,420,BL,N,-2);return im
def q():im=serre(96,90,1090);trait(im,405,212,962,330);et(im,'MAIRE DE QUI ?',520,560,800,BL,N,-2);return im
def surligne(im,P,c=(255,214,40)):   # feutre jaune par-dessus le vrai texte, qui reste intact
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon(P,fill=255);m=m.filter(ImageFilter.GaussianBlur(1.5));A=np.asarray(im).astype(float);k=np.asarray(m)[...,None]/255.
    im.paste(Image.fromarray((A*(1-k)+np.minimum(A*1.12,255)*np.array(c)/255*k).astype(np.uint8)))
SUR=[(388,206),(985,262),(980,338),(384,284)]
def r():im=serre(96,90,1090);surligne(im,SUR);et(im,'MAIRE',400,478,420,BL,N,-2);et(im,'DE QUI ?',650,612,560,R,BL,-2);return im
def s():im=serre(96,90,1090);surligne(im,SUR);et(im,'MAIRE DE QUI ?',620,508,960,R,BL,-2);return im
def t():im=serre(96,90,1090);surligne(im,SUR);et(im,'MAIRE DE QUI ?',640,530,980,BL,N,-2);return im
def u():im=serre(96,90,1090);surligne(im,SUR);et(im,'TON VILLAGE',620,512,900,R,BL,-2);return im
def panneau(w):   # le vrai panneau détouré, avec son poteau
    b=ph('panneau_fleury',290,590,1130,1.25,1.1,1.1);P=[(126,122),(140,113),(546,153),(534,140),(534,92),(552,64),(566,58),(826,88),(834,100),(828,170),(820,180),(1152,206),(1166,218),(1160,400),(1146,424),(1110,436),(880,414),(150,368),(124,356),(116,336)]
    m=Image.new('L',(W*3,H*3),0);ImageDraw.Draw(m).polygon([(x*3,y*3) for x,y in P],fill=255);m=m.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8));b.putalpha(m)
    q=Image.open('photos/panneau_fleury.jpg').convert('RGB').crop((852,1230,892,1640)).resize((50,420),Image.LANCZOS).convert('RGBA');f=Image.new('RGBA',(W,H),(0,0,0,0));f.paste(q,(649,392));f.alpha_composite(b);b=f
    return b.resize((w,int(w*H/W)),Image.LANCZOS)
def fond(n,x0,y0,L,br=1.0):
    im=Image.open(f'photos/{n}.jpg').convert('L').crop((x0,y0,x0+L,y0+int(L*9/16))).resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.1))
    g=np.asarray(im)/255.;g=np.clip((g-.12)/.78,0,1)**(1/br);a,b=np.array((34,26,24)),np.array((244,226,196));return Image.fromarray((a+(b-a)*g[...,None]).astype(np.uint8))
def pose(im,k,x,y):
    o=Image.new('RGBA',k.size,(0,0,0,0));o.putalpha(k.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.7)));im.paste(o,(x+10,y+16),o);im.paste(k,(x,y),k)
def v():im=fond('ruines_1916',28,850,1225);pose(im,panneau(1400),-90,-55);et(im,'MAIRE DE QUI ?',370,606,640,R,BL,-2);return im
def w():im=fond('fleury_1916',100,140,1480);pose(im,panneau(1400),-90,-55);et(im,'MAIRE DE QUI ?',370,606,640,R,BL,-2);return im
def x():im=fond('ruines_1916',28,850,1225);k=panneau(1400);pose(im,k,-90,-55);return im
def y():im=fond('ruines_1916',28,850,1225);pose(im,panneau(1400),-90,-55);et(im,'À TOI ?',250,600,380,R,BL,-2);return im
def z():im=fond('ruines_1916',28,850,1225);pose(im,panneau(1400),-90,-55);et(im,'MAIRE DE QUI ?',395,600,690,R,BL,-2);return im
def ech(w,rot=0,flip=False,br=1.12):
    k=Image.open('photos/echarpe.png');a=k.split()[3];r=ImageEnhance.Color(ImageEnhance.Brightness(k.convert('RGB')).enhance(br)).enhance(1.1);r.putalpha(a)
    if flip:r=r.transpose(Image.FLIP_LEFT_RIGHT)
    r=r.resize((w,int(w*r.height/r.width)),Image.LANCZOS);return r.rotate(rot,resample=Image.BICUBIC,expand=True) if rot else r
RU=lambda:fond('ruines_1916',28,850,1225)
def A():im=RU();pose(im,panneau(1400),-90,-55);pose(im,ech(720),565,362);et(im,'MAIRE DE QUI ?',330,612,600,R,BL,-2);return im
def B():im=RU();pose(im,panneau(1330),-95,-60);pose(im,ech(820,4),530,300);et(im,'MAIRE DE QUI ?',330,612,600,R,BL,-2);return im
def C():im=RU();pose(im,panneau(1270),-112,-50);pose(im,ech(930,62),800,-262);et(im,'MAIRE DE QUI ?',350,600,620,R,BL,-2);return im
def D():im=RU();pose(im,panneau(1400),-90,-55);pose(im,ech(860,20),560,220);et(im,'MAIRE DE QUI ?',330,612,600,R,BL,-2);return im
def porte(im,k,x,y):   # ombre large + ombre de contact, tissu un peu adouci et réchauffé
    a=k.split()[3];r=ImageEnhance.Color(k.convert('RGB')).enhance(.88);q=np.asarray(r).astype(float)*np.array((1.0,.965,.90));r=Image.fromarray(q.clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.5))
    for dx,dy,b,f in((-16,26,16,.6),(-5,8,4,.75)):
        o=Image.new('RGBA',k.size,(14,8,6,0));o.putalpha(a.filter(ImageFilter.GaussianBlur(b)).point(lambda v,f=f:int(v*f)));im.paste(o,(x+dx,y+dy),o)
    im.paste(r,(x,y),a)
def E1():im=RU();pose(im,panneau(1250),-112,-46);porte(im,ech(1000,80),760,-330);et(im,'MAIRE DE QUI ?',350,604,660,R,BL,-2);return im
def E2():im=RU();pose(im,panneau(1210),-106,-40);porte(im,ech(1120,70),660,-420);et(im,'MAIRE DE QUI ?',350,600,660,R,BL,-2);return im
def E3():im=RU();pose(im,panneau(1270),-112,-50);porte(im,ech(1000,97),800,-330);et(im,'MAIRE DE QUI ?',350,604,660,R,BL,-2);return im
def E4():im=RU();pose(im,panneau(1210),-106,-40);porte(im,ech(1120,84,True),700,-420);et(im,'MAIRE DE QUI ?',350,600,660,R,BL,-2);return im
def F1():im=RU();pose(im,panneau(1235),-112,-44);porte(im,ech(1000,93),850,-395);et(im,'MAIRE DE QUI ?',362,600,680,R,BL,-2);return im
def F2():im=RU();pose(im,panneau(1235),-112,-44);porte(im,ech(1050,82),812,-420);et(im,'MAIRE DE QUI ?',362,600,680,R,BL,-2);return im
def G1():im=RU();pose(im,panneau(1190),-112,-30);porte(im,ech(1000,93),882,-385);et(im,'MAIRE DE QUI ?',362,600,680,R,BL,-2);return im
def G2():im=RU();pose(im,panneau(1190),-112,-30);porte(im,ech(960,86),872,-345);et(im,'MAIRE DE QUI ?',362,600,680,R,BL,-2);return im
L=[]
for nom in ('G1','G2'):
    im=globals()[nom]();im.save(f'{O}/m_{nom}.jpg',quality=92);L.append(im)
S=Image.new('RGB',(1300,850),'#181818')
for i,im in enumerate(L):S.paste(im.resize((640,360)),(5+650*(i%2),5+370*(i//2)));S.paste(im.resize((168,94),Image.LANCZOS),(5+i*190,750))
S.save(O+'/m.jpg')
