# القفاز بحافة الفضاء: سلة البالون، بالون، مظلة، قفاز، خوذة، كرسي، شاشة، طيارة، جبال صحراء، شاحنة رافعة، غيوم -> x/web/models/quffaz.glb
import os; exec(open(os.path.join(os.environ.get('C25D') or os.path.abspath('.'), 'x', 'blender', 'kit.py')).read())
R = random.Random(9); OLV = mat('olv', (112, 126, 78), 0, .75); OLV2 = mat('olv2', (82, 94, 58), 0, .8); WSU = mat('wsu', (232, 234, 238), .1, .4); RSU = mat('rsu', (206, 62, 48), .1, .45); SIL = mat('silv', (206, 212, 222), .85, .32); BAL = mat('balo', (226, 232, 240), .05, .38); CHO = mat('chuo', (255, 134, 42), 0, .75); CHW = mat('chuw', (250, 246, 238), 0, .75); SKN = mat('skn', (252, 248, 244), 0, .6); SAN = mat('sand', (222, 168, 108), 0, .95); SAN2 = mat('sand2', (186, 118, 80), 0, .95); GLA = mat('glav', (120, 196, 230), .1, .06); DSK = mat('dsk', (96, 108, 128), .3, .45); GRN = mat('grn', (72, 150, 110), 0, .6); YEL = mat('yel', (246, 196, 60), .1, .45); CLD = mat('cld', (250, 248, 252), 0, .95)
# سلة مفتوحة (الباب لقدّام z): أرضية، حلقات، أعمدة، قماش فضي، خزانات، درجة
o = [cyl((0,0,0),1.05,.14,SIL,48,.03), cyl((0,.14,0),.98,.03,BLK,48,.005)]+[hring((0,y,0),1.02,.035,WSU,56) for y in (2.55,)]+[tube([(1.02*math.sin(a),y,1.02*math.cos(a)) for a in [.62+(2*PI-1.24)*i/40 for i in range(41)]],[.03]*41,WSU,8) for y in (.95,1.75)]
o += [bar((1.02*math.sin(a),.05,1.02*math.cos(a)),(1.02*math.sin(a),2.55,1.02*math.cos(a)),.04,WSU,10) for a in (.62,1.5,2.5,-2.5,-1.5,-.62)]
def wall(a0,a1,y0,y1,m):
    me = bpy.data.meshes.new('wl'); n = 30; r = 1.0; vs = []; 
    for j in range(7): vs += [tuple(V((r+.018*math.sin(i*1.6+j*2.1))*math.sin(a0+(a1-a0)*i/n), y0+(y1-y0)*j/6, (r+.018*math.sin(i*1.6+j*2.1))*math.cos(a0+(a1-a0)*i/n))) for i in range(n+1)]
    me.from_pydata(vs,[],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(6) for i in range(n)]); me.materials.append(m); q = bpy.data.objects.new('wl',me); S.collection.objects.link(q); return q
o += [wall(.62,2*PI-.62,.12,1.72,SIL)]
o += [cyl((s*.62,.17,-.45),.13,.75,OLV,24,.05) for s in (-1,1)]+[cyl((s*.62,.92,-.45),.05,.1,BRS,14) for s in (-1,1)]+[box((0,.42,-.62),(.62,.5,.34),DSK,.04), box((0,.7,-.5),(.5,.1,.12),BLK,.02)]+[ell((x,.46,-.44),(.05,.05,.02),c) for x,c in ((-.18,REDP),(0,LAMP),(.18,GRN))]
o += [box((0,-.1,1.02),(.95,.07,.36),WSU,.02), box((0,-.06,1.02),(.9,.02,.3),YEL,.005)]
OUT.append(join(o,'gond'))
OUT.append(join([bar((1.02*math.sin(a),2.55,1.02*math.cos(a)),(.1*math.sin(a),6.2,.1*math.cos(a)),.014,WSU,6) for a in (.62,1.5,2.5,-2.5,-1.5,-.62)]+[hring((0,6.2,0),.12,.04,SIL,20), bar((0,6.2,0),(0,9,0),.03,WSU,8)],'ropes'))
# البالون: نقطة مقلوبة طويلة بخطوط
pr = [(.02,0),(.25,.5),(.7,1.5),(1.35,2.7),(2.0,3.9),(2.45,5.1),(2.6,6.2),(2.45,7.2),(1.95,8.0),(1.2,8.55),(.5,8.78),(.001,8.82)]
f = []; 
for i in range(len(pr)-1):
    for k in range(4): a,b = pr[i],pr[i+1]; t = k/4; f.append((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t))
