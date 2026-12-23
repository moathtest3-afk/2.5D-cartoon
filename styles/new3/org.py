"""organic meshes from signed-distance fields, and 2D cut shapes"""
from lib import *
from skimage import measure
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity
class G:                                   # sample grid
    def __init__(s,lo,hi,step): s.lo=np.array(lo,float); s.st=step; ax=[np.arange(l,h+step,step,dtype=np.float32) for l,h in zip(lo,hi)]; s.x,s.y,s.z=np.meshgrid(*ax,indexing='ij'); s.d=np.full(s.x.shape,9.,np.float32)
    def _rot(s,c,rot):
        p=np.stack([s.x-c[0],s.y-c[1],s.z-c[2]],-1)
        if rot is not None: p=p@np.array(Euler(rot).to_matrix(),np.float32)
        return p
    def ell(s,c,r,rot=None): p=s._rot(c,rot); r=np.array(r,np.float32); k0=np.linalg.norm(p/r,axis=-1); k1=np.linalg.norm(p/(r*r),axis=-1)+1e-6; return k0*(k0-1)/k1
    def cap(s,a,b,ra,rb=None):
        rb=ra if rb is None else rb; a=np.array(a,np.float32); b=np.array(b,np.float32); p=np.stack([s.x,s.y,s.z],-1)-a; v=b-a; t=np.clip((p@v)/(v@v),0,1); return np.linalg.norm(p-t[...,None]*v,axis=-1)-(ra+(rb-ra)*t)
    def path(s,pts,rs):
        d=None
        for i in range(len(pts)-1):
            e=s.cap(pts[i],pts[i+1],rs[i],rs[i+1]); d=e if d is None else np.minimum(d,e)
        return d
    def rbox(s,c,h,r,rot=None): q=np.abs(s._rot(c,rot))-(np.array(h,np.float32)-r); return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
    def add(s,d,k=0.0): s.d=smin(s.d,d,k); return s
    def sub(s,d,k=0.0): s.d=-smin(-s.d,d,k); return s
    def mesh(s,name,mat,**kw):
        v,f,_,_=measure.marching_cubes(s.d,0.0,spacing=(s.st,)*3); return mesh(name,v+s.lo,f[:,::-1],mat,**kw)
def smin(a,b,k):
    if k<=0: return np.minimum(a,b)
    h=np.clip(0.5+0.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
# 2D
def capsule(p,q,r1,r2=None,n=20):
    r2=r1 if r2 is None else r2; p=np.array(p,float); q=np.array(q,float); return unary_union([Point(*(p+(q-p)*t)).buffer(r1+(r2-r1)*t,n) for t in (0,1)]).convex_hull
def ell2(c,rx,ry,rot=0): return affinity.rotate(affinity.scale(Point(*c).buffer(1,48),rx,ry),rot,origin=tuple(c))
def blob(pts,n=10): return Polygon(catmull(np.array(pts,float),n,True)).buffer(0)
def limb(pts,rs): return unary_union([capsule(pts[i],pts[i+1],rs[i],rs[i+1]) for i in range(len(pts)-1)])
def stroke(pts,w,n=10,smooth=True): return LineString(catmull(np.array(pts,float),n) if smooth and len(pts)>2 else pts).buffer(w/2,8)
def cut(shape,mat,y,th=0.16,bev=0.035,col=None):
    """standing piece in XZ; front face at y-th/2"""
    out=[]
    for g in ([shape] if shape.geom_type=='Polygon' else [q for q in shape.geoms if q.geom_type=='Polygon']):
        if g.area<1e-4: continue
        o=fan2d('c',list(g.exterior.coords)[:-1],mat,th,min(bev,th*0.45),[list(i.coords)[:-1] for i in g.interiors],col); o.data.bevel_resolution=3; o.matrix_world=Matrix.Translation((0,y,0))@Matrix.Rotation(math.pi/2,4,'X'); out.append(o)
    return out
