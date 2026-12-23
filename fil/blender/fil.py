# شلون توزن فيل؟ : فيل بمفاصل، سفينة خشب، ميزان عملاق، حجار، ذهب، رصيف، فانوس -> x/web/models/fil.glb
import bpy, os, sys
from mathutils import Euler
D = os.path.dirname(os.path.abspath(__file__)); J = os.path.join(D, '..', '..', 'jar', 'blender')
src = open(os.path.join(J, 'palace.py')).read().replace("os.path.dirname(os.path.abspath(__file__))", "J")
exec(src.split('OUT = []')[0])
R = random.Random(5)
SKIN = mat('skin', (134, 140, 158), 0, .55); PINK = mat('pinkskin', (214, 158, 160), 0, .6); TUSK = mat('tusk', (248, 238, 212), .05, .25); EYEW = mat('eyew', (250, 250, 250), 0, .2); EYEB = mat('eyeb', (22, 16, 20), .1, .1); CLOTH = mat('cloth', (176, 30, 48), .05, .55); CLOTH2 = mat('cloth2', (36, 74, 140), .05, .55); NAIL = mat('nail', (232, 220, 200), 0, .4)
OAK = mat('oak', (176, 112, 62), 0, .5); OAK2 = mat('oak2', (120, 70, 40), 0, .55); ROPE = mat('rope', (214, 180, 120), 0, .8); SAIL = mat('sail', (244, 232, 204), 0, .85); REDW = mat('redw', (172, 46, 40), 0, .45); ROCK = mat('rock', (150, 146, 140), 0, .8); ROCK2 = mat('rock2', (118, 116, 118), 0, .8); LAMP = mat('lamp', (255, 206, 120), 0, .8, 1.0); IRON = mat('iron2', (70, 66, 70), .7, .4)
OUT = []
def cyl(c, r, h, m, n=24, b=.012): return lathe([(.001,0),(r-b,0),(r,b),(r,h-b),(r-b,h),(.001,h)], m, c, n)
# ---------- elephant: faces +x, feet y=0, about 3 m high ----------
body = fuse([ell((0,1.95,0),(1.32,.98,.92),SKIN), ell((-.75,2.0,0),(.85,.95,.86),SKIN), ell((.85,2.12,0),(.7,.82,.72),SKIN), ell((1.2,2.3,0),(.5,.55,.5),SKIN)], 'ebody', .05, 6)
cl = [box((-.05,2.78,0),(1.5,.1,1.05),CLOTH,.04)]
for s in (-1,1):
    cl += [box((-.05,2.32,s*.93),(1.5,.92,.06),CLOTH,.02), box((-.05,1.9,s*.965),(1.5,.09,.05),GOLD,.015), box((-.05,2.72,s*.93),(1.5,.07,.08),GOLD,.015), ell((-.05,2.32,s*.97),(.24,.24,.03),GOLD), ell((-.05,2.32,s*.99),(.13,.13,.03),JADE)]
    for i in range(7): cl += [ell((-.74+i*.23,1.8,s*.965),(.035,.08,.035),GOLD,sub=2)]
    for x in (-.52,.42): cl.append(ell((x,2.32,s*.965),(.1,.1,.025),GOLD,sub=2))
