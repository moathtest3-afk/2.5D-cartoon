# أغراض اللقطات الباقية -> x/web/models/scenes.glb : كاس الماي، بوابة القصر، مقطع داخل الجرة (البندول)
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'palace.py')).read().split('OUT = []')[0])
WATER = mat('water', (96, 168, 196), .6, .05); BRICK = mat('brick', (128, 104, 90), 0, .7); TILE = mat('tile', (60, 96, 88), .4, .3); IRON = mat('iron', (72, 62, 58), .8, .45)
OUT = []
# ---------- side table + bronze cup with still water (base at y=0) ----------
o = [box((0,.9,0), (1.1,.09,.8), LACQ, .03), box((0,.85,0), (1.14,.03,.84), GOLD, .008)]
for sx in (-1,1):
    for sz in (-1,1): o += [curve([(sx*.46,.86,sz*.31),(sx*.56,.5,sz*.39),(sx*.4,.25,sz*.28),(sx*.5,.03,sz*.34)], .06, .035, LACQ2, 16), ell((sx*.5,.04,sz*.34), (.06,.04,.06), GOLD, sub=2)]
o += [lathe([(.02,.945),(.12,.95),(.11,.99),(.19,1.05),(.23,1.18),(.245,1.3),(.225,1.3),(.205,1.19),(.02,1.13)], GOLD, n=64),
      lathe([(.02,1.262),(.21,1.262)], WATER, n=64), hring((0,1.08,0), .208, .012, BRZ), hring((0,1.3,0), .236, .012, GOLD)]
for k in range(3): o.append(hring((0,1.264,0), .05+.055*k, .0022, IVORY))
for k in range(10): a = 2*PI*k/10; o.append(ell((.228*math.sin(a), 1.18, .228*math.cos(a)), (.022,.03,.022), JADE, sub=2))
OUT.append(join(o, 'cup'))
# ---------- city gate (opening 3 wide, centred, faces +z) ----------
o = []
for s in (-1,1):
    o.append(box((s*3.1,1.9,0), (3.0,3.8,1.1), BRICK, .05))
    for j in range(11):
        for k in range(5):
            x = s*(1.9+k*.6 + (.3 if j % 2 else 0))
            if abs(x) < 4.4: o.append(box((x,.2+j*.34,.57), (.55,.3,.06), BRICK, .025))
    o += [box((s*1.62,1.6,.45), (.26,3.2,.4), LACQ, .04), lathe([(.02,0),(.28,0),(.2,.2),(.02,.2)], STONE, (s*1.62,0,.45))]
    door = [box((s*1.32,1.55,-.3), (.14,3.05,1.3), LACQ2, .02)]
    for j in range(5):
        for k in range(3): door.append(ell((s*1.24,.6+j*.5,-.7+k*.4), (.06,.06,.06), GOLD, sub=2))
    o += door
o += [box((0,3.45,.1), (3.6,.5,1.2), LACQ, .05), box((0,3.45,.73), (1.5,.34,.06), WOOD, .02), box((0,3.9,0), (9.4,.3,1.4), STONE, .05)]
for x in (-.45,0,.45): o.append(tube([(x+.11*math.cos(a), 3.45+.11*math.sin(a), .77) for a in [2*PI*k/24 for k in range(24)]], [.02]*24, GOLD, 7, closed=True))
for x in (-3.6,-1.8,0,1.8,3.6): o += [lathe([(.02,0),(.14,0),(.13,.85),(.02,.85)], LACQ, (x,4.05,0), 24)]
o.append(box((0,4.95,0), (8.2,.18,.9), LACQ2, .03))
def roof(y, w, d, h):
    for s in (-1,1):
        for i in range(int(w/.24)+1):
            x = -w/2+i*.24
            up = .45*max(0, abs(x)/(w/2)-.6)/.4
            o.append(curve([(x*.86,y+h+up*.4,0),(x*.93,y+h*.3,s*d*.45),(x,y+up,s*d)], .07, .075, TILE, 8, 8))
            o.append(ell((x,y+up,s*d), (.085,.085,.05), GOLD, sub=2))
    o.append(tube([(t*w/2*.9, y+h+.06+.3*abs(t)**4, 0) for t in [i/12-1 for i in range(25)]], [.1]*25, GOLD, 10))
    for s in (-1,1): o.append(curve([(s*w*.44,y+h+.3,0),(s*w*.5,y+h+.55,0),(s*w*.42,y+h+.75,0)], .1, .02, GOLD, 14))
roof(5.02, 9.6, 1.25, .75)
OUT.append(join(o, 'gate'))
# ---------- horse (stands on y=0, faces +z) ----------
HORSE = mat('horse', (122, 70, 38), 0, .45); MANE = mat('mane', (42, 26, 18), 0, .5); LEATHER = mat('leather', (120, 34, 30), .05, .4)
sk = [ell((0,1.12,-.05),(.33,.36,.66),HORSE), ell((0,1.18,.4),(.3,.36,.3),HORSE), ell((0,1.15,-.52),(.34,.36,.34),HORSE),
      tube([(0,1.25,.48),(0,1.55,.72),(0,1.86,.86)],[.24,.17,.12],HORSE,14), ell((0,1.9,.93),(.135,.15,.17),HORSE), tube([(0,1.9,.98),(0,1.68,1.24)],[.12,.078],HORSE,14), ell((0,1.67,1.25),(.09,.085,.095),HORSE)]
