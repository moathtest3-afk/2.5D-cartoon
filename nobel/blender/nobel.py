# الجرة ونوبل: رفوف وقناني، جرة زجاج، ميدالية، طاولة مختبر، جرارات، شباك، بيوت كوبنهاگن، مكبس، مجهر -> x/web/models/nobel.glb
import os; exec(open(os.path.join(os.environ.get('C25D') or os.path.abspath('.'), 'x', 'blender', 'kit.py')).read())
R = random.Random(5); JG = mat('jgls', (206, 232, 240), .1, .05); PAPR = mat('paprr', (244, 236, 214), 0, .8); LBL = mat('lbl', (250, 244, 226), 0, .7); INKM = mat('inkm', (60, 52, 60), 0, .7); CORK = mat('cork', (186, 138, 88), 0, .8); STONE = mat('stone', (150, 142, 146), 0, .85); STONE2 = mat('stone2', (108, 100, 110), 0, .9); GOLDS = mat('gold', (255, 194, 66), 1, .2); ROOF = mat('roof', (176, 74, 48), 0, .75); ROOF2 = mat('roof2', (70, 74, 96), 0, .75); COP = mat('copper', (92, 168, 146), .2, .5); SNOW = mat('white2', (246, 244, 240), 0, .6); TEAL = mat('teal', (44, 104, 108), 0, .55); GRNT = mat('labt', (40, 46, 58), .1, .3)
LQ = [mat(f'liq{i}', c, 0, .15) for i, c in enumerate([(66, 150, 214), (96, 184, 110), (206, 70, 96), (150, 96, 200), (240, 204, 80), (90, 200, 200), (120, 72, 48)])]; ORL = mat('orl', (255, 128, 26), 0, .12)
def label(y, r, h, c=(0,0,0)):   # لصاقة مقوّسة لقدّام
    me = bpy.data.meshes.new('lb'); n = 12; vs = [tuple(V(c[0]+r*math.sin(a), y+j*h, c[2]+r*math.cos(a))) for j in (0,1) for a in [-.62+1.24*i/n for i in range(n+1)]]; me.from_pydata(vs, [], [(i,i+1,n+2+i,n+1+i) for i in range(n)]); me.materials.append(LBL); o = bpy.data.objects.new('lb', me); S.collection.objects.link(o); return o
def bottle(kind, lq):
    if kind == 0: p = [(.001,0),(.13,0),(.145,.02),(.145,.3),(.12,.36),(.05,.4),(.045,.47),(.06,.48),(.001,.48)]; fl=.24
    elif kind == 1: p = [(.001,0),(.17,0),(.18,.02),(.05,.32),(.045,.42),(.06,.43),(.001,.43)]; fl=.15
    elif kind == 2: p = [(.001,.0),(.06,0),(.13,.04),(.17,.13),(.15,.22),(.08,.28),(.045,.31),(.045,.44),(.06,.45),(.001,.45)]; fl=.17
    elif kind == 3: p = [(.001,0),(.11,0),(.12,.02),(.12,.2),(.1,.24),(.09,.25),(.09,.29),(.001,.29)]; fl=.17
    else: p = [(.001,0),(.09,0),(.06,.02),(.06,.5),(.07,.51),(.001,.51)]; fl=.34
    # القسم السفلي لون السائل والفوگ زجاج
    lo = [q for q in p if q[1] <= fl]; hi = [q for q in p if q[1] > fl]; i = len(lo); k = (fl-p[i-1][1])/(p[i][1]-p[i-1][1]); r = p[i-1][0]+(p[i][0]-p[i-1][0])*k
    o = [lathe(lo+[(r,fl)], LQ[lq], n=32), lathe([(r,fl)]+hi, GLS2, n=32)]
    if kind in (0,3): o.append(lathe([(.001,p[-1][1]-.02),(.05,p[-1][1]-.02),(.06,p[-1][1]+.05),(.03,p[-1][1]+.08),(.001,p[-1][1]+.085)], CORK if kind == 3 else GLS2, n=20)); o.append(label(.1, (.147 if kind == 0 else .122), .1)); o.append(box((0,.16,(.149 if kind == 0 else .124)),(.09,.012,.004),INKM,.001)); o.append(box((0,.13,(.149 if kind == 0 else .124)),(.06,.01,.004),INKM,.001))
    return o
