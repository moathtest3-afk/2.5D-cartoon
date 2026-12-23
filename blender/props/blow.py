# الروبوت الچبير يحترق مخه (Cycles). python3 blow.py [فريمات] ; COVER=1
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, math, random; from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); import robo, houses as h; robo.build(); O=bpy.data.objects; sc=bpy.context.scene; m=h.mat
COVER=os.environ.get('COVER'); N=112; fr=[int(a) for a in sys.argv[1].split(',')] if len(sys.argv)>1 else range(N); R=random.Random(6)
for o in list(O): o.hide_render=True
def E(p=None,loc=(0,0,0)): o=bpy.data.objects.new('e',None); sc.collection.objects.link(o); o.parent=p; o.location=loc; return o
def cp(n,par=None,loc=(0,0,0),s=1):
    o=O[n].copy(); o.hide_render=False; sc.collection.objects.link(o)
    if par is not None or True: e=E(par,loc); e.scale=(s,)*3; o.parent=e; return e
B=E(); B.scale=(2.1,)*3; cp('rtrack',B); U=E(B); cp('rbody',U); HD=E(U,(0,0,2.0)); cp('rhead',HD); arms=[E(U,(s*.8,0,1.58)) for s in (-1,1)]
for a in arms: cp('rarm',a)
springs=[cp('spring',U,(0,0,1.95))]
font=bpy.data.fonts.load('/home/claude/fonts/cairo800.ttf')
def emat(c,e): 
    q=bpy.data.materials.new('t'); q.use_nodes=True; b=q.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=h.lin(c); b.inputs['Emission Color'].default_value=h.lin(c); b.inputs['Emission Strength'].default_value=e; return q
CY,RD=emat('58e0ff',2.2),emat('ff4a35',2.6)
def text(b,mt,s=.34):
    cu=bpy.data.curves.new('t','FONT'); cu.body=b; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.size=s; cu.extrude=.008; cu.font=font; o=bpy.data.objects.new('t',cu); sc.collection.objects.link(o); o.data.materials.append(mt); o.parent=HD; o.location=(0,-.585,.55); o.rotation_euler=(math.pi/2,0,0); o.hide_render=True; return o
