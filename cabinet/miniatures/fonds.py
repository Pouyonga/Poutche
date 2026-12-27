# Prépare les fonds : tôle recolorée en bleu nuit (permis) et casier ouvert (Perrier). Vraies photos, montage simple.
import cv2,numpy as np,os
S=os.path.dirname(os.path.abspath(__file__))+'/sources/'
# 1. permis : arrière de voiture, orange -> bleu nuit, feu rouge gardé
i=cv2.imread(S+'clio_orange.jpg')
m=np.zeros(i.shape[:2],np.uint8)
cv2.fillPoly(m,[np.array([(500+x,380+y) for x,y in [(166,192),(205,178),(285,152),(420,139),(520,141),(549,163),(528,228),(468,245),(350,254),(292,234)]])],255)
m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]/255.
h=cv2.cvtColor(i,cv2.COLOR_BGR2HSV).astype(np.float32);n=h.copy()
body=(((h[...,0]<24)|(h[...,0]>172))&(h[...,1]>45)).astype(np.float32);body=cv2.GaussianBlur(body,(0,0),1.5)
n[...,0]=109;n[...,1]=np.clip(h[...,1]*.85,0,225);n[...,2]=np.clip((h[...,2]/255)**2.0*175,0,255)
n=cv2.cvtColor(n.astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
o=i*(1-body[...,None])*.75+n*body[...,None]
o=o*(1-m)+np.clip(i*1.35,0,255)*m
cv2.imwrite(S+'tole_nuit.jpg',o.clip(0,255).astype(np.uint8)[100:1100,0:1700],[1,90])
# 2. Perrier : casier ouvert
c=cv2.imread(S+'casiers.jpg');W,H=1280,720
def warp(src,dst):
    return cv2.warpPerspective(c,cv2.getPerspectiveTransform(np.float32(src),np.float32(dst)),(W,H),flags=cv2.INTER_CUBIC)
D=[(93,46),(242,53),(278,426),(133,448)]      # porte 1
D2=[(273,62),(408,64),(430,398),(306,418)]    # porte 2
def paste(bg,src,dst,g=1.,b=0):
    im=warp(src,dst);k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[np.int32(dst)],255);k=cv2.GaussianBlur(k,(0,0),1)[...,None]/255.
    if b:im=cv2.GaussianBlur(im,(0,0),b)
    return bg*(1-k)+np.clip(im*g,0,255)*k
bg=np.full((H,W,3),(150,150,146),np.float32)             # montants en métal
bg*=np.linspace(.6,.45,W)[None,:,None]
bg=paste(bg,D2,[(700,-60),(1075,-60),(1075,760),(700,760)],.72)
bg=paste(bg,D2,[(1110,-60),(1485,-60),(1485,760),(1110,760)],.5)
y,x=np.mgrid[0:H,0:W].astype(np.float32)
g=np.exp(-(((x-420)/190)**2+((y-330)/330)**2))[...,None]
inn=np.array([22,30,14],np.float32)+g*np.array([95,215,150],np.float32)   # lumière verte dans le casier
k=((x>190)&(x<664)).astype(np.float32)[...,None]
bg=bg*(1-k)+inn*k
bg[:,664:672]*=.35
bg=paste(bg,D,[(190,-20),(-70,-190),(-70,910),(190,740)],.9)   # porte ouverte vers nous, à gauche
bg[:,186:194]*=.4
cv2.imwrite(S+'casier_ouvert.jpg',bg.clip(0,255).astype(np.uint8),[1,92])
# 3. grain de carton calculé (aucune photo)
r=np.random.default_rng(3);t=np.zeros((700,820),np.float32)
for s,a in [(1,6),(5,18),(22,40)]:t+=cv2.GaussianBlur(r.normal(0,1,t.shape).astype(np.float32),(0,0),s)*a
cv2.imwrite(S+'grain_carton.jpg',(243+t).clip(225,255).astype(np.uint8),[1,88])
