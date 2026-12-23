from iraq import *; import kid
from shapely import affinity as af
def flatm(name,c): 
    m=pbr(name,c,1.0,spec=0.0); return m
M={}
def mt(c):
    if c not in M: M[c]=flatm('f'+c,c)
    return M[c]
_id=[10]
def tag(objs,i=None):
    """one ink id per thing"""
    if i is None: _id[0]+=1; i=_id[0]
    for o in objs: o.pass_index=i
    return i
class grp:
    def __init__(s,i=None): s.i=i
    def __enter__(s): s.b=set(D.objects); return s
    def __exit__(s,*a): tag(set(D.objects)-s.b,s.i)
WALLS=['#e2b777','#d9a565','#e8c48a','#d2985e','#e6bd86','#cf9f6e','#dcb184']
def tr(x,y,z,a=0): return Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')
def B(size,c,loc,rot=0,bev=0.012): o=box('b',size,mt(c),bev,1,loc,(0,0,rot)); tag([o]); return o
def shan(T,w,h=1.9,d=0.62,nb=3,c='#8a4f2c',c2='#a9683c',seed=0):
    """shanasheel drawn for ink: big clear shapes only"""
    r=np.random.default_rng(seed); g=['#2c4a78','#355a86','#f2b04a']
    def bb(s,cc,l,bev=0.01): o=bx('s',s,mt(cc),T,l,bev,1); tag([o]); return o
    bb((w+0.14,d+0.08,0.12),c2,(w/2,-d/2,0.06)); bb((w,d,h-0.3),c,(w/2,-d/2,h/2)); bb((w+0.22,d+0.16,0.09),c2,(w/2,-d/2-0.02,h-0.12)); bb((w+0.34,d+0.24,0.07),c,(w/2,-d/2-0.03,h-0.04)); bb((w+0.10,0.07,0.07),c2,(w/2,-d-0.02,h*0.36))
    n=int(w/0.21)
    with grp(): flat('sk',[(0,0.02)]+[p for i in range(n) for p in [(w*(i+.5)/n-w/n/2*math.cos(t),-0.03-0.10*math.sin(t)) for t in np.linspace(0,np.pi,7)]]+[(w,0.02)],mt(c2),0.03,T,-d-0.03)
    for f,(L,Tf,k) in enumerate(((w,T@Matrix.Translation((0,-d,0)),nb),(d,T@Matrix.Rotation(-math.pi/2,4,'Z'),1),(d,T@Matrix.Translation((w,-d,0))@Matrix.Rotation(math.pi/2,4,'Z'),1))):
        bw=L/k
        for i in range(k+1): o=bx('p',(0.07,0.07,h-0.3),mt(c2),Tf,(bw*i,-0.015,h/2),0.008,1); tag([o])
        for i in range(k):
            a,b=bw*i+0.075,bw*(i+1)-0.075; hole=arch((a+b)/2,h*0.42,b-a,h*0.42,14,0.1); o=flat('w',hole,mt(g[r.integers(3)]),0.02,Tf,-0.012); tag([o]); zs=h*0.84-(b-a)/2*1.1; cx=(a+b)/2; R=(b-a)/2
            for q,cc in((0.98,'#e0563a'),(0.62,'#f6c453')): o=flat('t',[(cx-R*q,zs),(cx+R*q,zs)]+[(cx+R*q*math.cos(t),zs+R*q*1.08*math.sin(t)) for t in np.linspace(0,np.pi,12)],mt(cc),0.02,Tf,-0.02); tag([o])
            for s_,l_ in(((0.018,0.02,h*0.42-R*1.1),(cx,-0.03,h*0.42+(h*0.42-R*1.1)/2)),((b-a,0.02,0.018),(cx,-0.03,zs)),((b-a,0.02,0.018),(cx,-0.03,(zs+h*0.42)/2))): o=bx('m',s_,mt(c),Tf,l_,0,1); tag([o])
            for q in np.arange(-3,4): 
                x0,x1=cx+q*R*0.5-0.08,cx+q*R*0.5+0.08
            lat=[]; z0,z1=0.17,h*0.33; stp=(b-a)/4
            for q in range(-4,9):
                for sg in(1,-1):
                    x0=a+q*stp; x1=x0+sg*(z1-z0); p0,p1=np.array([x0,z0]),np.array([x1,z1])
                    from shapely.geometry import LineString
                    ln=LineString([p0,p1]).intersection(sbox(a,z0,b,z1))
                    if ln.length>0.05: lat.append(ln.buffer(0.010,cap_style=2))
            with grp(): 
                for q in lat: flat('l',list(q.exterior.coords)[:-1],mt(c2),0.02,Tf,-0.016,bev=0.001)
    for x in(0.18,w-0.18):
        with grp(): flat('c',[(0,0),(d*0.9,0),(d*0.55,-0.12),(d*0.28,-0.34),(0,-0.62)],mt(c2),0.10,T@Matrix.Translation((x,0,0))@Matrix.Rotation(-math.pi/2,4,'Z'),0)
