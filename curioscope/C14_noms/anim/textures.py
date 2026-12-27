# fond indigo teint à la main + cavalier de bronze détouré (Cleveland Museum of Art, 1975.1008, CC0)
import numpy as np,cv2,sys
r=np.random.default_rng(7);H,W=1080,1920
def bruit(s,o=5,g=.55):
    a=np.zeros((H,W),np.float32);k=1
    for i in range(o):
        n=max(2,int(s*2**i));a+=k*cv2.resize(r.random((max(2,n*9//16+1),n)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);k*=g
    return (a-a.min())/(a.max()-a.min())
t=bruit(3);u=bruit(14,4);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
v=.52+.42*(t-.5)+.22*(u-.5)
tr=1+.045*np.sin(xx*np.pi/2.0)*np.sin(yy*np.pi/2.0)+.05*(r.random((H,W))-.5)      # trame
fil=cv2.GaussianBlur(r.random((H,W)).astype(np.float32),(0,0),sigmaX=26,sigmaY=.6);fil=(fil-fil.mean())/fil.std();v+=.02*fil
fil=cv2.GaussianBlur(r.random((H,W)).astype(np.float32),(0,0),sigmaX=.6,sigmaY=26);fil=(fil-fil.mean())/fil.std();v+=.02*fil
m=np.zeros((H,W),np.float32)   # motifs réservés (nœuds) sur les bords haut et bas
for j,y in enumerate((38,H-38)):
    for i in range(17):
        cx=60+i*113+r.normal(0,5);cy=y+r.normal(0,5);d=np.hypot(xx-cx,yy-cy)*(1+.10*np.sin(6*np.arctan2(yy-cy,xx-cx)+r.random()*6))
        for R,l,a in((9,4,.7),(24,4,.55),(38,3,.35)):m=np.maximum(m,a*np.exp(-((d-R)/l)**2)*(.6+.4*u))
v=np.clip(v,0,1)[...,None];A=np.array([92,36,24],np.float32);B=np.array([140,62,48],np.float32)   # BGR
im=(A+(B-A)*v)*tr[...,None];im=im*(1-m[...,None]*.6)+np.array([205,180,165])*m[...,None]*.6
vig=1-.28*np.clip(np.hypot((xx-W/2)/W,(yy-H/2)/H)*1.5-.35,0,1);cv2.imwrite('assets/indigo.jpg',np.clip(im*vig[...,None],0,255).astype(np.uint8),[1,93])
i=cv2.imread(sys.argv[1]);i=cv2.resize(i,None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA);h,w=i.shape[:2]
M=np.full((h,w),cv2.GC_PR_BGD,np.uint8);hs=cv2.cvtColor(i,cv2.COLOR_BGR2HSV);f=(hs[...,1]>75)&(hs[...,2]>60);M[f]=cv2.GC_PR_FGD
M[:int(.13*h)]=0;M[:,:int(.2*w)]=0;M[:,int(.75*w):]=0;M[int(.92*h):]=0
cv2.grabCut(i,M,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);a=np.where((M==1)|(M==3),255,0).astype(np.uint8)
n,L,st,_=cv2.connectedComponentsWithStats(a);a=np.where(L==1+st[1:,4].argmax(),255,0).astype(np.uint8);a=cv2.GaussianBlur(a,(0,0),1.1)
y=np.where(a.max(1)>0)[0];x=np.where(a.max(0)>0)[0];o=np.dstack([np.clip(i*1.25,0,255).astype(np.uint8),a])[y[0]:y[-1],x[0]:x[-1]];cv2.imwrite('assets/cavalier.png',o);print(o.shape)
