# Globe à partir de la vraie image satellite NASA Blue Marble (décembre 2004, domaine public)
import cv2,numpy as np,sys
src,out,lon0,lat0,R,cx,cy=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:])
K=1.5;W,H=1920,1080;im=cv2.imread(src);h,w=im.shape[:2]
y,x=np.mgrid[0:H,0:W].astype(np.float32);x=(x/K-cx)/R;y=-(y/K-cy)/R;r2=x*x+y*y;z=np.sqrt(np.clip(1-r2,0,1));a,b=np.radians(lat0),np.radians(lon0)
lat=np.arcsin(np.clip(y*np.cos(a)+z*np.sin(a),-1,1));lon=b+np.arctan2(x,z*np.cos(a)-y*np.sin(a));lon=(np.degrees(lon)+180)%360
g=cv2.remap(im,(lon/360*w).astype(np.float32),((90-np.degrees(lat))/180*h).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP).astype(np.float32)
g=255*(g/255)**.5; g*=np.array([1.12,1.22,.95]); m=g.mean(2,keepdims=True); g=m+(g-m)*1.3
g*=(.45+.55*z[...,None]**.55)
fond=np.array([44,18,8],np.float32)+np.zeros_like(g); r=np.sqrt(r2); halo=np.exp(-np.clip(r-1,0,9)*16)[...,None]*np.array([255,170,70])*.85; fond+=halo
al=np.clip((1-r)*R*K,0,1)[...,None]; rim=np.exp(-np.clip(1-r,0,1)*22)[...,None]*np.array([255,190,110])*.55
cv2.imwrite(out,np.clip((g+rim)*al+fond*(1-al),0,255).astype(np.uint8),[1,94])
