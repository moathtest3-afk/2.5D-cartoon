# شمشوم يصير أعلى من العمارة (0–58) وبعدها ينحني ويفتح حلگه (59–141). python3 giant.py [فريمات] ; COVER=1
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, math, random; from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); import sham, houses as h; sham.build(3); O=bpy.data.objects; sc=bpy.context.scene; m=h.mat; pi=math.pi
COVER=os.environ.get('COVER'); A,N=59,142; fr=[int(a) for a in sys.argv[1].split(',')] if len(sys.argv)>1 else range(N); R=random.Random(4)
for o in list(O): o.hide_render=True
def E(p=None,loc=(0,0,0)): o=bpy.data.objects.new('e',None); sc.collection.objects.link(o); o.parent=p; o.location=loc; return o
def cp(n,par=None,loc=(0,0,0),s=1,rz=0):
    o=O[n].copy(); o.hide_render=False; sc.collection.objects.link(o); e=E(par,loc); e.scale=(s,)*3; e.rotation_euler.z=rz; o.parent=e; return e
B=E(); bd=E(B); cp('sbody',bd); nose=cp('snose',bd,(0,-.86,1.52)); pup=[];lid=[];ear=[];arm=[]
for s in (-1,1):
    cp('seye',bd,(s*.33,-.66,1.98)); pup.append(cp('spup',bd,(s*.33,-.68,1.98))); lid.append(cp('slid',bd,(s*.33,-.66,1.98))); ear.append(cp('sear',bd,(s*.55,.05,2.3))); arm.append(cp('sarm',bd,(s*.93,-.1,1.38))); cp('sfoot',B,(s*.42,-.25,0))
tail=cp('stail',bd,(0,.75,.6)); cp('stuft',bd,(0,0,2.5)); smile=cp('ssmile',bd,(0,-.88,1.1)); mouth=cp('smouth',bd,(0,-.95,.96))
# street
h.cur=[]; h.box(0,0,-.2,300,300,.3,m('c2a878'),0)
for i in range(-6,7):
    for j in range(-14,12): h.box(i*1.12+(j%2)*.25,j*1.15,0,1.05,1.05,.07,m(R.choice(['b9a184','a8906f','b2977a'])),.03)
hs=['b2','b3','b1','b4']
for s in (-1,1):
    for i in range(5): cp(hs[(i+(s>0)*2)%4],None,(s*(9.0+R.uniform(-.2,.2)),-7+i*4.3,0),1,s*pi/2)
    for i in range(3): cp('flamp',None,(s*6.4,-6+i*6,0),1.1)
for i in range(9): cp(('b2','b3')[i%2],None,(-17+i*4.3,9.5+R.uniform(0,.6),0),1)
for i in range(11): cp(hs[(i*3)%4],None,(-24+i*4.6,24,0),1.15)
lw=m('fbfaf4'); cl=[]
for x,y,z,s in ((-13,48,19,2.6),(14,55,23,3),(1,60,15,2.2),(-26,60,27,3)):
    for a,b,d in ((0,0,1),(1.1,-.1,.75),(-1.1,-.1,.8),(.4,.45,.7),(-.5,.5,.65),(2,-.3,.45),(-2,-.3,.5)): sham.sph(x+a*s,y,z+b*s*.8,d*s,d*s*.8,d*s*.75,lw,16)
