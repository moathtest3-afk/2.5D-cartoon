# العملاق اللي المدينة على ظهره + بيوت على ركايز + أغراض. python3 giant.py out.glb  (Z لفوگ، الوجه = -Y)
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, math, random
from mathutils import Vector
import houses as h
from houses import box, cyl, node, fin
m=h.mat; pi=math.pi
def sph(x,y,z,rx,ry,rz,mt,seg=28,rot=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(x,y,z),segments=seg,ring_count=seg//2); o=bpy.context.object; o.scale=(rx,ry,rz)
    if rot: o.rotation_euler=rot
    bpy.ops.object.transform_apply(location=False,rotation=True,scale=True); return fin(o,mt,0,True)
def blob(parts,mt,vox,ratio=.5):
    """parts: list of spheres/tubes -> one smooth remeshed skin"""
    st=len(h.cur); 
    for p in parts: sph(*p,mt,20)
    obs=h.cur[st:]; del h.cur[st:]
    for o in bpy.context.selected_objects: o.select_set(False)
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]; bpy.ops.object.join(); o=bpy.context.object
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; bpy.ops.object.modifier_apply(modifier='r')
    s=o.modifiers.new('s','SMOOTH'); s.iterations=14; s.factor=.6; bpy.ops.object.modifier_apply(modifier='s')
    d=o.modifiers.new('d','DECIMATE'); d.ratio=ratio; bpy.ops.object.modifier_apply(modifier='d')
    for p in o.data.polygons: p.use_smooth=True
    h.cur.append(o); return o