def bricks(T,L,H,n,seed,c,holes=()):
    """comic shorthand: a few courses of brick here and there"""
    r=np.random.default_rng(seed)
    for k in range(n):
        x,z=r.uniform(0.1,L-0.5),r.uniform(0.3,H-0.3); 
        for j in range(r.integers(2,5)):
            for i in range(r.integers(1,4)):
                px,pz=x+i*0.27+(j%2)*0.135,z+j*0.105
                if px>L-0.2 or any(h[0]-0.2<px<h[1]+0.2 and h[2]-0.1<pz<h[3]+0.1 for h in holes): continue
                o=bx('bk',(0.245,0.03,0.085),mt(c),T,(px,-0.006,pz),0.008,1); tag([o])
def roof(x0,y0,w,d,h,c,seed,hut=False,par=0.42,floor='#c98f5c'):
    r=np.random.default_rng(seed); B((w,d,h),c,(x0+w/2,y0+d/2,h/2)); B((w-0.02,d-0.02,0.02),floor,(x0+w/2,y0+d/2,h+0.01)); t=0.16; cap=tuple()
    for s,l in(((w,t,par),(x0+w/2,y0+t/2,h+par/2)),((w,t,par),(x0+w/2,y0+d-t/2,h+par/2)),((t,d,par),(x0+t/2,y0+d/2,h+par/2)),((t,d,par),(x0+w-t/2,y0+d/2,h+par/2))): B(s,c,l)
    for s,l in(((w+0.10,t+0.10,0.07),(x0+w/2,y0+t/2,h+par+0.03)),((w+0.10,t+0.10,0.07),(x0+w/2,y0+d-t/2,h+par+0.03)),((t+0.10,d+0.10,0.07),(x0+t/2,y0+d/2,h+par+0.03)),((t+0.10,d+0.10,0.07),(x0+w-t/2,y0+d/2,h+par+0.03))): B(s,'#f0d7a4',l,bev=0.015)
    if hut: hx,hy=x0+w*0.62,y0+d*0.66; B((1.5,1.6,1.7),r.choice(WALLS),(hx,hy,h+0.85)); B((1.7,1.8,0.10),'#f0d7a4',(hx,hy,h+1.74)); B((0.62,0.05,1.25),'#2f8a86',(hx-0.1,hy-0.81,h+0.64))
def tank(x,y,z,s=1.0,c='#8fb3c4'):
    B((0.95*s,0.95*s,0.80*s),c,(x,y,z+0.62*s),0.2,0.03); B((1.0*s,1.0*s,0.06),'#6f93a6',(x,y,z+1.03*s),0.2,0.01)
    for a,b in((-1,-1),(1,-1),(1,1),(-1,1)): B((0.07,0.07,0.24*s),'#5a4a48',(x+a*0.36*s,y+b*0.36*s,z+0.12*s))
def dome(x,y,z,R,c='#2aa39a',fin=True):
    p=catmull([(0.86*R,0),(1.0*R,0.34*R),(0.95*R,0.74*R),(0.62*R,1.20*R),(0.22*R,1.52*R),(0.001,1.78*R)],10); o=lathe('dome',p,mt(c),56,loc=(x,y,z)); tag([o])
    for k in range(14):
        a=2*math.pi*k/14; o=tube('rib',[(x+(q[0]+0.01)*math.cos(a),y+(q[0]+0.01)*math.sin(a),z+q[1]) for q in p],0.030*R/1.5,mt('#f0c04e'),6); tag([o],_id[0])
    with grp(): lathe('band',[(0.90*R,0.02*R),(1.02*R,0.10*R),(1.02*R,0.26*R),(0.99*R,0.30*R)],mt('#f3e2b8'),56,loc=(x,y,z)); lathe('dr',[(0.90*R,-0.5*R),(0.90*R,0.05*R)],mt('#e2b777'),40,loc=(x,y,z))
    with grp(): lathe('fin',[(0.02*R,1.7*R),(0.03*R,2.1*R)],mt('#f0c04e'),8,loc=(x,y,z)); sphere('f1',0.07*R,mt('#f0c04e'),(x,y,z+1.92*R),14); sphere('f2',0.05*R,mt('#f0c04e'),(x,y,z+2.08*R),14)
def minaret(x,y,h,r=0.42,c='#e8c48a'):
    with grp(): lathe('m1',[(r,0),(r*0.84,h*0.72)],mt(c),20,loc=(x,y,0))
    with grp(): lathe('m2',[(r*0.84,h*0.70),(r*1.5,h*0.74),(r*1.5,h*0.765),(r*0.6,h*0.765)],mt('#c9824a'),20,loc=(x,y,0))
    with grp(): lathe('m3',[(r*0.60,h*0.76),(r*0.56,h*0.90)],mt(c),16,loc=(x,y,0))
    for z in(0.25,0.42,0.58): 
        with grp(): lathe('mb',[(r*0.99,h*z),(r*0.985,h*z+0.30)],mt('#2aa39a'),20,loc=(x,y,0))
    with grp(): lathe('m4',[(r*0.62,h*0.90),(r*0.72,h*0.925),(r*0.55,h*0.965),(0.001,h*1.02)],mt('#2aa39a'),16,loc=(x,y,0)); lathe('m5',[(0.03,h),(0.02,h*1.07)],mt('#f0c04e'),6,loc=(x,y,0))
