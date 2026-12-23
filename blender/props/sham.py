# شمشوم (وحش الشم) + عمارات بشبابيك مسدودة + أكل. python3 sham.py out.glb   (Z لفوگ، الوجه = -Y)
import sys, os; sys.path.insert(0,''+os.path.dirname(os.path.abspath(__file__))+''); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, math, random
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import houses as h
from houses import box, cyl, node, fin
m=h.mat; pi=math.pi
def sph(x,y,z,rx,ry,rz,mt,seg=24,rot=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(x,y,z),segments=seg,ring_count=seg//2); o=bpy.context.object; o.scale=(rx,ry,rz)
    if rot: o.rotation_euler=rot
    bpy.ops.object.transform_apply(location=False,rotation=True,scale=True); return fin(o,mt,0,True)
def tor(x,y,z,R,r,mt,rot=(0,0,0),seg=28):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=(x,y,z),rotation=rot,major_segments=seg,minor_segments=10); return fin(bpy.context.object,mt,0,True)
def blob(parts,mt,vox,ratio=.5,it=12):
    st=len(h.cur)
    for p in parts: sph(*p,mt,20)
    obs=h.cur[st:]; del h.cur[st:]
    for o in bpy.context.selected_objects: o.select_set(False)
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]; bpy.ops.object.join(); o=bpy.context.object
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; bpy.ops.object.modifier_apply(modifier='r')
    s=o.modifiers.new('s','SMOOTH'); s.iterations=it; s.factor=.6; bpy.ops.object.modifier_apply(modifier='s')
    d=o.modifiers.new('d','DECIMATE'); d.ratio=ratio; bpy.ops.object.modifier_apply(modifier='d')
    for p in o.data.polygons: p.use_smooth=True
    h.cur.append(o); return o
def fur(o,mats,n,ln,w,R,skip=lambda c,nr:False):
    """tufts of fur standing on the skin of o, all in one mesh per colour"""
    me=o.data; P=[(q.center.copy(),q.normal.copy(),q.area) for q in me.polygons]; tot=sum(a for _,_,a in P); acc=[];s=0
    for c,nr,a in P: s+=a; acc.append(s)
    import bisect; B=[([],[]) for _ in mats]
    for i in range(n):
        c,nr,_=P[bisect.bisect(acc,R.random()*tot)%len(P)]
        c=o.matrix_world@c
        if skip(c,nr): continue
        V,F=B[i%len(mats)]; d=(nr+Vector((R.uniform(-.35,.35),R.uniform(-.25,.35),-.75))).normalized(); t=nr.cross(Vector((0,0,1))); t=t.normalized() if t.length>.01 else Vector((1,0,0)); u=nr.cross(t).normalized(); L=ln*R.uniform(.65,1.25); W=w*R.uniform(.7,1.2); k=len(V); b=c-nr*.03
        V+= [b+t*W,b+u*W*.5+nr*W*.6,b-t*W,b-u*W*.5,b+nr*L*.45+d*L*.35+t*W*.55,b+nr*L*.5+d*L*.35+nr*W*.4,b+nr*L*.45+d*L*.35-t*W*.55,b+nr*L*.4+d*L*L*.0+d*L]
        F+= [(k,k+1,k+5,k+4),(k+1,k+2,k+6,k+5),(k+2,k+3,k+6),(k+3,k,k+4),(k+3,k+4,k+6),(k+4,k+5,k+7),(k+5,k+6,k+7),(k+6,k+4,k+7)]
    for (V,F),mt in zip(B,mats):
        me=bpy.data.meshes.new('fur'); me.from_pydata([tuple(v) for v in V],[],F); q=bpy.data.objects.new('fur',me); bpy.context.collection.objects.link(q); fin(q,mt,0,True)
