"""أبو الصفير سينمائي: python3 safir.py far|near|fg|mon|look key=val"""
from lib import *
from beast import fur,hair_mat
from extra import ks
import skimage.measure as sm_
HC=Vector((0,10,6.6)); K=1.25; PV=HC+Vector((0,.12,-.62))      # مركز الراس، حجمه، مفصل الرگبة
CAM=dict(loc=(0.30,1.7,4.75),tg=(0.03,10,6.18),lens=78)
OUT='safir'; os.makedirs(OUT,exist_ok=True)
def pose(t):
    b=math.sin(2.2*t+.3)
    return dict(nod=ks(t,[(.35,25),(1.30,-3),(2.2,-1),(3.0,3)])+.6*b,roll=ks(t,[(.35,-5),(1.25,2),(1.5,2),(2.5,9)])+.5*math.sin(1.6*t),yaw=ks(t,[(.3,-13),(1.3,3),(3.0,-2)]),
        op=ks(t,[(.95,0),(1.18,1),(2.02,1),(2.10,0),(2.14,0),(2.26,1)]),br=.5+.5*b,lean=ks(t,[(1.5,0),(3.0,1)]))
def Rm(p): return Matrix.Rotation(math.radians(p['yaw']),3,'Z')@Matrix.Rotation(math.radians(p['roll']),3,'Y')@Matrix.Rotation(math.radians(p['nod']),3,'X')
# ---------- مواد
def dark(m,k=1.0,p=.55):
    """يسوّد الشگوگ (pointiness) حتى تبين التفاصيل"""
    n,l=nodes(m); b=P(m); s=b.inputs['Base Color'].links[0].from_socket; g=n.new('ShaderNodeNewGeometry'); r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=.44; r.inputs[2].default_value=.56; r.inputs[3].default_value=.16; r.inputs[4].default_value=1.5; l.new(g.outputs['Pointiness'],r.inputs[0]); x=n.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs['Factor'].default_value=p; l.new(s,x.inputs[6]); l.new(r.outputs[0],x.inputs[7]); l.new(x.outputs[2],b.inputs['Base Color']); return m
def mats():
    M={'skin':dark(texset('skin','bark_willow',(1.5,1.5,.85),'#d8d0b8','Object',1.5,.8,spec=.5,coat=.12,coatr=.35),p=.85),'boot':texset('boot','palm_bark',(1,1,1),'#e8d2ae','UV',1.6,.9),'trunk':texset('trunk','palm_tree_bark',(.6,.6,.6),'#a08468','Object',1.4,.95),
       'sack':texset('sack','hessian_230',(.9,.9,.9),'#8f8262','Object',2.2,1.0,sheen=.1),'rope':pbr('rope','#a58350',.85,bump=(60,.8,.01,4)),'bone':pbr('bone','#d8caa4',.45,coat=.2,bump=(14,.4,.01,7)),'claw':pbr('claw','#2a2019',.28,coat=.6,coatr=.15,bump=(12,.4,.012,6)),'mouth':pbr('mouth','#090403',.5),'leaf':pbr('leaf','#3e5f34',.42,coat=.35,coatr=.25),'reed':pbr('reed','#6a7440',.55,coat=.2)}
    return M
