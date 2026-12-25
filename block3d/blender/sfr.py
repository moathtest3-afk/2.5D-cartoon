# مخلوق الهور (جسم جذع نخلة) + چلب + عظام وجمجمة وهيكل + چيس وفلفل وسوط وكرسي -> web/models/sfr.glb
import re,os; src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fig.py')).read(); exec(src.split('# ---- body')[0]); PI=math.pi; R=random.Random(8)
def rot(o,e,c=(0,0,0)): o.data.transform(Euler(e).to_matrix().to_4x4()); o.data.transform(Matrix.Translation(c)); return o
def cone(r1,r2,h,c,mat='main',rt=None,n=10): return cy(r1,h,c,mat,r2=r2,rot=rt,n=n,bev=.004)
# قشر جذع النخلة: حلقات متراكبة وكرب بارز
def bark(L,r0,r1,n,k=0,stub=1.0):
    O=[tube([(0,0,.04),(k*.6,-.02,-L*.33),(k,.03,-L*.66),(0,0,-L)],r0*.9,'dark',r1*.9,5)]
    for i in range(n):
        t=(i+.5)/n; r=r0+(r1-r0)*t; x=k*math.sin(t*PI); O.append(cone(r*.86,r*1.16,L/n*1.35,(x,0,-L*t),'main' if i%3 else 'second',n=9))
        for _ in range(3): a=R.uniform(0,2*PI); O.append(cone(r*.30,r*.10,L/n*1.5,(x+math.cos(a)*r*1.02,math.sin(a)*r*1.02,-L*t+.04),'second',(math.sin(a)*-.35*stub,math.cos(a)*.35*stub,0),5))
    return O
join('sf_uarm',bark(2.3,.17,.12,11,.05)); join('sf_farm',bark(2.2,.13,.09,12,-.05)); join('sf_thigh',bark(1.95,.26,.17,9,.06)); join('sf_shin',bark(1.95,.18,.11,10,-.06)); join('sf_neck',bark(.95,.16,.13,6))
T=[tube([(0,0,0),(0,.06,.8),(0,.02,1.5),(0,-.05,2.2)],.34,'dark',.24,6),sp(.42,(0,0,.10),(1.1,.8,.8),'second')]
for i in range(15): t=i/14; r=.42+.22*math.sin(t*PI*.95)+(.10 if t>.6 else 0); T.append(rb(r*2.0,r*1.35,.21,.08,(0,.03,.08+t*2.0),'main' if i%2 else 'second',tt=(1.12,1.12),tb=(.9,.9),seg=3))
for s in(-1,1):
    for i in range(6): T.append(tube([(s*.04,-.44,1.95-i*.22),(s*.36,-.42,2.03-i*.22),(s*.64,-.08,2.06-i*.22)],.05,'second',.022))
    T.append(sp(.24,(s*.62,0,2.0),(1.1,1,1),'second'))
for _ in range(34): a=R.uniform(0,2*PI); z=R.uniform(.2,2.1); r=.52; T.append(cone(.08,.02,.42,(math.cos(a)*r*1.1,math.sin(a)*r*.72,z),'main',(math.sin(a)*-.5,math.cos(a)*.5,0),5))
for i in range(16): a=i/16*2*PI; T.append(tube([(math.cos(a)*.42,math.sin(a)*.32,.1),(math.cos(a)*.52,math.sin(a)*.42,-.4),(math.cos(a)*.48,math.sin(a)*.38,-.75-R.random()*.35)],.03,'straw',.008,3))
join('sf_torso',T)
def bone(L,r,c=(0,0,0),e=(0,0,0),mat='bone'):
    o=[tube([(0,0,-L/2),(r*.5,0,0),(0,0,L/2)],r,mat,r*.95,5)]+[sp(r*1.55,(s*r*1.0,0,z*L/2),(1,1,.9),mat,seg=12) for s in(-1,1) for z in(-1,1)]
    return [rot(q,e,c) for q in o]
