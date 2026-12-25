from socle import *
# iPhone 17 (dos, deux capteurs) avec une fente à pièces sur la tranche
bleu=mat((.3,.42,.8),.32,.35,Coat_Weight=.6,Coat_Roughness=.12);alu=mat((.3,.42,.75),.25,1);noir=mat((.004,.004,.006),.08,0,Coat_Weight=1.);verre=mat((.01,.012,.03),.03,.3,Coat_Weight=1.);trou=mat((0,0,0),1);log=mat((1,1,1),.35,.2)
T=vide((2.2,0,0),(90,0,0));T.rotation_euler=Euler((R(90),R(-6),R(-20)),'XYZ')
w,h=7.15,14.96
def dalle(w,h,r,z,ep,m,bev,par):
    bpy.ops.mesh.primitive_plane_add(size=1);o=bpy.context.object;o.scale=(w,h,1);bpy.ops.object.transform_apply(scale=True)
    q=o.modifiers.new('a','BEVEL');q.affect='VERTICES';q.width=r;q.segments=24;q=o.modifiers.new('s','SOLIDIFY');q.thickness=ep;q.offset=0;q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=5;q.limit_method='ANGLE'
    o.location=(0,0,z);o.data.materials.append(m);o.parent=par;return o
dalle(w,h,1.25,-.42,.7,alu,.12,T);dalle(w-.12,h-.12,1.2,-.02,.14,bleu,.05,T)
X,Y=-2.15,5.0
dalle(2.0,3.9,.99,.12,.24,bleu,.08,T).location=(X,Y,.12)
for y in(.95,-.95):
    cyl((X,Y+y,.3),.86,.24,alu,par=T);cyl((X,Y+y,.34),.76,.22,noir,par=T);cyl((X,Y+y,.4),.42,.12,verre,par=T);cyl((X,Y+y,.44),.2,.07,mat((.05,.08,.3),.02,.6),par=T)
cyl((X+1.75,Y+.1,.07),.3,.06,mat((1,.95,.8),.3),par=T)
logo('apple.svg',(0,1.15,.055),2.1,log,T)
# fente : plaque chromée sur la tranche haute, pièce à moitié engagée
top=h/2
box((.6,top-.02,-.4),(3.5,.14,.66),ARG,.05,par=T);box((.6,top+.02,-.4),(2.75,.14,.3),trou,.04,par=T)
piece((.6,top+.75,-.4),(0,0,14),1.28,T)
# pièces qui arrivent de la gauche, en file
for l,r,s in(((-2.6,-.6,9.0),(72,22,10),1.25),((-5.7,-.9,8.0),(64,-28,20),1.35),((-8.6,-.8,6.2),(74,25,-12),1.5)):piece(l,r,s)
c=camera((0,-42,5.0),(-1.6,0,5.0),79,(2,0,5),5.6)
fond(c,halo((.05,.16,.62),(.002,.006,.035),1.0,.62,.6,.62),0,0,34,20,60)
lum((-12,-16,16),(0,0,5),5200,7);lum((14,-6,10),(2,0,5),4200,5,(.5,.7,1));lum((-6,12,14),(1,0,6),5200,6,(1,.6,.9));lum((0,-20,-4),(1,0,4),900,8,(.6,.75,1))
rendu((.2,.3,.6),.5)