cl += [box((-.05,2.88,0),(1.0,.14,.72),CLOTH2,.05), ell((-.05,2.95,0),(.4,.1,.28),GOLD)]
OUT.append(join([body]+cl,'ebody'))
leg = fuse([ell((0,-.1,0),(.36,.5,.36),SKIN), lathe([(.02,-1.45),(.33,-1.45),(.35,-1.3),(.29,-.9),(.31,-.3),(.3,.1),(.02,.1)],SKIN,(0,0,0),28)],'eleg',.045,4)
OUT.append(join([leg]+[ell((.27*math.cos(a),-1.4,.27*math.sin(a)),(.09,.075,.09),NAIL,sub=2) for a in (-.8,-.27,.27,.8)]+[hring((0,-1.12,0),.3,.03,GOLD,28)],'eleg'))
# head: pivot at neck, faces +x
hd = fuse([ell((.45,.18,0),(.66,.68,.6),SKIN), ell((.38,.62,.22),(.36,.3,.3),SKIN), ell((.38,.62,-.22),(.36,.3,.3),SKIN), ell((.86,-.12,0),(.34,.42,.34),SKIN), ell((.5,-.4,0),(.4,.22,.3),SKIN)],'ehead',.04,5)
h = [hd]
for s in (-1,1):
    h += [ell((.93,.3,s*.36),(.12,.17,.13),EYEW), ell((1.02,.3,s*.4),(.05,.09,.075),EYEB), ell((1.06,.34,s*.41),(.015,.025,.02),EYEW,sub=2), curve([(.86,-.28,s*.24),(1.25,-.62,s*.34),(1.75,-.5,s*.36),(1.95,-.12,s*.34)],.085,.02,TUSK,20,12), tube([(1.12+.07*math.cos(a)*0,-.52+.085*math.sin(a)*.8,s*.31+.085*math.cos(a)) for a in [i*PI/8 for i in range(16)]],[.02]*16,GOLD,6,closed=True)]
