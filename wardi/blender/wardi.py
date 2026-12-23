# الزنزانة الوردية: باب قضبان، مصطبة، شباك، سطول صبغ، رول، ساعة توقيت، طاولة مكاسر وذراعين، دبدوب، مصباح -> x/web/models/wardi.glb
import bpy, os
D = os.path.dirname(os.path.abspath(__file__)); J = os.path.join(D, '..', '..', 'jar', 'blender')
src = open(os.path.join(J, 'palace.py')).read().replace("os.path.dirname(os.path.abspath(__file__))", "J")
exec(src.split('OUT = []')[0])
from mathutils import Euler
R = random.Random(3)
STEEL = mat('steel', (188, 194, 206), .95, .24); IRON = mat('iron2', (66, 72, 88), .7, .4); CHR = mat('chr', (226, 230, 238), 1, .1); OAK = mat('oak', (164, 104, 62), 0, .5); OAK2 = mat('oak2', (108, 66, 42), 0, .55); PINK = mat('pink', (255, 122, 170), 0, .2); REDL = mat('redl', (220, 34, 40), 0, .15); WHT = mat('wht', (248, 246, 242), 0, .2); CONC = mat('conc', (150, 152, 160), 0, .8); LAMP = mat('lamp', (255, 236, 200), 0, .8, 1.0); SKIN = mat('skin', (250, 248, 244), 0, .5); ORNG = mat('orng', (240, 122, 30), 0, .6); NAVY = mat('navy', (64, 104, 160), 0, .6); FUR = mat('fur', (176, 112, 62), 0, .9); FUR2 = mat('fur2', (236, 200, 150), 0, .9); BLK = mat('blk', (24, 22, 28), 0, .3); RED = mat('redp', (214, 44, 48), .1, .25); MATT = mat('matt', (92, 118, 150), 0, .8); PILL = mat('pill', (232, 232, 236), 0, .8)
OUT = []
def bar(a, b, r, m, n=12): return tube([a, b], [r, r], m, n)
def cyl(c, r, h, m, n=36, b=.012): return lathe([(.001,0),(r-b,0),(r,b),(r,h-b),(r-b,h),(.001,h)], m, c, n)
def recenter(o, f):
    for v in o.data.vertices: v.co = f(v.co)
    return o
# door 1.3 x 2.6, hinge at x=0, opens around y
o = [bar((x,.05,0),(x,2.55,0),.035,STEEL) for x in [.14+i*.17 for i in range(7)]] + [box((.65,y,0),(1.3,.1,.09),IRON,.015) for y in (.06,.9,1.75,2.55)] + [box((x,1.3,0),(.09,2.6,.1),IRON,.015) for x in (.045,1.255)] + [box((1.12,1.32,.02),(.3,.42,.16),IRON,.03), ell((1.12,1.38,.11),(.045,.045,.03),GOLD), box((1.12,1.27,.105),(.02,.07,.02),BLK,.004), curve([(1.0,1.52,.1),(1.0,1.52,.2),(1.24,1.52,.2),(1.24,1.52,.1)],.018,.018,CHR,14)] + [cyl((0,y,0),.06,.22,IRON,16) for y in (.3,2.1)]
OUT.append(join(o,'door'))
# fixed bars panel 1.3 wide
OUT.append(join([bar((-.65+.093*2*i,.05,0),(-.65+.093*2*i,2.55,0),.035,STEEL) for i in range(8)]+[box((0,y,0),(1.4,.1,.09),IRON,.015) for y in (.06,.9,1.75,2.55)],'bars'))
# wall bench with chains, mattress, pillow (origin at wall, extends +z)
o = [box((0,.55,.4),(2.0,.1,.8),IRON,.02), box((0,.67,.4),(1.94,.16,.74),MATT,.06), box((-.72,.8,.4),(.42,.14,.56),PILL,.06), box((0,.62,.03),(2.04,.3,.06),STEEL,.015)] + [box((0,.66,.4+i*.2),(1.95,.165,.02),NAVY,.005) for i in (-1,0,1)]
for s in (-1,1):
    o += [hring((s*.92,1.5-i*.085,.06+i*.062),.035,.011,CHR,12) for i in range(11)] + [ell((s*.92,1.55,.04),(.07,.07,.03),STEEL)]
    o += [box((s*.8,.3,.1),(.08,.5,.1),IRON,.01)]