GLS2 = mat('gls2', (196, 222, 232), .15, .08)
for i, (k, l) in enumerate([(0,0),(1,1),(2,2),(3,3),(0,4),(4,5),(3,6),(2,0),(0,1),(1,3)]): OUT.append(join(bottle(k,l),f'bott{i}'))
# الجرة: قزاز (شفاف بالمحرك) + سائل + غطا
OUT.append(join([lathe([(.30,0),(.33,.03),(.34,.12),(.34,.62),(.31,.72),(.2,.8),(.19,.86),(.22,.88),(.21,.9),(.17,.88),(.17,.8),(.29,.7),(.315,.6),(.315,.1),(.28,.05),(.001,.05)],JG,n=64)],'jarg'))
OUT.append(join([lathe([(.001,.055),(.27,.055),(.31,.1),(.31,.5),(.001,.5)],ORL,n=64)],'jarl'))
OUT.append(join([lathe([(.001,.84),(.165,.84),(.19,.9),(.21,.92),(.2,.95),(.06,.97),(.05,1.0),(.085,1.05),(.06,1.1),(.001,1.11)],GLS2,n=40)],'jarc'))
OUT.append(join([label(.24,.345,.2), box((0,.36,.345),(.2,.018,.006),INKM,.001), box((0,.31,.346),(.14,.015,.006),INKM,.001)],'jarb'))
# ميدالية: إكليل غار ونجمة وكتابة محفورة (تصميم عام)
o = [zl([(.001,-.05),(.9,-.05),(.98,-.04),(1.0,0),(.98,.06),(.92,.065),(.89,.04),(.001,.04)],GOLDS,72)]
for s in (-1,1):
    for i in range(9): a = -1.25+i*.27; o.append(rot(ell((s*.66*math.cos(a),.66*math.sin(a),.045),(.055,.026,.12),GOLDS),(0,s*(a+.5)*-1*-1,0),(s*.66*math.cos(a),.66*math.sin(a),.045)))
st = [(.34*(1 if i%2==0 else .42)*math.sin(i*PI/5), .34*(1 if i%2==0 else .42)*math.cos(i*PI/5)+.05) for i in range(10)]
me = bpy.data.meshes.new('st'); me.from_pydata([tuple(V(x,y,.045)) for x,y in st]+[tuple(V(0,.05,.13))],[],[(i,(i+1)%10,10) for i in range(10)]); me.materials.append(GOLDS); q = bpy.data.objects.new('st',me); S.collection.objects.link(q); o.append(q)
OUT.append(join(o,'medal'))
o = [zl([(.001,-.05),(.9,-.05),(.98,-.04),(1.0,0),(.98,.06),(.92,.065),(.89,.04),(.001,.04)],GOLDS,72), hring((0,0,0),.78,.018,GOLDS,60)]; rot(o[1],(PI/2,0,0)); mapv(o[1], lambda c: c+V(0,0,.05)); OUT.append(join(o,'medalb'))
# رفوف المختبر
o = [box((s*1.55,1.4,0),(.1,2.8,.42),WALN,.02) for s in (-1,1)]+[box((0,y,0),(3.1,.07,.44),OAK2,.015) for y in (.95,1.62,2.29)]+[box((0,2.8,0),(3.36,.14,.52),WALN,.03), box((0,1.4,-.2),(3.1,2.8,.04),OAK2,.005), box((0,.46,.0),(3.1,.92,.42),WALN,.02)]
OUT.append(join(o,'shelf'))
OUT.append(join([box((0,0,.0),(.7,.36,.4),OAK2,.02), box((0,0,.21),(.72,.38,.03),OAK,.02), lathe([(.001,0),(.02,0),(.035,.04),(.001,.06)],BRS,n=16)],'drawf')); rot(OUT[-1],(0,0,0))
o = [box((0,.96,0),(2.5,.09,.86),GRNT,.02), box((0,.5,0),(2.3,.86,.72),TEAL,.02)]+[box((x,.66,.37),(.66,.34,.03),TEAL,.02) for x in (-.74,0,.74)]+[box((x,.27,.37),(.66,.36,.03),TEAL,.02) for x in (-.74,0,.74)]+[ell((x,y,.4),(.03,.03,.03),BRS) for x in (-.74,0,.74) for y in (.66,.3)]
OUT.append(join(o,'ltable'))
# مجهر، حامل تقطير، موقد
OUT.append(join([box((0,.03,0),(.24,.06,.3),BLK,.02), curve([(0,.05,-.1),(0,.3,-.16),(0,.44,-.04)],.03,.03,BRS,16,12), rot(cyl((0,.22,0),.045,.34,BRS,24),(.25,0,0),(0,.36,0)), cyl((0,.16,.03),.1,.02,BLK,24), ell((.05,.26,-.14),(.04,.04,.04),BRS)],'micro'))
OUT.append(join([box((0,.015,0),(.34,.03,.24),IRON,.01), bar((-.12,0,0),(-.12,.95,0),.012,STEEL,10), bar((-.12,.72,0),(.1,.72,0),.01,STEEL,8), lathe([(.05,.2),(.1,.28),(.11,.36),(.05,.46),(.03,.5),(.03,.7),(.001,.7)],GLS2,(.1,0,0),24), lathe([(.001,.2),(.05,.2),(.1,.28),(.108,.33),(.001,.33)],LQ[1],(.1,0,0),24), cyl((.1,.02,0),.035,.13,BRS,16)],'stand'))
OUT.append(join([ell((0,0,0),(.09,.06,.025),STEEL), bar((.05,.0,0),(.5,.16,0),.012,STEEL,10)],'spoon'))
# شباك مقوّس، باب
def arch(w, h, n=14): return [(-w,0,0),(-w,h-w,0)]+[(-w*math.cos(PI*i/n),h-w+w*math.sin(PI*i/n),0) for i in range(1,n)]+[(w,h-w,0),(w,0,0)]
o = [curve(arch(.8,2.1),.07,.07,SNOW,40,8), box((0,-.03,.05),(1.9,.12,.3),STONE,.02), bar((0,0,0),(0,2.1,0),.03,SNOW,8)]+[bar((-.8,y,0),(.8,y,0),.025,SNOW,8) for y in (.65,1.3)]
OUT.append(join(o,'nwin'))
OUT.append(join([box((0,1.15,0),(1.1,2.3,.09),TEAL,.02)]+[box((x,y,.05),(.4,h,.03),TEAL,.015) for x in (-.25,.25) for y,h in ((.5,.7),(1.55,1.1))]+[ell((.44,1.08,.09),(.045,.045,.045),BRS)],'ndoor'))
OUT.append(join([box((s*.65,1.2,0),(.16,2.5,.2),WALN,.02) for s in (-1,1)]+[box((0,2.44,0),(1.46,.18,.22),WALN,.03)],'ndf'))
# بيوت الميناء
HC = [(222,96,66),(240,178,62),(86,142,190),(236,218,190),(120,164,120),(196,78,98)]
for i, c in enumerate(HC):
    M = mat(f'hs{i}', c, 0, .8); w = 2.0+.3*(i%3); h = 4.2+.8*((i*2)%3); o = [box((0,h/2,0),(w,h,2),M,.02)]
    rf = bpy.data.meshes.new('rf'); H2 = 1.5+.3*(i%2); a = w/2+.12; rf.from_pydata([tuple(V(*q)) for q in [(-a,h,1.08),(a,h,1.08),(0,h+H2,1.08),(-a,h,-1),(a,h,-1),(0,h+H2,-1)]],[],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)]); rf.materials.append(ROOF if i%2 else ROOF2); q = bpy.data.objects.new('rf',rf); S.collection.objects.link(q); o.append(q)
    n = 3; nf = int(h/1.25)
    for f in range(nf):
        for k in range(n):
            x = (k-1)*w*.29; y = .95+f*1.2
            if f == 0 and k == 1: o.append(box((x,.65,1.0),(.46,1.3,.06),WALN,.02)); continue
            o += [box((x,y,1.0),(.42,.66,.05),SNOW,.01), box((x,y,1.02),(.33,.56,.05),LAMP if (i+f*2+k)%3 else BLK,.005), box((x,y,1.045),(.03,.56,.02),SNOW,.002), box((x,y+.06,1.045),(.33,.03,.02),SNOW,.002)]
    o += [box((0,h+.45,1.09),(.34,.44,.05),SNOW,.01), box((0,h+.45,1.11),(.26,.36,.04),LAMP,.005)]; OUT.append(join(o,f'hous{i}'))
