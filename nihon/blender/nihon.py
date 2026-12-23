# شركة يابانية: أغراض المكتب والغرفة الفارغة -> x/web/models/nihon.glb (نفس أدوات jar.py وpalace.py)
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); J = os.path.join(D, '..', '..', 'jar', 'blender')
src = open(os.path.join(J, 'palace.py')).read().replace("os.path.dirname(os.path.abspath(__file__))", "J")
exec(src.split('OUT = []')[0])
OAK = mat('oak', (206, 158, 104), 0, .32); STEEL = mat('steel', (176, 182, 190), .9, .28); BLACK = mat('black', (34, 36, 42), .2, .35); GREY = mat('grey', (150, 156, 164), .1, .45)
WHITE = mat('white', (238, 238, 232), 0, .35); FAB = mat('fabric', (52, 78, 112), 0, .8); LAMP = mat('glow', (255, 248, 226), 0, .8, 1.0); LEAF = mat('leaf', (74, 138, 74), 0, .4); POT = mat('pot', (206, 104, 66), 0, .4)
WATER = mat('water', (120, 186, 226), .3, .06); CARD = mat('card', (196, 148, 96), 0, .75); TROU = mat('trouser', (62, 58, 66), 0, .7); SHOE = mat('shoe', (48, 26, 18), .2, .16); SOLE = mat('sole', (168, 128, 88), 0, .6)
REDB = mat('redb', (178, 40, 44), .1, .35); BLUEB = mat('blueb', (46, 96, 160), .1, .35); GREENB = mat('greenb', (58, 128, 92), .1, .35); YEL = mat('yel', (232, 180, 60), .1, .35)
OUT = []
def circ(c, r, t, m, n=48): return tube([(c[0]+r*math.cos(2*PI*i/n), c[1]+r*math.sin(2*PI*i/n), c[2]) for i in range(n)], [t]*n, m, 8, closed=True)
# desk: sitter behind (-z), panel to +z
o = [box((0,.94,0),(1.75,.07,.86),OAK,.025), box((0,.9,0),(1.7,.03,.8),STEEL,.008), box((0,.6,.33),(1.55,.56,.035),GREY,.012)]
for s in (-1,1):
    for z in (-.34,.34): o.append(box((s*.8,.45,z),(.055,.9,.055),STEEL,.012))
    o.append(box((s*.8,.05,0),(.06,.05,.8),STEEL,.012))
for y in (.42,.6,.78): o += [box((.52,y,-.36),(.42,.16,.04),WHITE,.015), box((.52,y+.03,-.385),(.16,.02,.02),STEEL,.006)]
o.append(box((.52,.6,-.08),(.44,.56,.54),WHITE,.02)); OUT.append(join(o,'desk'))
# monitor + keyboard + mouse on desk top (y=.975), screen looks to -z
o = [lathe([(.01,.975),(.17,.975),(.16,.995),(.03,1.0),(.028,1.16),(.01,1.16)],BLACK), box((0,1.36,.02),(.86,.52,.045),BLACK,.02), box((0,1.36,.05),(.5,.3,.05),BLACK,.03), circ((0,1.36,.078),.05,.008,STEEL),
     box((0,.985,-.27),(.56,.022,.19),WHITE,.008), ell((.4,.99,-.27),(.04,.022,.065),WHITE)]
for i in range(12):
    for j in range(4): o.append(box((-.242+i*.044,1.002,-.335+j*.043),(.036,.014,.034),GREY,.005))
OUT.append(join(o,'pc'))
# office chair (faces +z)
o = [box((0,.6,0),(.62,.11,.6),FAB,.05), box((0,1.16,-.32),(.58,.78,.09),FAB,.045), box((0,.78,-.33),(.09,.4,.04),BLACK,.01), lathe([(.01,.2),(.05,.2),(.045,.56),(.01,.56)],STEEL,n=24)]
for k in range(5):
    a = 2*PI*k/5; o += [curve([(0,.2,0),(.2*math.sin(a),.2,.2*math.cos(a)),(.36*math.sin(a),.1,.36*math.cos(a))],.035,.025,BLACK,8), ell((.36*math.sin(a),.05,.36*math.cos(a)),(.05,.05,.05),BLACK,sub=2)]
