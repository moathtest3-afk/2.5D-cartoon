# عدّة بناء المشاهد: أشكال مدوّرة الحواف بألوان رأسية، وبعدها خَبز إضاءة Cycles (مباشر+مرتد) بخريطة لكل مزاج، بلا حبيبات (OIDN)
import bpy, bmesh, math, random, os, sys, json, colorsys, numpy as np, cv2, time
from mathutils import Vector, Matrix, Euler, noise
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','web','models')
def hx(c,k=1):
    if isinstance(c,(tuple,list)): return tuple(c)
    c=c.lstrip('#'); c=''.join(q*2 for q in c) if len(c)==3 else c; f=lambda v:(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)*k; return tuple(f(int(c[i:i+2],16)/255) for i in(0,2,4))
class Set:
    def __init__(s,name,seed=1):
        bpy.ops.wm.read_factory_settings(use_empty=True); s.name=name; s.g={'near':[],'mid':[],'far':[],'emit':[]}; s.core=None; s.mov={}; s.R=random.Random(seed); s.x=Matrix(); s.cur='near'; s.em={}
        s.S=bpy.context.scene
    # transform stack
    def at(s,x=0,y=0,z=0,ry=0,k=1): s.x=Matrix.Translation((x,-z,y))@Matrix.Rotation(ry,4,'Z')@Matrix.Scale(k,4); return s
    # everything goes through bmesh into plain arrays (no bpy.ops per shape: thousands of parts in seconds)
    def _bm(s,b,c,to=None,jit=0,M0=None,smooth=True):
        to=to or s.cur; tag=None
        if isinstance(c,str) and c.startswith('@'): tag=c[1:]; to='emit'; col=(1,1,1)
        else: col=hx(c)
        if jit: h=s.R.uniform(-jit,jit); col=tuple(max(0,v*(1+h)) for v in col)
        if M0 is not None: b.transform(M0)
        b.transform(s.x); b.verts.index_update()
        if to=='near' and s.core:
            CO=s.core if isinstance(s.core[0],tuple) else [s.core]
            q=sum((v.co for v in b.verts),Vector())/len(b.verts); ok=any(x0<q.x<x1 and z0<-q.y<z1 for x0,x1,z0,z1 in CO)
            if not ok: to='mid'
        D=s.em.setdefault(tag,[]) if to=='emit' else s.g[to] if to in s.g else s.mov.setdefault(to,[])
        D.append(([tuple(v.co) for v in b.verts],[[v.index for v in f.verts] for f in b.faces],col)); b.free()
    def P(s,x,y,z,rot=(0,0,0)): return Matrix.Translation((x,-z,y))@Euler((rot[0],-rot[2],rot[1])).to_matrix().to_4x4()
    # box: centre x,z and BASE y ; w (x) h (y) d (z)
    def box(s,w,h,d,x,y,z,c,r=.02,rot=(0,0,0),to=None,jit=0,seg=2,flat=False):
        b=bmesh.new(); bmesh.ops.create_cube(b,size=1,matrix=Matrix.Diagonal((w,d,h,1)))
        if r>0: bmesh.ops.bevel(b,geom=b.edges[:],offset=min(r,w*.45,h*.45,d*.45),segments=seg if r>.03 else 1,profile=.5,affect='EDGES')
        s._bm(b,c,to,jit,s.P(x,y+h/2,z,rot))
    def cyl(s,r,h,x,y,z,c,r2=None,n=20,rot=(0,0,0),to=None,jit=0,bev=0):
        b=bmesh.new(); bmesh.ops.create_cone(b,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h); s._bm(b,c,to,jit,s.P(x,y+h/2,z,rot))
    def sph(s,r,x,y,z,c,sc=(1,1,1),n=18,to=None,jit=0,lump=0):
        b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=n,v_segments=n//2+2,radius=r)
        if lump:
            q=s.R.random()*99
            for v in b.verts: v.co*=1+lump*noise.noise(v.co*(1.7/r)+Vector((q,q,q)))
        s._bm(b,c,to,jit,Matrix.Translation((x,-z,y))@Matrix.Diagonal((sc[0],sc[2],sc[1],1)))
    def poly(s,pts,depth,x,y,z,c,rot=(0,0,0),to=None,r=.02):   # extruded XY polygon, front at +z
        b=bmesh.new(); n=len(pts); v=[b.verts.new((p,-depth/2,q)) for p,q in pts]+[b.verts.new((p,depth/2,q)) for p,q in pts]; b.faces.new(v[:n]); b.faces.new(v[:n-1:-1]); [b.faces.new((v[i],v[n+i],v[n+(i+1)%n],v[(i+1)%n])) for i in range(n)]; bmesh.ops.recalc_face_normals(b,faces=b.faces[:])
        if r: bmesh.ops.bevel(b,geom=b.edges[:],offset=r,segments=1,profile=.5,affect='EDGES')
        s._bm(b,c,to,0,s.P(x,y,z,rot))
    def tube(s,pts,r,c,to=None,n=8):
        P=[Vector((p[0],-p[2],p[1])) for p in pts]
        for a,b_ in zip(P,P[1:]):
            d=b_-a; b=bmesh.new(); bmesh.ops.create_cone(b,cap_ends=True,segments=n,radius1=r,radius2=r,depth=d.length+r*.5); s._bm(b,c,to,0,Matrix.Translation((a+b_)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    def terrain(s,x0,x1,z0,z1,n,fn,c,to=None,noi=0):
        b=bmesh.new(); nx,nz=n; V=[[b.verts.new((x0+(x1-x0)*i/nx,-(z0+(z1-z0)*j/nz),fn(x0+(x1-x0)*i/nx,z0+(z1-z0)*j/nz))) for i in range(nx+1)] for j in range(nz+1)]
        for j in range(nz):
            for i in range(nx): b.faces.new((V[j][i],V[j+1][i],V[j+1][i+1],V[j][i+1]))
        s._bm(b,c,to)
    # --- nature
    def pine(s,x,z,h=6,y=0,c='#2f6b4a',far=False,n=4):
        t='far' if far else None; s.cyl(h*.035,h*.3,x,y,z,'#6b4630',to=t,n=8,bev=0)
        for i in range(n):
            k=i/n; r=h*(.24-.16*k); hh=h*.34; yy=y+h*(.16+.62*k*.92)
            b=bmesh.new(); bmesh.ops.create_cone(b,cap_ends=True,segments=14,radius1=r,radius2=r*.10,depth=hh); q=s.R.random()*6
            for v in b.verts:
                a=math.atan2(v.co.y,v.co.x)
                if v.co.z<0: v.co*=1+.10*math.sin(a*5+q); v.co.z-=h*.012*math.sin(a*7+q)
            s._bm(b,c,t,.12,Matrix.Translation((x,-z,yy+hh/2))@Matrix.Rotation(q,4,'Z'))
    def tree(s,x,z,h=4,y=0,c='#5fa04a',far=False):
        t='far' if far else None; s.cyl(h*.05,h*.5,x,y,z,'#7a5236',r2=h*.035,to=t,n=10,bev=0)
        for i in range(6): a=i*1.05+s.R.random(); rr=h*.17 if i<5 else 0; s.sph(h*s.R.uniform(.17,.23),x+math.cos(a)*rr,y+h*(.60 if i<5 else .78)+s.R.uniform(-.04,.05)*h,z+math.sin(a)*rr,c,(1,.9,1),n=14,to=t,jit=.10,lump=.12)
    def bush(s,x,z,r=.5,y=0,c='#4c8c46',far=False):
        for i in range(4): s.sph(r*s.R.uniform(.5,.75),x+(i-1.5)*r*.45,y+r*.35,z+s.R.uniform(-.15,.15)*r,c,(1,.95,1),n=12,to='far' if far else None,jit=.12,lump=.12)
    # --- finish
    def mats(s,emis):
        def mk(n,em=None):
            m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes.get('Principled BSDF')
            if em is None: a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='Color'; nt.links.new(a.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=1; b.inputs['Specular IOR Level'].default_value=0
            else: b.inputs['Base Color'].default_value=(0,0,0,1)
            return m,b
        s.mv,_=mk('v'); s.me={k:mk('e_'+k,1) for k in s.em}
        if os.environ.get('EMS')=='0': [setattr(m.cycles,'emission_sampling','NONE') for m,_ in s.me.values()]   # أسرع بهواية للمشاهد اللي بيها شبابيچ كثيرة
    def join(s,L,n):
        V=[];F=[];C=[]
        for v,f,c in L: k=len(V); V+=v; F+=[[i+k for i in q] for q in f]; C+=[c]*sum(len(q) for q in f)
        me=bpy.data.meshes.new(n); me.from_pydata(V,[],F); a=me.color_attributes.new('Color','FLOAT_COLOR','CORNER'); q=np.ones((len(C),4),np.float32); q[:,:3]=C; a.data.foreach_set('color',q.ravel()); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.set_sharp_from_angle(angle=.75); o=bpy.data.objects.new(n,me); s.S.collection.objects.link(o); return o
    def bake(s,moods,res=(2048,1024,1024),spp=96,only=None):
        s.mats(moods); J={}; t0=time.time(); sc=s.S; print('shapes',{k:len(v) for k,v in s.g.items()},flush=True); sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=spp; sc.cycles.use_denoising=False; sc.cycles.max_bounces=3; sc.cycles.diffuse_bounces=3; sc.cycles.use_adaptive_sampling=False; sc.cycles.caustics_reflective=False; sc.render.threads_mode='AUTO'
        L=[]
        for i,k in enumerate(('near','mid','far')):
            if not s.g[k]: continue
            o=s.join(s.g[k],k); o.data.materials.append(s.mv); L.append((k,o,res[i])); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
            uv=o.data.uv_layers.new(name='UVMap'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.0,area_weight=0,scale_to_bounds=False); bpy.ops.uv.pack_islands(margin_method='FRACTION',margin=1.6/res[i],rotate=True,shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT')
        for k,os_ in s.em.items(): o=s.join(os_,'emit_'+k); o.data.materials.append(s.me[k][0]); s.em[k]=o
        for k,os_ in s.mov.items(): o=s.join(os_,'mov_'+k); o.data.materials.append(s.mv); s.mov[k]=o
        print('unwrap',round(time.time()-t0),flush=True); import pyoidn as oi
        def den(a):
            a=np.ascontiguousarray(a.astype(np.float32)); r=np.zeros_like(a); d=oi.Device(oi.OIDN_DEVICE_TYPE_CPU); d.commit(); f=oi.Filter(d,oi.OIDN_FILTER_TYPE_RT_LIGHTMAP); f.set_image(oi.OIDN_IMAGE_COLOR,a,oi.OIDN_FORMAT_FLOAT3,a.shape[1],a.shape[0]); f.set_image(oi.OIDN_IMAGE_OUTPUT,r,oi.OIDN_FORMAT_FLOAT3,a.shape[1],a.shape[0]); f.commit(); f.execute(); return r
        jp=f'{OUT}/{s.name}.json'
        if os.path.exists(jp): J=json.load(open(jp))
        for mn,m in moods.items():
            if only and mn not in only: continue
            for l in [o for o in bpy.data.objects if o.type=='LIGHT']: bpy.data.objects.remove(l)
            w=bpy.data.worlds.get('w') or bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*hx(m['sky']),1); w.node_tree.nodes['Background'].inputs[1].default_value=m.get('skyI',1)
            for l in m['lights']:
                k=l[0]
                if k=='sun': d=bpy.data.lights.new('l','SUN'); d.angle=l[4] if len(l)>4 else .03; d.energy=l[3]; d.color=hx(l[2]); o=bpy.data.objects.new('l',d); v=Vector((l[1][0],-l[1][2],l[1][1])); o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
                elif k=='pt': d=bpy.data.lights.new('l','POINT'); d.energy=l[3]; d.color=hx(l[2]); d.shadow_soft_size=l[4] if len(l)>4 else .1; o=bpy.data.objects.new('l',d); o.location=(l[1][0],-l[1][2],l[1][1])
                elif k=='spot': d=bpy.data.lights.new('l','SPOT'); d.energy=l[3]; d.color=hx(l[2]); d.spot_size=l[5]; d.spot_blend=.5; d.shadow_soft_size=.15; o=bpy.data.objects.new('l',d); o.location=(l[1][0],-l[1][2],l[1][1]); v=Vector((l[1][0]-l[4][0],-(l[1][2]-l[4][2]),l[1][1]-l[4][1])); o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
                elif k=='area': d=bpy.data.lights.new('l','AREA'); d.energy=l[3]; d.color=hx(l[2]); d.shape='RECTANGLE'; d.size,d.size_y=l[5]; o=bpy.data.objects.new('l',d); o.location=(l[1][0],-l[1][2],l[1][1]); v=Vector((l[1][0]-l[4][0],-(l[1][2]-l[4][2]),l[1][1]-l[4][1])); o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
                sc.collection.objects.link(o)
            E={}
            for k,(mt,b) in s.me.items():
                c,i=m['emit'].get(k,('#000000',0)); b.inputs['Emission Color'].default_value=(*hx(c),1); b.inputs['Emission Strength'].default_value=i; c2=hx(c); vis=m.get('vis',{}).get(k,min(i,1.6) if i else 0); E[k]=[round(v*vis,4) for v in c2] if i else list(hx(m.get('dead',{}).get(k,'#20283c')))
            for o in s.mov.values(): o.hide_render=o.name[4:] not in m.get('show',[o.name[4:]])
            R={'emit':E}
            for k,o,r in L:
                t=time.time(); im=bpy.data.images.new('b',r,r,float_buffer=True,alpha=False); nt=s.mv.node_tree; tn=nt.nodes.get('bk') or nt.nodes.new('ShaderNodeTexImage'); tn.name='bk'; tn.image=im; nt.nodes.active=tn
                bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; sc.render.bake.margin=3; sc.render.bake.use_pass_direct=True; sc.render.bake.use_pass_indirect=True; sc.render.bake.use_pass_color=False
                bpy.ops.object.bake(type='DIFFUSE'); a=np.empty(r*r*4,np.float32); im.pixels.foreach_get(a); a=den(a.reshape(r,r,4)[:,:,:3]); bpy.data.images.remove(im)
                sl=min(6,max(.3,float(np.percentile(a,99.7)))); q=np.sqrt(np.clip(a/sl,0,1))*255+np.random.rand(*a.shape)-.5; cv2.imwrite(f'{OUT}/{s.name}_{mn}_{k}.jpg',np.clip(np.round(q),0,255).astype(np.uint8)[::-1,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,93]); R[k]=round(sl,4); print(mn,k,round(time.time()-t),'s scale',round(sl,2),'mean',a.mean().round(3),flush=True)
            J[mn]=R; json.dump(J,open(jp,'w'))
        bpy.ops.object.select_all(action='DESELECT'); n=0
        for o in [x[1] for x in L]+list(s.em.values())+list(s.mov.values()): o.hide_render=False; o.select_set(True); n+=len(o.data.polygons)
        bpy.ops.export_scene.gltf(filepath=f'{OUT}/{s.name}.glb',use_selection=True,export_format='GLB',export_materials='NONE',export_yup=True,export_texcoords=True,export_normals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=True)
        print(s.name,'polys',n,'total',round(time.time()-t0),'s')
