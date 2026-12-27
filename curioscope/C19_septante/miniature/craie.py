# écriture à la craie tracée trait par trait (pas de police) sur la photo de la vraie ardoise. python3 miniature/craie.py sortie.jpg
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
from scipy.ndimage import gaussian_filter,gaussian_filter1d
R=np.random.default_rng(7);Z=2;W,H=1280*Z,720*Z
def spl(P,n=40):   # Catmull-Rom
    P=np.array(P,float);P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3];t=np.linspace(0,1,n,endpoint=False)[:,None]
        o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    return np.vstack([*o,P[-2:-1]])
bruit=lambda s,seed:(lambda a:(a-a.mean())/a.std())(gaussian_filter(np.random.default_rng(seed).standard_normal((H,W)),s))
grain=.65*bruit(1.5,1)+.55*bruit(3.6,2)+.45*bruit(9,3)
def trait(C,P,w,pression=1.,seed=0):
    r=np.random.default_rng(seed);q=spl(P)*Z;d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];L=d[-1];s=np.arange(0,L,1.);X=np.interp(s,d,q[:,0]);Y=np.interp(s,d,q[:,1])
    X+=gaussian_filter1d(r.standard_normal(len(s)),22*Z)*9*Z;Y+=gaussian_filter1d(r.standard_normal(len(s)),22*Z)*9*Z
    tx=gaussian_filter1d(np.gradient(X),6*Z);ty=gaussian_filter1d(np.gradient(Y),6*Z);n=np.hypot(tx,ty)+1e-6;net=n>.62;tx/=n;ty/=n
    lw=np.interp(s,np.arange(0,L+120*Z,60*Z),np.clip(r.standard_normal(len(np.arange(0,L+120*Z,60*Z))),-1.4,1.4))
    desc=np.clip(ty,-1,1)   # les descentes appuient, les montées effleurent
    ww=w*Z*(1+.10*lw+.13*desc);pr=pression*(1+.16*desc+.10*np.roll(lw,60))
    F=int(w*Z*1.5);u=np.linspace(-1,1,F);fib=gaussian_filter1d(r.standard_normal((F,len(s))),26*Z,axis=1);fib/=fib.std();fib=gaussian_filter1d(fib,1.1,axis=0)
    env=1-np.abs(u)**5*.9
    for i in range(F):
        x_=X-ty*u[i]*ww/2+r.standard_normal(len(s))*.7;y_=Y+tx*u[i]*ww/2+r.standard_normal(len(s))*.7
        a=np.clip(x_.astype(int),0,W-1);b=np.clip(y_.astype(int),0,H-1)
        v=1/(1+np.exp(-(1.75*pr*env[i]+.52*fib[i]+.62*grain[b,a]-.68)*4.2))*net
        np.maximum.at(C,(b,a),v)
