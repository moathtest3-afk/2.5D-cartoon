# أبو المحل والمليون: محل بالليل، يخت، قصر، سيارة، دائرة، فخ -> x/web/models/mil.glb (نفس أدوات jar.py وpalace.py)
import os, sys
import bpy
from mathutils import Euler
D = os.path.dirname(os.path.abspath(__file__)); J = os.path.join(D, '..', '..', 'jar', 'blender')
src = open(os.path.join(J, 'palace.py')).read().replace("os.path.dirname(os.path.abspath(__file__))", "J")
exec(src.split('OUT = []')[0])
R = random.Random(21)
STEEL = mat('steel', (186, 192, 200), .95, .22); BLACK = mat('black', (28, 30, 38), .3, .3); GREY = mat('grey', (128, 134, 146), .3, .4); WHITE = mat('white', (240, 240, 236), 0, .3)
OAK = mat('oak', (170, 112, 68), 0, .35); WALN = mat('walnut', (92, 54, 36), 0, .3); TEAL = mat('teal', (24, 116, 122), .1, .3); REDP = mat('redp', (208, 44, 48), .1, .22); YELP = mat('yelp', (246, 192, 52), .1, .25); BLUP = mat('blup', (46, 108, 206), .1, .22)
GRNP = mat('grnp', (62, 166, 92), .1, .25); ORGP = mat('orgp', (240, 124, 44), .1, .25); PURP = mat('purp', (132, 74, 190), .1, .25); PNKP = mat('pnkp', (240, 120, 168), .1, .25); CREAM = mat('cream', (240, 222, 186), 0, .45)
LAMP = mat('lamp', (255, 244, 220), 0, .8, 1.0); NBLU = mat('nblu', (90, 200, 255), 0, .8, 1.0); GRSS = mat('grass', (86, 150, 70), 0, .8); GLS = mat('glassy', (150, 200, 226), .4, .04); RUB = mat('rubber', (30, 30, 34), 0, .7); LEATH = mat('leather', (112, 62, 34), .05, .42); SHEET = mat('sheet', (92, 112, 172), 0, .85); PILL = mat('pillow', (236, 236, 244), 0, .8); TICK = mat('ticket', (255, 214, 84), .55, .25); PAPR = mat('paperw', (238, 232, 214), 0, .85); MONEY = mat('money', (112, 168, 104), 0, .7); SKIN = mat('stonew', (236, 224, 202), 0, .5); TILE = mat('tile', (196, 92, 62), 0, .5)
PRD = [REDP, YELP, BLUP, GRNP, ORGP, PURP, PNKP, WHITE, TEAL]
OUT = []
def cyl(c, r, h, m, n=24, b=.012): return lathe([(.001,0),(r-b,0),(r,b),(r,h-b),(r-b,h),(.001,h)], m, c, n)
def can(x, y, z, m): return [cyl((x,y,z),.035,.13,m,14,.006), cyl((x,y+.128,z),.03,.008,STEEL,14,.002)]
def bottle(x, y, z, m, h=.3): return [lathe([(.001,0),(.04,0),(.044,.02),(.044,h*.58),(.016,h*.8),(.016,h*.93),(.001,h*.93)],m,(x,y,z),14), cyl((x,y+h*.92,z),.02,.03,WHITE,10,.004)]
def carton(x, y, z, m, w=.16, h=.24, d=.07):
    m2 = R.choice([WHITE, YELP, CREAM]); return [box((x,y+h/2,z),(w,h,d),m,.006), box((x,y+h*.58,z+d/2+.001),(w*.72,h*.3,.004),m2,.001)]
def bag(x, y, z, m): return [ell((x,y+.13,z),(.085,.12,.045),m,sub=3), box((x,y+.245,z),(.15,.03,.012),m,.003), ell((x,y+.13,z+.03),(.05,.05,.02),R.choice([WHITE,YELP]),sub=2)]
def stock(w, y, z, kind=None):
    o = []; x = -w/2+.05
    while x < w/2-.1:
        k = kind or R.choice(['c','b','x','x','g']); m = R.choice(PRD); n = R.randint(2,4)
        for _ in range(n):
            s = {'c':.08,'b':.095,'x':.175,'g':.18}[k]
            if x+s > w/2: break
            o += {'c':can,'b':bottle,'x':carton,'g':bag}[k](x+s/2, y, z+R.uniform(-.01,.01), m); x += s
        x += .015
    return o