OUT.append(join([box((0,3,0),(1.6,6,1.6),STONE2,.03), lathe([(.001,6),(1.1,6),(.9,6.4),(.8,6.9),(.5,7.6),(.36,8.4),(.15,9.6),(.04,11),(.001,11.2)],COP,n=8), box((0,4.6,.8),(.5,1.1,.06),LAMP,.01)],'spire'))
# مكبس السكّ وقاعدة العرض
OUT.append(join([box((0,.2,0),(1.7,.4,1.0),IRON,.04), box((0,.46,0),(1.0,.14,.8),STEEL,.03)]+[cyl((s*.7,.3,0),.09,2.0,STEEL,28) for s in (-1,1)]+[box((0,2.4,0),(1.9,.36,.7),IRON,.05), cyl((0,2.55,0),.34,.14,BRS,40), box((0,2.4,.36),(.7,.16,.03),BRS,.02)],'mint'))
OUT.append(join([cyl((0,.0,0),.44,.22,STEEL,40), cyl((0,.2,0),.12,1.2,CHR,28), box((0,.3,0),(1.24,.14,.4),IRON,.03)],'mram'))
OUT.append(join([lathe([(.001,0),(.5,0),(.5,.08),(.4,.14),(.34,.2),(.32,.8),(.4,.88),(.46,.94),(.46,1.0),(.001,1.0)],STONE,n=48), hring((0,.9,0),.44,.014,BRS,48)],'pedes'))
OUT.append(join([ell((0,.05,0),(.5,.42,.13),GOLDS,sub=3)]+[rockb((R.uniform(-.42,.42),.1+R.uniform(0,.05),R.uniform(-.34,.34)),(.05,.05,.04),GOLDS,i,.5,1) for i in range(50)],'gdust'))
bake()
