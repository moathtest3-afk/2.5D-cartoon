# بيوت الحارة: بيت صغير + قطع قصر تطلع وحدة وحدة + ثلاجة/كارتونة/فانوس/غيمة/مدرسة. python3 houses.py out.glb
import bpy, math, random, sys
def lin(h): return tuple(((int(h[i:i+2],16)/255)**2.2) for i in (0,2,4))+(1,)
_m={}
def mat(h,emit=0,rough=.8,metal=0):
    k=(h,emit)
    if k not in _m:
        m=bpy.data.materials.new('m'+h+('e' if emit else '')); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin(h); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
        if emit: b.inputs['Emission Color'].default_value=lin(h); b.inputs['Emission Strength'].default_value=emit
        _m[k]=m
    return _m[k]
cur=[]
def fin(o,m,bev,smooth=False):
    o.data.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
    cur.append(o); return o
def box(x,y,z,sx,sy,sz,m,bev=.03,rz=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=(0,0,rz)); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin(o,m,bev)
def cyl(x,y,z,r,d,m,v=24,rot=(0,0,0),r2=None,bev=0):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d,location=(x,y,z),rotation=rot)
    else: bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r2,depth=d,location=(x,y,z),rotation=rot)
    return fin(bpy.context.object,m,bev,v>10)
def onion(x,y,z,r,m,gold):
    pr=[(1,0),(1.12,.22),(1.1,.5),(.9,.85),(.55,1.15),(.22,1.36),(.05,1.6),(0,1.75)]; n=28; V=[];F=[]
    for a,h in pr:
        for i in range(n): t=i/n*2*math.pi; V.append((x+a*r*math.cos(t),y+a*r*math.sin(t),z+h*r))
    for j in range(len(pr)-1):
        for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.new('d'); me.from_pydata(V,[],F); o=bpy.data.objects.new('d',me); bpy.context.collection.objects.link(o); fin(o,m,0,True)
    cyl(x,y,z-.04,r*1.08,.12,gold,28); bpy.ops.mesh.primitive_uv_sphere_add(radius=r*.12,location=(x,y,z+1.85*r),segments=12,ring_count=8); fin(bpy.context.object,gold,0,True)
def spire(x,y,z,r,h,m,gold,fl,v=20):
    cyl(x,y,z+h/2,r,h,m,v,r2=.03)
    for k in (0,.33,.62): cyl(x,y,z+h*k+.03,r*(1-k)*1.03+.03,.09,mat('f3e2bd'),v)
    cyl(x,y,z+h+.4,.035,1.0,gold,8); box(x+.42,y,z+h+.66,.8,.03,.46,fl,.01)
def node(name,origin=(0,0,0)):
    global cur
    for o in bpy.context.selected_objects: o.select_set(False)
    for o in cur:
        bpy.context.view_layer.objects.active=o
        for md in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
    for o in cur: o.select_set(True)
    bpy.context.view_layer.objects.active=cur[0]; bpy.ops.object.join(); o=bpy.context.object; o.name=name; o.data.name=name
    bpy.context.scene.cursor.location=origin; bpy.ops.object.origin_set(type='ORIGIN_CURSOR'); cur=[]; return o
