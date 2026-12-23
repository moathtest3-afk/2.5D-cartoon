# عمارة القصر ببلندر -> x/web/models/palace.glb . نفس أدوات jar.py ونفس الإحداثيات (y فوق)
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jar.py')).read().split('# ---------- body ----------')[0])
LACQ = mat('lacquer', (168, 30, 28), .15, .16); LACQ2 = mat('lacquer2', (112, 22, 26), .15, .25); STONE = mat('stone', (168, 156, 142), .0, .5)
WOOD = mat('wood', (74, 34, 26), .05, .3); PAPER = mat('paper', (255, 112, 58), .0, .6, 1.1); BRZ = mat('bronze2', (150, 104, 58), 1, .34); GLOW = mat('glow', (255, 190, 110), 0, .8, .55); SILK = mat('silk', (196, 30, 34), .1, .45)
def box(c, s, m, bev=.02, rz=0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector((v.co.x*s[0], v.co.y*s[2], v.co.z*s[1]))
    if bev: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(bev, min(s)*.4), segments=2, affect='EDGES', profile=.6)
    if rz:
        for v in bm.verts: v.co.rotate(Vector((0, 0, 0)).to_track_quat('X', 'Z') if False else __import__('mathutils').Euler((0, -rz, 0)))
    for v in bm.verts: v.co += V(*c)
    return obj('b', bm, m, False)
