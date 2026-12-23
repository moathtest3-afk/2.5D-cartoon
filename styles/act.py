"""Acting: the hero's rig and what he does over the four seconds"""
from lib import *; import kid, face
from kid import S
A=lambda *v: np.array(v,float)
def key(t,ks,ease=True):
    """value at time t from [(time,value),...], eased between keys"""
    if t<=ks[0][0]: return ks[0][1]
    for (a,u),(b,v) in zip(ks,ks[1:]):
        if t<=b: q=(t-a)/(b-a); q=q*q*(3-2*q) if ease else q; return u+(v-u)*q
    return ks[-1][1]
def nrm(v): return v/np.linalg.norm(v)
def frame(loc,z,y):
    z=Vector(z).normalized(); y=Vector(y); b=-(y-z*y.dot(z)).normalized(); a=b.cross(z).normalized(); m=Matrix.Identity(4); m.col[0][:3]=a; m.col[1][:3]=b; m.col[2][:3]=z; m.translation=Vector(loc); return m
TB=1.22                                             # the moment the cat brushes past
def perf(t,d=0):
    """all the numbers of the performance at time t; d = drawing number, for the shiver"""
    p={}
    p['lift']=key(t,[(0.16,0.30),(0.62,1.07),(0.80,1.0),(TB,1.0),(TB+0.10,0.74),(TB+0.26,1.05),(TB+0.42,1.0)]); p['clutch']=key(t,[(TB+0.02,0.0),(TB+0.20,1.08),(TB+0.32,1.0)])
    p['yaw']=key(t,[(0,-15),(0.30,-16),(0.74,-2),(TB-0.06,-1),(TB+0.10,17),(1.62,18),(1.98,5),(2.30,7),(4,9)]); p['pitch']=key(t,[(0,0.03),(0.7,-0.03),(TB,0.0),(TB+0.10,0.13),(1.62,0.14),(1.98,0.0),(2.6,0.02),(4,0.0)]); p['roll']=key(t,[(0,-0.05),(0.74,0.02),(TB,0.0),(TB+0.12,0.10),(1.62,0.09),(2.0,0.02),(2.35,0.05),(4,0.055)])
    q=lambda ks:key(t,ks); p['gx']=q([(0.26,-0.80),(0.36,0.0),(TB-0.16,0.05),(TB-0.06,0.92),(1.58,0.95),(1.70,0.0),(2.06,0.0),(2.16,0.98),(3.90,1.0),(3.98,0.0),(6,0.0)]); p['gy']=q([(0,0.0),(TB-0.16,0.0),(TB-0.02,0.30),(1.56,0.62),(1.70,0.05),(2.16,-0.10),(3.90,-0.06),(3.98,0.04),(6,0.04)])
    p['browi']=q([(0,2),(0.36,-6),(TB-0.04,-6),(TB+0.06,-16),(1.62,-12),(2.10,-20),(2.5,-27),(4,-29)]); p['browy']=q([(0,2),(0.40,-10),(TB-0.02,-8),(TB+0.06,-30),(1.62,-12),(2.10,-10),(3.90,-10),(4.02,-24),(6,-24)]); p['eh']=q([(0,126),(TB-0.02,128),(TB+0.06,158),(1.55,140),(2.1,134),(2.45,142),(3.90,146),(4.02,162),(6,164)]); p['ew']=q([(0,104),(TB,104),(TB+0.06,114),(1.6,106),(3.90,108),(4.02,116),(6,116)])
    bl=lambda c,w=0.085:max(0,1-abs(t-c)/w); p['lid']=min(1,1.25*max(bl(0.50),bl(1.74),bl(1.93,0.07),bl(3.93,0.07)))
    p['mouth']='flat' if t<TB-0.03 else 'yelp' if t<TB+0.24 else 'oh' if t<1.70 else 'flat' if t<2.10 else 'uneasy' if t<2.45 else ('uneasy','wobble')[d%2] if t<3.7 else 'wobble' if t<4.24 else 'oh'
    p['sq']=key(t,[(TB-0.02,1.0),(TB+0.05,0.940),(TB+0.16,1.045),(TB+0.30,0.985),(TB+0.44,1.0)])*(1+0.0045*math.sin(3.0*t)); p['hop']=key(t,[(TB+0.05,0),(TB+0.15,0.045),(TB+0.27,0)])
    p['shiver']=0.0040*(1 if d%2 else -1)*sm01((t-2.30)/0.35)
    damp=lambda t0,a,w,k:0 if t<t0 else a*math.exp(-k*(t-t0))*math.sin(w*(t-t0)); p['swx']=0.05*math.sin(2.1*t)+damp(0.22,-0.26,7.4,1.5)+damp(TB+0.02,0.34,8.6,1.6); p['swy']=0.04*math.sin(1.6*t+1)+damp(0.30,0.16,7.0,1.5)+damp(TB+0.02,-0.42,8.2,1.5)
    p['gust']=1.0+0.55*math.exp(-((t-TB-0.10)/0.22)**2)+0.30*math.exp(-((t-2.0)/0.35)**2); p['phi']=5.6*t+0.9*sm01((t-TB)/0.4)
    # the flame: steady, then it struggles and dies
    p['fl']=(1+0.045*math.sin(17*t)+0.03*math.sin(29*t+1))*key(t,[(3.22,1.0),(3.28,0.42),(3.34,0.95),(3.42,0.30),(3.50,0.80),(3.58,0.12),(3.64,0.35),(3.72,0.0)],False); return p
