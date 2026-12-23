# أغراض سلسلة «بهالمدينة» ببلندر -> x/web/models/bihal_props.glb : لفة فلافل، گلاص ماي، مرجوحة عملاقة، سد ووادي، قصر المختار
# python3 props.py ../../x/web/models/bihal_props.glb   نظام three.js: y فوق، z للكاميرا
import bpy, sys, math, os, numpy as np
from mathutils import Vector, noise
from mathutils.bvhtree import BVHTree
R = np.random.default_rng(3); PI = math.pi; bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
lin = lambda h: np.array([((c/255)/12.92 if c/255 <= .04045 else (((c/255)+.055)/1.055)**2.4) for c in (int(h[i:i+2], 16) for i in (1, 3, 5))])
sm = lambda a, b, t: (lambda t: t*t*(3-2*t))(np.clip((t-a)/(b-a), 0, 1))
def fbm(x, y, z=0, o=4): return sum(noise.noise(Vector((x*2**i, y*2**i, z*2**i+i*7)))/2**i for i in range(o))
def mat(name, rough, metal=0., alpha=1.):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; nt.links.new(a.outputs['Color'], b.inputs['Base Color'])
    if alpha < 1: b.inputs['Alpha'].default_value = alpha
    return m
M = {'matte': mat('matte', .75), 'soft': mat('soft', .45), 'gold': mat('gold', .22, .9), 'steel': mat('steel', .35, .8), 'glass': mat('glass', .05, 0, .32), 'water': mat('water', .08), 'land': mat('land', .95)}
class Obj:
    def __init__(s, name, pivot=(0, 0, 0)): s.n, s.p, s.V, s.F, s.C, s.M = name, np.array(pivot, float), [], [], [], []
    def add(s, V, F, C, m, flat=False):
        V = np.asarray(V, float); C = np.asarray(C, float); C = np.tile(C, (len(V), 1)) if C.ndim == 1 else C
        if flat: V2 = [V[i] for f in F for i in f]; C2 = [C[i] for f in F for i in f]; k = 0; F2 = []
        if flat:
            for f in F: F2.append(tuple(range(k, k+len(f)))); k += len(f)
            V, C, F = np.array(V2), np.array(C2), F2
        b = len(s.V); s.V += list(V); s.C += list(C); s.F += [tuple(i+b for i in f) for f in F]; s.M += [m]*len(F); return s
    def box(s, c, d, col, m='matte', rot=None, bev=.0, jit=.10):
        x, y, z = np.array(d)/2; e = bev; V = []; F = []
        for ax in range(3):
            for sg in (-1, 1):
                o = [i for i in range(3) if i != ax]; q = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; b = len(V)
                for a_, b_ in q: p = np.zeros(3); H = [x, y, z]; p[ax] = sg*H[ax]; p[o[0]] = a_*(H[o[0]]-e); p[o[1]] = b_*(H[o[1]]-e); V.append(p)
                f = (b, b+1, b+2, b+3); n = np.cross(V[b+1]-V[b], V[b+2]-V[b]); F.append(f if n[ax]*sg > 0 else f[::-1])
        V = np.array(V)
        if rot: r = np.array(Vector((0, 0, 0)).to_tuple()); from mathutils import Euler; E = np.array(Euler(rot).to_matrix()); V = V@E.T
        return s.add(V+np.array(c), F, np.asarray(col)*(1+R.uniform(-jit, jit)), m, True)
    def tube(s, P, r, col, m='matte', n=12, cap=True):
        P = np.asarray(P, float); r = np.broadcast_to(np.asarray(r, float), (len(P),)); K = len(P); V = []; up = np.array([.13, 1, .21])
        for i in range(K):
            d = P[min(i+1, K-1)]-P[max(i-1, 0)]; d = d/np.linalg.norm(d); a = np.cross(d, up); a /= np.linalg.norm(a); b = np.cross(d, a); V += [P[i]+(a*math.cos(2*PI*k/n)+b*math.sin(2*PI*k/n))*r[i] for k in range(n)]
        F = [(i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k) for i in range(K-1) for k in range(n)]; F += [tuple(range(n))[::-1], tuple((K-1)*n+k for k in range(n))] if cap else []
        col = np.asarray(col, float); return s.add(V, F, np.repeat(col, n, 0) if col.ndim == 2 else col, m)
    def lathe(s, prof, c, col, m='matte', n=40, sx=1, sz=1):
        P = [(c[0]+r*math.cos(2*PI*k/n)*sx, c[1]+y, c[2]+r*math.sin(2*PI*k/n)*sz) for r, y in prof for k in range(n)]; F = [(i*n+k, (i+1)*n+k, (i+1)*n+(k+1) % n, i*n+(k+1) % n) for i in range(len(prof)-1) for k in range(n)]; col = np.asarray(col, float); return s.add(P, F, np.repeat(col, n, 0) if col.ndim == 2 else col, m)
    def ball(s, c, r, col, m='matte', nz=0., n=18):
        V = []; C = []
        for i in range(n+1):
            for k in range(2*n):
                a, b = PI*i/n, PI*k/n; d = np.array([math.sin(a)*math.cos(b), math.cos(a), math.sin(a)*math.sin(b)]); q = 1+nz*fbm(*(d*2.6), 3); V.append(np.array(c)+d*np.array(r)*q); C.append(np.asarray(col)*(1+1.6*nz*fbm(*(d*4), 9)))
        F = [(i*2*n+k, i*2*n+(k+1) % (2*n), (i+1)*2*n+(k+1) % (2*n), (i+1)*2*n+k) for i in range(n) for k in range(2*n)]; return s.add(V, F, C, m)
    def out(s, ao=True, far=1.0, floor=.35):
        V = np.array(s.V); C = np.array(s.C); me = bpy.data.meshes.new(s.n); L = V-s.p; me.from_pydata([(x, -z, y) for x, y, z in L], [], s.F); ms = list(dict.fromkeys(s.M)); [me.materials.append(M[m]) for m in ms]; me.polygons.foreach_set('material_index', [ms.index(m) for m in s.M]); me.polygons.foreach_set('use_smooth', [True]*len(s.F)); me.update()
        if ao:
            n = np.empty(len(V)*3); me.vertices.foreach_get('normal', n); n = n.reshape(-1, 3); n = np.stack([n[:, 0], n[:, 2], -n[:, 1]], -1); bvh = BVHTree.FromPolygons([tuple(v) for v in V], s.F); D = R.normal(size=(14, 3)); D /= np.linalg.norm(D, axis=1, keepdims=True); A = []
            for p, q in zip(V, n):
                k = 0
                for d in D: d = d if d@q > 0 else -d; h = bvh.ray_cast(Vector(p+q*far*.03), Vector(d), far); k += 0 if h[0] is None else 1-h[3]/far
                A.append(1-(1-floor)*k/14)
            C = C*np.array(A)[:, None]
        at = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.concatenate([np.clip(C, 0, 1), np.ones((len(C), 1))], 1).reshape(-1)); me.color_attributes.active_color = at; o = bpy.data.objects.new(s.n, me); S.collection.objects.link(o); print(s.n, len(s.F)); return o
