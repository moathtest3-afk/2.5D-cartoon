import bpy, numpy as np, math, os, time, sys
from mathutils import Vector, Matrix, Euler
HERE=os.path.dirname(os.path.abspath(__file__))
C=bpy.context; D=bpy.data
rng=np.random.default_rng(7)

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; return s
def srgb(h):
    h=h.lstrip('#'); c=np.array([int(h[i:i+2],16)/255 for i in (0,2,4)])
    l=np.where(c<=0.04045,c/12.92,((c+0.055)/1.055)**2.4); return (float(l[0]),float(l[1]),float(l[2]),1.0)
def link(o,col=None): (col or bpy.context.scene.collection).objects.link(o); return o
def coll(name):
    c=bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c); return c

# ---------- meshes
def mesh(name,V,F,mat=None,uv=None,smooth=True,col=None,loc=None,rot=None,scale=None):
    """V (n,3), F list/array of faces, uv per-vertex (n,2) or per-loop (m,2)"""
    me=bpy.data.meshes.new(name); V=np.asarray(V,dtype=np.float64)
    F=[list(map(int,f)) for f in F]; me.from_pydata(V.tolist(),[],F)
    if uv is not None:
        uv=np.asarray(uv,dtype=np.float32); l=me.uv_layers.new(name='uv')
        if len(uv)==len(V):
            idx=np.empty(len(me.loops),dtype=np.int32); me.loops.foreach_get('vertex_index',idx); uv=uv[idx]
        l.data.foreach_set('uv',uv.reshape(-1))
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    me.update(); o=bpy.data.objects.new(name,me)
    if mat is not None:
        for m in (mat if isinstance(mat,(list,tuple)) else [mat]): me.materials.append(m)
    if loc is not None: o.location=loc
    if rot is not None: o.rotation_euler=rot
    if scale is not None: o.scale=(scale,)*3 if np.isscalar(scale) else scale
    return link(o,col)
def grid_faces(nu,nv,closeu=False,closev=False):
    F=[]; mu=nu if closeu else nu-1; mv=nv if closev else nv-1
    for i in range(mu):
        for j in range(mv):
            a=i*nv+j; b=((i+1)%nu)*nv+j; F.append((a,b,((i+1)%nu)*nv+(j+1)%nv,i*nv+(j+1)%nv))
    return F
def surf(name,P,mat=None,closeu=False,closev=False,uvs=(1,1),**k):
    """P (nu,nv,3) grid. UV seams are handled by duplicating the closing column when closed"""
    P=np.asarray(P,float)
    if closeu: P=np.concatenate([P,P[:1]],0)
    if closev: P=np.concatenate([P,P[:,:1]],1)
    nu,nv=P.shape[:2]; u,v=np.meshgrid(np.linspace(0,uvs[0],nu),np.linspace(0,uvs[1],nv),indexing='ij')
    o=mesh(name,P.reshape(-1,3),grid_faces(nu,nv),mat,uv=np.stack([u,v],-1).reshape(-1,2),**k)
    if closeu or closev: weld(o)
    return o
def weld(o,d=1e-5): m=o.modifiers.new('weld','WELD'); m.merge_threshold=d; return m
def lathe(name,prof,mat=None,n=64,**k):
    """prof [(r,z)...] bottom to top"""
    p=np.asarray(prof,float); a=np.linspace(0,2*np.pi,n,endpoint=False)
    P=np.stack([np.stack([p[:,0]*np.cos(t),p[:,0]*np.sin(t),p[:,1]],-1) for t in a],0)
    return surf(name,P,mat,closeu=True,**k)