for s in (-1,1):
    sk += [curve([(s*.2,1.05,.42),(s*.2,.62,.5),(s*.19,.5,.44),(s*.19,.14,.47)], .12, .05, HORSE, 14), curve([(s*.22,1.05,-.55),(s*.22,.72,-.36),(s*.2,.45,-.7),(s*.2,.14,-.6)], .15, .05, HORSE, 14),
           curve([(s*.07,1.99,.9),(s*.1,2.08,.89),(s*.1,2.15,.93)], .05, .006, HORSE, 6)]
h = [fuse(sk, 'hs', .022, 4)]
for s in (-1,1):
    h += [lathe([(.02,0),(.082,0),(.062,.13),(.02,.13)], MANE, (s*.19,0,.47), 20), lathe([(.02,0),(.082,0),(.062,.13),(.02,.13)], MANE, (s*.2,0,-.6), 20),
          ell((s*.11,1.93,1.0),(.03,.035,.035),EYE, sub=2), ell((s*.05,1.68,1.34),(.02,.022,.015),EYE, sub=2),
          tube([(s*.1,1.73,1.2),(s*.15,1.62,.8),(s*.2,1.5,.2)], [.012]*3, LEATHER, 6)]
h.append(tube([(.105*math.sin(a),1.73+.105*math.cos(a)*.75,1.17+.105*math.cos(a)*.65) for a in [2*PI*i/24 for i in range(24)]], [.02]*24, LEATHER, 6, closed=True))
for i in range(12):
    t = i/11; y = 1.98-.55*t; z = .92-.52*t
    h.append(curve([(0,y+.04,z-.03),(.12 if i%2 else -.12,y+.08-.1,z-.14),(.17 if i%2 else -.17,y-.24,z-.13)], .045, .004, MANE, 8, 6))
for k in range(9):
    x = (k-4)*.028
    h.append(curve([(x*.3,1.3,-.82),(x,1.32,-1.08),(x*2,.82,-1.14),(x*2.6,.42,-1.04)], .045, .004, MANE, 14, 6))
h += [ell((0,1.42,-.05),(.34,.1,.32),LEATHER), hring((0,1.3,-.05), .0, .0, GOLD)] if False else [ell((0,1.42,-.05),(.345,.1,.32),LEATHER), ell((0,1.47,-.05),(.2,.07,.22),GOLD)]
OUT.append(join(h, 'horse'))
# ---------- inside the jar: cut-away bronze shell, track of 8 levers ----------
o = []
prof = [(1.0,.05),(1.35,.5),(1.55,1.1),(1.5,1.7),(1.25,2.3),(.85,2.75),(.25,2.95),(.02,2.97)]
def shell(sc, m, name):
    bm = bmesh.new(); n = 72; a0, a1 = PI*.5, PI*1.5
    R = [[bm.verts.new(V(r*sc*math.sin(a0+(a1-a0)*k/n), y*sc+(1-sc)*1.5, r*sc*math.cos(a0+(a1-a0)*k/n))) for k in range(n+1)] for r, y in prof]
    for a, b in zip(R, R[1:]):
        for k in range(n): bm.faces.new((a[k], a[k+1], b[k+1], b[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj(name, bm, m)
o += [shell(1, BRZ, 'so'), shell(.93, DARK, 'si')]
for s in (-1,1): o.append(tube([(s*r*.965, y*.965+.052, 0) for r, y in prof], [.065]*len(prof), GOLD, 10))
for y, r in ((.5,1.26),(1.7,1.4)): o.append(tube([(r*math.sin(a), y, r*math.cos(a)) for a in [PI*.5+PI*i/48 for i in range(49)]], [.03]*49, GOLD, 8))
o += [lathe([(.02,0),(1.45,0),(1.5,.08),(1.3,.14),(.02,.14)], DARK, n=96), hring((0,.14,0), 1.15, .03, GOLD), lathe([(.02,.14),(.3,.14),(.2,.3),(.02,.3)], GOLD)]
for k in range(8):
    a = 2*PI*k/8; sx, sz = math.sin(a), math.cos(a)
    o += [tube([(sx*.3,1.5,sz*.3),(sx*1.28,1.62,sz*1.28)], [.035,.035], IRON, 8), ell((sx*.3,1.5,sz*.3), (.07,.07,.07), GOLD, sub=2),
          tube([(sx*.55,.17,sz*.55),(sx*1.1,.17,sz*1.1)], [.03,.03], GOLD, 8)]
o += [hring((0,1.5,0), .3, .035, GOLD), hring((0,2.55,0), .16, .04, IRON)]
OUT.append(join(o, 'inside'))
# pendulum: pivot at origin, hangs down
o = [tube([(0,0,0),(0,-1.55,0)], [.035,.035], IRON, 10), lathe([(.02,-2.02),(.14,-1.98),(.3,-1.82),(.34,-1.68),(.28,-1.56),(.1,-1.5),(.02,-1.5)], GOLD), hring((0,-1.72,0), .345, .022, BRZ), ell((0,0,0), (.09,.09,.09), GOLD), ell((0,-2.06,0), (.05,.08,.05), RUBY)]
OUT.append(join(o, 'pendulum'))
exec('# ---------- bake' + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'palace.py')).read().split('# ---------- bake')[1])