def lumpy(n,parts,mat,vox,keep=.35): blob(n+'_b',parts,mat,vox=vox,it=4,keep=keep); return OUT.pop()
def skull(k=1,c=(0,0,0),e=(0,0,0)):
    o=[sp(.115,(0,.02,.07),(.92,1.12,.95),'bone'),rb(.12,.11,.09,.03,(0,-.075,-.02),'bone',tb=(.8,.9)),rb(.095,.08,.03,.012,(0,-.075,-.085),'bone')]+[sp(.033,(s*.043,-.098,.045),(1,.6,1.05),'dark') for s in(-1,1)]+[sp(.016,(0,-.128,.0),(.8,.6,1.4),'dark')]+[rb(.012,.012,.022,.003,(-.036+i*.012,-.131,-.052),'white') for i in range(7)]
    for q in o: q.data.transform(Matrix.Scale(k,4))
    return [rot(q,e,c) for q in o]
join('bone',bone(.36,.022)); join('bone_s',bone(.17,.014)); join('rib',[tube([(0,0,0),(.10,0,.05),(.17,0,.0),(.18,0,-.10)],.013,'bone',.007,4)]); join('skull',skull())
# هيكل مصفوف على الظهر: الراس باتجاه +Y، الوجه لفوك +Z
S_=skull(1.0,(0,.80,.10),(-PI/2,0,0))
for i in range(16): S_.append(rb(.045,.030,.04,.01,(0,.66-i*.045,.03),'bone'))
for i in range(9):
    y=.56-i*.042; w=.10+.055*math.sin((i+1.2)/10*PI)
    for s in(-1,1): S_.append(tube([(0,y,.03),(s*w*.8,y+.005,.05),(s*w*1.25,y-.02,.10),(s*w*.75,y-.045,.155),(s*.02,y-.05,.165)],.0085,'bone',.007,3))
S_.append(rb(.035,.34,.02,.008,(0,.36,.165),'bone'))
for s in(-1,1):
    S_+=bone(.17,.010,(s*.09,.60,.12),(0,PI/2,s*.15)); S_+=bone(.32,.016,(s*.245,.40,.04),(PI/2,0,s*.10)); S_+=bone(.26,.011,(s*.285,.09,.035),(PI/2,0,s*.08)); S_+=bone(.26,.009,(s*.312,.09,.035),(PI/2,0,s*.05))
    S_+=[sp(.07,(s*.065,-.08,.05),(1.0,1.1,.5),'bone'),sp(.022,(s*.075,-.10,.085),(1,1,.5),'dark')]
    for f in range(5): S_+=bone(.07,.006,(s*(.262+f*.017),-.095-.004*f,.03),(PI/2,0,s*(.10-f*.05))); S_+=bone(.05,.005,(s*(.258+f*.021),-.165-.004*f,.03),(PI/2,0,s*(.10-f*.05)))
    S_+=bone(.42,.020,(s*.095,-.36,.04),(PI/2,0,s*-.03)); S_+=bone(.38,.016,(s*.105,-.79,.04),(PI/2,0,0)); S_+=bone(.37,.009,(s*.138,-.79,.04),(PI/2,0,0)); S_.append(sp(.024,(s*.10,-.575,.07),mat='bone'))
    for f in range(5): S_+=bone(.11,.007,(s*(.075+f*.018),-1.02,.05),(PI/2+.4,0,s*-.05*(f-2)))
S_+=[rb(.10,.07,.03,.012,(0,-.05,.04),'bone')]
join('skel',S_)
# راس المخلوق: نحيف، خدود غايرة، حلگ مزموم يصفر
H=[sp(.27,(0,.04,.66),(.84,1.0,1.15),'main'),sp(.17,(0,-.12,.30),(.80,.85,1.55),'main'),sp(.10,(0,-.20,.09),(.95,.9,.9),'main'),tube([(-.23,-.17,.72),(-.11,-.29,.755),(0,-.27,.70),(.11,-.29,.755),(.23,-.17,.72)],.048,'main',.040),tube([(0,-.27,.72),(0,-.40,.52),(0,-.35,.45)],.032,'main',.058)]
H+=[tube([(s*.21,-.12,.60),(s*.20,-.24,.50),(s*.13,-.25,.36)],.045,'main',.030) for s in(-1,1)]+[tube([(s*.05,-.27,.42),(s*.10,-.27,.32),(s*.07,-.29,.20)],.022,'main',.014) for s in(-1,1)]
h=lumpy('h',H,'main',.013,.6)
for v in h.data.vertices: # تجاعيد لحا
    c=v.co; n=noise_=__import__('mathutils').noise.noise; k=.018*n(c*Vector_((9,9,4)) if 0 else Vector((c.x*11,c.y*11,c.z*4)))+.010*n(Vector((c.x*30,c.y*30,c.z*9))); v.co=c+c.normalized()*k*1.3