# shelf unit 2.0 wide, 2.1 high, faces +z
o = [box((0,1.05,-.24),(2.0,2.1,.04),CREAM,.01), box((0,.06,0),(2.0,.12,.5),BLACK,.01), box((0,2.13,-.02),(2.04,.12,.46),REDP,.02)]
for s in (-1,1): o.append(box((s*1.0,1.05,-.02),(.04,2.1,.48),GREY,.01))
for i in range(5):
    y = .14+i*.39; o += [box((0,y,0),(1.94,.03,.44),GREY,.006), box((0,y-.005,.225),(1.94,.05,.015),YELP if i%2 else WHITE,.003)]; o += stock(1.9, y+.018, .1)
OUT.append(join(o,'shelf'))
# drinks fridge 1.9 wide 2.3 high
o = [box((0,1.15,-.36),(1.9,2.3,.05),WHITE,.01), box((0,2.32,0),(1.96,.3,.78),BLUP,.04), box((0,.1,0),(1.9,.2,.74),BLACK,.02), box((0,2.12,.2),(1.7,.03,.06),NBLU,.005)]
for x in (-.95,0,.95): o.append(box((x,1.2,.34),(.05,1.98,.05),STEEL,.012))
for x in (-.95,.95): o += [box((x,1.15,0),(.05,2.1,.74),GREY,.02), box((x*.955,1.2,.1),(.02,1.9,.03),NBLU,.004)]
for x in (-.09,.09): o.append(box((x,1.2,.4),(.025,.55,.03),STEEL,.008))
for y in (.24,2.14): o.append(box((0,y,.34),(1.9,.05,.05),STEEL,.01))
for i in range(5):
    y = .26+i*.375; o.append(box((0,y,.0),(1.84,.02,.6),STEEL,.004)); o += stock(1.8, y+.012, .2, 'b' if i%2==0 else 'c')
OUT.append(join(o,'fridge'))
# counter: customer at +z, cashier at -z. top y=1.02
o = [box((0,.5,0),(2.5,.98,.62),TEAL,.02), box((0,1.0,.02),(2.62,.07,.76),OAK,.02), box((0,.08,.02),(2.5,.14,.64),BLACK,.01), box((0,.9,.325),(2.44,.03,.02),NBLU,.004)]
for i in range(6): o.append(box((-1.04+i*.416,.5,.32),(.36,.62,.02),TEAL,.02))
o += [box((-.95,1.12,.24),(.5,.17,.24),STEEL,.01)] + [box((-1.12+j*.115,1.17,.24+k*.1-.05),(.09,.12,.05),PRD[(j*2+k)%9],.008) for j in range(4) for k in range(2)]
OUT.append(join(o,'counter'))
# register + lotto terminal (screen quads added in three)
o = [box((0,.07,0),(.44,.14,.42),BLACK,.015), box((0,.075,.215),(.36,.09,.012),GREY,.006), box((0,.2,-.02),(.38,.12,.34),GREY,.03), box((0,.42,-.08),(.36,.26,.035),BLACK,.015), box((0,.3,-.08),(.05,.12,.04),BLACK,.01)]
for i in range(4):
    for j in range(3): o.append(box((-.11+i*.07,.265,.02+j*.055),(.055,.018,.042),[WHITE,WHITE,YELP,REDP][i],.005))