# ---------- الراس منحوت
def sculpt(M):
    h=.0062; X=np.arange(-.60,.60,h,dtype=np.float32); Y=np.arange(-.66,.56,h,dtype=np.float32); Z=np.arange(-.80,.66,h,dtype=np.float32); x,y,z=np.meshgrid(X,Y,Z,indexing='ij',sparse=True); ax=np.sqrt(x*x+1e-5)
    smin=lambda a,b,k:(lambda q:np.minimum(a,b)-q*q*k*.25)(np.maximum(k-np.abs(a-b),0)/k); ssub=lambda a,b,k:-smin(-a,b,k)
    ell=lambda X_,c,r:(lambda q:(q-1)*min(r))(np.sqrt(((X_-c[0])/r[0])**2+((y-c[1])/r[1])**2+((z-c[2])/r[2])**2))
    def cap(X_,a,b,r0,r1=None):
        r1=r0 if r1 is None else r1; a=np.array(a);b=np.array(b);d=b-a; t=np.clip(((X_-a[0])*d[0]+(y-a[1])*d[1]+(z-a[2])*d[2])/d.dot(d),0,1); return np.sqrt((X_-a[0]-t*d[0])**2+(y-a[1]-t*d[1])**2+(z-a[2]-t*d[2])**2)-(r0+(r1-r0)*t)
    f=ell(x,(0,.06,.18),(.345,.42,.40)); f=smin(f,ell(x,(0,-.09,-.22),(.205,.25,.40)),.14); f=smin(f,ell(x,(0,-.20,-.60),(.085,.10,.11)),.12); f=smin(f,cap(x,(0,.12,-.45),(0,.18,-.85),.16),.12)
    f=smin(f,cap(ax,(.29,-.17,.17),(.065,-.355,.095),.050,.062),.055); f=smin(f,cap(ax,(.275,-.13,-.09),(.150,-.285,-.135),.048,.040),.06)      # حواجب ووجنات
    f=smin(f,cap(x,(0,-.33,.09),(0,-.445,-.10),.030,.040),.045); f=smin(f,cap(x,(0,-.445,-.10),(0,-.435,-.165),.040,.030),.03); f=smin(f,cap(ax,(.038,-.385,-.15),(.045,-.36,-.135),.026),.03)   # خشم معگوف
    f=ssub(f,ell(ax,(.142,-.385,.012),(.098,.125,.078)),.05); f=ssub(f,ell(ax,(.215,-.27,-.31),(.075,.12,.15)),.09)
    f=smin(f,cap(x,(0,-.18,-.35),(0,-.315,-.365),.105,.066),.07); ly,lz=-.372,-.368; q=np.sqrt(x*x*.92+(z-lz)**2); f=smin(f,np.sqrt((q-.052)**2+(y-ly+.012)**2)-.033,.028); f=ssub(f,np.maximum(q-.025,y+.26),.012)
    f=ssub(f,cap(ax,(.050,-.40,-.17),(.135,-.32,-.42),.012,.010),.03); f=ssub(f,cap(ax,(.040,-.425,-.168),(.030,-.40,-.150),.011),.012)
    for a,b_ in(((.05,-.37,.30),(.25,-.27,.27)),((.03,-.375,.24),(.26,-.255,.215)),((.02,-.38,.185),(.16,-.33,.165))): f=ssub(f,cap(ax,a,b_,.009),.025)
    for a,b_ in(((.07,-.355,-.045),(.21,-.30,-.040)),((.08,-.34,-.075),(.21,-.275,-.085))): f=ssub(f,cap(ax,a,b_,.006),.02)       # تجاعيد جوه العين
    V,F,_,_=sm_.marching_cubes(f,0,spacing=(h,h,h)); V+=np.array([X[0],Y[0],Z[0]]); 
    from scipy.ndimage import gaussian_filter as gf,map_coordinates as mc
    r=np.random.default_rng(4); fld=lambda s,sg:(lambda a:(a-a.mean())/a.std())(gf(r.normal(size=(96,96,96)).astype(np.float32),sg,mode='wrap')); smp=lambda a,p:mc(a,(np.mod(p,1)*96).T,order=1,mode='wrap')
    N=np.zeros_like(V); T=V[F]; n_=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); [np.add.at(N,F[:,i],n_) for i in range(3)]; N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    if (N*(V-V.mean(0))).sum(1).mean()<0: N=-N; F=F[:,::-1]
    A=fld(0,(1.6,1.6,5.0)); B=fld(1,(1.2,1.2,2.2)); W=V+.03*np.stack([smp(B,V*1.2),smp(B,V*1.2+.4),0*V[:,0]],-1); g1=np.abs(smp(A,W*np.array([1.1,1.1,.55]))); g2=np.abs(smp(A,W*np.array([2.7,2.7,1.2])+.3)); fine=smp(B,V*5.5)
    qd=np.sqrt(V[:,0]**2+(V[:,2]-lz)**2); th=np.arctan2(V[:,2]-lz,V[:,0]); front=(V[:,1]<-.2); lip=np.exp(-((qd-.068)/.044)**2)*front; calm=1-.75*np.exp(-((np.hypot(np.abs(V[:,0])-.142,V[:,2]-.012))/.09)**2)*front
    d=(-.020*np.exp(-(g1/.22)**2)-.010*np.exp(-(g2/.25)**2)+.0022*fine)*calm*(1-.6*lip); d+=lip*.0060*np.cos(th*17+2*np.sin(th*3)); V=V+N*d[:,None]
    o=mesh('head',V*K,F,M['skin']); return o
def eye_tex(p):
    n=512; yy,xx=np.mgrid[0:n,0:n]/n*2-1; r=np.hypot(xx,yy); a=np.arctan2(yy,xx); s=np.interp(r,[0,.13,.17,.40,.52,.60,1],[0,0,1,.8,.30,.05,.03]); v=1+.35*np.sin(a*46+3*np.sin(a*7))*np.interp(r,[.15,.3,.5],[.2,1,.6]); im=np.stack([s*v*1.0,s*v*np.interp(r,[0,.2,.5],[.72,.62,.30]),s*v*np.interp(r,[0,.2,.5],[.26,.14,.03])],-1)+(np.interp(r,[.55,.62,1],[0,1,1]))[...,None]*np.array([.16,.10,.05]); import cv2; cv2.imwrite(p,(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8))
