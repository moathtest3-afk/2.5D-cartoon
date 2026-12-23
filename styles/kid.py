"""The hero: curly hair, striped dishdasha, red shmagh, lantern. 3D figure, drawn 2D face."""
from lib import *
S=lambda a,b,t: np.clip((t-a)/(b-a),0,1)**2*(3-2*np.clip((t-a)/(b-a),0,1))

def mats(face='uneasy',gloss=1.0):
    M={}
    sk=pbr('skin','#d2916a',0.42,sss=0.35,sssc=0.035,sssr=(1,0.35,0.2),coat=0.22*gloss,coatr=0.22); M['skin']=sk
    f=pbr('face','#d2916a',0.42,sss=0.35,sssc=0.035,sssr=(1,0.35,0.2),coat=0.35*gloss,coatr=0.16); n,l=nodes(f)
    uv=n.new('ShaderNodeUVMap'); uv.uv_map='uv'; t=imgtex(f,f'{HERE}/tex/face_{face}.png',uv.outputs[0],ext='CLIP'); t.interpolation='Cubic'
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=srgb('#d2916a'); l.new(t.outputs['Alpha'],mx.inputs['Factor']); l.new(t.outputs['Color'],mx.inputs[7]); l.new(mx.outputs[2],P(f).inputs['Base Color'])
    inv=n.new('ShaderNodeMath'); inv.operation='MULTIPLY_ADD'; inv.inputs[1].default_value=-0.35; inv.inputs[2].default_value=0.35; l.new(t.outputs['Alpha'],inv.inputs[0]); l.new(inv.outputs[0],P(f).inputs['Subsurface Weight']); M['face']=f; M['faceimg']=t
    M['hair']=pbr('hair','#241612',0.33,coat=0.7*gloss,coatr=0.22,spec=0.6)
    r=pbr('robe','#efe6d2',0.62,coat=0.18*gloss,coatr=0.35,sheen=0.25); n,l=nodes(r); uv=n.new('ShaderNodeUVMap'); uv.uv_map='uv'; sx=n.new('ShaderNodeSeparateXYZ'); l.new(uv.outputs[0],sx.inputs[0])
    w=n.new('ShaderNodeMath'); w.operation='MULTIPLY'; w.inputs[1].default_value=1.0; l.new(sx.outputs[0],w.inputs[0]); fr=n.new('ShaderNodeMath'); fr.operation='FRACT'; l.new(w.outputs[0],fr.inputs[0]); rp=n.new('ShaderNodeValToRGB'); e=rp.color_ramp; e.interpolation='CONSTANT'
    cols=[(0,'#efe6d2'),(0.30,'#2f5d86'),(0.52,'#efe6d2'),(0.66,'#86a8bd'),(0.74,'#efe6d2')]; e.elements[0].position=0; e.elements[0].color=srgb(cols[0][1]); e.elements[1].position=cols[1][0]; e.elements[1].color=srgb(cols[1][1])
    for p,c in cols[2:]: q=e.elements.new(p); q.color=srgb(c)
    l.new(fr.outputs[0],rp.inputs[0]); l.new(rp.outputs[0],P(r).inputs['Base Color']); noise_bump(r,260,0.12,0.004,3); M['robe']=r
    M['white']=pbr('white','#e9e2d2',0.7,sheen=0.2,bump=(220,0.12,0.004,3))
    s=pbr('shmagh','#a8161e',0.75,sheen=0.4,coat=0.06*gloss); n,l=nodes(s); uv=n.new('ShaderNodeUVMap'); uv.uv_map='uv'; t=imgtex(s,f'{HERE}/tex/shmagh.png',uv.outputs[0]); l.new(t.outputs[0],P(s).inputs['Base Color']); noise_bump(s,300,0.2,0.004,2); M['shmagh']=s
    M['fringe']=pbr('fringe','#efe3cc',0.8,sheen=0.3); M['leather']=pbr('leather','#6b3d22',0.45,coat=0.3*gloss,coatr=0.25,bump=(90,0.15,0.004,4)); M['button']=pbr('button','#f6efe0',0.25,coat=1)
    M['dark']=pbr('dark','#1a1210',0.9)
    return M

