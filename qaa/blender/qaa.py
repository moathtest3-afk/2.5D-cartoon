# قاع البحر: جرف صخري، سلم حبل، مرجان، عظام حوت، صندوق كنز، نعال، جرس، صدفة، نورس، بيوت الساحل، قناديل -> x/web/models/qaa.glb
import os; exec(open(os.path.join(os.environ.get('C25D') or os.path.abspath('.'), 'x', 'blender', 'kit.py')).read())
R = random.Random(9)
CL = mat('cliff', (206, 168, 124), 0, .9); CL2 = mat('cliff2', (170, 126, 98), 0, .92); GRS = mat('grs', (126, 184, 96), 0, .9); SAND = mat('sandr', (232, 206, 156), 0, .9); BONE = mat('bone', (244, 234, 212), 0, .6)
CO = [mat(f'cor{i}', c, 0, .55) for i, c in enumerate([(255,110,120),(255,164,74),(168,104,220),(70,196,190),(255,132,188)])]; ROPE = mat('rope', (150, 108, 66), 0, .85); GB = mat('gold', (255, 194, 66), 1, .24); SHL = mat('shl', (255, 214, 190), 0, .3); SHL2 = mat('shl2', (240, 132, 120), 0, .3)
WL = [mat(f'wl{i}', c, 0, .85) for i, c in enumerate([(246,232,204),(238,196,164),(208,224,214),(250,240,220)])]; TRM = mat('trm', (253,248,236), 0, .8); BLU = mat('blu', (34,132,150), 0, .5); TER = mat('ter', (206,98,62), 0, .75); LEA = mat('lea', (160, 96, 52), 0, .6); GUL = mat('gul', (250,250,250), 0, .6); GRY = mat('gry', (150,162,178), 0, .6); ORJ = mat('orj', (250,160,50), 0, .5)
# جرف: عمود صخر عريض 10×15، طبقات أفقية وحزوز، وجهه لـ -z
def cliff(seed):
    r = random.Random(seed); bm = bmesh.new(); nx, ny = 44, 60; G = []
    for j in range(ny+1):
        row = []
        for i in range(nx+1):
            x = -5+10*i/nx; y = 15*j/ny; q = Vector((x*.35+seed*7, y*.5, seed)); st = .55*math.floor(noise.noise(Vector((x*.22+seed*5, 0, 3)))*4)/4; led = .28*(abs(((y*.62+.5*noise.noise(q)) % 1)-.5)*2)**3
            d = 1.1*noise.noise(q*.7)+.5*noise.noise(q*2.2)+st+led-.05*y; e = 1-(abs(x)/5)**6; row.append(bm.verts.new(V(x, y, -d*e-.2)))
        G.append(row)
    for a, b in zip(G, G[1:]):
        for i in range(nx): bm.faces.new((a[i], a[i+1], b[i+1], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = obj('cl', bm, CL)
    if sum((f.normal.y > 0) for f in o.data.polygons) < len(o.data.polygons)/2: o.data.flip_normals()
    return o
for k in range(3):
    o = [cliff(k)]; r = random.Random(k+40)
    for i in range(9): x = r.uniform(-4.6, 4.6); o.append(rockb((x, r.uniform(0,.3), -r.uniform(.6, 1.6)), (r.uniform(.5,1.1), r.uniform(.4,.9), r.uniform(.4,.8)), CL2, i+k*10, .3, 3))
    for i in range(16): o.append(rockb((r.uniform(-5,5), 15.0+r.uniform(-.1,.12), -r.uniform(-.2,.7)), (r.uniform(.5,1.0), .3, .5), GRS, i, .2, 3))
    OUT.append(join(o, f'cliff{k}'))
# سلم خشب وحبال 14.6
o = []
for s in (-1,1): o.append(tube([(s*.42+.02*math.sin(i*1.3), i*.6, 0) for i in range(26)], [.045]*26, ROPE, 8))
for i in range(37): y = .3+i*.4; o += [bar((-.46,y,0),(.46,y,0),.045,OAK,12), ell((-.42,y,0),(.075,.06,.075),ROPE), ell((.42,y,0),(.075,.06,.075),ROPE)]
OUT.append(join(o, 'ladder'))
# مرجان: شجري، دماغ، أنابيب، مروحة
def branch(p, d, L, r, m, o, dep):
    q = (p[0]+d[0]*L, p[1]+d[1]*L, p[2]+d[2]*L); o.append(curve([p, tuple((a+b)/2+R.uniform(-.06,.06) for a,b in zip(p,q)), q], r, r*.72, m, 8, 10)); o.append(ell(q, (r*.8,)*3, m, sub=2))
    if dep:
        for _ in range(3):
            v = Vector((d[0]+R.uniform(-.8,.8), abs(d[1])*.8+R.uniform(.1,.5), d[2]+R.uniform(-.8,.8))).normalized(); branch(q, tuple(v), L*.72, r*.7, m, o, dep-1)
for k in range(3):
    o = []; branch((0,-.1,0), (0,1,0), .7, .15, CO[k*2 % 5], o, 3); OUT.append(join(o, f'tree{k}'))
def brain(m, seed):
    q = ell((0,.35,0), (.9,.7,.9), m, sub=5)
    for v in q.data.vertices: d = v.co.normalized(); v.co *= 1+.07*math.sin(9*(noise.noise(d*2.2+Vector((seed,0,0)))*4+d.x*2))
    return q
for k in range(2): OUT.append(join([brain(CO[[4,1][k]], k*3)], f'brain{k}'))
for k in range(2):
    o = []
    for i in range(9): a = R.uniform(0,6.28); q = R.uniform(0,.55); h = R.uniform(.6,1.7); o.append(lathe([(.001,.12),(.1,h-.25),(.13,h-.02),(.17,h),(.2,h-.05),(.17,h*.5),(.13,0),(.001,0)][::-1], CO[[3,2][k]], (q*math.cos(a),0,q*math.sin(a)), 20))
    OUT.append(join(o, f'pipe{k}'))
o = []
for i in range(13): a = -1.1+2.2*i/12; o.append(curve([(0,0,0),(.7*math.sin(a),.8*math.cos(a),.03),(1.25*math.sin(a),1.4*math.cos(a),0)], .05, .02, CO[0], 10, 8))
for q in (.45,.75,1.05,1.3): o.append(tube([(q*math.sin(-1.05+2.1*i/16), q*1.1*math.cos(-1.05+2.1*i/16), .01) for i in range(17)], [.022]*17, CO[0], 6))
OUT.append(join(o, 'fan'))
# نجمة بحر
o = [ell((0,.06,0),(.16,.07,.16),ORJ)]+[curve([(0,.06,0),(.2*math.sin(a),.07,.2*math.cos(a)),(.42*math.sin(a+.1),.03,.42*math.cos(a+.1))],.12,.03,ORJ,10,10) for a in [i*2*PI/5 for i in range(5)]]; OUT.append(join(o,'star'))
# عظام حوت
o = [tube([(0,.35+.9*math.sin(i/22*PI)*.6, -5+i*.5) for i in range(23)], [.3-.008*i for i in range(23)], BONE, 12)]
for i in range(9):
    z = -3.6+i*.85; h = 3.6*math.sin((i+2)/12*PI); 
    for s in (-1,1): o.append(curve([(0,1.0,z),(s*h*.62,1.5+h*.42,z),(s*h*.78,h*.9,z+.1),(s*h*.42,h*1.25+.4,z+.2)] if 0 else [(s*.1,.5,z),(s*h*.62,.8,z),(s*h*.7,h*.75,z+.1),(s*h*.2,h*1.15+.5,z+.2)], .2, .06, BONE, 18, 10))
o += [ell((0,.8,-6.2),(1.1,.75,1.5),BONE), ell((.55,1.0,-6.9),(.28,.26,.3),BLK), ell((-.55,1.0,-6.9),(.28,.26,.3),BLK), curve([(.7,.4,-6.4),(.9,.25,-7.6),(.1,.2,-8.8)],.2,.08,BONE,14,10), curve([(-.7,.4,-6.4),(-.9,.25,-7.6),(-.1,.2,-8.8)],.2,.08,BONE,14,10)]
OUT.append(join(o, 'whale'))
# صندوق كنز: جسم وغطا (محور الغطا بالخلف z=-.35 , y=.55)
o = [box((0,.3,0),(1.2,.56,.72),OAK,.03), box((0,.52,0),(1.08,.1,.6),BLK,.01)]+[box((x,.3,0),(.1,.6,.76),GB,.015) for x in (-.5,0,.5)]+[box((0,.04,0),(1.24,.08,.76),OAK2,.015), box((0,.42,.38),(.2,.22,.05),GB,.02), ell((0,.4,.41),(.03,.05,.02),BLK)]; OUT.append(join(o,'chest'))
def lid(w, r, m, x=0):
    bm = bmesh.new(); n = 16; A = [[bm.verts.new(V(x+s*w/2, rr*math.sin(PI*i/n), .36-rr*math.cos(PI*i/n)*-1*0-.0 + rr*math.cos(PI*i/n))) for i in range(n+1)] for s in (-1,1) for rr in (r,)]
    for i in range(n): bm.faces.new((A[0][i],A[0][i+1],A[1][i+1],A[1][i]))
    bm.faces.new(A[0]); bm.faces.new(A[1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj('ld', bm, m, False)
OUT.append(join([lid(1.2,.36,OAK)]+[lid(.11,.39,GB,x) for x in (-.5,0,.5)],'lid'))
# نعال
def slip(m):
    s = mapv(ell((0,.05,0),(.17,.045,.4),m,sub=4), lambda c: Vector((c.x*(1+.25*math.copysign(1,-c.y)*min(1,abs(c.y)*2.5)*(-1)), c.y, max(.0, min(c.z,.075)))))
    return [s, curve([(-.17,.06,.02),(-.12,.2,.1),(0,.24,.14),(.12,.2,.1),(.17,.06,.02)],.05,.05,LEA,18,10), curve([(-.17,.06,.12),(-.12,.19,.17),(0,.22,.2),(.12,.19,.17),(.17,.06,.12)],.05,.05,BLU,18,10)]
OUT.append(join(slip(ORJ),'slip'))
# جرس وحامله
o = [lathe([(.001,1.0),(.1,1.0),(.22,.96),(.3,.84),(.34,.5),(.4,.26),(.52,.08),(.56,0),(.5,.0),(.44,.1),(.36,.3),(.28,.8),(.001,.9)][::-1],GB,n=64), hring((0,.2,0),.44,.018,GB), hring((0,.72,0),.322,.018,GB), hring((0,1.12,0),.0801,.03,GB,24)]; rot(o[3],(PI/2,0,0),(0,1.08,0)); OUT.append(join(o,'bell'))
OUT.append(join([bar((0,.95,0),(0,.05,0),.03,IRON,10), ell((0,-.02,0),(.1,.1,.1),IRON), bar((0,-.1,0),(0,-.8,0),.018,ROPE,8), ell((0,-.85,0),(.05,.08,.05),ROPE)],'clap'))
o = [box((s*1.1,1.35,0),(.22,2.7,.24),OAK2,.03) for s in (-1,1)]+[box((0,2.75,0),(2.8,.24,.3),OAK,.04), box((s*1.1,.12,0) if (s:=1) else 0,(.5,.24,.7),STONE,.04), box((-1.1,.12,0),(.5,.24,.7),STONE,.04)]; OUT.append(join(o,'bframe'))
# صدفة حلزونية
o = [tube([((.02+.33*(i/60)**1.7)*math.cos(i*.33), .55-.62*(i/60)**1.0+.0, (.02+.33*(i/60)**1.7)*math.sin(i*.33)) for i in range(61)], [.015+.2*(i/60)**1.4 for i in range(61)], SHL, 14), ell((.28,-.12,.2),(.2,.26,.12),SHL2)]; OUT.append(join(o,'shell'))
OUT.append(join([mapv(ell((0,.05,0),(.24,.1,.22),SHL,sub=4), lambda c: Vector((c.x, c.y, max(c.z,0)*(1+.12*math.cos(12*math.atan2(c.x,c.y+.25))))))],'clam'))
# نورس: جسم وجناح (الجناح من x=0 لـ +x)
o = [ell((0,0,0),(.13,.12,.34),GUL), ell((0,.09,.3),(.1,.095,.11),GUL), curve([(0,.09,.38),(0,.08,.5)],.035,.008,ORJ,8,8), ell((.065,.12,.36),(.016,.02,.016),BLK), ell((-.065,.12,.36),(.016,.02,.016),BLK), box((0,.0,-.38),(.18,.02,.22),GRY,.008)]; OUT.append(join(o,'gull'))
me = bpy.data.meshes.new('wg'); P_ = [(0,0,.14),(.45,.05,.2),(.95,.0,.0),(.5,.03,-.06),(0,0,-.14)]; me.from_pydata([tuple(V(*q)) for q in P_],[],[(0,1,3,4),(1,2,3)]); me.materials.append(GRY); q = bpy.data.objects.new('wg',me); S.collection.objects.link(q); OUT.append(join([q],'gwing'))
# بيوت الساحل
for k in range(4):
    w, h = 4.2+.6*(k%2), 3.6+1.3*(k%3); m = WL[k]; o = [box((0,h/2,0),(w,h,4),m,.06), box((0,h+.1,0),(w+.3,.3,4.3),TRM,.05), box((0,.25,0),(w+.1,.5,4.1),CL2,.04)]
    if k%2: o += [mapv(ell((0,h+.2,0),(1.45,1.3,1.45),BLU,sub=4), lambda c,h=h: Vector((c.x,c.y,max(c.z,h+.2)))), ell((0,h+1.6,0),(.08,.2,.08),GB)]
    for f in range(1+(h>4.5)):
        for x in (-1.25,1.25) if f == 0 else (-1.25,0,1.25): y = 1.7+f*1.9; o += [box((x,y,2.02),(.86,1.2,.1),TRM,.03), mapv(ell((x,y+.6,2.02),(.43,.4,.05),TRM,sub=3),lambda c: c), box((x,y,2.07),(.62,1.05,.08),BLU if (k+f)%2 else LAMP,.02), ell((x,y+.52,2.06),(.31,.3,.05),BLU if (k+f)%2 else LAMP)]
    o += [box((0,1.05,2.03),(1.0,2.1,.12),TRM,.03), box((0,1.0,2.08),(.78,1.95,.1),TER,.03), ell((.26,1.0,2.15),(.05,.05,.05),GB)]; OUT.append(join(o,f'home{k}'))
# سياج وفنار
OUT.append(join([box((x,.45,0),(.12,.9,.12),TRM,.02) for x in (-1.4,0,1.4)]+[box((0,y,0),(2.9,.09,.07),TRM,.02) for y in (.42,.76)],'fence'))
o = [lathe([(.001,0),(1.5,0),(1.45,.4),(1.2,.45),(.85,7.4),(1.15,7.5),(1.15,7.7),(.001,7.7)],TRM,n=48)]+[lathe([(1.2-.05*y-.0,y),(1.21-.05*y,y+.02),(1.16-.05*y,y+1.1),(1.1-.05*y,y+1.12)],TER,n=48) for y in (1.2,3.6,6.0)]+[lathe([(.6,7.7),(.6,8.7),(.001,8.7)],LAMP,n=24), lathe([(.95,8.7),(.9,8.8),(.001,9.6)],TER,n=32), hring((0,8.1,0),1.1,.035,IRON)]; OUT.append(join(o,'fanar'))
# حطام: أضلاع سفينة صغيرة
o = [curve([(0,.1,-3),(0,-.1,0),(0,.3,3.2)],.14,.12,OAK2,20,8)]
for i in range(8):
    z = -2.6+i*.75; w = 1.35*math.sin((i+1.5)/10*PI)
    for s in (-1,1):
        if (i*3+s) % 5: o.append(curve([(0,0,z),(s*w*.9,.25,z),(s*w*1.15,1.0+.5*R.random(),z)],.09,.06,OAK2,12,8))
for j in range(3): o.append(curve([(1.25*math.sin((i+1.5)/10*PI)*1.02,.35+j*.3,-2.6+i*.75) for i in range(8-j*2)],.09,.09,WALN,20,6))
OUT.append(join(o,'hull'))
bake()
