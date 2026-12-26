# Rendus 3D (Blender/Cycles, pip install bpy) : frites + boisson (images fixes, fond transparent) et steak sur le gril (séquence).
# usage : python3 scene3d.py frites|cola|gril <dossier_sortie> [largeur] [echantillons] [image_unique]
import bpy, sys, math, random
from mathutils import Vector
quoi, out = sys.argv[1], sys.argv[2]
L = int(sys.argv[3]) if len(sys.argv) > 3 else 540
SPP = int(sys.argv[4]) if len(sys.argv) > 4 else 48
UNE = int(sys.argv[5]) or None if len(sys.argv) > 5 else None
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = SPP
S.cycles.use_denoising = True; S.cycles.denoiser = 'OPENIMAGEDENOISE'
S.cycles.max_bounces = 10; S.cycles.transmission_bounces = 10
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
S.render.image_settings.file_format = 'PNG'
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.02, .018, .016, 1)

def mat(nom, col, rough=.5, **k):
    m = bpy.data.materials.new(nom); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    for n, v in k.items(): b.inputs[n.replace('_', ' ')].default_value = v
    return m, m.node_tree, b
def bruit(nt, ech, detail=6, coord='Object'):
    tc = nt.nodes.new('ShaderNodeTexCoord'); n = nt.nodes.new('ShaderNodeTexNoise')
    n.inputs['Scale'].default_value = ech; n.inputs['Detail'].default_value = detail
    nt.links.new(tc.outputs[coord], n.inputs['Vector']); return n
def rampe(nt, src, stops):
    r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) < len(stops): e.new(.5)
    for x, (p, c) in zip(e, stops): x.position = p; x.color = (*c, 1)
    nt.links.new(src, r.inputs[0]); return r
def bosse(nt, b, src, force, dist=.02):
    p = nt.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value = force; p.inputs['Distance'].default_value = dist
    nt.links.new(src, p.inputs['Height']); nt.links.new(p.outputs[0], b.inputs['Normal'])
def aire(pos, vers, taille, W, col):
    l = bpy.data.lights.new('a', 'AREA'); l.size = taille; l.energy = W; l.color = col
    o = bpy.data.objects.new('a', l); o.location = pos
    o.rotation_euler = (Vector(vers) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); S.collection.objects.link(o); return o
def camera(pos, vers, focale, f=None):
    c = bpy.data.cameras.new('c'); c.lens = focale; o = bpy.data.objects.new('c', c); S.collection.objects.link(o)
    o.location = pos; o.rotation_euler = (Vector(vers) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); S.camera = o
    if f: c.dof.use_dof = True; c.dof.aperture_fstop = f; c.dof.focus_distance = (Vector(vers) - Vector(pos)).length
    return o
def maille(nom, v, f, m, lisse=True):
    me = bpy.data.meshes.new(nom); me.from_pydata(v, [], f); me.update(); o = bpy.data.objects.new(nom, me)
    S.collection.objects.link(o); me.materials.append(m)
    if lisse: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    return o
def tour(nom, prof, m, n=128, ferme=False):   # surface de révolution, prof = [(r, z)]
    v = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for r, z in prof for i in range(n)]
    k = len(prof); f = [(a * n + i, a * n + (i + 1) % n, ((a + 1) % k) * n + (i + 1) % n, ((a + 1) % k) * n + i) for a in range(k if ferme else k - 1) for i in range(n)]
    return maille(nom, v, f, m)
def lisser(o, sub=2, biseau=None):
    if biseau:
        b = o.modifiers.new('b', 'BEVEL'); b.width = biseau; b.segments = 3
    if sub: s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = sub

