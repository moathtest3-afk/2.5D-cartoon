# شخصيات «مكعّبات»: قطع الجسم والشعر والملابس والأغراض -> web/models/fig.glb   (python3 blender/fig.py)
# كل قطعة أصلها عند مفصلها، والخامات أسماء خانات (skin/main/second/hair/dark/...) تتلوّن بـ fig.js
import bpy, math, random, sys, os
from mathutils import Vector, Matrix, Euler
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=bpy.context
def M(n):
    m=bpy.data.materials.get(n) or bpy.data.materials.new(n); return m
def act(o): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); C.view_layer.objects.active=o
def ap(o): act(o); bpy.ops.object.convert(target='MESH'); return C.view_layer.objects.active
# rounded box: size x,y(depth),z(height), centre c, taper = top/bottom scale
def rb(w,d,h,r,c=(0,0,0),mat='main',tt=(1,1),tb=(1,1),seg=5,rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1); o=C.object; o.scale=(w,d,h); bpy.ops.object.transform_apply(scale=True)
    b=o.modifiers.new('b','BEVEL'); b.width=min(r,w/2*.99,d/2*.99,h/2*.99); b.segments=seg; o=ap(o)
    for v in o.data.vertices:
        t=v.co.z/h+.5; sx=tb[0]+(tt[0]-tb[0])*t; sy=tb[1]+(tt[1]-tb[1])*t; v.co.x*=sx; v.co.y*=sy
    if rot: o.data.transform(Euler(rot).to_matrix().to_4x4())
    o.data.transform(Matrix.Translation(c)); o.data.materials.append(M(mat)); fin(o); return o
def fin(o):
    for p in o.data.polygons: p.use_smooth=True
def sp(r,c=(0,0,0),s=(1,1,1),mat='main',rot=None,seg=20):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=seg,ring_count=seg//2+2); o=C.object; o.data.transform(Matrix.Diagonal((*s,1)))
    if rot: o.data.transform(Euler(rot).to_matrix().to_4x4())
    o.data.transform(Matrix.Translation(c)); o.data.materials.append(M(mat)); fin(o); return o
def cy(r,h,c=(0,0,0),mat='main',r2=None,rot=None,n=24,bev=.006):
    bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r if r2 is None else r2,depth=h,vertices=n); o=C.object
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2; b.limit_method='ANGLE'; o=ap(o)
    if rot: o.data.transform(Euler(rot).to_matrix().to_4x4())
    o.data.transform(Matrix.Translation(c)); o.data.materials.append(M(mat)); fin(o); return o
def tor(R,r,c=(0,0,0),mat='main',rot=None,s=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=36,minor_segments=10); o=C.object; o.data.transform(Matrix.Diagonal((*s,1)))
    if rot: o.data.transform(Euler(rot).to_matrix().to_4x4())
    o.data.transform(Matrix.Translation(c)); o.data.materials.append(M(mat)); fin(o); return o
def tube(pts,r,mat='main',r2=None,res=4):
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; sp_=cu.splines.new('BEZIER'); sp_.bezier_points.add(len(pts)-1)
    for i,(b,p) in enumerate(zip(sp_.bezier_points,pts)): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'; b.radius=1 if r2 is None else (1+(r2/r-1)*i/(len(pts)-1))
    cu.bevel_depth=r; cu.bevel_resolution=res; cu.use_fill_caps=True; cu.resolution_u=8; o=bpy.data.objects.new('t',cu); S.collection.objects.link(o); o=ap(o); o.data.materials.clear(); o.data.materials.append(M(mat)); fin(o); return o
def join(n,os_):
    act(os_[0]); [o.select_set(True) for o in os_]
    if len(os_)>1: bpy.ops.object.join()
    o=C.object; o.name=n; o.data.name=n; OUT.append(o); return o
def blob(n,os_,mat,vox=.014,it=5,keep=.35):   # sculpted: union + smooth
    act(os_[0]); [o.select_set(True) for o in os_]; bpy.ops.object.join(); o=C.object
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; s=o.modifiers.new('s','SMOOTH'); s.iterations=it; s.factor=.5
    d=o.modifiers.new('d','DECIMATE'); d.ratio=keep; o=ap(o); o.data.materials.clear(); o.data.materials.append(M(mat)); fin(o); o.name=n; o.data.name=n; OUT.append(o); return o
