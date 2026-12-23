# الطاسة: ماي يفتر والذهب يترسّب بگاعها
import os; R0=os.environ['C25D']; os.chdir(R0)
exec(open('dhahab/blender/dhahab.py').read().split('\nbake()')[0]); exec(open('x/blender/ins.py').read())
O={o.name:o for o in OUT}
for o in O.values(): o.hide_render=True
pan=O['pan']; pan.hide_render=False; rk=pmat('rk',(120,96,80),0,.9); water=pmat('wt',(120,150,140),0,.04,0,0,1.33,.34); mud=pmat('md',(74,54,42),0,.6); gd=pmat('gd',(255,186,50),1,.24,.22); bg=pmat('bg',(96,66,50),0,.9)
g0=O['tfloor'].copy(); g0.data=O['tfloor'].data; S.collection.objects.link(g0); g0.hide_render=False; mv(g0,(0,-.35,4),(0,0,0),1.4)
for i in range(16):
    a=i*.7; k=O[f'chunk{i%6}'].copy(); S.collection.objects.link(k); k.hide_render=False; mv(k,(1.75*math.cos(a)+R.uniform(-.3,.3),-.2,1.75*math.sin(a)+R.uniform(-.3,.3)),(a,a*2,a*3),R.uniform(.6,1.2))
wm=bpy.data.meshes.new('w'); n=48; bm=bmesh.new(); bmesh.ops.create_circle(bm,cap_ends=False,radius=.74,segments=64); bm.free()
w=lathe([(.001,.2)]+[(.74*i/24,.2) for i in range(1,25)],water,n=72); base=[v.co.copy() for v in w.data.vertices]
mdp=[]
for i in range(260):
    r=R.uniform(.1,.62); m=bpy.data.objects.new('m',O['chunk1'].data); S.collection.objects.link(m); m.data=O['chunk1'].data; mdp.append((m,r,R.uniform(0,7),R.uniform(.02,.05)))
disc=lathe([(.001,-.12),(.9,-.12),(1,0),(.9,.12),(.001,.12)],gd,n=8); disc.hide_render=True; fl=[]
for i in range(150):
    f=bpy.data.objects.new('f',disc.data); S.collection.objects.link(f); fl.append((f,R.uniform(.05,.6),R.uniform(0,2*PI),R.uniform(.012,.03),R.uniform(0,1),R.uniform(0,6)))
cam=setup(540,960,8,(.30,.2,.14),.55); area((1.6,3.2,1.8),(0,0,0),1.4,(1,.86,.62),120); area((-2.6,2.4,-1.4),(0,0,0),1.2,(.5,.62,1),46); area((.2,2.6,-2.6),(0,0,0),.8,(1,.75,.4),60)
def fn(t,u):
    look(cam,(.0,2.9-.75*u,1.9-.45*u),(0,.05,.02),38); a=t*4.2*(1-.45*u); pan.rotation_euler=Euler((.07*math.cos(a),.07*math.sin(a),0)); w.rotation_euler=pan.rotation_euler
    for v,b in zip(w.data.vertices,base): r=math.hypot(b.x,b.y); an=math.atan2(b.y,b.x); v.co.z=b.z+.022*math.sin(an*3-a*1.5+r*9)*r/.7*(1-.5*u)+.03*(r/.7)**2
    w.data.update()
    for m,r,q,s in mdp: k=q+a*(1.15-r*.5); d=1-.75*u; m.location=(r*math.cos(k),r*math.sin(k),.06+.02*math.sin(q*9)); m.scale=(s*d,)*3
    for f,r,q,s,d,e in fl: k=max(0,min(1,(u*1.7-d*.6))); rr=r*(1-k)+(.12+r*.42)*k; an=(q+a*(1.2-r*.6))*(1-k)+(-1.3+(q-3.14)*.38+a*.0)*k; f.location=(rr*math.cos(an),rr*math.sin(an),.12*(1-k)+.058); f.rotation_euler=Euler((math.sin(e+t*3)*.8*(1-k)+.12*math.sin(e),math.cos(e+t*4)*.8*(1-k),e)); f.scale=(s*1.15,s*1.15,s)
shoot(645,718,fn,'dhahab/frames',2)
