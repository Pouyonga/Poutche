from socle import *
import random
random.seed(4)
rose=mat((.95,.27,.36),.22,0,Coat_Weight=1.,Coat_Roughness=.05,Subsurface_Weight=.08);dedans=mat((.55,.1,.14),.7);noir=mat((.012,.014,.025),.75,0,Specular_IOR_Level=.15);oeil=mat((.01,.01,.01),.05,0,Coat_Weight=1.)
G=vide((1.7,0,0),(0,0,26))
P=[]
def sph(l,s,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=64,ring_count=32,location=l,rotation=[R(a) for a in rot]);o=bpy.context.object;o.scale=s;P.append(o)
# le cochon regarde vers -x
sph((0,0,3.05),(2.9,2.2,2.15));sph((-2.0,0,3.65),(1.55,1.5,1.45))
bpy.ops.mesh.primitive_cylinder_add(radius=.72,depth=1.1,location=(-3.45,0,3.4),rotation=(0,R(90),0),vertices=64);P.append(bpy.context.object)
for x in(-1.5,1.5):
    for y in(-1.05,1.05):bpy.ops.mesh.primitive_cone_add(radius1=.5,radius2=.72,depth=1.7,location=(x,y,.85),vertices=48);P.append(bpy.context.object)
for y in(-1,1):sph((-2.0,y*1.12,4.95),(.2,.5,.62),(y*-28,-18,0))
bpy.ops.object.select_all(action='DESELECT')
for o in P:o.select_set(True)
bpy.context.view_layer.objects.active=P[0];bpy.ops.object.join();c=bpy.context.object;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
q=c.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=.06;q=c.modifiers.new('s','SMOOTH');q.iterations=14;q.factor=.6
bpy.ops.object.modifier_apply(modifier='r');bpy.ops.object.modifier_apply(modifier='s');c.data.materials.clear();c.data.materials.append(rose);c.data.materials.append(dedans)
# trou au flanc (côté caméra), bord en éclats : on retire les faces d'une étoile irrégulière
import bmesh
rad=[random.uniform(.95,1.15) if i%2 else random.uniform(1.3,1.75) for i in range(14)]
def dans(p):
    if p.y>-.3:return False
    dx,dz=p.x-.75,p.z-2.95;a=(math.atan2(dz,dx)/(2*math.pi)%1)*14;i=int(a);t=a-i;return math.hypot(dx,dz)<(rad[i%14]*(1-t)+rad[(i+1)%14]*t)
b=bmesh.new();b.from_mesh(c.data);bmesh.ops.subdivide_edges(b,edges=[e for e in b.edges if e.verts[0].co.y<-.3 and math.hypot(e.verts[0].co.x-.75,e.verts[0].co.z-2.95)<2],cuts=3)
bmesh.ops.delete(b,geom=[f for f in b.faces if dans(f.calc_center_median())],context='FACES');
B=[v for v in b.verts if v.is_boundary]
for _ in range(10):
    N={v:sum((e.other_vert(v).co for e in v.link_edges if e.is_boundary),V())/max(1,sum(e.is_boundary for e in v.link_edges)) for v in B}
    for v in B:v.co=v.co.lerp(N[v],.6)
for _ in range(6):
    L=[v for v in b.verts if not v.is_boundary and any(e.other_vert(v).is_boundary for e in v.link_edges)];N={v:sum((e.other_vert(v).co for e in v.link_edges),V())/len(v.link_edges) for v in L}
    for v in L:v.co=v.co.lerp(N[v],.5)
b.to_mesh(c.data);b.free()
q=c.modifiers.new('e','SOLIDIFY');q.thickness=.17;q.offset=-1;q.material_offset=1;q.material_offset_rim=1;lisse(c);c.parent=G
for y in(-.27,.27):cyl((-4.02,y,3.42),.13,.06,dedans,(0,90,0),G)
for y in(-1,1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.2,location=(-3.1,y*.86,4.25));o=bpy.context.object;o.data.materials.append(oeil);lisse(o);o.parent=G
fil([(2.75+.12*i/10,.28*math.cos(i/3.2),3.6+.28*math.sin(i/3.2)) for i in range(34)],.09,rose,G)
# toque de diplômé
H=vide((-1.55,0,5.0),(4,-12,0),1,G);cyl((0,0,.25),1.12,.75,noir,par=H);box((0,0,.72),(3.5,3.5,.13),noir,.03,(0,0,38),H);cyl((0,0,.82),.13,.12,OR,par=H)
fil([(0,0,.86),(-.8,-1.0,.84),(-1.25,-1.62,.8),(-1.32,-1.74,.5),(-1.33,-1.76,-.5)],.05,OR,H)
bpy.ops.mesh.primitive_cone_add(radius1=.2,radius2=.08,depth=.75);o=bpy.context.object;o.location=(-1.33,-1.76,-.85);o.data.materials.append(OR);o.parent=H
# éclats et dernières pièces
for i in range(15):
    n=random.choice((3,4,5));s=random.uniform(.2,.55);pts=[(s*random.uniform(.6,1.2)*math.cos(2*math.pi*k/n),s*random.uniform(.6,1.2)*math.sin(2*math.pi*k/n),0) for k in range(n)]
    me=bpy.data.meshes.new('e');me.from_pydata(pts,[],[list(range(n))]);o=bpy.data.objects.new('e',me);sc.collection.objects.link(o);me.materials.append(rose);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.15
    o.location=(random.uniform(.3,5.2),random.uniform(-5,-2.2),.12);o.rotation_euler=(random.uniform(-.35,.35),random.uniform(-.35,.35),random.uniform(0,6))
piece((1.2,-4.4,.1),(0,0,20),.62);piece((4.6,-3.0,.1),(0,0,70),.62)
box((0,0,-.1),(200,200,.2),mat((.1,.055,.03),.22),0)
c=camera((-3.4,-18,6.4),(-.75,0,2.85),50,(1.2,-2,3),1.1)
fond(c,emis('amphi_flou.jpg',e=.5),0,3.2,42,28,38)
lum((-7,-10,10),(1,0,3),2300,3.5,(1,.95,.88));lum((9,-5,7),(2,0,3),1100,3,(.5,.7,1));lum((-3,8,9),(1,0,4),2000,3,(1,.75,.5))
rendu((.1,.12,.2),.6)