HD_=[h]+[sp(.078,(s*.112,-.232,.625),(1.05,.62,.85),'dark') for s in(-1,1)]+[sp(.021,(s*.110,-.286,.622),mat='glow',seg=10) for s in(-1,1)]
HD_+=[tor(.040,.026,(0,-.300,.225),'second',(PI/2,0,0),(1,1,1.1)),sp(.034,(0,-.298,.225),(1,.5,1.1),'dark')]
for i in range(12): a=i/12*2*PI+.2; HD_.append(tube([(math.cos(a)*.055,-.302,.225+math.sin(a)*.06),(math.cos(a)*.10,-.272,.225+math.sin(a)*.12)],.010,'main',.003,3))
for i in range(40):
    a=R.uniform(.15,PI-.15) if i>9 else R.choice((R.uniform(-.35,.1),R.uniform(PI-.1,PI+.35))); r=R.uniform(.25,.32); l=R.uniform(.7,1.35); HD_.append(tube([(math.cos(a)*r*.8,math.sin(a)*r,.92),(math.cos(a)*r*1.25,math.sin(a)*r*1.3,.55),(math.cos(a)*r*1.35+R.uniform(-.05,.05),math.sin(a)*r*1.3,.92-l)],.020,'hair',.006,3))
join('sf_head',HD_)
HT=[cone(1.02,.30,.34,(0,.02,1.02),'straw',n=26),sp(.32,(0,.02,1.16),(1,1,.62),'straw')]
for i in range(9): HT.append(tor(.34+i*.075,.016,(0,.02,1.165-i*.0355),'straw2'))
for i in range(64):
    a=i/64*2*PI; l=R.uniform(.14,.40); HT.append(tube([(math.cos(a)*.93,.02+math.sin(a)*.93,.875),(math.cos(a)*(1.0+l*.5),.02+math.sin(a)*(1.0+l*.5),.83),(math.cos(a)*(1.0+l),.02+math.sin(a)*(1.0+l),.82-l*.6)],.017,'straw' if i%3 else 'straw2',.006,3))
