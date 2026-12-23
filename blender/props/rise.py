# العملاق يگوم والبحر يبين (Cycles). python3 rise.py [فريمات] ; COVER=1 للكفر
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, math, random; from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); import giant, houses as h; giant.build(); O=bpy.data.objects; sc=bpy.context.scene; m=h.mat
COVER=os.environ.get('COVER'); N=112; fr=[int(a) for a in sys.argv[1].split(',')] if len(sys.argv)>1 else range(N); R=random.Random(4)
src=[o for o in O]; 
for o in src: o.hide_render=True
def cp(n,par=None,loc=(0,0,0),s=1,rz=0):
    o=O[n].copy(); o.hide_render=False; sc.collection.objects.link(o); o.parent=par; o.location=loc; o.scale=(s,)*3; o.rotation_euler=(0,0,rz); return o
def E(): o=bpy.data.objects.new('e',None); sc.collection.objects.link(o); return o
B=E(); body=cp('gbody',B); H=E(); H.parent=B; H.location=(0,-17.4,.1); cp('ghead',H); lids=[]
for s in (-1,1): cp('geye',H,(s*2.05,-3.35,1)); pup=cp('gpupil',H,(s*2.05,-3.35,1)); l=cp('glid',H,(s*2.05,-3.35,1)); lids.append(l); l['p']=pup.name
cp('gsmile',H,(0,-4.75,-2.3)); legs=[(cp(n,None,(x,y,0)),x,y) for n,x,y in (('gfront',-7,-8.5),('gfront',7,-8.5),('gback',-7,9),('gback',7,9))]
from mathutils.bvhtree import BVHTree; me=O['gbody'].data; tr=BVHTree.FromPolygons([v.co for v in me.vertices],[tuple(q.vertices) for q in me.polygons])
for i,(x,y) in enumerate(((-3.6,-5),(.2,-4),(3.8,-5.4),(-5,-.8),(-1.6,.6),(2.2,.2),(5.2,-.6),(-3.6,5),(.4,5.6),(4,5),(-1.8,10),(2,10))):
    z=tr.ray_cast(Vector((x,y,40)),Vector((0,0,-1)))[0].z; cp(('st1','st2','st3')[i%3],B,(x,y,z-.35),.62,(R.random()-.5)*.7)
