import cv2,numpy as np,math,json
im=cv2.imread('globe/package/example/img/earth-blue-marble.jpg');H,W=im.shape[:2]
w,h=2560,1440;lo0,lo1=-136,20;k=w/math.radians(lo1-lo0);Y=lambda la:math.log(math.tan(math.pi/4+math.radians(la)/2));top=Y(68.6)
X,V=np.meshgrid(np.arange(w),np.arange(h));lon=lo0+X/w*(lo1-lo0);lat=np.degrees(2*np.arctan(np.exp(top-V/k))-np.pi/2)
cv2.imwrite('carte.png',cv2.remap(im,((lon+180)/360*W).astype(np.float32),((90-lat)/180*H).astype(np.float32),cv2.INTER_CUBIC))
p=lambda lo,la:((lo-lo0)/(lo1-lo0)*1280,(top-Y(la))*k/2)
def v(lo,la):lo,la=map(math.radians,(lo,la));return np.array([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)])
a,b=v(2.35,48.86),v(-118.4,33.94);w0=math.acos(a@b);P=[]
for i in range(61):
    t=i/60;q=(math.sin((1-t)*w0)*a+math.sin(t*w0)*b)/math.sin(w0);P.append(p(math.degrees(math.atan2(q[1],q[0])),math.degrees(math.asin(q[2]))))
json.dump([[round(float(x),1) for x in q] for q in P],open('arc.json','w'));print(P[0],P[30],P[60])
