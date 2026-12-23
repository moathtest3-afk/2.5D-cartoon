"""Bead eyes (faces.py 1) kept; head size and hair change.   python heads.py h=1..4
use(k) before act.Boy(), fit(boy,k) after every pose()"""
from lib import *; import kid, faces, heroes
S=kid.S
def curls(M,size=1.0,n=620,vol=0.0,top=None,line=0.0,droop=0.0,seed=3,wind=(0.25,0.05,0)):
    """ringlets; size = curl size, n = how many, vol = extra height on top, top = keep curls only above this height (short sides), line = hairline shift, droop = fall on the forehead"""
    r=np.random.default_rng(seed); K=[]; nu,nv=90,50; u,v=np.meshgrid(np.linspace(-np.pi,np.pi,nu),np.linspace(-np.pi/2,np.pi/2,nv),indexing='ij'); d=np.stack([np.sin(u)*np.cos(v),-np.cos(u)*np.cos(v),np.sin(v)],-1); fr=np.clip(-d[...,1],0,1)
    ln=0.70*fr**0.8-0.42*(1-fr)-0.10*np.abs(d[...,0])*(1-fr)+line; lift=S(ln-0.06 if top else ln-0.10,ln+0.05 if top else ln+0.10,d[...,2]); full=1.0 if top is None else S(top-0.08,top+0.12,d[...,2]); rad=0.93+0.085*lift+0.06*lift*full
    sk=mesh('scalp',(d*np.array([kid.RX,kid.RY,kid.RZ])*rad[...,None]).reshape(-1,3),grid_faces(nu,nv),M['hair']); K.append(sk)
    g=(1+5**0.5)/2; i=np.arange(n); z=1-2*(i+0.5)/n; ph=2*np.pi*i/g; q=np.stack([np.cos(ph)*np.sqrt(1-z*z),np.sin(ph)*np.sqrt(1-z*z),z],-1); fr=np.clip(-q[:,1],0,1); l=0.715*fr**0.8-0.40*(1-fr)+line; k=q[:,2]>l+0.02
    if top is not None: k&=q[:,2]>top
    q=q[k]; l=l[k]; prot=[]
    for j in range(9):
        turns=r.uniform(1.25,1.9); t=np.linspace(0,1,46); R=0.040*(1-0.42*t)*(0.6+0.4*S(0,0.15,t)); a=2*np.pi*turns*t*(1 if j%2 else -1); o=tube(f'curl{j}',np.stack([R*np.cos(a)-R[0],R*np.sin(a),0.070*t**0.9],-1),0.0205*(1-0.45*t**1.6)*(0.75+0.25*S(0,0.1,t)),M['hair'],10,cap=True); apply_mods(o); prot.append(o.data); D.objects.remove(o)
    B=np.array([kid.RX,kid.RY,kid.RZ])
    for d_,l_ in zip(q,l):
        d_=d_+r.normal(0,0.035,3); d_/=np.linalg.norm(d_); edge=1-S(0.0,0.30,d_[2]-l_); up=S(0.35,0.95,d_[2]); base=d_*B*(1.0+0.07*S(0.0,0.5,d_[2]-l_)+r.uniform(0,0.04)+vol*up*r.uniform(0.35,1.0)); out=d_/B; out/=np.linalg.norm(out)
        f=float(d_[1]<0); out=out+np.array([0,-(0.25+droop)*edge*f,-(0.22+droop)*edge])+np.array(wind)*0.9+r.normal(0,0.22,3); out/=np.linalg.norm(out); x=np.cross(out,r.normal(size=3)); x/=np.linalg.norm(x); y=np.cross(out,x); s=size*r.uniform(0.85,1.35)*(1-0.12*edge)
        m=Matrix.Identity(4); m.col[0][:3]=x*s; m.col[1][:3]=y*s; m.col[2][:3]=out*s; m.translation=base; K.append(inst(prot[r.integers(9)],m,None,'c'))
    e=empty('hair'); parent(K,e); return e
def tousled(M):
    """straight, thick, messy locks"""
    g=np.random.default_rng(11); K=[heroes.scalp(M,0.60,-0.45,-0.02,0.06)]; L=heroes.lock
    for ring,(v0,m,lo) in enumerate(((1.35,13,0.30),(0.95,20,0.0),(0.60,24,-0.22))):
        for i in range(m):
            u=-math.pi+2*math.pi*(i+0.5*(ring%2))/m+g.normal(0,0.06); f=(math.cos(u)+1)/2; sd=abs(math.sin(u))**2; end=((0.50+0.10*g.normal())*f-0.45*(1-f))*(1-sd)-0.10*sd
            if ring==2 and f>0.80: continue
            K.append(L(M,(u-0.22,v0),(u+0.20+g.normal(0,0.10),max(end,end*0.6+lo)+g.normal(0,0.05)),0.046+0.008*g.random(),1.04,1.13+0.09*g.random(),0.07,tip=0.25))
    for u,v,k in((0.5,0.95,1.42),(-0.6,1.05,1.38),(1.6,0.90,1.34),(-1.7,0.95,1.34),(2.8,0.95,1.36),(0.0,0.80,1.33)): K.append(L(M,(u*0.6,1.35),(u,v),0.040,1.08,k,0.03))
    e=empty('hair'); parent(K,e); return e
HEADS={1:dict(sc=0.80,R=(0.262,0.238,0.236),hair=lambda M:curls(M,0.86,620)),
 2:dict(sc=0.88,R=(0.238,0.228,0.246),hair=lambda M:curls(M,0.92,760,vol=0.26,top=0.42,line=0.02)),
 3:dict(sc=0.88,R=(0.250,0.236,0.240),hair=lambda M:curls(M,1.50,300,vol=0.05,droop=0.30,line=-0.04)),
 4:dict(sc=0.86,R=(0.246,0.232,0.242),hair=tousled)}
def use(k):
    faces.use(1); H=HEADS[k]; kid.RX,kid.RY,kid.RZ=H['R']; kid.hair=lambda M,col=None,seed=3,wind=(0,0,0),n=0:H['hair'](M)
def fit(boy,k):
    H=HEADS[k]; boy.hd.scale=(H['sc'],)*3; boy.hd.location.z=0.965-0.236+H['R'][2]*H['sc']-0.004; boy.hd.location.y=-0.012*H['sc']
if __name__=='__main__':
    import act, film, figures_scene as a_scene; from film import *
    k=arg('h',1); reset(); use(k); boy=act.Boy(); faces.nose(1); dry(boy.M); a_scene.lights(); i=16; t=i/FPS; x,y,z,sh=cam_at(t); cam=setcam((x,y,z),LENS,sh); s=setup(1080,1920,6,bounces=2); fast(s,6); p=act.perf
    act.perf=lambda t_,d=0:{**p(t_,d),'mouth':'smile','gx':0.05,'gy':0.0,'lid':0,'yaw':4,'browi':2,'browy':0}
    boy.pose(t,i//2,facedir=f'h{k}'); fit(boy,k); fit_border(s,cam,[o for o in D.objects if o.type=='MESH']); render_exr(f'film/head{k}.exr')
