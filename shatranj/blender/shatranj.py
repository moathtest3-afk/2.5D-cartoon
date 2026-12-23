# روبوت الشطرنج: التمثال، صندوق بأبواب، تروس، رقعة وقطع، شمعدان، إيد خشب، كرسي يزحلگ، كرة أرضية، ثريا، أعمدة -> x/web/models/shatranj.glb
import bpy, os
D = os.path.dirname(os.path.abspath(__file__)); J = os.path.join(D, '..', '..', 'jar', 'blender')
src = open(os.path.join(J, 'palace.py')).read().replace("os.path.dirname(os.path.abspath(__file__))", "J")
exec(src.split('OUT = []')[0])
R = random.Random(4)
WAL = mat('walnut', (118, 66, 38), .05, .35); WAL2 = mat('walnut2', (78, 42, 26), .05, .38); OAK = mat('oak', (190, 128, 74), 0, .4); FACE = mat('face', (214, 158, 104), 0, .4); STEEL = mat('steel', (190, 196, 206), .95, .24); BRS = mat('bronze', (206, 146, 62), .9, .3); IVO = mat('ivory', (206, 192, 162), 0, .3); EBO = mat('ebony', (44, 34, 40), .1, .25); REDC = mat('redc', (186, 34, 44), 0, .7); GRN = mat('grn', (30, 116, 92), 0, .65); FURW = mat('furw', (208, 200, 184), 0, .95); TURB = mat('turb', (214, 206, 190), 0, .8); BLK = mat('blk', (22, 18, 22), 0, .3); WAX = mat('wax', (250, 240, 214), 0, .5); LAMP = mat('lamp', (255, 226, 160), 0, .8, 1.0); MARB = mat('marb', (226, 216, 204), 0, .3); SEA = mat('sea', (44, 116, 176), .1, .3); LAND = mat('land', (222, 186, 112), 0, .6); RUG = mat('rug', (150, 36, 44), 0, .9)
OUT = []
def zl(p, m, n=48, c=(0,0,0)):  # lathe facing +z
    q = lathe(p, m, n=n)
    for v in q.data.vertices: x,y,z = v.co; v.co = Vector((x,-z,y))+V(*c)-V(0,0,0)
    return q
def gear(r, t, n, m, c=(0,0,0), hub=BRS):
    prof = []
    for i in range(n):
        for k,rr in ((0,.88),(.22,.88),(.3,1),(.68,1),(.76,.88)): a = 2*PI*(i+k)/n; prof.append((r*rr*math.cos(a), r*rr*math.sin(a)))
    me = bpy.data.meshes.new('g'); N = len(prof); vs = [tuple(V(x+c[0],y+c[1],z+c[2])) for z in (-t/2,t/2) for x,y in prof]; ri = [(r*.62*math.cos(2*PI*i/N), r*.62*math.sin(2*PI*i/N)) for i in range(N)]; vs += [tuple(V(x+c[0],y+c[1],z+c[2])) for z in (-t/2,t/2) for x,y in ri]
    fs = []
    for i in range(N): j = (i+1)%N; fs += [(i,j,N+j,N+i),(N+i,N+j,3*N+j,3*N+i),(j,i,2*N+i,2*N+j),(2*N+j,2*N+i,3*N+i,3*N+j)]
    me.from_pydata(vs,[],fs); me.materials.append(m); ob = bpy.data.objects.new('g',me); S.collection.objects.link(ob)
    bm = __import__('bmesh').new(); bm.from_mesh(me); __import__('bmesh').ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o = [ob, zl([(.001,t*.8),(r*.18,t*.8),(r*.2,t*.6),(r*.2,-t*.6),(.001,-t*.6)],hub,32,c)]
    for k in range(5): a = 2*PI*k/5; o.append(tube([(c[0]+r*.12*math.cos(a),c[1]+r*.12*math.sin(a),c[2]),(c[0]+r*.68*math.cos(a),c[1]+r*.68*math.sin(a),c[2])],[r*.07,r*.06],m,8))
    return o
