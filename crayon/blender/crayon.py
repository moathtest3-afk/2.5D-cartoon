# علبة الألوان: جسم قلم شمع وراسه، إيد طفل عملاقة (مسك/مفتوحة)، علبة كارتون، كوب، لمبة ميز، قلم رصاص، مساحة، مبراة، فرشاة -> x/web/models/crayon.glb
import os; exec(open(os.path.join(os.environ.get('C25D') or os.path.abspath('.'), 'x', 'blender', 'kit.py')).read())
WAX = mat('wax', (255,255,255), 0, .42); LAB = mat('lab', (255,255,255), 0, .8); BND = mat('bnd', (28,24,32), 0, .7)
SKN = mat('skn', (240,178,140), 0, .55); NAIL = mat('nail', (255,214,196), 0, .3); SLV = mat('slv', (255,150,52), 0, .9); SLV2 = mat('slv2', (255,240,214), 0, .9)
CRD = mat('crd', (24,142,148), 0, .8); CRD2 = mat('crd2', (255,186,60), 0, .8); CRDI = mat('crdi', (226,190,140), 0, .95); CRDB = mat('crdb', (206,166,114), 0, .95)
MUG = mat('mug', (250,246,236), 0, .3); MUGB = mat('mugb', (230,84,70), 0, .35); WAT = mat('wat', (30,104,222), 0, .12)
LMP = mat('lmpr', (232,72,60), .1, .35); PNW = mat('pnw', (250,196,52), 0, .4); PNR = mat('pnr', (226,176,120), 0, .7); PNK = mat('pnk', (244,126,146), 0, .6); ALU = mat('steel', (188,194,206), .95, .24); ERB = mat('erb', (60,120,214), 0, .6); BRI = mat('bri', (96,62,40), 0, .9)
# ---- القلم: نص قطر .5 ، الجسم طوله 1 (ينضرب بالطول)، والراس لحاله
OUT.append(join([lathe([(.001,0),(.45,0),(.5,.03),(.5,1),(.001,1)],WAX,(0,0,0),48), lathe([(.501,.14),(.522,.14),(.522,.86),(.501,.86)],LAB,(0,0,0),48)]+[lathe([(.523,y),(.529,y),(.529,y+.035),(.523,y+.035)],BND,(0,0,0),48) for y in (.17,.23,.76,.82)],'cbody'))
OUT.append(join([lathe([(.5,0),(.485,.05),(.40,.09),(.36,.12),(.15,.80),(.10,.86),(.001,.88)],WAX,(0,0,0),48)],'ctip'))
def fuse(L, m, vox=.07, it=10):
    bm = bmesh.new()
    for c, r in L:
        q = bmesh.new(); bmesh.ops.create_icosphere(q, subdivisions=3, radius=1); me = bpy.data.meshes.new('q')
        for v in q.verts: v.co = V(v.co.x*r+c[0], v.co.z*r+c[1], v.co.y*r+c[2])
        q.to_mesh(me); q.free(); bm.from_mesh(me)
    me = bpy.data.meshes.new('f'); bm.to_mesh(me); bm.free(); me.materials.append(m); o = bpy.data.objects.new('f', me); S.collection.objects.link(o); bpy.context.view_layer.objects.active = o; o.select_set(True)
    a = o.modifiers.new('r','REMESH'); a.mode = 'VOXEL'; a.voxel_size = vox; b = o.modifiers.new('s','SMOOTH'); b.iterations = it; b.factor = .5; bpy.ops.object.modifier_apply(modifier='r'); bpy.ops.object.modifier_apply(modifier='s'); o.select_set(False)
    if not o.data.materials: o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    return o
def chain(P, r0, r1, n=9):
    R_ = []; k = len(P)-1
    for i in range(k):
        for j in range(n): t = j/n; u = (i+t)/k; R_.append((tuple(P[i][a]+(P[i+1][a]-P[i][a])*t for a in range(3)), r0+(r1-r0)*u))
    return R_+[(P[-1], r1)]
# ---- الإيد: نقطة المسك (0,0,0)، والساعد يصعد لفوگ ويمين وورا
def hand(name, F, nails):
    B = chain([(2.0,4.4,-.7),(1.5,3.7,-.3)],1.0,.98)+chain([(.9,3.3,.35),(2.0,3.3,-.95)],.8,.8)+chain([(1.6,4.2,-.5),(2.6,6.2,-1.2),(3.3,7.6,-1.7)],.86,.8)
    for P in F: B += chain(P,.52,.40)
    o = [fuse(B, SKN, .075, 9)]
    for c, d in nails: o.append(ell(c,d,NAIL,sub=3))
    ax = lambda t: (3.0+1.4*t, 6.9+2.9*t, -1.5-1.0*t)
    o.append(tube([ax(t) for t in (0,.12,.3,.6,1,2.2)],[1.12,1.2,1.12,1.2,1.25,1.4],SLV,36)); o.append(tube([ax(t) for t in (-.1,.02,.1)],[1.16,1.27,1.16],SLV2,36))
    for q in (.62,1.1,1.6): o.append(tube([ax(q),ax(q+.16)],[1.28+.05*q]*2,SLV2,36))
    OUT.append(join(o,name))