h.cur=[]; h.cyl(0,2,-1.2,46,2,m('ead7a0'),64,bev=.5)
bpy.ops.mesh.primitive_plane_add(size=900,location=(0,300,-.7)); sea=bpy.context.object; w=bpy.data.materials.new('sea'); w.use_nodes=True; nt=w.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=h.lin('1783b5'); b.inputs['Roughness'].default_value=.16; b.inputs['Metallic'].default_value=.15
tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.12,.3,1); no=nt.nodes.new('ShaderNodeTexNoise'); no.noise_dimensions='4D'; no.inputs['Scale'].default_value=1; no.inputs['Detail'].default_value=5; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=1.2
nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],no.inputs['Vector']); nt.links.new(no.outputs['Fac'],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal']); sea.data.materials.append(w)
for x,y,r_ in ((-60,190,22),(85,240,30)): giant.sph(x,y,-r_*.5,r_*1.4,r_,r_,m('7fae5a'),40)
for x,y,z,s in ((-34,80,30,5),(28,95,34,6),(-8,120,40,6),(60,110,30,5),(-70,120,36,6)):
    for a,q,d in ((0,0,1),(1.1,-.1,.75),(-1.1,-.12,.8),(.4,.4,.7),(-.5,.45,.65),(2,-.3,.45),(-2,-.3,.5)): giant.sph(x+a*s,y,z+q*s,d*s,d*s,d*s*.75,m('ffffff'),20)
dust=[]
for i in range(30): o=giant.sph(0,0,0,1,1,1,m('efe0bd'),12); dust.append((o,i%4,R.uniform(0,6.28),R.uniform(.5,1.3),R.uniform(2.5,6)))
birds=[]
for i in range(9):
    me2=bpy.data.meshes.new('b'); me2.from_pydata([(0,0,0),(-1,0,.4),(-.5,.35,.15),(1,0,.4),(.5,.35,.15)],[],[(0,1,2),(0,4,3)]); o=bpy.data.objects.new('b',me2); sc.collection.objects.link(o); me2.materials.append(m('2a2420')); birds.append((o,R.uniform(-7,7),R.uniform(-4,8),R.uniform(4,9),R.uniform(0,6)))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt2=w.node_tree; bg=nt2.nodes['Background']; tc=nt2.nodes.new('ShaderNodeTexCoord'); sp=nt2.nodes.new('ShaderNodeSeparateXYZ'); rp=nt2.nodes.new('ShaderNodeValToRGB'); nt2.links.new(tc.outputs['Generated'],sp.inputs[0]); nt2.links.new(sp.outputs['Z'],rp.inputs[0]); nt2.links.new(rp.outputs[0],bg.inputs[0]); rp.color_ramp.elements[0].color=h.lin('ffdcae'); rp.color_ramp.elements[1].color=h.lin('3f8fe0'); rp.color_ramp.elements[1].position=.5; bg.inputs[1].default_value=.9
l=bpy.data.lights.new('s','SUN'); l.energy=4; l.color=(1,.85,.66); l.angle=.04; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=(math.radians(50),0,math.radians(42))
cam=bpy.data.cameras.new('c'); cam.clip_end=2000; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.lens=30
sc.render.engine='CYCLES'; sc.cycles.samples=32 if COVER else 10; sc.cycles.use_denoising=True; sc.cycles.max_bounces=4; sc.render.use_persistent_data=True; sc.view_settings.view_transform='Standard'; sc.render.resolution_x,sc.render.resolution_y=(1080,1920) if COVER else (540,960)
def ss(t,a,b): k=max(0,min(1,(t-a)/(b-a))); return k*k*(3-2*k)
for f in fr:
    t=f/24; st=ss(t,1.35,2.45); st=st+.05*math.sin(st*math.pi)*2; tw=math.sin(t*22)*.05*(1-ss(t,1.2,1.4))
    by=7.6+6.6*st+tw; B.location=(0,0,by); B.rotation_euler=(-.06*math.sin(ss(t,1.35,2.45)*math.pi),0,0); H.location.z=-.2+.6*st; H.rotation_euler=(.12*math.sin(t*2.2),0,.1*math.sin(t*1.7))
    for l in lids: l.rotation_euler.x=-(.55+1.2*ss(t,1.2,1.7)); bpy.data.objects[l['p']].hide_render=t<1.25 and not COVER
    for lg,x,y in legs: lg.location=(x,y,4.2+5.0*st)
    for o,g,a,r_,d in dust:
        u=t-1.55-.06*g; o.hide_render=not 0<u<1.3 or bool(COVER)
        if 0<u<1.3: x,y=((-7,-8.5),(7,-8.5),(-7,9),(7,9))[g]; k=1-(1-min(1,u))**2; q=r_*math.sin(min(1,u/1.3)*math.pi)*.8; o.location=(x+math.cos(a)*d*(.6+k),y+math.sin(a)*d*(.6+k),.5+u*1.5); o.scale=(q,q,q*.8)
    for o,x,y,z,p in birds:
        u=max(0,t-1.7); o.hide_render=u<=0; fl=math.sin(t*18+p); o.location=(x+u*x*.5,y+u*6,by+1+z*.4+u*4); o.scale=(1,1,1+fl*2)
    e=ss(t,1.7,4.5); pos=Vector((13-13*e,-46+4*e,6.5+24*e)); tgt=Vector((-1.2+1.2*e,-6+36*e,9.5+3.5*e))
    if COVER: pos=Vector((11,-47,6)); tgt=Vector((0.6,-6,17)); cam.lens=30; 
    co.location=pos; co.rotation_euler=(tgt-pos).to_track_quat('-Z','Y').to_euler(); no.inputs['W'].default_value=t*.35
    sc.render.filepath=('cover.png' if COVER else 'rise_%05d.png'%f); bpy.ops.render.render(write_still=True)
