import cv2,numpy as np
im=cv2.imread('source_mixkit_47406.png');h,w=im.shape[:2];im=cv2.copyMakeBorder(im,0,40,0,0,cv2.BORDER_REPLICATE)
m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8);e=((640,407),(800,640),20)
cv2.ellipse(m,(e[0],(840,680),20),int(cv2.GC_PR_BGD),-1);cv2.ellipse(m,((640,407),(770,610),20),int(cv2.GC_PR_FGD),-1);cv2.ellipse(m,((640,407),(690,540),20),int(cv2.GC_FGD),-1)
cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
f=((m==1)|(m==3)).astype(np.uint8)*255;f[h:]=0
f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((25,25)));f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((25,25)))
c=max(cv2.findContours(f,0,2)[0],key=cv2.contourArea);hull=cv2.convexHull(c);E=cv2.fitEllipse(hull);print(E)
f[:]=0;cv2.drawContours(f,[c],-1,255,-1)
# ellipse -> cercle de 1000 px (on étire le petit axe)
(cx,cy),(d1,d2),an=E;N=1100;R=500;t=np.deg2rad(an);r=lambda a:np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
A=r(t)@np.diag([2*R/d1,2*R/d2])@r(-t);M=np.c_[A,np.array([N/2,N/2])-A@np.array([cx,cy])]
o=cv2.warpAffine(im,M,(N,N),flags=cv2.INTER_LANCZOS4);a=cv2.warpAffine(f,M,(N,N),flags=cv2.INTER_CUBIC);a=cv2.GaussianBlur(cv2.erode(a,np.ones((5,5))),(0,0),1.6)
o=cv2.addWeighted(o,1.35,cv2.GaussianBlur(o,(0,0),2.2),-.35,0)
hs=cv2.cvtColor(o,cv2.COLOR_BGR2HSV).astype(float);hs[...,1]*=1.12;hs[...,2]=255*(hs[...,2]/255)**.84;o=cv2.cvtColor(np.clip(hs,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)
cv2.imwrite('pizza.png',np.dstack([o,a]))