def build():
    SK,SK2,MO,MO2,WH,BK,DK,PK=m('9fae7c'),m('87966a'),m('5f8f3f'),m('77a84c'),m('fbf8ee'),m('231c1c'),m('6a7a52'),m('c9797a')
    WD,WD2,CR,TQ,RD,GD,BR=m('8a5a34'),m('6b4226'),m('f3e2bd'),m('2f9aa0'),m('c8472f'),m('f0b93a'),m('d9a56a')
    R=random.Random(8)
    def tuft(x,y,z,s,n=5,c=None):
        for i in range(n): a=i/n*2*pi+R.random(); r=s*.45; sph(x+math.cos(a)*r,y+math.sin(a)*r,z+R.uniform(-.1,.12)*s,s*R.uniform(.45,.62),s*R.uniform(.45,.62),s*R.uniform(.5,.75),c or (MO if i%2 else MO2),12)
    # ---- head: radius ~5, origin at its centre, face -Y ----
    blob([(0,0,0,5.6,4.8,4.7),(-3.1,-2.3,-1.7,2.4,2.4,2.0),(3.1,-2.3,-1.7,2.4,2.4,2.0),(0,-2.6,-2.7,3.4,2.4,1.9),(-2.1,-3.2,1.9,2.2,1.6,1.1),(2.1,-3.2,1.9,2.2,1.6,1.1),(-5.6,.4,.2,1.0,.8,1.7),(5.6,.4,.2,1.0,.8,1.7)],SK,.22,.45)
    blob([(0,-5.2,-.5,1.35,1.3,1.1),(-.95,-4.9,-.8,.75,.8,.65),(.95,-4.9,-.8,.75,.8,.65),(0,-4.4,.4,.8,.9,1.0)],SK2,.14,.5)
    for s in (-1,1):
        for k in range(5): tuft(s*(1.1+k*.62),-4.95+abs(k-1.5)*.13,2.55+.32*math.sin(k/4*pi),.72,4)
        sph(s*3.9,-3.95,-1.35,.85,.35,.5,PK,16)
    for i in range(26):
        a=R.uniform(0,2*pi); r=R.uniform(0,3.6); tuft(r*math.cos(a),r*math.sin(a)*.9+.7,math.sqrt(max(0,1-(r/5.6)**2))*4.6+.05,R.uniform(.6,1.05),4)
    for x,y in ((-1.6,1),(1.9,.6),(.2,2.4)): cyl(x,y,5.3,.13,1.4,WD,8); tuft(x,y,6.4,1.0,6,MO)
    node('ghead')
    sph(0,0,0,1.42,1.3,1.42,WH,28); node('geye'); sph(0,-1.05,0,.66,.34,.72,BK,20); sph(.22,-1.36,.26,.17,.08,.17,WH,10); node('gpupil')
    # lid: front half shell
    sph(0,0,0,1.56,1.46,1.56,SK,28); o=h.cur[-1]
    import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y>.02],context='VERTS'); bm.to_mesh(o.data); bm.free()
    so=o.modifiers.new('t','SOLIDIFY'); so.thickness=.1; bpy.context.view_layer.objects.active=o
    for i in range(7): a=pi+(.12+i/6*.76)*pi; bpy.ops.mesh.primitive_cone_add(radius1=.09,depth=.55,location=(1.5*math.cos(a),1.45*math.sin(a)-.12,-.12),rotation=(pi*.62,0,a+pi/2)); fin(bpy.context.object,BK,0)
    node('glid')
    sph(0,0,0,1.9,.5,1,BK,24); sph(0,-.12,-.42,1.15,.42,.42,PK,16); node('gmouth')
    cu=bpy.data.curves.new('s','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.17; cu.bevel_resolution=4; cu.use_fill_caps=True; sp_=cu.splines.new('POLY'); sp_.points.add(24)
    for i in range(25): t=i/24; sp_.points[i].co=(math.cos(pi+t*pi)*2.2,-.35*math.sin(t*pi),-.95*math.sin(t*pi),1)
    o=bpy.data.objects.new('s',cu); bpy.context.collection.objects.link(o); 
    for q in bpy.context.selected_objects: q.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH'); fin(bpy.context.object,BK,0,True)
    node('gsmile')
    # ---- body: lies along Y, back is flat-ish at z=0, belly down to -9 ----
    blob([(0,0,-5.2,9.5,15,5.6),(0,-9,-4.6,8.2,7,4.9),(0,9,-4.9,8.6,7.5,5.2),(0,-15,-3.6,4.6,4.5,3.8),(-6.5,-8.5,-5.2,4,4.5,4),(6.5,-8.5,-5.2,4,4.5,4),(-6.5,9,-5.4,4.4,5,4.2),(6.5,9,-5.4,4.4,5,4.2)],SK,.5,.5)
    bod=h.cur[-1]; bod.data.update(); from mathutils.bvhtree import BVHTree; tree=BVHTree.FromPolygons([bod.matrix_world@v.co for v in bod.data.vertices],[tuple(q.vertices) for q in bod.data.polygons])
    for i in range(230):
        x=R.uniform(-8.8,8.8); y=R.uniform(-15,16); loc,nr,_,ok=tree.ray_cast(Vector((x,y,20)),Vector((0,0,-1)))
        if ok and nr.z>.45: tuft(x,y,loc.z-.1,R.uniform(.8,1.5),4)
    node('gbody')
    for n,y in (('gfront',-8.5),('gback',9)):
        blob([(0,0,0,3.3,3.6,3.4),(0,-.1,-2.6,2.7,2.9,2.8),(0,-.2,-5.4,2.4,2.6,2.6),(0,-.7,-7.6,2.9,3.4,1.7)],SK,.32,.5)
        for i in (-1,0,1): sph(i*1.6,-3.5,-7.9,.85,.9,.8,CR,14)
        for i in range(6): tuft(R.uniform(-2,2),-2.4+R.uniform(-.4,.4),R.uniform(-4,1),.55,4)
        node(n)
    # ---- stilt houses (platform at z=3.2, front -Y) ----
    def stilt(name,w,d,hh,wall,door,roof):
        for x in (-w/2,w/2):
            for y in (-d/2,d/2): cyl(x,y,1.6,.11,3.3,WD,10); 
            b=box(x,0,1.5,.08,d*1.25,.08,WD2,.01); b.rotation_euler.x=.75
        for i in range(int((d+1.2)/.3)): box(0,-d/2-.55+i*.3,3.2,w+.9,.27,.1,WD if i%2 else WD2,.015)
        box(0,.35,3.25+hh/2,w,d-.7,hh,wall,.05); y0=.35-(d-.7)/2
        box(-w*.2,y0-.04,3.25+.75,.82,.1,1.5,WD2,.02); box(-w*.2,y0-.08,3.25+.72,.66,.1,1.36,door,.02); sph(-w*.2+.22,y0-.16,3.95,.05,.05,.05,GD,8)
        box(w*.25,y0-.04,3.25+1.0,.7,.1,.7,WD2,.02); box(w*.25,y0-.08,3.25+1.0,.54,.1,.54,m('ffd987',1.2),.01); box(w*.25,y0-.14,3.25+1.0,.05,.05,.54,WD2,0); box(w*.25,y0-.14,4.25,.54,.05,.05,WD2,0); box(w*.25,y0-.18,3.82,.86,.26,.12,WD,.02); 
        for i in range(4): tuft(w*.25-.3+i*.2,y0-.2,3.95,.14,3,RD if i%2 else MO)
        if roof=='cone': cyl(0,.35,3.25+hh+.65,w*.86,1.3,RD,4,r2=.05); h.cur[-1].rotation_euler.z=pi/4; cyl(0,.35,3.25+hh+1.5,.03,.6,GD,6)
        elif roof=='flat':
            box(0,.35,3.25+hh+.06,w+.3,d-.4,.14,CR,.03)
            for i in range(5): box(-w/2+.1+i*(w-.2)/4,y0,3.25+hh+.26,.26,.2,.28,wall,.03)
            cyl(w*.25,.7,3.25+hh+.45,.26,.6,m('9aa3ad'),14)
        else:
            for s in (-1,1): b=box(s*w*.27,.35,3.25+hh+.42,w*.72,d-.2,.12,TQ,.02); b.rotation_euler.y=s*.62
            box(0,.35,3.25+hh+.3,w*.7,d-.8,.5,wall,.02)
        for s in (-1,1): cyl(s*(w/2+.35),-d/2-.45,3.6,.045,.8,WD2,8)
        node(name)
    stilt('st1',2.5,2.6,2.0,BR,TQ,'flat'); stilt('st2',2.3,2.6,2.1,m('e9d8b4'),RD,'cone'); stilt('st3',2.7,2.8,1.9,m('c9d0b8'),m('5a6fc0'),'gable')
    # basket bed, kite with bread, slipper, broom, ladder, sign
    cyl(0,0,.32,.62,.64,m('c99a5e'),20,r2=.78)
    for z in (.1,.3,.5,.64): bpy.ops.mesh.primitive_torus_add(major_radius=.62+z*.25,minor_radius=.045,location=(0,0,z)); fin(bpy.context.object,m('a87840'),0,True)
    sph(0,0,.62,.62,.62,.14,CR,18)
    for s in (-1,1):
        b=cyl(s*.4,0,1.45,.02,1.75,WD2,6); b.rotation_euler.y=-s*.45
    node('basket')
    v=[(0,0,1.0),(.75,0,0),(0,0,-1.1),(-.75,0,0)]; me=bpy.data.meshes.new('k'); me.from_pydata(v,[],[(0,1,2),(0,2,3)]); o=bpy.data.objects.new('k',me); bpy.context.collection.objects.link(o); s_=o.modifiers.new('t','SOLIDIFY'); s_.thickness=.04; fin(o,RD,0); o.data.materials.append(GD); o.data.polygons[1].material_index=1
    box(0,-.03,0,1.5,.05,.05,WD2,0); box(0,-.03,-.05,.05,.05,2.05,WD2,0)
    for i in range(5): box(math.sin(i*1.3)*.16,0,-1.35-i*.26,.22,.03,.12,(TQ,GD,RD)[i%3],.01)
    node('kite'); cyl(0,0,0,.34,.1,m('e0a458'),20); 
    for i in range(3): sph(-.15+i*.15,0,.05,.05,.24,.03,m('c98436'),8)
    node('bread')
    sph(0,0,.05,.16,.34,.05,m('2f5fb0'),18); sph(0,-.12,.13,.17,.11,.09,RD,14); node('slipper')
    cyl(0,0,.95,.035,1.9,WD,8); cyl(0,0,.18,.3,.5,GD,12,r2=.08); cyl(0,0,.42,.1,.08,RD,12); node('broom')
    for x in (-.28,.28): cyl(x,0,1.65,.05,3.3,WD,8)
    for i in range(9): cyl(0,0,.3+i*.36,.04,.56,WD2,8,(0,pi/2,0))
    node('ladder')
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); build()
    if sys.argv[-1].endswith('.glb'): bpy.ops.export_scene.gltf(filepath=sys.argv[-1],export_format='GLB',export_apply=True,export_yup=True)
    else:
        O=bpy.data.objects; sc=bpy.context.scene
        for k in list(O): k.hide_render=False
        def P(n,x,y,z,s=1,copy=False):
            o=O[n].copy() if copy else O[n]; 
            if copy: sc.collection.objects.link(o)
            o.location=(x,y,z); o.scale=(s,)*3; return o
        P('gbody',-9,10,9); P('ghead',-9,-8,8.5)
        for s in (-1,1):
            a=P('geye',-9+s*2.05,-8-3.35,8.5+1.0,1,s>0); P('gpupil',-9+s*2.05,-11.55,9.5,1,s>0); l=P('glid',-9+s*2.05,-11.35,9.5,1,s>0); l.rotation_euler.x=-1.5 if s>0 else -.35
            P('gfront',-9+s*7,1.5,8,1,s>0); P('gback',-9+s*7,19,8,1,s>0)
        P('gsmile',-9,-8-4.75,8.5-2.3); P('gmouth',9,-10,1)
        P('st1',6,-6,0); P('st2',10,-6,0); P('st3',14,-6,0); P('basket',3,-10,0); P('kite',8,-10,8); P('bread',8,-10,6); P('slipper',6,-12,0,3); P('broom',12,-11,0); P('ladder',16,-10,0)
        bpy.ops.mesh.primitive_plane_add(size=200); bpy.context.object.data.materials.append(m('c9b98a'))
        w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(.5,.7,1,1)
        l=bpy.data.lights.new('s','SUN'); l.energy=3.5; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=(.9,0,-.6)
        c=bpy.data.cameras.new('c'); c.lens=30; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=(2,-38,9); o.rotation_euler=(1.5,0,0); sc.camera=o
        sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=True; sc.render.resolution_x=1300; sc.render.resolution_y=800; sc.view_settings.view_transform='Standard'; sc.render.filepath='/tmp/giant.png'; bpy.ops.render.render(write_still=True)