OUT=[]
# ---- body (front = -Y, so glTF front = +Z)
HW,HH,HD=.50,.47,.45
head=join('head',[rb(HW,HD,HH,.135,(0,0,HH/2),'skin',tt=(.97,.97),tb=(.95,.95),seg=7)]+[sp(.055,(s*HW*.5,.01,HH*.47),(.55,.8,1.1),'skin') for s in(-1,1)]+[sp(.034,(0,-HD*.5-.006,HH*.44),(1,.9,.85),'skin')])
# face decal follows the head surface
def decal():
    bm=[];n=16;fs=[];uv=[]
    dg=C.evaluated_depsgraph_get(); hd=bpy.data.objects['head']
    for j in range(n+1):
        for i in range(n+1):
            u,v=i/n,j/n; x=(u-.5)*.44; z=.03+v*.40; ok,loc,nor,_=hd.ray_cast(Vector((x if abs(x)>.045 or abs(z-HH*.44)>.045 else .046*(1 if x>=0 else -1),-1,z)),Vector((0,1,0)))
            bm.append((x,loc.y-.0035,z)); uv.append((u,v))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1))
    me=bpy.data.meshes.new('face'); me.from_pydata(bm,[],fs); l=me.uv_layers.new()
    for lp in me.loops: l.data[lp.index].uv=uv[lp.vertex_index]
    o=bpy.data.objects.new('face',me); S.collection.objects.link(o); me.materials.append(M('face')); fin(o); OUT.append(o)
decal()
TH=.52
join('neck',[cy(.085,.12,(0,0,.02),'skin')])
join('torso',[rb(.44,.27,TH,.085,(0,0,TH/2),'main',tt=(1,.95),tb=(.86,.95),seg=6),rb(.37,.255,.12,.05,(0,0,.02),'second',seg=4),tor(.10,.02,(0,-.005,TH-.004),'trim',s=(1,.9,1))])
join('torso_f',[rb(.38,.24,TH,.085,(0,0,TH/2),'main',tt=(1,.95),tb=(.84,.98),seg=6),rb(.33,.235,.12,.05,(0,0,.02),'second',seg=4),tor(.095,.018,(0,-.005,TH-.004),'trim',s=(1,.9,1))])
join('uarm',[rb(.135,.145,.30,.062,(0,0,-.115),'main',tt=(1.05,1.05),tb=(.95,.95))])
join('farm',[rb(.125,.13,.25,.058,(0,0,-.095),'main',tb=(.95,.95)),tor(.056,.014,(0,0,-.20),'trim')])
join('farm_s',[rb(.115,.12,.25,.055,(0,0,-.095),'skin',tb=(.92,.92))])
def hand(n,s): join(n,[rb(.115,.085,.13,.042,(0,0,-.055),'skin'),rb(.045,.05,.085,.022,(s*.058,-.022,-.045),'skin',rot=None),])
hand('handL',-1); hand('handR',1)
join('thigh',[rb(.165,.175,.34,.07,(0,0,-.13),'pants')])
join('shin',[rb(.155,.165,.33,.06,(0,0,-.13),'pants',tb=(1.02,1.02))])
join('shin_s',[rb(.135,.145,.33,.06,(0,0,-.13),'skin',tb=(.9,.9)),rb(.14,.15,.09,.04,(0,0,-.25),'sock')])
join('shoe',[rb(.17,.29,.12,.055,(0,-.05,.012),'shoe',tt=(.86,.82)),rb(.18,.30,.045,.02,(0,-.05,-.035),'sole')])
# ---- clothes on the torso
join('hoodie',[tube([(-.15,-.05,TH-.01),(-.17,.08,TH-.02),(0,.17,TH-.06),(.17,.08,TH-.02),(.15,-.05,TH-.01),(0,-.13,TH-.03),(-.15,-.05,TH-.01)],.045,'main'),rb(.26,.06,.15,.03,(0,-.125,.15),'dark2'),tube([(-.05,-.15,TH-.04),(-.055,-.16,TH-.17)],.008,'trim'),tube([(.05,-.15,TH-.04),(.055,-.16,TH-.15)],.008,'trim')])
def skirt(n,h,w0,w1,d0,d1,mat,split=0,thick=.03):
    bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=1,depth=1,end_fill_type='NOTHING'); o=C.object
    for v in o.data.vertices:
        t=.5-v.co.z; a=math.atan2(v.co.y,v.co.x); e=2/3.2; cx,sy=math.cos(a),math.sin(a); w=(w0+(w1-w0)*t)/2; d=(d0+(d1-d0)*t)/2
        v.co=(math.copysign(abs(cx)**e,cx)*w,math.copysign(abs(sy)**e,sy)*d,-t*h)
    if split:
        import bmesh; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b,geom=[f for f in b.faces if f.calc_center_median().y<0 and abs(f.calc_center_median().x)<.03],context='FACES'); b.to_mesh(o.data)
    sb=o.modifiers.new('s','SUBSURF'); sb.levels=1; so=o.modifiers.new('t','SOLIDIFY'); so.thickness=thick; so.offset=1; o=ap(o); o.data.materials.append(M(mat)); fin(o); return o