RX,RY,RZ=0.262,0.238,0.236
def head(M,col=None):
    """origin at the head centre, looks along -Y"""
    e=empty('head',col=col); K=[]
    nu,nv=120,80; U=np.linspace(-np.pi,np.pi,nu); Vv=np.linspace(-np.pi/2,np.pi/2,nv); u,v=np.meshgrid(U,Vv,indexing='ij')
    sx=np.sin(u)*np.cos(v); sy=-np.cos(u)*np.cos(v); sz=np.sin(v)
    # full cheeks low, narrow a little at the temples, small chin
    ch=1+0.085*np.exp(-((sz+0.38)/0.34)**2)*np.exp(-((np.abs(sx)-0.72)/0.35)**2)-0.05*S(0.3,1,sz)
    p=np.stack([sx*RX*ch,sy*RY*(1+0.03*np.exp(-((sz+0.45)/0.3)**2)),sz*RZ*(1-0.04*S(-0.6,-1,sz))],-1)
    # eye sockets very shallow, brow ridge
    uvm=np.stack([0.5+u/np.pi,0.5+v/np.pi+0.022],-1); uvm[np.abs(u)>np.pi/2]=(0.01,0.01)
    K.append(mesh('head',p.reshape(-1,3),grid_faces(nu,nv),M['face'],uv=uvm.reshape(-1,2),col=col))
    K.append(sphere('nose',0.030,M['skin'],(0,-RY*0.985,-0.050),32,(1.05,0.9,0.85),col=col))
    for s in (-1,1):
        ea=sphere('ear',0.058,M['skin'],(s*RX*0.985,0.012,-0.012),32,(0.42,0.8,1.05),col=col); ea.rotation_euler=(0,s*0.12,s*-0.35); K.append(ea)
        ri=tube('earin',catmull([(0.012,-0.030,0.034),(0.022,0.004,0.048),(0.022,0.032,0.024),(0.016,0.022,-0.018),(0.012,-0.006,-0.034)],8),0.009,M['skin'],8,col=col); ri.scale=(s,1,1); ri.location=(s*(RX*0.985+0.005),0.006,-0.010); K.append(ri)
    parent(K,e); return e
def hair(M,col=None,seed=3,wind=(0,0,0),n=230):
    r=np.random.default_rng(seed); e=empty('hair',col=col); K=[]
    # scalp mass under the curls
    nu,nv=90,50; u,v=np.meshgrid(np.linspace(-np.pi,np.pi,nu),np.linspace(-np.pi/2,np.pi/2,nv),indexing='ij'); d=np.stack([np.sin(u)*np.cos(v),-np.cos(u)*np.cos(v),np.sin(v)],-1)
    front=np.clip(-d[...,1],0,1); line=0.70*front**0.8-0.42*(1-front)-0.10*np.abs(d[...,0])*(1-front)   # hairline height by direction
    lift=S(line-0.10,line+0.10,d[...,2]); rad=0.93+0.145*lift
    K.append(mesh('scalp',(d*np.array([RX,RY,RZ])*rad[...,None]).reshape(-1,3),grid_faces(nu,nv),M['hair'],col=col))
    g=(1+5**0.5)/2; i=np.arange(620); z=1-2*(i+0.5)/620; ph=2*np.pi*i/g; q=np.stack([np.cos(ph)*np.sqrt(1-z*z),np.sin(ph)*np.sqrt(1-z*z),z],-1)
    fr=np.clip(-q[:,1],0,1); ln=0.715*fr**0.8-0.40*(1-fr); keep=q[:,2]>ln+0.02; q=q[keep]; ln=ln[keep]
    prot=[]                                             # a few ringlet meshes, instanced
    for k in range(9):
        turns=r.uniform(1.25,1.9); t=np.linspace(0,1,46); R=0.040*(1-0.42*t)*(0.6+0.4*S(0,0.15,t)); a=2*np.pi*turns*t*(1 if k%2 else -1); h=0.070*t**0.9
        pth=np.stack([R*np.cos(a)-R[0],R*np.sin(a),h],-1); o=tube(f'curl{k}',pth,0.0205*(1-0.45*t**1.6)*(0.75+0.25*S(0,0.1,t)),M['hair'],10,cap=True,col=col); apply_mods(o); prot.append(o.data); D.objects.remove(o)
    for j,(d_,l_) in enumerate(zip(q,ln)):
        d_=d_+r.normal(0,0.035,3); d_/=np.linalg.norm(d_); edge=1-S(0.0,0.30,d_[2]-l_)
        base=d_*np.array([RX,RY,RZ])*(1.02+0.085*S(0.0,0.5,d_[2]-l_)+r.uniform(0,0.04)); out=d_*np.array([1/RX,1/RY,1/RZ]); out/=np.linalg.norm(out)
        out=out+np.array([0,-0.25*edge*(d_[1]<0),-0.22*edge])+np.array(wind)*0.9+r.normal(0,0.22,3); out/=np.linalg.norm(out)
        x=np.cross(out,r.normal(size=3)); x/=np.linalg.norm(x); y=np.cross(out,x); s=r.uniform(0.85,1.35)*(1-0.12*edge)
        m=Matrix.Identity(4); m.col[0][:3]=x*s; m.col[1][:3]=y*s; m.col[2][:3]=out*s; m.translation=base
        o=inst(prot[r.integers(len(prot))],m,col,'c'); K.append(o)
    parent(K,e); return e
