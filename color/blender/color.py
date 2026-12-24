# مدينة الألوان: وحش الغيمة (جسم، حلگ، عيون، حواجب)، لهب، برق، قطرة، منقلة وشيش كباب، موبايل -> x/web/models/color.glb
import os; exec(open(os.path.join(os.environ.get('C25D') or os.path.abspath('.'), 'x', 'blender', 'kit.py')).read())
CLD = mat('cld', (172, 176, 190), 0, .95); CLD2 = mat('cld2', (120, 124, 142), 0, .95); MTH = mat('mth', (44, 26, 44), 0, .6); TNG = mat('tng', (170, 92, 112), 0, .5); TTH = mat('tth', (248, 246, 236), 0, .35); EYW = mat('eyw', (252, 252, 250), 0, .25); PUP = mat('pup', (20, 18, 26), 0, .2)
FL1 = mat('fl1', (255, 92, 26), 0, .7); FL2 = mat('fl2', (255, 208, 70), 0, .7); BLT = mat('blt', (255, 226, 60), 0, .5); WTR = mat('wtr', (70, 170, 240), 0, .15); COAL = mat('coal', (60, 40, 38), 0, .9); EMB = mat('emb', (255, 90, 30), 0, .8); MEAT = mat('meat', (150, 78, 46), 0, .7); TOM = mat('tom', (222, 58, 44), 0, .35); PHC = [mat(f'phc{i}', c, 0, .4) for i, c in enumerate([(40,44,60),(200,70,90),(60,130,170)])]; SCR = mat('scr', (150, 240, 160), 0, .3)
def fuse(L, m, vox=.07, it=12, amp=.05):
    bm = bmesh.new()
    for c, r in L:
        q = bmesh.new(); bmesh.ops.create_icosphere(q, subdivisions=4, radius=1); me = bpy.data.meshes.new('q')
        for v in q.verts: v.co = V(v.co.x*r[0]+c[0], v.co.z*r[1]+c[1], v.co.y*r[2]+c[2])
        q.to_mesh(me); q.free(); bm.from_mesh(me)
    me = bpy.data.meshes.new('f'); bm.to_mesh(me); bm.free(); me.materials.append(m); o = bpy.data.objects.new('f', me); S.collection.objects.link(o); bpy.context.view_layer.objects.active = o; o.select_set(True)
    a = o.modifiers.new('r','REMESH'); a.mode = 'VOXEL'; a.voxel_size = vox; b = o.modifiers.new('s','SMOOTH'); b.iterations = it; b.factor = .5; bpy.ops.object.modifier_apply(modifier='r'); bpy.ops.object.modifier_apply(modifier='s'); o.select_set(False)
    if not o.data.materials: o.data.materials.append(m)
    for v in o.data.vertices: v.co += v.normal*amp*(noise.noise(v.co*2.2)+.5*noise.noise(v.co*5))
    for p in o.data.polygons: p.use_smooth = True
    return o
