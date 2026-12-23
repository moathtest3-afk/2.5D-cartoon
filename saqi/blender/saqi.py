# السجين اللي يسگي الحايط: زنزانة حجر، شگ وأوتاد، فتحة، سرير خشب، باب بقضبان، مشعل، سندانة، سندان ورد، كوب، ممر، باب خشب، قلعة، صخرة مقطوعة -> x/web/models/saqi.glb
import os; exec(open(os.path.join(os.environ.get('C25D') or os.path.abspath('.'), 'x', 'blender', 'kit.py')).read())
R = random.Random(21); ST = [mat(f'st{i}', c, 0, .9) for i, c in enumerate([(134,124,128),(118,110,118),(146,134,132),(104,98,110),(126,120,112)])]; MOR = mat('mortar', (62, 56, 66), 0, .95); PLNK = mat('plnk', (150, 98, 58), 0, .75); PLNK2 = mat('plnk2', (120, 76, 46), 0, .8); STRAW = mat('straw', (218, 178, 92), 0, .95); CLAY = mat('clay', (190, 92, 58), 0, .8); SOIL = mat('soil', (66, 44, 34), 0, .95); LEAF = mat('leaf', (84, 150, 72), 0, .7); PET = mat('pet', (232, 70, 96), 0, .6); TIN = mat('tin', (170, 178, 190), .85, .35); WTR = mat('wtr', (86, 160, 210), 0, .08); FLM = mat('glow', (255, 170, 60), 0, .8, 1.0); MOSS = mat('moss', (82, 112, 70), 0, .95); GRS = mat('grs', (72, 104, 78), 0, .95)
def stones(w, h, seed, hole=None, name='x', dep=.34, sx=.62, sy=.36, z0=0):
    rr = random.Random(seed); hx,hy,ha,hb = hole or (0,0,0,0); o = [box((0,h/2,-.12+z0),(w,h,.16),MOR,.005)] if not hole else [box(((-w/2+hx-ha)/2,h/2,-.12+z0),(hx-ha+w/2,h,.16),MOR,.005), box(((w/2+hx+ha)/2,h/2,-.12+z0),(w/2-hx-ha,h,.16),MOR,.005), box((hx,(hy-hb)/2,-.12+z0),(2*ha,hy-hb,.16),MOR,.005), box((hx,(h+hy+hb)/2,-.12+z0),(2*ha,h-hy-hb,.16),MOR,.005)]; ny = int(h/sy)
    for j in range(ny):
        x = -w/2 + (rr.random()*.3 if j%2 else 0); y = (j+.5)*sy
        while x < w/2-.05:
            L = min(sx*rr.uniform(.7,1.35), w/2-x); cx = x+L/2; x += L
            if hole and abs(cx-hole[0]) < hole[2]+L/2-.05 and abs(y-hole[1]) < hole[3]+sy/2-.04: continue
            b = rockb((cx,y,z0+rr.uniform(-.02,.05)),(L/2-.012,sy/2-.012,.13),ST[rr.randrange(5)],rr.randrange(999),.08,3)
            for v in b.data.vertices:   # كتلة شبه مربعة
                d = v.co-V(cx,y,z0); q = [d.x/(L/2), d.z/(sy/2), d.y/.13]; m = max(map(abs,q)) or 1; n = math.sqrt(sum(a*a for a in q)) or 1; k = (n/m)**.72; v.co = V(cx,y,z0)+Vector((d.x*k,d.y*k,d.z*k))
            o.append(b)
    return join(o,name)