f.append(pr[-1]); OUT.append(join([lathe(f,BAL,n=96,ribs=14,depth=.035)],'balon'))
# المظلة: قبة مضلّعة برتقالي/أبيض وحبال
o = []
for k in range(14):
    a0,a1 = 2*PI*k/14, 2*PI*(k+1)/14; me = bpy.data.meshes.new('g'); vs = []; m = 9
    for j in range(m+1):
        p = PI*.46*j/m; r = 2.0*math.sin(p)/math.sin(PI*.46); y = 1.25*(math.cos(p)-math.cos(PI*.46)); 
        for q in range(5): a = a0+(a1-a0)*q/4; b = 1+.05*math.sin(PI*q/4)*(j/m); vs.append(tuple(V(r*b*math.sin(a), y+.06*math.sin(PI*q/4)*(j/m), r*b*math.cos(a))))
    me.from_pydata(vs,[],[(j*5+q,j*5+q+1,(j+1)*5+q+1,(j+1)*5+q) for j in range(m) for q in range(4)]); me.materials.append(CHO if k%2 else CHW); q = bpy.data.objects.new('g',me); S.collection.objects.link(q); o.append(q)
o += [bar((2.0*math.sin(2*PI*k/14),0,2.0*math.cos(2*PI*k/14)),(.12*math.sin(2*PI*k/14),-2.5,.05),.009,WSU,5) for k in range(14)]
OUT.append(join(o,'chute'))
OUT.append(join([lathe([(.001,.5),(.3,.42),(.5,.15),(.52,0)],CHO,n=20,ribs=6,depth=.12)]+[bar((.5*math.sin(a),0,.5*math.cos(a)),(0,-1.1,0),.008,WSU,5) for a in [i*PI/3 for i in range(6)]],'drogue'))
# قفاز كبير (الكف لقدّام، المعصم تحت)
def glove(fat, name):
    o = [ell((0,.62,0),(.36*fat,.40*fat,.19*fat),OLV,sub=4), lathe([(.24,0),(.26,.03),(.26,.2),(.24,.26),(.2,.26)],SIL,n=40), lathe([(.21,.22),(.24,.34),(.27,.45)],OLV2,n=36), hring((0,.1,0),.262,.02,REDP,40), box((0,.13,.26),(.12,.09,.04),BRS,.01)]
    for i,(x,h,a) in enumerate([(-.26,.40,.20),(-.09,.50,.06),(.09,.47,-.06),(.25,.37,-.2)]):
        x*=.8+.2*fat; b = (x,.92,0); e = (x-math.sin(a)*h*1.1,.92+math.cos(a)*h,.05); r = .088*fat; o.append(tube([(b[0]+(e[0]-b[0])*t/8,b[1]-.12+(e[1]-b[1]+.12)*t/8,.06*math.sin(PI*t/8)) for t in range(9)],[r*1.05,r*1.1,r*1.08,r,r*1.03,r,r*.95,r*.8,r*.35],OLV,18)); o.append(ell((e[0],e[1]-.02,.05),(r*.78,r*.72,r*.78),OLV2,sub=2))
    o.append(tube([(.3*fat+.26*t/6,.5+.33*(t/6),.06) for t in range(7)],[.11*fat,.115*fat,.11*fat,.1*fat,.1*fat,.085*fat,.04*fat],OLV,18)); OUT.append(join(o,name))