def eyes(M):
    eye_tex(f'{HERE}/tex/safir_eye.png'); m=D.materials.new('eye'); m.use_nodes=True; nn,l=nodes(m); nn.clear(); u=nn.new('ShaderNodeUVMap'); u.uv_map='uv'; t=nn.new('ShaderNodeTexImage'); t.image=img(f'{HERE}/tex/safir_eye.png'); e=nn.new('ShaderNodeEmission'); e.inputs[1].default_value=7; g=nn.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.05; g.inputs[0].default_value=(.2,.2,.2,1); a=nn.new('ShaderNodeAddShader'); o=nn.new('ShaderNodeOutputMaterial'); l.new(u.outputs[0],t.inputs[0]); l.new(t.outputs[0],e.inputs[0]); l.new(e.outputs[0],a.inputs[0]); l.new(g.outputs[0],a.inputs[1]); l.new(a.outputs[0],o.inputs[0])
    E=[];L=[];G=[]; r=.074*K
    for s in(-1,1):
        c=np.array((s*.140,-.312,.008))*K; nu,nv=48,32; uu,vv=np.meshgrid(np.linspace(-np.pi,np.pi,nu),np.linspace(-np.pi/2,np.pi/2,nv),indexing='ij'); p=np.stack([np.sin(uu)*np.cos(vv),-np.cos(uu)*np.cos(vv),np.sin(vv)],-1); uv=np.stack([.5+.5*p[...,0]+np.where(p[...,1]>0,2,0),.5+.5*p[...,2]],-1); uv=np.where((p[...,1]>0)[...,None],.02,uv)
        o=mesh('eye',(p*r).reshape(-1,3),grid_faces(nu,nv),m,uv=uv.reshape(-1,2),loc=c); o.visible_shadow=False; o['w']=0; E.append(o)
        for up in(1,-1): q,w=np.meshgrid(np.linspace(0,2*np.pi,40),np.linspace(0,np.pi/2,14),indexing='ij'); k=surf('lid',np.stack([np.cos(q)*np.cos(w),np.sin(q)*np.cos(w),up*np.sin(w)],-1)*r*1.08,M['skin']); solid(k,.014,1); k.location=c; L.append((k,up,s))
        G.append(light('POINT',tuple(c+np.array((0,-.15*K,-.01))),3.2,'#ffb040',.05))
    return E,L,G
