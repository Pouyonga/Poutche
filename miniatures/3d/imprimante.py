from socle import *
# cartouche d'encre présentée dans un écrin de bijouterie
vel=mat((.02,.012,.03),.95,0,Sheen_Weight=1.,Sheen_Roughness=.35);ext=mat((.03,.006,.05),.3,0,Coat_Weight=.6);sat=mat((.93,.9,.86),.6,0,Sheen_Weight=.6);noir=mat((.012,.012,.014),.3);mag=mat((.85,.0,.28),.25,0,Coat_Weight=1.);bl=mat((.95,.95,.95),.4)
E=vide((1.7,0,0),(0,0,24))
# coffret
for l,s in(((0,-2.1,1),(6,.3,2)),((0,2.1,1),(6,.3,2)),((-2.85,0,1),(.3,4.5,2)),((2.85,0,1),(.3,4.5,2)),((0,0,.12),(6,4.5,.24))):box(l,s,ext,.09,par=E)
for y in(-2.1,2.1):box((0,y,2.0),(6.04,.34,.09),OR,.03,par=E)
for x in(-2.85,2.85):box((x,0,2.0),(.34,4.54,.09),OR,.03,par=E)
box((0,-.95,1.55),(5.35,1.75,1.0),vel,.38,par=E,seg=10);box((0,1.05,1.55),(5.35,1.75,1.0),vel,.38,par=E,seg=10)
K=vide((0,2.2,2.1),(-14,0,0),1,E);box((0,.25,2.2),(6,.4,4.4),ext,.12,par=K);box((0,.0,2.2),(5.4,.2,3.85),sat,.35,par=K,seg=10)
fil([(-3,.0,.02),(-3,.0,4.38),(3,.0,4.38),(3,.0,.02)],.06,OR,K)
# cartouche
C=vide((-.1,-.1,3.85),(90,0,0),1.22,E);C.rotation_euler=Euler((R(90),R(-7),R(-4)))
box((0,0,0),(2.5,3.7,1.15),noir,.12,par=C);box((0,-.1,.585),(2.2,2.75,.03),mag,.01,par=C);box((.0,1.98,0),(1.7,.5,.8),noir,.1,par=C)
box((-1.32,.9,0),(.3,1.5,.7),noir,.08,(0,0,9),C);box((1.255,-1.1,.0),(.03,.75,.6),OR,.01,par=C)
logo('epson.svg',(0,.72,.605),1.85,bl,C);
txt('MAGENTA',(0,-.95,.605),.3,bl,C,.003,'CENTER')
# goutte
bpy.ops.mesh.primitive_uv_sphere_add(radius=.42,segments=64,ring_count=32);g=bpy.context.object
for v in g.data.vertices:
    if v.co.z>0:k=v.co.z/.42;v.co.x*=(1-k*.75);v.co.y*=(1-k*.75);v.co.z*=1.9
lisse(g);g.data.materials.append(bl);g.location=(0,-.32,.61);g.rotation_euler=(R(-90),0,0);g.scale=(1,.06,1);g.parent=C
box((0,0,-.1),(200,200,.2),mat((.02,.006,.03),.12),0)
c=camera((-3.6,-17,6.2),(-.8,0,3.4),49,(1.4,-1,3.6),4)
fond(c,halo((.75,.02,.33),(.02,.0,.03),1.1,.62,.62,.6),0,0,36,21,40)
lum((-6,-9,9),(1.5,0,3),1900,3,(1,.96,.9));lum((9,-3,8),(1.5,0,3),1300,3,(1,.45,.75));lum((1.5,-3,11),(1.5,0,3.5),900,1.2,(1,.95,.85));lum((-6,6,6),(1.5,0,4),900,3,(1,.5,.8))
rendu((.2,.1,.2),.5)