OUT.append(join(gear(1,.16,22,BRS),'gearA')); OUT.append(join(gear(1,.16,14,STEEL),'gearB'))
# ---- cabinet 2.0 x 1.0 x .9, front z=+.45; openings: left (-.92..-.36), right (-.28...92) ----
o = [box((0,1.0,0),(2.16,.07,1.02),WAL2,.02), box((0,.12,0),(2.1,.1,.96),WAL2,.02), box((0,.56,-.43),(2.0,.86,.05),WAL,.01), box((-.98,.56,0),(.06,.86,.88),WAL,.01), box((.98,.56,0),(.06,.86,.88),WAL,.01), box((-.32,.6,.43),(.08,.76,.05),WAL,.01), box((0,.95,.43),(2.0,.08,.05),WAL,.01), box((0,.26,.43),(2.0,.2,.05),WAL,.01), box((0,.26,.462),(1.7,.13,.02),OAK,.01), ell((-.3,.26,.48),(.03,.03,.02),GOLD), ell((.3,.26,.48),(.03,.03,.02),GOLD), box((-.32,.6,0),(.04,.7,.82),WAL2,.005), box((0,.2,0),(1.9,.03,.84),WAL2,.004)]
for sx in (-1,1):
    for sz in (-1,1): o += [lathe([(.001,0),(.05,0),(.07,.03),(.05,.07),(.001,.07)],BRS,(sx*.95,0,sz*.38),20)]
    o += [scroll(sx*.94,.98,.468,.07,sx,GOLD,.012)]
OUT.append(join(o,'cab'))
def door(w, name):
    OUT.append(join([box((w/2,0,0),(w,.56,.035),WAL,.01), box((w/2,0,.02),(w-.12,.44,.02),OAK,.012), hring((w/2,.0,.034),.001,.001,GOLD,4), ell((w-.05,0,.035),(.022,.022,.02),GOLD), scroll(w/2-.05,.02,.035,.055,1,GOLD,.009), scroll(w/2+.05,.02,.035,.055,-1,GOLD,.009)]+[tube([(0,y-.05,0),(0,y+.05,0)],[.018,.018],BRS,10) for y in (-.2,.2)],name))
