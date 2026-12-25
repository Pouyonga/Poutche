# Outils communs des miniatures en 3D (Blender : pip install bpy). Une scène = un fichier qui importe celui-ci.
# usage d'une scène : python iphone.py /chemin/absolu/rendu.png 1280 64
import bpy,math,sys,os
from mathutils import Vector as V,Matrix,Euler
ICI=os.path.dirname(os.path.abspath(__file__))
OUT,W,SPP=sys.argv[-3],int(sys.argv[-2]),int(sys.argv[-1]);R=math.radians
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(col,r=.4,m=0,**k):
    x=bpy.data.materials.new('m');x.use_nodes=True;b=x.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return x
def vide(l=(0,0,0),r=(0,0,0),s=1,par=None):
    o=bpy.data.objects.new('v',None);sc.collection.objects.link(o);o.location=l;o.rotation_euler=[R(a) for a in r];o.scale=(s,)*3;o.parent=par;return o
def lisse(o):
    for p in o.data.polygons:p.use_smooth=True
def box(l,s,m,bev=.03,rot=(0,0,0),par=None,seg=5):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(scale=True);o.location=l;o.rotation_euler=[R(a) for a in rot]
    if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=seg
    lisse(o);o.data.materials.append(m);o.parent=par;return o
def cyl(l,r,h,m,rot=(0,0,0),par=None,bev=.02):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=96);o=bpy.context.object;o.location=l;o.rotation_euler=[R(a) for a in rot]
    if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3;q.limit_method='ANGLE'
    lisse(o);o.data.materials.append(m);o.parent=par;return o
def fil(pts,r,m,par=None):
    c=bpy.data.curves.new('f','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    o=bpy.data.objects.new('f',c);sc.collection.objects.link(o);c.materials.append(m);o.parent=par;return o
FO=bpy.data.fonts.load(ICI+'/Poppins-SemiBold.ttf')
def txt(t,l,s,m,par=None,ex=.01,al='LEFT'):
    k=bpy.data.curves.new('t','FONT');k.body=t;k.size=s;k.extrude=ex;k.bevel_depth=ex/3;k.font=FO;k.align_x=al;k.align_y='CENTER' if al=='CENTER' else 'TOP_BASELINE'
    o=bpy.data.objects.new('t',k);sc.collection.objects.link(o);o.location=l;o.parent=par;k.materials.append(m);return o
def logo(f,l,w,m,par,ex=.004):
    av=set(bpy.data.objects);bpy.ops.import_curve.svg(filepath=ICI+'/'+f);N=[o for o in bpy.data.objects if o not in av]
    pts=[o.matrix_world@V(c) for o in N for c in o.bound_box];mn=[min(p[i] for p in pts) for i in(0,1)];mx=[max(p[i] for p in pts) for i in(0,1)];k=w/(mx[0]-mn[0])
    for o in N:
        o.data.materials.clear();o.data.materials.append(m);o.data.extrude=ex/k;o.data.dimensions='2D';o.data.fill_mode='BOTH';o.scale=o.scale*k;o.location=(l[0]-k*(mn[0]+mx[0])/2,l[1]-k*(mn[1]+mx[1])/2,l[2]);o.parent=par
OR=mat((1,.66,.2),.2,1);ARG=mat((.86,.86,.84),.24,1);BRUN=mat((.42,.2,.03),.35,1);GRAV=mat((.62,.6,.56),.35,1)
def piece(l,rot=(0,0,0),s=1,par=None):
    g=vide(l,rot,s,par);cyl((0,0,0),1,.16,OR,par=g,bev=.03);cyl((0,0,0),.72,.18,ARG,par=g)
    bpy.ops.mesh.primitive_torus_add(major_radius=.96,minor_radius=.05,major_segments=96);t=bpy.context.object;t.data.materials.append(OR);t.scale=(1,1,1.9);t.parent=g;lisse(t)
    for k in(1,-1):
        o=txt('€',(0,0,.09*k),1.45,BRUN,g,.05,'CENTER')
        if k<0:o.rotation_euler=(0,math.pi,0)
    return g
def lum(l,t,e,s,c=(1,1,1)):
    d=bpy.data.lights.new('l','AREA');d.energy=e;d.size=s;d.color=c;o=bpy.data.objects.new('l',d);sc.collection.objects.link(o);o.location=l;o.rotation_euler=(V(t)-V(l)).to_track_quat('-Z','Y').to_euler()
def camera(p,t,lens,net=None,f=4):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);sc.camera=o;o.location=p;o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler();c.lens=lens
    if net:c.dof.use_dof=True;c.dof.focus_distance=(V(net)-V(p)).length;c.dof.aperture_fstop=f
    bpy.context.view_layer.update();return o
def emis(tex=None,col=(1,1,1),e=1):
    m=mat((0,0,0),1);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Strength'].default_value=e;b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Specular IOR Level'].default_value=0
    if tex:i=m.node_tree.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(ICI+'/'+tex);m.node_tree.links.new(i.outputs[0],b.inputs['Emission Color'])
    return m
def fond(cam,m,x,y,w,h,d):
    bpy.ops.mesh.primitive_plane_add(size=1);o=bpy.context.object;o.data.materials.append(m);o.matrix_world=cam.matrix_world@Matrix.LocRotScale(V((x,y,-d)),Euler(),V((w,h,1)))
def halo(c1,c2,e=1,cx=.6,cy=.55,r=.75):
    m=mat((0,0,0),1);t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Specular IOR Level'].default_value=0;b.inputs['Emission Strength'].default_value=e;N=t.nodes.new;L=t.links.new
    co=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Location'].default_value=(-cx/r,-cy/r,0);mp.inputs['Scale'].default_value=(1/r,1/r,1);g=N('ShaderNodeTexGradient');g.gradient_type='SPHERICAL';q=N('ShaderNodeValToRGB');q.color_ramp.elements[0].color=(*c2,1);q.color_ramp.elements[1].color=(*c1,1)
    L(co.outputs['UV'],mp.inputs[0]);L(mp.outputs[0],g.inputs[0]);L(g.outputs[0],q.inputs[0]);L(q.outputs[0],b.inputs['Emission Color']);return m
def rendu(monde=(.05,.06,.09),e=.6):
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*monde,1);b.inputs[1].default_value=e
    sc.render.engine='CYCLES';sc.cycles.samples=SPP;sc.cycles.use_denoising=True;sc.render.resolution_x=W;sc.render.resolution_y=W*9//16
    try:sc.view_settings.look='AgX - Punchy'
    except Exception:pass
    sc.render.filepath=OUT;bpy.ops.render.render(write_still=True)
