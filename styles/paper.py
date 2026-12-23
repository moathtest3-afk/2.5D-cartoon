"""Paper kit: every shape is cut from card with a pale core, a little warp and real thickness. Shapes are drawn in x / z (up), y is depth"""
from lib import *
import bmesh
from shapely.geometry import Polygon, Point, LineString, MultiPolygon, box as sbox
from shapely.ops import unary_union
from shapely import affinity as af
import ar
_pm={}
def paper(color,trans=0.22,rough=0.88,tex=None,scale=1.0,metal=0,fib=1.0,name=None,uv=False,ext='EXTEND'):
    key=(color,trans,rough,tex,metal,uv,ext)
    if key in _pm: return _pm[key]
    m=pbr(name or f'paper{color}',color,rough,metal=metal,spec=0.28,sheen=0.12); n,l=nodes(m); tc=n.new('ShaderNodeTexCoord'); b=P(m)
    n1=n.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=2.6; n1.inputs['Detail'].default_value=6; n2=n.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=70; n2.inputs['Detail'].default_value=5; n2.inputs['Distortion'].default_value=1.4
    for q in(n1,n2): l.new(tc.outputs['Object'],q.inputs['Vector'])
    if tex: t=imgtex(m,tex,tc.outputs['UV'],ext=ext); src=t.outputs[0]
    else: rgb=n.new('ShaderNodeRGB'); rgb.outputs[0].default_value=srgb(color); src=rgb.outputs[0]
    mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0.3; mr.inputs[2].default_value=0.7; mr.inputs[3].default_value=0.86; mr.inputs[4].default_value=1.10; l.new(n1.outputs['Fac'],mr.inputs[0]); m2=n.new('ShaderNodeMapRange'); m2.inputs[1].default_value=0.35; m2.inputs[2].default_value=0.65; m2.inputs[3].default_value=0.93; m2.inputs[4].default_value=1.05; l.new(n2.outputs['Fac'],m2.inputs[0])
    mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; l.new(mr.outputs[0],mu.inputs[0]); l.new(m2.outputs[0],mu.inputs[1]); vm=n.new('ShaderNodeVectorMath'); vm.operation='SCALE'; l.new(src,vm.inputs[0]); l.new(mu.outputs[0],vm.inputs['Scale']); l.new(vm.outputs[0],b.inputs['Base Color'])
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.42*fib; bp.inputs['Distance'].default_value=0.006; l.new(n2.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    if trans:
        tr=n.new('ShaderNodeBsdfTranslucent'); l.new(vm.outputs[0],tr.inputs[0]); l.new(bp.outputs[0],tr.inputs['Normal']); mx=n.new('ShaderNodeMixShader'); mx.inputs[0].default_value=trans; o=[x for x in n if x.type=='OUTPUT_MATERIAL'][0]; l.new(b.outputs[0],mx.inputs[1]); l.new(tr.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0])
    _pm[key]=m; return m
def lighten(h,k=0.45):
    c=np.array([int(h[i:i+2],16) for i in(1,3,5)],float); c=c+(np.array([246,238,222])-c)*k; return '#%02x%02x%02x'%tuple(int(v) for v in c)
