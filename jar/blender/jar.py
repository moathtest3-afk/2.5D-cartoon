# جرة الزلازل ببلندر -> x/web/models/jar.glb . الإحداثيات مكتوبة بنظام three.js (y فوق، z للكاميرا)
import bpy, bmesh, math, random, sys
from mathutils import Vector, noise
random.seed(4); PI = math.pi
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
def V(x, y, z): return Vector((x, -z, y))
def mat(name, col, metal=1.0, rough=0.3, emis=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    lin = [((c/255)/12.92 if c/255 <= .04045 else (((c/255)+.055)/1.055)**2.4) for c in col]
    b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough
    a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1
    mx.inputs[6].default_value = (*lin, 1); nt.links.new(a.outputs['Color'], mx.inputs[7]); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    if emis: b.inputs['Emission Color'].default_value = (*lin, 1); b.inputs['Emission Strength'].default_value = emis
    return m
BRONZE = mat('bronze', (168, 108, 52), 1, .34); DARK = mat('dark', (92, 62, 40), 1, .46); GOLD = mat('gold', (255, 198, 84), 1, .22)
JADE = mat('jade', (66, 150, 122), .55, .28); TOAD = mat('toad', (92, 132, 96), .85, .36); EYE = mat('eye', (16, 10, 8), .2, .06)
RUBY = mat('ruby', (214, 32, 30), .3, .08, .35); IVORY = mat('ivory', (246, 232, 200), .1, .3); MOUTH = mat('mouth', (110, 28, 24), .1, .45)
def obj(name, bm, m, smooth=True):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); S.collection.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth = smooth
    return o
def ell(c, r, m, rot=None, sub=3, name='e'):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)
    for v in bm.verts:
        p = Vector((v.co.x*r[0], v.co.y*r[2], v.co.z*r[1]))
        if rot: p.rotate(rot)
        v.co = p + V(*c)
    return obj(name, bm, m)
def tube(pts, radii, m, n=10, name='t', closed=False):
    P = [V(*p) for p in pts]; bm = bmesh.new(); rings = []; up = Vector((0, 0, 1)); N = len(P)
    for i in range(N):
        d = (P[(i+1) % N] - P[i-1]) if closed else (P[min(i+1, N-1)] - P[max(i-1, 0)])
        d.normalize(); a = d.cross(up if abs(d.z) < .95 else Vector((1, 0, 0))).normalized(); b = d.cross(a)
        rings.append([bm.verts.new(P[i] + (a*math.cos(2*PI*k/n) + b*math.sin(2*PI*k/n))*radii[i]) for k in range(n)])
    for i in range(N if closed else N-1):
        A, B = rings[i], rings[(i+1) % N]
        for k in range(n): bm.faces.new((A[k], A[(k+1) % n], B[(k+1) % n], B[k]))
    if not closed: bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj(name, bm, m)
def curve(ctrl, r0, r1, m, steps=18, n=8):
    def bez(t):
        a = [Vector(c) for c in ctrl]
        while len(a) > 1: a = [a[i].lerp(a[i+1], t) for i in range(len(a)-1)]
        return tuple(a[0])
    return tube([bez(i/steps) for i in range(steps+1)], [r0 + (r1-r0)*i/steps for i in range(steps+1)], m, n)