def catmull(pts,n=16,closed=False):
    p=np.asarray(pts,float); m=len(p); out=[]
    segs=m if closed else m-1
    for i in range(segs):
        g=(lambda j:p[j%m]) if closed else (lambda j:p[min(max(j,0),m-1)])
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for t in np.linspace(0,1,n,endpoint=False): out.append(0.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed: out.append(p[-1])
    return np.array(out)
def frames(P,up=(0,0,1)):
    P=np.asarray(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-12
    N=np.zeros_like(P); u=np.array(up,float); n=u-T[0]*u.dot(T[0])
    if np.linalg.norm(n)<1e-4: n=np.array([1,0,0])-T[0]*T[0][0]
    n/=np.linalg.norm(n); N[0]=n
    for i in range(1,len(P)):
        n=N[i-1]-T[i]*N[i-1].dot(T[i]); N[i]=n/(np.linalg.norm(n)+1e-12)
    return T,N,np.cross(T,N)
def tube(name,P,r,mat=None,n=16,up=(0,0,1),cap=True,sx=1.0,uvs=(1,1),**k):
    """r scalar or per-point; sx squashes along the binormal"""
    P=np.asarray(P,float); r=np.broadcast_to(np.asarray(r,float),(len(P),)); T,N,B=frames(P,up)
    a=np.linspace(0,2*np.pi,n,endpoint=False)
    R=P[:,None]+r[:,None,None]*(np.cos(a)[None,:,None]*N[:,None]+sx*np.sin(a)[None,:,None]*B[:,None])
    if cap:   # rounded ends
        def capr(i,s):
            o=[]
            for q in (0.35,0.7,0.92,1.0): o.append(P[i]+s*T[i]*r[i]*math.sin(q*math.pi/2)*0.9+(R[i]-P[i])*max(math.cos(q*math.pi/2),0.001))
            return o
        R=np.stack(capr(0,-1)[::-1]+list(R)+capr(-1,1),0)
    return surf(name,R,mat,closev=True,uvs=uvs,**k)
def box(name,size,mat=None,bev=0.02,seg=3,loc=(0,0,0),rot=None,col=None):
    x,y,z=[s/2 for s in size]; V=[(sx*x,sy*y,sz*z) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)]
    F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    uv=[]
    for f in F:
        q=np.array([V[i] for i in f]); ax=int(np.argmin(np.ptp(q,0))); o=[i for i in range(3) if i!=ax]; uv+=[(q[j][o[0]],q[j][o[1]]) for j in range(4)]
    o=mesh(name,V,F,mat,uv=uv,smooth=True,loc=loc,rot=rot,col=col)
    if bev: bevel(o,min(bev,min(size)*0.45),seg)
    return o
def bevel(o,w,seg=3,ang=35): m=o.modifiers.new('b','BEVEL'); m.width=w; m.segments=seg; m.limit_method='ANGLE'; m.angle_limit=math.radians(ang); m.harden_normals=False; return m
def solid(o,t,off=0): m=o.modifiers.new('s','SOLIDIFY'); m.thickness=t; m.offset=off; return m
def subsurf(o,l=2): m=o.modifiers.new('sub','SUBSURF'); m.levels=l; m.render_levels=l; return m
def sphere(name,r,mat=None,loc=(0,0,0),n=48,scale=(1,1,1),**k):
    t=np.linspace(-np.pi/2,np.pi/2,n//2+1); o=lathe(name,[(max(r*math.cos(a),1e-5),r*math.sin(a)) for a in t],mat,n,loc=loc,**k); o.scale=scale; return o
def join(objs,name=None):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); o=bpy.context.view_layer.objects.active
    if name: o.name=name
    return o
def apply_mods(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH'); return o
def inst(me,M,col=None,name='i',mat=None):
    o=bpy.data.objects.new(name,me); o.matrix_world=M; return link(o,col)
def parent(kids,p):
    for k in kids: k.parent=p
def empty(name='e',loc=(0,0,0),rot=(0,0,0),scale=1,col=None):
    o=bpy.data.objects.new(name,None); o.location=loc; o.rotation_euler=rot; o.scale=(scale,)*3 if np.isscalar(scale) else scale; return link(o,col)
def fan2d(name,pts,mat=None,thick=0.004,bev=0.0006,holes=(),col=None,**k):
    """flat cut-out in XZ from 2D outlines (with holes); extruded and bevelled"""
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=max(thick/2-bev,1e-5); cu.bevel_depth=bev; cu.bevel_resolution=1
    for poly in [pts]+list(holes):
        poly=np.asarray(poly,float); sp=cu.splines.new('POLY'); sp.points.add(len(poly)-1)
        sp.points.foreach_set('co',np.concatenate([poly,np.zeros((len(poly),1)),np.ones((len(poly),1))],1).reshape(-1)); sp.use_cyclic_u=True
    if mat: cu.materials.append(mat)
    o=bpy.data.objects.new(name,cu); return link(o,col)

# ---------- materials
def nodes(m): return m.node_tree.nodes, m.node_tree.links
def pbr(name,color='#888888',rough=0.5,metal=0,coat=0,coatr=0.1,sss=0,sssr=(1,0.4,0.25),sssc=0.05,sheen=0,emit=None,estr=0,alpha=1,trans=0,ior=1.45,spec=0.5,bump=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=srgb(color) if isinstance(color,str) else tuple(color)
    I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=coatr
    I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=sssr; I['Subsurface Scale'].default_value=sssc
    I['Sheen Weight'].default_value=sheen; I['Alpha'].default_value=alpha; I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior; I['Specular IOR Level'].default_value=spec
    if emit: I['Emission Color'].default_value=srgb(emit) if isinstance(emit,str) else emit; I['Emission Strength'].default_value=estr
    if bump: noise_bump(m,*bump)
    return m
def P(m): return m.node_tree.nodes['Principled BSDF']
def noise_bump(m,scale=40,strength=0.15,dist=0.01,detail=6):
    n,l=nodes(m); tc=n.new('ShaderNodeTexCoord'); t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=detail
    b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=dist
    l.new(tc.outputs['Object'],t.inputs['Vector']); l.new(t.outputs['Fac'],b.inputs['Height']); l.new(b.outputs['Normal'],P(m).inputs['Normal'])
    if 'Coat Normal' in P(m).inputs: l.new(b.outputs['Normal'],P(m).inputs['Coat Normal'])
    return b
def img(path,data=False):
    i=bpy.data.images.load(os.path.abspath(path),check_existing=True)
    if data: i.colorspace_settings.name='Non-Color'
    return i
def imgtex(m,path,uv=None,data=False,ext='REPEAT'):
    n,l=nodes(m); t=n.new('ShaderNodeTexImage'); t.image=img(path,data); t.extension=ext
    if uv is not None: l.new(uv,t.inputs['Vector'])
    return t
def texset(name,folder,scale=1.0,tint=None,mapping='UV',bump=1.0,rough=1.0,box_blend=0.2,**k):
    """Poly Haven texture set -> principled"""
    m=pbr(name,**k); n,l=nodes(m); tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); s=scale if hasattr(scale,'__len__') else (scale,)*3
    mp.inputs['Scale'].default_value=s; l.new(tc.outputs[mapping],mp.inputs['Vector'])
    def T(f,data):
        for e in ('jpg','png'):
            p=f'{HERE}/ph/{folder}/{f}.{e}'
            if os.path.exists(p):
                t=imgtex(m,p,mp.outputs['Vector'],data)
                if mapping!='UV': t.projection='BOX'; t.projection_blend=box_blend
                return t
    d=T('diff',False); c=d.outputs['Color']
    if tint: 
        mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=1; l.new(c,mx.inputs[6]); mx.inputs[7].default_value=srgb(tint) if isinstance(tint,str) else tint; c=mx.outputs[2]
    l.new(c,P(m).inputs['Base Color']); m['basecolor']=0
    r=T('rough',True)
    if r:
        mm=n.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=rough; l.new(r.outputs['Color'],mm.inputs[0]); l.new(mm.outputs[0],P(m).inputs['Roughness'])
    nr=T('nor',True)
    if nr: nm=n.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value=bump; l.new(nr.outputs['Color'],nm.inputs['Color']); l.new(nm.outputs['Normal'],P(m).inputs['Normal'])
    return m
def emis(name,color,strength):
    m=bpy.data.materials.new(name); m.use_nodes=True; n,l=nodes(m); n.clear(); e=n.new('ShaderNodeEmission'); o=n.new('ShaderNodeOutputMaterial')
    e.inputs[0].default_value=srgb(color) if isinstance(color,str) else color; e.inputs[1].default_value=strength; l.new(e.outputs[0],o.inputs[0]); return m

# ---------- lights, camera, render
def light(kind,loc,energy,color='#ffffff',size=0.1,target=None,rot=None,spot=60,blend=0.4,name='L',sizey=None,diffuse=True,spec=True,shadow=True):
    d=bpy.data.lights.new(name,kind); d.energy=energy; d.color=srgb(color)[:3] if isinstance(color,str) else color
    if kind=='AREA': d.size=size; 
    if kind=='AREA' and sizey: d.shape='RECTANGLE'; d.size_y=sizey
    if kind in('POINT','SPOT'): d.shadow_soft_size=size
    if kind=='SUN': d.angle=size
    if kind=='SPOT': d.spot_size=math.radians(spot); d.spot_blend=blend
    o=bpy.data.objects.new(name,d); o.location=loc
    if target is not None: o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if rot is not None: o.rotation_euler=rot
    o.visible_diffuse=diffuse; o.visible_glossy=spec; o.visible_camera=False; d.use_shadow=shadow
    return link(o)
def camera(loc,target,lens=50,roll=0,fstop=None,focus=None,shiftx=0,shifty=0,sensor=36):
    c=bpy.data.cameras.new('cam'); c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=sensor; c.sensor_width=sensor; c.shift_x=shiftx; c.shift_y=shifty; c.clip_start=0.005; c.clip_end=500
    o=bpy.data.objects.new('cam',c); o.location=loc; q=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_euler=(q.to_matrix()@Matrix.Rotation(math.radians(roll),3,'Z')).to_euler()
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=(Vector(focus)-Vector(loc)).dot((Vector(target)-Vector(loc)).normalized()) if focus is not None else (Vector(target)-Vector(loc)).length; c.dof.aperture_blades=0
    link(o); bpy.context.scene.camera=o; return o
def world(hdr=None,strength=1.0,rot=0,cam=None,color='#000000',tint=None):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; n,l=w.node_tree.nodes,w.node_tree.links; n.clear(); out=n.new('ShaderNodeOutputWorld'); bg=n.new('ShaderNodeBackground'); bg.inputs[1].default_value=strength
    if hdr:
        tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.radians(rot)); e=n.new('ShaderNodeTexEnvironment'); e.image=img(f'{HERE}/ph/{hdr}.hdr')
        l.new(tc.outputs['Generated'],mp.inputs[0]); l.new(mp.outputs[0],e.inputs[0]); c=e.outputs[0]
        if tint: mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=1; l.new(c,mx.inputs[6]); mx.inputs[7].default_value=srgb(tint); c=mx.outputs[2]
        l.new(c,bg.inputs[0])
    else: bg.inputs[0].default_value=srgb(color)
    if cam is not None:
        b2=n.new('ShaderNodeBackground'); b2.inputs[0].default_value=srgb(cam) if isinstance(cam,str) else cam; b2.inputs[1].default_value=1; lp=n.new('ShaderNodeLightPath'); mx=n.new('ShaderNodeMixShader')
        l.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); l.new(bg.outputs[0],mx.inputs[1]); l.new(b2.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],out.inputs[0])
    else: l.new(bg.outputs[0],out.inputs[0])
    return w
