# لقطات تنرندر ببلندر Cycles وتنحط مكان فريمات القصة. الاستعمال: exec هالملف بعد بناء الأغراض، setup()، وبعدها shoot(أول, آخر, fn) والـ fn(i,u) يحرّك
import time
def unao():   # ألوان الأغراض بلا طبقة الظل المحفوظة (Cycles يحسبه بنفسه)
    for m in bpy.data.materials:
        if not m.node_tree: continue
        for n in m.node_tree.nodes:
            if n.bl_idname == 'ShaderNodeMix' and n.inputs[7].is_linked: m.node_tree.links.remove(n.inputs[7].links[0]); n.inputs[7].default_value = (1,1,1,1)
def setup(W=540, H=960, spp=12, world=(.05,.06,.1), bright=1.0, bounces=4):
    unao(); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = bounces; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 6; c.transparent_max_bounces = 6; c.caustics_reflective = False; c.caustics_refractive = False
    sc.render.resolution_x = W; sc.render.resolution_y = H; sc.render.resolution_percentage = 100; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 95; sc.render.use_persistent_data = True; sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = 0
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (*world, 1); b.inputs[1].default_value = bright
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); S.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_fit = 'VERTICAL'; return cam
def look(cam, p, t, fov, f=None):
    a, b = V(*p), V(*t); cam.location = a; cam.rotation_euler = (b-a).to_track_quat('-Z','Y').to_euler(); cam.data.lens = cam.data.sensor_height/2/math.tan(math.radians(fov/2))
    if f: cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = f; cam.data.dof.focus_distance = (b-a).length
def area(p, t, size, col, W): l = bpy.data.lights.new('a','AREA'); l.size = size; l.color = col; l.energy = W; o = bpy.data.objects.new('a', l); S.collection.objects.link(o); o.location = V(*p); o.rotation_euler = (V(*t)-V(*p)).to_track_quat('-Z','Y').to_euler(); return o
def sunl(d, col, W, ang=.03): l = bpy.data.lights.new('s','SUN'); l.color = col; l.energy = W; l.angle = ang; o = bpy.data.objects.new('s', l); S.collection.objects.link(o); o.rotation_euler = V(*d).to_track_quat('-Z','Y').to_euler(); return o
def pmat(name, col, met=0, rough=.5, emit=0, trans=0, ior=1.45, alpha=1):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; k = [((c/255+.055)/1.055)**2.4 if c > 10 else c/255/12.92 for c in col]; b.inputs['Base Color'].default_value = (*k,1); b.inputs['Metallic'].default_value = met; b.inputs['Roughness'].default_value = rough; b.inputs['Transmission Weight'].default_value = trans; b.inputs['IOR'].default_value = ior; b.inputs['Alpha'].default_value = alpha
    if emit: b.inputs['Emission Color'].default_value = (*k,1); b.inputs['Emission Strength'].default_value = emit
    m.cycles.emission_sampling = 'NONE' if emit and emit < 5 else 'AUTO'; return m
def mv(o, p, r=(0,0,0), s=1): o.location = V(*p); o.rotation_euler = Euler((r[0], -r[2], r[1])); o.scale = (s,)*3 if not hasattr(s,'__len__') else (s[0],s[2],s[1])
def shoot(a, b, fn, out='frames', step=1):
    ty = os.environ.get('TEST'); L = [int(x) for x in ty.split(',')] if ty else range(a, b+1, step); t0 = time.time(); n = 0
    for i in L:
        f = f"{'ins' if ty else out}/f{i:05d}.jpg"; mk = f + '.ok'
        if not ty and os.path.exists('ins/ok_%05d' % i): continue
        os.makedirs(os.path.dirname(f), exist_ok=True); os.makedirs('ins', exist_ok=True); fn(i/24, (i-a)/max(1,b-a)); bpy.context.scene.render.filepath = os.path.abspath(f); bpy.ops.render.render(write_still=True); n += 1
    if not ty and step > 1: fill(list(L), b, out)
    print('ins', n, 'frames', round((time.time()-t0)/max(1,n), 2), 's/frame')
def fill(L, b, out):   # الفريمات اللي بين المرندرات: تدفّق بصري باتجاهين
    import cv2, numpy as np; D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); P = lambda i: f"{out}/f{i:05d}.jpg"
    for x, y in zip(L, L[1:]+[None]):
        A = cv2.imread(P(x))
        if y is None:
            for q in range(x+1, b+1): cv2.imwrite(P(q), A, [1, 95])
            continue
        B = cv2.imread(P(y)); ga, gb = cv2.cvtColor(A, 6), cv2.cvtColor(B, 6); f = D.calc(ga, gb, None); g = D.calc(gb, ga, None); h, w = ga.shape; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
        for q in range(x+1, y):
            k = (q-x)/(y-x); U = cv2.remap(A, X-f[..., 0]*k, Y-f[..., 1]*k, 1, borderMode=1); Z = cv2.remap(B, X-g[..., 0]*(1-k), Y-g[..., 1]*(1-k), 1, borderMode=1); cv2.imwrite(P(q), cv2.addWeighted(U, 1-k, Z, k, 0), [1, 95])
