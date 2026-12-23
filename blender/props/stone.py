import bpy, math, random, sys
from mathutils import Vector
random.seed(4)
FPS=24; N=67
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
frames=[int(a) for a in args[0].split(',')] if args else range(N)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def lin(h):
    return tuple(((int(h[i:i+2],16)/255)**2.2) for i in (0,2,4))+(1,)
def mat(name,col,rough=0.7,emit=0,ec=None):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin(col); b.inputs['Roughness'].default_value=rough
    if emit: b.inputs['Emission Color'].default_value=lin(ec or col); b.inputs['Emission Strength'].default_value=emit
    return m
def stone_mat():
    m=mat('stone','8d8a86',0.92); nt=m.node_tree; b=nt.nodes['Principled BSDF']
    tc=nt.nodes.new('ShaderNodeTexCoord'); no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=9; no.inputs['Detail'].default_value=8
    rp=nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=0.35; rp.color_ramp.elements[0].color=lin('5c5a5a'); rp.color_ramp.elements[1].position=0.68; rp.color_ramp.elements[1].color=lin('aaa69e')
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.7; bp.inputs['Distance'].default_value=0.08
    nt.links.new(tc.outputs['Object'],no.inputs['Vector']); nt.links.new(no.outputs['Fac'],rp.inputs['Fac']); nt.links.new(rp.outputs['Color'],b.inputs['Base Color'])
    nt.links.new(no.outputs['Fac'],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal']); return m
STONE=stone_mat(); SKIN=mat('leg','2a1f1d',0.5); SHOE=mat('shoe','6b4028',0.35); DISH=mat('dish','b9bdc6',0.8)
def obj(o,m=None,bev=0,smooth=True):
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if bev:
        md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=3
    if smooth and o.type=='MESH':
        for p in o.data.polygons: p.use_smooth=True
    return o
def cube(sx,sy,sz,loc,m,bev=0.03,rz=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=(sx,sy,sz); o.rotation_euler.z=rz
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return obj(o,m,bev)
def cyl(r,h,loc,m,v=32,r2=None,bev=0.02):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=loc,vertices=v)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=h,location=loc,vertices=v)
    return obj(bpy.context.object,m,bev)
# cobbled alley floor
cols=['b98a55','a97a4a','c4975f','9c7044','b3834f']; mats=[mat('c'+c,c,0.85) for c in cols]
cube(30,40,0.1,(0,8,-0.14),mat('gap','3a2a1c',1),0)
y=-3
row=0
while y<14:
    d=random.uniform(.55,.8); x=-5+(row%2)*0.35
    while x<5:
        w=random.uniform(.6,1.0); cube(w-.05,d-.05,0.14,(x+w/2,y+d/2,-0.07+random.uniform(-.008,.008)),random.choice(mats),0.035,random.uniform(-.02,.02)); x+=w
    y+=d; row+=1
# walls with doors
for s in (-1,1):
    yy=1.0
    while yy<15:
        L=random.uniform(2,3); H=random.uniform(2.6,3.8)
        cube(0.6,L-.06,H,(s*3.3,yy+L/2,H/2),mat('w%d'%int(yy*7+s),random.choice(['d9b98a','c9a070','e2c79c','bd9264']),0.9),0.05)
        cube(0.1,0.7,1.5,(s*2.98,yy+L*0.4,0.75),mat('d%d'%int(yy*9+s),random.choice(['2f6b73','7a3b2c','3b5a86']),0.6),0.03)
        yy+=L
# legs: thin like the 2D character, shoes, dishdasha hem
legs=[]
for s in (-1,1):
    x=s*0.2
    shoe=cube(0.27,0.46,0.15,(x+s*0.01,-0.07,0.085),SHOE,0.07)
    leg=cyl(0.062,0.95,(x,0,0.6),SKIN)
    legs.append((leg,shoe))
hem=cyl(0.5,2.0,(0,0,2.02),DISH,48,r2=0.33,bev=0.06); hem.scale.y=0.7
cyl(0.006,1.9,(0,-0.305,2.05),mat('seam','7d808a',0.8),8,bev=0).rotation_euler.x=math.radians(-3.4)
for bz in (1.95,2.17): 
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.026,location=(0,-0.33+(bz-1.9)*0.055,bz)); obj(bpy.context.object,mat('btn%d'%int(bz*100),'eeeee8',0.3))
def ramp(t,a,b): return max(0,min(1,(t-a)/(b-a)))
def ease(k): return k*k*(3-2*k)
# stone shell growing up the legs
shells=[]
for i,s in enumerate((-1,1)):
    x=s*0.2
    shoe=cube(0.31,0.5,0.18,(x+s*0.01,-0.07,0.095),STONE,0.06)
    col=cyl(0.098,1.0,(x,0,0.5),STONE,9,bev=0.012)
    for p in col.data.polygons: p.use_smooth=False
    chunks=[]
    for j in range(26):
        h=random.uniform(.12,1.02); a=random.uniform(0,6.28)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=random.uniform(.035,.07),location=(x+math.cos(a)*.085,math.sin(a)*.085,h))
        c=obj(bpy.context.object,STONE,0,False); c.scale=(1,1,random.uniform(.8,1.6)); c.rotation_euler=(random.random()*3,random.random()*3,random.random()*3); chunks.append((c,h,c.scale.copy()))
    shells.append((shoe,col,chunks))
