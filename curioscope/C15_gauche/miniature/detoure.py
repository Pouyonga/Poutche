# Zedel 1912 (Matthew Paul Argall, archive.org/details/1912-zedel, CC BY 4.0) -> ../assets/zedel.png : voiture seule, reflets de passants et plaque effacés
import cv2,numpy as np
im=cv2.imread('zedel.jpg');ox,oy=620,40
P=[(283,150),(320,152),(1068,149),(1100,145),(1137,185),(1200,365),(1207,410),(1183,445),(1197,500),(1199,628),(1246,604),(1222,575),(1240,535),(1262,520),(1248,470),(1250,425),(1290,391),(1340,393),(1363,430),(1347,515),(1380,545),(1386,580),(1372,620),(1345,642),(1343,673),(1300,680),(1250,672),(1241,642),(1200,642),(1197,715),(1280,775),(1332,828),(1400,795),(1560,775),(1650,783),(1760,840),(1850,940),(1878,1010),(1862,1058),(1762,1082),(1793,1180),(1816,1340),(1802,1480),(1742,1590),(1650,1630),(1560,1600),(1470,1530),(1400,1440),(1380,1392),(1290,1405),(1180,1472),(1050,1497),(1035,1508),(965,1525),(920,1497),(876,1490),(880,1535),(830,1550),(735,1512),(735,1640),(715,1780),(660,1845),(615,1857),(560,1810),(480,1650),(430,1490),(405,1330),(400,1225),(300,1235),(290,1263),(262,1222),(195,1125),(185,1105),(140,1110),(110,1060),(92,960),(78,900),(74,862),(30,835),(19,700),(20,598),(92,583),(62,420),(48,372),(20,360),(-25,300),(-25,215),(60,188),(272,180),(268,155)]
m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[np.array([(a+ox,b+oy) for a,b in P],np.int32)],255,cv2.LINE_AA)
b,g,r=[im[...,i].astype(int) for i in range(3)]
# herbe visible à travers les roues et sous la voiture
herbe=((g>r+6)&(g>b+14)&(g>48)).astype(np.uint8)
z=np.zeros_like(m)
for q in([(395,1200),(760,1200),(880,1480),(980,1540),(760,1900),(380,1900)],[(1380,1080),(1830,1080),(1830,1650),(1340,1650),(1340,1395),(1380,1390)],[(90,930),(300,1130),(420,1240),(180,1260)],[(700,1240),(960,1300),(1000,1560),(700,1560)],[(960,1430),(1400,1360),(1400,1560),(960,1560)],[(1200,600),(1250,600),(1250,690),(1190,720)],[(1248,395),(1360,395),(1345,450),(1262,450)],[(1455,1060),(1620,1060),(1620,1120),(1455,1120)]):cv2.fillPoly(z,[np.array([(a+ox,b_+oy) for a,b_ in q],np.int32)],1)
herbe=cv2.dilate(cv2.morphologyEx(herbe*z,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((3,3),np.uint8))
m[herbe>0]=0
# petits morceaux isolés
n,l,s,_=cv2.connectedComponentsWithStats((m>120).astype(np.uint8));m[(l!=1+np.argmax(s[1:,4]))]=0
m=cv2.GaussianBlur(m,(0,0),1.1);m=np.clip((m.astype(int)-60)*1.5,0,255).astype(np.uint8)
# pare-brise : reflets de passants fondus
Q=np.array([(a+ox,c+oy) for a,c in[(700,168),(1060,166),(1160,352),(860,366),(840,300),(760,262)]],np.int32);k=np.zeros_like(m);cv2.fillPoly(k,[Q],255);k=cv2.GaussianBlur(k,(0,0),9)[...,None]/255.
vit=cv2.GaussianBlur(im,(0,0),60).astype(float)*.45+np.array([205,196,170])*.55
f=im*(1-k)+vit*k
# plaque : tout effacer sauf 1912
f=f.astype(np.uint8);pl=np.array([(a+np.where(m>20)[1].min(),c+np.where(m>20)[0].min()) for a,c in[(1012,1194),(1134,1172),(1137,1272),(1048,1292),(1030,1252)]],np.int32);mm=np.zeros(f.shape[:2],np.uint8);cv2.fillPoly(mm,[pl.astype(np.int32)],255)
no=((f.max(2)<150)&(mm>0)).astype(np.uint8);f=cv2.inpaint(f,cv2.dilate(no,np.ones((9,9),np.uint8)),7,cv2.INPAINT_TELEA)   # immatriculation effacée, 1912 gardé
# retouches, en coordonnées de l'image finie : reste de lettre, trous du pneu, chaise derrière la lanterne, bout bleu
Y0,X0=np.where(m>20)[0].min(),np.where(m>20)[1].min();R=lambda P:np.array([(a+X0,c+Y0) for a,c in P],np.int32)
cv2.fillPoly(f,[R([(994,1194),(1136,1171),(1138,1270),(1044,1290),(1016,1230)])],(218,223,221),cv2.LINE_AA)
k=np.zeros_like(m);cv2.fillPoly(k,[R([(520,1440),(645,1480),(742,1500),(738,1630),(690,1700),(640,1706),(590,1650)])],1);t=(k>0)&((m<250)|((f[...,1]>f[...,2]+5)&(f[...,1]>f[...,0]+5)));t=cv2.dilate(t.astype(np.uint8),np.ones((3,3),np.uint8))*k>0;f[t]=(34,36,38);m[t]=255
k=np.zeros_like(m);cv2.fillPoly(k,[R([(735,1120),(1000,1220),(1060,1300),(880,1390),(760,1330)])],1);t=(k>0)&(m<250);f[t]=(24,26,24);m[t]=255
yy,xx=np.mgrid[0:m.shape[0],0:m.shape[1]];xx-=X0;yy-=Y0;q=f.astype(int);nav=(q[...,2]<125)&(q[...,0]>q[...,2]-6)
m[((xx-1329)**2+(yy-303)**2<44**2)&(yy<286)]=0;m[(xx>1255)&(xx<1400)&(yy>240)&(yy<382)&((xx<1291)|(xx>1366))&nav]=0;m[(xx>1366)&(xx<1376)&(yy>300)&(yy<372)]=0
cv2.fillPoly(m,[R([(1862,925),(1904,868),(1910,1000),(1850,1000)])],0);cv2.fillPoly(m,[R([(1160,30),(1150,60),(1218,200),(1228,200),(1200,60)])],0)
o=np.dstack([f,m]);ys,xs=np.where(m>20);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1];cv2.imwrite('../assets/zedel.png',o);print(o.shape)