door(.58,'doorL'); door(.61,'doorR')
# ---- automaton: seat origin floor, faces +z, chest behind cabinet ----
o = [lathe([(.001,.99),(.41,.99),(.4,1.05),(.36,1.15),(.3,1.45),(.27,1.62),(.12,1.7),(.001,1.7)],GRN,n=48), ell((0,1.6,.02),(.33,.12,.2),FURW), curve([(0,1.62,.2),(.0,1.3,.3),(0,1.02,.4)],.05,.06,FURW,16,10), box((0,1.08,.36),(.62,.09,.06),REDC,.02), ell((0,1.08,.42),(.07,.07,.03),GOLD), lathe([(.001,1.66),(.09,1.66),(.09,1.82),(.001,1.82)],FACE,n=24)]
o += [ell((0,1.98,.02),(.2,.23,.2),FACE), ell((0,1.96,.225),(.035,.05,.045),FACE), box((0,1.83,.18),(.13,.02,.03),BLK,.005), tube([(-.075,1.83,.2),(-.075,1.77,.15)],[.006,.006],WAL2,6), tube([(.075,1.83,.2),(.075,1.77,.15)],[.006,.006],WAL2,6), ell((0,1.755,.12),(.09,.07,.09),BLK)]
for s in (-1,1): o += [ell((s*.075,2.02,.185),(.042,.032,.025),IVO), ell((s*.075,2.018,.207),(.018,.02,.012),BLK), curve([(s*.03,2.085,.2),(s*.08,2.1,.2),(s*.13,2.07,.17)],.014,.008,BLK,10,8), curve([(s*.01,1.885,.225),(s*.07,1.87,.225),(s*.14,1.91,.18)],.02,.006,BLK,14,8), ell((s*.2,1.97,.0),(.03,.055,.04),FACE), ell((s*.33,1.55,0),(.14,.12,.14),GRN), hring((s*.33,1.5,0),.13,.014,GOLD,24)]
for i in range(6): a = i*.5; o.append(tube([((.235-.012*i)*math.cos(2*PI*k/36+a), 2.13+i*.05+.03*math.sin(2*PI*k/36*2+a*2), .01+(.23-.012*i)*math.sin(2*PI*k/36+a)) for k in range(36)],[.055]*36,TURB,10,closed=True))
o += [ell((0,2.36,.0),(.17,.12,.17),REDC), ell((0,2.24,.27),(.05,.06,.03),REDC), hring((0,2.24,.27),.001,.001,GOLD,4), curve([(0,2.28,.27),(.02,2.5,.24),(-.05,2.68,.16)],.05,.012,FURW,16,8)]
# left arm resting with pipe
o += [curve([(.36,1.55,0),(.52,1.25,.12),(.4,1.12,.42)],.11,.09,GRN,20,14), hring((.4,1.12,.42),.085,.02,GOLD,20), ell((.36,1.1,.5),(.06,.05,.07),FACE), curve([(.36,1.12,.5),(.62,1.2,.56),(.86,1.55,.5)],.014,.014,WAL2,18,8), lathe([(.001,0),(.04,0),(.055,.09),(.04,.1),(.001,.06)],BRS,(.87,1.54,.5),16)]
OUT.append(join(o,'turk'))
def hand(c, s=1):
    q = [ell((c[0],c[1],c[2]),(.055*s,.032*s,.07*s),FACE)]
    for i in range(4): x = c[0]+(-.04+i*.027)*s; q += [curve([(x,c[1],c[2]+.05*s),(x,c[1]+.012*s,c[2]+.1*s),(x,c[1]-.05*s,c[2]+.13*s)],.014*s,.011*s,FACE,10,8), ell((x,c[1]+.01*s,c[2]+.1*s),(.017*s,.017*s,.017*s),WAL2,sub=2)]
    q.append(curve([(c[0]+.05*s,c[1],c[2]-.01*s),(c[0]+.085*s,c[1]-.01*s,c[2]+.04*s),(c[0]+.05*s,c[1]-.05*s,c[2]+.09*s)],.016*s,.012*s,FACE,10,8)); return q
