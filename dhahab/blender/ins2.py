# عرگ الذهب ورا الغبار
import os; R0=os.environ['C25D']; os.chdir(R0)
exec(open('dhahab/blender/dhahab.py').read().split('\nbake()')[0]); exec(open('x/blender/ins.py').read())
O={o.name:o for o in OUT}
for o in O.values(): o.hide_render=True
def use(n,p,r=(0,0,0),s=1): o=O[n].copy(); S.collection.objects.link(o); o.hide_render=False; mv(o,p,r,s); return o
use('rwall2',(0,0,-.35)); use('vein',(0,0,-.27)); use('tfloor',(0,0,4)); lt=use('lantern',(-1.0,.52,1.0),(0,0,0),1.5)
for i in range(22): use(f'chunk{i%6}',(-1.9+(i%11)*.38+R.uniform(-.1,.1),.12+.22*(i//11),.6-.35*(i//11)+R.uniform(-.2,.4)),(i,i*2,i*3),R.uniform(.7,1.25))
du=pmat('du',(255,214,150),0,.9,1.2); mo=[]
for i in range(60): p=ell((0,0,0),(.008,.008,.008),du,sub=1); mo.append((p,R.uniform(-1.4,1.4),R.uniform(.4,2.8),R.uniform(-.1,1.6),R.uniform(0,6)))
cam=setup(540,960,9,(.10,.08,.16),.6); area((2.2,3.4,2.6),(0,1.5,0),1.0,(1,.84,.6),120); mvv=area((-1.8,2.2,1.8),(0,1.5,0),.5,(1,.7,.35),40); area((-2.6,1.0,1.6),(0,1.4,0),1.4,(.42,.52,1),34)
def fn(t,u):
    look(cam,(-.55+.75*u,1.55+.1*u,3.7-1.1*u),(.05,1.45+.08*u,-.1),44,3.2); mvv.location=V(-1.9+3.8*u,2.2,1.7); mvv.rotation_euler=(V(0,1.5,0)-mvv.location).to_track_quat('-Z','Y').to_euler()
    for p,x,y,z,e in mo: p.location=V(x+.1*math.sin(t+e),y+.12*math.sin(t*.8+e*2),z)
shoot(1349,1394,fn,'dhahab/frames',3)