def palm(x,y,h,s=1.0,seed=0):
    r=np.random.default_rng(seed); L=r.uniform(-0.5,0.5); t=np.linspace(0,1,12)
    with grp(): tube('tk',np.stack([x+L*t**2,np.full(12,y),h*t],-1),np.linspace(0.17,0.11,12)*s,mt('#a56d3f'),8)
    for k in range(11):
        a=2*math.pi*k/11+r.uniform(-.2,.2); R=1.55*s*r.uniform(0.85,1.1); u=np.linspace(0,1,14); el=r.uniform(0.35,0.95); p=np.stack([x+L+R*u*math.cos(a),y+R*u*math.sin(a),h+R*(el*u-1.05*u**2)],-1); w=0.21*s*np.sin(np.pi*np.minimum(1,u*0.93+0.07))**0.7*(1+0.30*np.sign(np.sin(u*46))); side=np.array([-math.sin(a),math.cos(a),0]); G=np.stack([p+side*w[:,None]-np.array([0,0,0.10*s])*(w[:,None]/0.2),p,p-side*w[:,None]-np.array([0,0,0.10*s])*(w[:,None]/0.2)],1); o=surf('fr',G,mt(('#4f9a57','#3d8450','#6bb060')[k%3]),smooth=False); tag([o])
def cloth(a,b,sag,items,seed=0):
    r=np.random.default_rng(seed); a,b=np.array(a,float),np.array(b,float); t=np.linspace(0,1,40); p=a[None]*(1-t[:,None])+b[None]*t[:,None]; p[:,2]-=sag*4*t*(1-t); o=tube('ln',p,0.011,mt('#3a2a30'),5); tag([o]); q=0.06; f=lambda s:np.array([np.interp(s,t,p[:,k]) for k in range(3)]); L=np.linalg.norm(b-a); n_=np.cross((b-a)/L,[0,0,1])
    for w,h,c,st in items:
        s=np.linspace(q,q+w/L,14); v=np.linspace(0,1,9); G=np.stack([np.stack([f(x)+np.array([0,0,-h*y_])+n_*(0.16*y_*math.sin(x*40+seed)+0.12*y_**2)*1.0 for y_ in v]) for x in s]); o=surf('cl',G,mt(c)); solid(o,0.012); tag([o]); 
        if st:
            for k in range(1,6): 
                i=int(k*13/6); o=surf('st',G[i:i+2]+n_*-0.012,mt(st)); tag([o]); o=surf('st',G[i:i+2]+n_*0.012,mt(st)); tag([o])
        q+=w/L+0.03
def person(x,y,c,hc,look=0,arms=False,s=1.0,kind=0):
    e=empty('p',(x,y,0),(0,0,look),s); K=[lathe('bd',[(0.20,0.02),(0.22,0.10),(0.17,0.7),(0.16,0.95),(0.09,1.08),(0.001,1.10)],mt(c),18)]; h=sphere('hd',0.155,mt('#d2916a'),(0,0,1.24),18); K.append(h)
    K.append(lathe('hr',[(0.166,-0.03),(0.176,0.05),(0.125,0.155),(0.001,0.182)],mt(hc),18,loc=(0,0,1.24)))
    for s_ in(-1,1): K.append(tube('ar',[(s_*0.15,0,0.93),(s_*0.30,-0.06,0.98 if arms else 0.75),(s_*0.36,-0.12,1.34 if arms else 0.58)],0.055,mt(c),8)); K.append(sphere('hn',0.055,mt('#d2916a'),(s_*0.37,-0.13,1.39 if arms else 0.54),10))
    f=np.array([0,-0.62,0.78]); r_=np.array([1,0,0])
    for s_ in(-1,1): K.append(sphere('ey',0.026,mt('#1a1020'),tuple(np.array([0,0,1.24])+0.150*(f+r_*0.36*s_)/np.linalg.norm(f+r_*0.36*s_)),8))
    q=f-np.array([0,0.25,0.42]); K.append(sphere('mo',0.034,mt('#8a2a2c'),tuple(np.array([0,0,1.24])+0.140*q/np.linalg.norm(q)),8)); K[2].rotation_euler=(-0.75,0,0)
    parent(K,e)
    for k in K: tag([k])
def awning(x,y,z,w,d,c1,c2,side=1,n=7):
    """striped shade over a stall; side +1: leans out from the left wall"""
    for i in range(n):
        a,b=y+w*i/n,y+w*(i+1)/n; o=mesh('aw',[(x,a,z),(x+side*d,a,z-0.42),(x+side*d,b,z-0.42),(x,b,z),(x+side*d,a,z-0.60),(x+side*d,(a+b)/2,z-0.68),(x+side*d,b,z-0.60)],[(0,1,2,3),(1,4,5,6,2)],mt(c1 if i%2 else c2),smooth=False); tag([o])
