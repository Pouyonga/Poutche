# pièces détourées de la miniature : tour (alljengi, Flickr CC BY-SA 2.0), plan de 1860 découpé sur la limite (David Rumsey, domaine public)
import cv2,numpy as np,json,sys
S=sys.argv[1]+'/'
im=cv2.imread(S+'fl_tour.jpg').astype(float);b,g,r=[im[...,i] for i in range(3)]
a=np.clip((38-(b-r))/52,0,1)            # ciel bleu -> transparent, treillis gardé
P=lambda L:np.array([(200+x/4,760+y/4) for x,y in L],np.float32)
h,w=a.shape;M=np.zeros((h,w),np.uint8)
dehors=np.vstack([[(329,205),(349,205),(362,300),(375,470),(388,620),(406,660),(420,745)],P([(990,40),(992,200),(1168,497),(1020,555),(960,555),(940,510),(880,440),(790,372),(650,341),(500,362),(400,410),(330,480),(300,555),(285,530),(150,497),(268,200),(270,60)]),[(255,745),(272,660),(290,620),(303,470),(316,300)]])
cv2.fillPoly(M,[np.round(dehors*16).astype(np.int32)],255,cv2.LINE_AA,4);a*=M/255.
cv2.circle(M:=(a*255).astype(np.uint8),(357,762),12,0,-1);a=M
c=im+ (np.array([95,125,155])-im)*np.clip((b-r)/60,0,1)[...,None]   # reflets bleus réchauffés
c=np.clip((c-118)*1.18+128,0,255)
o=np.dstack([c,a]).astype(np.uint8);ys,xs=np.where(a>40);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]
cv2.imwrite('miniature/tour.png',o);print('tour',o.shape)
A=cv2.imread(S+'A1_plan_1858_deux_murs.jpg',0);B=cv2.imread(S+'A5_plan_1860_20arr.jpg');Bg=cv2.cvtColor(B,cv2.COLOR_BGR2GRAY)
f=.5;s=cv2.SIFT_create(6000);k1,d1=s.detectAndCompute(cv2.resize(A,None,fx=f,fy=f),None);k2,d2=s.detectAndCompute(cv2.resize(Bg,None,fx=f,fy=f),None)
m=[x for x,y in cv2.BFMatcher().knnMatch(d1,d2,2) if x.distance<.72*y.distance]
T,inl=cv2.estimateAffine2D(np.float32([k1[x.queryIdx].pt for x in m])/f,np.float32([k2[x.trainIdx].pt for x in m])/f,ransacReprojThreshold=12);print('calage',len(m),int(inl.sum()))
G=json.load(open('anim/geo.json'));Mx=np.array(json.load(open('anim/plan_geo.json'))['M'])
p=np.array(G['gla']);q=np.c_[p,np.ones(len(p))]@Mx;q=np.c_[q,np.ones(len(q))]@T.T
al=np.zeros(B.shape[:2],np.uint8);cv2.fillPoly(al,[np.round(q*16).astype(np.int32)],255,cv2.LINE_AA,4)
o=np.dstack([B,al]);ys,xs=np.where(al>0);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1];o=cv2.resize(o,None,fx=1400/o.shape[1],fy=1400/o.shape[1],interpolation=cv2.INTER_AREA)
hs=cv2.cvtColor(o[...,:3],cv2.COLOR_BGR2HSV).astype(float);hs[...,1]*=1.75;hs[...,2]=hs[...,2]*1.06;o[...,:3]=cv2.cvtColor(np.clip(hs,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)
cv2.imwrite('miniature/plan.png',o);print('plan',o.shape)