OUT.append(join(o,'register'))
o = [box((0,.13,0),(.42,.26,.4),YELP,.035), box((0,.43,-.02),(.46,.34,.05),BLACK,.02), box((0,.29,-.02),(.07,.1,.05),BLACK,.01), box((0,.12,.2),(.26,.03,.02),BLACK,.004), box((0,.6,-.02),(.3,.025,.06),REDP,.01), curve([(.26,.0,.12),(.42,.05,.16),(.34,.2,.14)],.012,.012,BLACK,14)]
OUT.append(join(o,'lotto'))
o = [box((0,.02,0),(.1,.04,.12),BLACK,.012), curve([(0,.03,0),(0,.18,-.05),(0,.27,.02)],.022,.026,BLACK,12), box((0,.29,.05),(.09,.07,.17),BLACK,.02), box((0,.285,.137),(.07,.035,.006),REDP,.002)]; OUT.append(join(o,'scanner'))
# bin with paper
o = [lathe([(.001,.01),(.17,.01),(.18,.02),(.23,.58),(.245,.6),(.225,.6),(.165,.04),(.001,.04)],STEEL,n=40)] + [hring((0,.12+i*.1,0),.187+i*.01,.007,GREY,40) for i in range(5)]
for i in range(16): a = i*2.4; q = .04+.13*math.sqrt(i/16); o.append(ell((q*math.cos(a),.52+R.random()*.09,q*math.sin(a)),(.05+R.random()*.02,.045,.05),R.choice([PAPR,PAPR,WHITE,YELP]),Euler((i,i*2,i)),sub=1))
OUT.append(join(o,'bin'))
# snack rack tower, crates, pendant
o = [cyl((0,0,0),.26,.05,BLACK), cyl((0,.05,0),.025,1.6,STEEL)]
for i in range(4):
    y = .25+i*.36; o.append(hring((0,y,0),.26,.01,STEEL,30))
    for k in range(7): a = 2*PI*k/7; m = R.choice(PRD); o.append(ell((.24*math.sin(a),y+.13,.24*math.cos(a)),(.075,.12,.04),m,Euler((0,0,a)),sub=2))
OUT.append(join(o,'rack'))
OUT.append(join([tube([(0,0,0),(0,1.2,0)],[.008,.008],BLACK,6), lathe([(.02,0),(.05,-.02),(.2,-.14),(.23,-.2),(.215,-.2),(.04,-.03)],TEAL,n=40), ell((0,-.14,0),(.075,.08,.075),LAMP)],'pendant'))
# wallet
o = [box((-.105,.0,0),(.2,.022,.16),LEATH,.01,.18), box((.105,0,0),(.2,.022,.16),LEATH,.01,-.18), box((.105,.016,.0),(.17,.006,.13),LEATH,.003,-.18)] + [box((-.1+i*.004,.02+i*.004,-.01),(.17,.002,.11),MONEY,0,.18) for i in range(4)] + [box((.105,.024+i*.005,.04-i*.032),(.15,.004,.045),[BLUP,GRNP,YELP][i],.001,-.18) for i in range(3)] + [box((0,-.018,0),(.05,.02,.158),LEATH,.008)]
OUT.append(join(o,'wallet'))
# bed (headboard at -z, sleeper along z), lamp stand
o = [box((0,.28,0),(1.7,.24,2.3),WALN,.03), box((0,.5,.02),(1.62,.26,2.2),PILL,.09), box((0,.62,.42),(1.74,.16,1.5),SHEET,.075), box((0,.695,-.26),(1.74,.05,.24),PILL,.02), box((0,.85,-1.16),(1.8,1.3,.1),WALN,.05), box((0,.95,-1.1),(1.5,.8,.04),SHEET,.03)]
for s in (-1,1): o += [ell((s*.4,.72,-.8),(.36,.12,.24),PILL), cyl((s*.8,0,1.08),.05,.18,WALN), cyl((s*.8,0,-1.08),.05,.18,WALN)]
OUT.append(join(o,'bed'))
OUT.append(join([box((0,.3,0),(.5,.6,.46),WALN,.03), box((0,.4,.235),(.4,.2,.02),OAK,.01), ell((0,.4,.255),(.02,.02,.02),GOLD,sub=2), cyl((0,.6,0),.08,.03,GOLD), cyl((0,.62,0),.015,.26,GOLD), lathe([(.17,.82),(.11,1.06),(.105,1.06),(.165,.82)],LAMP,n=32)],'night'))
# yacht, bow +x
hp = []; bm = bmesh.new(); rows = []
for i in range(25):
    u = i/24; x = -3.2+6.6*u; w = .95*(1-max(0,(u-.35)/.65)**2.2)*(.86+.14*min(1,u*5)); k = .0+.55*max(0,(u-.55)/.45)**1.6; T = .95+.32*u*u
    rows.append([bm.verts.new(V(x+(.25*T if u>.9 else 0)*s2, y, z)) for y,z,s2 in ((T,-w,1),(.5,-w*.86,.6),(.02+k*.5,-w*.45,.2),(-.1+k*.8,0,0),(.02+k*.5,w*.45,.2),(.5,w*.86,.6),(T,w,1))])
for a,b in zip(rows,rows[1:]):
    for j in range(6): bm.faces.new((a[j],a[j+1],b[j+1],b[j]))
    bm.faces.new((a[6],a[0],b[0],b[6]))
