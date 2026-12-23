# يحسب إضاءة «hay» ببلندر Cycles: شمس بظل ناعم + ضوء السما والانعكاسات والشبابيك والأعمدة، لثلاث أوقات.
# يكتب الخام .npy، وبعده hay_post.py يشيل الحبيبات (OIDN) ويطلع JPG.
# الاستعمال: python3 -X faulthandler hay_bake.py <مجلد التصدير /tmp/hay> <مجلد الإخراج models/hay> [res] [samples] [moods]
import bpy, numpy as np, sys, os, time, math
D, O = sys.argv[1:3]; RES = int(sys.argv[3]) if len(sys.argv) > 3 else 2048; SPP = int(sys.argv[4]) if len(sys.argv) > 4 else 64; MOODS = (sys.argv[5] if len(sys.argv) > 5 else 'day,dusk,night').split(',')
rd = lambda k, w=3: np.fromfile(f'{D}/{k}.bin', np.float32).reshape(-1, w); os.makedirs(O, exist_ok=True)
yz = lambda a: np.stack([a[:, 0], -a[:, 2], a[:, 1]], 1)   # y up -> z up
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 3; sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False; sc.cycles.sample_clamp_indirect = 4
def mesh(name, P, C, Nn=None, weld=True):
    P = yz(P); n = len(P)
    if weld: u, inv = np.unique(np.round(P, 4), axis=0, return_inverse=True); inv = inv.reshape(-1)
    else: u, inv = P, np.arange(n)
    m = bpy.data.meshes.new(name); m.vertices.add(len(u)); m.vertices.foreach_set('co', u.astype(np.float32).ravel()); m.loops.add(n); m.loops.foreach_set('vertex_index', inv.astype(np.int32)); m.polygons.add(n // 3); m.polygons.foreach_set('loop_start', np.arange(0, n, 3, dtype=np.int32)); m.polygons.foreach_set('loop_total', np.full(n // 3, 3, np.int32)); m.update(calc_edges=True)
    a = m.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); a.data.foreach_set('color', np.c_[C, np.ones(n)].astype(np.float32).ravel())
    if Nn is not None:
        m.polygons.foreach_set('use_smooth', np.ones(n // 3, bool)); a = m.attributes.new('custom_normal', 'FLOAT_VECTOR', 'CORNER'); a.data.foreach_set('vector', yz(Nn).astype(np.float32).ravel()); m.update()
    o = bpy.data.objects.new(name, m); sc.collection.objects.link(o); return o
def mat(name, emis=False):
    m = bpy.data.materials.new(name); t = m.node_tree; t.nodes.clear(); out = t.nodes.new('ShaderNodeOutputMaterial'); d = t.nodes.new('ShaderNodeBsdfDiffuse'); a = t.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; t.links.new(a.outputs[0], d.inputs[0])
    if emis: e = t.nodes.new('ShaderNodeEmission'); s = t.nodes.new('ShaderNodeAddShader'); t.links.new(d.outputs[0], s.inputs[0]); t.links.new(e.outputs[0], s.inputs[1]); t.links.new(s.outputs[0], out.inputs[0]); return m, e
    t.links.new(d.outputs[0], out.inputs[0]); return m, None
P, N, C, K = rd('p'), rd('nr'), rd('c'), rd('k', 1)[:, 0]; near = mesh('near', P, C, N); far = mesh('far', rd('fp'), rd('fc')); dp = rd('dp'); dome = mesh('dome', dp, np.tile([.6, .6, .5], (len(dp), 1)))
base, _ = mat('base'); lit, eL = mat('lit', True); lamp, eP = mat('lamp', True)
for m in (base, lit, lamp): near.data.materials.append(m)
for o in (far, dome): o.data.materials.append(base)
near.data.polygons.foreach_set('material_index', np.select([K[::3] == 1, K[::3] == 3], [1, 2], 0).astype(np.int32))
# uv: smart project, then the stage end of the street gets more texels
bpy.context.view_layer.objects.active = near; near.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); t0 = time.time()
bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0, area_weight=0, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
uvl = near.data.uv_layers.active; n = len(P); uv = np.empty(n * 2, np.float32); uvl.data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
# islands via union of triangles that share a (vertex, uv) corner
vi = np.empty(n, np.int32); near.data.loops.foreach_get('vertex_index', vi); key = np.unique(np.c_[vi, np.round(uv * 1e5).astype(np.int64)], axis=0, return_inverse=True)[1].reshape(-1); par = np.arange(key.max() + 1)
def fd(a):
    while par[a] != a: par[a] = par[par[a]]; a = par[a]
    return a
for a, b, c in key.reshape(-1, 3): ra, rb, rc = fd(a), fd(b), fd(c); par[rb] = ra; par[rc] = ra
isl = np.array([fd(a) for a in key]); ids, isl = np.unique(isl, return_inverse=True); cz = np.bincount(isl, P[:, 2]) / np.bincount(isl); cy = np.bincount(isl, P[:, 1]) / np.bincount(isl); cx = np.abs(np.bincount(isl, P[:, 0]) / np.bincount(isl))
w = np.where(cz > -18, 1.9, np.where(cz > -34, 1.1, .6)) * np.where(cx > 9, .45, 1); w = np.where((cx < 7.2) & (cy < .3) & (cz < -30), 1.6, w)
mn = np.stack([np.bincount(isl, uv[:, k]) / np.bincount(isl) for k in (0, 1)], 1); uv = mn[isl] + (uv - mn[isl]) * w[isl][:, None]; uvl.data.foreach_set('uv', uv.ravel())
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=3 / RES, margin_method='FRACTION', rotate=True, scale=True, shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT')
uvl = near.data.uv_layers.active; uvf = np.empty(n * 2, np.float32); uvl.data.foreach_get('uv', uvf); uvf.tofile(f'{O}/uv.bin'); q = uvf.reshape(-1, 3, 2); e1, e2 = q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]; A = np.abs(e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]).sum() / 2; print('islands', len(ids), 'uv used %.2f' % A, 'range', uvf.min(), uvf.max(), 'uv s %.0f' % (time.time() - t0), flush=True)
W = bpy.data.worlds.new('w'); sc.world = W; bg = W.node_tree.nodes['Background']; tc = W.node_tree.nodes.new('ShaderNodeTexCoord'); sp = W.node_tree.nodes.new('ShaderNodeSeparateXYZ'); rp = W.node_tree.nodes.new('ShaderNodeValToRGB'); W.node_tree.links.new(tc.outputs['Generated'], sp.inputs[0]); W.node_tree.links.new(sp.outputs[2], rp.inputs[0]); W.node_tree.links.new(rp.outputs[0], bg.inputs[0])
sd = bpy.data.lights.new('s', 'SUN'); so = bpy.data.objects.new('s', sd); sc.collection.objects.link(so)
lp = P[K == 3]; lamps = []
for q_ in lp:
    if not any(abs(q_[0] - c[0]) + abs(q_[2] - c[2]) < 1.5 for c in lamps): g_ = lp[np.abs(lp - q_).sum(1) < 2]; lamps.append((g_.min(0) + g_.max(0)) / 2)