if quoi == 'frites':
    S.render.film_transparent = True; S.render.resolution_x, S.render.resolution_y = L, int(L * 1.5)
    m, nt, b = mat('frite', (.9, .5, .09), .38, Subsurface_Weight=.12, Coat_Weight=.25)
    n = bruit(nt, 9); r = rampe(nt, n.outputs['Fac'], [(.3, (.62, .25, .03)), (.48, (.88, .47, .08)), (.7, (.98, .68, .2))])
    nt.links.new(r.outputs[0], b.inputs['Base Color']); n2 = bruit(nt, 60); bosse(nt, b, n2.outputs['Fac'], .45, .02)
    for i in range(74):
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object
        u = random.uniform(-1, 1); y = random.uniform(-.13, .24); h = random.uniform(1.15, 1.6)
        o.scale = (.105, .105, h); bpy.ops.object.transform_apply(scale=True)
        a = u * .22 + random.uniform(-.07, .07); R = 1.0 + h / 2 + random.uniform(-.28, .22) * (1.2 - abs(u))   # éventail partant du fond de l'étui
        o.location = (u * .27 + R * math.sin(a), y, R * math.cos(a) - .12); o.rotation_euler = (random.uniform(-.06, .06), a, random.uniform(0, 1.5))
        for vv in o.data.vertices: vv.co.x += random.uniform(-.014, .014); vv.co.y += random.uniform(-.014, .014)
        o.data.materials.append(m); lisser(o, 1, .02)
        sd = o.modifiers.new('d', 'SIMPLE_DEFORM'); sd.deform_method = 'BEND'; sd.angle = random.uniform(-.25, .25); sd.deform_axis = 'Y'
    # étui en carton
    m, nt, b = mat('carton', (.62, .055, .012), .5); n = bruit(nt, 150); bosse(nt, b, n.outputs['Fac'], .08, .01)
    mi, _, _ = mat('interieur', (.85, .74, .55), .7)
    N = 40
    def bord(avant):
        v = []; 
        for i in range(N + 1):
            u = i / N * 2 - 1
            for t in (0, 1):
                larg = .5 + .24 * t; bombe = (.27 + .14 * t) * (1 - u * u) + .02
                top = 1.32 - .3 * (1 - u * u) if avant else 1.75 + .16 * (1 - u * u)
                v.append((u * larg, -bombe if avant else bombe, top * t))
        return v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(N)]
    for av in (True, False):
        o = maille('etui', *bord(av), m if av else mi); sm = o.modifiers.new('e', 'SOLIDIFY'); sm.thickness = .02
    aire((-3, -3, 4), (0, 0, 1), 2, 260, (1, .86, .68)); aire((3.2, 1.6, 2.6), (0, 0, 1), 1.2, 230, (1, .7, .42)); aire((0, -5, 1.2), (0, 0, 1), 3, 40, (1, .9, .8))
    camera((0, -9, 1.9), (0, 0, 1.2), 85)
elif quoi == 'cola':
    S.render.film_transparent = True; S.render.resolution_x, S.render.resolution_y = L, int(L * 1.7)
    v, _, _ = mat('verre', (1, 1, 1), .02, Transmission_Weight=1.0, IOR=1.45)
    c, _, _ = mat('cola', (.72, .3, .09), .0, Transmission_Weight=1.0, IOR=1.33)
    g, nt, b = mat('glace', (.96, .93, .9), .06, Transmission_Weight=1.0, IOR=1.2); n = bruit(nt, 5); bosse(nt, b, n.outputs['Fac'], .4, .05)
    tour('verre', [(0.001, 0), (.52, 0), (.56, .05), (.72, 2.3), (.7, 2.33), (.68, 2.3), (.53, .16), (.5, .12), (.001, .12)], v)
    tour('cola', [(.001, .125), (.49, .125), (.527, .17), (.66, 1.98), (.001, 1.98)], c)
    for i, (x, y, z) in enumerate([(-.25, -.2, 1.95), (.22, -.28, 1.86), (.02, .25, 1.98), (.35, .15, 1.95), (-.33, .2, 1.8), (-.05, -.3, 1.45), (.3, -.1, 1.38), (-.28, .02, 1.3), (.05, .2, 1.1)]):
        bpy.ops.mesh.primitive_cube_add(size=.42, location=(x, y, z), rotation=[random.uniform(0, 1.5) for _ in range(3)])
        o = bpy.context.object; o.data.materials.append(g); lisser(o, 2, .06)
    p, _, _ = mat('paille', (.75, .07, .015), .35)
    bpy.ops.mesh.primitive_cylinder_add(radius=.055, depth=2.5, location=(.22, .12, 1.5), rotation=(0, .25, 0)); bpy.context.object.data.materials.append(p)
    # gouttes de condensation
    for i in range(170):
        a = random.uniform(math.pi, 2 * math.pi); z = random.uniform(.15, 2.0); r = .56 + (z - .05) / 2.25 * .16 + .002
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=random.choice([.012, .016, .022, .03]), location=(r * math.cos(a), r * math.sin(a), z)); o = bpy.context.object
        o.data.materials.append(v); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
    aire((-3, -2, 3.5), (0, 0, 1.2), 1.6, 260, (1, .88, .72)); aire((2.6, 2.6, 2.2), (0, 0, 1.2), 1.6, 480, (1, .66, .36)); aire((-2.4, 2.8, 1.4), (0, 0, 1.1), 1.4, 260, (1, .75, .5))
    camera((0, -9, 1.9), (0, 0, 1.35), 85)
