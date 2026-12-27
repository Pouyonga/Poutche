# vrai réveil Copal (photo CC BY 2.0, J. J. Bakker) : détourage + seconde version à 14 41 faite avec les chiffres de la photo
import cv2,numpy as np
im=cv2.imread('photos/horloge_copal.jpg');k=im.shape[1]/3840;print(im.shape)
c=im[:,840:2600];E=1500/c.shape[1]   # repères ci-dessous : largeur 1500
K=2;c=cv2.resize(c,None,fx=E*K,fy=E*K,interpolation=cv2.INTER_AREA)
P=lambda L:(np.array(L)*K).astype(np.int32)
gris=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY)
b=c.copy();z=np.zeros(gris.shape,np.uint8);cv2.fillPoly(z,[P([(566,415),(805,475),(765,700),(560,650)])],255)
chif=cv2.dilate(((gris>78)&(z>0)).astype(np.uint8)*255,np.ones((13,13)));b=cv2.inpaint(b,chif,9,cv2.INPAINT_TELEA)
def colle(poly,dx,dy):
    m=np.zeros(gris.shape,np.uint8);cv2.fillPoly(m,[P(poly)],255);m=cv2.GaussianBlur(cv2.dilate(((gris>88)&(m>0)).astype(np.uint8)*255,np.ones((5,5))),(5,5),0)
    M=np.float32([[1,0,dx*K],[0,1,dy*K]]);s=c.shape[1::-1];g=cv2.warpAffine(c,M,s);mm=cv2.warpAffine(m,M,s)[...,None]/255.;b[:]=(g*mm+b*(1-mm)).astype(np.uint8)
colle([(478,398),(548,398),(515,600),(408,560),(428,490)],158,72)
colle([(365,350),(442,362),(405,470),(395,565),(345,545)],352,128)
def fini(q):   # molette du réveil éteinte (elle ressemblait à un troisième chiffre), chiffres éclaircis
    q=q.copy();r=np.zeros(gris.shape,np.uint8);cv2.fillPoly(r,[P([(868,525),(1012,560),(962,850),(812,808)])],255);r=cv2.GaussianBlur(r,(25,25),0)[...,None]/255.
    gr=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,gris.shape).astype(np.float32),(0,0),1.7);gr/=gr.std();src=(np.clip(gr-.7,0,3)**1.5*13)[...,None]*np.array([.45,.6,1.])   # grain brun comme le plastique voisin
    r=cv2.GaussianBlur(r,(61,61),0)[...,None];q=(q*(1-r)+np.clip(np.array([12,9,16])+src,0,255)*r);f=np.zeros(gris.shape,np.uint8);cv2.fillPoly(f,[P([(340,340),(815,470),(770,715),(290,585)])],255)
    l=np.clip((q.max(2)-80)/90,0,1)[...,None]*(cv2.GaussianBlur(f,(9,9),0)[...,None]/255.);l=l**.8
    return np.clip(q*(1-l)+np.array([222,246,255])*l,0,255).astype(np.uint8)
rose=np.median(c[272*K:282*K,960*K:985*K].reshape(-1,3),0)
for q in(c,b):   # éclat de fond blanc au pied du bouton : repris avec le rose du dessus
    v=q[205*K:300*K,1000*K:1075*K];f=((v.min(2)>120)&(v.max(2).astype(int)-v.min(2)<75)).astype(np.float32);f=cv2.GaussianBlur(cv2.dilate(f,np.ones((7,7))),(5,5),0)[...,None];v[:]=(v*(1-f)+rose*f).astype(np.uint8)
c,b=fini(c),fini(b)
m=np.zeros(gris.shape,np.uint8);cv2.fillPoly(m,[P([(0,71),(238,28),(262,33),(1022,270),(1052,246),(1130,178),(1273,216),(1275,236),(1243,331),(1427,388),(1466,510),(1437,648),(1362,882),(1127,1109),(1010,1047),(0,662)])],255,cv2.LINE_AA)
m=cv2.GaussianBlur(cv2.erode(m,np.ones((7,7))),(5,5),0)
for n,q in(('h29',c),('h41',b)): cv2.imwrite(f'miniature/{n}.png',np.dstack([q,m])[:1130*K])