for s in (-1,1): o += [curve([(s*.3,.58,.0),(s*.4,.6,0),(s*.38,.86,0)],.022,.022,BLACK,10), box((s*.38,.88,.02),(.07,.045,.36),BLACK,.02)]
OUT.append(join(o,'chair'))
# legs up on the desk (sitter at z=-.62, soles to camera)
o = []
for s in (-1,1):
    x = s*.13; o += [curve([(x,.84,-.62),(x,1.12,-.42),(x,1.1,-.1),(x*1.15,1.05,.16)],.085,.062,TROU,18,14), ell((x*1.15,1.05,.19),(.052,.055,.05),WHITE,sub=3)]
    o += [ell((x*1.2,1.06,.27),(.075,.085,.085),SHOE), ell((x*1.35,1.2,.29),(.078,.16,.07),SHOE), ell((x*1.36,1.17,.335),(.074,.185,.035),SOLE), box((x*1.22,1.035,.365),(.105,.07,.03),BLACK,.015)]
OUT.append(join(o,'legs'))
# wall clock (centre origin, faces +z)
o = [ell((0,0,0),(.5,.5,.05),WHITE,sub=5), circ((0,0,.02),.5,.045,STEEL,72), circ((0,0,.05),.44,.006,GREY,72)]
for k in range(60):
    a = 2*PI*k/60; big = k%5==0; L = .075 if big else .03; r = .425-L/2
    o.append(tube([(math.sin(a)*(r-L/2),math.cos(a)*(r-L/2),.04 if big else .035),(math.sin(a)*(r+L/2),math.cos(a)*(r+L/2),.035 if big else .03)],[.011 if big else .005]*2,BLACK,6))
OUT.append(join(o,'clock'))
OUT.append(join([tube([(0,-.05,.065),(0,.23,.065)],[.018,.013],BLACK,8), ell((0,0,.065),(.03,.03,.02),BLACK,sub=2)],'hhand'))
OUT.append(join([tube([(0,-.07,.08),(0,.36,.08)],[.012,.008],BLACK,8)],'mhand'))
OUT.append(join([tube([(0,-.1,.092),(0,.38,.092)],[.006,.004],REDB,6), ell((0,0,.092),(.02,.02,.014),REDB,sub=2)],'shand'))
# door leaf, hinge at x=0, opens around y
o = [box((.6,1.28,0),(1.18,2.52,.07),OAK,.02), box((.6,1.95,.04),(.84,.7,.02),WHITE,.01), box((.6,.75,.04),(.84,1.0,.015),OAK,.02)]
for s in (-1,1): o += [ell((1.05,1.2,s*.06),(.04,.04,.03),STEEL,sub=3), curve([(1.05,1.2,s*.07),(1.05,1.2,s*.11),(.9,1.2,s*.11)],.016,.014,STEEL,10)]
OUT.append(join(o,'door'))
o = [box((-.06,1.32,0),(.12,2.68,.2),STEEL,.02), box((1.26,1.32,0),(.12,2.68,.2),STEEL,.02), box((.6,2.66,0),(1.44,.12,.2),STEEL,.02)]; OUT.append(join(o,'frame'))
# ceiling light, plant, cooler, cabinet with binders
OUT.append(join([box((0,0,0),(1.7,.07,.5),WHITE,.02), box((0,-.035,0),(1.56,.03,.36),LAMP,.01)] + [box((-.6+i*.3,-.055,0),(.012,.03,.38),STEEL,0) for i in range(5)],'lamp'))
o = [lathe([(.01,0),(.2,0),(.27,.42),(.29,.44),(.27,.47),(.23,.44),(.01,.42)],POT)]; random.seed(8)
for k in range(17):
    a = k*2.4; h = .75+random.random()*.75; r = .25+random.random()*.32; X, Z = math.sin(a), math.cos(a)
    o += [curve([(0,.42,0),(X*r*.3,h*.8,Z*r*.3),(X*r,h+.2,Z*r)],.014,.008,LEAF,8,6)]
    o.append(ell((X*(r+.09),h+.24,Z*(r+.09)),(.15,.03,.1),LEAF,rot=__import__('mathutils').Euler((.5*Z,-.6*X,a)),sub=3))
