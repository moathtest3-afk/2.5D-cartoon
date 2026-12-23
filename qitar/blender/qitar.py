# قطار الملاهي: عربة، دمية فحص، مطرقة، قوس لوحة، دولاب هوا، كشك تذاكر، ملزمة ضغط، أعمدة -> x/web/models/qitar.glb
import bpy, os, sys
from mathutils import Euler
D = os.path.dirname(os.path.abspath(__file__)); J = os.path.join(D, '..', '..', 'jar', 'blender')
src = open(os.path.join(J, 'palace.py')).read().replace("os.path.dirname(os.path.abspath(__file__))", "J")
exec(src.split('OUT = []')[0])
R = random.Random(9)
STEEL = mat('steel', (190, 196, 206), .95, .22); IRON = mat('iron2', (62, 66, 80), .7, .4); REDP = mat('redp', (214, 44, 48), .1, .2); CREAM = mat('cream', (246, 228, 190), 0, .35); BLUP = mat('blup', (40, 104, 200), .1, .2); YELP = mat('yelp', (250, 194, 52), .1, .25); LEATH = mat('leather', (92, 48, 32), .05, .4); RUB = mat('rubber', (26, 26, 30), 0, .6); LAMP = mat('lamp', (255, 224, 150), 0, .8, 1.0); OAK = mat('oak', (170, 108, 62), 0, .5); OAK2 = mat('oak2', (112, 68, 42), 0, .55); DUM = mat('dummy', (238, 196, 60), 0, .45); DUMB = mat('dummyb', (30, 28, 34), 0, .5); WHITE = mat('white', (244, 242, 236), 0, .3); TEAL = mat('teal', (30, 140, 138), .1, .3); PURP = mat('purp', (124, 62, 170), .1, .3)
OUT = []
def cyl(c, r, h, m, n=24, b=.01): return lathe([(.001,0),(r-b,0),(r,b),(r,h-b),(r-b,h),(.001,h)], m, c, n)
def rotx(o, ang, c):
    for v in o.data.vertices: d = v.co-V(*c); d.rotate(ang); v.co = V(*c)+d
    return o
def wheel(c, r, t, m, m2=STEEL):  # axis z
    o = [tube([(c[0]+(r-.02)*math.cos(2*PI*i/26),c[1]+(r-.02)*math.sin(2*PI*i/26),c[2]) for i in range(26)],[t]*26,m,8,closed=True), ell(c,(r*.4,r*.4,t*1.4),m2)]
    return o + [tube([c,(c[0]+r*.9*math.cos(a),c[1]+r*.9*math.sin(a),c[2])],[.02,.02],m2,6) for a in [2*PI*i/6 for i in range(6)]]
# ---------- coaster car: faces +x, rail plane y=0, seat y=.55, two of them ----------
def car(m, m2, name):
    o = [box((0,.42,0),(1.7,.34,.92),m,.12), box((.62,.62,0),(.5,.34,.9),m,.15), box((-.72,.86,0),(.24,.9,.88),m,.1), box((-.1,.66,.43),(1.15,.26,.08),m,.035), box((-.1,.66,-.43),(1.15,.26,.08),m,.035), box((-.3,.6,0),(.6,.12,.7),LEATH,.05), box((-.58,.95,0),(.12,.62,.7),LEATH,.05), box((0,.4,.465),(1.5,.07,.02),m2,.008), box((0,.4,-.465),(1.5,.07,.02),m2,.008), ell((.86,.6,0),(.1,.13,.3),m2)]
    for s in (-1,1): o += [ell((.86,.66,s*.3),(.1,.11,.11),LAMP), curve([(-.2,.78,s*.4),(.0,1.02,s*.38),(.12,1.0,s*.2),(.12,1.0,0)],.032,.032,STEEL,14), scroll(.18,.42,s*.475,.12,1,m2,.018)] + wheel((.5,.12,s*.4),.14,.04,RUB) + wheel((-.5,.12,s*.4),.14,.04,RUB)
    o += [box((.5,.18,0),(.12,.08,.84),IRON,.02), box((-.5,.18,0),(.12,.08,.84),IRON,.02)]
    OUT.append(join(o,name))