dust=[]; dm=m('cdb48a')
for i in range(34): a=R.uniform(0,2*pi); dust.append((sham.sph(0,0,0,1,1,1,dm,12),a,R.uniform(1.6,3.4),R.uniform(.35,.85),R.choice((0,0,.35))))
bits=[(h.box(0,0,0,.35,.35,.12,m('a8906f'),.03),R.uniform(0,2*pi),R.uniform(1.5,5),R.uniform(4,9)) for _ in range(16)]
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; bg.inputs[1].default_value=.85
g=nt.nodes.new('ShaderNodeTexGradient'); c=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,pi/2,0); rp=nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color=h.lin('d8eaf4'); rp.color_ramp.elements[1].color=h.lin('3f86d2'); rp.color_ramp.elements[1].position=.6
nt.links.new(c.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],g.inputs[0]); nt.links.new(g.outputs[0],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0])
l=bpy.data.lights.new('s','SUN'); l.energy=3.6; l.color=(1,.93,.8); l.angle=.03; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=(.85,0,-.65)
l=bpy.data.lights.new('f','AREA'); l.energy=1600; l.size=10; l.color=(1,.86,.7); fl=bpy.data.objects.new('f',l); sc.collection.objects.link(fl); fl.location=(5,-15,3); fl.rotation_euler=(Vector((0,0,8))-Vector((5,-15,3))).to_track_quat('-Z','Y').to_euler()
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.lens=28
sc.render.engine='CYCLES'; sc.cycles.samples=40 if COVER else 12; sc.cycles.use_denoising=True; sc.cycles.max_bounces=3; sc.render.use_persistent_data=True; sc.view_settings.view_transform='Standard'; sc.render.resolution_x,sc.render.resolution_y=(1080,1920) if COVER else (540,960)
def ss(t,a,b): k=max(0,min(1,(t-a)/(b-a))); return k*k*(3-2*k)
def el(t,a,f=9,d=4): u=t-a; return 0 if u<=0 else 1-math.exp(-u*d)*math.cos(u*f)
for f in fr:
    p1=f<A; t=f/24 if p1 else (f-A)/24
    if p1: s=1.12+0.75*el(t,.12)+1.1*el(t,.62)+1.15*el(t,1.12); steps=(.12,.62,1.12)
    else: s=4.12; steps=()
    sq=1+(.10*math.sin((t-steps[-1])*13)*math.exp(-(t-1.12)*3.5) if p1 and t>1.12 else .012*math.sin(t*4))
    op=0 if p1 else ss(t,.15,.75)*(1-.55*ss(t,1.7,1.9))+(0 if t<1.9 else (.28*abs(math.sin((t-1.9)*8.5))*(t<3.3))); ln=0 if p1 else .34*ss(t,.1,.8); sad=0 if p1 else ss(t,1.75,2.3)
    if COVER: s,sq,op,ln,sad,p1,t=4.12,1,.8,.14,.1,False,1
    B.scale=(s/math.sqrt(sq),s/math.sqrt(sq),s*sq); B.location=(0,2.5,0); bd.rotation_euler=(ln,0,.03*math.sin(t*3)); 
    look=(-.25*math.sin(t*2),-.7 if not p1 else -.55)
    for i,q in enumerate((-1,1)):
        pup[i].location=(q*.33+look[0]*.07,-.68,1.98+look[1]*.09); lid[i].rotation_euler=(-.62-(.0 if not sad else -.25*sad)+(.35 if p1 else .1)*0, -q*.34*sad,0); ear[i].rotation_euler=(.15*math.sin(t*9)*(1 if p1 else .3),q*(.5+.5*sad),0)
        arm[i].rotation_euler=(-(.55+.4*math.sin(t*8+i*2)) if p1 else -(.75+.1*math.sin(t*3+i)),-q*(.5 if p1 else .4),0)
    tail.rotation_euler.z=.5*math.sin(t*9); nose.scale=(1+.05*math.sin(t*11),)*3; mouth.scale=(.9+.45*op,1,.35+1.5*op); mouth.children[0].hide_render=op<.06; smile.children[0].hide_render=op>=.06; smile.rotation_euler.y=0
    for o,a,v,r,dl in dust:
        u=(t-.62-dl if p1 else -1); o.hide_render=not 0<u<1.3
        if 0<u<1.3: k=math.sin(pi*u/1.3)**.6*r; rr=1.6*s*.55+v*u*2.2; o.location=(math.cos(a)*rr,2.2+math.sin(a)*rr*.8,.25+u*.7); o.scale=(k,k,k*.8)
    for o,a,vh,vz in bits: u=t-.66 if p1 else -1; o.hide_render=u<=0 or u>1.2; o.location=(math.cos(a)*(2.4+vh*u),1.5+math.sin(a)*(2.4+vh*u*.6),max(.05,.2+vz*u-11*u*u)); o.rotation_euler=(u*8,u*6,a)
    if p1: e=ss(t,0,1.7); pos=Vector((1.5-1.7*e,-7.5-7.8*e,1.5+.1*e)); tgt=Vector((0,1.5,1.5+4.6*ss(t,.3,1.6))); cam.lens=27-3.0*e
    else: e=ss(t,0,3.4); pos=Vector((-1.6+1.7*e,-12.4+1.3*e,1.2+.5*e)); tgt=Vector((0,0,5.6-.5*ss(t,.2,1))); cam.lens=24
    if COVER: pos=Vector((-1.0,-15.2,1.5)); tgt=Vector((0,1,7.2)); cam.lens=24
    j=sum(.10*max(0,1-abs(t-q-.05)*5) for q in steps); pos+=Vector((math.sin(t*80)*j,0,math.sin(t*97)*j)); co.location=pos; co.rotation_euler=(tgt-pos).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=('/root/c25d/food/work/cov.png' if COVER else os.environ.get('OUT','/root/c25d/food/bl/')+'%05d.png'%f); bpy.ops.render.render(write_still=True)