pebbles=[]
for j in range(60):
    a=random.uniform(0,6.28); r=random.uniform(.3,1.25)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=random.uniform(.02,.06),location=(0,0,0))
    p=obj(bpy.context.object,STONE,0,False); pebbles.append((p,a,r,random.uniform(.4,1.3),random.uniform(0,.25)))
# 3D counter
cz=1.42
def text(body,m):
    cu=bpy.data.curves.new('t','FONT'); cu.body=body; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.size=0.42; cu.extrude=0.02; cu.bevel_depth=0.004
    cu.font=bpy.data.fonts.load('/home/claude/fonts/cairo800.ttf',check_existing=True)
    o=bpy.data.objects.new('t',cu); sc.collection.objects.link(o); o.data.materials.append(m); o.location=(0,-0.66,cz); o.rotation_euler=(math.pi/2,0,0); return o
RED=mat('red','ff4436',0.4,1.3); GOLD=mat('gold','ffc21a',0.4,1.1)
nums=[text(str(n),GOLD if n>1 else RED) for n in (3,2,1,0)]
rimG=cube(0.78,0.05,0.46,(0,-0.56,cz),GOLD,0.1); rimR=cube(0.78,0.05,0.46,(0,-0.56,cz),RED,0.1)
cube(0.72,0.07,0.40,(0,-0.585,cz),mat('plate','15121c',0.5),0.085)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs['Color'].default_value=lin('8d86b4'); bg.inputs['Strength'].default_value=0.75
def light(kind,loc,e,col,rot=None,size=None):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=lin(col)[:3]
    if size: l.size=size
    o=bpy.data.objects.new('l',l); sc.collection.objects.link(o); o.location=loc
    if rot: o.rotation_euler=rot
    return o
light('SUN',(0,0,5),4.2,'ffc078',(math.radians(58),0,math.radians(-48)))
light('AREA',(1.4,-1.6,1.6),35,'bcd4ff',(math.radians(75),0,math.radians(40)),1.5)
flash=light('POINT',(0,-0.5,0.5),0,'ff5a30')
cam=bpy.data.cameras.new('c'); cam.lens=55; cam.dof.use_dof=True; cam.dof.aperture_fstop=1.1
co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=True; sc.cycles.max_bounces=4; sc.cycles.use_adaptive_sampling=True
sc.render.resolution_x=540; sc.render.resolution_y=960; sc.render.use_persistent_data=True
sc.view_settings.view_transform='Standard'
sc.render.image_settings.file_format='PNG'
for f in frames:
    t=f/FPS
    k=ease(ramp(t,0.95,2.35))          # stone climbs
    n=min(3,int(t/0.34))
    for i,o in enumerate(nums):
        o.hide_render=(i!=n)
        pop=1+0.35*max(0,1-(t-i*0.34)*6)+(0.35*max(0,1-(t-1.02)*4) if i==3 else 0)
        o.scale=(pop,pop,pop)
    rimG.hide_render=n>=2; rimR.hide_render=n<2
    for (shoe,col,chunks) in shells:
        shoe.hide_render=k<=0.001
        col.hide_render=k<=0.02
        h=max(0.001,0.92*k); col.scale.z=h; col.location.z=0.12+h/2
        for c,ch,s0 in chunks:
            g=ramp(k*1.08,ch-0.05,ch+0.06); c.hide_render=g<=0.001; gg=g*(1+0.35*math.sin(g*math.pi)); c.scale=s0*gg
    for (leg,sh) in legs: sh.hide_render=k>0.05
    for p,a,r,v,d in pebbles:
        u=(t-1.0-d)
        p.hide_render=u<0
        u=max(0,u); rr=r*min(1,u*2.2); z=max(0.03,v*u*2-4.5*u*u)
        p.location=(math.cos(a)*(0.2+rr),math.sin(a)*(0.15+rr*0.7),z); p.rotation_euler=(u*4 if z>0.03 else a,a,0)
    flash.data.energy=60*max(0,1-abs(t-1.05)*3.5)
    push=ease(ramp(t,0,2.8)); shake=0.035*max(0,1-abs(t-1.1)*3)*math.sin(t*75)
    pos=Vector((0.95-0.45*push+shake,-4.5+0.8*push,1.05+0.1*push+shake*0.6)); tgt=Vector((0,0,0.92))
    co.location=pos; co.rotation_euler=(tgt-pos).to_track_quat('-Z','Y').to_euler(); cam.dof.focus_distance=(Vector((0,0,0.8))-pos).length
    sc.render.filepath='/root/c25d/million/bl/%05d.png'%f
    bpy.ops.render.render(write_still=True)