glove(1.0,'glov'); glove(1.55,'glovb')
OUT.append(join([tube([(0,0,0),(.03,.12,.02),(-.02,.2,.01),(.04,.34,.02),(.0,.48,0)],[.006,.02,.012,.018,.004],BLK,6)],'crack'))
# خوذة، كرسي، شاشة، مكتب تحكم
OUT.append(join([ell((0,.5,0),(.52,.54,.52),WSU,sub=5), ell((0,.52,.2),(.4,.34,.36),GLA,sub=5), lathe([(.36,-.02),(.42,0),(.42,.08),(.36,.1)],SIL,n=48)]+[ell((s*.52,.5,.02),(.07,.13,.13),REDP) for s in (-1,1)],'helm'))
OUT.append(join([box((0,.42,.0),(4.6,.84,.8),DSK,.03), rot(box((0,1.0,.05),(4.5,.08,.7),STEEL,.02),(.22,0,0),(0,1.0,.05)), box((0,.4,.41),(4.4,.5,.02),BLK,.005)]+[rot(box((x,1.05,.12),(.16,.05,.1),c,.02),(.22,0,0),(0,1.0,.05)) for i,x in enumerate([-2+.28*k for k in range(15)]) for c in [(REDP,YEL,GRN,LAMP)[i%4]]],'cdesk'))
OUT.append(join([box((0,0,0),(1,.66,.08),BLK,.03), box((0,-.42,0),(.1,.24,.06),IRON,.01)],'monr'))
OUT.append(join([box((0,.5,0),(.56,.1,.5),BLK,.04), box((0,.95,-.24),(.54,.8,.1),BLK,.05), cyl((0,.08,0),.05,.42,STEEL,16), lathe([(.001,0),(.3,0),(.28,.06),(.001,.08)],STEEL,n=5)],'ochair'))
# صحراء: كثبان وجبال وطيارة قديمة وشاحنة إسعاف وبرج
def hillm(w,h,seed,m):
    o = ell((0,0,0),(w,h,w*.5),m,sub=4)
    for v in o.data.vertices: q=v.co; v.co = q*(1+.25*noise.noise(q*.45+Vector((seed,0,0)))+.08*round(noise.noise(q*1.2+Vector((seed,3,0)))*3))
    return o
for i in range(3): OUT.append(join([hillm(3.4,1.9+.5*i,i*4.1,SAN2 if i%2 else SAN)],f'mesa{i}'))
o = [xl([(.001,-2.6),(.16,-2.5),(.3,-1.6),(.36,0),(.33,1.2),(.2,2.0),(.05,2.5),(.001,2.55)],SIL,36,(0,1.1,0)), box((-.1,1.05,0),(.9,.07,4.6),SIL,.02), box((-2.2,1.2,0),(.45,.05,1.5),SIL,.02), box((-2.25,1.6,0),(.5,.75,.05),RSU,.02), ell((1.1,1.42,0),(.5,.2,.2),GLA,sub=4)]+[xl([(.001,-.35),(.2,-.33),(.22,.2),(.12,.4),(.001,.4)],WSU,24,(.1,.92,z)) for z in (-1.3,1.3)]+[bar((x,.95,z),(x,.2,z),.03,STEEL,8) for x,z in ((1.4,0),(-.3,-.7),(-.3,.7))]+[lathe([(.001,-.05),(.17,-.05),(.19,0),(.17,.05),(.001,.05)],BLK,n=24) for _ in range(0)]
OUT.append(join(o,'plane'))
o = [box((0,.75,0),(3.0,.18,1.3),OLV2,.03), box((1.15,1.2,0),(.9,1.0,1.25),OLV,.08), box((1.45,1.38,0),(.36,.42,1.1),GLA,.04), box((-.5,1.0,0),(2.1,.36,1.3),OLV,.03)]+[bar((-1.4,1.1,0),(-.6,3.6,0),.05,YEL,8), bar((.3,1.1,0),(-.6,3.6,0),.05,YEL,8)]+[rot(cyl((x,.36,z),.36,.24,BLK,28,.05),(PI/2,0,0),(x,.36,z)) for x in (-1,.95) for z in (-.6,.6)]+[rot(cyl((x,.36,z*1.05),.18,.26,STEEL,20,.02),(PI/2,0,0),(x,.36,z*1.05)) for x in (-1,.95) for z in (-.6,.6)]
OUT.append(join(o,'truck'))
for i in range(4): OUT.append(join([ell((R.uniform(-1.1,1.1)*(1-j*.05),R.uniform(-.12,.32),R.uniform(-.4,.4)),(R.uniform(.45,.8),R.uniform(.3,.5),R.uniform(.4,.6)),CLD,sub=3) for j in range(9)],f'cloud{i}'))
OUT.append(join([box((0,0,0),(1.5,.36,.05),BLK,.02), box((0,0,.02),(1.42,.3,.03),YEL,.01)],'plate'))
bake()
