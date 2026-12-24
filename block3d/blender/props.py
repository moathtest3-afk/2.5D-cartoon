# أغراض كبيرة: سيارة، بطة، جنطة، هاتف... -> web/models/props.glb (نفس خانات الألوان)
import re,os; src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fig.py')).read(); exec(src.split('# ---- body')[0]); PI=math.pi
# سيارة: مقدمتها -Y (يعني +Z بالمتصفح)
join('car',[rb(1.72,3.9,.62,.22,(0,0,.62),'main',tt=(.95,.97),seg=6),rb(1.5,2.1,.62,.24,(0,.25,1.16),'main',tt=(.82,.74),seg=6),rb(1.38,2.16,.40,.12,(0,.25,1.17),'dark',tt=(.88,.80),tb=(1.0,1.02),seg=4),rb(1.56,1.5,.34,.10,(0,.25,1.18),'glass',tt=(.86,.80),seg=4),rb(1.78,.22,.18,.07,(0,-1.92,.46),'metal'),rb(1.78,.22,.18,.07,(0,1.92,.46),'metal'),rb(.7,.06,.16,.03,(0,-1.97,.66),'dark')]+[o for s in(-1,1) for o in(rb(.34,.10,.20,.06,(s*.60,-1.93,.72),'glow'),rb(.30,.08,.16,.05,(s*.62,1.94,.74),'red'),rb(.12,.10,.10,.03,(s*.92,-.62,1.02),'main'),rb(.02,.16,.03,.01,(s*.86,.20,.78),'metal'))]+[o for s in(-1,1) for y in(-1.2,1.22) for o in(cy(.36,.24,(s*.80,y,.36),'dark',rot=(0,PI/2,0),n=28,bev=.05),cy(.20,.26,(s*.81,y,.36),'metal',rot=(0,PI/2,0),n=20,bev=.02))])
join('duck',[sp(.13,(0,0,.10),(1,1.2,.85),'main'),sp(.095,(0,-.06,.25),mat='main'),rb(.08,.09,.03,.014,(0,-.16,.24),'beak'),rb(.05,.1,.05,.02,(0,.16,.16),'main',rot=(.6,0,0))]+[sp(.014,(s*.04,-.143,.28),mat='dark') for s in(-1,1)]+[sp(.06,(s*.12,.02,.12),(.35,1.2,.8),'main') for s in(-1,1)])
join('case',[rb(.62,.22,.46,.05,(0,0,.27),'coat'),rb(.64,.05,.48,.03,(0,0,.27),'coat2'),tube([(-.1,0,.50),(-.09,0,.58),(.09,0,.58),(.1,0,.50)],.016,'dark')])
join('house_sign',[rb(.62,.03,.20,.03,(0,0,0),'wood')])
join('bed',[rb(1.1,2.1,.26,.06,(0,0,.32),'white'),rb(1.16,1.4,.18,.08,(0,-.36,.46),'main'),rb(1.2,.08,.95,.04,(0,1.06,.48),'wood'),rb(1.2,.08,.5,.04,(0,-1.06,.26),'wood'),rb(.62,.36,.16,.07,(0,.78,.50),'white')])
# ---- الطويل (وحش/حارس ~8م): كل قطعة أصلها بالمفصل. الطول للأسفل
def limb(n,L,r0,r1,mat='main',k=.0): join(n,[tube([(0,0,.05),(k*.6,-.02,-L*.33),(k,.03,-L*.66),(0,0,-L)],r0,mat,r1,6),sp(r0*1.12,(0,0,0),mat=mat),sp(r1*1.18,(0,0,-L),mat=mat)])
blob('tl_head',[sp(.40,(0,0,.62),(.86,.92,1.30),'main'),sp(.25,(0,-.05,.24),(.95,.95,1.1),'main'),sp(.12,(0,-.36,.60),(.5,.4,1.6),'main')],'main',vox=.03,it=8)
blob('tl_torso',[sp(.62,(0,0,1.95),(1.15,.62,.75),'main'),sp(.44,(0,.0,1.2),(.95,.62,1.5),'main'),sp(.42,(0,0,.18),(1.05,.7,.8),'main')]+[tube([(s*.05,-.30,1.95-i*.24),(s*.32,-.27,2.02-i*.24),(s*.50,-.06,2.08-i*.24)],.055,'main',.03) for s in(-1,1) for i in range(5)],'main',vox=.035,it=4)
limb('tl_neck',.95,.17,.13); limb('tl_uarm',2.3,.17,.12,k=.05); limb('tl_farm',2.2,.125,.09,k=-.05); limb('tl_thigh',1.95,.24,.16,k=.05); limb('tl_shin',1.95,.165,.10,k=-.05)
blob('tl_hand',[sp(.17,(0,0,-.12),(.95,.55,1.2),'main')]+[tube([(x*.6,0,-.2),(x*1.2,-.06,-.52),(x*1.35,-.02,-.86),(x*1.2,.10,-1.10)],.05,'main',.022) for x in(-.16,-.055,.055,.16)]+[tube([(.13,0,-.08),(.32,-.08,-.24),(.36,-.05,-.5)],.05,'main',.024)],'main',vox=.022,it=3)
blob('tl_foot',[sp(.20,(0,-.16,-.02),(.85,1.7,.55),'main')]+[tube([(x,-.3,-.03),(x*1.4,-.62,-.05)],.06,'main',.035) for x in(-.1,0,.1)],'main',vox=.03,it=3)
join('foldbag',[rb(.30,.035,.36,.008,(0,0,.0),'coat'),rb(.302,.04,.05,.006,(0,-.002,.13),'coat2'),rb(.004,.038,.34,.001,(-.07,0,0),'coat2'),rb(.004,.038,.34,.001,(.07,0,0),'coat2')])
join('groc',[rb(.30,.20,.38,.02,(0,0,.19),'coat'),sp(.075,(-.07,0,.42),mat='red'),sp(.07,(.07,.02,.43),mat='leaf'),tube([(.0,.04,.36),(.03,.05,.62)],.035,'wood')])
join('ball',[sp(.14,(0,0,0),mat='white')]+[sp(.05,tuple(v*.105 for v in p),mat='dark',seg=8) for p in((0,0,1),(0,0,-1),(.89,0,.45),(-.89,0,-.45),(.28,.85,.45),(-.28,-.85,-.45),(-.72,.53,.45),(.72,-.53,-.45),(-.72,-.53,.45),(.72,.53,-.45))])
join('rock',[]) if 0 else blob('rock',[sp(.16,(0,0,.12),(1.2,1,.8),'main'),sp(.12,(.1,.03,.1),(1,1,.8),'main')],'main',vox=.02,it=2,keep=.12)
join('chest',[rb(.60,.36,.30,.03,(0,0,.15),'wood'),rb(.64,.40,.05,.02,(0,0,.05),'metal'),rb(.10,.04,.12,.02,(0,-.19,.25),'glow')]); join('chestlid',[rb(.62,.38,.12,.05,(0,0,.06),'wood'),rb(.10,.40,.13,.02,(0,0,.06),'metal')])
join('barrier',[rb(2.2,.08,.26,.03,(0,0,.85),'white')]+[rb(.24,.09,.27,.01,(-.9+i*.45,0,.85),'red',rot=None) for i in range(5)]+[rb(.10,.5,.08,.02,(x,0,.04),'dark') for x in(-.85,.85)]+[rb(.08,.08,.75,.02,(x,0,.4),'white') for x in(-.85,.85)])
# ---- العملاق الطيب (نفس مفاصل الطويل بس ضخم وحجري) gi_*
blob('gi_torso',[sp(.98,(0,.02,1.72),(1.18,.86,.80),'main'),sp(.92,(0,-.04,.95),(1.05,.92,.95),'main'),sp(.72,(0,0,.15),(1.12,.95,.75),'main')]+[sp(.30,(s*(.72+.12*i),.10,2.12-i*.18),(1.2,1,.8),'main') for s in(-1,1) for i in range(3)]+[sp(.20,(s*.35,-.78,1.55-.5*i),(1.5,.5,1.2),'main') for s in(-1,1) for i in range(2)],'main',vox=.05,it=3)
blob('gi_head',[sp(.62,(0,0,.52),(1.12,1.0,1.0),'main'),sp(.40,(0,-.18,.20),(1.25,.9,.75),'main'),sp(.20,(-.28,-.50,.80),(1.5,.6,.55),'main'),sp(.20,(.28,-.50,.80),(1.5,.6,.55),'main'),sp(.12,(0,-.62,.50),(1,.8,1.2),'main'),sp(.16,(-.70,.02,.52),(.6,.9,1.3),'main'),sp(.16,(.70,.02,.52),(.6,.9,1.3),'main')],'main',vox=.035,it=3)
def glimb(n,L,r0,r1): blob(n,[tube([(0,0,.05),(0,-.02,-L*.33),(0,.03,-L*.66),(0,0,-L)],r0,'main',r1,8),sp(r0*1.18,(0,0,0),mat='main'),sp(r1*1.22,(0,0,-L),mat='main'),sp(r0*.8,(r0*.5,-.05,-L*.45),(1,1,1.6),'main')],'main',vox=.045,it=3)
glimb('gi_uarm',2.3,.34,.27); glimb('gi_farm',2.2,.31,.36); glimb('gi_thigh',1.95,.46,.36); glimb('gi_shin',1.95,.37,.43); limb('gi_neck',.95,.40,.40)
blob('gi_hand',[sp(.40,(0,0,-.20),(1.1,.62,1.05),'main')]+[tube([(x*.8,0,-.35),(x*1.15,-.10,-.72),(x*1.1,-.22,-1.02)],.145,'main',.12) for x in(-.34,-.11,.12,.34)]+[tube([(.32,-.02,-.05),(.56,-.16,-.30),(.52,-.28,-.56)],.14,'main',.11)],'main',vox=.035,it=3)
blob('gi_foot',[sp(.46,(0,-.20,.02),(.98,1.45,.52),'main')]+[sp(.17,(x,-.80,-.05),(1,1,.8),'main') for x in(-.30,-.0,.30)],'main',vox=.045,it=3)
# ---- الوحش الاسود: جسم بلا عيون، حلگ بس
import random as _r; _r.seed(4)
blob('mo_body',[sp(1.5,(0,0,0),(1,1.25,.86),'main'),sp(1.05,(0,1.25,.35),(1,1.2,.9),'main'),sp(1.1,(0,-.85,.0),(1.05,.8,1.0),'main')]+[sp(_r.uniform(.25,.5),(_r.uniform(-1.1,1.1),_r.uniform(-.6,2.0),_r.uniform(.4,1.2)),mat='main') for _ in range(16)]+[tube([(x,y,.9),(x*1.15,y+.12,1.6),(x*1.2,y+.45,2.1)],.20,'main',.02) for x,y in((-.6,0),(.6,.1),(0,.6),(-.5,1.2),(.5,1.3),(0,1.9),(0,-.3))],'main',vox=.06,it=3)
glimb('mo_leg1',2.0,.30,.20)
blob('mo_leg2',[tube([(0,0,.05),(0,.03,-.9),(0,-.02,-1.9),(0,0,-2.9)],.24,'main',.05,8),sp(.27,(0,0,0),mat='main')],'main',vox=.04,it=2)
join('mo_maw',[tube([(math.cos(a*.3927)*.78,0,math.sin(a*.3927)*.70) for a in range(17)],.17,'red',.17,8)]+[sp(.72,(0,.22,0),(1,.35,.9),'dark')])
join('mo_tooth',[tube([(0,0,0),(0,-.05,-.18),(0,.02,-.40)],.085,'white',.008,8)])
# ---- مروحية، كشاف، رافعة
join('heli',[rb(1.5,2.7,1.45,.55,(0,-.2,0),'main',seg=6),rb(1.36,1.3,1.0,.40,(0,-1.0,.10),'glass',seg=5),rb(.34,3.0,.36,.12,(0,2.4,.35),'main'),rb(.10,.7,1.1,.04,(0,3.8,.75),'main'),rb(1.1,.4,.08,.03,(0,3.6,.40),'main'),rb(.3,.5,.4,.1,(0,-.1,.90),'dark'),rb(1.52,2.0,.16,.05,(0,.0,-.30),'white')]+[tube([(s*.75,-1.6,-1.05),(s*.75,1.2,-1.05)],.06,'dark') for s in(-1,1)]+[tube([(s*.5,y,-.6),(s*.75,y,-1.05)],.045,'dark') for s in(-1,1) for y in(-.8,.6)]+[sp(.12,(0,-1.75,-.45),mat='glow')])
join('rotor',[rb(7.4,.26,.05,.02,(0,0,0),'dark'),rb(.26,7.4,.05,.02,(0,0,0),'dark'),sp(.18,(0,0,0),mat='dark')])
join('kashaf',[rb(.22,.22,7.0,.03,(0,0,3.5),'metal')]+[rb(1.0,.08,.08,.02,(0,0,1.2+i*1.6),'metal') for i in range(3)]+[rb(2.6,.55,1.7,.10,(0,-.1,7.6),'dark')]+[sp(.36,(-.8+i*.8,-.36,7.25+j*.72),(1,.35,1),'glow') for i in range(3) for j in range(2)]+[rb(1.3,1.3,.3,.06,(0,0,.15),'metal')])
join('crane',[rb(2.2,3.4,.9,.15,(0,0,1.0),'main'),rb(1.2,1.2,1.2,.15,(-.4,-.9,2.0),'main'),rb(1.0,.3,.6,.06,(-.4,-1.5,2.1),'glass')]+[rb(.5,.9,.9,.3,(s*1.0,y,.45),'dark') for s in(-1,1) for y in(-1.1,1.1)]+[tube([(.5,.8,1.5),(.5,-2.5,9.5)],.22,'main',.14),tube([(.5,-2.5,9.5),(.5,-2.5,7.2)],.04,'dark'),sp(.18,(.5,-2.5,7.1),mat='metal')])
join('lever',[rb(.10,.10,.62,.03,(0,0,.31),'metal'),sp(.10,(0,0,.66),mat='red')])
# ---- مخلوق الورق (نفس مفاصل الطويل، كله ورق مدعبل وملصقات) wr_*
from mathutils import noise as _nz
_q=random.Random(23)
def flat(o):
    for p in o.data.polygons: p.use_smooth=False
    return o