# ---------- falafel wrap (about 0.5 long, standing along y) ----------
o = Obj('lafa'); BREAD, PAPER, GREEN, RED, FAL = [lin(c) for c in ('#e2b676', '#f7efe0', '#5fae3a', '#d8402c', '#8a5a24')]
t = np.linspace(0, 1, 24); a = np.linspace(0, 2.35*PI, 70); V = []; C = []
for y in np.linspace(-.24, .20, 14):
    for q in a: r = .085+.012*q/PI+.010*fbm(q, y*6); V.append((r*math.cos(q), y+.018*math.sin(q*3)*(y > .15), r*math.sin(q))); C.append(BREAD*(.95+.35*fbm(q*2, y*14, 2))*(1-.45*max(0, fbm(q*3, y*20, 5))))
o.add(V, [(i*70+k, i*70+k+1, (i+1)*70+k+1, (i+1)*70+k) for i in range(13) for k in range(69)], C, 'soft')
for i in range(9): q = i*2.4; o.ball((.045*math.cos(q)*(i > 0), .205+.02*(i % 3), .045*math.sin(q)*(i > 0)), (.040, .036, .040), FAL, 'matte', .16, 10)
for i in range(22): q = R.uniform(0, 2*PI); r = R.uniform(.03, .10); x, z = r*math.cos(q), r*math.sin(q); tt = np.linspace(0, 1, 6); o.tube([(x*(1+.5*k), .17+.11*k-.05*k*k, z*(1+.5*k)+.02*math.sin(k*5+i)) for k in tt], .013*(1-.6*tt), GREEN*(.7+.7*R.random()), 'soft', 6)
for i in range(5): q = i*1.3; o.ball((.075*math.cos(q), .215, .075*math.sin(q)), (.03, .010, .03), RED, 'soft', .05, 8)
pp = [(.02, -.27), (.095, -.26), (.118, -.18), (.125, -.02), (.130, .03)]; o.lathe(pp, (0, 0, 0), PAPER, 'soft', 28)
for i in range(7): y = -.22+i*.036; o.tube([(math.cos(q)*.128, y+.02*math.sin(q), math.sin(q)*.128) for q in np.linspace(0, 2*PI, 30)], .004, RED if i % 2 else lin('#2f7d4a'), 'soft', 5)
o.out(far=.1)
# ---------- glass of water ----------
o = Obj('glass'); o.lathe([(.055, -.10), (.075, .10), (.068, .10), (.050, -.085), (.001, -.085)], (0, 0, 0), lin('#e8f6ff'), 'glass', 28); o.lathe([(.001, -.08), (.050, -.08), (.064, .055), (.001, .055)], (0, 0, 0), lin('#7cc9f2'), 'water', 28); o.out(ao=False)
# ---------- giant swing: frame + seat (pivot on the bar at y 6.4) ----------
WOOD, WOOD2, ROPE = lin('#a56a38'), lin('#7c4a26'), lin('#d9bd86')
def log(o, a, b, r, col): a, b = np.array(a, float), np.array(b, float); t = np.linspace(0, 1, 22); P = a+np.outer(t, b-a); P[:, 0] += .05*np.sin(t*7+a[0]); o.tube(P, r*(1+.06*np.sin(t*23+a[2])), np.array([col*(1+.35*fbm(q*9, a[0], a[2])) for q in t]), 'matte', 14); [o.tube([b+(b-a)/np.linalg.norm(b-a)*e, b+(b-a)/np.linalg.norm(b-a)*(e+.02)], r*k, col*c, 'matte', 14) for e, k, c in ((.0, .98, 1.35), (.02, .6, .8), (.04, .3, 1.4))]
o = Obj('swing')
for s in (-1, 1):
    for z in (-1.5, 1.5): log(o, (s*3.45, 0, z), (s*3.15, 6.75, -z*.06), .20, WOOD)
    log(o, (s*3.42, 2.2, -1.25), (s*3.42, 2.2, 1.25), .12, WOOD2)
    for k in range(9): y = 6.2+k*.05; o.tube([(s*3.17+.34*math.cos(q), y+.03*math.sin(q), .30*math.sin(q)) for q in np.linspace(0, 2*PI, 22)], .032, ROPE*(.8+.3*R.random()), 'matte', 7)