join('coat',[rb(.47,.30,TH*.98,.09,(0,0,TH/2+.0),'coat',tt=(1,.95),tb=(.92,.98),seg=6),rb(.10,.03,.40,.012,(-.0,-.150,TH*.55),'coat2'),rb(.10,.05,.17,.02,(-.085,-.135,TH-.10),'coat2',rot=(0,0,0)),rb(.10,.05,.17,.02,(.085,-.135,TH-.10),'coat2')]+[sp(.016,(.03,-.168,z),(1,.5,1),'btn') for z in(.12,.23,.34)])
o=skirt('coatS',.40,.45,.56,.30,.42,'coat',1); join('coatS',[o])
o=skirt('dressS',.42,.36,.60,.25,.48,'main'); join('dressS',[o])
o=skirt('robeS',.66,.38,.62,.27,.46,'main'); join('robeS',[o])
join('suit',[rb(.465,.295,TH*.98,.09,(0,0,TH/2),'coat',tt=(1,.95),tb=(.92,.98),seg=6),rb(.13,.03,.30,.012,(0,-.140,TH-.15),'white',tt=(1.2,1),tb=(.3,1)),rb(.045,.03,.26,.012,(0,-.156,TH-.17),'tie'),rb(.055,.035,.05,.015,(0,-.158,TH-.04),'tie')]+[sp(.014,(0,-.155,z),(1,.5,1),'btn') for z in(.10,.18)])
join('buttons',[sp(.014,(0,-.137,z),(1,.5,1),'btn') for z in(.10,.21,.32,.43)]+[rb(.035,.012,.44,.006,(0,-.133,.27),'trim')])
join('stripes',[rb(.445*f,.278,.045,.02,(0,0,z),'trim') for z,f in((.17,.93),(.29,.965),(.41,.99))])
join('vest',[rb(.46,.29,TH*.86,.085,(0,.002,TH/2-.02),'coat',tt=(1,.95),tb=(.90,.97),seg=6)]+[rb(.466,.296,.045,.02,(0,.002,z),'glow') for z in(.15,.29)])
join('pack',[rb(.30,.16,.36,.06,(0,.21,.28),'coat'),rb(.22,.06,.16,.03,(0,.30,.20),'coat2')]+[tube([(s*.13,.13,.46),(s*.14,.0,TH+.01),(s*.14,-.14,.42),(s*.15,-.1,.2),(s*.14,.13,.15)],.02,'coat2') for s in(-1,1)])
join('tiebow',[rb(.10,.04,.075,.02,(-.055,-.15,TH-.03),'tie',rot=None),rb(.10,.04,.075,.02,(.055,-.15,TH-.03),'tie'),sp(.024,(0,-.16,TH-.03),(1,1,1),'tie')])
join('apron',[rb(.30,.03,.52,.012,(0,-.137,.18),'white')])
# ---- hair (head space, z from chin)
def shell(top=.10,back=.30,side=.24,w=.545,front=.055):
    h=HH; L=[rb(w,HD*1.09,.16+top*.2,.10,(0,.006,h-.03),'hair'),rb(w,.17,back,.07,(0,HD*.5-.05,h-back/2+.02),'hair')]
    for s in(-1,1): L.append(rb(.07,.26,side,.03,(s*w*.475,.09,h-side/2+.01),'hair'))
    return L