def hand(M,pose='grip',col=None,side=1):
    """wrist at the origin, fingers along +Z, palm faces -Y"""
    e=empty('hand',col=col); K=[sphere('palm',0.043,M['skin'],(0,0,0.036),28,(1.0,0.62,1.05),col=col),tube('wrist',[(0,0,-0.045),(0,0,0.0),(0,0,0.03)],[0.030,0.029,0.030],M['skin'],16,col=col)]
    fx=(-0.028,0.0,0.028)
    for i,x in enumerate(fx):
        L=(0.052,0.058,0.050)[i]
        if pose=='grip': pts=[(x,0,0.060),(x,-0.012,0.083),(x,-0.040,0.086),(x,-0.050,0.062),(x*0.9,-0.036,0.048)]
        elif pose=='open': sp=(-0.024,0.0,0.024)[i]; pts=[(x,0,0.058),(x+sp*0.5,-0.004,0.058+L*0.55),(x+sp*1.1,-0.010,0.058+L*1.05)]
        else: pts=[(x,0,0.060),(x,-0.010,0.085),(x,-0.030,0.092),(x,-0.042,0.080)]
        K.append(tube('f',catmull(pts,6),0.0155,M['skin'],14,col=col))
    s=side; th=[(s*0.030,-0.004,0.018),(s*0.056,-0.016,0.036),(s*0.048,-0.040,0.058)] if pose=='grip' else [(s*0.030,-0.004,0.018),(s*0.062,-0.010,0.038),(s*0.076,-0.014,0.064)]
    K.append(tube('th',catmull(th,6),0.0165,M['skin'],14,col=col)); parent(K,e); return e
def place(e,loc,z,y=None):
    """orient: local +Z along z, local -Y along y (palm)"""
    z=Vector(z).normalized(); y=Vector(y if y is not None else (0,-1,0)); b=-(y-z*y.dot(z)).normalized(); a=b.cross(z).normalized()
    m=Matrix.Identity(4); m.col[0][:3]=a; m.col[1][:3]=b; m.col[2][:3]=z; m.translation=Vector(loc); e.matrix_world=m; return e