def lathe(prof, m, c=(0,0,0), n=48, ribs=0, depth=0):
    bm = bmesh.new()
    R = [[bm.verts.new(V(c[0]+r*(1-depth*(1-abs(math.sin(ribs*PI*k/n)))**2)*math.sin(2*PI*k/n), c[1]+y, c[2]+r*(1-depth*(1-abs(math.sin(ribs*PI*k/n)))**2)*math.cos(2*PI*k/n))) for k in range(n)] for r, y in prof]
    for a, b in zip(R, R[1:]):
        for k in range(n): bm.faces.new((a[k], a[(k+1) % n], b[(k+1) % n], b[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj('l', bm, m)
def hring(c, r, t, m, n=48): return tube([(c[0]+r*math.sin(2*PI*i/n), c[1], c[2]+r*math.cos(2*PI*i/n)) for i in range(n)], [t]*n, m, 8, closed=True)
def scroll(cx, cy, z, R, s, m, t=.02, turns=1.7):
    N = 34; pts = [(cx + s*R*(1-i/N*.82)*math.cos(i/N*turns*2*PI), cy + R*(1-i/N*.82)*math.sin(i/N*turns*2*PI), z) for i in range(N)]
    return tube(pts, [t*(1-i/N*.7) for i in range(N)], m, 7)
OUT = []
# ---------- column (base at y=0, 6 high) ----------
o = [lathe([(.02,0),(.62,0),(.62,.12),(.54,.16),(.5,.26),(.4,.36),(.02,.36)], STONE),
     lathe([(.355,.34),(.335,5.45),(.33,5.5)], LACQ, n=56)]
for k in range(16):
    a = 2*PI*k/16
    o.append(ell((.5*math.sin(a), .2, .5*math.cos(a)), (.09,.11,.09), STONE, sub=2))
for y in (.42,.56,4.95,5.3): o.append(hring((0,y,0), .362, .032, GOLD))
for k in range(28):
    a = 2*PI*k/28
    for y in (.49, 5.12): o.append(ell((.36*math.sin(a), y, .36*math.cos(a)), (.03,.045,.03), GOLD, sub=2))
body = []; N = 240
def sp(t): a = t*2*PI*3.1; return (.385*math.sin(a), .8+3.9*t, .385*math.cos(a))
body.append(tube([sp(i/N) for i in range(N+1)], [.018+.075*math.sin(PI*min(1, i/N*1.15)*.9+.12) for i in range(N+1)], GOLD, 12))
for i in range(4, N-6, 3):
    p = sp(i/N); q = sp((i+2)/N); nx, nz = p[0]/.385, p[2]/.385
    body.append(curve([(p[0]+nx*.05, p[1]+.04, p[2]+nz*.05), (p[0]+nx*.13, p[1]+.12, p[2]+nz*.13), (q[0]+nx*.09, q[1]+.13, q[2]+nz*.09)], .022, .002, GOLD, 6, 6))
h = sp(1); nx, nz = h[0]/.385, h[2]/.385
body += [ell((h[0]+nx*.07, h[1]+.07, h[2]+nz*.07), (.14,.12,.14), GOLD), ell((h[0]+nx*.18, h[1]+.04, h[2]+nz*.18), (.08,.065,.08), GOLD)]
for s in (-1,1):
    tx, tz = nz*s, -nx*s
    body.append(curve([(h[0]+nx*.07+tx*.06, h[1]+.15, h[2]+nz*.07+tz*.06), (h[0]+tx*.16, h[1]+.34, h[2]+tz*.16), (h[0]-nx*.02+tx*.16, h[1]+.45, h[2]-nz*.02+tz*.16)], .03, .003, IVORY, 10))
    body.append(ell((h[0]+nx*.19+tx*.06, h[1]+.11, h[2]+nz*.19+tz*.06), (.028,)*3, EYE, sub=2))
o += body
for i, (w, y) in enumerate([(.72,5.55),(1.0,5.72),(1.3,5.89)]):   # dougong
    o += [box((0,y,0), (w,.13,.34), LACQ2), box((0,y+.01,0), (.34,.13,w), LACQ2), box((0,y+.085,0), (w+.04,.035,.38), GOLD, .008)]
    for s in (-1,1): o.append(box((s*w/2,y+.02,0), (.12,.17,.38), GOLD))
OUT.append(join(o, 'column'))
# ---------- beam (centred, 9 wide) ----------
o = [box((0,0,0), (9,.46,.34), LACQ, .04), box((0,.25,0), (9,.06,.42), GOLD), box((0,-.25,0), (9,.06,.42), GOLD), box((0,-.33,0), (9,.1,.26), LACQ2)]
for i in range(-8, 9):
    x = i*.52
    if i % 2: o += [scroll(x+.11, 0, .19, .14, 1, GOLD, .016), scroll(x-.11, 0, .19, .14, -1, GOLD, .016)]
    else: o += [ell((x,0,.18), (.09,.09,.05), JADE, sub=3), tube([(x+.115*math.cos(a), .115*math.sin(a), .19) for a in [2*PI*k/24 for k in range(24)]], [.018]*24, GOLD, 7, closed=True)]
OUT.append(join(o, 'beam'))
# ---------- lattice window (centred, 2.3 x 3.8) ----------
o = [box((0,0,-.08), (2.2,3.7,.04), GLOW, 0)]
for s in (-1,1): o += [box((s*1.14,0,0), (.16,3.9,.16), LACQ, .03), box((0,s*1.9,0), (2.44,.16,.18), LACQ, .03), box((s*1.045,0,.02), (.035,3.66,.1), GOLD, .006), box((0,s*1.81,.02), (2.1,.035,.1), GOLD, .006)]
for x in (-.7,-.35,.35,.7): o.append(box((x,0,-.01), (.038,3.62,.06), WOOD, .008))
for y in (-1.45,-1.1,1.1,1.45): o.append(box((0,y,-.005), (2.06,.038,.06), WOOD, .008))
o.append(box((0,0,-.015), (.038,3.62,.06), WOOD, .008))
for rr, t in ((.72,.045),(.56,.022)): o.append(tube([(rr*math.cos(a), rr*math.sin(a), .03) for a in [2*PI*k/64 for k in range(64)]], [t]*64, GOLD, 8, closed=True))
for k in range(8):
    a = 2*PI*k/8 + PI/8; o += [ell((.3*math.cos(a), .3*math.sin(a), .03), (.12,.12,.03), GOLD, sub=2)]
o.append(ell((0,0,.05), (.15,.15,.08), JADE))
for sx in (-1,1):
    for sy in (-1,1): o += [scroll(sx*.78, sy*1.55, .04, .2, -sx, GOLD, .018), ell((sx*1.14, sy*1.9, .1), (.06,.06,.04), GOLD, sub=2)]
OUT.append(join(o, 'window'))
# ---------- lantern (centred) ----------
o = [lathe([(.02,-.34),(.17,-.33),(.3,-.22),(.37,0),(.3,.22),(.17,.33),(.02,.34)], PAPER, n=96, ribs=12, depth=.07)]
for k in range(12):
    a = 2*PI*(k+0)/12; o.append(tube([(r*math.sin(a), y, r*math.cos(a)) for r, y in [(.165,-.33),(.285,-.22),(.352,0),(.285,.22),(.165,.33)]], [.008]*5, GOLD, 6))
for s in (-1,1): o += [lathe([(.02,0),(.17,0),(.18,.04),(.14,.09),(.02,.09)], GOLD, (0, s*.38-.045, 0)), hring((0,s*.34,0), .175, .016, GOLD)]
o += [tube([(0,.42,0),(0,1.9,0)], [.008]*2, WOOD, 6), ell((0,-.52,0), (.055,.06,.055), JADE), hring((0,-.57,0), .06, .014, GOLD, 24)]
for k in range(22):
    a = 2*PI*k/22; rr = .045
    o.append(tube([(rr*.5*math.sin(a), -.59, rr*.5*math.cos(a)), (rr*math.sin(a), -.75, rr*math.cos(a)), (rr*1.25*math.sin(a), -.93-.02*(k%3), rr*1.25*math.cos(a))], [.008,.007,.003], SILK, 5))
OUT.append(join(o, 'lantern'))
# ---------- dais + throne (world coords) ----------
o = []
for i in range(3):
    w, d, y = 5.2-i*.7, 2.7-i*.45, .11+i*.22
    o += [box((0,y,-9.6), (w,.2,d), LACQ2 if i % 2 == 0 else LACQ, .04), box((0,y+.105,-9.6), (w+.05,.025,d+.05), GOLD, .006)]
    for k in range(int(w/.42)):
        x = -w/2+.28+k*.42
        if abs(x) > .5: o.append(tube([(x+.09*math.cos(a), y+.07*math.sin(a), -9.6+d/2+.012) for a in [2*PI*j/20 for j in range(20)]], [.014]*20, GOLD, 6, closed=True))
o.append(box((0,.67,-9.02), (1.0,.012,1.0), SILK, 0))
for s in (-1,1):   # balustrade posts
    for k, (x, z) in enumerate([(2.45,-8.4),(1.75,-8.4),(2.45,-9.4),(2.45,-10.5)]):
        o += [box((s*x,.55,z), (.13,.85,.13), STONE, .02), ell((s*x,1.04,z), (.09,.1,.09), GOLD)]
    o += [box((s*2.1,.78,-8.4), (.6,.07,.07), STONE), box((s*2.45,.78,-9.45), (.07,.07,2.0), STONE)]
o += [box((0,1.0,-10.25), (2.3,.28,.75), LACQ, .06), box((0,1.17,-10.2), (1.9,.1,.6), SILK, .04)]
for s in (-1,1):
    o += [box((s*1.2,1.25,-10.2), (.2,.6,.7), LACQ, .05), box((s*1.2,1.57,-10.2), (.26,.07,.76), GOLD), box((s*1.12,2.2,-10.55), (.2,2.4,.2), LACQ, .05), ell((s*1.12,3.5,-10.55), (.17,.19,.17), GOLD)]
o += [box((0,2.35,-10.62), (2.1,2.2,.1), LACQ2, .03)]
for rr, t, m in ((.82,.06,GOLD),(.66,.025,GOLD)): o.append(tube([(rr*math.cos(a), 2.65+rr*math.sin(a), -10.54) for a in [2*PI*k/80 for k in range(80)]], [t]*80, m, 10, closed=True))
o.append(ell((0,2.65,-10.57), (.6,.6,.04), GOLD, sub=4))
for k in range(24):
    a = 2*PI*k/24; o.append(curve([(.9*math.cos(a), 2.65+.9*math.sin(a), -10.54), (1.06*math.cos(a+.08), 2.65+1.06*math.sin(a+.08), -10.53)], .03, .003, GOLD, 6, 6))
for s in (-1,1):
    for x, y, R in ((.78,1.45,.2),(.36,1.42,.15),(.86,1.85,.13),(.82,3.45,.18),(.42,3.62,.14)): o.append(scroll(s*x, y, -10.54, R, s, GOLD, .028))
    o.append(curve([(0,3.95,-10.55),(s*.7,3.62,-10.55),(s*1.2,3.72,-10.55),(s*1.6,4.05,-10.55)], .09, .02, GOLD, 24, 10))
o += [ell((0,4.03,-10.55), (.13,.15,.13), RUBY), box((0,3.55,-10.6), (2.5,.12,.16), GOLD)]
OUT.append(join(o, 'throne'))
# ---------- incense burner ding (base at y=0) ----------
o = [lathe([(.02,.42),(.28,.43),(.42,.55),(.46,.72),(.4,.86),(.43,.92),(.38,.94),(.02,.9)], BRZ)]
for y, r in ((.58,.438),(.72,.462),(.9,.425)): o.append(hring((0,y,0), r, .018, GOLD))
for k in range(12):
    a = 2*PI*k/12; o.append(ell((.462*math.sin(a), .65, .462*math.cos(a)), (.035,.045,.035), JADE if k % 2 else GOLD, sub=2))
for k in range(3):
    a = 2*PI*k/3; o.append(curve([(.3*math.sin(a),.52,.3*math.cos(a)), (.5*math.sin(a),.34,.5*math.cos(a)), (.3*math.sin(a),.16,.3*math.cos(a)), (.42*math.sin(a),.03,.42*math.cos(a))], .1, .05, BRZ, 18, 12))
for s in (-1,1): o.append(curve([(s*.4,.86,0),(s*.66,.95,0),(s*.66,1.16,0),(s*.4,1.1,0)], .04, .04, GOLD, 16))
o += [lathe([(.38,.93),(.3,1.06),(.14,1.12),(.02,1.13)], GOLD), ell((0,1.18,0), (.08,.08,.08), BRZ)]
OUT.append(join(o, 'ding'))
# ---------- bake occlusion ----------
S.render.engine = 'CYCLES'; S.cycles.samples = 16; S.cycles.device = 'CPU'
w = bpy.data.worlds.new('w'); S.world = w; w.light_settings.distance = .22
for o in OUT:
    me = o.data; at = me.color_attributes.new('Col', 'BYTE_COLOR', 'CORNER'); me.color_attributes.active_color = at
    for x in OUT: x.hide_render = x is not o
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.bake(type='AO', target='VERTEX_COLORS')
    for poly in me.polygons:
        nm = me.materials[poly.material_index].name
        for li in poly.loop_indices:
            co = me.vertices[me.loops[li].vertex_index].co
            ao = at.data[li].color_srgb[0]; k = 1.0 if nm in ('glow', 'paper') else .42 + .58*ao
            f = 1 + .08*noise.noise(co*17)
            at.data[li].color_srgb = (min(1,k*f), min(1,k*f), min(1,k*f), 1)
for x in OUT: x.hide_render = False
bpy.ops.export_scene.gltf(filepath=sys.argv[-1], export_format='GLB', export_apply=True)
print('tris', {o.name: sum(len(p.vertices)-2 for p in o.data.polygons) for o in OUT})
