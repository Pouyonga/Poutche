# yacht : drapeau et emblème effacés, ville assombrie et adoucie pour détacher la silhouette
from PIL import Image,ImageFilter,ImageDraw
import numpy as np
from scipy import ndimage as nd
I=Image.open('miniature/yb3.jpg').convert('RGB');a=np.asarray(I).astype(float);H,W=a.shape[:2]
q=lambda P:[(250+x/2,80+y/2) for x,y in P]
def pol(P,b=0):
    m=Image.new('L',(W*4,H*4),0);ImageDraw.Draw(m).polygon([(x*4,y*4) for x,y in q(P)],fill=255);return nd.gaussian_filter(np.asarray(m.resize((W,H),Image.LANCZOS))/255.,b)
def bouche(a,M):
    M=M>.02;o=a.copy();idx=nd.distance_transform_edt(M,return_distances=False,return_indices=True);o[M]=a[idx[0],idx[1]][M]
    for _ in range(400):
        g=nd.uniform_filter(o,(3,3,1));o[M]=g[M]
    r=np.random.default_rng(1).normal(0,2.2,a.shape[:2]);o[M]+=r[M][:,None];return o
def copie(P,dx,dy):   # morceau voisin recopié sur le drapeau (décalages en pixels du cadrage ×2)
    global a
    m=pol(P,.8)[...,None];a=a*(1-m)+np.roll(a,(-round(dy/2),-round(dx/2)),(0,1))*m
copie([(890,545),(945,512),(945,622),(905,612),(885,580)],90,0)
copie([(900,606),(945,618),(950,668),(905,668)],-46,-4)
copie([(905,664),(945,664),(945,735),(905,735)],-50,0)
copie([(1002,898),(1050,884),(1078,888),(1104,905),(1106,955),(1040,960),(1004,945)],-72,22)
Y=pol([(0,700),(0,540),(20,500),(85,455),(230,395),(250,345),(340,335),(360,285),(358,215),(385,180),(425,180),(436,150),(436,95),(425,90),(425,78),(455,86),(455,45),(466,45),(466,86),(505,95),(505,108),(470,108),(470,235),(480,240),(485,205),(520,192),(550,205),(560,285),(480,300),(530,375),(670,392),(735,450),(800,505),(800,590),(915,505),(960,508),(925,530),(868,585),(900,610),(958,652),(945,700),(1080,735),(1200,860),(1278,940),(1240,1010),(1060,1115),(900,1105),(700,1060)],1.0)[...,None]
f=nd.gaussian_filter(a,(1.0,1.0,0));g=f.mean(2,keepdims=True);f=(g+(f-g)*.9)*np.array([.84,.88,.95]);y=(a-128)*1.06+134
Image.fromarray((y*Y+f*(1-Y)).clip(0,255).astype('uint8')).save('miniature/yacht_retouche.jpg',quality=95)