OUT.append(join([curve([(0,0,0),(-.1,-.24,.2),(.02,-.24,.52)],.115,.085,GRN,20,14), hring((.02,-.24,.52),.082,.02,GOLD,20), tube([(.02,-.24,.52),(.03,-.25,.62)],[.04,.036],FACE,12)]+hand((.03,-.26,.67)),'tarm'))
OUT.append(join([curve([(0,.5,-1.7),(0,.42,-.9),(0,.12,-.24)],.3,.2,GRN,20,18), curve([(0,.12,-.26),(0,.1,-.2),(0,.08,-.14)],.24,.24,GOLD,8,18), tube([(0,.1,-.2),(0,.02,.0)],[.1,.09],FACE,14)]+hand((0,0,.06),2.4),'bhand'))
# ---- board 8x8 square .3 -> 2.4 ----
o = [box((0,-.05,0),(2.72,.1,2.72),WAL2,.03), box((0,-.02,0),(2.56,.06,2.56),BRS,.01)] + [box((-1.05+i*.3,.0,-1.05+j*.3),(.298,.05,.298),IVO if (i+j)%2 else WAL,.004) for i in range(8) for j in range(8)]
OUT.append(join(o,'board'))
base = [(.001,0),(.105,0),(.11,.02),(.1,.05),(.075,.065),(.08,.08),(.05,.1)]
for nm, M in (('w',IVO),('b',EBO)):
    OUT.append(join([lathe(base+[(.036,.17),(.034,.2),(.058,.21),(.058,.225),(.03,.235),(.001,.235)],M,n=28), ell((0,.275,0),(.052,.052,.052),M)],nm+'P'))
    OUT.append(join([lathe(base+[(.055,.12),(.05,.26),(.075,.29),(.078,.37),(.055,.37),(.052,.33),(.001,.33)],M,n=28)]+[box((.066*math.cos(a),.38,.066*math.sin(a)),(.032,.04,.032),M,.004) for a in [i*PI/3 for i in range(6)]],nm+'R'))
    OUT.append(join([lathe(base+[(.036,.24),(.034,.28),(.062,.29),(.062,.305),(.03,.315),(.05,.35),(.045,.39),(.012,.43),(.001,.43)],M,n=28), ell((0,.44,0),(.018,.018,.018),M)],nm+'B'))
    OUT.append(join([lathe(base+[(.042,.32),(.036,.38),(.07,.39),(.07,.405),(.036,.415),(.07,.5),(.05,.5),(.001,.47)],M,n=28), ell((0,.5,0),(.045,.03,.045),M), ell((0,.54,0),(.02,.02,.02),GOLD)]+[ell((.06*math.cos(a),.505,.06*math.sin(a)),(.014,.018,.014),M,sub=2) for a in [i*PI/4 for i in range(8)]],nm+'Q'))
    OUT.append(join([lathe(base+[(.046,.34),(.04,.42),(.076,.43),(.076,.447),(.04,.455),(.068,.53),(.05,.56),(.001,.57)],M,n=28), box((0,.61,0),(.022,.1,.022),GOLD,.004), box((0,.62,0),(.07,.022,.022),GOLD,.004)],nm+'K'))
    OUT.append(join([lathe(base+[(.07,.12),(.001,.12)],M,n=28), curve([(0,.1,-.03),(0,.24,-.055),(0,.36,-.01),(0,.36,.05)],.068,.05,M,20,12), ell((0,.325,.085),(.036,.036,.06),M), ell((0,.355,.03),(.045,.055,.055),M)]+[ell((s*.025,.42,-.01),(.012,.035,.014),M,sub=2) for s in (-1,1)]+[ell((s*.04,.36,.05),(.01,.01,.01),GOLD,sub=2) for s in (-1,1)],nm+'N'))
# candle stick (flame separate in three), candelabra, sliding seat w rails, magnet needle
OUT.append(join([lathe([(.001,0),(.13,0),(.14,.02),(.05,.04),(.03,.1),(.045,.13),(.025,.16),(.02,.24),(.06,.26),(.065,.29),(.001,.29)],BRS,n=32), lathe([(.001,.29),(.035,.29),(.034,.56),(.022,.57),(.001,.56)],WAX,n=20), ell((.03,.52,.012),(.01,.05,.01),WAX,sub=2), curve([(.1,.05,0),(.2,.1,0),(.13,.17,0)],.012,.012,BRS,12,8)],'candle'))
OUT.append(join([box((0,.44,0),(.62,.08,.6),REDC,.035), box((0,.36,0),(.66,.08,.62),WAL2,.015), box((0,.2,0),(.5,.26,.44),WAL,.015)]+[zl([(.001,.03),(.07,.03),(.07,-.03),(.001,-.03)],BRS,24,(sx*.2,.07,sz*.24)) for sx in (-1,1) for sz in (-1,1)],'seat'))
OUT.append(join([tube([(-1.5,0,s*.24),(1.5,0,s*.24)],[.022,.022],STEEL,8) for s in (-1,1)]+[box((-1.4+i*.35,-.02,0),(.07,.03,.62),WAL2,.005) for i in range(9)],'rail'))
OUT.append(join([tube([(0,0,0),(0,-.1,0)],[.006,.006],STEEL,6), ell((0,-.13,0),(.032,.03,.032),REDC,sub=3), lathe([(.001,-.05),(.03,-.05),(.03,-.03),(.001,-.03)],BRS,n=16)],'needle'))
# palace: column, chandelier, curtain, globe
OUT.append(join([lathe([(.02,0),(.46,0),(.46,.16),(.38,.22),(.4,.3),(.31,.38),(.28,.5),(.25,4.4),(.3,4.5),(.36,4.6),(.42,4.75),(.02,4.75)],MARB,n=44), hring((0,.38,0),.32,.03,GOLD,40), hring((0,4.5,0),.3,.03,GOLD,40), box((0,4.85,0),(1.0,.2,1.0),MARB,.02)]+[scroll(s*.36,4.62,.3,.16,s,GOLD,.03) for s in (-1,1)],'pcol'))
o = [lathe([(.02,.9),(.05,.5),(.12,.4),(.05,.3),(.16,.12),(.05,-.06),(.02,-.2),(.001,-.22)],GOLD,n=32)]
for i in range(8):
    a = 2*PI*i/8; c, s = math.cos(a), math.sin(a); o += [curve([(0,.1,0),(.4*c,-.12,.4*s),(.72*c,.08,.72*s)],.022,.018,GOLD,14,8), lathe([(.001,0),(.07,.02),(.06,.0),(.001,-.02)],GOLD,(.72*c,.1,.72*s),16), lathe([(.001,.0),(.024,.0),(.022,.17),(.001,.17)],WAX,(.72*c,.11,.72*s),12), ell((.72*c,.33,.72*s),(.02,.05,.02),LAMP,sub=2)]
    for k in range(4): o.append(ell(((.2+.14*k)*c,-.13-.03*math.sin(k)-.02,(.2+.14*k)*s),(.018,.03,.018),IVO,sub=2))