car(REDP, GOLD, 'carA'); car(BLUP, CREAM, 'carB')
# crash dummy sitting (origin seat), and crushed version
def marker(c, r=.09): return [ell(c,(r,r,.02),DUMB,sub=3), ell((c[0],c[1],c[2]+.012),(r*.55,r*.55,.02),DUM,sub=3)]
o = [ell((0,.42,0),(.24,.34,.19),DUM), ell((0,.98,0),(.23,.25,.22),DUM), cyl((0,.72,0),.07,.12,DUMB,16), ell((0,.12,0),(.24,.14,.2),DUM)] + marker((0,.46,.18)) + [ell((.1*s,1.02,.2),(.035,.05,.03),DUMB,sub=2) for s in (-1,1)] + [box((0,.88,.215),(.16,.02,.02),DUMB,.005)]
for s in (-1,1): o += [curve([(s*.22,.62,0),(s*.4,.45,.1),(s*.3,.3,.34)],.07,.055,DUM,12,10), ell((s*.3,.3,.36),(.07,.07,.07),DUMB), ell((s*.38,.46,.12),(.075,.075,.075),DUMB), curve([(s*.12,.1,0),(s*.15,.18,.34),(s*.15,-.1,.42)],.09,.07,DUM,14,10), ell((s*.15,-.16,.48),(.08,.06,.14),DUMB), ell((s*.15,.14,.33),(.085,.085,.085),DUMB)]
OUT.append(join(o,'dummy'))
bm_ = join([o_ for o_ in [ell((0,.2,0),(.36,.2,.26),DUM), ell((.03,.42,.02),(.34,.15,.3),DUM)]],'dc')
for v in bm_.data.vertices: a = math.atan2(v.co.y,v.co.x); v.co *= 1+.12*math.sin(a*7+v.co.z*22)+.1*noise.noise(v.co*7)
o = [bm_] + [ell((.12*s+.03,.45,.28),(.045,.03,.03),DUMB,sub=2) for s in (-1,1)] + marker((0,.2,.27),.1)
for s in (-1,1): o += [curve([(s*.3,.3,0),(s*.62,.36,.1),(s*.5,.05,.25),(s*.8,.06,.3)],.07,.05,DUM,16,10), ell((s*.82,.06,.31),(.07,.06,.07),DUMB), curve([(s*.2,.1,.1),(s*.35,.2,.4),(s*.1,.03,.5),(s*.32,.03,.62)],.08,.06,DUM,16,10), ell((s*.34,.05,.66),(.12,.05,.07),DUMB)]
OUT.append(join(o,'crushed'))
# hammer: handle pivot at origin, head up (+y)
o = [lathe([(.001,-.1),(.05,-.1),(.045,.0),(.036,.4),(.045,1.0),(.001,1.0)],OAK,n=20), hring((0,.05,0),.05,.012,OAK2,20), hring((0,.15,0),.047,.012,OAK2,20)]
hh = join([lathe([(.001,-.32),(.15,-.32),(.17,-.28),(.17,-.2),(.12,-.16),(.12,.16),(.17,.2),(.17,.28),(.15,.32),(.001,.32)],STEEL,n=32), hring((0,-.18,0),.13,.02,REDP,28), hring((0,.18,0),.13,.02,REDP,28)],'hh')
for v in hh.data.vertices: v.co = Vector((v.co.z,v.co.y,v.co.x))+V(0,1.02,0)
OUT.append(join(o+[hh],'hammer'))
# big screw press jaws: two pads on threaded rods (each jaw faces -x), pivot at pad
o = [box((0,0,0),(.24,1.5,1.0),YELP,.05), box((-.14,0,0),(.08,1.3,.9),RUB,.03), box((.18,0,0),(.16,.5,.5),IRON,.04)]
rod = lathe([(.001,0),(.09,0),(.09,2.6),(.001,2.6)],STEEL,n=20); rr = [lathe([(.09,.1+i*.1),(.115,.13+i*.1),(.09,.16+i*.1)],STEEL,n=20) for i in range(24)]; rd = join([rod]+rr,'rod')
for v in rd.data.vertices: v.co = Vector((v.co.z,v.co.y,-v.co.x))+V(.2,0,0)
OUT.append(join(o+[rd]+[box((2.75,0,0),(.3,3.6,.5),IRON,.05)] + [tube([(2.95+.0,.5*math.sin(2*PI*i/24),.5*math.cos(2*PI*i/24)) for i in range(24)],[.05]*24,REDP,8,closed=True)] + [tube([(2.95,-.5,0),(2.95,.5,0)],[.03,.03],STEEL,8), tube([(2.95,0,-.5),(2.95,0,.5)],[.03,.03],STEEL,8)],'jaw'))
# park gate arch with bulbs (sign face added in three), ferris wheel (wheel separate), booths, lamppost, fence
o = []
for s in (-1,1): o += [box((s*2.7,2.0,0),(.7,4.0,.7),REDP,.05), box((s*2.7,4.15,0),(.9,.3,.9),CREAM,.05), ell((s*2.7,4.55,0),(.3,.3,.3),GOLD), box((s*2.7,.2,0),(.95,.4,.95),CREAM,.05)] + [box((s*2.7,.7+i*.62,.36),(.7,.3,.03),CREAM,.01) for i in range(5)] + [ell((s*2.7+dx,.6+i*.32,.4),(.05,.05,.05),LAMP,sub=2) for i in range(11) for dx in (-.29,.29)]
pts = [(-2.6+i*5.2/24, 4.1+1.05*math.sin(PI*i/24), 0) for i in range(25)]
o += [tube(pts,[.13]*25,GOLD,10), tube([(x,y-.95,z) for x,y,z in pts],[.09]*25,GOLD,10), box((0,4.42,0),(4.6,1.1,.16),BLUP,.05), ell((0,5.35,0),(.34,.34,.12),YELP)] + [ell((x,y+.02,.15),(.06,.06,.06),LAMP,sub=2) for x,y,z in pts[1:-1]]
OUT.append(join(o,'arch'))
o = [tube([(rr_*math.cos(2*PI*i/64),rr_*math.sin(2*PI*i/64),z) for i in range(64)],[.09]*64,WHITE,8,closed=True) for rr_ in (3.6,2.4) for z in (-.4,.4)] + [ell((0,0,0),(.4,.4,.6),REDP)]
for k in range(12):
    a = 2*PI*k/12
    for z in (-.4,.4): o.append(tube([(.3*math.cos(a),.3*math.sin(a),z),(3.6*math.cos(a),3.6*math.sin(a),z)],[.045,.045],WHITE,6))
    o += [ell((3.6*math.cos(a),3.6*math.sin(a),.5),(.12,.12,.06),LAMP,sub=2), ell((2.4*math.cos(a),2.4*math.sin(a),.5),(.09,.09,.05),LAMP,sub=2), ell((3.6*math.cos(a+PI/12),3.6*math.sin(a+PI/12),.5),(.09,.09,.05),LAMP,sub=2)]