OUT.append(join(o,'bench'))
# bolts+ torn plaster bits
OUT.append(join([box((-.9+i*.3,R.uniform(.5,.75),.05),(.16,.12,.1),CONC,.03) for i in range(7)]+[bar((s*.8,.62,0),(s*.8,.62,.16),.025,CHR,8) for s in (-1,1)],'torn'))
# barred window
o = [box((0,.42,0),(1.1,.1,.2),CONC,.02), box((0,-.42,0),(1.2,.1,.26),CONC,.02)] + [box((s*.52,0,0),(.1,.9,.2),CONC,.02) for s in (-1,1)] + [bar((x,-.4,.02),(x,.4,.02),.028,STEEL) for x in (-.3,-.1,.1,.3)]
OUT.append(join(o,'win'))
# paint buckets
def bucket(m, name, full=True):
    o = [lathe([(.001,0),(.24,0),(.26,.02),(.31,.52),(.33,.53),(.33,.56),(.3,.56),(.29,.54),(.25,.05),(.001,.05)],STEEL,n=48), hring((0,.1,0),.268,.012,STEEL,40), lathe([(.281,.16),(.285,.17),(.305,.42),(.3,.43)],WHT,n=48), curve([(-.33,.5,0),(-.3,.05,.34),(.3,.05,.34),(.33,.5,0)],.012,.012,CHR,24), ell((-.33,.5,0),(.03,.04,.03),CHR), ell((.33,.5,0),(.03,.04,.03),CHR)]
    if full: o += [lathe([(.001,.5),(.29,.5),(.29,.47),(.001,.47)],m,n=40)] + [ell((.3*math.cos(a),.5-l/2,.3*math.sin(a)),(.035,.05+l/2,.03),m) for a,l in ((1.3,.2),(1.7,.1),(2.1,.26),(.8,.08))]
    OUT.append(join(o,name))
bucket(REDL,'buckR'); bucket(WHT,'buckW'); bucket(PINK,'buckP')
OUT.append(join([lathe([(.001,0),(.9,0),(.93,.06),(1.05,1.6),(1.1,1.62),(1.1,1.7),(1.0,1.7),(.98,1.62),(.88,.12),(.001,.12)],STEEL,n=64), hring((0,.3,0),.96,.03,STEEL,60), hring((0,1.3,0),1.04,.03,STEEL,60)],'vat'))
# roller: grip at origin, head up; brush
o = [lathe([(.001,-.28),(.04,-.27),(.045,-.1),(.03,.02),(.001,.03)],RED,n=20), curve([(0,0,0),(0,.35,0),(.42,.4,0),(.42,.62,0),(.3,.62,0)],.016,.016,CHR,26)]
rl = join([lathe([(.001,-.36),(.085,-.36),(.1,-.34),(.1,.34),(.085,.36),(.001,.36)],PINK,n=28)],'rl'); recenter(rl, lambda c: Vector((c.z,c.y,c.x))+V(0,.62,0))
OUT.append(join(o+[rl],'roller'))
# stopwatch face to +z, radius 1, hand separate
o = [recenter(lathe([(.001,-.2),(.9,-.2),(1.06,-.1),(1.1,0),(1.06,.1),(.98,.14),(.95,.1),(.001,.1)],CHR,n=72), lambda c: Vector((c.x,-c.z,c.y))) if False else None]
def zlathe(p, m, n=72):
    q = lathe(p, m, n=n)
    for v in q.data.vertices: x,y,z = v.co.x, v.co.y, v.co.z; v.co = Vector((x, -z, y))
    return q
o = [zlathe([(.001,-.2),(.9,-.2),(1.06,-.1),(1.1,0),(1.06,.1),(.98,.14),(.95,.1),(.94,.09)],CHR), zlathe([(.001,.085),(.95,.085),(.95,.07),(.001,.07)],WHT), cyl((0,1.08,0),.14,.2,CHR,28), cyl((0,1.26,0),.2,.16,RED,28), tube([(.24*math.cos(2*PI*i/30),1.52+.24*math.sin(2*PI*i/30),0) for i in range(30)],[.04]*30,CHR,10,closed=True)]
for s in (-1,1): q = box((0,1.16,0),(.16,.2,.16),CHR,.03); q2=recenter(q,lambda c,s=s:(lambda e:(e.rotate(Euler((0,0,0))),e)[1])(c.copy())); a=s*.62; recenter(q2,lambda c,a=a: Vector((c.x*math.cos(a)-c.z*math.sin(a),c.y,c.x*math.sin(a)+c.z*math.cos(a)))); o.append(q2)
for i in range(60):
    a = 2*PI*i/60; L = .13 if i%5==0 else .06; w = .022 if i%5==0 else .01
    o.append(tube([(.88*math.sin(a),.88*math.cos(a),.09),((.88-L)*math.sin(a),(.88-L)*math.cos(a),.09)],[w,w],BLK if i%15 else RED,6))