else:
    S.render.resolution_x, S.render.resolution_y = L, int(L * 16 / 9)
    # steak haché : disque irrégulier, relief réel
    m, nt, b = mat('viande', (.12, .045, .025), .36, Coat_Weight=.35, Coat_Roughness=.2, Subsurface_Weight=.05)
    n = bruit(nt, 5, 10); r = rampe(nt, n.outputs['Fac'], [(.32, (.018, .007, .004)), (.45, (.11, .034, .013)), (.58, (.27, .088, .032)), (.75, (.40, .17, .075))])
    nt.links.new(r.outputs[0], b.inputs['Base Color']); n2 = bruit(nt, 26, 8); bosse(nt, b, n2.outputs['Fac'], .7, .05)
    prof = [(.001, 0)] + [(1.32 * k / 40, 0) for k in range(1, 40)] + [(1.32 + .17 * math.sin(math.pi * k / 24), .23 - .23 * math.cos(math.pi * k / 24)) for k in range(25)] + [(1.32 * k / 40, .46 + .05 * (1 - (k / 40) ** 2)) for k in range(39, 0, -1)] + [(.001, .51)]
    steak = tour('steak', prof, m, 360)
    for nom, taille, force in (('gros', .55, .2), ('grain', .17, .13), ('fin', .06, .04)):
        t = bpy.data.textures.new(nom, 'CLOUDS'); t.noise_scale = taille; t.noise_depth = 2
        d = steak.modifiers.new(nom, 'DISPLACE'); d.texture = t; d.strength = force; d.mid_level = .5; d.texture_coords = 'LOCAL'
    steak.location.z = .04
    # marques de gril
    tc = nt.nodes.new('ShaderNodeTexCoord'); wv = nt.nodes.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = .62; wv.inputs['Distortion'].default_value = .8; wv.inputs['Detail Scale'].default_value = 2
    nt.links.new(tc.outputs['Object'], wv.inputs['Vector']); rm = rampe(nt, wv.outputs['Fac'], [(.72, (1, 1, 1)), (.9, (.1, .07, .06))])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1
    nt.links.new(r.outputs[0], mx.inputs[6]); nt.links.new(rm.outputs[0], mx.inputs[7]); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    fer, nt, b = mat('fer', (.018, .017, .017), .42, Metallic=.7); n = bruit(nt, 40); bosse(nt, b, n.outputs['Fac'], .35, .02)
    for i in range(-12, 13):
        bpy.ops.mesh.primitive_cylinder_add(radius=.07, depth=14, location=(i * .42, 0, 0), rotation=(math.pi / 2, 0, 0), vertices=32); o = bpy.context.object; o.data.materials.append(fer); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
    # braises
    br, nt, b = mat('braise', (.03, .025, .022), .9); n = bruit(nt, 1.6, 7); n.noise_dimensions = '4D'
    r = rampe(nt, n.outputs['Fac'], [(.42, (0, 0, 0)), (.5, (.35, .015, .0)), (.6, (1, .09, .003)), (.74, (1, .3, .02))])
    nt.links.new(r.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 3.2
    n.inputs['W'].default_value = 0; n.inputs['W'].keyframe_insert('default_value', frame=1); n.inputs['W'].default_value = .5; n.inputs['W'].keyframe_insert('default_value', frame=70)
    for i in range(900):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=random.uniform(.14, .27), location=(random.uniform(-4, 4), random.uniform(-2.6, 6), -.85 + random.uniform(-.12, .12)), rotation=(random.random() * 3, random.random() * 3, 0)); o = bpy.context.object
        o.scale = (1, random.uniform(.6, 1), random.uniform(.5, .9))
        for vv in o.data.vertices: vv.co *= random.uniform(.95, 1.05)
        o.data.materials.append(br)
    aire((-2.8, 3.2, 3.6), (0, 0, .3), 1.5, 330, (1, .8, .58)); aire((3, 1.5, 2.2), (0, 0, .3), 1.2, 170, (1, .62, .32)); aire((0, -4, 3.2), (0, 0, .3), 2.5, 70, (1, .9, .8))
    cam = camera((-.5, -4.7, 1.75), (0, 0, .2), 50, 2.2)
    for f, p in ((1, (-.55, -4.9, 1.9)), (70, (.45, -3.9, 1.35))):
        cam.location = p; cam.rotation_euler = (Vector((0, 0, .22)) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
        cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
    cam.data.dof.focus_distance = 3.4
    S.frame_start, S.frame_end, S.frame_step = int(sys.argv[6]) if len(sys.argv) > 6 else 1, 61, 4
if quoi == 'gril' and UNE is None:
    S.render.filepath = out + '/g_'; S.render.use_persistent_data = True; bpy.ops.render.render(animation=True)
else:
    if UNE: S.frame_set(UNE)
    S.render.filepath = f'{out}/{quoi}.png'; bpy.ops.render.render(write_still=True)
