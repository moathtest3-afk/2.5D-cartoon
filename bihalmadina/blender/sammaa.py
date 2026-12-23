# الوحش السمّاع: مجسم كامل ببلندر -> x/web/models/sammaa.glb . أعمى، أذان خفاش عملاقة، فرو خصل، حلگ بسنون.
# python3 sammaa.py ../../x/web/models/sammaa.glb   (pip install bpy). الإحداثيات بنظام three.js: y فوق، z للكاميرا. الطول تقريبا 3.4
# القطع (كل وحدة بمفصلها): body head jaw earL earR armL foreL armR foreR legL legR tail
import bpy, bmesh, sys, math, numpy as np
from mathutils import Vector, noise
from mathutils.bvhtree import BVHTree
R = np.random.default_rng(7); PI = math.pi
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
lin = lambda h: np.array([((c/255)/12.92 if c/255 <= .04045 else (((c/255)+.055)/1.055)**2.4) for c in (int(h[i:i+2], 16) for i in (1, 3, 5))])
def mat(name, rough, metal=0.0, emis=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; nt.links.new(a.outputs['Color'], b.inputs['Base Color']); m.use_backface_culling = False; return m
FUR = mat('fur', .62); SKIN = mat('skin', .42); WET = mat('wet', .12); BONE = mat('bone', .28); CLAW = mat('claw', .22)
INDIGO, VIOLET, LILAC, PALE, DARK = [lin(c) for c in ('#2a2358', '#6a5bd0', '#a99cf0', '#cfc6e2', '#120e2a')]; PINK, MAROON, GUM, TOOTH = [lin(c) for c in ('#e2799f', '#5a1430', '#b8405c', '#fff3d2')]; HORN = lin('#2b2430')
SOLIDS = []   # (verts, faces) in world coordinates, for the occlusion pass
PARTS = {}
def smooth01(a, b, t): t = np.clip((t-a)/(b-a), 0, 1); return t*t*(3-2*t)
def nz(p, s, o=0): return noise.noise(Vector((p[0]*s+o, p[1]*s, p[2]*s)))
def fbm(p, s, o=0): return nz(p, s, o)+.5*nz(p, s*2.1, o+9)+.25*nz(p, s*4.3, o+3)
def raw_fuse(balls, voxel, it=10):
    """balls: (centre, radii) ellipsoids or (a, b, ra, rb) limbs -> one skin"""
    bm = bmesh.new()
    def add(c, r):
        q = bmesh.new(); bmesh.ops.create_icosphere(q, subdivisions=3, radius=1); me = bpy.data.meshes.new('q')
        for v in q.verts: v.co = Vector((v.co.x*r[0]+c[0], v.co.y*r[1]+c[1], v.co.z*r[2]+c[2]))
        q.to_mesh(me); q.free(); bm.from_mesh(me)
    for b in balls:
        if len(b) == 2: add(*b)
        else:
            a, c, ra, rb = np.array(b[0], float), np.array(b[1], float), b[2], b[3]; n = max(3, int(np.linalg.norm(c-a)/(min(ra, rb)*.45)))
            for i in range(n+1): t = i/n; r = ra+(rb-ra)*t; add(a+(c-a)*t, (r, r, r))
    me = bpy.data.meshes.new('f'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('f', me); S.collection.objects.link(o); bpy.context.view_layer.objects.active = o; o.select_set(True)
    md = o.modifiers.new('r', 'REMESH'); md.mode = 'VOXEL'; md.voxel_size = voxel; sm = o.modifiers.new('s', 'SMOOTH'); sm.iterations = it; sm.factor = .6
    bpy.ops.object.modifier_apply(modifier='r'); bpy.ops.object.modifier_apply(modifier='s'); return o
def arr(o):
    me = o.data; v = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', v); n = np.empty(len(me.vertices)*3); me.vertices.foreach_get('normal', n); return v.reshape(-1, 3), n.reshape(-1, 3)
class Part:
    def __init__(s, name, pivot, parent=None): s.name, s.pivot, s.parent, s.chunks = name, np.array(pivot, float), parent, []; PARTS[name] = s
    def mesh(s, V, F, col, m, solid=True):
        V = np.asarray(V, float); s.chunks.append((V, F, np.asarray(col, float), m)); 
        if solid: SOLIDS.append((V, F))
        return s
    def skin(s, o, colour, disp=None, m=SKIN):
        V, N = arr(o); 
        if disp: V = V+N*np.array([disp(p, n) for p, n in zip(V, N)])[:, None]
        o.data.vertices.foreach_set('co', V.reshape(-1)); o.data.update(); V, N = arr(o); C = np.array([colour(p, n) for p, n in zip(V, N)]); F = [tuple(p.vertices) for p in o.data.polygons]
        bpy.data.objects.remove(o); s.mesh(V, F, C, m); return V, N, F
    def tube(s, P, r, col, m, n=12, flat=1.0):
        P = np.asarray(P, float); r = np.asarray(r, float); K = len(P); V = []; up = np.array([.13, 1, .21])
        for i in range(K):
            d = P[min(i+1, K-1)]-P[max(i-1, 0)]; d = d/np.linalg.norm(d); a = np.cross(d, up); a /= np.linalg.norm(a); b = np.cross(d, a)
            for k in range(n): t = 2*PI*k/n; V.append(P[i]+(a*math.cos(t)+b*math.sin(t)*flat)*r[i])
        F = [(i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k) for i in range(K-1) for k in range(n)]+[tuple(range(n))[::-1], tuple((K-1)*n+k for k in range(n))]
        col = np.asarray(col, float); C = np.repeat(col, n, 0) if col.ndim == 2 else np.tile(col, (len(V), 1)); s.mesh(V, F, C, m); return s
    def fur(s, V, N, F, n, keep, L, flow, root, tip, w=.034, out=.42, seed=0):
        """leaf-shaped locks: each one bends along the flow, dark at the root and bright at the tip"""
        T = np.array([t for f in F for t in ((f[0], f[1], f[2]), (f[0], f[2], f[3]))] if len(F[0]) == 4 else F); A, B, C_ = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; ar = np.linalg.norm(np.cross(B-A, C_-A), axis=1); i = R.choice(len(T), n, p=ar/ar.sum()); u, v = R.random(n), R.random(n); k = u+v > 1; u[k], v[k] = 1-u[k], 1-v[k]
        P = A[i]+(B-A)[i]*u[:, None]+(C_-A)[i]*v[:, None]; M = N[T[i, 0]]+(N[T[i, 1]]-N[T[i, 0]])*u[:, None]+(N[T[i, 2]]-N[T[i, 0]])*v[:, None]; M /= np.linalg.norm(M, axis=1, keepdims=True)
        ok = np.array([R.random() < keep(p, q) for p, q in zip(P, M)]); P, M = P[ok], M[ok]; rings = 6; VV, FF, CC = [], [], []
        for p, m in zip(P, M):
            f = np.asarray(flow(p, m), float); f = f-m*(f@m); f = f/(np.linalg.norm(f)+1e-6); sw = np.cross(m, f); cl = .55*nz(p, 3.1, seed); d = m*out*(1+.5*nz(p, 2.2, 5))+f+sw*(cl+R.normal(0, .16)); d /= np.linalg.norm(d); sd = np.cross(d, m); sd /= np.linalg.norm(sd)+1e-6
            l = L(p)*R.uniform(.72, 1.25); ww = w*R.uniform(.75, 1.3)*(.6+.4*l/.22); up = np.cross(sd, d); b0 = len(VV); br = R.uniform(.82, 1.15); r0, t0 = root(p), tip(p)
            for j in range(rings):
                t = j/(rings-1); c = p-m*.02+d*l*t-m*l*.42*t*t*out*1.6+f*l*.22*t*t; q = ww*(math.sin(PI*(.18+.82*t))**.8 if t < 1 else .02); col = (r0+(t0-r0)*t**1.25)*br
                VV += [c-sd*q, c+up*q*.55, c+sd*q]; CC += [col*.86, col*1.12, col*.86]
            for j in range(rings-1):
                for a, b in ((0, 1), (1, 2)): FF.append((b0+j*3+a, b0+j*3+b, b0+j*3+3+b, b0+j*3+3+a))
        s.mesh(VV, FF, CC, FUR, solid=False)
def claw(part, a, d, up, L, r):
    a, d, up = [np.array(q, float) for q in (a, d, up)]; d /= np.linalg.norm(d); t = np.linspace(0, 1, 9); P = a+np.outer(t*L, d)-np.outer(t**2*L*.42, up); part.tube(P, r*(1-t)**.75+.003, HORN*(1+2.2*t[:, None]), CLAW, 10)
down = lambda p, n: (0, -1, 0)
# ---------- body ----------
body = Part('body', (0, .9, 0))
o = raw_fuse([((0, 1.28, .02), (.84, .82, .70)), ((0, 1.02, .05), (.88, .60, .74)), ((0, 1.86, -.10), (.80, .52, .58)), ((-.62, 1.92, -.06), (.36, .34, .34)), ((.62, 1.92, -.06), (.36, .34, .34)), ((0, 2.12, .10), (.46, .34, .40))], .05)
belly = lambda p: smooth01(.62, .30, abs(p[0])*(1.0+.25*max(0, p[1]-1.3)))*smooth01(.2, .42, p[2])*smooth01(.45, .7, p[1])*smooth01(1.98, 1.7, p[1])
V, N, F = body.skin(o, lambda p, n: (INDIGO*.55+(LILAC*.62-INDIGO*.55)*belly(p))*(1+.25*fbm(p, 3)))
body.fur(V, N, F, 5200, lambda p, n: 1-.0*belly(p) if p[1] > .36 else .5, lambda p: .24+.10*smooth01(1.7, 2.2, p[1])*(p[2] < .1)-.10*belly(p), lambda p, n: (p[0]*.25, -1, .12*np.sign(p[2])), lambda p: INDIGO*.42+(VIOLET*.42-INDIGO*.42)*belly(p), lambda p: VIOLET*(.78+.5*smooth01(.6, 2.2, p[1]))+(PALE*.95-VIOLET)*belly(p), .040, .40)
for i in range(9):   # a ragged crest down the back
    t = i/8; y = 2.30-1.35*t; z = -.44-.30*math.sin(PI*min(1, t*1.1)); 
# ---------- legs ----------
for s, k in ((-1, 'L'), (1, 'R')):
    p = Part('leg'+k, (s*.46, .78, .02)); o = raw_fuse([((s*.46, .74, .02), (.36, .40, .38)), ((s*.47, .62, .04), (s*.48, .22, .06), .27, .20), ((s*.48, .13, .20), (.25, .13, .33))], .035)
    V, N, F = p.skin(o, lambda q, n: (INDIGO*.7+(PALE*.42-INDIGO*.7)*smooth01(.34, .16, q[1]))*(1+.35*fbm(q, 6)), lambda q, n: .012*fbm(q, 9))
    p.fur(V, N, F, 1500, lambda q, n: 1.0 if q[1] > .27 else .0, lambda q: .20, down, lambda q: INDIGO*.42, lambda q: VIOLET*.85, .036, .36)
    for j, dx in enumerate((-.15, 0, .15)): p.tube([(s*.48+dx*.8, .15, .38), (s*.48+dx*1.12, .16, .50), (s*.48+dx*1.3, .11, .60)], [.105, .10, .075], PALE*.40, SKIN, 14); claw(p, (s*.48+dx*1.3, .13, .62), (dx*.9, -.1, 1), (0, 1, 0), .25, .066)
# ---------- arms ----------
for s, k in ((-1, 'L'), (1, 'R')):
    sh, el, wr = np.array([s*.80, 1.98, -.02]), np.array([s*1.24, 1.30, .02]), np.array([s*1.20, .66, .34]); a = Part('arm'+k, sh); o = raw_fuse([(sh, (.33, .33, .31)), (sh, el, .27, .20)], .035)
    V, N, F = a.skin(o, lambda q, n: INDIGO*.7*(1+.3*fbm(q, 4))); al = (el-sh)/np.linalg.norm(el-sh); a.fur(V, N, F, 1700, lambda q, n: 1, lambda q: .25, lambda q, n: al+np.array([0, -.5, 0]), lambda q: INDIGO*.42, lambda q: VIOLET*(.95+.25*smooth01(1.5, 2.2, q[1])), .038, .38)
    f = Part('fore'+k, el, 'arm'+k); hd = wr+np.array([-s*.02, -.16, .10]); o = raw_fuse([(el, (.21, .21, .21)), (el, wr, .20, .15), (hd, (.20, .19, .16))], .03)
    V, N, F = f.skin(o, lambda q, n: (INDIGO*.7+(PALE*.42-INDIGO*.7)*smooth01(.78, .58, q[1]))*(1+.35*fbm(q, 6)), lambda q, n: .010*fbm(q, 10)); fl = (wr-el)/np.linalg.norm(wr-el)
    f.fur(V, N, F, 1500, lambda q, n: 1.0 if q[1] > .68 else 0, lambda q: .24, lambda q, n: fl, lambda q: INDIGO*.42, lambda q: VIOLET*.95, .036, .36)
    for j in range(4):
        dx = (j-1.5)*.105; b = hd+np.array([dx, -.06, .08+.02*(1-abs(j-1.5))]); K = [b, b+np.array([dx*.35, -.17, .09]), b+np.array([dx*.5, -.33, .05]), b+np.array([dx*.55, -.42, -.02])]; f.tube(K, [.070, .066, .056, .046], PALE*.40, SKIN, 14); f.tube([K[1]-np.array([0, .03, 0]), K[1], K[1]+np.array([0, .03, 0])], [.05, .082, .05], PALE*.42, SKIN, 12); claw(f, K[3]+np.array([0, .01, 0]), (dx*.3, -1, .18), (0, 0, 1), .30, .046)
    b = hd+np.array([-s*.17, .02, .06]); f.tube([b, b+np.array([-s*.12, -.10, .10]), b+np.array([-s*.15, -.22, .12])], [.07, .062, .048], PALE*.40, SKIN, 14); claw(f, b+np.array([-s*.15, -.21, .12]), (-s*.1, -1, .2), (0, 0, 1), .22, .044)
# ---------- head: blind, a leaf nose, a very wide mouth ----------
HY = 2.55; head = Part('head', (0, 2.24, .14)); EY = np.array([.25, HY+.16, .92])
o = raw_fuse([((0, HY, .42), (.66, .52, .54)), ((0, HY-.04, .74), (.55, .34, .36)), ((0, HY+.22, .62), (.46, .28, .34)), ((-.42, HY-.10, .62), (.24, .22, .30)), ((.42, HY-.10, .62), (.24, .22, .30))], .03, 8)
face = lambda p: smooth01(.52, .74, p[2]+.10*(1-abs(p[0])))*smooth01(HY+.46, HY+.36, p[1])*smooth01(.66, .54, abs(p[0]))
def hdisp(p, n):
    f = face(p); e = min(math.hypot(p[0]-q*EY[0], (p[1]-EY[1])*1.15) for q in (-1, 1)); wr = math.sin((p[1]-HY)*62+3*nz(p, 2.5))*.0075*smooth01(.40, .2, e)*(e > .1)*(p[1] > HY+.0); return f*(.055*math.exp(-(e/.15)**2)-.028*math.exp(-((e-.20)/.04)**2)+wr+.012*fbm(p, 7))
def hcol(p, n):
    e = min(math.hypot(p[0]-q*EY[0], (p[1]-EY[1])*1.15) for q in (-1, 1)); c = PALE*(.80+.18*fbm(p, 5)); c = c+(lin('#8a5a8e')*.8-c)*.75*math.exp(-((e-.17)/.07)**2); c = c+(PINK*.8-c)*.35*smooth01(HY-.02, HY-.24, p[1]); return INDIGO*.6+(c-INDIGO*.6)*face(p)
V, N, F = head.skin(o, hcol, hdisp)
head.fur(V, N, F, 3000, lambda p, n: (1-face(p))**1.6 if p[1] > HY-.34 or p[2] < .45 else 0, lambda p: .22+.10*smooth01(.3, .0, p[2]), lambda p, n: (p[0]*.9, .15-.9*smooth01(HY+.3, HY-.1, p[1]), -1.1), lambda p: INDIGO*.42, lambda p: VIOLET*1.1, .034, .46)
def surf(x, y):  # face surface depth
    q = V[(np.abs(V[:, 0]-x) < .045) & (np.abs(V[:, 1]-y) < .045)]; return q[:, 2].max() if len(q) else .9
for s in (-1, 1):   # sewn lids: a deep crease and crossing thread
    X = np.linspace(-.135, .135, 15); C0 = [(s*EY[0]+x, EY[1]-.03-.045*(1-(x/.135)**2), 0) for x in X]; C0 = [(x, y, surf(x, y)+.004) for x, y, _ in C0]; head.tube(C0, .013+.008*np.sin(np.linspace(0, PI, 15)), DARK, WET, 8)
    for j in (2, 5, 7, 9, 12): x, y, z = C0[j]; sl = .018*(1 if j % 2 else -1); head.tube([(x-sl, y-.062, surf(x-sl, y-.062)), (x-sl*.5, y-.03, surf(x, y-.03)+.024), (x+sl*.5, y+.03, surf(x, y+.03)+.024), (x+sl, y+.062, surf(x+sl, y+.062))], [.0085]*4, lin('#1a1010'), CLAW, 7)
    t = np.linspace(0, 1, 9); B = [(s*(.09+.34*q), EY[1]+.20-.015*q+.05*math.sin(PI*q), 0) for q in t]; head.tube([(x, y, surf(x, y)+.0) for x, y, _ in B], .046*np.sin(PI*(.12+.80*t))+.012, INDIGO*.9, SKIN, 12)
NZ = surf(0, HY+.0); u = np.linspace(0, 2*PI, 40, False)   # leaf nose
lf = lambda k, dz: [(k*.115*math.sin(a)*(1-.35*math.cos(a)), HY+.02+k*(.13*math.cos(a)+(.10 if abs(a) < .01 else 0)*0), NZ+dz) for a in u]
rows = [lf(1.0, -.03), lf(1.04, .03), lf(.86, .065), lf(.60, .035), lf(.05, .05)]; Vn = [p for r_ in rows for p in r_]; head.mesh(Vn, [(i*40+k, i*40+(k+1) % 40, (i+1)*40+(k+1) % 40, (i+1)*40+k) for i in range(4) for k in range(40)], np.repeat(np.array([PALE*.5, PINK*.62, PINK*.78, MAROON*1.2, PINK*.5]), 40, 0), WET)
for s in (-1, 1): head.tube([(s*.035, HY-.02, NZ+.02), (s*.040, HY-.015, NZ+.062)], [.024, .021], DARK*.4, WET, 12)
# upper jaw: palate, gum and teeth on an arc
arc = lambda a, k=1.0: np.array([.50*k*math.sin(a), 0, .60+.44*k*math.cos(a)]); A = np.linspace(-1.42, 1.42, 41); sm = lambda a: .085*abs(a/1.42)**2
MY = HY-.25
head.mesh([p for a in A for p in (arc(a, .98)+[0, MY+sm(a)+.02, 0], arc(a, .55)+[0, MY+sm(a)*.5+.12, 0], np.array([0, MY+.14, .52]))], [(i*3+k, i*3+3+k, i*3+4+k, i*3+1+k) for i in range(40) for k in (0, 1)], np.tile(np.array([GUM*.8, MAROON*.8, DARK]), (41, 1)), WET)
head.tube([arc(a, 1.0)+[0, MY+sm(a), .0] for a in A], .050+.012*np.cos(A), PINK*.52+PALE*.12, SKIN, 14); head.tube([arc(a, .945)+[0, MY+sm(a)-.025, 0] for a in A], [.036]*41, GUM, WET, 12)
def tooth(part, a, y, L, r, sgn, k=.94):
    b = arc(a, k)+[0, y, 0]; t = np.linspace(0, 1, 8); P = b+np.outer(t*L, [0, -sgn, 0])+np.outer(t**2*L*.16, [-math.sin(a), 0, -math.cos(a)*.6]); part.tube(P, r*(1-t**1.6)**.8+.002, TOOTH*(.80+.20*smooth01(0, .35, t))[:, None], BONE, 10)
for i, a in enumerate(np.linspace(-1.22, 1.22, 15)): tooth(head, a, MY+sm(a)-.03, (.12, .17, .11, .25)[i % 4] if i not in (4, 10) else .33, .034 if i not in (4, 10) else .047, 1)
# ---------- jaw (closed at rest rotation, opens by turning around x) ----------
jaw = Part('jaw', (0, HY-.16, .40), 'head'); JY = MY-.10
o = raw_fuse([((0, JY-.10, .74), (.48, .12, .34)), ((-.36, JY-.04, .56), (.16, .13, .26)), ((.36, JY-.04, .56), (.16, .13, .26)), ((0, JY-.15, .82), (.26, .12, .20))], .03, 6)
Vj, Nj, Fj = jaw.skin(o, lambda p, n: (PALE*(.72+.2*fbm(p, 5)))+(INDIGO*.6-PALE*.72)*smooth01(.62, .42, p[2]), lambda p, n: .010*fbm(p, 8))
jaw.fur(Vj, Nj, Fj, 900, lambda p, n: 1.0*(n[1] < .1)*(p[2] < .80 or p[1] < JY-.17), lambda p: .20, lambda p, n: (p[0]*.4, -1, -.5), lambda p: INDIGO*.42, lambda p: VIOLET*1.0, .032, .4)
jaw.tube([arc(a, .96)+[0, JY+sm(a)*.8, 0] for a in A], .046+.012*np.cos(A), PINK*.52+PALE*.12, SKIN, 14); jaw.tube([arc(a, .90)+[0, JY+sm(a)*.8+.025, 0] for a in A], [.034]*41, GUM, WET, 12)
jaw.mesh([p for a in A for p in (arc(a, .92)+[0, JY+sm(a)*.8, 0], arc(a, .5)+[0, JY-.02, 0], np.array([0, JY-.02, .50]))], [(i*3+k, i*3+1+k, i*3+4+k, i*3+3+k) for i in range(40) for k in (0, 1)], np.tile(np.array([GUM*.7, MAROON*.7, DARK]), (41, 1)), WET)
for i, a in enumerate(np.linspace(-1.12, 1.12, 13)): tooth(jaw, a+.05, JY+sm(a)*.8+.03, (.10, .16, .09, .20)[i % 4], .030, -1, .89)
t = np.linspace(0, 1, 16); jaw.tube(np.stack([.03*np.sin(t*5), JY+.02+.05*np.sin(PI*t)-.0*t, .48+.46*t], -1), .15*np.sin(PI*(.30+.66*t))**.6+.005, lin('#d9506e'), WET, 18, .42)
# ---------- ears: huge cupped sails with ribs and veins ----------
for s, k in ((-1, 'L'), (1, 'R')):
    e = Part('ear'+k, (s*.46, HY+.26, .34), 'head'); H_, W_ = 1.42, .50; nu, nv = 27, 34; ax = np.array([s*.52, 1, -.05]); ax /= np.linalg.norm(ax); fr = np.array([s*.30, -.05, 1]); fr -= ax*(fr@ax); fr /= np.linalg.norm(fr); sd = np.cross(ax, fr); base = e.pivot-ax*.10
    prof = lambda v: (math.sin(PI*min(1, .16+.84*v**.80))**.72)*(1-.10*v) if v < 1 else 0.0
    def pt(u, v, off): w = W_*prof(v)+.004; c = .34*(1-v)**.8+.10; return base+ax*(H_*v)+sd*(w*u+s*.10*v*v)+fr*(-(1-u*u)*c*w*1.5+.10*v*v-.05+off+.012*math.sin(u*14)*(1-v)*(off > 0))
    for off, inner in ((.018, True), (-.022, False)):
        Vv = [pt(-1+2*i/(nu-1), j/(nv-1), off*(1-abs(-1+2*i/(nu-1))**6)) for j in range(nv) for i in range(nu)]; C = []
        for j in range(nv):
            for i in range(nu):
                u_, v_ = -1+2*i/(nu-1), j/(nv-1); rim = smooth01(.70, 1.0, max(abs(u_), v_)); vein = max(0, 1-abs(u_-.55*math.sin(3*v_+1.2*np.sign(u_))*v_)*16)*.4+max(0, 1-abs(abs(u_)-.42-.2*math.sin(v_*5))*14)*.35; c = PINK*(.55+.45*v_)*(.42+.58*smooth01(.0, .35, v_)); c = c+(MAROON*1.4-c)*vein; C.append(c+(INDIGO*1.2-c)*rim if inner else INDIGO*(.8+.5*v_))
        F = [(j*nu+i, j*nu+i+1, (j+1)*nu+i+1, (j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)]; e.mesh(Vv, F if s*(1 if inner else -1) > 0 else [f[::-1] for f in F], C, SKIN, solid=inner)
    edge = [pt(-1, v, 0) for v in np.linspace(0, .985, 26)]+[pt(1, v, 0) for v in np.linspace(.985, 0, 26)]; e.tube(edge, .030-.012*np.sin(np.linspace(0, PI, 52)), INDIGO*1.1, SKIN, 8)
    for u0 in (-.45, 0, .45): e.tube([pt(u0*(1-.3*v), v, .012) for v in np.linspace(.08, .86, 16)], .016*(1-np.linspace(0, .85, 16)), PINK*.42, SKIN, 7)
    Vb = np.array([pt(-1+2*i/(nu-1), j/(nv-1), -.022) for j in range(nv) for i in range(nu)]); Nb = np.tile(-fr, (len(Vb), 1)); Fb = [(j*nu+i, j*nu+i+1, (j+1)*nu+i+1, (j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)]
    e.fur(Vb, Nb, Fb, 700, lambda p, n: 1-.75*smooth01(.3, .9, (p-base)@ax/H_), lambda p: .16, lambda p, n: ax+n*.0, lambda p: INDIGO*.5, lambda p: VIOLET*.9, .030, .35)
    for q in range(26): v = R.uniform(.02, .30); u_ = R.choice([-1, 1])*R.uniform(.7, 1); b = pt(u_, v, .01); d = -sd*u_*.6+fr*.5+ax*.7; tt = np.linspace(0, 1, 6); e.tube(b+np.outer(tt*R.uniform(.16, .28), d/np.linalg.norm(d)), .020*(1-tt)**.8+.001, np.outer(.5+.6*tt, LILAC*.8), FUR, 6)
# ---------- tail ----------
tl = Part('tail', (0, .72, -.62)); t = np.linspace(0, 1, 26); P = np.stack([.22*np.sin(t*4.4), .72-.45*np.sin(t*PI*.75)+.55*t**2.4, -.62-1.15*t], -1); tl.tube(P, .15*(1-t)**.7+.035, np.outer(.6+.4*t, INDIGO), SKIN, 14)
Vt = np.array(tl.chunks[0][0]); Nt = Vt-np.repeat(P, 14, 0); Nt /= np.linalg.norm(Nt, axis=1, keepdims=True); Ft = [f for f in tl.chunks[0][1] if len(f) == 4]; tl.fur(Vt, Nt, Ft, 900, lambda p, n: 1, lambda p: .15+.16*smooth01(-1.45, -1.75, p[2]), lambda p, n: (0, .1, -1), lambda p: INDIGO*.42, lambda p: VIOLET+(LILAC-VIOLET)*smooth01(-1.4, -1.8, p[2]), .034, .45)
# ---------- occlusion into the colours, then export ----------
AV, AF = [], []
for V, F in SOLIDS: b = len(AV); AV += [tuple(v) for v in V]; AF += [tuple(i+b for i in f) for f in F]
bvh = BVHTree.FromPolygons(AV, AF); D_ = R.normal(size=(18, 3)); D_ /= np.linalg.norm(D_, axis=1, keepdims=True)
def ao(p, n, step=.03, far=.55):
    k = 0; m = 0
    for d in D_:
        d = d if d@n > 0 else -d; m += 1; h = bvh.ray_cast(Vector(p+n*step), Vector(d), far); k += 0 if h[0] is None else 1-h[3]/far
    return 1-.80*k/m
OBJ = {}; tris = 0
for name, p in PARTS.items():
    V_, F_, C, MI, ms = [], [], [], [], []
    for V, F, c, m in p.chunks:
        b = len(V_); V_ += list(V); C += list(c); 
        if m not in ms: ms.append(m)
        F_ += [tuple(i+b for i in f) for f in F]; MI += [ms.index(m)]*len(F)
    V_ = np.array(V_); C = np.array(C); L = V_-p.pivot; me = bpy.data.meshes.new(name); me.from_pydata([(x, -z, y) for x, y, z in L], [], F_); [me.materials.append(m) for m in ms]; me.polygons.foreach_set('material_index', MI); me.polygons.foreach_set('use_smooth', [True]*len(F_)); me.update()
    n = np.empty(len(V_)*3); me.vertices.foreach_get('normal', n); n = n.reshape(-1, 3); n = np.stack([n[:, 0], n[:, 2], -n[:, 1]], -1)
    A_ = np.array([ao(q, m_) for q, m_ in zip(V_, n)]); bw = np.zeros(len(V_)); b = 0
    for V, F, c, m in p.chunks: bw[b:b+len(V)] = m is BONE; b += len(V)
    A_ = A_+(1-A_)*.72*bw; C = np.clip(C*A_[:, None], 0, 1); at = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.concatenate([C, np.ones((len(C), 1))], 1).reshape(-1)); me.color_attributes.active_color = at
    ob = bpy.data.objects.new(name, me); S.collection.objects.link(ob); pp = PARTS[p.parent].pivot if p.parent else np.zeros(3); q = p.pivot-pp; ob.location = (q[0], -q[2], q[1]); OBJ[name] = ob; tris += sum(len(f)-2 for f in F_)
for name, p in PARTS.items():
    if p.parent: OBJ[name].parent = OBJ[p.parent]
out = sys.argv[1]; bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', export_yup=True, export_apply=False, export_vertex_color='MATERIAL', export_texcoords=False, export_animations=False)
if len(sys.argv) > 2: bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2])
import os; print('triangles', tris, 'MB', round(os.path.getsize(out)/1e6, 1))