OUT.append(join(o,'watch'))
OUT.append(join([tube([(0,-.18,.12),(0,.74,.12)],[.035,.012],RED,8), ell((0,0,.12),(.07,.07,.04),RED), ell((0,0,.15),(.035,.035,.03),CHR)],'whand'))
# arm wrestle table + clasped arms pivoting at elbow centre (rot z)
o = [lathe([(.001,.94),(.62,.94),(.66,.97),(.66,1.02),(.62,1.04),(.001,1.04)],OAK,n=56), hring((0,.99,0),.665,.02,GOLD,56), lathe([(.42,0),(.46,.03),(.42,.08),(.12,.14),(.08,.3),(.08,.8),(.2,.94),(.001,.94)],IRON,n=40), cyl((-.2,1.04,0),.14,.05,RED,28), cyl((.2,1.04,0),.14,.05,RED,28)] + [cyl((s*.56,1.0,.0),.02,.24,CHR,12) for s in (-1,1)] + [box((s*.56,1.25,0),(.08,.05,.22),RED,.02) for s in (-1,1)]
OUT.append(join(o,'wtable'))
def arm(s, m, r, sl): return [curve([(s*.24,0,0),(s*.17,.18,.0),(s*.02,.44,0)],r,r*.72,m,14,12), curve([(s*.24,0,0),(s*.4,.06,0),(s*.62,.16,0)],r*1.05,r*1.25,sl,10,12), ell((s*.24,0,0),(r*1.1,r*1.1,r*1.1),m)]
o = arm(-1,SKIN,.095,ORNG) + arm(1,SKIN,.05,NAVY) + [ell((0,.47,0),(.12,.1,.1),SKIN)] + [ell((-.05+i*.045,.5+.02*(i%2),.085),(.035,.045,.03),SKIN,sub=2) for i in range(4)] + [ell((.0,.55,-.04),(.05,.035,.07),SKIN,sub=2)]
OUT.append(join(o,'arms'))
# teddy (sits, faces +z)
o = [ell((0,.2,0),(.17,.19,.15),FUR), ell((0,.21,.07),(.11,.13,.1),FUR2), ell((0,.48,0),(.16,.15,.14),FUR), ell((0,.44,.12),(.07,.055,.05),FUR2), ell((0,.465,.165),(.024,.018,.014),BLK), box((0,.33,.12),(.13,.05,.05),RED,.02)]
for s in (-1,1): o += [ell((s*.12,.6,0),(.06,.06,.035),FUR), ell((s*.12,.6,.02),(.035,.035,.025),FUR2), ell((s*.055,.51,.125),(.017,.02,.012),BLK), ell((s*.19,.25,.05),(.055,.12,.06),FUR), ell((s*.1,.06,.16),(.07,.07,.13),FUR), ell((s*.1,.06,.28),(.045,.045,.02),FUR2)]
OUT.append(join(o,'teddy'))
# caged ceiling lamp (hangs from y=0 down), desk lamp, stool, table, hall clock, sink
OUT.append(join([cyl((0,-.1,0),.2,.1,IRON), ell((0,-.24,0),(.14,.16,.14),LAMP), hring((0,-.26,0),.18,.012,IRON,28), hring((0,-.36,0),.13,.012,IRON,28)]+[curve([(.19*math.cos(a),-.1,.19*math.sin(a)),(.19*math.cos(a),-.28,.19*math.sin(a)),(0,-.44,0)],.01,.01,IRON,10) for a in [i*PI/3 for i in range(6)]],'clamp'))
OUT.append(join([box((0,.92,0),(2.4,.1,1.0),OAK,.03), box((0,.8,0),(2.2,.14,.86),OAK2,.02)]+[box((sx*1.05,.4,sz*.38),(.12,.8,.12),OAK2,.02) for sx in (-1,1) for sz in (-1,1)],'table'))
OUT.append(join([lathe([(.001,.52),(.22,.52),(.24,.55),(.22,.6),(.001,.6)],OAK,n=36)]+[bar((.15*math.cos(a),.53,.15*math.sin(a)),(.22*math.cos(a),0,.22*math.sin(a)),.025,STEEL,8) for a in [PI/4+i*PI/2 for i in range(4)]]+[hring((0,.22,0),.19,.012,STEEL,28)],'stool'))
OUT.append(join([box((0,.8,.2),(.5,.16,.4),CHR,.05), ell((0,.86,.2),(.18,.06,.14),IRON), curve([(0,.88,.03),(0,1.08,.05),(0,1.06,.2)],.022,.018,CHR,12), box((0,.4,.12),(.12,.8,.16),STEEL,.03)],'sink'))
OUT.append(join([box((0,.0,0),(.5,.7,.03),OAK2,.01), box((0,-.02,.02),(.43,.58,.01),WHT,.003), box((0,.31,.03),(.2,.07,.03),CHR,.01)]+[box((-.04,.18-i*.09,.028),(.28-.05*(i%2),.018,.006),IRON,.001) for i in range(5)],'clip'))
exec(src.split('# ---------- bake occlusion ----------')[1].replace("('glow', 'paper')", "('lamp',)"))
