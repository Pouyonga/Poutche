# Animations sur vraies photos aériennes IGN : python3 anim/aerien.py nom… [--image 0.5 1 …]  -> assets/a_nom.mp4
import sys,json,math,subprocess,random,os,functools,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(2);W,H,FPS=1920,1080,30;ICI=os.path.dirname(os.path.abspath(__file__))+'/..';POL=ICI+'/../../fabrique/polices/Bricolage-Condense.ttf'
PAP=(251,243,226);ENC=(42,37,35);ROU=(226,69,47);AMB=(240,190,85);BLE=(51,70,95);VER=(46,120,82);BLA=(255,255,255)
cl=lambda v,a=0.,b=1.:max(a,min(b,v));io=lambda p:(lambda p:4*p**3 if p<.5 else 1-(-2*p+2)**3/2)(cl(p));eo=lambda p:1-(1-cl(p))**3;pr=lambda t,a,d:cl((t-a)/d);L=lambda a,b,p:a+(b-a)*p
def grade(im,sat=1.25,g=.82,c=1.06):
    f=(im.astype(np.float32)/255)**g;m=f.mean(2,keepdims=True);return np.clip(((m+(f-m)*sat)-.5)*c+.5,0,1).__mul__(255).astype(np.uint8)
@functools.lru_cache(None)
def I(n):
    im=cv2.imread(f'{ICI}/photos/ign/{n}.jpg');return grade(im) if not n.endswith('_v') and n!='em' else (grade(im,1,.9,1.25) if n!='em' else im)
def cam(im,x,y,z):   # x,y : pixel de l'image au centre ; z : pixels écran par pixel image
    h,w=im.shape[:2];z=max(z,W/w,H/h);x=cl(x,W/2/z,w-W/2/z);y=cl(y,H/2/z,h-H/2/z);M=np.float32([[z,0,W/2-x*z],[0,z,H/2-y*z]])
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if z<.6 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),lambda a,b:(a*z+M[0,2],b*z+M[1,2])
def reduit(im,z):   # évite le scintillement quand on dézoome
    k=1
    while z*k*2<=1.02 and k<8:k*=2
    return k
@functools.lru_cache(None)
def Ip(n,k):return I(n) if k==1 else cv2.resize(I(n),None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA)
def vue(n,x,y,z):
    k=1
    while z*k*2<=1.02 and k<8:k*=2
    im,f=cam(Ip(n,k),x/k,y/k,z*k);return im,lambda a,b:f(a/k,b/k)
@functools.lru_cache(None)
def etq(t,s,bg=PAP,c=ENC,r=-1.5):   # étiquette papier déchiré
    f=ImageFont.truetype(POL,s);g=random.Random(len(t)*7+s);w=f.getlength(t)+s*.5;h=s*1.2;m=40;im=Image.new('RGBA',(int(w)+80,int(h)+80),(0,0,0,0))
    def bord(j,d):
        P=[]
        for (x0,y0),(x1,y1) in (((0,0),(w,0)),((w,0),(w,h)),((w,h),(0,h)),((0,h),(0,0))):
            n=max(2,int(math.hypot(x1-x0,y1-y0)/20));P+=[(m+x0+(x1-x0)*i/n+g.uniform(-j,j)+(d if x0+x1>w else -d)*(y0!=y1),m+y0+(y1-y0)*i/n+g.uniform(-j,j)+(d if y0+y1>h else -d)*(x0!=x1)) for i in range(n)]
        return P
    B=bord(3.5,3);o=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(o).polygon([(x+5,y+9) for x,y in B],fill=(10,8,5,190));im.alpha_composite(o.filter(ImageFilter.GaussianBlur(8)))
    d=ImageDraw.Draw(im);d.polygon(B,fill=(255,250,238,255));d.polygon(bord(3,-1),fill=bg+(255,));d.text((m+w/2,m+h*.5),t,font=f,fill=c+(255,),anchor='mm');im=im.rotate(-r,resample=Image.BICUBIC,expand=True)
    return np.array(im)[...,[2,1,0,3]]
def colle(F,im,x,y,a=1,z=1):
    if a<=0:return
    if abs(z-1)>.004:im=cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC)
    h,w=im.shape[:2];X,Y=int(round(x-w/2)),int(round(y-h/2));x0,y0,x1,y1=max(0,X),max(0,Y),min(W,X+w),min(H,Y+h)
    if x1<=x0 or y1<=y0:return
    s=im[y0-Y:y1-Y,x0-X:x1-X].astype(np.float32);al=s[...,3:]/255*a;R=F[y0:y1,x0:x1];R[:]=(R*(1-al)+s[...,:3]*al).astype(np.uint8)
def E(F,t,at,x,y,txt,s=110,bg=PAP,c=ENC,r=-1.5,out=1e9):
    if t<at or t>=out:return
    q=int((t-at)*12);colle(F,etq(txt,s,bg,c,r),x,y,1,(1.22,1.08,.97)[q] if q<3 else 1)
