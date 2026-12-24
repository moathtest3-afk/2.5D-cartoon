# كلمة السر: مخلوق البستان، باب وقفل وسلسلة، واجهة بيت، نخيل، أثاث المدخل، موبايل، رگي -> x/web/models/door.glb
import os; exec(open(os.path.join(os.environ.get('C25D') or os.path.abspath('.'), 'x', 'blender', 'kit.py')).read())
R = random.Random(4); BARK = mat('bark', (126, 100, 92), 0, .95); BARK2 = mat('bark2', (86, 70, 84), 0, .95); FRD = mat('frd', (84, 124, 74), 0, .8); EYG = mat('eyg', (200, 255, 90), 0, .5); TTHD = mat('tthd', (226, 214, 180), 0, .5); MAW = mat('maw', (30, 12, 24), 0, .7)
DOOR = mat('dor', (30, 120, 128), 0, .5); DOOR2 = mat('dor2', (22, 92, 102), 0, .55); TRM = mat('trm', (250, 240, 218), 0, .8); WALL = mat('wal', (236, 208, 168), 0, .9); WALB = mat('walb', (190, 128, 90), 0, .85); GB = mat('gold', (255, 194, 66), 1, .24); GRN = mat('grn', (58, 140, 66), 0, .4); GRN2 = mat('grn2', (28, 84, 44), 0, .45); RED = mat('redm', (226, 58, 62), 0, .4); SEED = mat('seed', (30, 22, 24), 0, .4); RND = mat('rnd', (222, 240, 200), 0, .5); LFG = mat('lfg', (86, 150, 82), 0, .8); TRK = mat('trk', (138, 98, 66), 0, .9); RUG = mat('rug', (176, 44, 50), 0, .95); RUG2 = mat('rug2', (240, 200, 120), 0, .95); PCASE = mat('pcase', (40, 44, 60), 0, .35)
def root(p, r0, r1, m=BARK, n=30, w=.05): 
    q = curve(p, r0, r1, m, n, 12)
    for v in q.data.vertices: v.co += v.normal*w*(noise.noise(v.co*3.2)+.6*noise.noise(v.co*7.5))
    return q