bm.faces.new(rows[0]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); hull = obj('hull', bm, WHITE)
o = [hull, box((-.7,1.32,0),(3.4,.62,1.36),WHITE,.12), box((-.55,1.36,0),(3.2,.3,1.4),GLS,.04), box((-1.0,1.86,0),(2.2,.5,1.1),WHITE,.12), box((-.9,1.9,0),(2.1,.24,1.14),GLS,.04), box((-1.2,2.18,0),(2.3,.07,1.2),WHITE,.03), box((-1.6,.99,0),(3.0,.04,1.6),OAK,.01), tube([(-1.5,2.2,0),(-1.7,2.95,0)],[.05,.02],WHITE,10), ell((-1.62,2.6,0),(.16,.06,.16),WHITE)]
for s in (-1,1):
    o += [tube([(-3.1,1.32,s*.82),(0,1.36,s*.93),(1.6,1.44,s*.78),(3.2,1.58,s*.05)],[.018]*4,GOLD,8), tube([(-3.18,.72,s*.8),(0,.76,s*.94),(1.8,.84,s*.66),(3.35,1.06,s*.03)],[.035]*4,GOLD,8)]
    for i in range(7): x = -3+i*.75; o.append(tube([(x,.96,s*(.8 if x<0 else .8-.12*x)),(x,1.36,s*(.83 if x<0 else .84-.12*x))],[.012,.012],GOLD,6))
    for i in range(5): o.append(ell((-1.8+i*.6,.55,s*.86),(.11,.11,.05),GLS,sub=2))
OUT.append(join(o,'yacht'))
# mansion, faces +z
o = [box((0,.08,.2),(6.4,.16,3.4),SKIN,.03), box((0,1.05,0),(5.4,1.9,2.0),SKIN,.03), box((0,2.08,0),(5.7,.16,2.3),WHITE,.03), box((0,2.7,-.1),(3.0,1.1,1.7),SKIN,.03), box((0,3.3,-.1),(3.3,.14,2.0),WHITE,.03)]
def prism(x, y, z, w, h, d, m):
    b = bmesh.new(); v = [b.verts.new(V(x+a*w/2,y+c*h,z+e*d/2)) for e in (-1,1) for a,c in ((-1,0),(1,0),(0,1))]
    for f in ((0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)): b.faces.new([v[i] for i in f])
    bmesh.ops.recalc_face_normals(b, faces=b.faces); return obj('p', b, m, False)
o += [prism(0,2.16,1.15,2.5,.62,.7,WHITE), prism(0,2.24,1.5,1.9,.42,.04,GOLD), box((0,3.62,-.1),(1.2,.5,1.2),SKIN,.03), lathe([(.62,0),(.6,.2),(.45,.42),(.2,.56),(.03,.62),(.03,.85),(.001,.9)],GOLD,(0,3.86,-.1),40)]
for i in range(4): x = -1.05+i*.7; o += [lathe([(.15,0),(.15,.08),(.1,.12),(.09,1.72),(.14,1.8),(.16,1.9),(.001,1.9)],WHITE,(x,.16,1.36),24,10,.05)]
for s in (-1,1):
    for x in (1.5,2.2): o += [box((s*x,1.15,1.01),(.42,.95,.03),LAMP,.01), box((s*x,1.15,1.03),(.03,.95,.03),WHITE,.004), box((s*x,1.67,1.03),(.54,.09,.07),WHITE,.015), box((s*x,.65,1.03),(.54,.06,.1),WHITE,.015)]
    o += [box((s*.85,2.72,.77),(.4,.6,.03),LAMP,.01), box((s*.85,3.05,.79),(.5,.07,.06),WHITE,.01), lathe([(.001,0),(.22,.02),(.24,.3),(.2,.75),(.08,1.15),(.001,1.3)],GRSS,(s*1.75,.16,1.75),20), lathe([(.001,0),(.2,.0),(.22,.24),(.18,.26),(.001,.24)],WHITE,(s*2.7,.16,1.8),20), ell((s*2.7,.6,1.8),(.27,.27,.27),GRSS)]