def setup(w=540,h=960,spp=48,bounces=4,exposure=0,look='AgX - Medium High Contrast',denoise=True,thr=0.03,passes=()):
    s=bpy.context.scene; r=s.render; r.resolution_x=w; r.resolution_y=h; r.resolution_percentage=100; r.threads_mode='FIXED'; r.threads=2; r.use_persistent_data=False
    c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=thr; c.adaptive_min_samples=min(16,spp); c.max_bounces=bounces; c.diffuse_bounces=min(3,bounces); c.glossy_bounces=min(3,bounces); c.transmission_bounces=6; c.transparent_max_bounces=24; c.volume_bounces=0
    c.caustics_reflective=False; c.caustics_refractive=False; c.blur_glossy=1.0; c.sample_clamp_indirect=6; c.sample_clamp_direct=0
    c.use_denoising=denoise; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'
    s.view_settings.view_transform='AgX'; s.view_settings.look=look; s.view_settings.exposure=exposure; r.film_transparent=False
    vl=s.view_layers[0]
    for p in passes: setattr(vl,p,True)
    if os.environ.get('GPU'): gpu(s)
    return s
def gpu(s):
    """laptop: the graphics card does the work"""
    p=bpy.context.preferences.addons['cycles'].preferences
    for k in('OPTIX','CUDA'):
        try: p.compute_device_type=k
        except TypeError: continue
        p.get_devices(); D_=[d for d in p.devices if d.type==k]
        if D_: break
    for d in p.devices: d.use=d in D_
    s.cycles.device='GPU'; s.render.threads_mode='AUTO'; s.cycles.denoising_use_gpu=True; print('GPU',[d.name for d in D_],flush=True)
