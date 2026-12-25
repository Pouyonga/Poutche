import cv2,numpy as np
i=cv2.imread('re/mains.jpg');i=cv2.resize(i,(1333,int(i.shape[0]*1333/i.shape[1])),interpolation=cv2.INTER_AREA);H,W=i.shape[:2]
L=cv2.cvtColor(i.astype(np.float32)/255,cv2.COLOR_BGR2LAB);G=cv2.GaussianBlur(L,(0,0),1.3)
yy,xx=np.mgrid[0:H,0:W];X=xx/W-.5;Y=yy/H-.5;B=np.dstack([X*0+1,X,Y,X*Y,X*X,Y*Y,X**3,Y**3,X*X*Y,X*Y*Y])
s=np.zeros((H,W),bool);s[250:440,:]=1;s[440:600,:500]=1;s[640:850,120:280]=1;s[560:610,980:]=1;s[1120:1900,800:]=1;s[1500:1900,480:680]=1
D=0
for c in range(3):
    k=np.linalg.lstsq(B[s][::20],G[...,c][s][::20],rcond=None)[0];D=D+((G[...,c]-B@k)*(1 if c==0 else 1.6))**2
D=np.sqrt(D);print(np.percentile(D[s],[50,95,99.5]))
A=np.clip((D-6)/6,0,1);M=(A>.5).astype(np.uint8)
n,l,t,_=cv2.connectedComponentsWithStats(M);K=np.isin(l,[k for k in range(1,n) if t[k,4]>6000]).astype(np.uint8)
K=cv2.morphologyEx(K,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)));n,l,t,_=cv2.connectedComponentsWithStats(1-K)
for k in range(1,n):
    if t[k,4]<5000:K[l==k]=1
K=cv2.morphologyEx(K,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(5,5)))
A=cv2.GaussianBlur(cv2.erode(K,np.ones((3,3))).astype(np.float32),(0,0),1.0)
o=np.dstack([i,(A*255).astype(np.uint8)])[455:1765];cv2.imwrite('re/mains.png',o)
