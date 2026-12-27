# contours officiels (geo.api.gouv.fr, OSM) -> anim/geo.json, en km Lambert-93. python3 sources/formes.py <dossier geo>
import json,sys,math,numpy as np
from shapely.geometry import Polygon,LineString,MultiPolygon,Point,box
from shapely.ops import unary_union
from shapely.affinity import translate
G=sys.argv[1]+'/';F=json.load(open(G+'formes.json'));C=(652.1,6862.1)
R=lambda p:[[round(a,3),round(b,3)] for a,b in p]
P=Polygon(F['paris'][0]).buffer(0)
def anneau(seg,pas=3):   # tronçons -> boucle, triés par angle autour de Paris
    b={}
    for s in seg:
        q=s if len(s)>1 else []
        for (x0,y0),(x1,y1) in zip(q,q[1:]):
            n=max(1,int(math.hypot(x1-x0,y1-y0)/.03))
            for k in range(n+1):
                x=x0+(x1-x0)*k/n;y=y0+(y1-y0)*k/n;a=round(math.degrees(math.atan2(y-C[1],x-C[0]))/pas);b.setdefault(a,[]).append((x,y))
    return [tuple(np.median(np.array(v),0)) for a,v in sorted(b.items())]
thi=Polygon(anneau(F['mar'],2)).buffer(.07);per=Polygon(anneau(F['per'],1.5))
# mur des Fermiers généraux : places connues (lon, lat), reliées par les boulevards
FG=[(2.2945,48.8738),(2.3035,48.8789),(2.3165,48.8811),(2.3275,48.8838),(2.3325,48.8838),(2.3440,48.8825),(2.3497,48.8838),(2.3610,48.8842),(2.3700,48.8827),(2.3710,48.8772),(2.3770,48.8722),(2.3830,48.8665),(2.3880,48.8625),(2.3903,48.8583),(2.3950,48.8515),(2.3958,48.8483),(2.3958,48.8440),(2.3910,48.8395),(2.3850,48.8375),(2.3755,48.8372),(2.3680,48.8352),(2.3560,48.8312),(2.3440,48.8313),(2.3325,48.8338),(2.3250,48.8395),(2.3165,48.8425),(2.3105,48.8465),(2.3030,48.8480),(2.2935,48.8500),(2.2880,48.8535),(2.2870,48.8570),(2.2830,48.8615),(2.2870,48.8655),(2.2895,48.8700)]
def L93(lo,la):   # projection Lambert-93, km
    n=.7256077650532670;c=11754255.4261;xs,ys=700000.,12655612.0499;e=.0818191910428158;l0=math.radians(3);la=math.radians(la);lo=math.radians(lo)
    iso=math.log(math.tan(math.pi/4+la/2)*((1-e*math.sin(la))/(1+e*math.sin(la)))**(e/2));r=c*math.exp(-n*iso);return ((xs+r*math.sin(n*(lo-l0)))/1e3,(ys-r*math.cos(n*(lo-l0)))/1e3)
fg=Polygon([L93(*p) for p in FG])
z=thi.buffer(.30).intersection(P);rest=P.difference(thi.buffer(.45));bois=[g for g in (rest.geoms if hasattr(rest,'geoms') else [rest]) if g.area>3]
print('Thiers',round(thi.area,1),'longueur',round(thi.length,1),'fg',round(fg.area,1),round(fg.length,1),'per',round(per.area,1),'bois',[round(b.area,1) for b in bois],'Paris',round(P.area,1))
q=json.load(open(G+'lille.geojson'));q=q.get('contour',q);q=q.get('geometry',q)
def ext(c):
    while isinstance(c[0][0],list) and isinstance(c[0][0][0],list):c=max(c,key=lambda v:len(v[0]) if isinstance(v[0][0],list) else len(v))
    return c[0] if isinstance(c[0][0],list) else c
lil=Polygon([L93(*p[:2]) for p in ext(q['coordinates'])]);print('Lille',round(lil.area,1))
# le deuxième Paris, en confettis de 400 m, dans la place qui reste
O=Polygon(F['oisans'][0]).buffer(0);best=None;Pc=translate(P,-P.centroid.x,-P.centroid.y)
b=O.bounds
for X in np.arange(b[0],b[2],.25):
    for Y in np.arange(b[1],b[3],.25):
        t=translate(Pc,X,Y)
        if O.contains(t) and (best is None or O.boundary.distance(t)>best[0]):best=(O.boundary.distance(t),X,Y)
print('Paris dans la commune, marge km',best);T=translate(Pc,best[1],best[2]);reste=O.difference(T);c=.4
src=[(x,y) for y in np.arange(-6,6,c) for x in np.arange(-10,10,c) if Pc.intersection(box(x,y,x+c,y+c)).area>c*c*.5]
dst=[]
for dx,dy in [(a*c/6,d*c/6) for a in range(6) for d in range(6)]:
    q=[(x,y) for y in np.arange(b[1]+dy,b[3],c) for x in np.arange(b[0]+dx,b[2],c) if reste.contains(box(x,y,x+c,y+c))]
    if len(q)>len(dst):dst=q
print('confettis',len(src),'aire',round(len(src)*c*c,1),'places entières',len(dst))
dst.sort(key=lambda p:math.hypot(p[0]-best[1],p[1]-best[2]));
co=json.load(open(G+'communes.json'));co=[(k['surface']/100,k['nom'],k['code']) for k in co if k.get('surface') and not k['code'].startswith(('97','98'))];co.sort(reverse=True)
top=[round(a,1) for a,n,k in co if a>105.36];print(len(top),co[:3],[n for a,n,k in co if n=='Paris'])
sim=lambda g,t=.02:R(g.simplify(t).exterior.coords)
json.dump(dict(paris=sim(P,.008),oisans=sim(O,.03),arles=sim(Polygon(F['arles'][0]).buffer(0),.05),toulouse=sim(Polygon(F['toulouse'][0]).buffer(0)),lyon=sim(Polygon(F['lyon'][0]).buffer(0)),bordeaux=sim(Polygon(F['bordeaux'][0]).buffer(0)),lille=sim(lil),
 thi=sim(thi),per=sim(per),fg=sim(fg,.001),gla=sim(thi.buffer(.25)),bois=[sim(g) for g in bois],couronne=[R(c[0] if isinstance(c[0][0],list) else c) for c in F['couronne']],voisins={k:R(v) for k,v in F['voisins'].items()},
 pose=[best[1],best[2]],src=R(src),dst=R(dst[:len(src)]),c=c,top=top),open('anim/geo.json','w'))