o += [box((0,.95,1.01),(.7,1.5,.04),WALN,.01), box((0,2.72,.77),(.5,.65,.03),LAMP,.01)] + [box((0,.02+i*.05,2.2-i*.16),(1.9-i*.12,.06,.3),WHITE,.01) for i in range(3)]
OUT.append(join(o,'mansion'))
# old car: body as parts, faces +x. wheels separate
o = [box((0,.52,0),(3.5,.42,1.5),REDP,.16), box((-.15,.66,0),(3.3,.22,1.46),REDP,.1), box((-.2,1.02,0),(1.75,.52,1.26),REDP,.14), box((-.2,1.02,0),(1.6,.34,1.3),GLS,.03), box((-.2,1.02,0),(1.79,.32,1.1),GLS,.03), box((-.2,1.0,0),(.09,.46,1.32),REDP,.02), box((-.2,1.29,0),(1.5,.05,1.14),WHITE,.03), box((1.76,.42,0),(.12,.16,1.5),STEEL,.05), box((-1.76,.42,0),(.12,.16,1.5),STEEL,.05), box((0,.53,.76),(3.2,.05,.02),STEEL,.008), box((0,.53,-.76),(3.2,.05,.02),STEEL,.008), box((1.73,.6,0),(.05,.18,.8),STEEL,.02)]
for s in (-1,1):
    o += [ell((1.72,.62,s*.55),(.07,.13,.13),LAMP), ell((-1.74,.62,s*.6),(.05,.09,.1),mat('tail',(255,50,40),0,.6,.9)), box((-.55,.72,s*.755),(.16,.03,.02),STEEL,.006), ell((.62,.92,s*.8),(.05,.06,.09),REDP)]
    for x in (-1.1,1.1): o.append(hring((0,0,0),.01,.001,BLACK,6))
