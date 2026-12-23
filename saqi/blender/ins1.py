# مقطع: الوتد يشرب ماي وينتفخ ويشگ الحجر (Cycles)
import os; R0=os.environ['C25D']; os.chdir(R0)
exec(open('saqi/blender/saqi.py').read().split('\nbake()')[0]); exec(open('x/blender/ins.py').read())
for o in OUT: o.hide_render=True
rk=pmat('rk',(176,142,132),0,.8); dk=pmat('dk',(70,62,72),0,.95); wd=pmat('wd',(176,116,66),0,.55); wr=pmat('wr',(112,70,40),0,.6); wt=pmat('wt',(150,215,250),0,.02,.05,.9,1.33); bg=pmat('bg',(44,36,54),0,.95)
nt=rk.node_tree; tx=nt.nodes.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value=9; tx.inputs['Detail'].default_value=8; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.45; bp.inputs['Distance'].default_value=.05; nt.links.new(tx.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal'])
def slab(x0,x1,y0,y1,seed,edge):   # بلوك صخر وجهه z، والحافة الداخلية خشنة
    o=box(((x0+x1)/2,(y0+y1)/2,-.5),(x1-x0,y1-y0,1.0),rk,.03); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=9,use_grid_fill=True); bm.to_mesh(o.data); bm.free()
    for v in o.data.vertices: q=v.co*1.9+Vector((seed,0,0)); v.co+=Vector((noise.noise(q),noise.noise(q+Vector((9,0,0)))*.7,noise.noise(q+Vector((0,9,0)))))*.075+Vector((0,0,round(noise.noise(q*2.2)*3)/3*.035))
    return o
# أربع قطع: فوگ (تنشگ لنصين) وجوه
U1=slab(-1.9,-.02,.17,2.1,1,0); U2=slab(.02,1.9,.17,2.1,1.4,0); L1=slab(-1.9,-.03,-2.1,-.17,5,0); L2=slab(.03,1.9,-2.1,-.17,5.3,0); box((0,0,-1.3),(6,6,.1),bg,0)
fillm=box((0,0,-.72),(4,.4,.5),dk,0)
ws=[]
for i,x in enumerate((-1.25,0,1.25)):
    p=[tuple(V(*q)) for q in [(-.26,-.15,.34),(.26,-.15,.34),(.26,.15,.34),(-.26,.15,.34),(-.15,-.05,-.75),(.15,-.05,-.75),(.15,.05,-.75),(-.15,.05,-.75)]]; me=bpy.data.meshes.new('w'); me.from_pydata(p,[],[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.03,segments=3,affect='EDGES'); bm.to_mesh(me); bm.free(); me.materials.append(wd); o=bpy.data.objects.new('w',me); S.collection.objects.link(o); o.location=V(x,0,0); g=[o]
    for r in (.05,.095,.14,.19):
        h=tube([(x+r*1.25*math.cos(a),r*.72*math.sin(a),.345) for a in [2*PI*k/36 for k in range(36)]],[.0055]*36,wr,5,closed=True); g.append(h); h['cx']=x
    ws.append((o,g[1:],x))
def drop(r): o=ell((0,0,0),(r,r,r),wt,sub=3); [setattr(p,'use_smooth',True) for p in o.data.polygons]; return o
fall=[(drop(R.uniform(.022,.045)),R.uniform(-1.35,1.35),R.random(),R.uniform(.36,.5)) for i in range(30)]; bead=[]
for i in range(46): x=R.choice((-1.25,0,1.25))+R.uniform(-.24,.24); bead.append((drop(R.uniform(.012,.028)),x,R.uniform(-.13,.13),R.random()))
chip=[(rockb((0,0,0),(R.uniform(.03,.09),)*3,rk,i,.5,2),R.uniform(-.5,.5),R.uniform(.2,1.9),R.uniform(-1.4,1.4),R.uniform(.4,2.2),R.uniform(1,3)) for i in range(34)]
cam=setup(540,960,10,(.10,.10,.17),.7,4); area((2.6,3.0,3.2),(0,0,0),1.2,(1,.80,.55),300); area((-3.0,.6,2.2),(0,0,0),1.5,(.42,.55,1),150); bk=area((0,0,-1.1),(0,0,1),1.2,(1,.5,.15),1)
def fn(t,u):
    sw=ez(min(1,max(0,(t-50.3)/1.9))); sp=max(0,t-52.45); kk=1-math.exp(-sp*9) if sp else 0
    look(cam,(.9-.8*u,.5-.35*u,5.2-1.5*u+(.03*math.sin(t*90) if 0<sp<.35 else 0)),(0,.05,0),40,4.0)
    g=.17*(.62*sw)+.05*kk
    for o,s in ((U1,1),(U2,1),(L1,-1),(L2,-1)): o.location=V(0,s*g,0); o.rotation_euler=(0,0,0)
    U1.location=V(-.13*kk,g,0); U2.location=V(.13*kk,g,0); U1.rotation_euler=Euler((0,-.05*kk,0)); U2.rotation_euler=Euler((0,.05*kk,0)); L1.location=V(-.05*kk,-g,0); L2.location=V(.05*kk,-g,0)
    for o,h,x in ws:
        k=(1+.22*sw,1+.95*sw); o.scale=(k[0],1,k[1])
        for r in h: r.location=V(x*(1-k[0]),0,0); r.scale=(k[0],1,k[1])
    bk.data.energy=6+90*kk+10*sw
    c=1-.42*sw; wd.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.434*c,.174*c,.054*c,1); wd.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.55-.35*sw
    for o,x,s,z in fall: y=1.9-((t*1.5+s)%1)*3.9; o.location=V(x,y,z); o.scale=(1,1,1.35); o.hide_render=sp>0
    for o,x,y,s in bead: k=max(0,min(1,(t-49.2-s*2.2)*2)); a=1-.45*(sw if (t-49.2-s*2.2)>1 else 0); o.location=V(x,y*(1+.95*sw),.35); o.scale=(k*a+.001,)*3
    for o,x,y,vx,vy,vz in chip: o.hide_render=sp<=0; o.location=V(x+vx*sp,y+vy*sp-3*sp*sp,.3+vz*sp); o.rotation_euler=Euler((sp*7+x,sp*5,y))
def ez(x): x=max(0,min(1,x)); return x*x*(3-2*x)
shoot(1178,1273,fn,'saqi/frames',3)
