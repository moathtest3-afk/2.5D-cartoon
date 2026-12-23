# الميدالية تذوب بالأسيد البرتقالي (Cycles)
import os; R0=os.environ['C25D']; os.chdir(R0)
exec(open('nobel/blender/nobel.py').read().split('\nbake()')[0]); exec(open('x/blender/ins.py').read())
O={o.name:o for o in OUT}
for o in O.values(): o.hide_render=True
gl=pmat('gl',(225,240,246),0,.02,0,1,1.12); lq=pmat('lq',(255,132,30),0,.0,0,1,1.05); gd=pmat('gdx',(255,186,56),1,.2,.12); tb=pmat('tb',(58,36,30),.1,.22); wl=pmat('wl',(40,74,84),0,.9); bub=pmat('bub',(255,232,190),0,.05,.25)
j=O['jarg']; j.hide_render=False; j.data.materials.clear(); j.data.materials.append(gl); O['jarc'].hide_render=False; O['jarc'].data.materials.clear(); O['jarc'].data.materials.append(gl)
l=lathe([(.001,.06),(.27,.06),(.308,.11),(.308,.52),(.001,.52)],lq,n=64)
m=O['medal']; m.hide_render=False
for p in m.data.polygons: p.use_smooth=True
m.data.materials.clear(); m.data.materials.append(gd); base=[v.co.copy() for v in m.data.vertices]
box((0,-.05,0),(8,.1,5),tb,0); box((0,2,-2.6),(9,6,.1),wl,0)
for i,(n,x,z) in enumerate([('bott0',-.62,-.7),('bott2',.6,-.75),('bott1',1.0,-.35),('bott6',-1.05,-.4)]): O[n].hide_render=False; mv(O[n],(x,0,z),(0,.3*i,0),1.15)
pt=[]
for i in range(130): o=rockb((0,0,0),(.011,.008,.006),gd,i,.5,1); pt.append((o,R.uniform(0,7),R.uniform(0,1),R.uniform(.03,.26),R.uniform(.5,1)))
bb=[(ell((0,0,0),(.009,.009,.009),bub,sub=2),R.uniform(0,7),R.uniform(0,1),R.uniform(.02,.27)) for i in range(40)]
cam=setup(540,960,8,(.30,.26,.24),.7,8); bpy.context.scene.cycles.transmission_bounces=7; bpy.context.scene.cycles.transparent_max_bounces=10
area((1.6,2.0,1.8),(0,.3,0),1.0,(1,.88,.7),60); area((-1.6,1.0,1.0),(0,.3,0),.8,(.5,.65,1),26); bk=area((0,.5,-1.3),(0,.35,0),.9,(1,.62,.25),10); bk.visible_camera=False; bk.visible_transmission=False
hb=bpy.data.objects.new('hb',bpy.data.meshes.new('hb')); bg=pmat('bgl',(255,170,90),0,.9,1.0); gg=ell((0,.45,-2.3),(1.0,1.0,.05),bg); gg.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.35
for o in (j,O['jarc'],l): o.visible_shadow=False
area((0,.5,1.7),(0,.3,0),.5,(1,.9,.7),14)
def fn(t,u):
    a=.5*u; look(cam,(.35-.3*u,.62-.06*u,1.75-.45*u),(0,.38,0),34,2.8); k=1-u*.72; m.location=V(0,.30,0); m.rotation_euler=Euler((.12*math.sin(t*2),0,.5+t*.5)); m.scale=(.19,)*3
    for v,b in zip(m.data.vertices,base):
        r=b.length; n=noise.noise(b*1.6+Vector((0,0,2)))*.5; d=noise.noise(b*5)*.22; v.co=Vector((b.x*(k+n*u*.6),b.y*(1-.35*u)*(1+d*u),b.z*(k+n*u*.6)))
    m.data.update()
    for o,q,s,r,w in pt:
        y=(t*.22*w+s)%1; rr=.05+(r-.0)*y*.95; o.location=V(min(rr,.27)*math.cos(q+t*1.1*w),.12+.02+y*.36,min(rr,.27)*math.sin(q+t*1.1*w)); o.rotation_euler=Euler((t*3+q,t*2,q)); sc=min(1,u*2.4+.15); o.scale=(sc,)*3
    for o,q,s,r in bb: y=(t*.6+s)%1; o.location=V(r*math.cos(q)*.95,.09+y*.42,r*math.sin(q)*.95)
shoot(527,573,fn,'nobel/frames',3)