def pigeon(loc,yaw,pitch,roll,flap,s=1.0,c='#f3efe6',wt='#6f7f98',seed=0):
    e=empty('bird',loc,(pitch,roll,yaw),s); K=[]
    p=[(0.001,-0.20),(0.050,-0.17),(0.085,-0.06),(0.088,0.04),(0.060,0.15),(0.040,0.21)]; o=lathe('pb',catmull(p,5),mt(c),20); o.rotation_euler=(math.pi/2,0,math.pi); K.append(o); K.append(sphere('ph',0.056,mt(wt),(0,-0.225,0.045),18)); K.append(lathe('bk',[(0.018,0),(0.014,0.025),(0.001,0.052)],mt('#f0a03c'),8,loc=(0,-0.272,0.040))); K[-1].rotation_euler=(math.pi/2+0.2,0,0)
    for s_ in(-1,1): K.append(sphere('ey',0.0125,mt('#1a1020'),(s_*0.047,-0.246,0.058),8))
    a=np.linspace(-0.5,0.5,6); tl=[(0,0.14,0.0)]+[(0.20*math.sin(q),0.14+0.24*math.cos(q),0.0) for q in np.linspace(-0.55,0.55,11)]; K.append(mesh('tl',tl,[tuple(range(len(tl)))],mt(c),smooth=False)); solid(K[-1],0.012); tl2=[(0.17*math.sin(q),0.14+0.17*math.cos(q),0.010) for q in np.linspace(-0.5,0.5,9)]+[(0.20*math.sin(q),0.14+0.205*math.cos(q),0.010) for q in np.linspace(0.5,-0.5,9)]; K.append(mesh('tb',tl2,[tuple(range(18))],mt(wt),smooth=False))
    for s_ in(-1,1):
        span=np.linspace(0,1,15); X=0.055+0.50*span; bend=flap*np.sin(span*1.25)*0.52; Z=0.045+bend; X=0.055+0.50*np.sin(span*1.35)/np.sin(1.35)*math.cos(flap*0.55); lead=-0.085-0.10*np.sin(span*np.pi*0.85)+0.20*span**2.4; trail=0.115-0.02*span+0.055*np.abs(np.sin(span*np.pi*5.0))*span**0.5+0.02*span
        G=np.stack([np.stack([s_*X,lead*(1-q)+trail*q,Z+0.02*math.sin(q*3)],-1) for q in np.linspace(0,1,8)],1); o=surf('wg',G,mt(c)); solid(o,0.014); K.append(o); G2=np.stack([np.stack([s_*X[8:],lead[8:]*(1-q)+trail[8:]*q,Z[8:]+0.02*math.sin(q*3)+w_],-1) for q in np.linspace(0,1,6)],1) if False else None
        for w_ in(0.013,-0.013): o=surf('wt',np.stack([np.stack([s_*X[9:],lead[9:]*(1-q)+trail[9:]*q,Z[9:]+0.02*math.sin(q*3)+w_],-1) for q in np.linspace(0,1,6)],1),mt(wt)); K.append(o)
        o=surf('wb',np.stack([np.stack([s_*X[:10],lead[:10]*(1-q)+trail[:10]*q,Z[:10]+0.02*math.sin(q*3)+0.013],-1) for q in(0.62,0.76)],1),mt(wt)); K.append(o)
    parent(K,e); 
    for k in K: tag([k])
    return e
def kite(loc,rot,s,grip):
    e=empty('kite',loc,rot,s); K=[]; hexa=[(0.62*math.cos(a),0.62*math.sin(a)) for a in np.radians([30,90,150,210,270,330])]; cs=['#d8323a','#f6e3b4','#2aa39a','#d8323a','#f6e3b4','#f2a93b']
    for i in range(6): a,b=hexa[i],hexa[(i+1)%6]; o=mesh('kp',[(0,0,0),(a[0],0.03,a[1]),(b[0],0.03,b[1])],[(0,1,2)],mt(cs[i]),smooth=False); solid(o,0.012); K.append(o)
    for i in range(3): a,b=hexa[i],hexa[i+3]; K.append(tube('ks',[(a[0]*1.05,-0.02,a[1]*1.05),(0,-0.03,0),(b[0]*1.05,-0.02,b[1]*1.05)],0.014,mt('#6b4026'),6))
    t=np.linspace(0,1,40); tail=np.stack([0.16*np.sin(t*11)*t**0.5+0.35*t,0.30*t,-0.60-2.2*t],-1); K.append(tube('kt',tail,0.012,mt('#3a2a30'),5))
    for j in range(8): q=tail[4+j*4]; w=0.13; K.append(mesh('bow',[(q[0],q[1],q[2]),(q[0]-w,q[1]-0.02,q[2]+0.08),(q[0]-w,q[1]-0.02,q[2]-0.08),(q[0]+w,q[1]-0.02,q[2]+0.08),(q[0]+w,q[1]-0.02,q[2]-0.08)],[(0,1,2),(0,4,3)],mt(cs[j%6]),smooth=False)); solid(K[-1],0.01)
    parent(K,e)
    for k in K: tag([k])
    a=np.array(grip); b=np.array(loc); t=np.linspace(0,1,40)[:,None]; p=a*(1-t)+b*t; p[:,2]-=(0.55*4*t*(1-t))[:,0]; o=tube('str',p,0.0045,mt('#fff6e0'),5); tag([o]); return e