def robe(M,spine,rad,fold=0.05,nf=9,sq=0.84,seed=2,blow=(0,0,0),stripes=26,col=None,up=(0,-1,0)):
    """a tube along the spine that opens into a pleated hem; spine from the neck down"""
    r=np.random.default_rng(seed); Pp=catmull(spine,14); t=np.linspace(0,1,len(Pp)); R=np.interp(t,np.linspace(0,1,len(rad)),rad)
    k=np.ones(7)/7; R=np.convolve(np.pad(R,3,'edge'),k,'valid'); T,N,B=frames(Pp,up); a=np.linspace(0,2*np.pi,160,endpoint=False)
    A=fold*S(0.25,1.0,t)**1.2; ph=r.uniform(0,6.28,4); f=(np.sin(nf*a+ph[0])+0.55*np.sin((nf*2-3)*a+ph[1])+0.5*np.sin(4*a+ph[2]))/1.6; f=np.sign(f)*np.abs(f)**0.8
    RR=R[:,None]*(1+A[:,None]*f[None]+0.012*np.sin(3*a+9*t[:,None]+ph[3]))
    Q=Pp[:,None]+RR[...,None]*(np.cos(a)[None,:,None]*N[:,None]*sq+np.sin(a)[None,:,None]*B[:,None])
    Q=Q+np.array(blow)[None,None]*(S(0.35,1.0,t)**1.6)[:,None,None]*(1+0.25*np.sin(2*a+ph[1]))[None,:,None]
    o=surf('robe',Q,M['robe'],closev=True,uvs=(1,1),col=col); 
    uvl=o.data.uv_layers['uv']; n=len(o.data.loops); b=np.empty(n*2,np.float32); uvl.data.foreach_get('uv',b); b=b.reshape(-1,2); b=np.stack([b[:,1]*stripes,b[:,0]*4],-1); uvl.data.foreach_set('uv',b.reshape(-1).astype(np.float32))
    solid(o,0.010,1); return o,Pp
def sleeve(M,pts,r=(0.062,0.058,0.056,0.066),stripes=9,col=None,seed=0):
    g=np.random.default_rng(seed); Pp=catmull(pts,16); t=np.linspace(0,1,len(Pp)); R=np.interp(t,np.linspace(0,1,len(r)),r); T,N,B=frames(Pp); a=np.linspace(0,2*np.pi,48,endpoint=False)
    # cloth bunches at the elbow
    cv=np.linalg.norm(np.gradient(T,axis=0),axis=1); cv=np.convolve(cv/(cv.max()+1e-9),np.ones(9)/9,'same')
    w=1+0.05*np.sin(a*3+t[:,None]*22+g.uniform(0,6))*(0.35+cv[:,None])+0.03*np.sin(t[:,None]*46)*cv[:,None]
    Q=Pp[:,None]+(R[:,None]*w)[...,None]*(np.cos(a)[None,:,None]*N[:,None]+np.sin(a)[None,:,None]*B[:,None])
    o=surf('sleeve',Q,M['robe'],closev=True,col=col); uvl=o.data.uv_layers['uv']; n=len(o.data.loops); b=np.empty(n*2,np.float32); uvl.data.foreach_get('uv',b); b=b.reshape(-1,2); b=np.stack([b[:,1]*stripes,b[:,0]],-1); uvl.data.foreach_set('uv',b.reshape(-1).astype(np.float32))
    solid(o,0.009,-1); return o