join('sf_hat',HT)
def phal(L,r0,r1): return [cone(r1*.95,r0*1.05,L,(0,0,-L/2),'main',n=9),sp(r0*1.35,(0,0,0),(1,1,.9),'second',seg=12),cone(r0*.75,r0*1.18,L*.3,(0,0,-L*.45),'second',n=9)]
join('sf_ph',phal(.46,.062,.050)); join('sf_claw',[tube([(0,0,0),(0,-.03,-.18),(0,.03,-.40),(0,.14,-.60)],.052,'claw',.006,6),sp(.066,(0,0,0),mat='second',seg=12)])
join('sf_palm',[sp(.20,(0,0,-.10),(1.05,.55,1.25),'main'),sp(.14,(0,0,.06),(.9,.7,1),'second')]+[sp(.075,(x,0,-.30),mat='second',seg=12) for x in(-.17,-.06,.06,.17)])
hnd=[sp(.18,(0,0,-.12),(1.05,.55,1.25),'main')]
for x in(-.17,-.058,.058,.17): hnd+=[cone(.036,.045,.40,(x*1.2,-.05,-.46),'main',(-.10,x*.6,0),8),cone(.028,.036,.36,(x*1.55,-.04,-.80),'second',(.12,x*.5,0),8),tube([(x*1.7,-.02,-.96),(x*1.8,.0,-1.16),(x*1.75,.08,-1.34)],.030,'claw',.004,4)]
hnd+=[cone(.036,.045,.36,(.25,-.08,-.22),'main',(-.2,-.75,0),8),tube([(.36,-.12,-.36),(.40,-.10,-.54),(.36,-.02,-.68)],.030,'claw',.004,4)]
join('sf_hand',hnd)
ft=[sp(.18,(0,-.05,.0),(.9,1.2,.7),'main')]
for x in(-.20,-.07,.07,.20): ft+=[cone(.05,.075,.42,(x*1.2,-.30,-.05),'main',(PI/2-.25,0,-x*1.4),8),tube([(x*1.9,-.50,-.09),(x*2.2,-.66,-.06),(x*2.3,-.78,-.16)],.035,'claw',.005,4)]
ft+=[cone(.04,.06,.34,(0,.24,-.06),'second',(-PI/2+.3,0,0),8)]
join('sf_foot',ft)
# الچيس: خيش مطوي بحلگ مفتوح
def sackm(c,r,h,seed):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=44,ring_count=26); o=C.object; import mathutils
    for v in o.data.vertices:
        a=math.atan2(v.co.y,v.co.x); z=v.co.z; q=math.sqrt(max(0,1-z*z)); f=1+.07*math.sin(a*9+seed+z*3)+.05*math.sin(a*4+seed*2)+.05*mathutils.noise.noise(Vector((math.cos(a)*2,math.sin(a)*2,z*3+seed)))
        if z>.55: w=.80+.10*math.sin(a*7+seed); zz=.55+(z-.55)*.8
        else: w=q**.55*(1.02-.12*z); zz=z
        if z<-.7: zz=-.7-(z+.7)*.25; w=q**.55*1.02
        v.co=Vector((math.cos(a)*w*f*r,math.sin(a)*w*f*r,(zz+.78)*h/1.7))
    # يشيل الغطا
    import bmesh; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b,geom=[v for v in b.verts if v.co.z>h*.80],context='VERTS'); b.to_mesh(o.data); b.free()
    m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.03; o=ap(o); o.data.transform(Matrix.Translation(c)); o.data.materials.append(M('sack')); fin(o); return o
def sackall(r,h):
    O=[sackm((0,0,0),r,h,1.3),sp(r*.74,(0,0,h*.58),(1,1,.22),'dark')]
    for i in range(13): a=R.uniform(0,2*PI); q=R.uniform(.1,.6)*r; O+=bone(R.uniform(.34,.5)*r*1.4,.045*r,(math.cos(a)*q,math.sin(a)*q,h*(.74+R.uniform(0,.16))),(R.uniform(-.7,.7),R.uniform(-.7,.7),R.uniform(0,3)))
    O+=skull(r*1.5,(r*.18,-r*.25,h*.86),(.3,.2,.4)); 
    for i in range(3): O.append(rb(r*.30,.02,r*.26,.01,(math.cos(-1.2+i*.9)*r*1.03,math.sin(-1.2+i*.9)*r*1.03,h*(.25+.12*i)),'patch',rot=None)) if 0 else None
    return [o for o in O if o]