OUT.append(stones(6.4,4.0,3,None,'cwall')); OUT.append(stones(6.4,4.0,3,(.85,.95,.46,.42),'cwallh')); OUT.append(stones(5.2,4.0,7,None,'cside'))
OUT.append(join([rockb((-3+.62*i+R.uniform(-.04,.04)+(.3 if j%2 else 0),-.05,-1.6+.62*j),(.31,.09,.31),ST[R.randrange(5)],i*7+j,.1,2) for i in range(11) for j in range(9)]+[box((0,-.1,.9),(7,.08,6),MOR,0)],'cfloor'))
# شگ أفقي وعمودي بالجدار + 9 مواقع أوتاد (وتد منفصل)
CR = [(-.42+.105*i, .96+.075*math.sin(i*1.3)+.03*math.sin(i*3.1), .16) for i in range(9)]
me = bpy.data.meshes.new('ck'); vs = []; 
for i in range(33): t = i/32; x = -.52+1.04*t; y = .96+.075*math.sin((x+.42)/.105*1.3)+.03*math.sin((x+.42)/.105*3.1); w = .032*math.sin(PI*t)**.5+.004; vs += [tuple(V(x,y-w,.165)),tuple(V(x,y+w,.165))]
me.from_pydata(vs,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(32)]); me.materials.append(BLK); q = bpy.data.objects.new('ck',me); S.collection.objects.link(q); OUT.append(join([q],'crk'))
me = bpy.data.meshes.new('ck2'); vs = []; fs = []; base = 0
for (x0,y0,x1,y1) in [(0,.95,.16,1.75),(.05,.95,-.12,.2),(-.4,.95,-.85,1.35),(.42,.97,.95,.7),(.12,1.5,.5,1.8),(-.6,1.15,-.7,1.6)]:
    n = 12
    for i in range(n+1): t = i/n; j = .045*math.sin(i*2.3+x0*9); w = .024*(1-t)+.004; a = math.atan2(y1-y0,x1-x0); cx = x0+(x1-x0)*t-math.sin(a)*j; cy = y0+(y1-y0)*t+math.cos(a)*j; vs += [tuple(V(cx-math.sin(a)*w,cy+math.cos(a)*w,.17)),tuple(V(cx+math.sin(a)*w,cy-math.cos(a)*w,.17))]
    fs += [(base+2*i,base+2*i+1,base+2*i+3,base+2*i+2) for i in range(n)]; base += 2*(n+1)
me.from_pydata(vs,[],fs); me.materials.append(BLK); q = bpy.data.objects.new('ck2',me); S.collection.objects.link(q); OUT.append(join([q],'crk2'))
OUT.append(join([mapv(box((0,0,0),(.075,.1,.3),PLNK,.012), lambda c: Vector((c.x*(1-.35*max(0,c.y/.15)), c.y, c.z*(1-.55*max(0,c.y/.15)))))],'peg'))
OUT.append(join([rockb((R.uniform(-.6,.6),.1+R.uniform(0,.14),R.uniform(-.1,.5)),(R.uniform(.09,.2),)*3,ST[i%5],i+90,.3,2) for i in range(15)],'rubb'))
# سرير خشب، قش، دلو، كوب، سندانة (بلا وبيها ورد)
o = [box((s*.8,.36,z),(.12,.72,.12),PLNK2,.02) for s in (-1,1) for z in (-.4,.4)]+[box((0,.44,-.4+.16*i),(1.62,.05,.13),PLNK if i%2 else PLNK2,.01) for i in range(6)]+[box((s*.8,.62,0),(.08,.14,.78),PLNK2,.01) for s in (-1,1)]
OUT.append(join(o,'pbed'))
OUT.append(join([ell((R.uniform(-.7,.7),.5+R.uniform(0,.06),R.uniform(-.34,.34)),(.18,.05,.08),STRAW,sub=2) for i in range(26)]+[bar((x,.52,z),(x+R.uniform(-.2,.2),.56+R.uniform(0,.05),z+R.uniform(-.14,.14)),.007,STRAW,4) for x,z in [(R.uniform(-.75,.75),R.uniform(-.4,.42)) for _ in range(60)]],'pstraw'))
OUT.append(join([lathe([(.001,0),(.085,0),(.1,.03),(.115,.24),(.122,.25),(.108,.25),(.095,.05),(.001,.04)],TIN,n=36), hring((0,.17,0),.112,.008,STEEL,30), tube([(.11,.19,0),(.19,.18,0),(.2,.1,0),(.11,.07,0)],[.014]*4,TIN,8)],'cup'))
OUT.append(join([lathe([(.001,.2),(.105,.2)],WTR,n=30)],'cupw'))
pot = lambda: [lathe([(.001,0),(.15,0),(.2,.26),(.235,.27),(.235,.34),(.2,.34),(.19,.28),(.001,.28)],CLAY,n=40), lathe([(.001,.3),(.19,.29)],SOIL,n=30)]
OUT.append(join(pot(),'pot'))
OUT.append(join([tube([(0,.28,0),(.02,.5,.02),(-.02,.74,.0),(.0,.9,.03)],[.016]*4,LEAF,8)]+[ell((s*.09,y,.02),(.09,.02,.045),LEAF,sub=2) for s,y in ((1,.46),(-1,.58),(1,.68))]+[ell((.11*math.cos(a),.94+.11*math.sin(a),.05),(.075,.075,.03),PET,sub=3) for a in [i*PI/3 for i in range(6)]]+[ell((0,.94,.08),(.06,.06,.035),GOLD,sub=3)],'flower'))
# باب القضبان، شباك صغير، مشعل، سلاسل
OUT.append(join([bar((-.6+.15*i,.05,0),(-.6+.15*i,2.25,0),.028,IRON,10) for i in range(9)]+[box((0,y,0),(1.36,.09,.06),IRON,.01) for y in (.08,1.15,2.22)]+[box((.5,1.15,.05),(.2,.28,.08),IRON,.02), ell((.5,1.17,.1),(.03,.045,.01),BLK)],'gate'))
OUT.append(join([box((s*.78,1.25,0),(.24,2.5,.4),ST[3],.04) for s in (-1,1)]+[box((0,2.55,0),(1.86,.32,.42),ST[1],.05)],'gfr'))
OUT.append(join([box((s*.36,0,0),(.12,.86,.24),ST[2],.03) for s in (-1,1)]+[box((0,s*.4,0),(.86,.12,.24),ST[2],.03) for s in (-1,1)]+[bar((x,-.36,.03),(x,.36,.03),.025,IRON,8) for x in (-.15,.0,.15)],'cwin'))
OUT.append(join([rot(cyl((0,-.32,0),.045,.46,PLNK2,14),(.3,0,0),(0,0,0)), lathe([(.001,.06),(.07,.06),(.1,.2),(.085,.22),(.001,.2)],IRON,(0,.02,.06),20), box((0,-.16,-.12),(.1,.3,.05),IRON,.01)],'torch'))
OUT.append(join([lathe([(.001,0),(.07,.05),(.085,.14),(.06,.27),(.03,.38),(.001,.46)],FLM,n=16)],'flame'))
# ممر: قوس حجر متكرر
o = []
for i in range(15): a = PI*i/14; o.append(rockb((-1.62*math.cos(a),2.2+1.15*math.sin(a),0),(.26,.2,.3),ST[i%5],i+40,.12,2))
for s in (-1,1):
    for j in range(6): o.append(rockb((s*1.62,.18+j*.37,0),(.27,.19,.32),ST[(j+(s>0))%5],j*3+(s>0),.12,2))
