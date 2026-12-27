# plan de 1858 calé sur la carte d'aujourd'hui (8 repères) -> assets/plan.jpg + anim/plan_geo.json. python3 sources/geo_plan.py <plan.jpg>
import sys,json,math,numpy as np
from PIL import Image,ImageDraw
def L93(lo,la):
    n=.7256077650532670;c=11754255.4261;e=.0818191910428158;l0=math.radians(3);la=math.radians(la);lo=math.radians(lo)
    iso=math.log(math.tan(math.pi/4+la/2)*((1-e*math.sin(la))/(1+e*math.sin(la)))**(e/2));r=c*math.exp(-n*iso);return ((7e5+r*math.sin(n*(lo-l0)))/1e3,(12655612.0499-r*math.cos(n*(lo-l0)))/1e3)
R=[('Étoile',1505.6,875.6,2.29503,48.87378),('Trône',3342.4,1563.3,2.39588,48.84836),('Italie',2606.4,2026.8,2.3559,48.83135),('Enfer',2190,1955,2.3325,48.8338),('Rotonde',2861.7,607.3,2.36973,48.8833),('Notre-Dame',2492.4,1444,2.3499,48.85296),('Observatoire',2262,1906,2.33652,48.83638),('Pont de Bercy',2955,1848.5,2.3745,48.838)]
g=np.array([[*L93(a,b),1] for _,_,_,a,b in R]);p=np.array([[x,y] for _,x,y,_,_ in R])
M=np.linalg.lstsq(g,p,rcond=None)[0];k=math.sqrt(abs(np.linalg.det(M[:2])));res=p-g@M
for (n,*_),r in zip(R,res):print(n,'écart',round(float(np.hypot(*r))/k*1000),'m')
print('px/km',round(k,1),M.tolist())
json.dump(dict(M=M.tolist(),k=k),open('anim/plan_geo.json','w'))
im=Image.open(sys.argv[1]).convert('RGB');im.save('assets/plan.jpg',quality=88)
G=json.load(open('anim/geo.json'));d=ImageDraw.Draw(im)
for n,c in (('paris',(20,60,220)),('thi',(230,40,20)),('fg',(0,130,60))):
    q=[tuple(np.array([x,y,1])@M) for x,y in G[n]];d.line(q+q[:1],fill=c,width=8)
im.resize((1600,1075)).save(sys.argv[2],quality=85)