def sm01(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def tail(M,pts,wid,ph,phase,rng,tile=2.1):
    """a flying end of the scarf with a wave running down it"""
    K=[]; Pp=catmull(pts,16); t=np.linspace(0,1,len(Pp)); W=np.interp(t,np.linspace(0,1,len(wid)),wid); T,N,B=frames(Pp,(0,0,1)); v=np.linspace(-1,1,22); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Pp,axis=0),axis=1))])
    curl=(0.030+0.055*t[:,None])*np.sin(v[None]*2.6+t[:,None]*7+ph[0]-phase)*S(0,0.25,t)[:,None]+0.018*np.sin(v[None]*6+t[:,None]*11+ph[1]-phase*1.4)
    Q=Pp[:,None]+(W[:,None]*v[None])[...,None]*N[:,None]*(1-0.12*np.abs(np.sin(t*9))[:,None,None])+curl[...,None]*B[:,None]; o=surf('tail',Q,M['shmagh'],uvs=(L[-1]*tile*1.45,W.mean()*2*tile*1.45)); solid(o,0.007); K.append(o)
    V=[];F=[]                                      # tassels in one mesh
    for j in range(22):
        b=Q[-1,j]; d=T[-1]+rng[j,:3]*0.22+A(0,0,-0.15); d/=np.linalg.norm(d); ln=0.030+0.018*rng[j,3]; a1=np.cross(d,[0,0,1.0]); a1/=np.linalg.norm(a1)+1e-9; a2=np.cross(d,a1); n0=len(V)
        for q,r in((-0.15,0.0042),(0.5,0.0042),(1.0,0.0022)):
            for k in range(6): c=2*math.pi*k/6; V.append(b+d*ln*q+(a1*math.cos(c)+a2*math.sin(c))*r)
        F+=[(n0+6*l+k,n0+6*l+(k+1)%6,n0+6*l+6+(k+1)%6,n0+6*l+6+k) for l in(0,1) for k in range(6)]+[tuple(n0+12+k for k in range(6))]
    K.append(mesh('fr',V,F,M['fringe'])); return K