T={}
for k,(b,c,s) in {'q':('?',CY,.5),'ex':('?!',RD,.46)}.items(): T[k]=text(b,c,s)
nums=[text(b,CY if i<9 else RD,.44 if len(b)<4 else .36 if len(b)<6 else .24) for i,b in enumerate(['1','7','42','99','365','1000','5000','9999','70000','123456','999999','8×8×8','999999','777777','999999'])]
# room
h.cur=[]; h.box(0,0,-.1,60,60,.2,m('4d6170'),0)
for x in range(-9,10,3):
    for y in range(-15,16,3): h.box(x,y,0,2.86,2.86,.06,m('67808f' if (x+y)//3%2 else '5c7484'),.04)
h.box(0,13,12,40,.5,24,m('4b6b7a'),0)
for i in range(-6,7): h.box(i*2.3,12.6,12,.35,.35,24,m('34424e'),.05)
for z in (3,6.4,9.8): h.cyl(0,12.3,z,.2,34,m('f0802a'),16,(0,math.pi/2,0))
gears=[cp('gear1',None,(-5.2,11.9,9.6),1.9),cp('gear2',None,(-.4,11.9,11.4),2.0),cp('gear1',None,(5.0,11.9,9.0),1.7)]
gl=bpy.data.materials.new('gl'); gl.use_nodes=True; b=gl.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=h.lin('9fefff'); b.inputs['Alpha'].default_value=.16; b.inputs['Roughness'].default_value=.05
O['glass'].data.materials.clear(); O['glass'].data.materials.append(gl)
for x,y in ((-5.6,3),(5.6,3.4),(-6.2,8),(6.2,8.4)):
    cp('jar',None,(x,y,0),1.35); cp('glass',None,(x,y,0),1.35); robo.sph(x,y,2.3,.5,.42,.48,m('fbf8ee')); h.cyl(x,y,1.45,.3,.9,m(R.choice(['3fae6a','3f6fd0','f2c94c'])),18,bev=.12)
    for s in (-1,1): robo.sph(x+s*.17,y-.4,2.32,.09,.03,.022,m('1d1a1c'),10)
    l=bpy.data.lights.new('j','POINT'); l.energy=90; l.color=(.4,.9,1); o=bpy.data.objects.new('j',l); sc.collection.objects.link(o); o.location=(x,y-1.6,1)
sm=bpy.data.materials.new('sm'); sm.use_nodes=True; b=sm.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=h.lin('c9ced2'); b.inputs['Roughness'].default_value=1
smoke=[]
for i in range(46): o=robo.sph(0,0,0,1,1,1,sm,14); smoke.append((o,2.95+i*.036,R.uniform(-.5,.5),R.uniform(-.4,.4),R.uniform(.35,.8),R.uniform(1.6,3.2)))
sparks=[]
SP=emat('ffd34a',5)
for i in range(46): o=robo.sph(0,0,0,1,1,1,SP,8); sparks.append((o,R.uniform(3.72,3.95),R.uniform(0,6.28),R.uniform(1.5,6),R.uniform(3,9),R.uniform(.04,.1)))
bl=[]
for i in range(9): o=h.cyl(0,0,0,.12,.16,m('f5c23a'),6); bl.append((o,R.uniform(0,6.28),R.uniform(1.5,5),R.uniform(4,8)))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=h.lin('7fb4c8'); w.node_tree.nodes['Background'].inputs[1].default_value=.55
def area(loc,e,c,sz,tgt=(0,0,4)):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.color=h.lin(c)[:3]; l.size=sz; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return l
area((-7,-9,11),1500,'ffe6c4',4); area((8,-7,5),500,'8fdcff',4); hot=area((0,-5,6),0,'ff3a20',3,(0,0,5)); area((0,8,14),700,'ffb070',5,(0,0,5))
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.lens=32
sc.render.engine='CYCLES'; sc.cycles.samples=40 if COVER else 12; sc.cycles.use_denoising=True; sc.cycles.max_bounces=4; sc.cycles.transparent_max_bounces=6; sc.render.use_persistent_data=True; sc.view_settings.view_transform='Standard'; sc.render.resolution_x,sc.render.resolution_y=(1080,1920) if COVER else (540,960)
def ss(t,a,b): k=max(0,min(1,(t-a)/(b-a))); return k*k*(3-2*k)
for f in fr:
    t=f/24; heat=ss(t,2.0,3.7); pop=max(0,t-3.8); sh=(.012+.05*heat)*(1 if 1.2<t<3.85 else 0)
    for o in list(T.values())+nums: o.hide_render=True
    if t<1.25: T['q'].hide_render=(t>.25 and math.sin(t*20)<-.6)
    elif t<2.2: nums[min(5,int((t-1.25)/.16))].hide_render=False
    elif t<3.8: nums[6+int((t-2.2)/.085)%9].hide_render=False
    else: T['ex'].hide_render=False
    U.rotation_euler=(sh*math.sin(t*61),sh*math.sin(t*73),0); U.location=(sh*.5*math.sin(t*90),0,0)
    ph=1.15*(1-math.exp(-pop*7))*(1+.35*math.sin(pop*16)*math.exp(-pop*3)) if pop>0 else 0
    HD.location=(.08*math.sin(pop*12)*(pop>0),0,2.0+ph); HD.rotation_euler=(sh*1.5*math.sin(t*50)-(.12*math.sin(pop*9) if pop else 0),0,.28*ss(t,0,.3)*(1-ss(t,1,1.3))+.12*math.sin(pop*11)*(pop>0)); springs[0].scale=(1.1,1.1,max(.02,(ph+.05)/.86))
    springs[0].children[0].hide_render=ph<.03
    for i,a in enumerate(arms): s=(-1,1)[i]; up=2.7*ss(pop,.02,.25); a.rotation_euler=(-(.15+heat*.5+up+.25*math.sin(t*30+i)*heat),-s*(.14+.5*heat+.35*(pop>0)),0)
    for i,g in enumerate(gears): g.rotation_euler=(0,(1 if i%2 else -1)*t*(.8+5*heat),0)
    hot.energy=1100*heat*(.8+.2*math.sin(t*40))
    top=Vector((0,0,(2.0+ph)*2.1))
    for o,t0,x,y,r,v in smoke:
        u=t-t0; o.hide_render=not 0<u<1.8
        if 0<u<1.8: q=r*(.35+u*1.0)*min(1,u*6)*(1 if u<1.3 else (1.8-u)/.5); o.location=(top.x+x*(1+u*2.6),y*(1+u*2),4.2+ (2.1*1.05 if u<9 else 0)+ph*2.1+u*v); o.scale=(q,q,q)
    for o,t0,a,vh,vz,r in sparks:
        u=t-t0; o.hide_render=not 0<u<.75; z=5.0+vz*u-9*u*u; o.location=(math.cos(a)*vh*u,-.3+math.sin(a)*vh*u*.7,z); o.scale=(r*(1-u/.8),)*3
    for o,a,vh,vz in bl: u=max(0,t-3.82); o.hide_render=u<=0; o.location=(math.cos(a)*vh*u,-1+math.sin(a)*vh*u*.6,max(.1,4.3+vz*u-10*u*u)); o.rotation_euler=(u*9,u*7,a)
    e=ss(t,0,3.6); bk=ss(t,3.75,4.1); pos=Vector((2.0-2.4*e+.5*bk,-13.5+3.6*e-5.0*bk,3.4+1.1*e-.6*bk)); tgt=Vector((0,0,4.2+.75*e+.55*bk))
    if COVER: pos=Vector((1.6,-16.5,2.6)); tgt=Vector((0,0,6.0)); cam.lens=32
    j=.09*max(0,1-abs(t-3.9)*3); pos+=Vector((math.sin(t*80)*j,0,math.sin(t*97)*j)); co.location=pos; co.rotation_euler=(tgt-pos).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=('cover.png' if COVER else 'blow_%05d.png'%f); bpy.ops.render.render(write_still=True)
