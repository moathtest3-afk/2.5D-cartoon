# البيت يكبر ويصير قصر فوگ الغيم (Cycles). python3 grow.py [فريمات] ; COVER=1 للكفر
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, math, random; from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); import houses; houses.build(); O=bpy.data.objects; sc=bpy.context.scene; m=houses.mat
COVER=os.environ.get('COVER'); N=93; fr=[int(a) for a in sys.argv[1].split(',')] if len(sys.argv)>1 else range(N)
for k in ('fridge','carton','lantern','school'): O[k].hide_render=True
houses.cur=[]; R=random.Random(2)
houses.box(0,30,-.3,200,140,.4,m('c0a468'),0); ground=houses.cur[-1]
y=-16; row=0
while y<-3.2:
    x=-13+(row%2)*.5
    while x<13: w=R.uniform(.9,1.4); houses.box(x+w/2,y+.5,-.06,w-.06,.94,.14,m(R.choice(['c9a878','b98f62','c49d6c','ad8558'])),.035); x+=w
    y+=1.0; row+=1
for x,yy,r,c in ((-26,60,18,'7da05a'),(4,70,24,'8ab066'),(34,62,19,'7a9a56')):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,yy,-r*.45),segments=48,ring_count=24); o=bpy.context.object; o.scale.y=.5; houses.fin(o,m(c),0,True)
def copy(n,loc,s,tint=None):
    o=O[n].copy(); sc.collection.objects.link(o); o.location=loc; o.scale=(s,)*3; return o
for x,yy,s in ((-9.5,1.5,1.15),(9.6,2,1.1),(-6.5,13,1.2),(7,15,1.15)):
    copy('home',(x,yy,0),s); copy('home_door',(x-.96*s,yy-1.17*s,0),s)
# trees
for x,yy in ((-7.2,-1.5),(7.4,-1.8),(-12,8),(12.5,9)):
    houses.cyl(x,yy,1.2,.18,2.4,m('7a5230'),10); 
    for dx,dy,dz,r in ((0,0,3,1.1),(.7,.2,2.6,.75),(-.7,.1,2.7,.8)):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=r,location=(x+dx,yy+dy,dz)); houses.fin(bpy.context.object,m('4f8f4a'),0,True)
clouds=[]
for x,yy,z,s in ((-5.5,-3.0,12.3,1.25),(1.2,-4.2,11.7,1.1),(7.4,-2.4,12.6,1.3),(-10,6,13.5,2),(11,8,14.5,2.2),(-2,10,12.2,2.2),(-15,20,17,2.6),(15,24,19,2.8),(3,28,21,2.4)): clouds.append((copy('cloud',(x,yy,z),s),x))
O['cloud'].hide_render=True
puffs=[]
for i in range(34): a=R.uniform(0,6.28); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); o=houses.fin(bpy.context.object,m('efe0c2'),0,True); puffs.append((o,a,R.uniform(.25,.6),R.uniform(3.6,6),R.randrange(4)))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs['Z'],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0]); rp.color_ramp.elements[0].color=houses.lin('ffe0b8'); rp.color_ramp.elements[1].color=houses.lin('3f8fe0'); rp.color_ramp.elements[1].position=.55; bg.inputs[1].default_value=.85
l=bpy.data.lights.new('s','SUN'); l.energy=4.2; l.color=(1,.86,.68); l.angle=.03; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=(math.radians(52),0,math.radians(-38))
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.lens=30
sc.render.engine='CYCLES'; sc.cycles.samples=32 if COVER else 10; sc.cycles.use_denoising=True; sc.cycles.max_bounces=4; sc.render.use_persistent_data=True; sc.view_settings.view_transform='Standard'
sc.render.resolution_x,sc.render.resolution_y=(1080,1920) if COVER else (540,960)
def ez(t,a,d=.38):                      # pop with overshoot
    k=max(0,min(1,(t-a)/d)); 
    if k<=0: return 0
    c=1.9; return 1+(c+1)*(k-1)**3+c*(k-1)**2
base={'p0':(0,0,0),'p1':(0,0,3.34),'p2':(0,.2,6.1),'pdome':(0,.4,8.7),'tw1':(-4.3,0,0),'tw2':(4.3,.6,0)}
when={'p0':.02,'p1':.92,'p2':1.45,'tw1':1.75,'pdome':2.0,'tw2':2.2}          # طلعت غرفة / وفوگها غرفة / وبرج / عبر الغيم
for k,p in base.items(): O[k].location=p
for f in fr:
    t=f/24
    for k,a in when.items():
        s=ez(t,a,.7 if k=='tw2' else .4); o=O[k]; o.hide_render=s<=.01; o.scale=(.55+.45*s if s<1 else 2-s,.55+.45*s if s<1 else 2-s,max(.01,s))
    s0=1-min(1,t/.1); 
    for k,p in (('home',(0,-.6,0)),('home_door',(-.96*1.42,-.6-1.17*1.42,0))): O[k].hide_render=t>.12; O[k].location=p; O[k].scale=(1.42,)*3
    pr=ez(t,.02,.4)
    for k,x in (('pdoorL',-.84),('pdoorR',.84)): O[k].hide_render=pr<=.01; O[k].location=(x,-2.26*max(.55,min(1.1,pr)),0); O[k].scale=(1,1,max(.01,pr))
    for o,a,r,d,g in puffs:
        u=t-(.02,.92,1.75,2.2)[g]; o.hide_render=not(0<u<.9)
        if 0<u<.9: rr=d*(.55+.5*(1-(1-min(1,u/.7))**2)); z=(0,3.3,0,0)[g]+.3+u*1.2; cx=(0,0,-4.3,4.3)[g]; k=1 if g<2 else .4; o.location=(cx+math.cos(a)*rr*k,-1+math.sin(a)*rr*.5*k-(1.5 if g==1 else 0),z); q=r*math.sin(min(1,u/.9)*math.pi)*(1 if g!=1 else .6); o.scale=(q,q,q)
    for i,(o,x) in enumerate(clouds): o.location.x=x+.25*t*(1 if i%2 else -1)
    e=max(0,min(1,(t-.5)/2.9)); e=e*e*(3-2*e); sh=.06*sum(max(0,1-abs(t-a-.12)*6) for a in when.values())
    pos=Vector((-1.2+3.2*e,-12.2-8.3*e,1.5+9.8*e)); tgt=Vector((0+.5*e,0,3.0+7.3*e))
    if COVER: pos=Vector((-1.0,-21,2.0)); tgt=Vector((0,0,7.6)); cam.lens=26
    pos+=Vector((math.sin(t*70)*sh,0,math.sin(t*83)*sh)); co.location=pos; co.rotation_euler=(tgt-pos).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=('cover.png' if COVER else 'grow_%05d.png'%f); bpy.ops.render.render(write_still=True)