OUT.append(join(o,'plant'))
o = [box((0,.55,0),(.44,1.1,.42),WHITE,.04), box((0,.86,.2),(.3,.26,.06),GREY,.03), lathe([(.01,1.1),(.1,1.1),(.12,1.18),(.19,1.26),(.19,1.62),(.165,1.66),(.19,1.7),(.17,1.78),(.01,1.8)],WATER)]
for s,m in ((-1,REDB),(1,BLUEB)): o.append(box((s*.07,.93,.25),(.05,.06,.07),m,.012))
OUT.append(join(o,'cooler'))
o = [box((0,.72,0),(1.1,1.44,.5),GREY,.025)]
for j in range(4): o += [box((0,.2+j*.35,.255),(1.0,.31,.03),WHITE,.015), box((0,.26+j*.35,.285),(.3,.035,.03),STEEL,.012)]
x = -.48; k = 0
while x < .46:
    w = .07+random.random()*.05; h = .34+random.random()*.08; o += [box((x+w/2,1.44+h/2,0),(w*.94,h,.3),[REDB,BLUEB,GREENB,YEL,BLACK][k%5],.01), box((x+w/2,1.44+h*.6,.152),(w*.6,h*.3,.008),WHITE,.002)]; x += w; k += 1
OUT.append(join(o,'cabinet'))
# photo frame, cardboard box, law book + gavel, mug
OUT.append(join([box((0,.19,0),(.5,.38,.03),GOLD,.014), box((0,.19,.012),(.42,.3,.02),WHITE,.004), box((0,.13,-.08),(.05,.27,.02),BLACK,.005)],'photo'))
o = [box((0,.16,.2),(.66,.32,.02),CARD,.004), box((0,.16,-.2),(.66,.32,.02),CARD,.004), box((-.32,.16,0),(.02,.32,.4),CARD,.004), box((.32,.16,0),(.02,.32,.4),CARD,.004), box((0,.02,0),(.64,.02,.4),CARD,.004),
     box((-.4,.29,0),(.16,.012,.4),CARD,.003,.5), box((.4,.29,0),(.16,.012,.4),CARD,.003,-.5), box((.12,.36,.02),(.3,.4,.04),REDB,.01), box((.17,.33,-.07),(.28,.44,.05),BLUEB,.01), box((0,.16,.212),(.09,.32,.004),YEL,.001),
     lathe([(.01,.2),(.08,.2),(.1,.38),(.01,.36)],POT,(-.17,0,.03),24)]
for k in range(8): a = k*.8; o.append(curve([(-.17,.37,.03),(-.17+.05*math.sin(a),.52,.03+.05*math.cos(a)),(-.17+.16*math.sin(a),.6,.03+.13*math.cos(a))],.022,.004,LEAF,8,6))
OUT.append(join(o,'cbox'))
o = [box((0,.02,0),(1.3,.04,.92),REDB,.015), box((.01,.17,0),(1.22,.27,.86),IVORY,.012), box((0,.32,0),(1.3,.04,.92),REDB,.015), box((-.64,.17,0),(.05,.34,.92),REDB,.02)]
for i in range(9): o.append(box((.02,.06+i*.027,0),(1.225,.004,.865),GREY,0))
for sx in (-1,1):
    for sz in (-1,1): o.append(box((sx*.56,.345,sz*.38),(.14,.012,.12),GOLD,.004))
o += [box((0,.345,.36),(1.0,.008,.012),GOLD,0), box((0,.345,-.36),(1.0,.008,.012),GOLD,0)]; OUT.append(join(o,'lawbook'))
g = [lathe([(.01,-.2),(.13,-.2),(.14,-.15),(.11,-.12),(.11,.12),(.14,.15),(.13,.2),(.01,.2)],WOOD), hring((0,-.13,0),.122,.014,GOLD), hring((0,.13,0),.122,.014,GOLD), tube([(.1,0,0),(.9,0,0)],[.03,.04],WOOD,14), ell((.92,0,0),(.055,.055,.055),GOLD)]; OUT.append(join(g,'gavel'))
o = [lathe([(.01,0),(.075,0),(.08,.02),(.08,.17),(.07,.17),(.068,.03),(.01,.025)],WHITE,n=32), circ((.1,.09,0),.045,.012,WHITE,24), lathe([(.01,.14),(.069,.14)],SHOE,n=32)]; OUT.append(join(o,'mug'))
exec(src.split('# ---------- bake occlusion ----------')[1].replace("('glow', 'paper')", "('glow',)"))