def build(lod=1):
    F1,F2,F3,CR,NO,NO2,BK,WH,PK,HN=m('8a5fd0'),m('7448b8'),m('a583e6'),m('f6d7a8'),m('ff8fa3'),m('e8708a'),m('1d1622'),m('fbf8ee'),m('e25a72'),m('ffcf6a')
    R=random.Random(5)
    # ---- body+head in one: 2.5 tall, 2.0 wide; feet at z=0 ----
    b=blob([(0,0,1.05,1.0,.86,.95),(0,-.02,1.75,.86,.76,.78),(-.42,.1,.55,.5,.55,.5),(.42,.1,.55,.5,.55,.5)],F1,.07,.55)
    fur(b,[F1,F2,F3],int(1500*lod),.26,.062,R,lambda c,nr:(nr.y<-.35 and abs(c.x)<.62 and .45<c.z<2.32 and not (abs(c.x)>.5 and c.z<1.2)))
    sph(0,-.42,.98,.62,.52,.66,CR,24)                       # belly
    node('sbody')
    # nose: huge, pink, two nostrils
    blob([(0,.02,.12,.3,.3,.34),(0,-.04,-.1,.36,.34,.3),(0,-.02,.3,.2,.22,.22)],m('2b2140'),.045,.6,10)
    for s in (-1,1): sph(s*.15,-.29,-.2,.07,.05,.055,m('120c1c'),14)
    sph(-.1,-.27,.22,.09,.035,.06,m('b9a9e0'),12); sph(.03,-.31,.1,.035,.015,.025,m('b9a9e0'),8); node('snose')
    sph(0,0,0,.27,.2,.3,WH,24); node('seye'); sph(0,-.15,-.02,.15,.075,.18,BK,20); sph(.05,-.215,.06,.05,.02,.06,WH,10); sph(-.05,-.21,-.07,.022,.012,.028,WH,8); node('spup')
    import bmesh
    sph(0,0,0,.3,.235,.33,F2,24); o=h.cur[-1]; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<.0],context='VERTS'); bm.to_mesh(o.data); bm.free(); q=o.modifiers.new('t','SOLIDIFY'); q.thickness=.03; node('slid')
    sph(0,0,0,.42,.16,.24,BK,24); sph(0,-.07,-.12,.24,.1,.1,PK,16)
    for s in (-1,1): c=cyl(s*.2,-.1,.17,.065,.14,WH,10,r2=.01); c.rotation_euler.x=pi
    node('smouth')
    cu=bpy.data.curves.new('s','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.034; cu.bevel_resolution=3; cu.use_fill_caps=True; sp=cu.splines.new('POLY'); sp.points.add(16)
    for i in range(17): t=i/16; sp.points[i].co=((t-.5)*.72,-.05*math.sin(t*pi),-.13*math.sin(t*pi),1)
    o=bpy.data.objects.new('s',cu); bpy.context.collection.objects.link(o)
    for z in bpy.context.selected_objects: z.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH'); fin(bpy.context.object,BK,0,True); node('ssmile')
    # ear, arm, foot, tail (pivot at the root)
    b=blob([(0,0,.1,.17,.12,.2),(0,0,.36,.2,.1,.26),(0,0,.6,.13,.08,.18)],F1,.045,.6,6); sph(0,-.075,.36,.11,.05,.2,CR,14); fur(b,[F1,F2],int(160*lod),.16,.045,R,lambda c,nr:nr.y<-.3); node('sear')
    b=blob([(0,0,-.05,.2,.2,.22),(0,-.02,-.32,.17,.17,.26),(0,-.05,-.6,.19,.19,.18)],F1,.045,.6,6); fur(b,[F1,F2,F3],int(240*lod),.18,.05,R,lambda c,nr:c.z<-.58)
    for a in (-1,0,1): sph(a*.1,-.13,-.72,.062,.075,.085,CR,12)
    node('sarm')
    b=blob([(0,.02,.13,.27,.33,.16),(0,-.2,.1,.25,.2,.13)],F2,.045,.6,6)
    for a in (-1,0,1): sph(a*.15,-.38,.09,.085,.09,.075,CR,12)
    node('sfoot')
    b=blob([(0,.1,0,.16,.2,.16),(0,.35,.12,.15,.2,.16),(0,.55,.36,.17,.17,.22),(0,.6,.64,.2,.2,.22)],F1,.05,.6,6); fur(b,[F1,F2,F3],int(260*lod),.22,.055,R); node('stail')
    b=blob([(0,0,0,.13,.12,.12)],F2,.05,.7,3); fur(b,[F1,F3,F2],int(70*lod),.34,.05,R,lambda c,nr:nr.z<0); node('stuft')
    # ---- buildings (front -Y), windows nailed shut ----
    WD,WD2,CRM,TQ,DK=m('9a6a3e'),m('6f4728'),m('f3e2bd'),m('2f8f98'),m('4a3426')
    def bld(name,w,d,fl,wall,wall2,door,top):
        H=2.7*fl+.3; box(0,0,H/2,w,d,H,wall,.05); box(0,0,.2,w+.16,d+.16,.4,CRM,.03); y=-d/2; r=random.Random(name)
        for _ in range(int(w*H*2.6)): box(r.uniform(-w/2+.2,w/2-.2),y-.01+r.uniform(-.01,.01),round(r.uniform(.6,H-.3)/.14)*.14,.26,.05,.1,wall2,.01)
        box(0,y-.03,1.15,1.15,.12,2.1,DK,.03); box(0,y-.08,1.1,.95,.1,1.9,door,.02); box(0,y-.14,1.55,.6,.03,.5,m('caa06a'),.01); sph(.34,y-.16,1.05,.05,.05,.05,m('f0b93a'),8); box(0,y-.4,2.42,1.7,.8,.1,TQ,.02)
        for f in range(fl):
            z=2.7*f+1.65
            for x in ((-w*.33,w*.33) if f==0 else (-w*.3,0,w*.3) if w>3.6 else (-w*.24,w*.24)):
                box(x,y-.03,z,.86,.1,1.05,DK,.02); box(x,y-.06,z,.7,.08,.9,m('1d2433'),0); box(x,y-.12,z-.58,1.05,.26,.09,CRM,.02)
                for q,a in ((.24,.12),(-.05,-.1),(-.3,.07)): b=box(x,y-.13,z+q,.98,.05,.17,WD if q>0 else WD2,.012); b.rotation_euler.y=a
            if f: box(0,0,2.7*f+.1,w+.1,d+.1,.12,CRM,.02)
        if top=='shan':
            z=2.7*(fl-1)+1.55; box(0,y-.42,z,w*.6,.84,1.5,WD2,.03)
            for i in range(7): box(-w*.3+.12+i*(w*.6-.24)/6,y-.86,z,.09,.05,1.25,WD,.01)
            box(0,y-.42,z+.82,w*.68,1.05,.14,TQ,.03); box(0,y-.42,z-.82,w*.66,.95,.14,CRM,.03)
        box(0,0,H+.07,w+.24,d+.24,.16,CRM,.03); n=int(w/.6)
        for i in range(n+1): box(-w/2+.12+i*(w-.24)/n,y+.06,H+.3,.3,.2,.32,wall,.03)
        if top=='tank': cyl(w*.2,.4,H+.7,.42,.95,m('9aa3ad'),18); 
        for i in range(3): cyl(-w*.3+i*.3,.6,H+.45,.03,.8,DK,6)
        node(name)
    bld('b1',3.6,3.2,2,m('dba873'),m('c58f58'),m('2f7f8f'),'shan'); bld('b2',4.2,3.2,3,m('e6cfa2'),m('d1b27c'),m('a8403a'),'tank'); bld('b3',3.4,3.2,3,m('c98d66'),m('b37650'),m('4f7f52'),'shan'); bld('b4',3.9,3.2,2,m('d9bd8e'),m('c3a26c'),m('5a6fc0'),'tank')
    # ---- food ----
    c=cyl(0,0,0,.15,.62,m('f0d9a4'),18,(0,0,0),r2=.2); cyl(0,0,-.13,.165,.4,m('fbf8f0'),18,r2=.19); tor(0,0,.02,.186,.012,m('d8483a'))
    for i in range(6): a=i*pi/3; sph(.09*math.cos(a),.09*math.sin(a),.34,.075,.075,.075,m('9a6232' if i%2 else 'b0743c'),10)
    for i in range(7): a=i*.9+.4; sph(.13*math.cos(a),.13*math.sin(a),.33,.05,.02,.07,m('5fae4a'),8)
    for i in range(3): a=i*2.1; sph(.05*math.cos(a),.05*math.sin(a),.4,.05,.05,.035,m('e2432f'),8)
    node('lafa')
    cyl(0,0,.03,.42,.05,WH,28,r2=.46); 
    for i in range(14): a=i*2.4; r_=.06*math.sqrt(i)*1.4; sph(r_*math.cos(a),r_*math.sin(a),.12+.05*(i<5),.1,.06,.055,m('5f8f3a' if i%3 else '7fa84c'),8,(0,0,a))
    node('dolma')
    cyl(0,0,.03,.5,.05,m('c98436'),28,r2=.54); sph(0,0,.07,.42,.26,.07,m('d98a3c'),18); sph(0,-.02,.12,.3,.17,.05,m('b5602a'),14); 
    for i in range(4): sph(-.2+i*.13,.02,.17,.05,.05,.02,m('ffe06a'),8)
    c=cyl(.42,0,.09,.16,.05,m('d98a3c'),3); node('fish')
    for i in range(4): cyl(.02*i,0,.04+i*.05,.3,.05,m('e0a458' if i%2 else 'd2924a'),22); 
    node('breads')
    blob([(0,0,.27,.34,.27,.27)],m('3f8f3f'),.05,.6,2); 
    for i in range(5): tor(0,0,.27,.275,.012,m('2a6a30'),(pi/2,0,i*pi/5))
    node('melon')
    cyl(0,0,.2,.3,.36,m('b8c0c8'),24,bev=.03); sph(0,0,.38,.3,.3,.09,m('b8c0c8'),20); sph(0,0,.49,.05,.05,.05,DK,10)
    for s in (-1,1): tor(s*.33,0,.26,.07,.02,DK,(pi/2,0,0),12)
    node('pot')
    cyl(0,0,.09,.06,.18,m('c8502a'),14,r2=.075); cyl(0,0,.015,.11,.02,WH,18); node('chai')
    cyl(0,0,1.5,.07,3.0,DK,10); sph(0,0,3.1,.26,.26,.26,m('ffd987',2.0),18); cyl(0,0,3.36,.3,.1,DK,20); node('flamp')
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); build()
    if sys.argv[-1].endswith('.glb'): bpy.ops.export_scene.gltf(filepath=sys.argv[-1],export_format='GLB',export_apply=True,export_yup=True)
    else:
        O=bpy.data.objects; sc=bpy.context.scene
        def P(n,x,y,z,s=1,cp=False,rot=None):
            o=O[n].copy() if cp else O[n]
            if cp: sc.collection.objects.link(o)
            o.location=(x,y,z); o.scale=(s,)*3
            if rot: o.rotation_euler=rot
            return o
        x,y=0,-9; P('sbody',x,y,0); P('snose',x,y-.86,1.52)
        for s in (-1,1): c=s>0; P('seye',x+s*.33,y-.66,1.98,1,c); P('spup',x+s*.33,y-.68,1.98,1,c); P('slid',x+s*.33,y-.66,1.98,1,c,(-.25,0,0)); P('sear',x+s*.55,y+.05,2.3,1,c,(0,s*.5,0)); P('sarm',x+s*.95,y-.1,1.35,1,c,(0,-s*.35,0)); P('sfoot',x+s*.42,y-.25,0,1,c)
        P('ssmile',x,y-.86,1.12); P('stail',x,y+.75,.6); P('stuft',x,y,2.5); P('smouth',3,y,1)
        for i,n in enumerate(('b1','b2','b3','b4')): P(n,-7+i*4.6,0,0)
        for i,n in enumerate(('lafa','dolma','fish','breads','melon','pot','chai')): P(n,-3.6+i*.5 if i<4 else 1.9+(i-4)*.8,-11.5 if i<4 else -11.3,.35 if n=='lafa' else 0)
        bpy.ops.mesh.primitive_plane_add(size=200); bpy.context.object.data.materials.append(m('c9b490'))
        w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(.5,.7,1,1)
        l=bpy.data.lights.new('s','SUN'); l.energy=3.5; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=(.9,0,-.6)
        c=bpy.data.cameras.new('c'); c.lens=35; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=(0,-17.5,2.6); o.rotation_euler=(1.54,0,0); sc.camera=o
        sc.render.engine='CYCLES'; sc.cycles.samples=14; sc.cycles.use_denoising=True; sc.render.resolution_x=1300; sc.render.resolution_y=800; sc.view_settings.view_transform='Standard'; sc.render.filepath='/tmp/sham.png'; bpy.ops.render.render(write_still=True)