join('sack',sackall(.42,.62))
B_=sackall(.85,1.55)
for o in B_: rot(o,(.42,0,0),(0,.95,.55))
B_+=[tube([(-.35,-.42,2.1),(-.62,.1,2.2),(-.45,.7,1.7)],.045,'rope'),tube([(.35,-.42,2.1),(.62,.1,2.2),(.45,.7,1.7)],.045,'rope'),tube([(-.35,-.42,2.1),(-.1,-.56,1.3),(-.4,-.2,.6)],.045,'rope'),tube([(.35,-.42,2.1),(.1,-.56,1.3),(.4,-.2,.6)],.045,'rope')]
join('sf_sack',B_)
# چلب
blob('dg_body_',[sp(.155,(0,-.20,0),(1,1.15,1.08),'main'),sp(.145,(0,.08,.0),(.98,1.4,.95),'main'),sp(.15,(0,.28,.01),(1,1,1.0),'main'),sp(.11,(0,-.34,.09),(.95,1,1.2),'main')],'main',vox=.02,it=6); q=OUT.pop()
join('dg_body',[q,sp(.115,(0,-.31,-.03),(.85,.8,1.25),'white'),tor(.105,.018,(0,-.375,.13),'red',(1.05,0,0)),sp(.022,(0,-.475,.06),mat='gold')])
join('dg_head',[sp(.135,(0,0,.07),(1.02,1.0,.95),'main'),sp(.085,(0,-.13,.025),(.85,1.25,.72),'white'),sp(.030,(0,-.235,.055),(1.15,.8,.85),'dark'),sp(.05,(0,-.07,.14),(.5,.9,.6),'white')]+[sp(.030,(s*.060,-.112,.095),(1,.6,1.1),'white') for s in(-1,1)]+[sp(.022,(s*.060,-.128,.095),(1,.6,1.1),'dark') for s in(-1,1)]+[sp(.007,(s*.054,-.142,.105),mat='white',seg=8) for s in(-1,1)]+[sp(.075,(s*.125,.01,.105),(.42,.75,1.15),'second',rot=(0,s*.55,0)) for s in(-1,1)]+[tube([(-.045,-.20,-.015),(0,-.215,-.005),(.045,-.20,-.015)],.006,'dark')])
join('dg_leg',[tube([(0,0,.02),(0,.015,-.12),(0,0,-.27)],.052,'main',.036,6),sp(.046,(0,-.018,-.285),(1,1.3,.62),'white'),tube([(0,0,-.20),(0,0,-.28)],.040,'white',.038,6)])
join('dg_tail',[tube([(0,0,0),(0,.12,.10),(0,.15,.24),(0,.08,.33)],.040,'main',.022,6),sp(.03,(0,.08,.34),mat='white')])
# فلفل، سوط، كرسي، نعال، طاسة، عمود
CH=[tube([(0,0,.52),(0,0,-.40)],.012,'rope')]
for i in range(30): a=i*2.4; z=.42-i*.028; CH.append(tube([(math.cos(a)*.02,math.sin(a)*.02,z),(math.cos(a)*.075,math.sin(a)*.075,z-.05),(math.cos(a)*.085,math.sin(a)*.085,z-.17)],.022,'red' if i%4 else 'red2',.004,5)); CH.append(sp(.017,(math.cos(a)*.02,math.sin(a)*.02,z+.005),mat='leaf',seg=8))
join('chili',CH)
join('whip',[tor(.17+i*.012,.014,(0,i*.012,0),'dark',(PI/2,0,0),(1,1.12,1)) for i in range(5)]+[tube([(.16,-.02,.10),(.17,-.03,-.10),(.15,-.03,-.42)],.026,'wood',.030,6),sp(.036,(.15,-.03,-.43),mat='wood')])
K=[]
for x in(-.21,.21): K+=[rb(.05,.05,.98,.012,(x,.20,.49),'wood'),rb(.05,.05,.44,.012,(x,-.20,.22),'wood')]
K+=[rb(.48,.045,.05,.01,(0,.20,z),'wood') for z in(.62,.78,.93)]+[rb(.46,.035,.035,.01,(0,y,.18),'wood') for y in(-.2,.2)]+[rb(.035,.44,.035,.01,(x,0,.24),'wood') for x in(-.21,.21)]+[rb(.50,.46,.05,.015,(0,0,.43),'wood')]+[rb(.055,.44,.02,.006,(-.19+i*.063,0,.462),'straw' if i%2 else 'straw2') for i in range(7)]
join('kursi',K)
join('naal',[rb(.10,.26,.025,.012,(0,0,.013),'main',tt=(1,1)),tube([(-.045,.01,.02),(0,-.03,.07),(.045,.01,.02)],.012,'second'),tube([(0,-.09,.02),(0,-.05,.065)],.009,'second')])
join('tasa',[cone(.11,.065,.075,(0,0,.04),'metal',(PI,0,0),n=26),tor(.11,.008,(0,0,.078),'metal'),sp(.095,(0,0,.082),(1,1,.12),'dark')])
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in OUT]
bpy.ops.export_scene.gltf(filepath=os.path.abspath('web/models/sfr.glb'),use_selection=True,export_format='GLB',export_yup=True)
print(len(OUT),[(o.name,len(o.data.polygons)) for o in OUT])