OUT.append(join(o,'car'))
w = lathe([(.001,-.1),(.17,-.1),(.2,-.11),(.31,-.1),(.34,-.06),(.34,.06),(.31,.1),(.2,.11),(.17,.1),(.001,.1)],RUB,n=40); w2 = [lathe([(.001,s*.1),(.06,s*.115),(.17,s*.105),(.18,s*.09)],STEEL,n=32) for s in (-1,1)]+[ell((.11*math.cos(k*2*PI/5),s*.108,.11*math.sin(k*2*PI/5)),(.03,.012,.03),BLACK,sub=2) for k in range(5) for s in (-1,1)]
wh = join([w]+w2,'wheel')
for v in wh.data.vertices: v.co = Vector((v.co.x, v.co.z, -v.co.y))
OUT.append(wh)
# office counter (marble + brass), glass booth frame, bench, queue post, badge, cuffs-free
MARB = mat('marblew', (226, 220, 210), .05, .12)
o = [box((0,.52,0),(4.4,1.04,.7),MARB,.03), box((0,1.07,.03),(4.6,.08,.9),WALN,.025), box((0,.1,.02),(4.42,.18,.72),BLACK,.01), box((0,.96,.36),(4.3,.03,.02),GOLD,.004), box((0,2.95,.1),(4.5,.14,.16),GOLD,.03)]
for x in (-2.2,-.75,.75,2.2): o += [box((x,2.0,.1),(.08,1.85,.1),GOLD,.02)]
for i in range(9): o.append(box((-2+i*.5,.55,.352),(.4,.68,.015),MARB,.02))
OUT.append(join(o,'desk'))
o = [cyl((0,0,0),.16,.03,GOLD), cyl((0,.03,0),.025,.92,GOLD), ell((0,.98,0),(.05,.05,.05),GOLD)]; OUT.append(join(o,'post'))
o = [box((0,.46,0),(1.9,.09,.5),LEATH,.04), box((0,.86,-.24),(1.9,.5,.08),LEATH,.04)] + [box((s*.8,.21,0),(.06,.42,.44),GOLD,.015) for s in (-1,1)]; OUT.append(join(o,'bench'))
pts = []
for k in range(16): a = 2*PI*k/16; q = .3 if k%2 else .23; pts.append((q*math.sin(a),q*math.cos(a)))
b = bmesh.new(); f1 = [b.verts.new(V(x,y,.03)) for x,y in pts]; f0 = [b.verts.new(V(x*1.08,y*1.08,-.02)) for x,y in pts]; b.faces.new(f1); b.faces.new(f0[::-1])
for k in range(16): b.faces.new((f0[k],f0[(k+1)%16],f1[(k+1)%16],f1[k]))
bmesh.ops.recalc_face_normals(b, faces=b.faces); st = obj('st', b, GOLD, False)
OUT.append(join([st, ell((0,0,.03),(.15,.15,.03),BLUP), tube([(.16*math.sin(2*PI*i/40),.16*math.cos(2*PI*i/40),.045) for i in range(40)],[.014]*40,GOLD,8,closed=True)] + [ell((pts[k][0]*1.02,pts[k][1]*1.02,.02),(.03,.03,.02),GOLD,sub=2) for k in range(1,16,2)],'badge'))
# the giant trap: base 3.0 x 1.7 (long x), bar pivot separate
o = [box((0,.1,0),(3.4,.2,1.8),OAK,.04)] + [box((0,.202,-.75+i*.3),(3.38,.004,.012),WALN,0) for i in range(6)]
sp = [(0+.13*math.cos(a), .34+.13*math.sin(a), z) for a,z in ((i*.42, -.62+i*.0085) for i in range(146))]
o += [tube(sp,[.028]*len(sp),STEEL,7), tube([(0,.34,-.8),(0,.34,.8)],[.03,.03],STEEL,10), box((0,.24,-.8),(.2,.1,.08),STEEL,.02), box((0,.24,.8),(.2,.1,.08),STEEL,.02), box((.95,.24,0),(.5,.05,.5),GOLD,.02), tube([(.72,.26,0),(.3,.5,0),(-.7,.34,0)],[.018]*3,STEEL,8), box((-1.45,.25,0),(.14,.1,.2),STEEL,.02)]
OUT.append(join(o,'trap'))
o = [tube([(0,0,-.74),(-1.42,0,-.74)],[.04,.04],STEEL,10), tube([(0,0,.74),(-1.42,0,.74)],[.04,.04],STEEL,10), tube([(-1.42,0,-.76),(-1.42,0,.76)],[.045,.045],STEEL,10), ell((-1.42,0,-.75),(.05,.05,.05),STEEL,sub=2), ell((-1.42,0,.75),(.05,.05,.05),STEEL,sub=2)]; OUT.append(join(o,'trapbar'))
# printing press: tickets come out at +z
o = [box((0,.45,-.2),(2.0,.9,1.2),TEAL,.05), box((0,1.0,-.35),(2.0,.3,.8),TEAL,.06), box((0,.62,.5),(1.7,.08,.7),STEEL,.02), box((0,.05,-.2),(2.1,.1,1.3),BLACK,.02), box((.75,1.25,-.3),(.36,.26,.3),BLACK,.03), ell((.68,1.41,-.2),(.04,.04,.04),REDP,sub=2), ell((.82,1.41,-.2),(.04,.04,.04),GRNP,sub=2)]
OUT.append(join(o,'press'))
rl = lathe([(.001,-.85),(.13,-.85),(.16,-.83),(.16,.83),(.13,.85),(.001,.85)],STEEL,n=32); rr = [lathe([(.165,y-.05),(.17,y-.04),(.17,y+.04),(.165,y+.05)],YELP,n=32) for y in (-.6,-.2,.2,.6)]
ro = join([rl]+rr,'roller')
for v in ro.data.vertices: v.co = Vector((v.co.z, v.co.y, v.co.x))
OUT.append(ro)
# money pile, street lamp, road sign post
o = []
for i in range(5):
    for j in range(3):
        for k in range(R.randint(1,4)): o += [box((-.6+i*.3+R.uniform(-.02,.02),.05+k*.1,-.25+j*.2),(.27,.09,.13),MONEY,.01), box((-.6+i*.3,.05+k*.1,-.25+j*.2),(.06,.094,.134),CREAM,.004)]
for i in range(40): a = i*2.4; q = .7+.25*R.random(); o.append(lathe([(.001,-.012),(.06,-.012),(.065,0),(.06,.012),(.001,.012)],GOLD,(q*math.cos(a)*1.1,.014+R.random()*.02,q*math.sin(a)*.6),16))
OUT.append(join(o,'money'))
o = [lathe([(.001,0),(.14,0),(.14,.1),(.06,.2),(.045,3.6),(.001,3.6)],BLACK,n=20), curve([(0,3.5,0),(0,4.05,0),(.75,4.0,0)],.04,.035,BLACK,14), box((.85,3.97,0),(.5,.07,.18),BLACK,.03), box((.85,3.925,0),(.42,.03,.13),LAMP,.01)]; OUT.append(join(o,'lamppost'))
exec(src.split('# ---------- bake occlusion ----------')[1].replace("('glow', 'paper')", "('lamp', 'nblu', 'tail')"))