# ---------- قبعة خوص
def hat_maps(p):
    import cv2; W,H=4096,1024; u=np.arange(W)/W; v=np.arange(H)/H; U,V=np.meshgrid(u,v); nr=30; r=np.random.default_rng(2); R=V*nr+U; j=np.floor(R); a=R-j; wob=.06*np.sin(U*2*np.pi*7+j); cnt=170; s=np.where(j%2>0,1,-1); q=U*cnt*2*np.pi/6.28+s*(np.abs(a-.5))*1.5+j*.37; b=np.abs((q%1)-.5)*2; ht=(1-np.abs(a-.5+wob)**3*7).clip(0,1)*(.45+.55*np.sqrt((1-b**4).clip(0,1))); id_=(np.floor(q).astype(int)*7919+j.astype(int)*104729)%997; tone=np.random.default_rng(3).uniform(.55,1.15,997)[id_]
    n=cv2.resize(r.random((32,128)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); col=np.stack([.60*np.ones_like(U),.44*np.ones_like(U),.21*np.ones_like(U)],-1)*(tone*(.55+.75*n)*(.35+.65*ht))[...,None]; cv2.imwrite(p+'_c.jpg',(np.clip(col,0,1)**(1/2.2)*255)[...,::-1].astype(np.uint8),[1,94]); cv2.imwrite(p+'_h.png',(ht*255).astype(np.uint8))
def hat(M):
    hp=f'{HERE}/tex/safir_hat'; hat_maps(hp); m=pbr('hat','#a07c40',.62,spec=.35); n,l=nodes(m); uv=n.new('ShaderNodeUVMap'); uv.uv_map='uv'; t=imgtex(m,hp+'_c.jpg',uv.outputs[0]); l.new(t.outputs[0],P(m).inputs['Base Color']); q=imgtex(m,hp+'_h.png',uv.outputs[0],True); b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1; b.inputs['Distance'].default_value=.022; l.new(q.outputs[0],b.inputs['Height']); l.new(b.outputs[0],P(m).inputs['Normal']); M['hat']=m
    nu,nv=360,120; a=np.linspace(0,2*np.pi,nu); v=np.linspace(0,1,nv); A,V=np.meshgrid(a,v,indexing='ij'); prof_r=np.interp(V,[0,.10,.24,.34,.40,1],[0,.17,.30,.375,.42,1.16]); prof_z=np.interp(V,[0,.10,.24,.34,.40,.7,1],[.72,.70,.55,.36,.31,.27,.13]); from scipy.ndimage import gaussian_filter1d as g1; prof_r=g1(prof_r,2.2,axis=1,mode='nearest'); prof_z=g1(prof_z,2.2,axis=1,mode='nearest')
    w=np.clip((V-.4)/.6,0,1); ed=.035*np.sin(A*5+1)+.022*np.sin(A*13+2)+.014*np.sin(A*31); r=prof_r+w**3*ed; z=prof_z+w**1.5*(.055*np.sin(A*2+.6)+.04*np.sin(A*3+2)+.018*np.sin(A*7))+.012*np.sin(A*4)*np.sin(V*9)
    o=surf('hat',np.stack([np.sin(A)*r,-np.cos(A)*r+.03,z],-1)*K,m,uvs=(1,1)); solid(o,.016)
    R=np.random.default_rng(8); N=1500; th=R.uniform(0,2*np.pi,N); k=6; s=np.linspace(0,1,k); i=((th/(2*np.pi))*(nu-1)).astype(int); e=np.stack([np.sin(th)*r[i,-1],-np.cos(th)*r[i,-1]+.03,z[i,-1]],-1); dr=np.stack([np.sin(th+R.normal(0,.35,N)),-np.cos(th+R.normal(0,.35,N)),R.normal(-.15,.30,N)],-1); ln=R.gamma(2.0,.045,N).clip(.03,.42); Pp=e[:,None]-dr[:,None]*.05+dr[:,None]*(ln[:,None]*s)[...,None]; Pp[...,2]-=(ln[:,None]**1.2*s**2)*.9
    st=pbr('straw','#b8924c',.55,coat=.1); return o,curves('straw',Pp*K,.0062*K,st,.45)
def curves(name,Pp,w,mat,tip=.85):
    n,k=Pp.shape[:2]; h=D.hair_curves.new(name); h.add_curves([k]*n); h.attributes['position'].data.foreach_set('vector',Pp.reshape(-1).astype(np.float32)); ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); ra.data.foreach_set('value',np.tile(w*(1-tip*np.linspace(0,1,k)**1.6),n).astype(np.float32)); h.materials.append(mat); return link(D.objects.new(name,h))
# ---------- كرب النخل (الجسم)
def boots_proto(M):
    out=[]
    for s in range(7):
        r=np.random.default_rng(s); nu,nv=9,15; u=np.linspace(-1,1,nu); v=np.linspace(0,1,nv); Q=np.zeros((nu,nv,3)); cut=.10*r.normal(size=nu)
        for j,q in enumerate(v): wd=np.interp(q,[0,.25,.7,1],[.62,.55,.36,.30]); y=.16*np.sin(q*1.9)+.05*q*q; Q[:,j,0]=u*wd*.5; Q[:,j,1]=-y-.12*(1-u*u)*(1-.35*q)+.012*r.normal(size=nu)*(q>.1); Q[:,j,2]=q*(1+cut*(q**6))
        o=surf('bt',Q,M['boot'],uvs=(.35,.9)); solid(o,.055,-1); m=o.modifiers.new('sub','SUBSURF'); m.levels=m.render_levels=2; tx=D.textures.new('bn%d'%s,'CLOUDS'); tx.noise_scale=.09; dm=o.modifiers.new('d','DISPLACE'); dm.texture=tx; dm.strength=.035; dm.texture_coords='LOCAL'; o=apply_mods(o); out.append(o.data); D.objects.remove(o)
    return out
def clad(B,P_,R_,step,size,seed,par,front=False):
    """يلبس أنبوب بكرب متراكب. P_ محور من فوگ لجوه"""
    r=np.random.default_rng(seed); P_=np.array(P_,float); R_=np.array(R_,float); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]; n=int(L[-1]/step); O=[]
    for i in range(n+1):
        q=min(i*step,L[-1]-1e-4); c=np.array([np.interp(q,L,P_[:,k]) for k in range(3)]); c2=np.array([np.interp(max(q-.03,0),L,P_[:,k]) for k in range(3)]); c3=np.array([np.interp(q+.03,L,P_[:,k]) for k in range(3)]); up=Vector(c2-c3).normalized(); rx=np.interp(q,L,R_[:,0]); ry=np.interp(q,L,R_[:,1]); m=max(5,int(2*np.pi*max(rx,ry)/(size*.50)))
        for j in range(m):
            a=2*np.pi*(j+.5*(i%2))/m+r.normal(0,.05); X=Vector((1,0,0)); Y=up.cross(X).normalized(); X=Y.cross(up).normalized(); d=(X*math.cos(a)*ry+Y*math.sin(a)*rx); d=(X*math.cos(a)/rx+Y*math.sin(a)/ry).normalized(); pos=Vector(c)+X*math.cos(a)*rx+Y*math.sin(a)*ry
            if front and pos.y>P_[:,1].max()+.25: continue
            z=(up+d*r.uniform(.22,.62)).normalized(); y=-(d-z*d.dot(z)).normalized(); x=y.cross(z); s=size*r.uniform(.85,1.2); M4=Matrix((x*s,y*s,z*s)).transposed().to_4x4(); M4.translation=pos-z*s*.45; o=inst(B[r.integers(len(B))],M4,None,'boot'); O.append(o)
    return O