def render(path,exr=False):
    s=bpy.context.scene; f=s.render.image_settings
    if exr: f.file_format='OPEN_EXR'; f.color_depth='16'
    else: f.file_format='PNG'; f.color_depth='8'; f.compression=15
    s.render.filepath=os.path.abspath(path); t=time.time(); bpy.ops.render.render(write_still=True); dt=time.time()-t; print(f'RENDER {path} {dt:.1f}s',flush=True); return dt
def gltf(folder,scale=1,loc=(0,0,0),rot=(0,0,0),col=None):
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{HERE}/ph/{folder}/{folder}.gltf'); new=[o for o in bpy.data.objects if o not in before]
    e=empty(folder,loc,rot,scale)
    for o in new:
        if o.parent is None: o.parent=e
    return e,new
def arg(k,d=None):
    a=sys.argv
    for x in a:
        if x.startswith(k+'='): return type(d)(x.split('=',1)[1]) if d is not None else x.split('=',1)[1]
    return d

def render_exr(path):
    """multilayer float EXR with every enabled pass"""
    s=bpy.context.scene; f=s.render.image_settings
    try: f.media_type='MULTI_LAYER_IMAGE'
    except Exception: pass
    f.file_format='OPEN_EXR_MULTILAYER'; f.color_depth='16'; s.render.filepath=os.path.abspath(path); t=time.time(); bpy.ops.render.render(write_still=True); dt=time.time()-t; print(f'RENDER {path} {dt:.1f}s',flush=True); return dt