ZK=7.35
def hero(face='thrill'):
    K=kid.mats(face,0.0)
    for k,m in K.items():
        if hasattr(m,'node_tree') and k not in('faceimg',):
            b=P(m).inputs
            for q in('Coat Weight','Sheen Weight','Subsurface Weight','Specular IOR Level'):
                for l in list(b[q].links): m.node_tree.links.remove(l)
                b[q].default_value=0
            for l in list(b['Normal'].links): m.node_tree.links.remove(l)
            b['Roughness'].default_value=1
    P(K['hair']).inputs['Base Color'].default_value=srgb('#2b1f3a'); P(K['hair']).inputs['Specular IOR Level'].default_value=1.0; P(K['hair']).inputs['Roughness'].default_value=0.28
    b=set(D.objects); root,hd,grip=kid.leaping(K); root.location=(0,0,ZK); root.rotation_euler=(0,math.radians(-9),math.radians(10)); C.view_layer.update()
    for o in set(D.objects)-b:
        n=o.name.split('.')[0]; o.pass_index={'head':2,'nose':2,'ear':2,'earin':2,'scalp':3,'c':3,'robe':4,'sleeve':5,'wrap':6,'tail':7,'fr':8,'palm':9,'wrist':9,'f':9,'th':9,'trouser':10}.get(n,10)
        if n in('scalp','c'): o.visible_shadow=False
    b_=set(D.objects); g=np.random.default_rng(4); hip,kn,an=np.array((0.075,0.055,0.430)),np.array((0.165,-0.235,0.350)),np.array((0.270,-0.500,0.150)); Pp=catmull([hip,kn,an],14); T_,N_,B2=frames(Pp); t=np.linspace(0,1,len(Pp)); R_=np.interp(t,np.linspace(0,1,4),(0.070,0.060,0.050,0.056))
    for q,a0,sp in((0.42,0.4,1.5),(0.47,2.2,1.7),(0.52,1.0,1.3),(0.57,3.0,1.5),(0.72,0.2,1.2),(0.79,2.4,1.5),(0.36,3.2,1.2)):
        i=q*(len(Pp)-1); f=lambda A:np.array([np.interp(i,range(len(Pp)),A[:,k]) for k in range(3)]); c0,n0,b0=f(Pp),f(N_),f(B2); r=np.interp(i,range(len(Pp)),R_)*1.012; a=np.linspace(a0,a0+sp,12); d0=f(T_); pts=[c0+(n0*math.cos(x)+b0*math.sin(x))*r+d0*0.018*math.sin((x-a0)/sp*math.pi) for x in a]; tube('wr',pts,0.0016+0.0022*np.sin(np.linspace(0,math.pi,12)),mt('#8f7fb4'),5)
    for q,cc in((0.955,'#d9c9ae'),(0.915,'#2f5d86')):
        i=int(q*(len(Pp)-1)); a=np.linspace(0,2*math.pi,30); tube('cuff',[Pp[i]+(N_[i]*math.cos(x)+B2[i]*math.sin(x))*(R_[i]*1.04) for x in a],0.010 if q>0.93 else 0.006,mt(cc),8,cap=False)
    for o in set(D.objects)-b_: o.parent=root; o.pass_index=11
    return root.matrix_world@Vector(grip)