OUT.append(join(o,'chand'))
me = grid_ = None
n, m_ = 44, 14; me = bpy.data.meshes.new('cur'); vs = []; fs = []
for j in range(m_+1):
    y = 4.4*(1-j/m_); w = 1.0-.45*math.exp(-((y-1.5)/.8)**2)
    for i in range(n+1): u = i/n; vs.append(tuple(V(u*1.3*w, y, .1*math.sin(u*PI*13)*(.6+.4*w))))
for j in range(m_):
    for i in range(n): k = j*(n+1)+i; fs.append((k,k+1,k+n+2,k+n+1))
me.from_pydata(vs,[],fs); me.materials.append(REDC); REDC.use_backface_culling = False; cu = bpy.data.objects.new('cu',me); S.collection.objects.link(cu)
for p in me.polygons: p.use_smooth = True
OUT.append(join([cu, tube([(.0,1.5,.12),(.36,1.42,.16),(.7,1.5,.12)],[.035,.035,.035],GOLD,8), ell((.36,1.36,.18),(.06,.09,.05),GOLD)],'curt'))
# globe: noise land
gl = ell((0,0,0),(1,1,1),SEA,sub=5); gl.data.materials.append(LAND)
bm = __import__('bmesh').new(); bm.from_mesh(gl.data)
for f in bm.faces:
    c = f.calc_center_median(); k = noise.noise(c*1.5+Vector((3.1,1.2,.4)))+.5*noise.noise(c*3.2)
    if k > .1 and abs(c.z) < .92: f.material_index = 1
lv = {v for f in bm.faces if f.material_index==1 for v in f.verts}
for v in lv: v.co *= 1.02
bm.to_mesh(gl.data); bm.free(); OUT.append(join([gl],'globe'))
OUT.append(join([tube([(0,1.18*math.cos(a),1.18*math.sin(a)) for a in [PI*i/30 for i in range(31)]],[.035]*31,BRS,10), tube([(0,1.18,0),(0,-1.18,0)],[.025,.025],BRS,8), lathe([(.001,-1.7),(.6,-1.7),(.62,-1.62),(.2,-1.5),(.07,-1.35),(.07,-1.15),(.001,-1.15)],WAL2,n=40), hring((0,-1.62,0),.6,.025,GOLD,40)],'gstand'))
exec(src.split('# ---------- bake occlusion ----------')[1].replace("('glow', 'paper')", "('lamp',)"))