def mist(start,depth):
    w=bpy.context.scene.world; w.mist_settings.start=start; w.mist_settings.depth=depth; w.mist_settings.falloff='LINEAR'; bpy.context.scene.view_layers[0].use_pass_mist=True
def read_exr(path):
    """every pass of a multi-part EXR as float arrays"""
    import OpenImageIO as oiio
    R={}; n=oiio.ImageBuf(path).nsubimages
    for i in range(n):
        q=oiio.ImageBuf(path,i,0); px=q.get_pixels(oiio.FLOAT); d={}
        for j,nm in enumerate(q.spec().channelnames):
            p=nm.split('.'); d.setdefault('.'.join(p[1:-1]) or 'Combined',[]).append((p[-1],j))
        for k,ch in d.items():
            o={c:j for c,j in ch}
            if 'R' in o: R[k]=px[...,[o[c] for c in 'RGBA' if c in o]]
            elif 'X' in o and 'Y' in o: R[k]=px[...,[o[c] for c in 'XYZ' if c in o]]
            else: R[k]=px[...,ch[0][1]]
    return R
def agx(v,punch=1.18,sat=1.12,power=1.0):
    A=np.array([[0.842479062253094,0.0784335999999992,0.0792237451477643],[0.0423282422610123,0.878468636469772,0.0791661274605434],[0.0423756549057051,0.0784336,0.879142973793104]],np.float32)
    B=np.array([[1.19687900512017,-0.0980208811401368,-0.0990297440797205],[-0.0528968517574562,1.15190312990417,-0.0989611768448433],[-0.0529716355144438,-0.0980434501171241,1.15107367264116]],np.float32)
    x=np.maximum(v,0)@A.T; x=np.clip(np.log2(np.maximum(x,1e-10)),-12.47393,4.026069); x=(x+12.47393)/(4.026069+12.47393); x2=x*x; x4=x2*x2
    x=15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+0.4298*x2+0.1191*x-0.00232
    x=np.clip(x,0,1)**(punch*power); l=(x@np.array([0.2126,0.7152,0.0722],np.float32))[...,None]; x=l+sat*(x-l)
    return np.clip(x@B.T,0,1)          # already display encoded