log(o, (-3.7, 6.42, 0), (3.7, 6.42, 0), .22, WOOD); o.out(far=1.2)
o = Obj('seat', (0, 6.4, 0)); rp = lambda x0, x1, z: o.tube([(x0+(x1-x0)*t, 6.4+(1.05-6.4)*t, z*t+.02*math.sin(t*60)) for t in np.linspace(0, 1, 70)], .055*(1+.22*np.sin(np.linspace(0, 150, 70))), ROPE, 'matte', 8)
for s in (-1, 1): [rp(s*2.35, s*2.55, z) for z in (-.75, .75)]
for i in range(7): z = -.84+i*.28; o.box((0, 1.0+.05*math.sin(i*2), z), (5.5, .13, .25), WOOD*(.85+.3*R.random()), 'matte', (0, .01*math.sin(i*5), 0), .02)
for s in (-1, 1): o.box((s*2.5, .88, 0), (.22, .16, 2.0), WOOD2, 'matte', None, .02)
o.out(far=.8)
# ---------- the mukhtar's palace (3 wide), gold domes ----------
o = Obj('qasr'); CREAM, TERRA, GOLD, BLUE = [lin(c) for c in ('#f3e2bd', '#c9774a', '#ffcf5a', '#1f8fa3')]
o.box((0, .10, 0), (3.6, .2, 2.4), TERRA, bev=.02); o.box((0, .28, 0), (3.2, .18, 2.1), CREAM*.9, bev=.02); o.box((0, 1.0, 0), (2.5, 1.3, 1.5), CREAM, bev=.02); o.box((0, 1.70, 0), (2.7, .12, 1.7), GOLD, 'gold', None, .02)
dome = lambda x, y, z, r: (o.lathe([(r*.92, 0), (r*.92, .18*r), (r*1.0, .22*r)]+[(r*(1.08*math.cos(q)**.8), .25*r+1.35*r*math.sin(q)) for q in np.linspace(.05, PI/2-.02, 14)]+[(.03*r, 1.7*r), (.02*r, 2.1*r), (.001, 2.12*r)], (x, y, z), GOLD, 'gold', 36), o.ball((x, y+2.0*r, z), (.07*r,)*3, GOLD, 'gold', 0, 8))
dome(0, 1.75, 0, .72)
for x in (-1.0, 1.0): dome(x, 1.75, .42, .28)
for x in (-1.6, 1.6):
    for z in (-.85, .85): o.lathe([(.20, .3), (.17, .5), (.16, 2.3), (.24, 2.35), (.24, 2.45), (.15, 2.5), (.15, 2.8)], (x, 0, z), CREAM*.97, 'matte', 20); dome(x, 2.8, z, .16); o.lathe([(.171, 1.2), (.171, 1.35)], (x, 0, z), BLUE, 'soft', 20)