def crump(r,c=(0,0,0),s=(1,1,1),mat='main',k=.22,n=3):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=r,subdivisions=n); o=C.object; q=_q.random()*50
    for v in o.data.vertices: d=v.co.normalized(); v.co*=1+k*_nz.noise(d*2.6+Vector((q,q,q)))+k*.6*abs(_nz.noise(d*6+Vector((q,0,q))))
    o.data.transform(Matrix.Diagonal((*s,1))); o.data.transform(Matrix.Translation(c)); o.data.materials.append(M(mat)); return flat(o)
def sheet(w,h,c,rot,mat='main',b=.12): # ورقة مثنية شوية
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=4,y_subdivisions=4,size=1); o=C.object; q=_q.random()*9
    for v in o.data.vertices: x,y=v.co.x,v.co.y; v.co=Vector((x*w,y*h,b*math.sin(x*2.4+q)*math.cos(y*2+q)*max(w,h)))
    m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.012; o=ap(o); o.data.transform(Euler(rot).to_matrix().to_4x4()); o.data.transform(Matrix.Translation(c)); o.data.materials.append(M(mat)); return flat(o)
_mt=lambda:_q.choice(['main','main','main','second','second','red'])
def around(n,L,r0,r1,w,h,z0=0): # أوراق ملفوفة حوالين طرف
    O=[]
    for i in range(n):
        t=(i+.5)/n; z=z0-L*t; r=r0+(r1-r0)*t; a=_q.uniform(0,2*PI); O.append(sheet(w*_q.uniform(.7,1.2),h*_q.uniform(.7,1.2),(math.cos(a)*r,math.sin(a)*r,z),(PI/2+_q.uniform(-.35,.15),_q.uniform(-.3,.3),a+PI/2+_q.uniform(-.3,.3)),_mt()))
    return O