rs=np.random.default_rng(12)
def card(g,y=0,color='#ffffff',th=0.016,mat=None,at=(0,0),fold=0.0,wave=None,step=0.12,jit=1.0,tilt=0,core=True,tex=None,texbox=None,trans=0.22,col=None,name='card',bev=0.0022,rotx=0.0,pivot=None,metal=0,rough=0.88,ext='EXTEND'):
    """g: shapely shape. fold: V about x=0 (pop-up crease). wave=(amp,freq,phase,vertical_amp): a gentle warp. tilt degrees about y"""
    if g.is_empty: return None
    gs=[q for q in (g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon' and q.area>2e-5]
    if not gs: return None
    cu=D.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=max(th/2-bev,1e-4); cu.bevel_depth=bev; cu.bevel_resolution=0
    for q in gs:
        for r in [q.exterior]+list(q.interiors):
            c=np.array(r.coords)[:-1]
            if len(c)<3: continue
            sp=cu.splines.new('POLY'); sp.points.add(len(c)-1); sp.points.foreach_set('co',np.concatenate([c,np.zeros((len(c),1)),np.ones((len(c),1))],1).reshape(-1)); sp.use_cyclic_u=True
    o=D.objects.new(name,cu); link(o,col); dg=C.evaluated_depsgraph_get(); me=D.meshes.new_from_object(o.evaluated_get(dg)); D.objects.remove(o)
    for u in list(me.uv_layers): me.uv_layers.remove(u)
    bm=bmesh.new(); bm.from_mesh(me)
    if wave or fold:
        xs=[v.co.x for v in bm.verts]; lo,hi=min(xs),max(xs); cuts=list(np.arange(math.ceil(lo/step)*step,hi,step)) if wave else []
        if fold and lo<0<hi: cuts.append(1e-5)
        for x in cuts: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(x,0,0),plane_no=(1,0,0))
        if wave and len(wave)>3 and wave[3]:
            zs=[v.co.y for v in bm.verts]
            for z in np.arange(min(zs)+step,max(zs),step): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,z,0),plane_no=(0,1,0))
        for v in bm.verts:
            if fold: v.co.z-=abs(v.co.x)*fold
            if wave: v.co.z+=wave[0]*math.sin(v.co.x*wave[1]+wave[2])+(wave[3]*math.sin(v.co.y*wave[1]*0.8+wave[2]*1.7) if len(wave)>3 else 0)
    bm.normal_update(); uvl=bm.loops.layers.uv.new('uv'); bx_=texbox or g.bounds
    for f in bm.faces:
        side=abs(f.normal.z)<0.55; f.material_index=1 if side and core else 0; f.smooth=False
        for lp in f.loops: lp[uvl].uv=((lp.vert.co.x-bx_[0])/(bx_[2]-bx_[0]+1e-9),(lp.vert.co.y-bx_[1])/(bx_[3]-bx_[1]+1e-9))
    bm.to_mesh(me); bm.free(); me.materials.clear(); me.materials.append(mat or paper(color,trans,tex=tex,metal=metal,rough=rough,ext=ext)); me.materials.append(paper(lighten(color,0.40),0.1) if core else me.materials[0])
    o=D.objects.new(name,me); j=rs.normal(0,1,5)*jit; o.matrix_world=Matrix.Translation((at[0]+j[0]*0.002,y+j[1]*0.002,at[1]))@Matrix.Rotation(rotx+j[2]*0.004,4,'X')@Matrix.Rotation(math.radians(tilt)+j[3]*0.004,4,'Y')@Matrix.Rotation(j[4]*0.006,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'); return link(o,col)
def quill(cx,cz,r,y,depth=0.07,color='#2a1a14',turns=2.6,a0=0,dirn=1,mat=None,t0=0.12,col=None,th=0.010):
    """a strip of paper rolled on edge"""
    n=int(26*turns)+4; t=np.linspace(0,1,n); a=a0+dirn*turns*2*np.pi*t; q=r*(t0+(1-t0)*t**0.85); x,z=cx+q*np.cos(a),cz+q*np.sin(a); G=np.stack([np.stack([x,np.full(n,y),z],-1),np.stack([x,np.full(n,y-depth),z],-1)],1); o=surf('quill',G,mat or paper(color,0.12),col=col); solid(o,th); return o
def thread(a,b,col=None,r=0.0028): return tube('thread',[a,b],r,pbr('thread','#e9ddc4',0.7) if 'thread' not in D.materials else D.materials['thread'],5,cap=False,col=col)
def bez(pts,n=16):
    """smooth closed/open outline through points"""
    return catmull(pts,n)
def blob(cx,cz,rx,rz=None,n=48): t=np.linspace(0,2*np.pi,n,endpoint=False); rz=rz or rx; return Polygon(np.stack([cx+rx*np.cos(t),cz+rz*np.sin(t)],-1))
def archp(cx,z0,w,h,p=0.16,n=22): 
    r=w/2; t=np.linspace(0,np.pi,n); zs=z0+h-r*(1+p); return Polygon([(cx-r,z0),(cx+r,z0)]+[(cx+r*math.cos(a),zs+r*math.sin(a)*(1+p*math.sin(a)**4)) for a in t])
def star8(cx,cz,r,k=0.62,rot=0): return unary_union([af.rotate(sbox(cx-r*0.707,cz-r*0.707,cx+r*0.707,cz+r*0.707),45*i+rot,origin=(cx,cz)) for i in(0,1)])
def smooth(g,r): return g.buffer(r,quad_segs=6).buffer(-2*r,quad_segs=6).buffer(r,quad_segs=6)
