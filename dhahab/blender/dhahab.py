# ذهب بمنجم ذهب: حايط صخر، نفق، عرگ ذهب، منفاخ، عربة، سكة، فانوس، معول، طاسة، عدسة، جنطة، كيس ذهب، تل ومدخل -> x/web/models/dhahab.glb
import os; exec(open(os.path.join(os.environ.get('C25D') or os.path.abspath('.'), 'x', 'blender', 'kit.py')).read())
R = random.Random(12); LEA = mat('leather', (128, 74, 40), 0, .6); LEA2 = mat('leather2', (84, 46, 28), 0, .65); SACK = mat('sack', (196, 164, 112), 0, .9); SAND = mat('sand', (214, 160, 102), 0, .95); SAND2 = mat('sand2', (190, 128, 82), 0, .95); GLS = mat('gls', (190, 224, 236), .1, .05); GRN = mat('cash', (96, 164, 100), 0, .8); CREAM = mat('cream', (240, 224, 192), 0, .6); GOLDR = mat('goldr', (255, 190, 60), 1, .3); CACT = mat('cact', (74, 132, 76), 0, .8)
def sheet(f, nu, nv, m, name):   # شبكة: f(u,v) -> (x,y,z)
    me = bpy.data.meshes.new(name); vs = [tuple(V(*f(i/nu, j/nv))) for j in range(nv+1) for i in range(nu+1)]; fs = [(j*(nu+1)+i, j*(nu+1)+i+1, (j+1)*(nu+1)+i+1, (j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]; me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new(name, me); S.collection.objects.link(o); return o
def nz(x, y, z, s=1): p = Vector((x*.9+s, y*.9, z*.9+s*2)); return noise.noise(p)*.55 + noise.noise(p*2.3)*.28 + round(noise.noise(p*3.1+Vector((5,1,2)))*4)/4*.16
def fr(x, y): return .55*nz(x, y, 0, 3)
OUT.append(sheet(lambda u,v: (lambda x,y: (x, y, fr(x,y)))(-3.6+7.2*u, -.1+4.1*v), 54, 32, ROCK, 'rwall'))
OUT.append(sheet(lambda u,v: (lambda x,y: (x, y, .4*nz(x, y, 0, 8)))(-3.6+7.2*u, -.1+4.1*v), 54, 32, ROCK2, 'rwall2'))
# نفق: محوره z من 0 إلى -9
def tun(u, v):
    a = PI*u; z = -9*v; x = -1.75*math.cos(a); y = 2.75*math.sin(a)**.55; n = .3*nz(x*1.2, y*1.2, z, 6); return (x*(1+n*.5), max(0,y*(1+n*.32)), z)
OUT.append(sheet(tun, 26, 50, ROCK, 'tunnel'))
OUT.append(sheet(lambda u,v: (lambda x,z: (x, .03+.06*nz(x,0,z,4), z))(-2.4+4.8*u, 1-11*v), 20, 40, ROCK2, 'tfloor'))
# إطار خشب
o = [rot(box((s*1.42,1.25,0),(.24,2.5,.24),OAK2,.03),(0,0,s*.05),(s*1.42,1.25,0)) for s in (-1,1)]+[box((0,2.5,0),(3.3,.26,.28),OAK2,.03)]+[rot(box((s*1.12,2.2,.0),(.55,.1,.14),OAK2,.015),(0,s*.78,0),(s*1.12,2.2,0)) for s in (-1,1)]+[ell((s*1.38,2.5,.15),(.03,.03,.02),IRON) for s in (-1,1)]
OUT.append(join(o,'frame'))
OUT.append(join([bar((s*.34,.07,1),(s*.34,.07,-9),.035,STEEL,8) for s in (-1,1)]+[box((0,.03,.8-i*.55),(1.0,.06,.16),OAK2,.01) for i in range(18)],'rails'))
# عربة (على السكة، وجهها z)
o = [mapv(box((0,.62,0),(.9,.62,1.2),IRON,.05), lambda c: Vector((c.x*(.78+.36*(c.z-.3)/.62), c.y*(.82+.3*(c.z-.3)/.62), c.z))), box((0,.3,0),(.66,.08,1.05),OAK2,.01)]+[box((0,.94,z),(1.04,.06,.05),STEEL,.01) for z in (-.66,.66)]+[box((s*.5,.94,0),(.05,.06,1.32),STEEL,.01) for s in (-1,1)]+[xl([(.001,-.04),(.15,-.04),(.17,0),(.13,.04),(.001,.04)],STEEL,24,(s*.36,.17,z)) for s in (-1,1) for z in (-.34,.34)]
OUT.append(join(o,'cart'))
OUT.append(join([rockb((R.uniform(-.3,.3),.9+R.uniform(0,.22),R.uniform(-.42,.42)),(.2,.17,.2),ROCK if i%2 else ROCK2,i,.4,2) for i in range(14)],'crocks'))
OUT.append(join([rockb((R.uniform(-.75,.75),.12+R.uniform(0,.3)*(1-abs(R.uniform(-1,1))),R.uniform(-.4,.4)),(R.uniform(.14,.28),)*3,ROCK if i%2 else ROCK2,i+30,.4,2) for i in range(16)],'pile'))
for i in range(6): OUT.append(join([rockb((0,0,0),(.36,.3,.26),ROCK if i%2 else ROCK2,i+60,.5,3)],f'chunk{i}'))
# عرگ الذهب: شريط متعرّج وعقد
fv = lambda k: (-3.2+k*.32, 1.55+.42*math.sin(k*.62)+.12*math.sin(k*1.9), .16+.05*math.sin(k*1.3))
pts = [fv(i) for i in range(21)]; vb = tube([fv(i/5) for i in range(101)],[.2+.08*math.sin(i*.34)+.03*math.sin(i*1.1) for i in range(101)],GOLDR,20)
for v in vb.data.vertices: q = v.co; v.co = q+Vector((noise.noise(q*3.4),.5*noise.noise(q*3.4+Vector((3,0,0))),noise.noise(q*3.4+Vector((0,5,0)))))*.16+Vector((noise.noise(q*9),.4*noise.noise(q*9+Vector((3,0,0))),noise.noise(q*9+Vector((0,5,0)))))*.06
o = [vb]+[rockb((x+R.uniform(-.14,.14),y+R.uniform(-.26,.26),z+R.uniform(-.02,.1)),(R.uniform(.05,.14),R.uniform(.05,.14),R.uniform(.04,.08)),GOLDR,i,.6,3) for i,(x,y,z) in enumerate(pts*4)]
for i in (2,4,7,9,11,13,15,18):
    x,y,z = pts[i]; s = 1 if i%2 else -1; L2 = R.uniform(.5,1.1); c = tube([(x+.34*k/14+.06*math.sin(k*.9),y+s*L2*k/14,z-.04-.1*k/14) for k in range(15)],[.1*(1-k/15)+.02 for k in range(15)],GOLDR,10)
    for v in c.data.vertices: q = v.co; v.co = q+Vector((noise.noise(q*7),0,noise.noise(q*7+Vector((0,5,0)))))*.07
    o.append(c)
OUT.append(join(o,'vein'))
# منفاخ (يصب +x، المقبض ورا)
def pear(u): return .08+.34*math.sin(PI*min(1,u*1.02))**.8*(1-.25*u)
o = []
for s in (-1,1):
    b = lathe([(.001,-.025),(.3,-.025),(.31,0),(.3,.025),(.001,.025)],OAK,n=40)
    mapv(b, lambda c,s=s: Vector((c.x*1.25+(.18 if c.x>0 else 0)*abs(c.x)/.3, c.y*.92*(1-.55*max(0,c.x)/.31), c.z+s*(.17-.13*(c.x+.31)/.62)))); o.append(b)
    o.append(box((-.55,s*.19,0),(.36,.05,.1),OAK2,.02)); o.append(ell((0,s*.155,0),(.05,.03,.05),GOLD))
for k in range(4): z = (k-1.5)*.075; w = tube([(.34*math.cos(a)*1.12+(.1 if math.cos(a)>0 else 0)*math.cos(a), z*(1-.6*(math.cos(a)+1)/2), .265*math.sin(a)*(1-.35*max(0,math.cos(a)))) for a in [2*PI*i/40 for i in range(40)]],[.045]*40,LEA if k%2 else LEA2,8,closed=True); o.append(w)
o += [xl([(.001,.38),(.075,.38),(.06,.5),(.035,.8),(.05,.84),(.028,.84),(.001,.8)],BRS,24)]
OUT.append(join(o,'bellows'))
# معول: المقبض y من 0 لـ1 والراس فوگ
o = [lathe([(.001,0),(.04,0),(.032,.3),(.036,.9),(.045,1.06),(.001,1.06)],OAK,n=18), curve([(-.46,.86,0),(-.24,1.0,0),(0,1.03,0),(.24,1.0,0),(.46,.86,0)],.03,.03,STEEL,24,10), box((0,1.02,0),(.16,.12,.11),IRON,.02)]
OUT.append(join(o,'pick'))
OUT.append(join([lathe([(.001,0),(.03,0),(.026,.4),(.001,.4)],OAK,n=14), box((0,.43,0),(.2,.09,.09),STEEL,.015)],'hammer'))
# فانوس
o = [lathe([(.001,0),(.13,0),(.14,.03),(.12,.07),(.001,.07)],BRS,n=28), lathe([(.085,.07),(.115,.16),(.085,.27)],GLS,n=28), ell((0,.15,0),(.028,.06,.028),LAMP), lathe([(.001,.35),(.05,.33),(.11,.27),(.06,.27),(.001,.27)],BRS,n=28), tube([(.12*math.cos(a),.27+.2*math.sin(a),0) for a in [PI*i/14 for i in range(15)]],[.008]*15,IRON,6)]+[bar((.12*math.cos(a),.05,.12*math.sin(a)),(.1*math.cos(a),.28,.1*math.sin(a)),.007,IRON,6) for a in (.8,2.36,3.93,5.5)]
OUT.append(join(o,'lantern'))
# طاسة الذهب، عدسة، جنطة، كيس، حزم
OUT.append(join([lathe([(.001,0),(.5,0),(.52,.02),(.84,.3),(.88,.31),(.86,.34),(.82,.32),(.5,.05),(.001,.04)],IRON,n=64)]+[hring((0,.1+i*.05,0),.59+i*.07,.008,STEEL,50) for i in range(4)],'pan'))
OUT.append(join([zl([(.93,-.06),(1.0,-.08),(1.06,0),(1.0,.08),(.93,.06)],BRS,64), rot(lathe([(.001,-1.02),(.08,-1.02),(.1,-1.25),(.07,-1.6),(.1,-2.2),(.001,-2.25)],WALN,n=24)  ,(0,-.5,0))],'lens'))
OUT.append(join([box((0,.24,0),(.74,.48,.22),LEA,.04), box((0,.36,0),(.76,.03,.24),LEA2,.005), tube([(-.13,.48,0),(-.12,.56,0),(.12,.56,0),(.13,.48,0)],[.02]*4,LEA2,8)]+[box((s*.2,.34,.12),(.07,.1,.02),GOLD,.01) for s in (-1,1)],'case'))
OUT.append(join([lathe([(.001,0),(.2,0),(.27,.1),(.28,.26),(.2,.42),(.12,.47),(.18,.56),(.001,.5)],SACK,n=30), hring((0,.47,0),.13,.022,LEA2,24)]+[ell((R.uniform(-.09,.09),.55+R.uniform(0,.04),R.uniform(-.09,.09)),(.05,.035,.05),GOLDR,sub=2) for i in range(12)],'gsack'))
OUT.append(join([o_ for i in range(6) for o_ in [box(((i%3-1)*.26,.05+(i//3)*.09,0),(.23,.08,.12),GRN,.008), box(((i%3-1)*.26,.05+(i//3)*.09,0),(.06,.084,.124),CREAM,.002)]],'cash'))
# برا: تل ومدخل، صبار، لافتة
def hill(u, v):
    x = -9+18*u; k = max(0,1-(x/8.2)**2); y = 5.4*k**.8*v; z = -2.2*v*v*2.2-.3*v; d = math.hypot(x/1.5,(y-.6)/1.9); n = .9*nz(x*.5,y*.6,z,2); return (x, y*(1+n*.12), z+n*(.5+.6*min(1,max(0,d-.8))))
hs = sheet(hill, 70, 30, SAND2, 'hillm'); OUT.append(join([hs]+[rockb((s*R.uniform(2.4,5.2),.25,R.uniform(.1,.9)),(R.uniform(.35,.7),)*3,SAND if i%2 else SAND2,i,.35,3) for i in range(7) for s in (-1,1)],'hill'))
OUT.append(join([lathe([(.001,0),(.2,0),(.22,.3),(.22,1.7),(.14,1.9),(.001,1.95)],CACT,n=18,ribs=6,depth=.12), curve([(.15,.8,0),(.55,.85,0),(.6,1.4,0)],.13,.1,CACT,16,10), curve([(-.15,1.0,0),(-.5,1.05,0),(-.52,1.45,0)],.11,.09,CACT,16,10)],'cactus'))
OUT.append(join([box((0,.7,0),(.1,1.4,.1),OAK2,.01)],'post'))
bake()
