# détoure l'écharpe (fond noir) : photos/echarpe.jpg -> photos/echarpe.png
import cv2,numpy as np
g=cv2.imread('photos/echarpe.jpg');h,w=g.shape[:2];H=cv2.cvtColor(g,cv2.COLOR_BGR2HSV);mx=g.max(2).astype(int);mn=g.min(2).astype(int)
sur=((mx-mn>70)&(mx>95))|(mn>120);sur[:265]=0;sur[:,:318]=0
sur=cv2.morphologyEx(sur.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2)))
n,l,s,_=cv2.connectedComponentsWithStats(sur);sur=np.isin(l,[i for i in range(1,n) if s[i,4]>400]).astype(np.uint8)
m=np.full((h,w),cv2.GC_BGD,np.uint8);m[cv2.dilate(sur,np.ones((19,19)))>0]=cv2.GC_PR_BGD;m[cv2.dilate(sur,np.ones((3,3)))>0]=cv2.GC_PR_FGD;m[cv2.erode(sur,np.ones((3,3)))>0]=cv2.GC_FGD
cv2.grabCut(g,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
a=np.isin(m,(1,3)).astype(np.uint8);a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((5,5)))
n,l,s,_=cv2.connectedComponentsWithStats(a);a=(l==1+s[1:,4].argmax()).astype(np.uint8)
n,l,s,_=cv2.connectedComponentsWithStats(1-a)   # petits trous dans le tissu : bouchés (pas ceux des franges)
for i in range(1,n):
    if s[i,4]<9000 and s[i,0]>900:a[l==i]=1
P=[(1140,472),(1000,548),(962,590),(905,598),(850,622),(817,648),(798,678),(799,703),(826,728),(880,750),(960,783),(1010,808),(1080,842),(1150,864),(1228,879),(1275,899),(1330,938),(1420,985),(1500,1019),(1590,1062),(1625,1079),(1919,1079),(1919,800),(1600,640),(1300,560)]   # tissu sombre, contour suivi à la main
cv2.fillPoly(a,[np.array(P,np.int32)],1)
A=cv2.GaussianBlur(a*255,(0,0),1.0);A=np.clip((A.astype(int)-70)*255//185,0,255).astype(np.uint8)
cv2.imwrite('photos/echarpe.png',np.dstack([g,A])[262:,310:])