def arch(x, y, w, h, z, col, m='soft', d=.02): P = [(x-w/2, y, z+d), (x+w/2, y, z+d)]+[(x+w/2*math.cos(q), y+h-w/2+w*.62*math.sin(q), z+d) for q in np.linspace(0, PI, 14)]; o.add(P, [tuple(range(len(P)))], col, m)
for i in range(5): x = -1.0+i*.5; w = .44 if i == 2 else .30; arch(x, .37, w+.10, 1.0 if i == 2 else .8, .75, GOLD, 'gold', .012); arch(x, .37, w, .94 if i == 2 else .74, .75, lin('#5a2d1c') if i == 2 else BLUE*.8, 'soft', .024)
for i in range(6): o.box((0, .19-.035*i, 1.12+.09*i), (1.0+.06*i, .05, .12), lin('#b8323a'), bev=.005)
o.out(far=.6)
# ---------- the valley: land, dam, lake, river ----------
o = Obj('land'); N = 130; X = np.linspace(-75, 75, N); Zz = np.linspace(-85, 65, N); H = np.zeros((N, N)); V = []; C = []
GR1, GR2, ROCK, SAND = [lin(c) for c in ('#7fb04a', '#4f8a3a', '#a88c72', '#d9c08c')]
def hgt(x, z): w = 15+5*math.sin(z*.05)+3*sm(10, 50, z); s = sm(w, w+22, abs(x)); return s*(20+9*fbm(x*.035, z*.035, 1))+(1-s)*.35*fbm(x*.1, z*.1)-3.2*(1-sm(2.6, 5.2, abs(x-3*math.sin(z*.06))))*(z > 1.5)
for j, z in enumerate(Zz):
    for i, x in enumerate(X): H[j, i] = hgt(x, z); V.append((x, H[j, i], z))
gy, gx = np.gradient(H, Zz[1]-Zz[0], X[1]-X[0])
for j in range(N):
    for i in range(N): sl = math.hypot(gx[j, i], gy[j, i]); n_ = fbm(X[i]*.09, Zz[j]*.09, 4); c = GR1+(GR2-GR1)*np.clip(.5+n_, 0, 1); c = c+(ROCK*(1+.4*fbm(X[i]*.3, H[j, i]*.6, 3))-c)*sm(.95, 1.5, sl+.3*n_); c = c+(SAND-c)*sm(.2, -.8, H[j, i]); C.append(c)
o.add(V, [(j*N+i, (j+1)*N+i, (j+1)*N+i+1, j*N+i+1) for j in range(N-1) for i in range(N-1)], C, 'land'); o.out(ao=False)
o = Obj('trees')
for q in range(260):
    x, z = R.uniform(-62, 62), R.uniform(-70, 55); w = 15+5*math.sin(z*.05)+3*sm(10, 50, z)
    if abs(x) < w+3: continue
    y = hgt(x, z); h = R.uniform(1.6, 3.2); c = lin('#2f6b34')*(.8+.6*R.random()); o.lathe([(.16, -.3), (.13, h*.3)], (x, y, z), lin('#6b4a2e'), 'matte', 6)
    for k in range(3): o.lathe([(.001, h*(.25+.24*k)), (h*(.34-.08*k), h*(.25+.24*k)), (.001, h*(.68+.20*k))], (x, y, z), c*(.85+.15*k), 'matte', 8)