def tuft(p,d,l,r,k=.35):   # tapered lock from p towards d
    p=Vector(p);d=Vector(d).normalized();q=p+d*l*.5+Vector((0,0,1))*l*k*.3
    return tube([p,q,p+d*l],r,'hair',r*.18,3)
R=random.Random(4)
blob('h_boy',shell(back=.26,side=.17)+[tuft((x,-.17,HH+.03),(x*1.5+.25,-1,-.55),.17,.062) for x in(-.19,-.10,0,.10,.18)]+[tuft((x,y,HH+.02),(x*1.2+R.uniform(-.3,.3),y*.8-.1,.75),.15,.062) for x in(-.17,-.05,.08,.19) for y in(-.10,.04,.16)]+[tuft((s*.24,.04,HH-.03),(s*.9,-.1,-.15),.10,.05) for s in(-1,1)],'hair')
blob('h_curly',shell(back=.24,side=.14)+[sp(R.uniform(.06,.082),(R.uniform(-.22,.22),R.uniform(-.21,.21),HH+R.uniform(.0,.06)),mat='hair',seg=12) for _ in range(38)]+[sp(.062,(x,-.215,HH-.015),mat='hair',seg=12) for x in(-.2,-.12,-.04,.04,.12,.2)],'hair',it=4)
blob('h_short',shell(back=.24,side=.15,top=.0)+[tuft((.13-i*.075,-.16,HH+.035),(-.9,-.55,-.02),.20,.055) for i in range(4)]+[tuft((x,.0,HH+.035),(-.6,-.4,.12),.17,.06) for x in(-.05,.08,.2)],'hair')
blob('h_girl',shell(back=.34,side=.30)+[tuft((x,-.17,HH+.03),(x*.5,-1,-1.0),.15,.058,.8) for x in(-.2,-.12,-.04,.04,.12,.2)]+[o for s in(-1,1) for o in(sp(.055,(s*.29,.07,HH-.13),mat='hair'),tube([(s*.29,.07,HH-.13),(s*.40,.08,HH-.20),(s*.41,.05,HH-.36),(s*.37,.02,HH-.47)],.066,'hair',.022))],'hair')
join('h_girl_t',[tor(.045,.018,(s*.305,.07,HH-.135),'trim',rot=(0,math.pi/2*.8,0)) for s in(-1,1)])
blob('h_mom',shell(back=.44,side=.42,w=.56)+[tuft((.10,-.16,HH+.04),(-1,-.55,-.45),.30,.066,.5),tuft((.11,-.15,HH+.04),(.75,-.7,-.7),.20,.066,.5),tuft((.05,-.17,HH+.03),(-.8,-.75,-.25),.24,.06)]+[tube([(s*.255,-.02,HH-.08),(s*.29,-.03,HH-.27),(s*.27,-.07,HH-.44),(s*.30,-.09,HH-.56)],.068,'hair',.028) for s in(-1,1)]+[tube([(x,.21,HH-.1),(x*1.1,.25,HH-.35),(x,.23,HH-.58)],.075,'hair',.04) for x in(-.2,-.07,.07,.2)],'hair')
blob('h_pony',shell(back=.28,side=.22)+[tuft((.12-i*.08,-.16,HH+.035),(-.8,-.8,-.35),.20,.055) for i in range(4)]+[sp(.06,(0,.26,HH-.02),mat='hair'),tube([(0,.26,HH-.01),(0,.37,HH-.03),(.02,.40,HH-.20),(-.01,.35,HH-.42)],.085,'hair',.02)],'hair')
join('h_pony_t',[tor(.055,.02,(0,.275,HH-.015),'trim',rot=(math.pi/2*.85,0,0))])
blob('h_bun',shell(back=.30,side=.20,top=.02)+[sp(.115,(0,.17,HH+.11),(1,1,.85),'hair')]+[tuft((s*.02,-.17,HH+.03),(s,-.4,-.35),.23,.055) for s in(-1,1)],'hair')
blob('h_bald',[rb(.55,.17,.17,.06,(0,HD*.5-.05,HH*.50),'hair')]+[rb(.07,.28,.16,.03,(s*.258,.09,HH*.52),'hair') for s in(-1,1)],'hair')
blob('beard',[rb(.44,.12,.13,.05,(0,-HD*.5+.03,.035),'hair')]+[rb(.06,.2,.24,.03,(s*.245,-.10,.13),'hair') for s in(-1,1)]+[tuft((x,-.20,.03),(x*.6,-.5,-1),.10,.05) for x in(-.13,-.05,.05,.13)],'hair')
blob('stache',[tube([(0,-.232,.155),(s*.07,-.232,.150),(s*.13,-.212,.125)],.026,'hair',.008) for s in(-1,1)],'hair',vox=.008,it=3)
# scarf round the head (شيلة)
def scarf():
    o=rb(.565,.50,.56,.15,(0,.012,HH/2-.005),'coat',seg=7); c=rb(.40,.3,.40,.14,(0,-.24,HH*.50),'coat',seg=6); b=o.modifiers.new('b','BOOLEAN'); b.object=c; b.operation='DIFFERENCE'; o2=ap(o); bpy.data.objects.remove(c); o=o2
    return blob('scarf',[o,rb(.50,.40,.14,.06,(0,.01,-.045),'coat',tt=(.8,.8),tb=(1.15,1.05)),tube([(.16,-.17,-.02),(.10,-.20,-.10),(.13,-.19,-.26)],.06,'coat',.045)],'coat',vox=.013,it=4)