class Safir:
    def __init__(s,n=1.0):
        M=s.M=mats(); r=np.random.default_rng(1); s.root=empty('head',PV); s.body=empty('body',(0,10.3,2.0)); C.view_layer.update(); hk=[]
        h=sculpt(M); E,Ls,G=eyes(M); ho,st=hat(M); hk=[h,ho,st]+E+[l[0] for l in Ls]+G; ho.location.z+=.02
        for o in hk: o.location=Vector(o.location)+HC
        for o in(ho,st): o.rotation_euler=(math.radians(-7),0,0)
        C.view_layer.update(); s.E,s.L,s.G=E,Ls,G
        for o in hk: o.parent=s.root; o.matrix_parent_inverse=s.root.matrix_world.inverted()
        x,y,z=HC; B=boots_proto(M); bk=[]
        nk=[(x,y+.22,z-.62),(x,y+.32,z-1.0),(x,y+.42,z-1.45)]; T=[(x,y+.42,z-1.35),(x,y+.42,z-1.9),(x,y+.38,z-2.7),(x,y+.40,z-3.9)]; TR=[(.30,.26),(.80,.44),(.74,.50),(.52,.40)]
        bk+=clad(B,nk,[(.17,.17),(.19,.19),(.30,.28)],.13,.30,1,None); bk+=clad(B,T,TR,.20,.46,2,None,True); bk.append(tube('core',T,[.28,.42,.44,.38],M['mouth'],20)); bk.append(tube('nk',nk,[.17,.18,.25],M['skin'],20))
        aL=catmull([(x-.62,y+.40,z-1.52),(x-1.06,y+.38,z-1.70),(x-1.24,y+.28,z-2.6),(x-1.20,y+.0,z-4.2)],10); aR=catmull([(x+.62,y+.40,z-1.52),(x+1.08,y+.36,z-1.72),(x+1.30,y+.06,z-2.55),(x+1.02,y-.46,z-3.02),(x+.52,y-.60,z-2.72)],10)
        for q,sd in((aL,3),(aR,4)): L=np.linspace(0,1,len(q)); R_=np.interp(L,[0,.18,.5,1],[.24,.27,.18,.115]); bk+=clad(B,q,np.stack([R_,R_],-1),.15,.32,sd,None); bk.append(tube('arm',q,R_*.9,M['mouth'],14))
        # إيد لازمة حبل الچيس
        w=np.array([x+.50,y-.62,z-2.70]); bk.append(sphere('plm',1,M['skin'],w+[-.02,-.02,.06],32,(.17,.12,.20)))
        for i,(dx,dz,ln) in enumerate(((-.02,.27,1.0),(-.03,.13,1.1),(-.03,-.01,1.06),(-.02,-.15,.92))):
            a=w+[-.04,-.05,dz*.8]; q=catmull([a,a+[-.20*ln,-.17,.05+dz*.10],a+[-.44*ln,-.13,.02+dz*.12],a+[-.55*ln,.02,-.03+dz*.12]],12); u=np.linspace(0,1,len(q)); rr=.058*(1-.35*u)*(1+.28*np.exp(-((u-.34)/.06)**2)+.25*np.exp(-((u-.70)/.05)**2)); f=tube('fing',q,rr,M['skin'],18); m=f.modifiers.new('s','SUBSURF'); m.render_levels=m.levels=1; bk.append(f); e=q[-1]; g=catmull([q[-2],e+[-.05,.06,-.06],e+[-.02,.13,-.24]],10); bk.append(tube('claw',g,np.interp(np.linspace(0,1,len(g)),[0,.3,1],[.040,.034,.004]),M['claw'],14))
        q=catmull([w+[-.02,-.10,.12],w+[-.14,-.26,.26],w+[-.26,-.25,.40]],12); u=np.linspace(0,1,len(q)); bk.append(tube('fing',q,.062*(1-.3*u)*(1+.25*np.exp(-((u-.5)/.07)**2)),M['skin'],18)); e=q[-1]; g=catmull([q[-2],e+[-.07,.03,.06],e+[-.17,.10,.06]],8); bk.append(tube('claw',g,np.linspace(.042,.004,len(g)),M['claw'],14))
        # حبل مبروم + چيس وعظام
        c=catmull([(x+.62,y+.75,z-1.10),(x+.60,y+.20,z-1.12),(x+.50,y-.16,z-1.42),(x+.32,y-.42,z-2.1),(x+.10,y-.56,z-2.72),(x-.12,y-.52,z-3.4),(x-.3,y-.4,z-4.1)],40); T_,N_,B_=frames(c); u=np.arange(len(c))
        for i in range(3): an=u*.42+i*2.094; bk.append(tube('rope',c+(N_*np.cos(an)[:,None]+B_*np.sin(an)[:,None])*.034,.036,M['rope'],10))
        sp=sphere('sack',1,M['sack'],(x+1.02,y+1.25,z-1.75),96,(1.05,.85,1.25)); tx=D.textures.new('sk','CLOUDS'); tx.noise_scale=.55; d=sp.modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=.35; d.texture_coords='LOCAL'; tx=D.textures.new('sk2','CLOUDS'); tx.noise_scale=.16; d=sp.modifiers.new('d2','DISPLACE'); d.texture=tx; d.strength=.10; d.texture_coords='LOCAL'; bk.append(sp)
        for a,b_,rr in(((1.05,1.0,-.95),(1.42,.62,.05),.058),((.85,1.1,-.9),(.98,.80,-.02),.050),((1.25,1.1,-1.0),(1.86,.85,-.35),.052),((1.1,1.2,-1.0),(1.20,1.0,-.12),.045)):
            a=np.array(a)+HC;b_=np.array(b_)+HC; q=np.linspace(a,b_,14)+np.sin(np.linspace(0,np.pi,14))[:,None]*.03; bk.append(tube('bone',q,rr*np.interp(np.linspace(0,1,14),[0,.15,.8,1],[1.4,.8,.8,1.35]),M['bone'],16)); dd=(b_-a)/np.linalg.norm(b_-a); sd=np.cross(dd,[0,1,0]); [bk.append(sphere('kn',rr*1.35,M['bone'],b_+sd*k*rr*.85,20)) for k in(-1,1)]
        lf=hair_mat('lif','#8f7448',.5); bk+=[fur('lif',(x,y+.42,z-1.95),(.86,.52,.75),int(1500*n),.26,lf,lambda q:q[:,1]<.35,.5,5,.7,width=.0050,flow=(0,-.1,-.6)),fur('lif',(x,y+.42,z-3.0),(.78,.55,.95),int(1300*n),.28,lf,lambda q:q[:,1]<.3,.5,6,.7,width=.0050,flow=(0,-.1,-.6)),fur('lif',(x,y+.30,z-1.05),(.24,.24,.36),int(900*n),.22,lf,None,.5,7,.7,width=.0042,flow=(0,-.1,-.5))]
        for sg in(-1,1): bk.append(fur('lif',(x+sg*.98,y+.38,z-1.68),(.36,.34,.32),int(700*n),.26,lf,None,.6,8+sg,.7,width=.005,flow=(sg*.2,-.1,-.5)))
        for o in bk: o.parent=s.body; o.matrix_parent_inverse=s.body.matrix_world.inverted()
        # شعر طويل مبلول ولحية ليف
        s.H=[]; k=14; u=np.linspace(0,1,k); hm=hair_mat('hair','#17120f',.38); 
        def strands(N,th,rx,ry,z0,ln,clump,g,mat,w,out):
            ng=max(6,N//g); gi=r.integers(0,ng,N); gth=th(ng); a=gth[gi]+r.normal(0,.05,N); gl=ln(ng)[gi]*r.uniform(.82,1.08,N); root=np.stack([np.sin(a)*rx,-np.cos(a)*ry+.04,np.full(N,z0)+r.normal(0,.015,N)],-1)*K+np.array(HC); ph=r.uniform(0,6.28,ng)[gi]; sw=r.normal(0,.05,(ng,2))[gi]; p=np.repeat(root[:,None],k,1); dn=np.stack([np.sin(a),-np.cos(a)],-1); sp_=np.sin(np.clip(u*2.2,0,np.pi/2))
            p[...,2]-=(gl[:,None]*u); p[...,:2]+=dn[:,None]*(out*sp_)[None,:,None]*K+sw[:,None]*u[None,:,None]*2; jit=r.normal(0,.030,(N,2))*clump; p[...,:2]+=jit[:,None]*(np.interp(u,[0,.4,1],[1,.8,.30]))[None,:,None]; p[...,0]+=.045*np.sin(u*8+ph[:,None])*u; p[...,1]+=.022*np.cos(u*8+ph[:,None])*u
            o=curves('hair',p,w,mat,.7); s.H.append((o,p.astype(np.float32),root,ph))
        strands(int(2600*n),lambda m:(lambda q:np.where(q>0,.95,-.95)+q*.85)(r.uniform(-1,1,m)*2.5),.350,.40,.20,lambda m:r.uniform(1.1,2.5,m),1.9,13,hm,.0060,.15)
        strands(int(420*n),lambda m:r.uniform(-.75,.75,m),.08,.235,-.62,lambda m:r.uniform(.25,.62,m),.8,14,lf,.0036,.02)
    def set(s,t):
        p=pose(t); s.root.rotation_mode='XYZ'; s.root.rotation_euler=Rm(p).to_euler(); off=lambda q:np.array((-.010*q['roll'],-.30*q['lean'],.035*q['br']-.06*q['lean'])); s.root.location=PV+Vector(off(p)); s.body.scale=(1+.010*p['br'],1+.016*p['br'],1+.010*p['br'])
        for g in s.G: g.data.energy=max(.01,3.2*p['op'])
        for o,up,sg in s.L: an=math.radians((23 if up>0 else 27)*p['op']-10*(1-p['op'])); o.rotation_euler=Euler((-up*an,sg*math.radians(17 if up>0 else 3),0),'XYZ')
        for o,P0,root,ph in s.H:
            k=P0.shape[1]; u=np.linspace(0,1,k); Q=P0.copy(); pv=np.array(PV)
            for j in range(k): q=pose(t-.30*u[j]); r_=(root-pv)@np.array(Rm(q)).T+pv+off(q); Q[:,j]+=((r_-root)*(1-.35*u[j])).astype(np.float32); Q[:,j,0]+=.055*u[j]**1.5*np.sin(2.4*t+ph*.35-2.2*u[j]); Q[:,j,1]+=.03*u[j]**1.5*np.cos(2.0*t+ph-2*u[j])
            o.data.attributes['position'].data.foreach_set('vector',Q.reshape(-1)); o.data.update_tag()
def lights():
    world('moonlit_golf',.55,tint='#6a92e0'); x,y,z=HC
    light('AREA',(x-3.6,y+3.2,z+1.6),620,'#a8ccff',1.6,(x-.3,y,z-.4)); light('AREA',(x+3.4,y+3.6,z+2.4),760,'#b4d2ff',1.6,(x+.3,y,z-.4)); light('AREA',(x-2.9,y-4.2,z-1.2),330,'#a4c0ee',2.0,(x,y,z-.2)); light('AREA',(x+1.9,y-3.6,z-3.2),48,'#ffc490',.9,(x,y,z-.2)); light('AREA',(x+.4,y-5.5,z-2.2),120,'#cfdcf4',1.6,(x,y-.2,z))
def cam():
    c=camera(CAM['loc'],CAM['tg'],CAM['lens']); return c
# ---------- نخل
def frond(V,F,c,az,el,L,r,droop=.55,w=1.0):
    u=np.linspace(0,1,26); d=np.array([math.cos(az),math.sin(az)]); hx=L*u*math.cos(el)*(1-.12*u); hz=L*u*math.sin(el)-droop*L*u**2; A=np.stack([c[0]+d[0]*hx,c[1]+d[1]*hx,c[2]+hz],-1); T_=np.gradient(A,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True); S_=np.array([-d[1],d[0],0.]); U_=np.cross(S_,T_)
    k=len(V); rw=.030*(1-.85*u)*w
    for i in range(26): V+=[tuple(A[i]-S_*rw[i]),tuple(A[i]+U_[i]*rw[i]),tuple(A[i]+S_*rw[i])]
    for i in range(25): F+=[(k+3*i,k+3*i+1,k+3*i+4,k+3*i+3),(k+3*i+1,k+3*i+2,k+3*i+5,k+3*i+4)]
    for q in np.linspace(.10,.99,58):
        p=np.array([np.interp(q,u,A[:,j]) for j in range(3)]); tt=np.array([np.interp(q,u,T_[:,j]) for j in range(3)]); up=np.array([np.interp(q,u,U_[:,j]) for j in range(3)]); ln=L*.24*math.sin(math.pi*min(1,q*.86+.12))**.7*r.uniform(.8,1.15)
        for s in(-1,1):
            dr=S_*s*.78+tt*.62+up*r.uniform(.10,.42); dr/=np.linalg.norm(dr); b=p+dr*ln*.5+np.array([0,0,-.02*ln]); e=p+dr*ln+np.array([0,0,-r.uniform(.12,.40)*ln]); wd=tt*.016*w*L/2.4; k=len(V); V+=[tuple(p-wd*.6),tuple(p+wd*.6),tuple(b+wd),tuple(b-wd),tuple(e)]; F+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
def palm(M,B,x,y,h,s,seed,det=True):
    r=np.random.default_rng(seed); lx=r.normal(0,.25); A=[(x+lx*q*q*1.5,y,h*q-1.0*(1-q)) for q in np.linspace(1,0,9)]; 
    if det: clad(B,A,[(.20*s,.20*s)]*9,.20*s,.38*s,seed,None)
    tube('tr',A,.19*s,M['trunk'],14); V=[];F=[]; c=np.array(A[0])+[0,0,.1]
    for i in range(30): a=i*2.4+r.normal(0,.12); lo=i>22; frond(V,F,c,a,(r.uniform(-.95,-.45) if lo else 1.15-i*.062+r.normal(0,.06)),r.uniform(2.0,2.9)*s*(.85 if lo else 1),r,.42 if lo else .50)
    mesh('fr',V,F,M['leaf'],smooth=False)
def reeds(M,n,x0,x1,y0,y1,h,seed):
    r=np.random.default_rng(seed); V=[];F=[]
    for _ in range(n):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1); H=r.uniform(*h); a=r.uniform(0,6.28); b=r.uniform(.05,.5)*H*.5; w=r.uniform(.012,.028); d=np.array([math.cos(a),math.sin(a)]); k=len(V); u=np.linspace(0,1,7)
        for q in u: c=np.array([x,y])+d*b*q**2.2; s=np.array([-d[1],d[0]])*w*(1-q)**.6; V+=[(*(c-s),H*q),(*(c+s),H*q)]
        F+=[(k+2*i,k+2*i+1,k+2*i+3,k+2*i+2) for i in range(6)]
    mesh('reed',V,F,M['reed'])