class Boy:
    LS=1.32
    def __init__(s,lamp=15.0,flame=70):
        s.M=M=kid.mats('uneasy'); s.root=empty('kid'); b=set(D.objects)
        for g in(-1,1): kid.leg(M,(g*0.068,0.0,0.34),(g*0.074,-0.004,0.22),(g*0.076,0.006,0.108),toe=(g*0.22,-1,0))
        s.body=empty('body'); s.hR,s.hL=kid.hand(M,'grip',None,1),kid.hand(M,'grip',None,-1); s.lan=kid.lantern(M,(0,0,0),1,lamp,flame=flame); s.sc=kid.scarf(M,(0,0,0.712),[]); s.hd=empty('hd')
        h=kid.hair(M,None,wind=(0.25,0.05,0)); 
        for o in(kid.head(M),h): o.parent=s.hd
        for o in(s.hR,s.hL,s.lan,s.sc,s.hd): o.parent=s.body
        for o in set(D.objects)-b:
            if o.parent is None: o.parent=s.root
        s.curls=[(o,o.matrix_basis.copy()) for o in h.children if o.name.startswith('c')]; s.curls=[(o,m) for o,m in s.curls if not o.name.startswith('curl')]
        s.lamp=[o for o in D.objects if o.type=='LIGHT' and o.parent==s.lan][0]; s.lp=lamp; s.fl=[(m,[n for n in m.node_tree.nodes if n.type=='EMISSION'][0]) for m in D.materials if m.name.startswith(('flame','core'))]; s.fs=[n.inputs[1].default_value for m,n in s.fl]
        s.flo=[o for o in D.objects if o.name.startswith(('flame','flamecore'))]; s.fz=[o.scale.copy() for o in s.flo]; s.dyn=[]; g=np.random.default_rng(5); s.tr=[g.uniform(-1,1,(22,4)) for _ in range(2)]; s.tph=[A(1.1,4.0),A(3.3,0.7)]; s.jr=np.random.default_rng(9).uniform(0,6.28,(len(s.curls),2)); s.n=0
    def pose(s,t,d=0,facedir='film'):
        M=s.M; p=perf(t,d)
        for o in s.dyn:
            me=o.data; D.objects.remove(o); D.meshes.remove(me)
        b=set(D.objects); s.root.location=(-0.03+p['shiver'],0,p['hop']); s.root.rotation_euler=(0,0,math.radians(-6)); w=1/math.sqrt(p['sq']); s.body.scale=(w,w,p['sq'])
        ph=p['phi']; g=p['gust']; sw=math.sin(ph*0.55); lean=0.010*math.sin(ph*0.4)
        kid.robe(M,[(0,0,0.735),(lean*0.3,0.002,0.66),(lean*0.5,0.004,0.50),(0.004+lean,0.0,0.33),(0.012+lean,-0.004,0.165)],[0.060,0.140,0.158,0.165,0.180,0.205,0.236],fold=0.085+0.010*sw,blow=(0.028*g+0.014*sw,0.006+0.010*math.sin(ph*0.7+1),0))
        # lantern arm
        q=p['lift']; lo=[A(-0.112,0.006,0.640),A(-0.196,0.000,0.505),A(-0.232,-0.092,0.462),A(-0.250,-0.158,0.490)]; hi=[A(-0.112,0.006,0.640),A(-0.215,-0.040,0.560),A(-0.262,-0.128,0.640),A(-0.272,-0.178,0.715)]; a=[u+(v-u)*q for u,v in zip(lo,hi)]; kid.sleeve(M,a,seed=1); wv=a[-1]; dz=nrm(A(-0.03,-0.48,0.16)*(1-q)+A(-0.03,-0.22,0.42)*q); s.hR.matrix_basis=frame(wv+dz*0.012,dz,(0.05,-1,-0.1)); gp=wv+dz*0.075+A(0,-0.030,0)
        s.lan.matrix_basis=Matrix.Translation(gp)@Euler((p['swx'],p['swy'],0)).to_matrix().to_4x4()@Matrix.Translation((0,0,-0.294*s.LS+0.006))@Matrix.Rotation(0.5,4,'Z')@Matrix.Scale(s.LS,4)
        # the other hand hangs, then grabs the scarf
        q=p['clutch']; lo=[A(0.112,0.004,0.640),A(0.205,0.018,0.520),A(0.226,-0.022,0.425),A(0.224,-0.062,0.345)]; hi=[A(0.112,0.004,0.640),A(0.205,0.012,0.520),A(0.150,-0.115,0.560),A(0.095,-0.172,0.612)]; bow=A(0.05,-0.07,0)*math.sin(math.pi*min(1,max(0,q))); a=[u+(v-u)*q for u,v in zip(lo,hi)]; a[2]=a[2]+bow; a[3]=a[3]+bow; kid.sleeve(M,a,seed=4); wv=a[-1]; dz=nrm(A(-0.03,-0.30,-1.0)*(1-q)+A(-0.55,-0.28,0.5)*q+A(0.1,-0.55,0)*math.sin(math.pi*min(1,max(0,q)))); s.hL.matrix_basis=frame(wv+dz*0.012,dz,A(-1,-0.1,0)*(1-q)+A(-0.2,0.6,0.1)*q+A(-0.5,0,0)*math.sin(math.pi*min(1,max(0,q))))
        kid.buttons(M,[(0.0,-0.1255,0.560),(0.0,-0.1300,0.505)])
        for k,(pts,wid) in enumerate((([(0.10,0.085,0.00),(0.22,0.14,0.045),(0.36,0.12,-0.01),(0.52,0.17,0.075),(0.70,0.13,0.055)],(0.045,0.085,0.105,0.115,0.105)),([(0.085,0.10,-0.02),(0.18,0.20,-0.055),(0.30,0.24,-0.12),(0.43,0.22,-0.10)],(0.04,0.075,0.09,0.085)))):
            n=len(pts); pp=[]
            for i,c in enumerate(pts): u=i/(n-1); c=A(*c)+A(0,0,0.712); pp.append(c+A(0.03*(g-1)*u,0.050*u*math.cos(ph*0.8-2.2*u+k),0.075*u*g*math.sin(ph-2.7*u+k*1.4)+0.09*(g-1)*u))
            tail(M,pp,wid,s.tph[k],ph*0.9,s.tr[k])
        s.dyn=[o for o in set(D.objects)-b]
        for o in s.dyn: o.parent=s.body
        # head, curls, face
        s.hd.location=(0,-0.012,0.965); s.hd.rotation_euler=(p['pitch'],p['roll'],math.radians(p['yaw'])); v=(perf(t+0.03)['yaw']-perf(t-0.03)['yaw'])/0.06*0.00055
        for (o,m),r in zip(s.curls,s.jr): ang=0.045*g*math.sin(ph*0.9+r[0])-v; o.matrix_basis=m@Euler((ang*math.sin(r[1]),ang*math.cos(r[1]),0)).to_matrix().to_4x4()
        fp=f'{HERE}/film/face_{facedir}_{d%3}.png'; face.png(dict(gx=p['gx'],gy=p['gy'],mouth=p['mouth'],brows=(p['browi'],-p['browi']),browy=p['browy'],eh=p['eh'],ew=p['ew'],lid=p['lid']),fp,1400); im=D.images.load(fp); old=M['faceimg'].image; M['faceimg'].image=im
        if old and old.users==0: D.images.remove(old)
        f=p['fl']; s.lamp.data.energy=s.lp*f
        for (m,nd),e in zip(s.fl,s.fs): nd.inputs[1].default_value=e*max(0,f)**1.3
        for o,z in zip(s.flo,s.fz): o.scale=(z[0]*(0.75+0.25*min(1,f)),z[1]*(0.75+0.25*min(1,f)),z[2]*max(0.02,(0.35+0.65*f)*(1+0.10*math.sin(23*t))) if f>0.02 else 0.01)
        return p
if __name__=='__main__':
    import figures_scene as a_scene
    reset(); boy=Boy(); a_scene.lights(); camera((0.0,-3.45,0.50),(0,0,0.50),39,shifty=0.285); s=setup(405,720,4); s.render.film_transparent=False; s.cycles.denoising_prefilter='FAST'
    r=s.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x=0.10; r.border_max_x=0.98; r.border_min_y=0.02; r.border_max_y=0.52
    bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=1.5
    T=[float(x) for x in arg('T','0,0.3,0.5,0.7,1.1,1.25,1.33,1.45,1.6,1.75,2.0,2.2,2.6,3.2,3.5,3.9').split(',')]
    for i,t in enumerate(T): boy.pose(t,i); render(f'film/p_{i:02d}.png')
