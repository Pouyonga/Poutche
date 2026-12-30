# oiseau.png : l'oiseau de laiton (Cleveland Museum of Art, 1938.5, CC0) détouré et éclairci, sans rien redessiner
import cv2,numpy as np,os
D=os.path.dirname(os.path.abspath(__file__))
c=cv2.imread(D+'/../photos/oiseau.jpg')[120:1720,640:1760];H,W=c.shape[:2]
g=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY).astype(np.float32);det=np.abs(g-cv2.GaussianBlur(g,(0,0),6));v=cv2.GaussianBlur(det,(0,0),7)
m=np.full((H,W),cv2.GC_PR_BGD,np.uint8);m[v>4]=cv2.GC_PR_FGD;m[v>9]=cv2.GC_FGD;m[v<1.2]=cv2.GC_BGD
cv2.grabCut(c,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
def gros(a,bouche=9000):   # garde l'objet, bouche les petits trous
    n,l,s,_=cv2.connectedComponentsWithStats(a);a=np.where(l==1+s[1:,4].argmax(),255,0).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(255-a)
    for k in range(1,n):
        if s[k,4]<bouche:a[l==k]=255
    return a
a=gros(np.where((m==1)|(m==3),255,0).astype(np.uint8))
sm=cv2.GaussianBlur(np.abs(g-cv2.GaussianBlur(g,(0,0),2.5)),(0,0),2.2)<1.6
dedans=cv2.erode(a,np.ones((17,17)))>0
a[sm&~dedans]=0
# bas des ailes : le fond gris clair et lisse resté entre les plumes
yy=np.arange(H)[:,None]*np.ones((1,W));bas=(yy>1010)&(yy<1300)&(g>62)&(cv2.GaussianBlur(det,(0,0),3)<5);a[bas]=0
a=cv2.morphologyEx(a,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(7,7)));a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)))
a=gros(a,1500);a=cv2.erode(a,cv2.getStructuringElement(2,(5,5)));a=cv2.GaussianBlur(a,(0,0),1.6)
f=c.astype(np.float32)/255;L=f.mean(2);t=np.clip((L-.07)/.42,0,1)**.62
b=np.zeros((H,W),np.float32);cv2.fillPoly(b,[np.array([[548,88],[590,84],[606,200],[618,330],[620,440],[606,452],[592,400],[560,300],[534,200],[532,140]])],1.)
b1=cv2.GaussianBlur(b,(0,0),5);aut=np.zeros((H,W),np.float32);aut[60:520,440:700]=1;aut=cv2.GaussianBlur(aut,(0,0),40)
t=np.clip(t*(1-.22*aut*(1-b1))+.2*b1,0,1)
r=np.stack([np.interp(t,[0,.35,.7,1],q) for q in([.03,.10,.36,.80],[.05,.29,.66,.95],[.10,.52,.90,1])],-1)
r=.6*r+.4*np.clip(f*2.5,0,1)
cv2.imwrite(D+'/oiseau.png',np.dstack([np.clip(r*255,0,255).astype(np.uint8),a]))