OUT.append(join(o,'fwheel'))
OUT.append(join([tube([(s*1.8,-4.6,z),(0,0,z)],[.14,.1],IRON,10) for s in (-1,1) for z in (-.75,.75)]+[box((0,-4.6,0),(4.4,.2,2.2),IRON,.04)],'fbase'))
OUT.append(join([curve([(-.4,-.15,0),(-.35,-.6,0),(.35,-.6,0),(.4,-.15,0)],.05,.05,GOLD,16), box((0,-.42,0),(.7,.3,.5),YELP,.08), lathe([(.02,.25),(.5,.02),(.46,0),(.02,.1)],REDP,n=24), tube([(0,.2,0),(0,-.3,0)],[.03,.03],STEEL,6)],'gondola'))
o = [box((0,.55,0),(1.6,1.1,1.2),TEAL,.04), box((0,1.12,.15),(1.76,.08,1.5),CREAM,.03)] + [cyl((s*.74,1.1,.55),.05,1.35,CREAM,14) for s in (-1,1)] + [box((0,1.8,-.55),(1.6,1.4,.08),CREAM,.02)]
for i in range(8): o.append(box((-.77+i*.22,2.56,.12),(.2,.1,1.7),REDP if i%2 else CREAM,.02)); o.append(ell((-.77+i*.22,2.48,.97),(.1,.12,.04),REDP if i%2 else CREAM,sub=2))
o += [box((0,2.9,.1),(1.5,.5,.12),YELP,.04)] + [ell((-.7+i*.2,3.18,.1),(.05,.05,.05),LAMP,sub=2) for i in range(8)]
OUT.append(join(o,'booth'))
OUT.append(join([lathe([(.02,0),(.22,0),(.2,.12),(.09,.25),(.06,.5),(.05,3.1),(.02,3.1)],IRON,n=24), curve([(0,3.0,0),(0,3.4,0),(.55,3.4,0)],.04,.03,IRON,12), curve([(0,3.0,0),(0,3.4,0),(-.55,3.4,0)],.04,.03,IRON,12)] + [ell((s*.55,3.18,0),(.18,.2,.18),LAMP) for s in (-1,1)] + [lathe([(.02,.14),(.2,.02),(.02,.05)],IRON,(s*.55,3.3,0),20) for s in (-1,1)],'plamp'))
o = []
for i in range(7): o += [box((-1.5+i*.5,.5,0),(.09,1.0,.05),CREAM,.015), ell((-1.5+i*.5,1.03,0),(.07,.09,.05),REDP,sub=2)]
o += [box((0,y,0),(3.2,.08,.04),REDP,.015) for y in (.3,.75)]; OUT.append(join(o,'fence'))
# lattice support post 1 unit high (scaled in three), base concrete, toolbox, soda can crushed, lever box
o = [tube([(sx*.22,0,sz*.22),(sx*.14,1,sz*.14)],[.03,.03],IRON,8) for sx in (-1,1) for sz in (-1,1)]
for i in range(4):
    y0, y1 = i/4, (i+1)/4; w0, w1 = .22-.08*y0, .22-.08*y1
    for s in (-1,1): o += [tube([(-w0,y0,s*w0),(w1,y1,s*w1)],[.015,.015],IRON,6), tube([(w0,y0,s*w0),(-w1,y1,s*w1)],[.015,.015],IRON,6), tube([(s*w0,y0,-w0),(s*w1,y1,w1)],[.015,.015],IRON,6)]