def city():
    # the two houses that make the canyon, then the street running away
    HL,HR=6.55,6.15; XL,XR=-1.55,1.55
    roof(XL-5.0,0.4,5.0,7.2,HL,WALLS[0],1,hut=True); roof(XR,0.9,5.0,6.4,HR,WALLS[1],2)
    roof(XL-5.2,7.7,5.2,6.0,5.5,WALLS[3],3); roof(XR,7.4,5.0,6.8,6.7,WALLS[2],4,hut=True); roof(XL-5,13.8,5.0,6,6.3,WALLS[4],5,hut=True); roof(XR,14.3,5.4,6,5.4,WALLS[5],6)
    TL=lambda y:tr(XL,y,0,math.pi/2); TR_=lambda y:tr(XR,y,0,-math.pi/2)
    shan(TL(1.1)@Matrix.Translation((0,0,3.55)),2.5,1.95,0.52,3,seed=1); shan(TL(4.5)@Matrix.Translation((0,0,3.35)),2.6,1.9,0.55,4,'#6f3d24','#925430',2); shan(TL(8.3)@Matrix.Translation((0,0,2.7)),2.4,1.8,0.55,3,seed=3); shan(TL(14.3)@Matrix.Translation((0,0,3.2)),2.6,1.9,0.55,3,seed=8)
    shan(TR_(4.3)@Matrix.Translation((0,0,3.15)),2.7,1.95,0.52,4,'#7a4426','#a0602f',4); shan(TR_(7.1)@Matrix.Translation((0,0,3.35)),2.1,1.8,0.50,3,seed=5); shan(TR_(11.6)@Matrix.Translation((0,0,3.6)),2.6,1.9,0.55,3,'#6f3d24','#925430',6); shan(TR_(18)@Matrix.Translation((0,0,2.6)),2.6,1.9,0.55,3,seed=9)
    for T,L,H,s,c in((TL(0.4),7.2,3.4,1,'#d09c58'),(TR_(7.3),6.4,3.0,2,'#c68f4e'),(TL(7.7),6,2.6,3,'#c48a50'),(TR_(14.2),6.8,3.3,4,'#d6ac6c')): bricks(T,L,H,9,s,c)
    for T,L,H,s,c in((TL(0.4),7.2,1.0,11,'#d09c58'),(TR_(7.3),6.4,0.9,12,'#c68f4e')): bricks(T@Matrix.Translation((0,0,5.35)),L,H,5,s,c)
    for T,x in((TL(0.4),1.6),(TL(0.4),5.2),(TR_(7.3),2.2),(TR_(7.3),5.3),(TL(7.7),3.0),(TR_(14.2),3.2)):
        o=flat('dr',arch(x,0.0,0.95,2.0,14,0.1),mt('#2f8a86'),0.05,T,-0.02); tag([o]); q=Polygon(arch(x,0.0,1.22,2.15,14,0.1)).difference(Polygon(arch(x,-0.1,0.95,2.1,14,0.1))); o=flat('df',list((q if q.geom_type=='Polygon' else q.geoms[0]).exterior.coords)[:-1],mt('#f0d7a4'),0.08,T,-0.03); tag([o])
    for x0,y,s,H in((-1.55,0.4,-1,6.4),(1.55,0.9,1,6.0)):
        g=np.random.default_rng(31+s)
        for j in range(int((H-2.4)/0.118)):
            z=2.4+j*0.118; k=0
            while k<0.74:
                L=0.30 if (j+int(k/0.3))%2 else 0.19
                if g.random()<(0.92 if k<0.3 else 0.34): B((L-0.018,0.05,0.098),g.choice(['#d8a25c','#c98f4c','#e6bd80','#d09a58']),(x0+s*(k+L/2+0.004),y-0.012,z),0,0.010)
                k+=L
    with grp(): tube('pipe',[(-2.02,0.30,1.0),(-2.02,0.30,6.35)],0.060,mt('#2f8a86'),10)
    for z in(3.1,4.3,5.5): B((0.20,0.10,0.07),'#1f5f60',(-2.02,0.32,z))
    # street
    o=mesh('st',[(XL,-4,0),(XR,-4,0),(XR,60,0),(XL,60,0)],[(0,1,2,3)],mt('#d8b48c'),smooth=False); tag([o]); r=np.random.default_rng(3)
    for j in range(44):
        x=XL+0.12+0.18*(j%2); y=0.5+j*0.40
        while x<XR-0.35:
            w=r.uniform(0.34,0.56)
            if r.random()<0.62: B((w-0.05,0.35,0.02),r.choice(['#cfa67c','#e2c39c','#c99b72','#d9b48c']),(x+w/2,y,0.01),0,0.03)
            x+=w
    awning(XL,1.7,2.75,2.5,1.05,'#d8323a','#f8ead0',1); awning(XR,4.5,2.65,2.3,1.0,'#2aa39a','#f8ead0',-1); awning(XL,7.9,2.6,2.6,1.0,'#f2a93b','#f8ead0',1); awning(XR,9.6,2.7,2.4,1.0,'#d8323a','#f8ead0',-1)
    for (x,y,c) in((0.95,2.3,'#f28c2c'),(0.95,2.75,'#d8323a'),(0.95,3.2,'#8fbf4a'),(-0.75,5.2,'#f6c453'),(-0.75,5.65,'#a34a86'),(-0.8,9.6,'#f28c2c')):
        B((0.42,0.40,0.30),'#a9683c',(x,y,0.15)); 
        for k in range(9): o=sphere('fr',0.085,mt(c),(x-0.12+0.12*(k%3),y-0.12+0.12*(k//3),0.34+0.03*(k==4)),12); tag([o])
    for (x,y,c,h,l,a) in((0.10,3.6,'#f3ead6','#2b1f3a',0.3,True),(-0.35,4.5,'#5b7fb8','#c8323a',-0.4,True),(0.45,5.4,'#3a2a48','#3a2a48',0.2,False),(-0.1,6.6,'#e9dfc8','#f8f4ea',0.0,True),(0.5,7.6,'#8a5a78','#2b1f3a',0.4,True),(-0.45,8.6,'#e6c17f','#2b1f3a',0,False),(0.15,10.2,'#3a2a48','#3a2a48',0.1,False),(0.4,12.4,'#f3ead6','#f8f4ea',0,False),(-0.3,13.6,'#5b7fb8','#2b1f3a',0,False)): person(x,y,c,h,l,a)
    for a,b,s in(((XL,2.6,5.6),(XR,3.5,5.3),0.35),((XL,6.6,5.2),(XR,6.0,5.4),0.3)): cloth(a,b,s,[(0.55,0.75,'#fff4e0',None),(0.50,0.62,'#5b7fb8',None),(0.62,0.70,'#f6c453','#d8323a')] if s>0.32 else [(0.60,0.72,'#d8323a',None),(0.55,0.66,'#fff4e0','#5b7fb8'),(0.45,0.6,'#8fbf4a',None)],1)
    # roof life
    tank(-3.3,3.0,HL,1.05); tank(3.9,5.3,HR,1.0,'#c9d3d6'); tank(3.2,11.4,6.7,1.0); cloth((-2.0,2.3,HL+1.55),(-2.1,6.6,HL+1.5),0.22,[(0.9,1.0,'#fff4e0','#5b7fb8'),(0.8,0.9,'#d8323a',None),(0.9,1.05,'#f6e3b4',None),(0.7,0.8,'#2aa39a',None)],2)
    for y in(2.3,6.6): B((0.07,0.07,1.65),'#6b4026',(-2.05,y,HL+0.82))
    for x,y in((2.05,2.0),(2.45,2.05)): o=jar(None,(x,y,HR),0.85,mat=mt('#c96f42')); tag([o])
    o=jar(None,(-1.95,1.25,HL),0.9,mat=mt('#c96f42')); tag([o])
    # carpet over the right parapet
    a=[(XR+0.45,HR+0.30),(XR+0.16,HR+0.485),(XR-0.03,HR+0.485),(XR-0.07,HR+0.42),(XR-0.07,HR-0.75)]; G=np.stack([np.array([[x,y,z] for x,z in a]) for y in np.linspace(1.7,3.1,6)]); o=surf('cp',G,mt('#b3202a'),smooth=False); solid(o,0.02,1); tag([o])
    for y0,y1,c in((1.85,2.95,'#f0c04e'),(1.97,2.83,'#26406e'),(2.15,2.65,'#f0c04e'),(2.25,2.55,'#b3202a')): o=mesh('cq',[(XR-0.095,y0,HR+0.34-(y0-1.85)*0.6),(XR-0.095,y1,HR+0.34-(y0-1.85)*0.6),(XR-0.095,y1,HR-0.67+(y0-1.85)*0.6),(XR-0.095,y0,HR-0.67+(y0-1.85)*0.6)],[(0,1,2,3)],mt(c),smooth=False); tag([o]); o.location.x=-0.004*(y0-1.8)*10
    # a roof bed, the way people sleep in summer
    B((1.0,1.9,0.10),'#6b4026',(2.75,3.6,HR+0.40)); B((0.96,1.84,0.18),'#f3ead6',(2.75,3.6,HR+0.54),0,0.05); B((0.7,0.42,0.16),'#5b7fb8',(2.75,4.25,HR+0.70),0,0.06)
    for a,b in((-1,-1),(1,-1),(-1,1),(1,1)): B((0.07,0.07,0.75),'#6b4026',(2.75+a*0.48,3.6+b*0.92,HR+0.37))
    # the city behind
    g=np.random.default_rng(21)
    for y in range(21,62,6):
        x=-34
        while x<34:
            w,d,h=g.uniform(3.6,6),g.uniform(4,5.4),g.uniform(3.4,6.2)*(1.0 if y<40 else 0.85)
            if not(-1.4<x+w/2<1.4 and y<30) and not(-14<x+w/2<-3 and 25<y<38): roof(x,y,w,d,h,g.choice(WALLS),int(g.integers(999)),hut=g.random()<0.4,par=0.4)
            x+=w+g.uniform(0.2,1.2)
    B((9.5,9,5.6),'#e8c48a',(-8.2,31,2.8)); dome(-8.2,31,7.2,3.4); minaret(-3.6,27.5,15.5,0.55); minaret(-13.4,28.5,13.8,0.55); dome(9.5,40,5.6,2.2,'#e0a43a'); minaret(13,39,12.5,0.5)
    for i,(x,y,h) in enumerate(((4.6,20.5,8.4),(-3.6,21.5,8.0),(7.6,25,9.2),(-15,24,9.0),(14,28,9),(3,34,8.8),(19,33,9),(-20,36,9),(6,47,8.2),(-6,48,8.6),(24,45,9),(-1.5,45,8.8))): palm(x,y,h,1.15,i)
    o=mesh('rv',[(-90,66,0.02),(90,66,0.02),(90,92,0.02),(-90,92,0.02)],[(0,1,2,3)],mt('#7cc6c4'),smooth=False); tag([o]); o=mesh('gr',[(-140,18,0),(140,18,0),(140,400,0),(-140,400,0)],[(0,1,2,3)],mt('#d9b07a'),smooth=False); tag([o])
    for i in range(46): x=-70+i*3.1+g.uniform(-1,1); palm(x,96+g.uniform(-2,3),g.uniform(6,9),1.5,100+i) if i%2 else roof(x,95,g.uniform(3,5),5,g.uniform(3,5.5),g.choice(WALLS),i)
def atpx(u,v,dist):
    """world point seen at page position u,v (0..1, v down) at a distance"""
    o=C.scene.camera; k=18/o.data.lens; d=Vector(((u-0.5)*2*k*9/16,(0.5-v)*2*k,-1)); return o.matrix_world@(d.normalized()*dist)
def bird(u,v,dist,fwd,up,flap,s,c,w,i=0):
    """fwd / up in page space: x right, y up, z towards the reader"""
    R_=C.scene.camera.matrix_world.to_3x3(); f=(R_@Vector(fwd)).normalized(); q=(R_@Vector(up)); q=(q-f*q.dot(f)).normalized(); x=(-f).cross(q); e=pigeon((0,0,0),0,0,0,flap,s,c,w,i); m=Matrix.Identity(4)
    m.col[0][:3]=x*s; m.col[1][:3]=-f*s; m.col[2][:3]=q*s; m.translation=atpx(u,v,dist); e.matrix_world=m; return e
def birds():
    W_,G_,B_='#f7f2e7','#dfe3ec','#7a8aa4'; T_='#a8623c'; N_='#4f5f80'
    for i,a in enumerate(((0.050,0.655,0.98,(0.55,0.62,0.55),(-0.45,0.62,0.35),0.80,0.60,W_,B_),(0.930,0.655,1.04,(-0.62,0.50,0.55),(0.40,0.70,0.30),0.95,0.60,W_,T_),(0.945,0.330,2.0,(-0.70,0.42,0.50),(0.30,0.80,0.35),0.80,0.74,W_,B_),(0.205,0.555,2.7,(0.80,0.35,0.30),(-0.2,0.85,0.45),0.95,0.84,W_,T_),(0.250,0.080,5.4,(0.7,0.5,0.3),(-0.3,0.8,0.4),0.9,0.95,W_,B_),(0.420,0.045,6.8,(0.7,0.4,0.3),(-0.2,0.8,0.4),0.3,0.95,W_,T_),(0.095,0.145,8.4,(0.7,0.4,0.3),(-0.2,0.8,0.4),0.7,0.95,W_,N_))): bird(*a,i)
def birds_old():
    for i,(l,y,p,r,f,s,c,w) in enumerate((((-0.62,-0.72,ZK+0.32),2.55,-0.35,0.45,0.85,0.66,'#f6f1e6','#7a8aa4'),((0.80,-0.30,ZK+0.10),-2.35,-0.2,-0.5,-0.55,0.72,'#d9dce6','#4f5f80'),((-0.88,0.55,ZK+1.02),2.2,-0.5,0.2,1.0,0.80,'#f6f1e6','#a8623c'),((0.95,0.95,ZK+1.12),-2.7,-0.3,-0.3,0.35,0.80,'#f6f1e6','#7a8aa4'),((-1.15,1.7,ZK-0.45),2.0,-0.2,0.5,-0.4,0.85,'#d9dce6','#4f5f80'),((0.62,1.9,ZK-1.05),-2.2,0.1,-0.4,0.9,0.85,'#f6f1e6','#a8623c'),((-0.45,2.6,ZK-1.7),1.4,0,0.3,0.6,0.85,'#f6f1e6','#7a8aa4'),((1.9,3.4,ZK+1.7),-2.4,-0.3,-0.2,0.9,0.95,'#f6f1e6','#7a8aa4'),((-2.4,4.6,ZK+1.9),2.5,-0.4,0.3,-0.3,0.95,'#f6f1e6','#a8623c'),((-1.2,6.5,ZK+2.9),2.6,-0.3,0.2,0.8,1.0,'#f6f1e6','#7a8aa4'),((3.4,7.5,ZK+2.5),-2.6,-0.2,-0.2,0.2,1.0,'#f6f1e6','#7a8aa4'),((0.9,9.5,ZK+3.6),3.0,-0.3,0,1.0,1.1,'#f6f1e6','#a8623c'))): pigeon(l,y,p,r,f,s,c,w,i)
def wall_word(text='هوووب!',y0=1.05,y1=6.9,z0=5.62):
    P_,w=ar.polys(text,font=f'{HERE}/fonts/Lalezar-Regular.ttf',size=1.0); L=y1-y0; k=L/w; g=unary_union([Polygon(o,h) for o,h in P_]); b=g.bounds; k=min(L/(b[2]-b[0]),1.25/(b[3]-b[1])*1.0); sy=1.22/(b[3]-b[1]); sx=L/(b[2]-b[0]); g=af.affine_transform(g,[sx,0,0,sy,y0-b[0]*sx,z0-b[1]*sy])
    T=Matrix.Translation((XLW+0.02,0,0))@Matrix.Rotation(math.pi/2,4,'Z')
    for r,cc,off,th in((0.105,'#b3202a',-0.10,0.16),(0.0,'#fff3d6',-0.22,0.10)):
        q=g.buffer(r,quad_segs=5) if r else g
        for i,o in enumerate(q.geoms if hasattr(q,'geoms') else [q]):
            e=flat('word',list(o.exterior.coords)[:-1],mt(cc),th,T,off,[list(h.coords)[:-1] for h in o.interiors],0.006); tag([e],9000+(0 if r else 1))
XLW=-1.55
def cam(k='main'):
    if k=='main': return camera((0.13,-1.74,ZK+1.02),(0.13-0.075,-1.74+0.90,ZK+1.02-0.42),19,roll=-6)
    if k=='eyes': return camera((0.10,-1.15,ZK+1.02),(-0.02,-0.2,ZK+1.02),95)
def passes(w,h,spp=2):
    s=setup(w,h,spp,bounces=0,denoise=False); s.cycles.use_adaptive_sampling=False; s.cycles.filter_width=0.6; s.view_layers[0].cycles.use_pass_volume_direct if False else None
    v=s.view_layers[0]; v.use_pass_normal=True; v.use_pass_z=True; v.use_pass_diffuse_direct=True; v.use_pass_diffuse_color=True; v.use_pass_glossy_direct=True; v.use_pass_object_index=True; v.use_pass_position=True; v.use_pass_combined=False; s.render.film_transparent=True; return s
if __name__=='__main__':
    reset(); t=time.time(); city() if arg('city',1) else None; g=hero(arg('face','thrill')); cam(arg('cam','main')); C.view_layer.update(); [o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons)) for o in D.objects if o.type=='MESH' and o.name.split('.')[0] in('b','s','p','m','bk')]; birds(); kite(atpx(0.795,0.098,6.2),(0.30,0.30,-0.40),1.12,g); print('built',round(time.time()-t,1),len(D.objects))
    world(color='#000000',strength=0); light('SUN',(0,0,10),3.14159,'#ffffff',0.0,target=None,rot=(math.radians(arg('el',57.0)),0,math.radians(arg('az',-24.0)))); passes(arg('W',540),arg('H',960),arg('spp',2)); render_exr(arg('out','out/c.exr'))