def ring(r, y, t, m, n=96): return tube([(r*math.sin(2*PI*i/n), y, r*math.cos(2*PI*i/n)) for i in range(n)], [t]*n, m, 10, closed=True)
def join(objs, name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.join(); o = bpy.context.object; o.name = o.data.name = name; return o
def fuse(objs, name, voxel, smooth=4):
    o = join(objs, name); md = o.modifiers.new('r', 'REMESH'); md.mode = 'VOXEL'; md.voxel_size = voxel; md.use_smooth_shade = True
    sm = o.modifiers.new('s', 'SMOOTH'); sm.iterations = smooth; sm.factor = .6
    bpy.ops.object.modifier_apply(modifier='r'); bpy.ops.object.modifier_apply(modifier='s'); return o

# ---------- body ----------
PROF = [(.02,.13),(.40,.14),(.46,.19),(.42,.24),(.50,.33),(.63,.52),(.72,.74),(.735,.86),(.72,.98),(.66,1.16),(.54,1.34),(.40,1.47),(.30,1.53),(.33,1.57),(.31,1.62),(.21,1.66),(.19,1.72),(.23,1.75),(.02,1.77)]
def rad(y):
    for (r0, y0), (r1, y1) in zip(PROF[2:], PROF[3:]):
        if y0 <= y <= y1: return r0 + (r1-r0)*(y-y0)/(y1-y0 or 1)
    return .3
def lathe(prof, m, n=128, name='body'):
    bm = bmesh.new(); R = [[bm.verts.new(V(r*math.sin(2*PI*k/n), y, r*math.cos(2*PI*k/n))) for k in range(n)] for r, y in prof]
    for a, b in zip(R, R[1:]):
        for k in range(n): bm.faces.new((a[k], a[(k+1) % n], b[(k+1) % n], b[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj(name, bm, m)
def surf(a, y, out=.008): r = rad(y)+out; return (r*math.sin(a), y, r*math.cos(a))
body = [lathe(PROF, BRONZE)]
for y, t in [(.33,.022),(.52,.016),(.74,.03),(.98,.03),(1.16,.016),(1.34,.022),(1.47,.016)]: body.append(ring(rad(y)+.004, y, t, GOLD))
body += [ring(.33, 1.57, .022, GOLD), ring(.23, 1.745, .022, GOLD), ring(.45, .19, .028, GOLD)]
for k in range(56):  # studs
    a = 2*PI*k/56
    for y in (.74, .98): body.append(ell(surf(a, y, .03), (.017,)*3, GOLD, sub=2))
for k in range(16):  # cloud scrolls between the bands
    a = 2*PI*(k+.5)/16; s = 1 if k % 2 else -1
    pts = [surf(a + s*(.155 - .0042*i)*math.cos(i*.34)*(1-i/44)/.8*.9, .615 + .083*(1-i/40)*math.sin(i*.34)) for i in range(36)]
    body.append(tube(pts, [.012*(1-i/50) for i in range(36)], GOLD, 7))
    pts = [surf(a + s*.12*math.cos(i*.36)*(1-i/40), 1.255 + .058*(1-i/40)*math.sin(i*.36)) for i in range(32)]
    body.append(tube(pts, [.01*(1-i/45) for i in range(32)], GOLD, 7))
for k in range(16):  # lotus petals: foot and shoulder
    a = 2*PI*k/16
    for y0, y1, w in ((.50, .27, .17), (1.36, 1.50, .15)):
        for side in (-1, 1): body.append(tube([surf(a + side*w*math.sin(PI*(.5+t/2)), y0+(y1-y0)*t, .012) for t in [i/12 for i in range(13)]], [.011]*13, GOLD, 7))
        body.append(ell(surf(a, y0+(y1-y0)*.35, .006), (.028, .045, .016), JADE, rot=None, sub=2)) if k % 2 == 0 else None
for k in range(8):   # jade cabochons under each dragon
    a = 2*PI*k/8
    body.append(ell(surf(a, .86, .012), (.052, .052, .052), JADE)); r = surf(a, .86, .035)
    body.append(tube([(r[0]+.066*math.cos(a)*math.cos(t), r[1]+.066*math.sin(t), r[2]-.066*math.sin(a)*math.cos(t)) for t in [2*PI*i/24 for i in range(24)]], [.011]*24, GOLD, 8, closed=True))
for k in range(24):  # crown of the lid
    a = 2*PI*k/24
    body.append(curve([(.21*math.sin(a), 1.75, .21*math.cos(a)), (.17*math.sin(a), 1.80, .17*math.cos(a)), (.09*math.sin(a), 1.81, .09*math.cos(a))], .02, .006, GOLD, 8, 6))
body += [ell((0, 1.83, 0), (.115, .085, .115), GOLD), ell((0, 1.93, 0), (.062, .062, .062), RUBY), ring(.085, 1.885, .012, GOLD, 40)]
# base
body += [lathe([(.02,0),(1.22,0),(1.24,.05),(1.18,.09),(1.20,.12),(1.14,.14),(.02,.14)], DARK, 128, 'base'), ring(1.22,.055,.02,GOLD), ring(1.15,.14,.014,GOLD), ring(.62,.142,.012,GOLD)]
for k in range(40): a = 2*PI*k/40; body.append(ell((1.215*math.sin(a), .085, 1.215*math.cos(a)), (.022,.02,.022), GOLD, sub=2))
BODY = join(body, 'body')

# ---------- dragon head (local: faces +z, pivot = jar centre) ----------
def mir(f): return [f(-1), f(1)]
skin = [curve([(0,1.19,.58),(0,1.30,.74),(0,1.17,.82)], .125, .105, GOLD), ell((0,1.17,.85),(.135,.11,.13),GOLD), ell((0,1.155,.985),(.082,.055,.12),GOLD), ell((0,1.175,1.075),(.085,.05,.05),GOLD)]
skin += mir(lambda s: ell((s*.06,1.235,.91),(.06,.036,.07),GOLD)) + mir(lambda s: ell((s*.1,1.12,.85),(.06,.055,.09),GOLD)) + mir(lambda s: ell((s*.048,1.205,1.095),(.032,.028,.032),GOLD))
head = [fuse(skin, 'skin', .011, 3)]
for s in (-1, 1):
    head += [ell((s*.075,1.205,.955),(.033,.033,.026),IVORY), ell((s*.082,1.205,.98),(.018,.022,.012),EYE), ell((s*.052,1.215,1.12),(.012,.01,.012),EYE),
      curve([(s*.035,1.25,.89),(s*.095,1.275,.93),(s*.13,1.235,.90)], .02, .006, BRONZE, 12),
      curve([(s*.07,1.25,.84),(s*.13,1.39,.79),(s*.13,1.41,.66),(s*.17,1.46,.62)], .033, .004, IVORY, 18), curve([(s*.122,1.37,.76),(s*.19,1.39,.78),(s*.21,1.45,.78)], .016, .003, IVORY, 10),
      curve([(s*.06,1.165,1.10),(s*.19,1.19,1.14),(s*.22,1.08,1.02),(s*.29,1.10,.99)], .011, .003, GOLD, 22),
      curve([(s*.11,1.20,.83),(s*.21,1.28,.76),(s*.19,1.27,.70)], .034, .003, GOLD)]
    for i, (dy, dz, L) in enumerate([(.09,.79,.13),(.04,.78,.16),(-.02,.79,.14),(-.06,.82,.10)]):
        head.append(curve([(s*.11,1.15+dy,dz),(s*(.13+L),1.17+dy*1.6,dz-.04),(s*(.12+L*1.2),1.13+dy*1.8,dz-.12)], .03, .002, BRONZE if i % 2 else GOLD, 12))
    for i in range(5):
        z = .93 + .042*i; L = .05 if i == 4 else .026
        head.append(curve([(s*(.066-.004*i),1.125,z),(s*(.068-.004*i),1.125-L,z+.004)], .011, .001, IVORY, 4, 6))
for i in range(9):  # scales and spine down the neck
    t = i/8; c = Vector((0,1.19,.58)).lerp(Vector((0,1.30,.74)), t).lerp(Vector((0,1.30,.74)).lerp(Vector((0,1.17,.82)), t), t)
    head.append(curve([(0,c.y+.1,c.z),(0,c.y+.19-.03*t,c.z-.03),(0,c.y+.17-.03*t,c.z-.09)], .026, .002, BRONZE, 8, 6))
    for j in range(-4, 5):
        a = j*.55 + (.27 if i % 2 else 0)
        head.append(ell((.118*math.sin(a), c.y+.11*math.cos(a), c.z), (.032,.015,.036), GOLD if (i+j) % 3 else BRONZE, sub=2))
head.append(ell((0,1.115,.95),(.055,.016,.1),MOUTH, sub=2))
HEAD = join(head, 'head')
jaw = [fuse([ell((0,1.055,.955),(.072,.026,.125),GOLD), ell((0,1.075,1.07),(.048,.026,.038),GOLD), ell((0,1.075,.86),(.08,.04,.06),GOLD)], 'j', .01, 2), ell((0,1.08,.95),(.05,.012,.1),MOUTH,sub=2)]
for s in (-1,1):
    for i in range(4): z = .97+.038*i; jaw.append(curve([(s*.052,1.072,z),(s*.056,1.115 if i==3 else 1.098,z)], .009, .001, IVORY, 3, 6))
for i in range(5): x = (i-2)*.028; jaw.append(curve([(x,1.04,.93),(x*1.4,.97,.91),(x*1.6,.95,.95)], .014, .002, BRONZE, 10, 6))
JAW = join(jaw, 'jaw'); 
# pivot of the jaw at its hinge
S.cursor.location = V(0,1.1,.86); bpy.ops.object.select_all(action='DESELECT'); JAW.select_set(True); bpy.context.view_layer.objects.active = JAW; bpy.ops.object.origin_set(type='ORIGIN_CURSOR')

# ---------- toad (local: faces +z = outward, sits at origin) ----------
sk = [ell((0,.17,-.01),(.17,.13,.19),TOAD), ell((0,.31,.09),(.135,.1,.12),TOAD), ell((0,.335,.17),(.105,.06,.08),TOAD)]
for s in (-1,1):
    sk += [ell((s*.16,.11,-.07),(.09,.09,.13),TOAD), ell((s*.19,.04,.02),(.06,.035,.11),TOAD), curve([(s*.1,.2,.09),(s*.16,.11,.17),(s*.13,.03,.2)], .05, .032, TOAD),
           ell((s*.075,.405,.11),(.058,.055,.055),TOAD)]
    for i in (-1,0,1): sk.append(curve([(s*.13,.03,.2),(s*.13+i*.045,.018,.27)], .022, .011, TOAD, 5))
toad = [fuse(sk, 'ts', .011, 3)]
me = toad[0].data
for v in me.vertices:
    n = noise.noise(v.co*19); 
    if n > .28: v.co += v.normal*(n-.28)*.03
for s in (-1,1): toad += [ell((s*.083,.42,.147),(.034,.034,.024),GOLD), ell((s*.086,.422,.169),(.026,.013,.008),EYE)]
toad += [ell((0,.325,.243),(.068,.03,.02),MOUTH), tube([(.09*math.sin(a), .325+.04*math.cos(a), .243-.03*abs(math.sin(a))) for a in [2*PI*i/28 for i in range(28)]], [.012]*28, GOLD, 8, closed=True)]
for i in range(18): a = random.uniform(-2.6,2.6); h = random.uniform(.2,.27); toad.append(ell((.14*math.sin(a)*random.uniform(.6,1), h, -.02-.15*math.cos(a)*.8), (.016,)*3, TOAD if i%3 else GOLD, sub=2))
TD = join(toad, 'toad')
BALL = ell((0,0,0), (.07,)*3, mat('ball', (255,214,110), 1, .08), sub=4, name='ball')

# ---------- baked cavity + patina into vertex colours ----------
S.render.engine = 'CYCLES'; S.cycles.samples = 24; S.cycles.device = 'CPU'
w = bpy.data.worlds.new('w'); S.world = w; w.light_settings.distance = .16
for o in (BODY, HEAD, JAW, TD, BALL):
    me = o.data; at = me.color_attributes.new('Col', 'BYTE_COLOR', 'CORNER'); me.color_attributes.active_color = at
    for x in (BODY, HEAD, JAW, TD, BALL): x.hide_render = x is not o and not (o in (HEAD, JAW) and x in (HEAD, JAW))
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.bake(type='AO', target='VERTEX_COLORS')
    for poly in me.polygons:
        nm = me.materials[poly.material_index].name
        for li in poly.loop_indices:
            co = o.matrix_world @ me.vertices[me.loops[li].vertex_index].co
            ao = at.data[li].color_srgb[0]; k = .28 + .72*ao**1.2
            n = noise.fractal(co*4.2, 1, 2, 4); g = max(0, min(1, (n*.9 + (1-ao)*1.1 - .55)*1.6)) if nm.split('.')[0] in ('bronze','dark','toad') else max(0, (1-ao)-.55)*.9
            f = 1 + .13*noise.noise(co*31)
            at.data[li].color_srgb = (min(1,k*f*(1-g*.45)), min(1,k*f*(1+g*.25)), min(1,k*f*(1+g*.55)), 1)
for x in (BODY, HEAD, JAW, TD, BALL): x.hide_render = False
bpy.ops.export_scene.gltf(filepath=sys.argv[-1], export_format='GLB', export_apply=True)
print('tris', sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in (BODY, HEAD, JAW, TD)))