def scarf(M,c=(0,0,0.70),tails=(),col=None,seed=5,tile=2.1,tilt=0.0,R=(0.150,0.132)):
    """two thick wraps and flying tails; each tail = (path points, width points)"""
    r=np.random.default_rng(seed); e=empty('scarf',col=col); K=[]
    for k,(dz,rr,rad) in enumerate(((-0.030,1.06,0.060),(0.026,0.98,0.056))):
        a=np.linspace(0,2*np.pi,140,endpoint=False); th=np.linspace(0,2*np.pi,44,endpoint=False); ph=r.uniform(0,6.28,3)
        cx=np.stack([R[0]*rr*np.sin(a),-R[1]*rr*np.cos(a),dz+0.020*np.sin(a*1+ph[0])-0.018*np.cos(a)],-1)
        nrm=np.stack([np.sin(a),-np.cos(a),np.zeros_like(a)],-1); up=np.array([0,0,1.0])
        rib=1+0.16*np.sin(th[None]*4+a[:,None]*1.5+ph[1])+0.09*np.sin(th[None]*7-a[:,None]*3+ph[2])+0.08*np.sin(a[:,None]*5+th[None])
        Q=cx[:,None]+(rad*rib)[...,None]*(np.cos(th)[None,:,None]*nrm[:,None]*0.86+np.sin(th)[None,:,None]*up*1.08)
        K.append(surf('wrap',Q,M['shmagh'],closeu=True,closev=True,uvs=(tile*1.9,tile*0.75),col=col))
    for ti,(pts,wid) in enumerate(tails):
        Pp=catmull(pts,22); t=np.linspace(0,1,len(Pp)); W=np.interp(t,np.linspace(0,1,len(wid)),wid); T,N,B=frames(Pp,(0,0,1)); v=np.linspace(-1,1,26); ph=r.uniform(0,6.28,3)
        L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Pp,axis=0),axis=1))])
        curl=(0.030+0.055*t[:,None])*np.sin(v[None]*2.6+t[:,None]*7+ph[0])*S(0,0.25,t)[:,None]+0.018*np.sin(v[None]*6+t[:,None]*11+ph[1])
        Q=Pp[:,None]+(W[:,None]*v[None])[...,None]*N[:,None]*(1-0.12*np.abs(np.sin(t*9))[:,None,None])+curl[...,None]*B[:,None]
        o=surf('tail',Q,M['shmagh'],uvs=(L[-1]*tile*1.45,W.mean()*2*tile*1.45),col=col); solid(o,0.007); K.append(o)
        for j in range(26):                              # tassels
            b=Q[-1,j]; d=T[-1]+r.normal(0,0.22,3)+np.array([0,0,-0.15]); d/=np.linalg.norm(d); ln=r.uniform(0.030,0.048)
            K.append(tube('fr',[b-d*0.006,b+d*ln*0.5+r.normal(0,0.003,3),b+d*ln],[0.0042,0.0040,0.0026],M['fringe'],6,col=col))
    parent(K,e); e.location=c; e.rotation_euler=(tilt,0,0); return e
def sandal(M,col=None):
    """ankle at the origin, toes along -Y"""
    e=empty('foot',col=col); K=[tube('foot',[(0,0.018,-0.062),(0,-0.035,-0.066),(0,-0.082,-0.072)],[0.034,0.036,0.034],M['skin'],20,col=col),sphere('heel',0.034,M['skin'],(0,0.018,-0.058),24,col=col),tube('ank',[(0,0.010,0.02),(0,0.012,-0.05)],[0.028,0.031],M['skin'],18,col=col)]
    for i,x in enumerate((-0.024,-0.008,0.009,0.024)): K.append(sphere('toe',0.0125,M['skin'],(x,-0.112+abs(x)*0.35,-0.078),16,col=col))
    a=np.linspace(0,2*np.pi,48,endpoint=False); ol=np.stack([0.047*np.cos(a)*(1-0.10*np.sin(a)),-0.036+0.092*np.sin(a)],-1); V=[(*p,z) for z in(-0.104,-0.086) for p in ol]; n=48
    so=mesh('sole',V,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],M['leather'],smooth=False,col=col); bevel(so,0.005,3); K.append(so)
    for y0,y1 in ((-0.030,-0.078),(-0.078,-0.030)):
        t=np.linspace(0,np.pi,20); st=np.stack([0.049*np.cos(t),y0+(y1-y0)*t/np.pi,-0.090+0.066*np.sin(t)],-1); o=surf('strap',np.stack([st+np.array([0,w,0]) for w in np.linspace(-0.011,0.011,4)],1),M['leather'],col=col); solid(o,0.007,1); K.append(o)
    parent(K,e); return e
