"""2D drawing with cairo that also keeps a normal map, so flat drawings can be lit in 3D"""
import cairocffi as cairo, numpy as np, cv2, math
def hx(h): return tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
def cat(p,n=14,closed=True):
    p=np.asarray(p,float); m=len(p); out=[]
    for i in range(m if closed else m-1):
        g=(lambda j:p[j%m]) if closed else (lambda j:p[min(max(j,0),m-1)]); a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for t in np.linspace(0,1,n,endpoint=False): out.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed: out.append(p[-1])
    return np.array(out)
def ell(cx,cy,rx,ry=None,rot=0,n=60):
    ry=rx if ry is None else ry; a=np.linspace(0,2*np.pi,n,endpoint=False); r=math.radians(rot); x,y=rx*np.cos(a),ry*np.sin(a); return np.stack([cx+x*math.cos(r)-y*math.sin(r),cy+x*math.sin(r)+y*math.cos(r)],1)
def ribbon(pts,w,smooth=True):
    """outline of a line whose width follows w (list spread along it)"""
    p=cat(pts,14,False) if smooth else np.asarray(pts,float); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; n=np.stack([-t[:,1],t[:,0]],1); ww=np.interp(np.linspace(0,1,len(p)),np.linspace(0,1,len(w)),w)[:,None]/2
    cap=lambda c,r,d: [c+r*(d*math.sin(a)+np.array([-d[1],d[0]])*math.cos(a)) for a in np.linspace(0,math.pi,22)]
    return np.array(cap(p[-1],ww[-1],t[-1])[0:]+list((p-n*ww)[::-1])+cap(p[0],ww[0],-t[0])+list(p+n*ww)) if min(w)>1 else np.concatenate([p+n*ww,(p-n*ww)[::-1]])
class Art:
    def __init__(s,w,h,k=1.0,normals=False,ox=0,oy=0):
        s.w,s.h,s.k=int(w*k),int(h*k),k; s.sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,s.w,s.h); s.c=cairo.Context(s.sf); s.c.scale(k,k); s.c.translate(ox,oy); s.o=(ox,oy); s.n=np.zeros((s.h,s.w,2),np.float32) if normals else None; s.ln=None; s.c.set_line_join(cairo.LINE_JOIN_ROUND); s.c.set_line_cap(cairo.LINE_CAP_ROUND)
    def _p(s,c,p,closed=True):
        c.new_path(); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]
        if closed: c.close_path()
    def fill(s,p,col,sm=True,puff=0,a=1,line=None,lw=None,clip=None,grad=None,flat=1.0):
        p=cat(p) if sm else np.asarray(p,float); c=s.c; c.save()
        if clip is not None: s._p(c,clip); c.clip()
        s._p(c,p)
        if grad: x0,y0,x1,y1,c2=grad; g=cairo.LinearGradient(x0,y0,x1,y1); g.add_color_stop_rgba(0,*hx(col),a); g.add_color_stop_rgba(1,*hx(c2),a); c.set_source(g)
        elif col: c.set_source_rgba(*hx(col),a)
        if col: c.fill()
        c.restore()
        if s.n is not None and puff:
            m=cairo.ImageSurface(cairo.FORMAT_A8,s.w,s.h); q=cairo.Context(m); q.scale(s.k,s.k); q.translate(*s.o)
            if clip is not None: s._p(q,clip); q.clip()
            s._p(q,p); q.fill(); b=np.frombuffer(m.get_data(),np.uint8).reshape(s.h,-1)[:,:s.w]; ys,xs=np.nonzero(b.any(1))[0],np.nonzero(b.any(0))[0]
            if len(ys): y0,y1,x0,x1=max(ys[0]-3,0),ys[-1]+4,max(xs[0]-3,0),xs[-1]+4; b=b[y0:y1,x0:x1]; r=puff*s.k; d=cv2.distanceTransform((b>127).astype(np.uint8),cv2.DIST_L2,5); d=cv2.GaussianBlur(d,(0,0),max(.8,r*.10)); t=np.clip(1-d/r,0,1); hgt=np.sqrt(np.clip(1-t*t,0,1))*r*flat; hgt=cv2.GaussianBlur(hgt,(0,0),max(.8,r*.12)); gx=cv2.Sobel(hgt,-1,1,0)/8; gy=cv2.Sobel(hgt,-1,0,1)/8; z=1/np.sqrt(1+gx*gx+gy*gy); al=(b/255.)[...,None]; s.n[y0:y1,x0:x1]=s.n[y0:y1,x0:x1]*(1-al)+np.stack([-gx*z,gy*z],-1)*al
        L=line if line is not None else s.ln
        if L: c.set_source_rgba(*hx(L[0]),1); c.set_line_width(lw or L[1]); s._p(c,p); c.stroke()
        return p
    def line(s,pts,w,col,a=1,sm=True,clip=None):
        w=w if isinstance(w,(list,tuple)) else [w,w]; p=ribbon(pts,w,sm); c=s.c; c.save()
        if clip is not None: s._p(c,clip); c.clip()
        s._p(c,p); c.set_source_rgba(*hx(col),a); c.fill(); c.restore(); return p
    def img(s): return np.frombuffer(s.sf.get_data(),np.uint8).reshape(s.h,s.w,4).copy()
    def save(s,f):
        a=s.img().astype(np.float32); al=a[...,3:]/255; a[...,:3]=np.where(al>0,a[...,:3]/np.maximum(al,1e-3),0); a=np.clip(a,0,255).astype(np.uint8)
        # bleed colours outwards so edges filter cleanly
        m=(a[...,3]<250).astype(np.uint8); rgb=a[...,:3].copy(); bl=cv2.blur((rgb*(1-m[...,None])).astype(np.float32),(9,9)); bw=cv2.blur((1-m).astype(np.float32),(9,9))[...,None]; rgb=np.where((m[...,None]>0)&(bw>.01),bl/np.maximum(bw,.01),rgb); a[...,:3]=np.clip(rgb,0,255); cv2.imwrite(f,a)
        if s.n is not None: x,y=s.n[...,0],s.n[...,1]; z=np.sqrt(np.clip(1-x*x-y*y,.02,1)); n=np.stack([z,y,x],-1); cv2.imwrite(f.replace('.png','_n.png'),np.clip(n*127.5+127.5,0,255).astype(np.uint8))
