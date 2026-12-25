import cv2,numpy as np
from PIL import Image,ImageFilter,ImageEnhance,ImageDraw
W,H=1280,720
# --- mains : fond gris uni retiré par sa couleur
i=cv2.imread('re/mains.jpg');print(i.shape);i=cv2.resize(i,(1333,int(i.shape[0]*1333/i.shape[1])),interpolation=cv2.INTER_AREA)[455:1765];h=cv2.cvtColor(i,cv2.COLOR_BGR2LAB).astype(float)
g=cv2.GaussianBlur(h,(0,0),1.2);chroma=np.hypot(g[...,1]-128,g[...,2]-131);L=g[...,0]
sk=np.clip((chroma-7)/5,0,1);dk=np.clip((74-L)/18,0,1);A=np.maximum(sk,dk)
B=(A>.5).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(B);keep=np.isin(l,[k for k in range(1,n) if s[k,4]>4000]).astype(np.uint8)
n,l,s,_=cv2.connectedComponentsWithStats(1-keep)
for k in range(1,n):
    if s[k,4]<9000:keep[l==k]=1
near=cv2.dilate(keep,np.ones((5,5)));A=np.where(cv2.erode(keep,np.ones((5,5)))>0,1,A)*near
np.save('re/mA.npy',A);cv2.imwrite('re/mains.png',np.dstack([i,(A*255).astype(np.uint8)]))
# --- cartouche : contour du dessous fixé à la main
h=cv2.imread('re/hp.png',-1);P=np.int32([(55,425),(112,492),(188,603),(255,650),(352,735),(384,741),(560,578),(715,444),(700,440),(712,200),(690,0),(0,0),(0,425)])+[930,500]
m=np.zeros(h.shape[:2],np.uint8);cv2.fillPoly(m,[P],255);h[...,3]=np.minimum(h[...,3],cv2.GaussianBlur(m,(0,0),1));cv2.imwrite('re/hp2.png',h)
