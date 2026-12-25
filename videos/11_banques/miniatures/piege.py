# Miniature « L'appât ? » : piège à souris et carte en 3D (Blender, pip install bpy), vraies enseignes en fond (decor/).
# usage : python piege.py -.35 1.15 /chemin/absolu/rendu.png 1280 64  (environ 1 min)
import bpy,math,sys,os
from mathutils import Vector as V
S0=os.path.dirname(os.path.abspath(__file__))+'/decor';TX,TZ=float(sys.argv[1]),float(sys.argv[2]);OUT,W,SPP=sys.argv[-3],int(sys.argv[-2]),int(sys.argv[-1])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def mat(n,col,r=.4,m=0,**k):
    x=bpy.data.materials.new(n);x.use_nodes=True;b=x.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return x,b
def ramp(m,b,scale,stretch,c1,c2,bump):
    t=m.node_tree;N=t.nodes.new;co=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch
    no=N('ShaderNodeTexNoise');no.inputs['Scale'].default_value=scale;no.inputs['Detail'].default_value=12;no.inputs['Distortion'].default_value=1.2
    r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.68
    r.color_ramp.elements[0].color=(*c1,1);r.color_ramp.elements[1].color=(*c2,1);bu=N('ShaderNodeBump');bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=.02
    L=t.links.new;L(co.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],no.inputs['Vector']);L(no.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color']);L(no.outputs[0],bu.inputs['Height']);L(bu.outputs[0],b.inputs['Normal'])
bois,b=mat('bois',(.6,.4,.2),.55);ramp(bois,b,3,(1,9,9),(.33,.15,.05),(.78,.5,.24),.5)
sol,b=mat('sol',(.03,.05,.1),.22);ramp(sol,b,2.5,(1,1,1),(.008,.01,.018),(.02,.024,.035),.12)
acier,b=mat('acier',(.95,.94,.92),.24,1)
cuivre,_=mat('cuivre',(.85,.5,.22),.25,1)
or_,_=mat('or',(1,.72,.25),.22,1)
bleu,b=mat('carte',(.005,.07,.42),.22,.25,Coat_Weight=1.0,Coat_Roughness=.06)
blanc,_=mat('blanc',(.92,.94,1),.35,.3)
def box(n,l,s,m,bev=.03,rot=(0,0,0),par=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=rot);o=bpy.context.object;o.name=n;o.scale=s;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev: q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=5
    for p in o.data.polygons:p.use_smooth=True
    o.data.materials.append(m)
    if par:o.parent=par
    return o
def fil(pts,r,m,cyc=False,smooth=True):
    c=bpy.data.curves.new('f','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=8
    s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    s.use_cyclic_u=cyc;s.use_smooth=True;o=bpy.data.objects.new('f',c);sc.collection.objects.link(o);c.materials.append(m);return o
def rond(P,r=.16,k=8): # arrondit les coudes
    o=[Vector for Vector in [V(P[0])]]
    for a,b,c in zip(P,P[1:],P[2:]):
        a,b,c=V(a),V(b),V(c);u=b+(a-b).normalized()*r;w=b+(c-b).normalized()*r
        for i in range(k+1):
            t=i/k;o.append((1-t)**2*u+2*t*(1-t)*b+t*t*w)
    return o+[V(P[-1])]
box('sol',(0,0,-.05),(200,200,.1),sol,0)
# planche : x = longueur
box('planche',(0,0,.17),(6.4,3.2,.34),bois,.05)
Z=.34
# ressorts autour de l'axe (x=0)
fil([(0,-1.5,Z+.2),(0,1.5,Z+.2)],.055,acier)
for s in(-1,1):
    n=11*32;fil([(.21*math.cos(i/32*2*math.pi),s*(.55+.75*i/n),Z+.23+.21*math.sin(i/32*2*math.pi)) for i in range(n+1)],.042,cuivre)
# étrier ouvert, levé à l'arrière (menaçant)
A=math.radians(ANG:=float(118));L=2.75
def e(l,y):return(l*math.cos(A),y,Z+.2+l*math.sin(A))
fil(rond([e(0,-1.4),e(L,-1.4),e(L,1.4),e(0,1.4)],.28),.1,acier)
# agrafes
for x,y in((0,-1.45),(0,0),(0,1.45),(-2.7,0)):fil(rond([(x-.13,y,Z-.1),(x-.13,y,Z+.3),(x+.13,y,Z+.3),(x+.13,y,Z-.1)],.1),.035,acier)
# tige de retenue
fil([(-2.7,.05,Z+.22),(-1.4,.35,Z+.62),(-.2,.3,Z+.5),(.75,.1,Z+.34)],.035,acier)
# plateau de l'appât
box('plateau',(1.65,0,Z+.12),(1.5,1.25,.05),cuivre,.02,(0,math.radians(-4),0))
# carte dressée sur le plateau, face caméra (+x,-y)
root=bpy.data.objects.new('carte',None);sc.collection.objects.link(root)
w,h=3.3,2.08
bpy.ops.mesh.primitive_plane_add(size=1);c=bpy.context.object;c.scale=(w,h,1);bpy.ops.object.transform_apply(scale=True)
q=c.modifiers.new('b','BEVEL');q.affect='VERTICES';q.width=.17;q.segments=10;q=c.modifiers.new('s','SOLIDIFY');q.thickness=.055;q.offset=0;q=c.modifiers.new('b2','BEVEL');q.width=.012;q.segments=3;q.limit_method='ANGLE'
c.data.materials.append(bleu);c.parent=root
F=bpy.data.fonts.load('/home/user/Poutche/fabrique/polices/Poppins-Bold.ttf') if __import__('os').path.exists('/home/user/Poutche/fabrique/polices/Poppins-Bold.ttf') else None
def txt(t,x,y,s,m,ex=.008):
    k=bpy.data.curves.new('t','FONT');k.body=t;k.size=s;k.extrude=ex;k.bevel_depth=.004
    if F:k.font=F
    o=bpy.data.objects.new('t',k);sc.collection.objects.link(o);o.location=(x,y,.034);o.parent=root;k.materials.append(m)
box('puce',(-1.08,.18,.035),(.5,.4,.02),or_,.015,par=root)
for i in(-.1,.0,.1):box('l',(-1.08,.18+i,.047),(.5,.012,.004),acier,0,par=root)
box('l',(-1.08,.18,.047),(.012,.4,.004),acier,0,par=root)
txt('VOTRE BANQUE',-1.35,.62,.27,blanc);txt('4970  0312  8845  2027',-1.35,-.38,.235,blanc);txt('VOUS',-1.35,-.82,.24,blanc)
for i in range(3):
    r=.12+.09*i;o=fil([(.9+r*math.cos(a/10),.18+r*math.sin(a/10),.04) for a in range(-8,9)],.016,blanc);o.parent=root
root.location=(1.75,-.05,Z+.17+.9);root.rotation_euler=(math.radians(82),math.radians(0),math.radians(22));root.scale=(.86,)*3
# lumières
def lum(l,t,e,s,c):
    d=bpy.data.lights.new('l','AREA');d.energy=e;d.size=s;d.color=c;o=bpy.data.objects.new('l',d);sc.collection.objects.link(o);o.location=l;o.rotation_euler=(V(t)-V(l)).to_track_quat('-Z','Y').to_euler()
lum((5,-7,7),(0,0,1),1150,4,(1,.95,.88));lum((-6,5,5),(0,0,1.4),2600,2.5,(1,.42,.12));lum((-5,-6,3),(0,0,1),330,3,(.35,.6,1));lum((7,3,4),(1,0,1),500,2,(.4,.65,1))
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(.03,.06,.14,1);wd.node_tree.nodes['Background'].inputs[1].default_value=.6
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
P=V((4.6,-9.6,4.3));T=V((TX,0,TZ));co.location=P;co.rotation_euler=(T-P).to_track_quat('-Z','Y').to_euler();cam.lens=47
cam.shift_x=.0;cam.shift_y=-.02;cam.dof.use_dof=True;cam.dof.focus_distance=(V((1.7,-.3,1.4))-P).length;cam.dof.aperture_fstop=1.6
bpy.context.view_layer.update()
def photo(f,x,y,w,h,d,rot,e):
    m=bpy.data.materials.new('ph');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(f)
    t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=e;b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Roughness'].default_value=1
    bpy.ops.mesh.primitive_plane_add(size=1);o=bpy.context.object;o.scale=(w,h,1);o.data.materials.append(m)
    o.matrix_world=co.matrix_world@__import__('mathutils').Matrix.LocRotScale(V((x,y,-d)),__import__('mathutils').Euler((0,math.radians(rot),0)),V((w,h,1)))
photo(S0+'/fa.png',-5.05,2.42,4.95,2.71,18.9,0,.75)
photo(S0+'/fb.png',2.95,1.62,11.9,5.87,19,0,.7)
sc.render.engine='CYCLES';sc.cycles.samples=SPP;sc.cycles.use_denoising=True;sc.render.resolution_x=W;sc.render.resolution_y=W*9//16;sc.view_settings.look='AgX - Punchy' if 'AgX - Punchy' in [l.name for l in sc.view_settings.bl_rna.properties['look'].enum_items] else 'None'
sc.render.filepath=OUT;bpy.ops.render.render(write_still=True)