def build():
    BR,BR2,DK,TQ,GD,GL,CR=mat('d9a56a'),mat('c98f55'),mat('7a4a2c'),mat('2f9aa0'),mat('f0b93a',0,.35,.0),mat('ffd987',1.2),mat('f3e2bd')
    BL=mat('35507e'); WH=mat('f4f1e8'); GY=mat('9aa3ad')
    R=random.Random(3)
    def bricks(x0,x1,y,z0,z1,n):           # raised bricks on the front wall
        for _ in range(n): box(R.uniform(x0,x1),y+R.uniform(-.012,.012),round(R.uniform(z0,z1)/.13)*.13,.26,.05,.1,BR2,.012)
    def win(x,y,z,w,h,lit=True):
        box(x,y,z,w+.18,.1,h+.18,DK,.02); box(x,y-.04,z,w,.08,h,GL if lit else BL,.01); box(x,y-.09,z,.05,.05,h,DK,0); box(x,y-.09,z,w,.05,.05,DK,0); box(x,y-.1,z-h/2-.12,w+.3,.24,.08,CR,.02)
    def shan(x,y,z,w,h):                    # shanasheel bay
        box(x,y-.32,z,w,.64,h,DK,.03); n=max(3,int(w/.28))
        for i in range(n):
            for r in (0,1): box(x-w/2+(i+.5)*w/n,y-.66,z-h*.22+r*h*.46,w/n*.62,.05,h*.36,GL if (i+r)%2 else TQ,.015)
        box(x,y-.34,z+h/2+.06,w+.24,.86,.12,TQ,.03); box(x,y-.32,z-h/2-.06,w+.14,.74,.12,BR2,.03)
        for s in (-1,1): box(x+s*w*.36,y-.24,z-h/2-.26,.12,.4,.3,DK,.03)
    def arch(x,y,z,w,h,m):
        box(x,y,z+h*.35,w,.1,h*.7,m,.0); cyl(x,y,z+h*.7,w/2-.004,.09,m,24,(math.pi/2,0,0))
    def parapet(x0,x1,y0,y1,z,m,s=.34):
        for y in (y0,y1):
            n=max(3,int((x1-x0)/.62))
            for i in range(n+1): box(x0+(x1-x0)*i/n,y,z+s/2,.32,.22,s,m,.04)
        for x in (x0,x1):
            n=max(2,int((y1-y0)/.62))
            for i in range(1,n): box(x,y0+(y1-y0)*i/n,z+s/2,.22,.32,s,m,.04)
    # small home 2.6 x 2.2 x 2.1
    box(0,0,1.0,2.6,2.2,2.0,BR,.05); box(0,0,.12,2.76,2.36,.24,CR,.03); box(0,0,2.06,2.82,2.42,.16,CR,.04); parapet(-1.25,1.25,-1.05,1.05,2.12,BR,.26); bricks(-1.1,1.1,-1.11,.4,1.8,26)
    box(-.55,-1.12,.86,.98,.1,1.6,DK,.03); win(.68,-1.13,1.2,.56,.6); cyl(.9,.5,2.6,.32,.7,GY,18); box(-.55,-1.4,.06,1.1,.5,.12,CR,.03)
    node('home'); box(-.55,-1.17,.84,.82,.07,1.46,TQ,.02); 
    for k in (-1,1): box(-.55,-1.21,.84+k*.34,.56,.03,.46,mat('267f86'),.01)
    cyl(-.26,-1.24,.84,.04,.08,GD,10,(math.pi/2,0,0)); node('home_door',(-.96,-1.17,0))
    # palace pieces (front = -Y)
    box(0,0,1.6,7.4,4.2,3.2,BR,.06); box(0,0,.16,7.8,4.6,.32,CR,.04); box(0,0,3.26,7.7,4.5,.2,CR,.04); bricks(-3.5,3.5,-2.11,.5,3,80); parapet(-3.6,3.6,-2.05,2.05,3.34,BR)
    arch(0,-2.14,.3,2.3,2.7,CR); arch(0,-2.19,.3,1.8,2.4,DK)
    for x in (-2.7,2.7): arch(x,-2.14,.6,1.3,2.0,TQ); arch(x,-2.18,.75,.95,1.6,GL)
    for i in range(3): box(0,-2.5-.28*i,.3-.1*i-.05,2.6+.4*i,.4,.1,CR,.02)
    node('p0')
    for s in (-1,1): box(s*.42,-2.26,1.2,.8,.07,1.8,TQ,.03); cyl(s*.12,-2.32,1.2,.05,.08,GD,10,(math.pi/2,0,0)); node('pdoor'+('L' if s<0 else 'R'),(s*.84,-2.26,0))
    box(0,.2,1.3,5.6,3.4,2.6,BR,.06); box(0,.2,2.66,5.9,3.7,.18,CR,.04); bricks(-2.6,2.6,-1.51,.2,2.4,50); parapet(-2.75,2.75,-1.45,1.85,2.74,BR); shan(0,-1.5,1.3,2.2,1.5)
    for x in (-2,2): win(x,-1.53,1.35,.7,1.1)
    node('p1')
    box(0,.3,1.2,3.8,2.8,2.4,BR,.06); box(0,.3,2.46,4.1,3.1,.18,CR,.04); bricks(-1.7,1.7,-1.11,.2,2.2,34); parapet(-1.85,1.85,-1.05,1.65,2.54,BR); win(-1.1,-1.13,1.25,.6,1.0); win(1.1,-1.13,1.25,.6,1.0); shan(0,-1.1,1.3,1.1,1.3); node('p2')
    RD=mat('c8472f'); OR=mat('ff7a1a')
    box(0,0,.45,2.7,2.2,.9,CR,.05)
    for x in (-.75,0,.75): box(x,-1.1,.48,.42,.1,.56,DK,.02); box(x,-1.14,.48,.32,.08,.46,GL,.01)
    cyl(0,0,1.9,2.05,2.0,RD,4,r2=.05); cur[-1].rotation_euler.z=math.pi/4; cur[-1].scale.y=1
    box(0,0,.95,3.05,2.95,.12,DK,.03); cyl(0,0,3.3,.04,1.2,GD,8); box(.62,0,3.62,1.15,.03,.62,OR,.01); node('pdome')
    def tower(name,h,r):
        cyl(0,0,h/2,r,h,BR,20,bev=.02)
        for z in [h*k for k in (.3,.6,.93)]: cyl(0,0,z,r*1.12,.18,CR,24)
        for i in range(int(h*6)): a=R.uniform(-math.pi,0); box(r*math.cos(a),r*math.sin(a),R.uniform(.3,h*.9),.07,.26,.11,BR2,.01,a)
        for z in (h*.45,h*.76): box(0,-r-.01,z,.36,.12,.8,DK,.02); box(0,-r-.05,z,.26,.1,.68,GL,.02)
        cyl(0,0,h+.1,r*1.35,.22,DK,24); 
        for i in range(8): a=i/8*2*math.pi; cyl(r*1.1*math.cos(a),r*1.1*math.sin(a),h+.6,.07,.85,CR,8)
        cyl(0,0,h+1.06,r*1.35,.16,CR,24); spire(0,0,h+1.14,r*1.42,r*3.0,TQ if name=='tw2' else RD,GD,OR); node(name)
    tower('tw1',7.5,.85); tower('tw2',12.5,.72)
    # props
    box(0,0,.95,.86,.76,1.84,WH,.09); box(0,-.4,1.38,.8,.06,.82,mat('dfe7ea'),.04); box(0,-.4,.52,.8,.06,.76,mat('dfe7ea'),.04); box(-.3,-.46,1.2,.05,.06,.4,GY,.02); box(-.3,-.46,.7,.05,.06,.3,GY,.02); box(.15,-.44,1.5,.2,.03,.2,mat('e2543c'),.02); node('fridge')
    box(0,0,.32,.9,.7,.62,mat('c99a5e'),.02); box(0,-.36,.32,.12,.02,.62,mat('e8cf9a'),0); box(0,-.36,.66,.9,.3,.03,mat('b98848'),.01).rotation_euler.x=.5; box(0,.36,.66,.9,.3,.03,mat('b98848'),.01).rotation_euler.x=-.5; node('carton')
    cyl(0,0,.06,.2,.12,GD,20); cyl(0,0,.3,.15,.36,mat('ffe9a8',2.2),16); cyl(0,0,.52,.2,.08,GD,20); cyl(0,0,.62,.12,.16,GD,16,r2=.04)
    for i in range(4): a=i*math.pi/2+.4; cyl(.17*math.cos(a),.17*math.sin(a),.3,.018,.4,GD,8)
    bpy.ops.mesh.primitive_torus_add(major_radius=.13,minor_radius=.016,location=(0,0,.78),rotation=(math.pi/2,0,0)); fin(bpy.context.object,GD,0); node('lantern')
    for x,y,z,r in ((0,0,0,1),(1,.1,-.1,.75),(-1,.05,-.1,.8),(1.8,0,-.25,.5),(-1.8,0,-.25,.5),(.4,-.3,.35,.7),(-.5,.2,.4,.65)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=20,ring_count=12); o=bpy.context.object; o.scale.z=.7; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); fin(o,mat('ffffff'),0,True)
    node('cloud')
    # school
    box(0,0,1.7,8,3,3.4,mat('e9d8b4'),.05); box(0,0,.15,8.3,3.3,.3,CR,.03); box(0,0,3.46,8.3,3.3,.2,mat('b8485a'),.04); box(0,-1.55,1.1,1.6,.1,2.1,DK,.03); box(0,-1.6,1.05,1.4,.08,1.9,mat('2f7f6a'),.02)
    for x in (-3,-1.8,1.8,3): win(x,-1.53,1.8,.8,1.0,False)
    cyl(0,-.9,4.6,.05,2.2,GY,8); node('school')
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); build()
    bpy.ops.export_scene.gltf(filepath=sys.argv[-1],export_format='GLB',export_apply=True,export_yup=True)