scarf()
join('glasses',[tor(.072,.011,(s*.098,-.247,HH*.50),'dark',rot=(math.pi/2,0,0)) for s in(-1,1)]+[rb(.05,.014,.014,.005,(0,-.25,HH*.51),'dark')]+[rb(.012,.24,.014,.005,(s*.262,-.13,HH*.51),'dark') for s in(-1,1)])
join('cap',[rb(.55,.50,.18,.085,(0,.0,HH-.005),'coat',tt=(.86,.86)),rb(.40,.24,.035,.017,(0,-.30,HH-.075),'coat2',tt=(1,1)),sp(.02,(0,0,HH+.09),mat='coat2')])
join('beanie',[rb(.555,.505,.24,.11,(0,.0,HH+.0),'coat',tt=(.82,.82)),rb(.575,.525,.09,.04,(0,.0,HH-.09),'coat2'),sp(.06,(0,0,HH+.14),mat='coat2')])
join('hood',[]) if 0 else None
def hoodup():
    o=rb(.60,.54,.60,.17,(0,.02,HH/2-.0),'coat',seg=7); c=rb(.43,.34,.47,.15,(0,-.26,HH*.50),'coat',seg=6); b=o.modifiers.new('b','BOOLEAN'); b.object=c; b.operation='DIFFERENCE'; o=ap(o); bpy.data.objects.remove(c); blob('hoodup',[o],'coat',vox=.014,it=4)
