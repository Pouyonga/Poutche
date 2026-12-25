import cv2,numpy as np,sys
def cut(f,w,rect,fg=[],bg=[],it=6):
    i=cv2.imread(f);k=w/i.shape[1];i=cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);m=np.full(i.shape[:2],cv2.GC_BGD,np.uint8)
    x,y,X,Y=rect;m[y:Y,x:X]=cv2.GC_PR_FGD
    for p in bg:cv2.fillPoly(m,[np.int32(p)],cv2.GC_BGD)
    for p in fg:cv2.fillPoly(m,[np.int32(p)],cv2.GC_FGD)
    a=np.zeros((1,65));b=a.copy();cv2.grabCut(i,m,None,a,b,it,cv2.GC_INIT_WITH_MASK)
    M=((m==1)|(m==3)).astype(np.uint8);M=cv2.morphologyEx(M,cv2.MORPH_OPEN,np.ones((3,3)));n,l,s,_=cv2.connectedComponentsWithStats(M)
    M=np.isin(l,[k for k in range(1,n) if s[k,4]>1500]).astype(np.uint8);inv,l,s,_=cv2.connectedComponentsWithStats(1-M);
    for k in range(1,inv):
        if s[k,4]<600:M[l==k]=1
    A=cv2.GaussianBlur(cv2.erode(M,np.ones((3,3)))*255,(0,0),1.1);return np.dstack([i,A])
def show(o,c=(0,200,255)):
    a=o[...,3:]/255.;return (o[...,:3]*a+np.array(c)*(1-a)).astype(np.uint8)
h=cut('re/hp.jpg',2000,(960,530,1680,1255),[[(1350,560),(1610,690),(1250,1090),(1000,900)],[(1290,1100),(1600,760),(1620,930),(1320,1220)],[(1010,960),(1230,1110),(1280,1210),(1110,1090)]],[[(1420,1255),(1420,1140),(1680,980),(1680,1255)],[(960,1010),(1090,1120),(1270,1255),(960,1255)]])
m=cut('re/mains.jpg',1333,(0,460,1333,1760),[[(340,735),(770,490),(1050,900),(600,1100)],[(0,900),(120,960),(240,1300),(60,1600),(0,1700)],[(870,670),(1000,690),(1330,950),(1330,1050),(1060,860)],[(520,1170),(640,1170),(560,1290),(380,1400)]])
cv2.imwrite('re/hp.png',h);cv2.imwrite('re/mains.png',m)
s=np.zeros((800,1500,3),np.uint8);a=show(h)[500:1280,930:1710];s[:780,:780]=a;b=cv2.resize(show(m)[440:1780],None,fx=.52,fy=.52);s[:b.shape[0],790:790+b.shape[1]]=b;cv2.imwrite('v.png',s)
