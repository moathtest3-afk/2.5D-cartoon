# «بعد شهر»: بيت مقصوص من فوق والشمس والگمر يفترون والقنفة تزحف لنص الهول
import os; R0=os.environ['C25D']; os.chdir(R0)
exec(open('athath/blender/athath.py').read().split('\nbake()')[0]); exec(open('x/blender/ins.py').read())
O = {o.name:o for o in OUT}
for o in O.values(): o.hide_render = True
def use(n, p, ry=0, s=1): o = O[n].copy(); S.collection.objects.link(o); o.hide_render = False; mv(o, p, (0,ry,0), s); return o
wall = pmat('wl',(96,150,138),0,.8); wal2 = pmat('w2',(236,222,192),0,.7); fl = pmat('fl',(214,190,150),0,.4); fl2 = pmat('fl2',(188,160,118),0,.4); rg = pmat('rg',(140,28,44),0,.95); rg2 = pmat('rg2',(236,206,150),0,.95); rg3 = pmat('rg3',(30,52,92),0,.95); out_ = pmat('ot',(40,34,60),0,.9); edge = pmat('ed',(250,240,220),0,.6); gl = pmat('gl',(255,200,40),0,.5,2.2); sg = pmat('sg',(255,170,80),0,.5,3)
box((0,-.1,0),(6.4,.2,5.2),edge,.03); [box((-3+i*.6+.3,.005,-2.4+j*.6+.3),(.59,.01,.59),fl if (i+j)%2 else fl2,.003) for i in range(10) for j in range(8)]
box((0,1.3,-2.55),(6.4,2.6,.14),wall,.01); box((0,.5,-2.46),(6.1,1.0,.05),wal2,.01); box((0,2.66,-2.55),(6.6,.14,.26),edge,.02)
# حايط يسار بيه شباك
for a in ((-3.13,.6,0,1.2,5.0),(-3.13,2.4,0,.5,5.0),(-3.13,1.55,-1.95,.9,1.2),(-3.13,1.55,1.75,.9,1.6)): box(a[:3],(.14,a[3],a[4]),wall,.005)
for z in (-1.34,-.2,.94): box((-3.13,1.65,z),(.1,1.0,.07),edge,.01)
box((-3.13,2.66,0),(.26,.14,5.2),edge,.02); box((-3.05,1.15,-.2),(.3,.07,2.5),edge,.01)
box((.2,.02,.1),(3.7,.02,2.5),rg,.004,0); [box((.2,.03,.1),(3.7-k*.3,.02+k*.002,2.5-k*.3),m,.004) for k,m in ((1,rg2),(1.5,rg3),(3,rg2),(3.4,rg))]; lathe([(.001,.035),(.62,.035),(.62,.045),(.001,.045)],rg3,(.2,.02,.1),10); lathe([(.001,.05),(.42,.05),(.42,.06),(.001,.06)],rg2,(.2,.02,.1),10)
sofa = use('sofa',(1.4,0,-2.3)); tab = use('ctable',(1.4,0,-.5)); use('plant',(-2.6,0,-2.0)); use('soba',(2.55,0,1.5),-.6,1.0); lm = use('lampf',(2.7,0,-2.0)); use('clock',(-.3,2.0,-2.47),0,.9); use('tv',(2.5,0,.3),-1.57,.9) if False else None
fr = box((1.4,1.95,-2.46),(1.0,.62,.05),GOLD,.01); box((1.4,1.95,-2.43),(.88,.5,.02),wal2,.004)
tx = bpy.data.curves.new('tx','FONT'); tx.body='@muathtest'; tx.size=.16; tx.align_x='CENTER'; tx.align_y='CENTER'; to = bpy.data.objects.new('tx',tx); S.collection.objects.link(to); to.location=V(1.4,1.95,-2.415); to.rotation_euler=(math.pi/2,0,0); tx.materials.append(rg)
for a,b,x,z in ((2.3,.05,0,-.52),(2.3,.05,0,.52),(.05,1.09,-1.13,0),(.05,1.09,1.13,0)): box((1.4+x,.05,-1.82+z),(a,.02,b),gl,.004)
box((0,-.8,0),(60,.1,60),out_,0)
hand = use('chands',(-.3,2.0,-2.42),0,.9)
cam = setup(540,960,12,(.16,.2,.36),1.0); sun = sunl((1,-1,0),(1,.86,.66),4.5,.04); area((1.5,5.5,4),(0,.6,0),3,(1,.86,.7),260); area((-3,4,5),(0,.6,0),3,(.5,.66,1),110); pt = area((2.55,.75,1.5),(1.2,.4,0),.3,(1,.5,.2),18)
W = bpy.context.scene.world.node_tree.nodes['Background']
def ez(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def fn(t, u):
    look(cam, (2.6-1.0*u, 7.4-.5*u, 9.4-.8*u), (.35,.3,-.1), 40); k = ez((t-44.2)/1.9); st = (int(k*8)+ez((k*8%1)*1.6))/8
    mv(sofa,(1.4-1.45*st,0,-2.3+1.75*st)); mv(tab,(1.4-1.1*st,0,-.5+1.5*st)); ph = u*3.0*2*math.pi; day = .5+.5*math.cos(ph); a = (u*3.0%1)*2-1 if day>0 else 0; q = math.sin(ph)
    sun.rotation_euler = V(1.0,-.75-.35*day,.75*q).to_track_quat('-Z','Y').to_euler(); sun.data.energy = 1.2+4.6*day; sun.data.color = (.55+.45*day,.7+.17*day,1-.36*day); W.inputs[1].default_value = .5+.9*day; hand.rotation_euler = Euler((0,u*30,0))
shoot(1056, 1119, fn, 'athath/frames', 2)