hoodup()
join('hatmayor',[cy(.36,.03,(0,0,HH-.02),'coat',n=36),cy(.255,.26,(0,0,HH+.12),'coat',r2=.235,n=36),cy(.262,.06,(0,0,HH+.03),'coat2',r2=.258,n=36)])
join('officercap',[rb(.57,.54,.10,.05,(0,.0,HH+.03),'coat',tb=(.94,.94),tt=(1.05,1.05)),rb(.55,.51,.09,.04,(0,0,HH-.05),'coat2'),rb(.38,.18,.03,.014,(0,-.28,HH-.085),'dark'),sp(.03,(0,-.262,HH+.02),(1,.5,1.2),'glow')])
# paper bag (قصة الچيس)
def bag():
    o=rb(.60,.54,.64,.018,(0,.0,HH/2+.015),'coat',tt=(.99,.95),tb=(1.03,1.03),seg=2); act(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.subdivide(number_cuts=5); bpy.ops.object.mode_set(mode='OBJECT')
    from mathutils import noise
    for v in o.data.vertices: n=noise.noise(v.co*7)*.014+noise.noise(v.co*17)*.006; v.co+=v.co.normalized()*n
    for p in o.data.polygons: p.use_smooth=False
    j=[o]
    for s in(-1,1): j.append(cy(.047,.012,(s*.115,-.289,HH*.52),'hole',rot=(math.pi/2,0,0),n=20,bev=.001))
    join('bag',j)
bag()
# ---- hand props (origin = grip)
join('phone',[rb(.085,.016,.165,.012,(0,0,0),'dark'),rb(.074,.006,.145,.003,(0,-.0085,0),'glow')])
join('clipboard',[rb(.26,.018,.34,.01,(0,0,.05),'wood'),rb(.23,.008,.29,.003,(0,-.012,.035),'white'),rb(.09,.03,.035,.01,(0,-.012,.205),'metal')]+[rb(.17,.002,.010,.001,(0,-.017,.12-.045*i),'dark') for i in range(5)])
join('lantern',[tor(.07,.008,(0,0,-.03),'dark',rot=(math.pi/2,0,0)),cy(.085,.03,(0,0,-.115),'dark'),cy(.065,.15,(0,0,-.20),'glow'),cy(.09,.035,(0,0,-.29),'dark')]+[cy(.008,.17,(math.cos(a)*.074,math.sin(a)*.074,-.2),'dark',n=8) for a in(.8,2.36,3.93,5.5)])
join('shovel',[cy(.017,1.0,(0,0,-.1),'wood',n=12),rb(.13,.03,.03,.012,(0,0,.41),'wood'),rb(.21,.03,.27,.03,(0,-.012,-.70),'metal',tb=(.6,1)),cy(.024,.12,(0,0,-.55),'metal',n=12)])
join('cup',[cy(.042,.10,(0,0,0),'white',r2=.052)]);  join('jug',[rb(.15,.13,.22,.05,(0,0,-.13),'glass'),tor(.05,.014,(0,0,-.01),'glass',rot=(math.pi/2,0,0)),cy(.03,.05,(0,0,.0),'coat')])
join('bucket',[cy(.11,.22,(0,0,-.30),'metal',r2=.14),cy(.128,.02,(0,0,-.20),'white'),tube([(-.14,0,-.19),(-.1,0,-.05),(0,0,0),(.1,0,-.05),(.14,0,-.19)],.007,'dark')])
join('brush',[cy(.016,.34,(0,0,.05),'wood',n=12),rb(.13,.05,.05,.012,(0,0,-.12),'metal'),rb(.12,.04,.09,.01,(0,0,-.18),'white')])
join('paper',[rb(.30,.006,.40,.002,(0,0,0),'paper')]);  join('book',[rb(.22,.05,.29,.012,(0,0,0),'coat'),rb(.20,.054,.27,.004,(.008,0,0),'white')])
join('wallet',[rb(.17,.035,.12,.015,(0,0,0),'wood')]);  join('tray',[rb(.42,.28,.02,.01,(0,0,0),'metal')])
blob('blanket',[rb(.34,.16,.28,.06,(0,0,0),'coat'),rb(.30,.2,.14,.06,(.02,-.01,-.09),'coat')],'coat',vox=.016)
join('teddy',[sp(.10,(0,0,0),(1,.85,1.1),'wood'),sp(.085,(0,-.01,.15),mat='wood'),sp(.035,(0,-.085,.135),mat='white')]+[sp(.032,(s*.065,0,.22),mat='wood') for s in(-1,1)]+[sp(.04,(s*.10,-.02,.03),(1,.8,1.4),'wood') for s in(-1,1)]+[sp(.045,(s*.06,-.05,-.10),(1,1.4,.9),'wood') for s in(-1,1)]+[sp(.012,(s*.03,-.088,.17),mat='dark') for s in(-1,1)])
for o in OUT: 
    for s in o.material_slots:
        if s.material is None: s.material=M('main')
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in OUT]
bpy.ops.export_scene.gltf(filepath=os.path.abspath('web/models/fig.glb'),use_selection=True,export_format='GLB',export_materials='EXPORT',export_yup=True,export_texcoords=True)
print(len(OUT),sum(len(o.data.polygons) for o in OUT))