def leg(M,hip,knee,ankle,toe=(0,-1,0),col=None,r=(0.070,0.060,0.050,0.056)):
    Pp=catmull([hip,knee,ankle],14); t=np.linspace(0,1,len(Pp)); K=[tube('trouser',Pp,np.interp(t,np.linspace(0,1,4),r)*(1+0.03*np.sin(t*40)),M['white'],28,cap=True,col=col)]
    z=Vector(np.array(Pp[-3])-np.array(Pp[-1])).normalized(); f=place(sandal(M,col),ankle,z,toe); return K+[f]
def lantern(M,loc,scale=1.35,power=6,col=None,rot=0,tilt=(0,0),flame=60,glow='#ff9a3c'):
    e,new=gltf('Lantern_01',scale,loc,(tilt[0],tilt[1],rot))
    for o in new:
        if 'glass' in o.name.lower():
            g=pbr('lglass','#fff3dc',0.04,trans=1,ior=1.12,spec=0.6); n,l=nodes(g); out=[x for x in n if x.type=='OUTPUT_MATERIAL'][0]; tr=n.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(1,0.93,0.82,1); mx=n.new('ShaderNodeMixShader'); fr=n.new('ShaderNodeFresnel'); fr.inputs[0].default_value=1.35
            gl=n.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=0.05; l.new(fr.outputs[0],mx.inputs[0]); l.new(tr.outputs[0],mx.inputs[1]); l.new(gl.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],out.inputs[0]); o.data.materials.clear(); o.data.materials.append(g)
    t=np.linspace(0,1,24); fl=lathe('flame',[(max(0.0125*math.sin(math.pi*min(1,x**0.62))*(1-0.25*x),1e-5),0.043*x) for x in t],emis('flame','#ffb45a',flame),24); fl.location=(0,0,0.108); fl.parent=e
    co=lathe('flamecore',[(max(0.007*math.sin(math.pi*min(1,x**0.6)),1e-5),0.024*x) for x in t],emis('core','#ffe9b8',flame*2.2),16); co.location=(0,0,0.109); co.parent=e
    for f in (fl,co): f.visible_shadow=False
    lp=light('POINT',(0,0,0.135),power,glow,size=0.020); lp.parent=e
    if col:
        for o in [e,fl,co,lp]+list(new):
            for c in list(o.users_collection): c.objects.unlink(o)
            col.objects.link(o)
    return e
def buttons(M,pts,col=None):
    for p in pts: o=lathe('btn',[(1e-4,0),(0.0085,0),(0.0095,0.0022),(0.0085,0.0042),(0.005,0.0036),(1e-4,0.0034)],M['button'],20,loc=p,col=col); o.rotation_euler=(math.pi/2,0,0)