OUT.append(join(o,'carch'))
# باب خشب بالمطر (إطار + درفة)
OUT.append(join([box((s*.68,1.3,0),(.2,2.6,.34),PLNK2,.03) for s in (-1,1)]+[box((0,2.66,0),(1.66,.24,.38),PLNK2,.03), box((0,2.95,.35),(2.1,.09,1.0),CLAY,.02), box((0,.05,.2),(1.7,.1,.7),ST[2],.02)],'wdf'))
OUT.append(join([box((-.44+.22*i,1.25,0),(.212,2.4,.1),PLNK if i%2 else mat('plnk3',(166,110,66),0,.75),.014) for i in range(5)]+[box((0,y,.06),(1.06,.14,.04),IRON,.01) for y in (.45,2.05)]+[tube([(.36,1.12,.07),(.36,1.12,.16),(.36,1.3,.16),(.36,1.3,.07)],[.018]*4,IRON,8)],'wdoor'))
# قلعة على تل
o = [rockb((0,-2.75,0),(6.8,2.7,4.4),GRS,3,.16,4), box((0,1.5,0),(5.4,2.6,1.8),ST[1],.05)]+[box((-2.45+.49*i,2.95,.8),(.3,.36,.24),ST[1],.02) for i in range(11)]
for x,h,r in ((-2.9,4.6,.85),(2.9,4.2,.85),(-.9,5.6,.7),(1.1,3.9,.6)): o += [cyl((x,0,.2 if abs(x)>2 else -.3),r,h,ST[0],28,.02), lathe([(r*1.28,0),(r*1.2,.05),(.03,1.8),(.001,1.85)],mat(f'crf{x}',(122,52,62),0,.8),(x,h,.2 if abs(x)>2 else -.3),28)]+[box((x,h-1.0-.9*k,(.2 if abs(x)>2 else -.3)+r),(.2,.42,.06),LAMP,.01) for k in range(2)]
o += [box((0,.85,.92),(1.1,1.7,.08),PLNK2,.02)]+[box((q*.9,1.7,.92),(.2,.4,.05),LAMP,.01) for q in (-2,-1,1,2)]
OUT.append(join(o,'castle'))
bake()
