import cv2,numpy as np
from scipy import ndimage as nd
def cut(f,o,t,bg=False):
    im=cv2.imread(f);h,w=im.shape[:2]
    B=cv2.GaussianBlur(im,(3,3),0).astype(float)
    # fond estimé par médiane large
    L=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(float)
    ref=np.array([[np.median(L[0:60,int(w*.55):].reshape(-1,3),0)]])
    d=np.abs(L-ref)@np.array([1,1.5,1.5])
    sure=d>t; e=cv2.Canny(im,40,110)>0
    prob=nd.binary_closing(sure|e,iterations=5);prob=nd.binary_fill_holes(prob)
    lab,n=nd.label(prob);s=nd.sum(prob,lab,range(1,n+1));prob=lab==(1+np.argmax(s))
    m=np.full((h,w),cv2.GC_BGD,np.uint8);m[nd.binary_dilation(prob,iterations=6)]=cv2.GC_PR_BGD;m[prob]=cv2.GC_PR_FGD;m[nd.binary_erosion(prob,iterations=9)]=cv2.GC_FGD
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
    a=(m==1)|(m==3);a=nd.binary_fill_holes(a) if bg else a
    lab,n=nd.label(a);s=nd.sum(a,lab,range(1,n+1));a=lab==(1+np.argmax(s))
    im=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)
    al=cv2.resize(a.astype(np.float32),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);al=cv2.GaussianBlur(al,(0,0),2);al=np.clip((al-.45)*2.6,0,1)
    cv2.imwrite(o,np.dstack([im,(al*255).astype(np.uint8)]))
cut('a.png','A.png',45);cut('a2.png','A2.png',45);cut('b.png','B.png',22);cut('b0.png','B0.png',22)
