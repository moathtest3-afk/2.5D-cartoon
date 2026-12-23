# الروبوتات + البرج + القناني + الأغراض. python3 robo.py out.glb   (Z لفوگ، الوجه = -Y)
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, math, random
from mathutils import Vector
import houses as h
from houses import box, cyl, node, fin
m=h.mat; pi=math.pi
def sph(x,y,z,rx,ry,rz,mt,seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(x,y,z),segments=seg,ring_count=seg//2); o=bpy.context.object; o.scale=(rx,ry,rz); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin(o,mt,0,True)
def tor(x,y,z,R,r,mt,rot=(0,0,0),seg=32):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=(x,y,z),rotation=rot,major_segments=seg,minor_segments=10); return fin(bpy.context.object,mt,0,True)
def rcube(x,y,z,sx,sy,sz,mt,bev):
    o=box(x,y,z,sx,sy,sz,mt,bev); o.modifiers[-1].segments=5
    for p in o.data.polygons: p.use_smooth=True
    return o
def bolts(pts,mt,r=.05,ax='y'):
    for x,y,z in pts: sph(x,y,z,r,r*.6 if ax=='y' else r,r,mt,10)
def build():
    ST,ST2,DK,OR,YL,CY,RD,BK,CR,TQ=m('8fa6b2'),m('6f8794'),m('3a4652'),m('f0802a'),m('f5c23a'),m('58e0ff',2.2),m('e2432f'),m('14181f'),m('f3e2bd'),m('2f9aa0')
    # ---- robot: 2.6 tall, origin on the ground ----
    rcube(0,0,1.25,1.25,.95,1.15,ST,.16); rcube(0,-.46,1.32,.8,.12,.5,DK,.05); 
    for i in range(3): cyl(-.24+i*.24,-.54,1.42,.07,.06,(RD,YL,m('5fd06a'))[i],14,(pi/2,0,0))
    for i in range(4): box(0,-.53,1.12+i*.055,.6,.03,.025,ST2,0)
    rcube(0,0,.64,1.02,.8,.2,DK,.05); cyl(0,0,1.92,.2,.2,DK,18); tor(0,0,1.88,.24,.05,OR); bolts([(s*.52,-.475,z) for s in (-1,1) for z in (.82,1.7)],YL)
    for s in (-1,1): sph(s*.66,0,1.58,.2,.24,.24,OR,18)
    node('rbody')
    for s in (-1,1): 
        rcube(s*.5,0,.3,.3,1.15,.56,DK,.2)
        for y in (-.36,0,.36): cyl(s*.66,y,.28,.15,.08,ST,16,(0,pi/2,0)); cyl(s*.7,y,.28,.06,.06,OR,10,(0,pi/2,0))
        for i in range(9): box(s*.5,-.5+i*.125,.585,.32,.05,.04,ST2,.01)
    node('rtrack')
    rcube(0,0,.52,1.3,1.0,.98,ST,.22); rcube(0,-.47,.54,1.06,.14,.7,DK,.1); rcube(0,-.52,.54,.94,.1,.58,BK,.08); cyl(0,0,1.12,.05,.3,DK,8); sph(0,0,1.34,.13,.13,.13,RD,16)
    for s in (-1,1): cyl(s*.7,0,.52,.2,.16,OR,20,(0,pi/2,0)); cyl(s*.8,0,.52,.1,.1,DK,14,(0,pi/2,0))
    box(0,.05,1.0,.9,.6,.06,ST2,.02); node('rhead')
    for i in range(5): tor(0,0,-.12-i*.12,.13,.05,ST2 if i%2 else DK,seg=16)
    rcube(0,0,-.86,.3,.3,.34,ST,.07); tor(0,0,-1.02,.13,.04,OR,seg=16)
    for a in (-1,0,1): b=box(a*.14,-.02 if a else .08,-1.2,.09,.12,.36,YL,.03); b.rotation_euler.y=-a*.35
    node('rarm')
    for i in range(7): tor(0,0,i*.13,.18,.03,m('b9c4cc'),(.12*(-1)**i,0,0),18)
    node('spring')
    # ---- glass jar: inner space 1.1 wide, 2.3 tall ----
    cyl(0,0,.14,.95,.28,DK,32,bev=.05); tor(0,0,.3,.86,.07,OR); cyl(0,0,.33,.78,.05,CY,32); cyl(0,0,2.98,.95,.3,DK,32,bev=.05); tor(0,0,2.82,.86,.07,OR); cyl(0,0,3.3,.3,.4,ST2,18); tor(0,0,3.4,.32,.05,YL)
    for i in range(3): a=pi/2+i*2*pi/3-pi/3+pi; 
    for s in (-1,1): cyl(s*.88,.2,1.55,.05,2.6,ST,8)
    node('jar')
    bpy.ops.mesh.primitive_cylinder_add(radius=.8,depth=2.55,location=(0,0,1.56),vertices=36,end_fill_type='NOTHING'); fin(bpy.context.object,m('bff2ff'),0,True); node('glass')
    # ---- tower ----
    cyl(0,0,.5,4.6,1.0,DK,40,bev=.12); cyl(0,0,6.5,3.6,12,ST2,40,r2=2.6,bev=.1)
    for z,r in ((2.2,3.6),(5.0,3.35),(8.0,3.1),(11,2.85)): tor(0,0,z,r,.2,OR,seg=48)
    cyl(0,0,13.6,3.9,2.4,ST,40,bev=.2); tor(0,0,12.5,3.9,.2,DK,seg=48); tor(0,0,14.8,3.9,.2,DK,seg=48)
    for i in range(12): a=i/12*2*pi; box(3.86*math.cos(a),3.86*math.sin(a),13.6,.16,1.1,1.2,CY,.05,a)
    cyl(0,0,15.6,2.6,1.4,ST2,36,r2=1.0); cyl(0,0,17.6,.12,3.0,DK,10); sph(0,0,19.2,.42,.42,.42,RD,20)
    for z in (15.9,16.7,17.5): tor(0,0,z+.8,.9-(z-15.9)*.3,.07,YL)
    rcube(0,-3.5,1.7,2.2,.8,3.0,DK,.15); box(0,-3.92,1.6,1.7,.1,2.6,BK,.05)
    for x,z in ((-1.4,6.6),(1.2,9.6),(-.9,3.9),(1.6,4.6)): box(x,-math.sqrt(max(.1,(3.5-(z/12)*.9)**2-x*x)),z,.8,.3,.8,YL,.05,-x*.25)
    R=random.Random(3)
    for i in range(60): a=R.uniform(pi*1.05,pi*1.95); z=R.uniform(1.4,12); r=3.6-(z-.5)/12; sph(r*math.cos(a),r*math.sin(a),z,.07,.07,.07,YL,8)
    node('tower')
    def gear(name,R_,mt):
        cyl(0,0,0,R_,.36,mt,32,(pi/2,0,0),bev=.03); cyl(0,-.02,0,R_*.55,.42,DK,28,(pi/2,0,0)); cyl(0,-.04,0,R_*.22,.5,YL,20,(pi/2,0,0)); n=12
        for i in range(n): a=i/n*2*pi; b=box(R_*1.07*math.cos(a),0,R_*1.07*math.sin(a),R_*.26,.34,R_*.26,mt,.03); b.rotation_euler.y=-a
        node(name)
    gear('gear1',1.3,OR); gear('gear2',.9,TQ)
    # ---- scanner gate, bolt, lamp, camera post ----
    for s in (-1,1): rcube(s*1.5,0,1.5,.42,.6,3.0,ST2,.1); box(s*1.27,-.05,1.5,.06,.4,2.4,CY,.02); rcube(s*1.5,0,.12,.8,.9,.24,DK,.05)
    rcube(0,0,3.15,3.5,.66,.62,ST,.12); box(0,-.35,3.15,2.3,.06,.42,BK,.03); sph(-1.45,-.3,3.15,.13,.1,.13,RD,14); sph(1.45,-.3,3.15,.13,.1,.13,m('5fd06a',1.4),14); node('gate')
    cyl(0,0,0,.5,.34,YL,6,(pi/2,0,0),bev=.04); cyl(0,-.19,0,.36,.08,ST2,24,(pi/2,0,0)); box(0,-.24,0,.5,.05,.09,BK,.01); node('bolt')
    cyl(0,0,1.7,.08,3.4,DK,10); rcube(0,-.25,3.35,.4,.8,.36,ST,.08); cyl(0,-.68,3.35,.15,.12,BK,18,(pi/2,0,0)); cyl(0,-.75,3.35,.07,.04,m('ff5040',2.5),14,(pi/2,0,0)); node('spy')
    cyl(0,0,1.5,.07,3.0,DK,10); sph(0,0,3.1,.26,.26,.26,m('ffe9b0',1.8),18); cyl(0,0,3.36,.3,.1,DK,20); node('lamp')
    # pipes + console for the lab
    rcube(0,0,.55,2.2,.8,1.1,ST2,.1); b=box(0,-.2,1.2,2.1,.8,.12,DK,.04); b.rotation_euler.x=.45
    for i in range(8): cyl(-.8+(i%4)*.5,-.32+(i//4)*.26,1.24+(i//4)*.13,.07,.08,(RD,YL,CY,OR)[i%4],12)
    rcube(0,.32,1.75,1.5,.14,.9,DK,.08); box(0,.24,1.75,1.3,.05,.72,m('2fd98a',1.0),.03); node('console')
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); build()
    if sys.argv[-1].endswith('.glb'): bpy.ops.export_scene.gltf(filepath=sys.argv[-1],export_format='GLB',export_apply=True,export_yup=True)
    else:
        O=bpy.data.objects; sc=bpy.context.scene
        def P(n,x,y,z,s=1,cp=False):
            o=O[n].copy() if cp else O[n]
            if cp: sc.collection.objects.link(o)
            o.location=(x,y,z); o.scale=(s,)*3; return o
        x=-4; P('rbody',x,-6,0); P('rtrack',x,-6,0); P('rhead',x,-6,2.0)
        for s in (-1,1): a=P('rarm',x+s*.78,-6,1.58,1,s>0); a.rotation_euler=(-.5 if s>0 else 0,s*-.25,0)
        P('jar',-1,-6,0); P('glass',-1,-6,0); O['glass'].hide_render=True; P('tower',8,4,0); P('gear1',1.5,-6,1.4); P('gear2',1.5,-6.3,3.4); P('gate',-8.5,-6,0); P('bolt',4,-7,.6); P('spy',5,-6,0); P('lamp',6,-6,0); P('console',8.5,-6,0); P('spring',-11.5,-6,0)
        bpy.ops.mesh.primitive_plane_add(size=200); bpy.context.object.data.materials.append(m('b9c0c8'))
        w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(.5,.7,1,1)
        l=bpy.data.lights.new('s','SUN'); l.energy=3.5; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=(.9,0,-.6)
        c=bpy.data.cameras.new('c'); c.lens=30; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=(-1,-24,5); o.rotation_euler=(1.53,0,0); sc.camera=o
        sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=True; sc.render.resolution_x=1300; sc.render.resolution_y=750; sc.view_settings.view_transform='Standard'; sc.render.filepath='/tmp/robo.png'; bpy.ops.render.render(write_still=True)