print('lamps', np.round(lamps, 2).tolist()); PL = []
for c in lamps: d = bpy.data.lights.new('p', 'POINT'); d.shadow_soft_size = .30; o = bpy.data.objects.new('p', d); o.location = (float(c[0]), float(-c[2]), float(c[1])); sc.collection.objects.link(o); PL.append(d)
im = bpy.data.images.new('b', RES, RES, float_buffer=True, alpha=True)
for m in (base, lit, lamp): nd = m.node_tree.nodes.new('ShaderNodeTexImage'); nd.image = im; m.node_tree.nodes.active = nd
from mathutils import Vector
L = {  # az/el like the engine; sun = radiance of a white wall facing it; sky: horizon, zenith
 'day':   dict(d=(118, 47), sun=(1.06, .95, .77), ang=2.4, hor=(.80, .77, .74), top=(.46, .58, .78), lit=(0, 0, 0), lamp=(0, 0, 0)),
 'dusk':  dict(d=(112, 24), sun=(1.15, .66, .34), ang=3.2, hor=(.66, .46, .38), top=(.30, .32, .48), lit=(1.1, .62, .24), lamp=(9, 5.6, 2.4)),
 'night': dict(d=(60, 52), sun=(.17, .22, .38), ang=3.0, hor=(.11, .135, .24), top=(.075, .10, .20), lit=(2.4, 1.28, .43), lamp=(58, 33, 12.5)) }
def bake(direct, indirect, spp):
    sc.cycles.samples = spp; b = sc.render.bake; b.use_pass_direct, b.use_pass_indirect, b.use_pass_color = direct, indirect, False; b.margin = 6; b.margin_type = 'EXTEND'; bpy.ops.object.select_all(action='DESELECT'); near.select_set(True); bpy.context.view_layer.objects.active = near; t = time.time(); bpy.ops.object.bake(type='DIFFUSE', use_clear=True); a = np.empty(RES * RES * 4, np.float32); im.pixels.foreach_get(a); print('   bake %.0fs' % (time.time() - t), flush=True); return a.reshape(RES, RES, 4)[..., :3].copy()
for m in MOODS:
    q = L[m]; print(m, flush=True); az, el = map(math.radians, q['d']); v = Vector((math.cos(el) * math.cos(az), -math.cos(el) * math.sin(az), math.sin(el))); so.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); sd.angle = math.radians(q['ang']); sd.color = q['sun']; sd.energy = math.pi
    r = rp.color_ramp; r.elements[0].position = .5; r.elements[0].color = (*q['hor'], 1); r.elements[1].position = 1; r.elements[1].color = (*q['top'], 1); r.interpolation = 'EASE'
    for d in PL: k = max(q['lamp']) or 1; d.color = tuple(x / k for x in q['lamp']); d.energy = 0
    for e, k in ((eL, 'lit'), (eP, 'lamp')): e.inputs[0].default_value = (*q[k], 1); e.inputs[1].default_value = 1
    # the ramp input is direction z 0..1 (Generated is -1..1 on the sphere): below the horizon stays at the horizon colour
    lv, pv = 1, 0; eP.inputs[1].default_value = 0; bg.inputs[1].default_value = 0; eL.inputs[1].default_value = eP.inputs[1].default_value = 0; sun = bake(True, False, max(12, SPP // 2)); bg.inputs[1].default_value = 1; eL.inputs[1].default_value = lv; eP.inputs[1].default_value = pv
    
    for d in PL: d.energy = max(q['lamp']) * 4 * math.pi ** 2 * .27 ** 2
    ind = bake(False, True, SPP); so.hide_render = True; sky = bake(True, False, SPP); so.hide_render = False
    np.save(f'{D}/{m}_sun.npy', sun.astype(np.float16)); np.save(f'{D}/{m}_amb.npy', (ind + sky).astype(np.float16)); print('   mean', sun[sun > .01].mean().round(3), (ind + sky).mean().round(3), flush=True)
os._exit(0)