# --- l'ardoise
base=Image.new('RGB',(W,H),(226,207,166));A=Image.open('assets/x_vraie_ardoise.png');w=1500*Z;A=A.resize((w,round(w*A.height/A.width)),Image.LANCZOS).rotate(1.1,Image.BICUBIC,expand=True)
om=Image.new('L',(W,H),0);p=((W-A.width)//2,(H-A.height)//2+6*Z);om.paste(A.split()[3],p);o2=om.filter(ImageFilter.GaussianBlur(20*Z));base.paste((90,70,40),(0,8*Z),o2.point(lambda v:v*6//10));base.paste(A,p,A)
T=np.array(base).astype(float)
def pose(C,c,al=1.):
    global T;C=gaussian_filter(C,.75)[...,None]*al;T=T*(1-C)+np.array(c,float)*C
BL=(252,250,241)
# --- traces d'un ancien mot effacé
G=np.zeros((H,W));
for k,(a,b) in enumerate([(620,300),(760,310),(900,295),(1040,305)]):trait(G,[(a-60,b-20),(a-10,b-60),(a+30,b),(a-20,b+30),(a+50,b+20)],15,.8,50+k)
G=gaussian_filter(G,(7*Z,26*Z));pose(G,(205,212,225),.34)
G2=np.zeros((H,W))
for k in range(0):trait(G2,[(110+k*30,240+k*58),(500,215+k*62),(860,250+k*55),(1160,225+k*60)],60,.35,70+k)
pose(gaussian_filter(G2,(10*Z,30*Z)),(200,208,222),.10)
# --- l'écriture
C=np.zeros((H,W));w=28
def L(P,s,w=w,p=1.):trait(C,P,w,p,s)
# 70 =
L([(104,146),(150,140),(200,143),(252,137)],1,30);L([(252,137),(228,190),(196,250),(176,318)],2,30);L([(168,232),(200,228),(240,230)],3,24)
L([(372,140),(322,150),(292,205),(300,275),(342,318),(392,300),(418,240),(408,175),(372,140),(345,143)],4,30)
L([(470,214),(515,209),(568,212)],5,28);L([(476,262),(520,259),(572,257)],6,28)
# septante (ligne de base 520, hauteur d'œil 118)
b=520;h=122
L([(70,b-4),(112,b-34),(146,b-92),(158,b-h-22),(168,b-88),(186,b-44),(178,b-8),(146,b+4),(118,b-10)],10)
L([(178,b-12),(222,b-22),(262,b-52),(290,b-92),(280,b-h),(246,b-h+4),(226,b-72),(232,b-24),(264,b+3),(304,b-8),(338,b-42)],11)
L([(338,b-42),(362,b-86),(374,b-h-6),(376,b-60),(372,b+20),(378,b+100)],12,29)
L([(374,b-60),(392,b-104),(428,b-h-4),(462,b-96),(470,b-52),(450,b-8),(414,b+3),(384,b-12)],13)
L([(452,b-10),(492,b-20),(526,b-70),(544,b-138),(550,b-198),(546,b-120),(544,b-50),(558,b-6),(592,b-2),(622,b-26)],14);L([(502,b-132),(546,b-139),(604,b-136)],15,25)
L([(722,b-104),(686,b-h),(648,b-94),(636,b-46),(656,b-4),(692,b-6),(718,b-52),(728,b-h-2),(722,b-50),(734,b-8),(764,b-6),(790,b-36)],16);L([(620,b-26),(640,b-36)],17,20)
L([(788,b-34),(806,b-84),(816,b-h),(820,b-60),(818,b+2)],18);L([(820,b-58),(842,b-104),(872,b-h),(894,b-96),(896,b-46),(904,b-8),(930,b-2),(954,b-24)],19)
L([(952,b-24),(982,b-78),(998,b-140),(1002,b-188),(1000,b-110),(996,b-44),(1012,b-4),(1044,b-2),(1070,b-22)],20);L([(956,b-126),(1000,b-131),(1052,b-140)],21,25)
L([(1068,b-22),(1106,b-44),(1140,b-86),(1136,b-h+2),(1104,b-h+2),(1082,b-78),(1086,b-26),(1116,b+4),(1158,b-6),(1192,b-40)],22)
inc=np.clip(np.linspace(0,1,8),0,1)
pose(gaussian_filter(C,7*Z),(225,228,235),.30);pose(C,BL,.97)
if len(sys.argv)>2:   # la coche rouge du maître
    C2=np.zeros((H,W));trait(C2,[(668,272),(696,295),(720,333)],36,1.15,31);trait(C2,[(720,333),(778,276),(858,230),(962,216)],36,1.15,32)
    pose(gaussian_filter(C2,6*Z),(255,80,60),.25);pose(C2,(255,74,56),.98)
im=Image.fromarray(T.clip(0,255).astype('uint8'))
# --- l'étiquette
f=ImageFont.truetype('../polices/Bricolage-800-etroit.ttf',126*Z);t='FRANCE, 1945';bb=f.getbbox(t);tw,th=bb[2]-bb[0],bb[3]-bb[1]
E=Image.new('RGBA',(tw+64*Z,th+46*Z),(255,212,59,255));ImageDraw.Draw(E).text((32*Z-bb[0],22*Z-bb[1]),t,font=f,fill=(18,21,28,255));E=E.rotate(-2.2,Image.BICUBIC,expand=True)
x,y=1262*Z-E.width,14*Z;ob=Image.new('L',(W,H),0);ob.paste(E.split()[3],(x+4*Z,y+9*Z));im.paste((8,8,14),(0,0),ob.filter(ImageFilter.GaussianBlur(9*Z)).point(lambda v:v*6//10));im.paste(E,(x,y),E)
im.resize((1280,720),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,60,2)).save(sys.argv[1],quality=94)