# المخلوق: كل قطعة بمفصلها، وجهه +z ، طوله ~3.4
o = [root([(0,1.3,0),(0,1.9,-.1),(.02,2.5,-.05),(0,2.95,.22)],.34,.26,BARK,34,.09)]
for i in range(9): a = i*.7; o.append(root([(.26*math.cos(a),1.25,.24*math.sin(a)),(.34*math.cos(a+.7),1.8,.3*math.sin(a+.7)-.08),(.3*math.cos(a+1.4),2.4,.28*math.sin(a+1.4)-.05),(.2*math.cos(a+2),2.85,.2*math.sin(a+2)+.12)],.09,.05,BARK2 if i%2 else BARK,22,.03))
def frond(p, d, L, m=FRD):
    d = Vector(d).normalized(); up = Vector((0,1,0)); s = d.cross(up); s = s.normalized() if s.length > .01 else Vector((1,0,0)); P = [Vector(p)+d*L*t+up*(-.55*L*t*t+.25*L*t) for t in [i/9 for i in range(10)]]; vs, fs = [], []
    for i, q in enumerate(P): w = .16*L*math.sin(PI*min(1,.12+i/9*.88)); vs += [tuple(V(*(q-s*w-up*w*.4))), tuple(V(*q)), tuple(V(*(q+s*w-up*w*.4)))]
    for i in range(9): a = i*3; fs += [(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
    me = bpy.data.meshes.new('fr'); me.from_pydata(vs,[],fs); me.materials.append(m); q = bpy.data.objects.new('fr',me); S.collection.objects.link(q); return q
for i in range(16): a = i*.41+PI*.5; o.append(frond((.22*math.cos(a),2.75+.1*(i%3),.2*math.sin(a)-.05),(math.cos(a),.25+.3*(i%2),math.sin(a)-.35),.95+.3*(i%3)))
OUT.append(join(o,'sbody'))
o = [ell((0,0,.1),(.36,.44,.36),BARK,sub=5)]
for v in o[0].data.vertices: v.co += v.normal*.05*noise.noise(v.co*5)
for i in range(7): a = -1.1+i*.37; o.append(root([(.3*math.sin(a),.25,.1-.1*abs(a)),(.42*math.sin(a),.6,-.05),(.6*math.sin(a),.85+.2*(i%2),-.15)],.06,.012,BARK2,12,.02))
o += [ell((s*.15,.07,.42),(.085,.1,.05),BLK) for s in (-1,1)]+[ell((s*.15,.07,.455),(.048,.06,.03),EYG) for s in (-1,1)]+[ell((0,-.2,.40),(.2,.075,.07),MAW)]
for i in range(6): o.append(lathe([(.001,-.06),(.022,0),(.001,.05)],TTHD,(-.14+i*.056,-.2+(.05 if i%2 else -.045),.455),8))
OUT.append(join(o,'shead'))
o = [root([(0,0,0),(.12,-.55,.06),(.04,-1.05,.1)],.12,.085,BARK,24,.04), ell((.04,-1.05,.1),(.12,.12,.12),BARK2)]; OUT.append(join(o,'sarm'))
o = [root([(0,0,0),(-.04,-.5,.1),(0,-.95,.22)],.085,.06,BARK,22,.03)]+[root([(0,-.92,.2),(x*.9,-1.2,.32),(x*1.3,-1.5,.26+.06*(i%2))],.042,.008,BARK2,14,.01) for i,x in enumerate((-.16,-.05,.06,.16))]; OUT.append(join(o,'sfore'))
o = [root([(0,0,0),(.05,-.6,.12),(0,-1.25,0)],.15,.08,BARK,24,.05)]+[root([(0,-1.2,0),(x,-1.3,.2),(x*1.7,-1.34,.42)],.06,.012,BARK2,10,.01) for x in (-.14,0,.14)]; OUT.append(join(o,'sleg'))
# الباب: محوره يسار (x=0) وعرضه 1.7 ، من الجهتين
W, H = 1.7, 3.1
def arched(x0, x1, y0, y1, z, d, m, k=.0):
    r = (x1-x0)/2; P = [(x0,y0),(x1,y0)]+[((x0+x1)/2+r*math.cos(PI*i/14), y1-r+r*math.sin(PI*i/14)) for i in range(15)]; n = len(P); me = bpy.data.meshes.new('a'); me.from_pydata([tuple(V(x,y,z-d/2)) for x,y in P]+[tuple(V(x,y,z+d/2)) for x,y in P],[],[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]); me.materials.append(m); q = bpy.data.objects.new('a',me); S.collection.objects.link(q); return q
o = [arched(0,W,0,H,0,.12,DOOR)]
for s in (-1,1):
    for x0,x1,y0,y1 in ((.18,.8,.2,1.15),(.9,1.52,.2,1.15)): o.append(box(((x0+x1)/2,(y0+y1)/2,s*.07),(x1-x0,y1-y0,.05),DOOR2,.02))
    o += [arched(.18,.8,1.3,2.55,s*.07,.05,DOOR2), arched(.9,1.52,1.3,2.55,s*.07,.05,DOOR2)]
o += [hring((0,0,0),.055,.018,GB,28)]; rot(o[-1],(PI/2,0,0)); mapv(o[-1],lambda c: c+V(.85,1.78,.1)); o.append(ell((.85,1.78,.09),(.04,.04,.03),BLK)); o.append(rot(mapv(hring((0,0,0),.055,.018,GB,28),lambda c: c),(PI/2,0,0))); mapv(o[-1],lambda c: c+V(.85,1.78,-.1)); o.append(ell((.85,1.78,-.09),(.04,.04,.03),BLK))
for s in (-1,1): o += [box((1.52,1.22,s*.08),(.1,.34,.04),GB,.02), ell((1.52,1.28,s*.14),(.05,.05,.05),GB), box((1.42,1.28,s*.17),(.24,.05,.04),GB,.02)]
OUT.append(join(o,'door'))
o = [box((0,1.45,-.0),(.3,.2,.1),GB,.03), cyl((0,1.38,.08),.03,.14,STEEL,16)]; OUT.append(join([box((0,0,0),(.34,.24,.1),GB,.03), rot(cyl((0,0,.05),.07,.06,BRS,28),(PI/2,0,0),(0,0,.05)), box((0,0,.13),(.05,.16,.05),GB,.015)],'bolt2')); 
o = []
for i in range(9): q = hring((0,0,0),.035,.011,STEEL,16); rot(q,(PI/2 if i%2 else 0,0,0)); mapv(q,lambda c,i=i: c+V(i*.052,-.035*math.sin(i/8*PI),0)); o.append(q)
OUT.append(join(o,'chain'))
# واجهة البيت حول الباب (فتحة x -.95..95, y 0..3.2) سمك .3 ، وجهها -z برّا و+z جوّه
o = [box((-3.6,2.4,0),(5.2,4.8,.3),WALL,.02), box((3.6,2.4,0),(5.2,4.8,.3),WALL,.02), box((0,4.05,0),(2.1,1.5,.3),WALL,.02)]
for s in (-1,1): o += [box((s*1.02,1.6,0),(.18,3.2,.46),TRM,.03)]
o += [box((0,3.28,0),(2.2,.2,.46),TRM,.03), box((0,-.02,-.3),(2.4,.12,.9),STONE,.03)]
OUT.append(join(o,'facade'))
o = [box((0,4.95,-.1),(12.8,.35,.7),TRM,.04), box((-3.7,.4,-.02),(5.0,.8,.36),WALB,.03), box((3.7,.4,-.02),(5.0,.8,.36),WALB,.03)]
for x in (-3.4,3.4): o += [arched(x-.75,x+.75,1.5,3.7,-.16,.12,TRM), arched(x-.6,x+.6,1.62,3.55,-.2,.1,LAMP), box((x,2.4,-.26),(.05,1.8,.04),TRM,.005), box((x,2.5,-.26),(1.2,.05,.04),TRM,.005), box((x,1.44,-.3),(1.8,.12,.4),TRM,.03)]
OUT.append(join(o,'front'))
OUT.append(join([bar((0,0,0),(0,0,-.35),.03,IRON,10), lathe([(.001,-.32),(.1,-.3),(.15,0),(.001,.02)],LAMP,(0,0,-.4),20), lathe([(.17,0),(.2,.03),(.03,.16),(.001,.17)],IRON,(0,0,-.4),20)],'wlamp'))
# نخلة وشجيرة
for k in range(3):
    h = 5.2+k*.9; o = [root([(0,0,0),(.2*(k-1),h*.5,.1),(.35*(k-1),h,0)],.3,.2,TRK,30,.05)]
    for i in range(14): a = i*2.4; o.append(frond((.35*(k-1),h,0),(math.cos(a),.55-.06*i,math.sin(a)),2.4+.3*(i%3),LFG))
    OUT.append(join(o,f'palm{k}'))
o = [rockb((R.uniform(-.6,.6),.35+R.uniform(0,.3),R.uniform(-.4,.4)),(.5,.45,.5),LFG,i,.35,3) for i in range(5)]; OUT.append(join(o,'bush'))
# المدخل: طاولة، كنبة صغيرة، ساعة، سجادة، مزهرية
OUT.append(join([box((0,.82,0),(1.3,.08,.46),OAK,.02), box((0,.5,0),(1.15,.5,.4),OAK2,.02)]+[box((s*.55,.24,z*.15),(.08,.5,.08),OAK2,.015) for s in (-1,1) for z in (-1,1)]+[ell((x,.5,.22),(.035,.035,.03),GB) for x in (-.28,.28)],'console'))
o = [box((0,.012,0),(2.0,.024,3.4),RUG,.005), box((0,.02,0),(1.6,.02,3.0),RUG2,.003), box((0,.026,0),(1.45,.02,2.85),RUG,.003)]; OUT.append(join(o,'rug'))
OUT.append(join([zl([(.001,-.04),(.42,-.04),(.45,0),(.42,.05),(.38,.05),(.38,.02),(.001,.02)],WALN,56), zl([(.001,.022),(.375,.022),(.375,.026),(.001,.026)],TRM,56)]+[box((.31*math.sin(a),.31*math.cos(a),.03),(.02,.05 if i%3 else .08,.01),BLK,.002) for i,a in enumerate([k*PI/6 for k in range(12)])],'clock'))
OUT.append(join([box((0,.13,0),(.035,.26,.012),BLK,.003)],'hmin')); OUT.append(join([box((0,.09,0),(.045,.18,.012),BLK,.003)],'hhr'))
# موبايل ورگي (كاملة وشريحة)
OUT.append(join([box((0,0,0),(.42,.82,.055),PCASE,.05)],'phone'))
m = ell((0,.55,0),(.62,.55,.62),GRN,sub=5); o = [m]
for i in range(10): a = i*2*PI/10; o.append(tube([((.625*math.sin(PI*t/12)+.004)*math.cos(a+.07*math.sin(t*1.7)),.55+.553*math.cos(PI*t/12),(.625*math.sin(PI*t/12)+.004)*math.sin(a+.07*math.sin(t*1.7))) for t in range(1,12)],[.035]*11,GRN2,6))
o.append(curve([(0,1.08,0),(.05,1.2,0),(.16,1.24,.04)],.03,.015,GRN2,10,8)); OUT.append(join(o,'melon'))
def wedge(r, d, m, z0=0): 
    n=18; P = [(r*math.cos(PI+PI*i/n), r*math.sin(PI+PI*i/n)) for i in range(n+1)]; me = bpy.data.meshes.new('w'); k=len(P); me.from_pydata([tuple(V(x,y,z0-d/2)) for x,y in P]+[tuple(V(x,y,z0+d/2)) for x,y in P],[],[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(i,k+i,k+(i+1)%k,(i+1)%k) for i in range(k)]); me.materials.append(m); q = bpy.data.objects.new('w',me); S.collection.objects.link(q); return q
o = [wedge(.6,.2,GRN), wedge(.55,.206,RND), wedge(.5,.212,RED)]+[ell((x,y,s*.108),(.022,.035,.01),SEED) for x,y in ((-.3,-.12),(-.12,-.2),(.1,-.14),(.28,-.16),(-.02,-.36),(.17,-.33),(-.2,-.32)) for s in (-1,1)]; OUT.append(join(o,'slice'))
bake(('lamp','eyg'))