OUT.append(join(o,'supp'))
o = [lathe([(.001,0),(.27,0),(.3,.03),(.3,.86),(.24,.95),(.001,.95)],REDP,n=40), hring((0,.95,0),.24,.018,STEEL,40), hring((0,.02,0),.28,.018,STEEL,40), lathe([(.301,.3),(.303,.32),(.303,.62),(.301,.64)],WHITE,n=40), ell((.0,.97,.08),(.07,.012,.1),STEEL)]
OUT.append(join(o,'soda'))
sc = OUT[-1].copy(); sc.data = OUT[-1].data.copy(); S.collection.objects.link(sc); sc.name = sc.data.name = 'sodac'
for v in sc.data.vertices:
    h = v.co.z/.95; a = math.atan2(v.co.y,v.co.x); k = 1+.22*math.sin(h*17+a)+.16*math.sin(a*5+h*9); v.co = Vector((v.co.x*k*1.12, v.co.y*k*1.12, v.co.z*.42+.05*math.sin(a*3+h*5)))
OUT.append(sc)
OUT.append(join([box((0,.4,0),(.7,.8,.5),IRON,.04), box((0,.82,0),(.76,.06,.56),YELP,.02), tube([(0,.8,0),(.25,1.4,0)],[.03,.03],STEEL,8), ell((.26,1.44,0),(.08,.08,.08),REDP), ell((-.2,.55,.26),(.05,.05,.03),LAMP,sub=2)],'lever'))
o = [box((0,.05,0),(.95,.1,.95),IRON,.03), lathe([(.02,.1),(.14,.1),(.1,.3),(.07,1.9),(.02,1.9)],REDP,n=20), box((0,1.55,.1),(.7,.12,.06),YELP,.02)]
OUT.append(join(o,'signpost'))
exec(src.split('# ---------- bake occlusion ----------')[1].replace("('glow', 'paper')", "('lamp',)"))