o.out(ao=False)
o = Obj('dam'); CON, CON2 = lin('#d2cbbd'), lin('#9c948a'); TOPY = 14; arcx = np.linspace(-23, 23, 60); fz = lambda x: -4.5*(1-(x/23)**2)
def wall(z_off, y0, y1, th0, th1):
    V = []; C = []
    for k, y in enumerate(np.linspace(y0, y1, 24)):
        t = (y-y0)/(y1-y0)
        for x in arcx: V.append((x, y, fz(x)+z_off(t))); st = max(0, fbm(x*.8, y*.06, 2)); C.append((CON*(1-.10*((k//3) % 2)))*(1-.5*st*(1-t*.5)))
    return V, C
f1 = lambda t: 1.0+4.2*(1-t)**1.6; f2 = lambda t: -1.0; Vv, Cc = wall(f1, -2, TOPY, 0, 0); Fq = [(k*60+i, k*60+i+1, (k+1)*60+i+1, (k+1)*60+i) for k in range(23) for i in range(59)]; o.add(Vv, Fq, Cc, 'matte'); Vv, Cc = wall(f2, -2, TOPY, 0, 0); o.add(Vv, [f[::-1] for f in Fq], Cc, 'matte')
o.add([(x, TOPY, fz(x)+z) for z in (1.0, -1.0) for x in arcx], [(i, i+1, 60+i+1, 60+i) for i in range(59)], CON2, 'matte')
for i in range(0, 59, 2): x = (arcx[i]+arcx[min(i+1, 59)])/2; [o.box((x, TOPY+.4, fz(x)+z), (.22, .8, .22), CON*1.05) for z in (1.0, -1.0)]
for z in (1.0, -1.0): o.tube([(x, TOPY+.8, fz(x)+z) for x in arcx], .13, lin('#c9482f'), 'soft', 8)
for x in (-13.5, -4.5, 4.5, 13.5):
    y = TOPY; z = fz(x); o.box((x, 6.6, z+3.1), (1.5, 17, 3.6), CON*.96, bev=.05); o.box((x, y+1.5, z), (2.6, 3.0, 2.6), CON*1.02, bev=.05); o.lathe([(1.75, 0), (1.5, .35), (.001, 1.7)], (x, y+3.0, z), lin('#c9482f'), 'soft', 4); [arch(x+dx, y+.7, .5, 1.2, z+1.3, lin('#24476b')) for dx in (-.6, .6)]
for x in (-9, 0, 9):
    z = fz(x)+3.4; o.box((x, 3.2, z), (4.4, 5.2, .5), CON2*.8, bev=.05); o.box((x, 3.0, z+.3), (3.5, 4.4, .3), lin('#4d6f86'), 'steel', None, .03)
    for k in range(5): o.box((x, 1.2+k*.9, z+.5), (3.5, .14, .16), lin('#7ea3b8'), 'steel')
    o.tube([(x+.55*math.cos(q), 5.9+.55*math.sin(q), z+.6) for q in np.linspace(0, 2*PI, 26)], .08, lin('#e0a52e'), 'soft', 7)
o.out(far=3)
for nm, y, z0, z1, wid in (('lake', 0, -84, -3.4, 60), ('river', 0, 2, 64, 26)):
    o = Obj(nm); nx, nz = 60, 60; Xs, Zs = np.linspace(-wid, wid, nx), np.linspace(z0, z1, nz); V = []; C = []
    for z in Zs:
        for x in Xs: zz = min(z, fz(max(-23, min(23, x)))-1.0) if nm == 'lake' else z; V.append((x, .10*fbm(x*.5, z*.5, 7), zz)); C.append(lin('#2f8fc0')*(1+.5*fbm(x*.25, z*.4, 1))+lin('#bfe8f5')*.5*max(0, fbm(x*.9, z*1.6, 5)-.35))
    o.add(V, [(j*nx+i, (j+1)*nx+i, (j+1)*nx+i+1, j*nx+i+1) for j in range(nz-1) for i in range(nx-1)], C, 'water'); o.out(ao=False)
bpy.ops.export_scene.gltf(filepath=sys.argv[1], export_format='GLB', export_yup=True, export_vertex_color='MATERIAL', export_texcoords=False, export_animations=False); print('MB', round(os.path.getsize(sys.argv[1])/1e6, 1))
