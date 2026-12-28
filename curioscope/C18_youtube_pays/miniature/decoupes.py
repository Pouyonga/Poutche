# découpes de la miniature : main + téléphone, taxi d'Abidjan, chien blanc seul -> d_*.png   (pip install opencv-python-headless)
import cv2,numpy as np,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def coupe(im,rect,fg=[],bg=[],polyfg=[],n=6,flou=1.1,erode=1):
    m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8);x0,y0,x1,y1=rect;m[y0:y1,x0:x1]=cv2.GC_PR_BGD
    for p in polyfg:cv2.fillPoly(m,[np.array(p)],cv2.GC_PR_FGD)
    for a in fg:cv2.fillPoly(m,[np.array(a)],cv2.GC_FGD)
    for a in bg:cv2.fillPoly(m,[np.array(a)],cv2.GC_BGD)
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),n,cv2.GC_INIT_WITH_MASK)
    a=np.where((m==1)|(m==3),255,0).astype(np.uint8);a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3)));k,l,st,_=cv2.connectedComponentsWithStats(a);a=np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8)
    a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((5,5)))
    if erode:a=cv2.erode(a,np.ones((3,3)),iterations=erode)
    return cv2.GaussianBlur(a,(0,0),flou)
def ecris(n,im,a):cv2.imwrite(n,np.dstack([im,a]))
# main et téléphone
im=cv2.imread('main_tel.jpg');tel=[[454,214],[462,210],[574,210],[584,216],[582,484],[574,494],[464,494],[454,486]]
a=coupe(im,(210,200,630,683),fg=[tel,[[395,330],[440,300],[440,420],[450,500],[400,600],[340,683],[260,683],[330,560],[370,430]]],polyfg=[[[380,300],[450,255],[630,290],[620,480],[520,560],[420,640],[390,683],[225,683],[340,520]]],bg=[[[587,205],[640,205],[640,290],[606,293],[587,300]],[[586,478],[610,470],[620,520],[586,510]],[[416,378],[449,340],[449,384],[424,392]]])
q=np.full(a.shape,255,np.uint8);cv2.fillPoly(q,[np.array([[447,300],[441,320],[432,335],[426,342],[424,360],[420,374],[423,386],[433,379],[447,366]])],0);a=np.minimum(a,cv2.GaussianBlur(q,(0,0),1))
Z=8;b=np.zeros((683*Z,1024*Z),np.uint8);X0,Y0,X1,Y1,R=[v*Z for v in(448.5,208,580,490.5,17)];X0,Y0,X1,Y1,R=map(int,(X0,Y0,X1,Y1,R))
cv2.rectangle(b,(X0+R,Y0),(X1-R,Y1),255,-1);cv2.rectangle(b,(X0,Y0+R),(X1,Y1-R),255,-1);[cv2.circle(b,(u,v),R,255,-1) for u in(X0+R,X1-R) for v in(Y0+R,Y1-R)]
b=cv2.resize(b,(1024,683),interpolation=cv2.INTER_AREA);a[190:300,581:640]=0;a[190:225]=0;a[476:500,566:640]=0;a[:258,:448]=0;a=np.maximum(a,b);ecris('d_main.png',im,a)
# taxi
im=cv2.imread('../assets/ph_abidjan.jpg');print(im.shape)
a=coupe(im,(150,625,1110,1075),fg=[[[330,700],[850,690],[960,860],[1040,900],[1040,1040],[230,1040],[210,900],[300,860]]],polyfg=[[[330,670],[900,665],[980,850],[1060,860],[1068,1075],[170,1075],[190,880]]],flou=1.6,erode=3)
q=np.zeros(im.shape[:2],np.uint8);cv2.ellipse(q,(614,868),(36,24),0,0,360,255,-1);cv2.rectangle(q,(350,940),(405,965),255,-1);cv2.rectangle(q,(425,912),(775,1008),255,-1);im=cv2.inpaint(im,q,5,cv2.INPAINT_TELEA)
q=np.zeros(im.shape[:2],np.float32);cv2.rectangle(q,(468,930),(718,988),1,-1);q=cv2.GaussianBlur(q,(0,0),3)[...,None];im=(im*(1-q)+(np.array([176,150,132])-np.linspace(0,34,im.shape[0]*1)[:,None,None]*0-((np.arange(im.shape[0])-930)/58*30).clip(0,30)[:,None,None]+np.random.default_rng(2).normal(0,5,im.shape[:2])[...,None])*q).astype(np.uint8);ecris('d_taxi.png',im,a)

# le chien blanc seul : le chien roux est remplacé par la neige du fond
im=cv2.imread('chiens_ciel.jpg').astype(np.float32);P=[[608,170],[606,250],[613,262],[614,275],[610,290],[618,304],[624,313],[632,322],[634,335],[631,347],[623,358],[610,368],[596,369],[587,370],[592,382],[594,396],[588,403],[581,409],[577,420],[571,428],[560,432],[545,429],[535,421],[526,408],[521,395],[517,383],[508,381],[495,388],[484,400],[480,425],[481,450],[484,475],[500,500],[560,520],[700,600],[1024,683],[1024,170]]
m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.array(P)],255);m=cv2.GaussianBlur(m,(0,0),1.3)[...,None]/255.
c=np.median(im[:,935:1010],axis=1);c=cv2.GaussianBlur(c[:,None],(1,0),0,sigmaY=6) if 0 else c;k=np.ones(25)/25;c=np.stack([np.convolve(np.pad(c[:,i],12,'edge'),k,'valid') for i in range(3)],1)
g=np.random.default_rng(1).normal(0,1.2,im.shape[:2])[...,None];f=c[:,None,:]+g
cv2.imwrite('chien_seul.jpg',np.clip(im*(1-m)+f*m,0,255).astype(np.uint8),[1,94])

# tête du chien détourée, pour l'écran du téléphone (blancs un peu baissés)
im=cv2.imread('chien_seul.jpg');H=[[400,700],[400,215],[440,196],[466,181],[477,172],[485,146],[489,141],[494,150],[499,166],[510,172],[528,173],[545,180],[560,187],[570,181],[577,169],[583,164],[588,171],[588,192],[591,212],[598,232],[605,247]]+P[2:25]+[[509,386],[499,384],[487,392],[477,404],[474,425],[474,450]]+[[480,700]]
m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.array(H)],255);m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))),(0,0),1.8)
d=im.astype(np.float32)/255;d=np.where(d>.6,.6+(d-.6)*.78,d);cv2.imwrite('d_chien.png',np.dstack([(d*255).astype(np.uint8),m]))

# pelage prolongé derrière la mâchoire (sinon un vide sous le cou)
c=cv2.imread('d_chien.png',cv2.IMREAD_UNCHANGED).astype(np.float32);p=c[330:420,418:478,:3];t=np.tile(np.hstack([p,p[:,::-1]]),(3,2,1))[:220,:140]
f=np.zeros_like(c);f[375:595,430:570,:3]=t;m=np.zeros(c.shape[:2],np.uint8);cv2.fillPoly(m,[np.array([[440,370],[520,378],[545,420],[538,445],[530,470],[440,470]])],255);m=cv2.GaussianBlur(m,(0,0),2).astype(np.float32)
o=np.linspace(.96,.8,60);f[380:440,:,:3]*=o[:,None,None];a=c[...,3:]/255;r=c[...,:3]*a+f[...,:3]*(1-a);cv2.imwrite('d_chien.png',np.dstack([r,np.maximum(c[...,3],m)]).astype(np.uint8))
