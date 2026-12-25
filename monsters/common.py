# أدوات مشتركة للوحشين: إحداثيات three -> بلندر، كاميرا كل فريم، فرو ملوّن بحركة هوا
from lib import *
sys.path.insert(0,HERE+'/tools'); import fast_render as fr
arg=lambda k,d:next((type(d)(a.split('=',1)[1]) for a in sys.argv[1:] if a.startswith(k+'=')),d)
ss=lambda a,b,t:np.clip((t-a)/(b-a),0,1)**2*(3-2*np.clip((t-a)/(b-a),0,1))
B=lambda p:Vector((p[0],-p[2],p[1]))
C3=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))
def cam_new():
    c=D.cameras.new('cam'); c.sensor_fit='VERTICAL'; c.sensor_height=24; c.sensor_width=24; c.clip_start=.02; c.clip_end=400; o=D.objects.new('cam',c); link(o); C.scene.camera=o; return o
def cam_set(o,m,fov): M=Matrix([[m[i+4*j] for j in range(4)] for i in range(4)]); o.matrix_world=C3@M; o.data.lens=12/math.tan(math.radians(fov)/2)
def border(scene,cam,pts,pad=.03):
    from bpy_extras.object_utils import world_to_camera_view as w; C.view_layer.update(); P=[w(scene,cam,Vector(p)) for p in pts]; r=scene.render; r.use_border=True
    if any(p.z<=.05 for p in P): r.border_min_x=r.border_min_y=0; r.border_max_x=r.border_max_y=1; return 1
    x0,x1=min(p.x for p in P)-pad,max(p.x for p in P)+pad; y0,y1=min(p.y for p in P)-pad,max(p.y for p in P)+pad; r.border_min_x=min(.98,max(0,x0)); r.border_max_x=max(.02,min(1,x1)); r.border_min_y=min(.98,max(0,y0)); r.border_max_y=max(.02,min(1,y1)); return (r.border_max_x-r.border_min_x)*(r.border_max_y-r.border_min_y)
def hair_mat(name,rough=.35,coat=0):
    m=D.materials.new(name); m.use_nodes=True; n,l=nodes(m); n.clear(); h=n.new('ShaderNodeBsdfHairPrincipled'); h.parametrization='COLOR'; h.inputs['Roughness'].default_value=rough; h.inputs['Radial Roughness'].default_value=.45
    try: h.inputs['Random Roughness'].default_value=.3
    except Exception: pass
    a=n.new('ShaderNodeAttribute'); a.attribute_name='hc'; l.new(a.outputs['Color'],h.inputs['Color']); o=n.new('ShaderNodeOutputMaterial'); l.new(h.outputs[0],o.inputs[0]); return m
def curves(name,P,w,col,mat):
    """P (n,k,3) ، w (k,) أو (n,k)، col (n,3) أو (n,k,3) خطي"""
    n,k=P.shape[:2]; h=D.hair_curves.new(name); h.add_curves([k]*n); h.attributes['position'].data.foreach_set('vector',P.reshape(-1).astype(np.float32)); ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); ra.data.foreach_set('value',np.broadcast_to(w,(n,k)).reshape(-1).astype(np.float32))
    c=np.asarray(col,np.float32); c=np.broadcast_to(c[:,None] if c.ndim==2 else c,(n,k,3)); a=h.attributes.new('hc','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([c,np.ones((n,k,1),np.float32)],-1).reshape(-1).astype(np.float32)); h.materials.append(mat); o=D.objects.new(name,h); return link(o)
def setpos(o,P): o.data.attributes['position'].data.foreach_set('vector',P.astype(np.float32).reshape(-1)); o.data.update_tag()
def strands(root,nm,L,k,r,clump=.5,droop=.5,flow=0,out=.75,curl=.1,ng=28):
    """خصل متجمعة حوالي أدلة"""
    n=len(root); g=r.choice(n,max(8,n//ng),False); idx=np.empty(n,int); G=root[g]
    for i in range(0,n,3000): idx[i:i+3000]=np.argmin(((root[i:i+3000,None]-G[None])**2).sum(-1),1)
    gd=r.normal(0,.55,(len(g),3)); gl=r.uniform(.6,1.35,len(g)); d=nm*out+gd[idx]*clump+r.normal(0,.12,(n,3))+flow; d/=np.linalg.norm(d,axis=1,keepdims=True); ln=np.asarray(L)*gl[idx]*r.uniform(.8,1.15,n); t=np.linspace(0,1,k)
    P=root[:,None]+d[:,None]*(ln[:,None]*t)[...,None]; P[...,2]-=droop*ln[:,None]*t**2; s=np.cross(d,nm+1e-6); P+=s[:,None]*(curl*ln[:,None]*np.sin(t*5+idx[:,None]*1.7)*t)[...,None]; return P
def redo(o,P): # نفس الشبكة بنقاط جديدة
    o.data.vertices.foreach_set('co',np.asarray(P,np.float32).reshape(-1)); o.data.update()
def look_png(path,w,h): s=C.scene; r=s.render; f=r.image_settings; f.file_format='PNG'; f.color_mode='RGBA'; f.color_depth='8'; r.filepath=os.path.abspath(path); t=time.time(); bpy.ops.render.render(write_still=True); return time.time()-t
def base(W=720,spp=4,bounces=2,exposure=0):
    s=setup(W,W*16//9,spp,bounces=bounces,exposure=exposure); fr.fast(s,spp=spp,bounces=bounces); s.view_settings.look='AgX - Medium High Contrast'; return s