def wlimb(n,L,r0,r1,k): join(n,[crump(r0*1.3,(0,0,0),(1,1,1))]+[crump(r0+(r1-r0)*t,(_q.uniform(-.05,.05),_q.uniform(-.05,.05),-L*t),(1,1,1.7),n=2) for t in(.18,.38,.58,.78,.97)]+around(k,L,r0*1.05,r1*1.05,.46,.62))
join('wr_torso',[crump(.92,(0,.02,1.72),(1.05,.72,.82)),crump(.80,(0,0,.95),(1,.74,1)),crump(.62,(0,0,.18),(1.1,.8,.8))]+around(46,2.3,.62,.92,.62,.84,2.4)[::-1]+[sheet(.7,1.0,(_q.uniform(-.8,.8),.55,_q.uniform(.3,2.2)),(1.1,_q.uniform(-.5,.5),0),_mt(),.2) for _ in range(8)])
join('wr_head',[crump(.62,(0,.10,.55),(1.02,.72,1.18))]+[sheet(.40,.55,(math.cos(a)*.62,.12+_q.uniform(-.1,.2),.55+math.sin(a)*.74),(PI/2+_q.uniform(-.3,.3),0,_q.uniform(-.4,.4)),_mt(),.25) for a in [i/13*2*PI for i in range(13)]]+[sheet(.36,.5,(_q.uniform(-.45,.45),.5,_q.uniform(.1,1.1)),(PI/2-.3,_q.uniform(-.5,.5),PI),_mt()) for _ in range(9)])
join('wr_plate',[sheet(1.02,1.36,(0,0,0),(PI/2,0,0),'white',.03)])
wlimb('wr_uarm',2.3,.24,.18,14); wlimb('wr_farm',2.2,.19,.16,14); wlimb('wr_thigh',1.95,.34,.26,14); wlimb('wr_shin',1.95,.26,.24,13); wlimb('wr_neck',.95,.22,.20,5)
join('wr_hand',[crump(.27,(0,0,-.14),(1.1,.6,1.1))]+[sheet(.13,.72,(x*1.5,-.04,-.66),(PI/2-.12,0,x*.5),'main',.12) for x in(-.18,-.06,.06,.18)]+[sheet(.12,.42,(.38,-.05,-.30),(PI/2,.6,.2),'second',.1),sheet(.42,.5,(0,.10,-.10),(PI/2+.2,0,0),'second')])
join('wr_foot',[crump(.34,(0,-.16,-.02),(1,1.5,.5))]+[sheet(.40,.62,(_q.uniform(-.2,.2),-.3+i*.14,.06),(_q.uniform(-.3,.3),_q.uniform(-.3,.3),_q.uniform(-.6,.6)),_mt()) for i in range(5)])
# ---- سيارة الزبالة: مقدمتها -Y
join('zbala',[rb(2.1,1.7,1.55,.24,(0,-2.2,1.35),'main',tt=(.94,.90),seg=5),rb(1.8,.12,.72,.05,(0,-3.02,1.62),'glass'),rb(2.16,.9,.62,.05,(0,-2.15,1.62),'glass'),rb(2.2,1.75,.30,.08,(0,-2.2,.62),'dark'),rb(2.3,.20,.26,.06,(0,-3.10,.60),'metal'),rb(1.3,.10,.36,.05,(0,-3.08,1.02),'dark'),
 rb(2.35,3.9,2.05,.22,(0,.75,1.85),'second',seg=5),rb(2.42,.16,2.1,.05,(0,-.35,1.85),'main'),rb(2.42,.16,2.1,.05,(0,1.05,1.85),'main'),rb(2.2,.9,1.7,.18,(0,2.95,1.55),'main',tt=(1,.6)),rb(1.9,.10,.9,.04,(0,3.36,1.25),'dark'),rb(1.9,5.6,.22,.05,(0,.1,.72),'dark')]+[rb(.32,.12,.24,.07,(s*.78,-3.08,1.0),'glow') for s in(-1,1)]+[rb(.22,.08,.18,.04,(s*.95,3.42,.80),'red') for s in(-1,1)]+[cy(.46,.36,(s*1.0,y,.46),'dark',rot=(0,PI/2,0)) for s in(-1,1) for y in(-2.1,1.0,2.05)]+[cy(.22,.40,(s*1.0,y,.46),'metal',rot=(0,PI/2,0)) for s in(-1,1) for y in(-2.1,1.0,2.05)]+[sp(.13,(0,-2.2,2.24),mat='glow')]+[tube([(s*1.12,-2.8,1.6),(s*1.36,-2.95,1.7)],.03,'dark') for s in(-1,1)]+[rb(.08,.16,.34,.03,(s*1.38,-2.95,1.72),'metal') for s in(-1,1)]+[crump(.34,(-.5,2.9,2.55),mat='dark'),crump(.30,(.3,2.8,2.5),mat='dark')])
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in OUT]
bpy.ops.export_scene.gltf(filepath=os.path.abspath('web/models/props.glb'),use_selection=True,export_format='GLB',export_yup=True)
print(len(OUT))