def standing(M,col=None,lantern_power=6,headrot=(0.0,0.0,0.0),wind=1.0,flame=60):
    """facing -Y, lantern raised in his right hand (screen left), scarf blowing to +X"""
    root=empty('kid',col=col); before=set(D.objects)
    robe(M,[(0,0,0.735),(0,0.002,0.66),(0,0.004,0.50),(0.004,0.0,0.33),(0.012,-0.004,0.165)],[0.060,0.140,0.158,0.165,0.180,0.205,0.236],fold=0.085,blow=(0.028*wind,0.006,0),col=col)
    for s in (-1,1): leg(M,(s*0.068,0.0,0.34),(s*0.074,-0.004,0.22),(s*0.076,0.006,0.108),toe=(s*0.22,-1,0),col=col)
    # his right arm is up with the lantern
    a=[(-0.112,0.006,0.640),(-0.215,-0.040,0.560),(-0.262,-0.128,0.640),(-0.272,-0.178,0.715)]; sleeve(M,a,col=col,seed=1); w=np.array(a[-1]); d=np.array([-0.03,-0.22,0.42]); d/=np.linalg.norm(d)
    h=place(hand(M,'grip',col,side=1),w+d*0.012,d,(0.05,-1,-0.1))
    grip=w+d*0.075+np.array([0,-0.030,0.0]); ls=1.32
    lantern(M,(grip[0],grip[1],grip[2]-0.294*ls+0.006),ls,lantern_power,col,rot=0.5,flame=flame)
    # the other hand clutches the scarf
    a=[(0.112,0.004,0.640),(0.205,0.012,0.520),(0.150,-0.115,0.560),(0.095,-0.172,0.612)]; sleeve(M,a,col=col,seed=4); w=np.array(a[-1]); d=np.array([-0.55,-0.28,0.5]); d/=np.linalg.norm(d); place(hand(M,'grip',col,side=-1),w+d*0.012,d,(-0.2,0.6,0.1))
    buttons(M,[(0.0,-0.1255,0.560),(0.0,-0.1300,0.505)],col)
    sc=scarf(M,(0,0.0,0.712),[([(0.10,0.085,0.00),(0.22,0.14,0.045),(0.36,0.12,-0.01),(0.52,0.17,0.075),(0.70,0.13,0.055)],(0.045,0.085,0.105,0.115,0.105)),([(0.085,0.10,-0.02),(0.18,0.20,-0.055),(0.30,0.24,-0.12),(0.43,0.22,-0.10)],(0.04,0.075,0.09,0.085))],col)
    hd=empty('hd',(0,-0.012,0.965),headrot,1,col); 
    for o in (head(M,col),hair(M,col,wind=(0.25*wind,0.05,0))): o.parent=hd
    for o in set(D.objects)-before:
        if o.parent is None: o.parent=root
    return root,hd
if __name__=='__main__':
    reset(); M=mats(arg('face','uneasy')); root,hd=standing(M,headrot=(0.0,0,math.radians(8)),lantern_power=arg('lp',4.0))
    box('fl',(8,8,0.1),pbr('fl','#5a6470',0.5),loc=(0,0,-0.05)); world('studio_small_09',arg('w',0.55),rot=arg('wr',40)); light('AREA',(-1.6,-2.2,2.4),60,'#fff0dd',1.2,(0,0,0.7)); light('AREA',(1.5,1.8,2.0),90,'#9cc4ff',0.8,(0,0,0.8))
    az=math.radians(arg('az',12.0)); r=arg('r',3.6); z=arg('z',0.9); camera((r*math.sin(az),-r*math.cos(az),z),(0.03,0,arg('tz',0.66)),arg('lens',72.0)); setup(arg('W',540),arg('H',720),arg('spp',24)); render(arg('out','out/kid.png'))

def drape(o,caps,margin=0.018,it=14):
    """push cloth out of the limbs under it, then let the bump spread like fabric"""
    apply_mods(o) if False else None
    me=o.data; n=len(me.vertices); co=np.empty(n*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); base=co.copy(); ed=np.empty(len(me.edges)*2,int); me.edges.foreach_get('vertices',ed); ed=ed.reshape(-1,2); deg=np.bincount(ed.reshape(-1),minlength=n)[:,None]
    for k in range(it):
        for a,b,ra,rb in caps:
            a,b=np.array(a,float),np.array(b,float); ab=b-a; t=np.clip(((co-a)@ab)/(ab@ab),0,1); q=a+t[:,None]*ab; d=co-q; L=np.linalg.norm(d,axis=1); r=ra+(rb-ra)*t+margin; m=L<r; co[m]=q[m]+d[m]/(L[m,None]+1e-9)*r[m,None]
        dp=co-base; s=np.zeros_like(dp); np.add.at(s,ed[:,0],dp[ed[:,1]]); np.add.at(s,ed[:,1],dp[ed[:,0]]); co=base+0.5*dp+0.5*s/np.maximum(deg,1)
    for a,b,ra,rb in caps:
        a,b=np.array(a,float),np.array(b,float); ab=b-a; t=np.clip(((co-a)@ab)/(ab@ab),0,1); q=a+t[:,None]*ab; d=co-q; L=np.linalg.norm(d,axis=1); r=ra+(rb-ra)*t+margin*0.6; m=L<r; co[m]=q[m]+d[m]/(L[m,None]+1e-9)*r[m,None]
    me.vertices.foreach_set('co',co.reshape(-1)); me.update(); return o