hand('hpinch',[[(1.3,3.1,.75),(1.35,1.6,1.0),(.72,.15,.35)],[(1.9,3.0,.1),(1.9,1.4,.35),(.92,.0,-.25)],[(2.5,3.1,-.6),(2.6,1.6,-.6),(1.7,1.1,-.8)],[(2.8,3.4,-1.2),(3.0,2.2,-1.3),(2.3,1.7,-1.4)],[(.5,3.6,.1),(-.75,2.0,.15),(-.80,.15,.05)]],[((1.0,.28,.62),(.2,.3,.14)),((-1.02,.35,.32),(.14,.3,.22))])
hand('hopen',[[(1.0,3.1,.9),(.7,1.4,1.5),(.3,.1,1.5)],[(1.6,3.0,.4),(1.5,1.1,.9),(1.2,-.4,.9)],[(2.3,3.0,-.2),(2.4,1.2,.1),(2.2,-.1,.1)],[(2.8,3.3,-.9),(3.2,1.8,-.8),(3.2,.7,-.8)],[(.5,3.6,.1),(-1.0,2.4,.3),(-1.7,1.0,.4)]],[((.3,.2,1.86),(.24,.3,.14)),((1.2,-.3,1.26),(.24,.3,.14)),((2.2,0,.46),(.24,.3,.14))])
# ---- العلبة: عرض 13 ، عمق 4.6 ، ظهر عالي ودچة واطية گدّام (z 0 = الحافة الأمامية)
o = [box((0,3.1,-4.6),(13,6.2,.22),CRD,.04), box((0,3.1,-4.46),(12.7,6.0,.06),CRDI,.02), box((0,.1,-2.3),(13,.2,4.6),CRDB,.03)]
for s in (-1,1): 
    me = bpy.data.meshes.new('sd'); pr = [(0,0),(-4.6,0),(-4.6,6.2),(-3.4,6.2),(0,2.1)]; n=len(pr); me.from_pydata([tuple(V(s*6.5-.11,y,z)) for z,y in pr]+[tuple(V(s*6.5+.11,y,z)) for z,y in pr],[],[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]); me.materials.append(CRD); q = bpy.data.objects.new('sd',me); S.collection.objects.link(q); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); o.append(q)
o += [box((s*4.7,.5,0),(3.8,1.0,.2),CRD,.04) for s in (-1,1)]+[box((s*4.7,1.02,0),(3.8,.12,.28),CRD2,.03) for s in (-1,1)]+[box((0,6.2,-4.6),(13.2,.2,.4),CRD2,.03)]
for x in (-4.4,-1.5,1.5,4.4): o += [box((x,2.0,-4.3),(.12,4.0,.3),CRDB,.02)]
OUT.append(join(o,'cbox'))
# ---- الكوب: قاعدته y=0 ، مفتوح، ومايه لحاله
OUT.append(join([lathe([(.001,.0),(1.5,0),(1.7,.1),(1.85,.5),(1.95,3.9),(1.9,4.0),(1.82,3.9),(1.72,.6),(1.4,.3),(.001,.28)],MUG,(0,0,0),56), lathe([(1.93,2.0),(1.965,2.02),(1.985,2.7),(1.95,2.72)],MUGB,(0,0,0),56), curve([(0,3.2,1.9),(0,3.4,2.9),(0,2.2,3.3),(0,1.1,2.8),(0,1.0,1.85)],.2,.2,MUG,30,14)],'mug'))
OUT.append(join([lathe([(.001,0),(1.79,0),(1.79,.03),(.001,.04)],WAT,(0,0,0),48)],'mugw'))
# ---- لمبة الميز
OUT.append(join([lathe([(.001,0),(2.0,0),(2.0,.2),(1.6,.42),(.3,.55),(.001,.6)],LMP,(0,0,0),48), bar((0,.4,0),(-1.2,6.5,0),.14,ALU,16), bar((-1.2,6.5,0),(2.6,10.2,0),.14,ALU,16), ell((-1.2,6.5,0),(.34,.34,.34),LMP), lathe([(.35,2.0),(.6,1.6),(1.9,0),(1.8,0),(.5,1.5),(.3,1.9)],LMP,(3.0,8.7,0),48), ell((3.0,9.1,0),(.62,.62,.62),LAMP)],'dlamp'))
o = [lathe([(.001,0),(.42,0),(.42,6),(.001,6)],PNW,(0,0,0),6), lathe([(.42,6),(.001,7.1)],PNR,(0,0,0),6), lathe([(.13,6.78),(.001,7.12)],BND,(0,0,0),12), lathe([(.44,-.5),(.44,0),(.40,.01)],ALU,(0,0,0),24), lathe([(.001,-1.1),(.36,-1.1),(.42,-.95),(.42,-.5)],PNK,(0,0,0),24)]; OUT.append(join(o,'pencil'))
OUT.append(join([box((0,.55,0),(3.0,1.1,1.5),PNK,.16), box((.55,.55,0),(2.0,1.16,1.56),ERB,.05)],'eraser'))
OUT.append(join([bar((0,0,0),(0,6.4,0),.17,LMP,16), lathe([(.18,6.3),(.24,6.4),(.24,7.3),(.2,7.4)],ALU,(0,0,0),24), lathe([(.2,7.3),(.34,7.8),(.22,8.6),(.001,9.1)],BRI,(0,0,0),24)],'brush'))
bake(('lamp','wax','lab'))