h += [box((.86,.66,0),(.05,.5,.44),CLOTH,.03), ell((.9,.66,0),(.05,.12,.12),GOLD), ell((.93,.66,0),(.04,.07,.07),RUBY)] + [ell((.84-.02*abs(i),.36,i*.075),(.03,.05,.03),GOLD,sub=2) for i in range(-3,4)]
OUT.append(join(h,'ehead'))
# ear: pivot at inner edge, spreads to -x,+z (left ear s=+1), thin
def ear(s):
    bm = bmesh.new(); N = 26; P = []
    for i in range(N):
        a = i/N*2*PI; r = 1 + .1*math.sin(a*3+.6); P.append((-.52 + .62*r*math.cos(a), -.1 + .78*r*math.sin(a)*(1.05 if math.sin(a) < 0 else .85)))
    c1 = bm.verts.new(V(-.5,-.05,s*.12)); c0 = bm.verts.new(V(-.5,-.05,s*.02)); F = [bm.verts.new(V(x,y,s*(.09+.08*abs(x+.5)))) for x,y in P]; K = [bm.verts.new(V(x,y,s*(.03+.08*abs(x+.5)))) for x,y in P]
    for i in range(N):
        j = (i+1)%N; bm.faces.new((c1,F[i],F[j])); bm.faces.new((c0,K[j],K[i])); bm.faces.new((K[i],K[j],F[j],F[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = obj('ear',bm,SKIN)
    bm = bmesh.new(); c1 = bm.verts.new(V(-.5,-.05,s*.15)); F = [bm.verts.new(V(-.5+(x+.5)*.72,-.05+(y+.05)*.74,s*(.125+.06*abs(x+.5)))) for x,y in P]
    for i in range(N): bm.faces.new((c1,F[i],F[(i+1)%N]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return [o, obj('ear2',bm,PINK)]
OUT.append(join(ear(1),'earL')); OUT.append(join(ear(-1),'earR'))
# trunk segments: each hangs down from its pivot, length .3
for i in range(6):
    r0 = .24-.03*i; r1 = .24-.03*(i+1); o = [ell((0,0,0),(r0*1.02,r0*.9,r0*1.02),SKIN), lathe([(r1,-.3),((r0+r1)/2,-.15),(r0,0)],SKIN,(0,0,0),24)] + [hring((0,-.07-.09*k,0),r0-(r0-r1)*(.07+.09*k)/.3+.004,.011,SKIN,24) for k in range(3)]
    if i == 5: o += [ell((0,-.3,0),(r1*1.05,.05,r1*1.05),SKIN), ell((.02,-.335,0),(r1*.6,.02,r1*.6),PINK,sub=2)]
    OUT.append(join(o,'tr%d'%i))
OUT.append(join([curve([(0,0,0),(-.16,-.3,0),(-.1,-.7,.05),(-.2,-.95,.05)],.06,.025,SKIN,14), ell((-.21,-1.03,.05),(.06,.14,.05),EYEB,sub=2)],'etail'))
# ---------- barge: bow +x, waterline marked by y=0 when light; deck y=.62 ----------
def hull(L, W, H, m, y0=-.75):
    bm = bmesh.new(); rows = []
    for i in range(25):
        u = i/24*2-1; w = W*(1-abs(u)**3.2*.9); up = .55*abs(u)**3; k = .5*abs(u)**2.4
        rows.append([bm.verts.new(V(u*L, y, z)) for y,z in ((H+up,-w),(H*.45+up*.6,-w*1.03),(y0*.25+k*.6,-w*.95),(y0*.8+k,-w*.66),(y0+k,0),(y0*.8+k,w*.66),(y0*.25+k*.6,w*.95),(H*.45+up*.6,w*1.03),(H+up,w))])
    for a,b in zip(rows,rows[1:]):
        for j in range(8): bm.faces.new((a[j],a[j+1],b[j+1],b[j]))
        bm.faces.new((a[8],a[0],b[0],b[8]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj('hull', bm, m), rows
hl, _ = hull(3.6,1.35,.62,OAK2); o = [hl]
def rim(y, off, r, m, L=3.6, W=1.35):
    out = []
    for s in (-1,1): out.append(tube([(u*L, y+.55*abs(u)**3*(1 if y > .5 else .6), s*(W*(1-abs(u)**3.2*.9)+off)) for u in [i/20*2-1 for i in range(41) if i <= 20 or True][:21]],[r]*21,m,8))
    return out
o += rim(.64,.02,.055,REDW) + rim(.36,.05,.03,GOLD) + rim(.12,.03,.022,OAK)
for i in range(22): x = -2.9+i*.276; w = 1.35*(1-abs(x/3.6)**3.2*.9); o.append(box((x,.6,0),(.25,.05,w*2-.05),OAK,.012))
for s in (-1,1):
    for i in range(9): x = -2.6+i*.65; w = 1.35*(1-abs(x/3.6)**3.2*.9); o.append(box((x,.86+.1*abs(x/3.6)**3,s*w),(.07,.45,.07),REDW,.015))
    o += [tube([(-2.7+i*.27, 1.08+.12*abs((-2.7+i*.27)/3.6)**3, s*1.35*(1-abs((-2.7+i*.27)/3.6)**3.2*.9)) for i in range(21)],[.035]*21,GOLD,8)]
o += [curve([(3.5,1.0,0),(4.1,1.5,0),(4.3,2.2,0),(3.95,2.6,0)],.14,.08,REDW,20,12), scroll(3.92,2.5,.0,.24,1,GOLD,.06), curve([(-3.5,1.0,0),(-4.0,1.5,0),(-4.1,2.1,0)],.14,.08,REDW,16,12), ell((-4.1,2.2,0),(.13,.17,.13),GOLD)]
OUT.append(join(o,'boat'))
# mark line on hull (red paint, side +z) and knife strokes separate
OUT.append(join([box((0,0,1.415),(1.1,.055,.05),mat('mark',(255,236,150),0,.5,.55),.01)]+[box((s*.55,0,1.415),(.05,.2,.05),mat('mark2',(255,236,150),0,.5,.55),.01) for s in (-1,1)],'mark'))
# ramp / pier
o = []
for i in range(14): o.append(box((-3.25+i*.5,0,0),(.46,.1,2.6),OAK if i%3 else OAK2,.02))
for x in (-3,-1,1,3):
    for z in (-1.25,1.25): o += [cyl((x,-2.2,z),.13,2.9 if x in (-3,3) else 2.25,OAK2,16), hring((x,.35 if x in (-3,3) else -.1,z),.14,.03,ROPE,18)]
OUT.append(join(o,'pier'))
OUT.append(join([box((i*.32-1.1,0,0),(.29,.07,1.5),OAK if i%2 else OAK2,.015) for i in range(8)]+[box((0,-.07,s*.6),(2.6,.07,.1),OAK2,.015) for s in (-1,1)],'ramp'))
# giant balance: post + beam separate + pans
o = [lathe([(.02,0),(1.0,0),(1.0,.14),(.8,.22),(.3,.34),(.02,.34)],BRZ,n=48), lathe([(.02,.3),(.17,.3),(.12,.5),(.1,3.6),(.16,3.75),(.02,3.75)],GOLD,n=28), ell((0,3.9,0),(.17,.17,.17),GOLD), ell((0,4.1,0),(.07,.12,.07),RUBY,sub=2)] + [hring((0,y,0),.13,.03,BRZ) for y in (.8,1.9,3.0)]
OUT.append(join(o,'post'))
o = [curve([(-2.1,-.1,0),(-1.2,.32,0),(0,.02,0),(1.2,.32,0),(2.1,-.1,0)],.075,.075,GOLD,30,12), ell((0,.06,0),(.2,.2,.12),BRZ)] + [ell((s*2.1,-.1,0),(.11,.11,.11),GOLD) for s in (-1,1)] + [scroll(s*.5,.28,.02,.16,s,GOLD,.025) for s in (-1,1)]
OUT.append(join(o,'beam'))
o = [lathe([(.02,-1.95),(.5,-1.9),(.86,-1.72),(.9,-1.7),(.86,-1.76),(.5,-1.96),(.02,-2.02)],GOLD,n=48)] + [tube([(0,0,0),(.86*math.cos(a),-1.7,.86*math.sin(a))],[.016,.016],IRON,6) for a in (PI/2,PI/2+2*PI/3,PI/2+4*PI/3)]
OUT.append(join(o,'pan'))
# rocks (5 variants), gold bar pile, coin pile, chest
for k in range(5):
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=2, radius=.3)
    for v in b.verts: d = v.co.normalized(); v.co = Vector((d.x*1.25,d.y*.95,d.z*.8))*(.3*(1+.42*noise.noise(d*1.7+Vector((k*9,3,1)))))
    bmesh.ops.recalc_face_normals(b, faces=b.faces); r = obj('r',b,ROCK if k%2 else ROCK2,False); r.name = r.data.name = 'rock%d'%k; OUT.append(r)
o = []
for j,n in enumerate((6,5,4,3,2)):
    for i in range(n):
        for z in range(2):
            b = box(((i-(n-1)/2)*.36,.07+j*.135,(z-.5)*.62),(.33,.125,.58),GOLD,.03); o.append(b)
OUT.append(join(o,'goldbars'))
o = []
for i in range(230):
    a = i*2.39996; q = .95*math.sqrt(i/230); y = max(0,.42*(1-(q/.95)**1.3)); o.append(lathe([(.001,-.012),(.066,-.012),(.074,0),(.066,.012),(.001,.012)],GOLD,(q*math.cos(a),y+.02,q*math.sin(a)*.8),18)); 
    ctr = V(q*math.cos(a),y+.02,q*math.sin(a)*.8); eu = Euler((R.uniform(-.35,.35),R.uniform(-.35,.35),0))
    for v in o[-1].data.vertices: d = v.co-ctr; d.rotate(eu); v.co = ctr+d
for q in o:
    for f in q.data.polygons: f.use_smooth = False
OUT.append(join(o,'coins'))
# wheelbarrow-like cart full of gold
o = [box((0,.62,0),(1.3,.08,.8),OAK2,.02), box((.65,.85,0),(.07,.42,.84),REDW,.02), box((-.65,.85,0),(.07,.42,.84),REDW,.02)] + [box((0,.85,s*.42),(1.3,.42,.06),REDW,.02) for s in (-1,1)] + [tube([(-.6,.66,s*.36),(-1.7,.86,s*.3)],[.04,.035],OAK2,8) for s in (-1,1)] + [box((0,1.04,s*.42),(1.36,.05,.09),GOLD,.012) for s in (-1,1)]
for s in (-1,1):
    o += [tube([(.36*math.cos(a),.38+.36*math.sin(a),s*.5) for a in [2*PI*i/28 for i in range(28)]],[.045]*28,OAK2,8,closed=True), ell((0,.38,s*.5),(.08,.08,.07),GOLD)] + [tube([(0,.38,s*.5),(.35*math.cos(a),.38+.35*math.sin(a),s*.5)],[.025,.025],OAK,6) for a in [2*PI*i/8 for i in range(8)]]
for i in range(60): a = i*2.4; q = math.sqrt(i/60); o.append(ell((.55*q*math.cos(a),1.05+.28*(1-q*q),.33*q*math.sin(a)),(.085,.04,.085),GOLD,sub=2))
OUT.append(join(o,'cart'))
# lotus lantern on pole, hanging banner frame, throne
o = [cyl((0,0,0),.16,.1,STONE), cyl((0,.1,0),.05,2.5,REDW), curve([(0,2.5,0),(0,2.95,0),(.5,2.95,0)],.04,.03,REDW,12), tube([(.5,2.95,0),(.5,2.7,0)],[.012,.012],GOLD,6), lathe([(.02,-.3),(.13,-.28),(.24,-.15),(.26,0),(.2,.16),(.11,.24),(.02,.25)],LAMP,(.5,2.45,0),24,8,.08), hring((.5,2.68,0),.11,.025,GOLD,20), hring((.5,2.18,0),.12,.025,GOLD,20)]
OUT.append(join(o,'lant'))
o = [box((0,.08,0),(2.6,.16,1.9),STONE,.03), box((0,.24,-.1),(2.1,.16,1.5),STONE,.03), box((0,.75,-.1),(1.3,.16,.95),CLOTH,.05), box((0,.5,-.1),(1.4,.4,1.0),GOLD,.04), box((0,1.6,-.55),(1.4,1.7,.14),REDW,.06), box((0,1.55,-.46),(1.05,1.25,.06),CLOTH,.04)]
for s in (-1,1): o += [box((s*.68,1.02,-.1),(.14,.12,.95),GOLD,.04), ell((s*.68,1.05,.4),(.13,.13,.13),GOLD), lathe([(.02,.3),(.09,.3),(.07,.6),(.1,.95),(.02,.98)],GOLD,(s*.68,0,.34),20), cyl((s*.74,.7,-.55),.08,1.95,GOLD), ell((s*.74,2.72,-.55),(.13,.16,.13),RUBY), scroll(s*.36,2.5,-.5,.28,s,GOLD,.045)]
o += [ell((0,2.62,-.52),(.2,.26,.1),GOLD), ell((0,2.62,-.43),(.1,.14,.06),JADE)]
OUT.append(join(o,'throne'))
# scroll for the crier, inkbrush/knife
OUT.append(join([box((0,0,0),(.62,.8,.015),IVORY,.004)]+[tube([(-.4,s*.42,0),(.4,s*.42,0)],[.045,.045],REDW,12) for s in (-1,1)]+[ell((t*.42,s*.42,0),(.055,.055,.055),GOLD,sub=2) for s in (-1,1) for t in (-1,1)],'paperscroll'))
OUT.append(join([curve([(0,0,0),(.05,.18,0),(0,.36,0)],.028,.026,REDW,10), lathe([(.001,0),(.035,.05),(.03,.14),(.001,.16)],EYEB,(0,-.12,0),14), hring((0,.02,0),.032,.01,GOLD,14)],'brush'))
exec(src.split('# ---------- bake occlusion ----------')[1].replace("('glow', 'paper')", "('lamp', 'mark', 'mark2')"))