# الجسم: مركزه (0,0,0) وعرضه ~3.6 ، وجهه +z
OUT.append(join([fuse([((0,0,0),(1.25,1.0,.95)),((-1.05,-.15,0),(.8,.72,.72)),((1.05,-.15,0),(.8,.72,.72)),((-.55,.72,-.05),(.72,.66,.66)),((.5,.82,-.05),(.78,.7,.68)),((0,.98,0),(.6,.55,.55)),((-1.55,-.35,0),(.5,.42,.45)),((1.6,-.35,0),(.48,.4,.45)),((-.6,-.72,.05),(.62,.42,.6)),((.55,-.75,.05),(.66,.42,.6)),((0,-.8,.1),(.6,.4,.6)),((-1.15,.4,-.1),(.5,.48,.5)),((1.2,.42,-.1),(.5,.46,.5))],CLD)],'cloud'))
OUT.append(join([fuse([((0,0,0),(.34,.3,.3)),((.3,-.12,0),(.24,.2,.22)),((-.3,-.1,0),(.26,.2,.22))],CLD,.045,6,.02)],'puff'))
# ذيل لولبي تحتها
OUT.append(join([curve([(0,0,0),(.3,-.5,.1),(-.25,-1.0,0),(.2,-1.5,.05),(0,-1.9,0)],.5,.05,CLD2,40,18)],'tail'))
# حلگ: بيضوي غامق وسنون ولسان، محوره (0,0,0)
o = [ell((0,0,0),(.78,.5,.12),MTH,sub=5), ell((0,-.26,.07),(.42,.18,.08),TNG,sub=4)]
for i in range(7): x = -.54+i*.18; y = .5*math.sqrt(max(0,1-(x/.78)**2)); o.append(lathe([(.001,-.24),(.05,-.1),(.085,.02),(.001,.05)],TTH,(x,y-.04,.09),14))
for i in range(5): x = -.4+i*.2; y = -.5*math.sqrt(max(0,1-(x/.78)**2)); o.append(lathe([(.001,-.05),(.075,-.02),(.045,.09),(.001,.2)],TTH,(x,y+.04,.09),14))
OUT.append(join(o,'mouth'))
OUT.append(join([ell((0,0,0),(.27,.31,.17),EYW,sub=4)],'eye')); OUT.append(join([ell((0,0,0),(.115,.13,.06),PUP,sub=4), ell((.04,.055,.05),(.035,.04,.02),EYW,sub=3)],'pup'))
OUT.append(join([curve([(-.36,-.04,0),(0,.05,.06),(.36,-.02,0)],.11,.07,CLD2,16,14)],'brow'))
# لهب ، قطرة ، برق
OUT.append(join([lathe([(.001,-.5),(.24,-.38),(.36,-.12),(.3,.18),(.14,.55),(.001,1.0)],FL1,n=28), lathe([(.001,-.42),(.16,-.32),(.22,-.1),(.16,.14),(.001,.5)],FL2,(0,0,.17),24)],'flame'))
OUT.append(join([lathe([(.001,-.36),(.2,-.3),(.33,-.1),(.29,.12),(.12,.42),(.001,.72)],WTR,n=28)],'drop'))
def poly(P, d, m):
    n = len(P); me = bpy.data.meshes.new('p'); me.from_pydata([tuple(V(x,y,-d)) for x,y in P]+[tuple(V(x,y,d)) for x,y in P],[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]); me.materials.append(m); o = bpy.data.objects.new('p',me); S.collection.objects.link(o); return o
OUT.append(join([poly([(.1,1.0),(-.34,.02),(-.04,.06),(-.22,-.9),(.36,.24),(.06,.2),(.36,.92)],.08,BLT)],'bolt'))
# منقلة وشيش
o = [box((0,.78,0),(1.7,.08,.5),IRON,.02), box((0,.92,.24),(1.7,.3,.04),IRON,.01), box((0,.92,-.24),(1.7,.3,.04),IRON,.01)]+[box((s*.85,.92,0),(.04,.3,.5),IRON,.01) for s in (-1,1)]+[bar((s*.75,0,z*.3),(s*.7,.78,z*.18),.03,IRON,10) for s in (-1,1) for z in (-1,1)]+[rockb((-.72+i*.12,.86+.03*(i%2),(-.1,.05,.12)[i%3]),(.09,.06,.08),EMB if i%2 else COAL,i,.2,2) for i in range(13)]; OUT.append(join(o,'manqal'))
o = [bar((0,0,-.55),(0,0,.5),.012,STEEL,8)]+[ell((0,0,-.3+i*.14),(.065,.06,.075),TOM if i%3==1 else MEAT,sub=3) for i in range(5)]; OUT.append(join(o,'shish'))
for i in range(3): OUT.append(join([box((0,0,0),(.36,.7,.05),PHC[i],.03), box((0,0,.027),(.31,.6,.01),BLK,.008)],f'phone{i}'))
OUT.append(join([box((0,0,0),(.5,.24,.04),BLK,.02), box((.27,0,0),(.05,.1,.04),BLK,.01)],'batt'))
OUT.append(join([lathe([(.001,0),(.34,0),(.36,.04),(.36,.62),(.3,.7),(.3,.76),(.27,.76),(.27,.7),(.33,.6),(.33,.05),(.001,.03)],mat('jarg',(206,232,240),.1,.05),n=48)],'jar')); OUT.append(join([lathe([(.001,.74),(.33,.74),(.34,.78),(.34,.86),(.3,.9),(.001,.9)],BRS,n=40)],'jarlid'))
bake()