def plate(m):
    M=mats(); B=boots_proto(M) if m!='far' else None
    if m=='far':
        r=np.random.default_rng(12)
        for i in range(13): x=(-1)**i*r.uniform(.6,8.0); palm(M,None,x,r.uniform(24,40),r.uniform(5.5,9.0),r.uniform(1.0,1.3),30+i,False)
        reeds(M,2500,-9,9,19,24,(2.5,4.6),1)
    if m=='near':
        for i,(x,y,h,s) in enumerate(((-2.75,13.5,7.7,1.0),(3.1,14.5,8.5,1.05),(-3.9,17,9.4,1.15),(2.3,18,6.6,.95),(-1.6,19.5,6.1,.9),(4.6,18.5,9.8,1.2))): palm(M,B,x,y,h,s,50+i)
        reeds(M,900,-3.6,-1.0,11.6,14,(2.6,4.4),2); reeds(M,900,1.2,3.8,11.6,14,(2.6,4.5),3)
    if m=='fg':
        r=np.random.default_rng(3); V=[];F=[]
        for c,az,el,L in(((-.80,4.3,6.02),.1,-.75,.75),((1.42,4.6,6.42),3.3,-.45,.95),((1.35,4.4,4.25),2.85,.45,.75),((-.75,4.2,4.15),.35,.55,.7)): frond(V,F,np.array(c),az,el,L,r,.38,.9)
        mesh('fr',V,F,M['leaf'],smooth=False)
    world('moonlit_golf',.8,tint='#5a8ae0'); light('SUN',(0,10,8),3.4,'#a9cdff',.05,rot=(math.radians(-62),0,math.radians(-8))); light('SUN',(0,10,8),.7,'#6f9be0',.3,rot=(math.radians(40),0,math.radians(30)))
if __name__=='__main__':
    m=sys.argv[1]; reset(); t0=time.time(); W=arg('W',1080); H=W*16//9; sp=arg('spp',12); sys.path.insert(0,HERE+'/../tools'); import fast_render as fr
    if m in('far','near','fg'): plate(m); cam(); s=setup(W,H,sp,bounces=3); fr.fast(s,sp,3,gi=True); render_exr(f'{OUT}/{m}.exr')
    if m=='mon':
        b=Safir(arg('n',1.0)); print('built',round(time.time()-t0,1),flush=True); lights(); cam(); s=setup(W,H,sp,bounces=2); fr.fast(s,sp,2); F=arg('F','all'); f=lambda i:b.set(i/24)
        fr.render_seq(s,f'{OUT}/{arg("o","b")}',fr.frames(72) if F=='all' else [int(q) for q in str(F).split(',')],f)
    print('TOTAL',m,round(time.time()-t0,1),flush=True)