def trait(F,P,c,w=10,p=1,tirets=0):   # ligne qui se dessine
    P=np.float32(P);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];T=d[-1]*cl(p)
    if T<=2:return
    def pt(u):return np.array([np.interp(u,d,P[:,0]),np.interp(u,d,P[:,1])])
    S=[(u,min(T,u+tirets*.6)) for u in np.arange(0,T,tirets)] if tirets else [(0,T)]
    for col,ww in(((20,20,20),w+8),(c[::-1],w)):
        for a,b in S:
            Q=np.array([pt(u) for u in np.linspace(a,b,max(2,int((b-a)/8)))]);cv2.polylines(F,[np.int32(Q*16)],False,col,ww,cv2.LINE_AA,4)
def rond(F,x,y,r,c,w=-1):cv2.circle(F,(int(x*16),int(y*16)),int(r*16),c[::-1],w,cv2.LINE_AA,4)
def note(F,t='Photos aériennes : IGN'):
    k=etq_note(t);h,w=k.shape[:2];colle(F,k,W-28-w/2,H-28-h/2)
@functools.lru_cache(None)
def etq_note(t):
    f=ImageFont.truetype(POL,30);w=int(f.getlength(t))+32;im=Image.new('RGBA',(w,46),(12,16,20,190));ImageDraw.Draw(im).text((w/2,24),t,font=f,fill=(243,236,222,255),anchor='mm');return np.array(im)[...,[2,1,0,3]]
def rideau(a,b,p,ligne=True):   # b remplace a de gauche à droite
    x=int(W*io(p));o=a.copy();o[:,:x]=b[:,:x]
    if ligne and 0<p<1:cv2.rectangle(o,(x-5,0),(x+5,H),(255,255,255),-1)
    return o
@functools.lru_cache(None)
def maison():
    k=Image.new('RGBA',(360,360),(0,0,0,0));s=Image.new('RGBA',k.size,(0,0,0,0));f=[(70,170),(290,170),(290,310),(70,310)];t=[(42,182),(180,52),(318,182)];d=ImageDraw.Draw(s)
    for q in(f,t):d.polygon([(x+8,y+14) for x,y in q],fill=(0,0,0,170))
    k.alpha_composite(s.filter(ImageFilter.GaussianBlur(9)));d=ImageDraw.Draw(k);d.polygon(f,fill=(255,250,238,255));d.polygon([(78,176),(282,176),(282,302),(78,302)],fill=PAP+(255,));d.rectangle((228,70,262,140),fill=(255,250,238,255));d.polygon(t,fill=(255,250,238,255));d.polygon([(62,176),(180,66),(298,176)],fill=ROU+(255,));d.rectangle((158,222,206,302),fill=BLE+(255,));d.rectangle((98,206,138,246),fill=AMB+(255,));d.rectangle((226,206,266,246),fill=AMB+(255,))
    return np.array(k)[...,[2,1,0,3]]
# repères dans la photo de la côte (centre 43,50 N 4,50 E, zoom 13, 6200 x 4100)
def xy(lat,lon,z=13):n=2**z*256;return (lon+180)/360*n,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
_o=xy(43.50,4.50);C=lambda lat,lon:(xy(lat,lon)[0]-_o[0]+3100,xy(lat,lon)[1]-_o[1]+2050)
GM,SM,FOS,VAC=C(43.5585,4.085),C(43.4515,4.4285),C(43.425,4.90),C(43.535,4.59);PA,PB,PC=C(43.505,4.716),C(43.542,4.665),C(43.4535,4.445)
GMv,SMv=(2000,1150),(1920,1250)
exec(open(os.path.dirname(os.path.abspath(__file__))+'/scenes.py').read())
exec(open(os.path.dirname(os.path.abspath(__file__))+'/scenes2.py').read())
if __name__=='__main__':
    P=json.load(open(ICI+'/anim/plan.json'));a=sys.argv[1:];k=a.index('--image') if '--image' in a else None;ts=[float(x) for x in a[k+1:]] if k is not None else None
    for n in (a[:k] if k is not None else a):
        d,e=P[n]['d'],P[n]['e'];f=SC[n]
        if ts is not None:
            os.makedirs(os.environ.get('SORTIE','/tmp/an'),exist_ok=True)
            for q in ts:cv2.imwrite(f"{os.environ.get('SORTIE','/tmp/an')}/{n}_{q}.jpg",f(q*d,d,e))
            continue
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-threads','2',f'{ICI}/assets/a_{n}.mp4'],stdin=subprocess.PIPE)
        for i in range(math.ceil(d*FPS)):p.stdin.write(f(i/FPS,d,e).tobytes())
        p.stdin.close();p.wait();print(n,round(d,1))