def leaping(M,col=None,wind=1.0):
    """mid-air between two roofs, facing -Y, one foot and one open hand towards the lens"""
    root=empty('kid',col=col); before=set(D.objects)
    hipL,kneeL,ankL=(0.075,0.055,0.430),(0.165,-0.235,0.350),(0.270,-0.500,0.150); hipR,kneeR,ankR=(-0.075,0.105,0.420),(-0.125,0.205,0.200),(-0.150,0.470,0.215)
    o,_=robe(M,[(0,-0.105,0.785),(0,-0.075,0.700),(0,-0.005,0.550),(-0.010,0.085,0.415),(-0.030,0.205,0.275)],[0.060,0.142,0.156,0.166,0.186,0.222,0.262],fold=0.13,nf=8,blow=(-0.05,0.07,0.05),col=col,up=(0,-1,0))
    drape(o,[(hipL,kneeL,0.105,0.105),(hipR,kneeR,0.090,0.080)])
    # the gown rides along each thigh to the knee
    for q,r in(([(0.035,0.060,0.520),(0.085,-0.020,0.445),(0.130,-0.120,0.398),(0.166,-0.238,0.352)],(0.135,0.128,0.114,0.132)),([(-0.035,0.070,0.500),(-0.085,0.120,0.390),(-0.112,0.175,0.280),(-0.128,0.215,0.190)],(0.130,0.120,0.110,0.125))): f=sleeve(M,q,r,stripes=13,col=col,seed=7); f.name='robe'
    for h,k,a,toe,fs in((hipL,kneeL,ankL,(0.22,-0.72,0.55),1.45),(hipR,kneeR,ankR,(-0.10,-0.20,-1),1.1)):
        q=leg(M,h,k,a,toe=toe,col=col); q[-1].matrix_world=q[-1].matrix_world@Matrix.Scale(fs,4)
    a=[(-0.108,-0.075,0.690),(-0.255,-0.060,0.700),(-0.375,-0.110,0.835),(-0.430,-0.150,0.950)]; sleeve(M,a,col=col,seed=1); w=np.array(a[-1]); d=np.array([-0.28,-0.22,0.75]); d/=np.linalg.norm(d); place(hand(M,'grip',col,side=1),w+d*0.012,d,(0.2,-1,-0.1)); grip=w+d*0.075+np.array([0,-0.03,0])
    a=[(0.108,-0.075,0.690),(0.245,-0.150,0.640),(0.345,-0.300,0.665),(0.400,-0.430,0.735)]; sleeve(M,a,col=col,seed=4); w=np.array(a[-1]); d=np.array([0.38,-0.62,0.62]); d/=np.linalg.norm(d); e_=place(hand(M,'open',col,side=-1),w+d*0.012,d,(0.1,-0.8,-0.6)); e_.matrix_world=e_.matrix_world@Matrix.Scale(1.25,4)
    buttons(M,[(0.0,-0.196,0.635),(0.0,-0.176,0.585)],col)
    scarf(M,(0,-0.095,0.765),[([(0.08,0.08,0.02),(0.20,0.20,0.10),(0.30,0.36,0.24),(0.46,0.50,0.27),(0.60,0.68,0.44),(0.80,0.80,0.46)],(0.045,0.085,0.105,0.118,0.118,0.105)),([(0.03,0.10,0.02),(0.10,0.26,0.14),(0.10,0.44,0.24),(0.22,0.62,0.40),(0.24,0.82,0.46)],(0.04,0.078,0.095,0.10,0.09))],col,tilt=0.35)
    hd=empty('hd',(0,-0.175,1.000),(0.10,0.09,math.radians(5)),1,col)
    for q in(head(M,col),hair(M,col,wind=(0.10,0.42,0.18))): q.parent=hd
    for q in set(D.objects)-before:
        if q.parent is None: q.parent=root
    return root,hd,grip
