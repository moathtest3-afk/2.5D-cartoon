"""أبو الصفير كقطع: كل قطعة قديمة من three.js يقابلها قطعة سينمائية، والحركة والكاميرا من track.json
python3 safir_rig.py shots=2,3 [F=..] W=720 spp=5"""
import json; import safir as Z; from safir import *; from beast import hair_mat,fur
sys.path.insert(0,HERE+'/../tools'); import fast_render as fr
TK=json.load(open(arg('track',os.environ.get('MON','mon')+'/track.json'))); Fr=TK['f']; SH=TK['info']['shots']; ROOT=arg('out',os.environ.get('MON','mon')+'/ex')
Z.K=1.05; Z.HC=Vector((0,.03,.614)); Z.PV=Vector((0,0,0)); CB=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1))); CI=CB.inverted()
m16=lambda a:Matrix([[a[c*4+r] for c in range(4)] for r in range(4)])
BM=lambda a:CB@m16(a)@CI
def hang(L,ks_): return [np.array([k*math.sin(q*math.pi),0,-L*q]) for q,k in((q,ks_) for q in np.linspace(0,1,9))]
class Rig:
    def __init__(s,n=1.0,need=None):
        s.M=M=mats(); s.need=need; s.P={}; s.n=n; s.B=None; s.lf=hair_mat('lif','#8f7448',.5); s.cache={}; s.head=None
    def boots(s):
        if s.B is None: s.B=boots_proto(s.M)
        return s.B
    def clad_mesh(s,name,P_,R_,step,size,seed):
        O=clad(s.boots(),P_[::1],R_,step,size,seed,None); C.view_layer.update()
        V=[];F=[];U=[];k=0
        for o in O:
            me=o.data; v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); A=np.array(o.matrix_world); V.append(v@A[:3,:3].T+A[:3,3])
        j=O[0]; bpy.ops.object.select_all(action='DESELECT')
        for o in O: o.data=o.data.copy(); o.select_set(True)
        bpy.context.view_layer.objects.active=j; bpy.ops.object.join(); j.name=name; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); return j
    def limb(s,name,L,r0,r1,size,seed,bend=.05,lif=0):
        P_=hang(L,bend); R_=[(r0+(r1-r0)*q,)*2 for q in np.linspace(0,1,9)]; o=[s.clad_mesh(name,P_,R_,size*.52,size,seed),tube(name+'c',P_,[a[0]*.9 for a in R_],s.M['mouth'],14),sphere(name+'j',1,s.M['skin'],(0,0,0),28,(r0*.98,)*3)]
        o[1].name=name+'c'
        if lif: o.append(fur('lif',(0,0,-L*.22),(r0*1.25,r0*1.25,L*.26),int(lif*s.n),.24,s.lf,None,.6,seed,.7,width=.0050,flow=(0,0,-.6)))
        return o
    def finger(s,L,r0,r1,seed):
        u=np.linspace(0,1,40); r=(r0+(r1-r0)*u)*(1+.30*np.exp(-(u/.10)**2)+.10*np.sin(u*23)*np.exp(-((u-.4)/.3)**2)+.22*np.exp(-((u-1)/.10)**2)); P_=np.stack([0*u,-.012*np.sin(u*3.1),-L*u],-1); o=tube('ph',P_,r,s.M['skin'],24); m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=2; tx=D.textures.new('fk%d'%seed,'CLOUDS'); tx.noise_scale=.045; d=o.modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=.013; d.texture_coords='LOCAL'; return [apply_mods(o)]
    def claw(s,L,r,c=.14):
        q=catmull([(0,0,0),(0,-.05*L,-.30*L),(0,.05*L,-.68*L),(0,c/.6*L,-L)],16); u=np.linspace(0,1,len(q)); o=tube('claw',q,r*(1-u**1.5)+.002,s.M['claw'],20); return [o]
    def knob(s):
        o=sphere('kn',.062,s.M['skin'],(0,0,.012),64); tx=D.textures.new('kt','CLOUDS'); tx.noise_scale=.03; d=o.modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=.022; d.texture_coords='LOCAL'; return [apply_mods(o)]
    def make(s,pn):
        M=s.M; p=pn[3:]
        if p=='neck': return s.limb('neck',.95,.15,.15,.30,1,0)+[fur('lif',(0,0,-.5),(.2,.2,.4),int(700*s.n),.2,s.lf,None,.5,2,.7,width=.0045,flow=(0,0,.5))]
        if p=='uarm': return s.limb('uarm',2.3,.21,.13,.34,2,.05,900)
        if p=='farm': return s.limb('farm',2.2,.14,.095,.27,3,-.05)
        if p=='thigh': return s.limb('thigh',1.95,.30,.19,.42,4,.06,900)
        if p=='shin': return s.limb('shin',1.95,.20,.13,.33,5,-.06)
        if p=='ph': return s.finger(.46,.055,.044,1)
        if p=='claw': return s.claw(.60,.056)+s.knob()
        if p=='palm':
            o=[sphere('pl',1,M['skin'],(0,0,-.10),64,(.23,.12,.26))]; tx=D.textures.new('pt','CLOUDS'); tx.noise_scale=.10; d=o[0].modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=.05
            for x in(-.17,-.06,.06,.17): o.append(tube('tn',catmull([(x*.45,-.09,.08),(x*.8,-.125,-.12),(x,-.03,-.31)],10),np.linspace(.035,.066,21)[:len(catmull([(0,0,0),(0,0,1),(0,0,2)],10))] if 0 else .045,M['skin'],16))
            return o+[fur('lif',(0,0,.10),(.15,.13,.14),int(500*s.n),.16,s.lf,None,.4,4,.7,width=.0032,flow=(0,0,-.5))]
        if p=='hand':
            o=[sphere('pl',1,M['skin'],(0,0,-.12),48,(.19,.10,.23))]
            def fing(q,r):
                q=catmull(q,12); u=np.linspace(0,1,len(q)); f=tube('fg',q,r*(1-.35*u)*(1+.28*np.exp(-((u-.45)/.07)**2)),M['skin'],16); o.append(f); e=q[-1]; d=(q[-1]-q[-3]); d/=np.linalg.norm(d); g=catmull([q[-2],e+d*.12,e+d*.20+[0,.05,0],e+d*.30+[0,.13,0]],8); o.append(tube('cl',g,np.linspace(r*.7,.003,len(g)),M['claw'],12))
            for x in(-.17,-.058,.058,.17): fing([(x*.8,0,-.22),(x*1.2,-.07,-.46),(x*1.5,-.05,-.72),(x*1.7,-.01,-.98)],.046)
            fing([(.12,-.02,-.06),(.25,-.09,-.22),(.36,-.12,-.40)],.046); return o
        if p=='foot':
            o=[sphere('ft',1,M['skin'],(0,-.04,0),48,(.18,.24,.14))]; tx=D.textures.new('ftx','CLOUDS'); tx.noise_scale=.12; d=o[0].modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=.05
            for x in(-.20,-.07,.07,.20):
                q=catmull([(x*.5,-.10,.03),(x*1.0,-.30,.03),(x*1.6,-.46,-.07),(x*1.9,-.56,-.10)],10); u=np.linspace(0,1,len(q)); o.append(tube('toe',q,.078*(1-.35*u)*(1+.25*np.exp(-((u-.45)/.10)**2)),M['skin'],16)); e=q[-1]; g=catmull([q[-2],e+[x*.12,-.10,.03],e+[x*.2,-.20,-.02],e+[x*.25,-.27,-.08]],8); o.append(tube('cl',g,np.linspace(.046,.004,len(g)),M['claw'],12))
            o.append(tube('heel',catmull([(0,.08,0),(0,.24,-.04),(0,.38,-.10)],10),np.linspace(.09,.02,21),M['skin'],14)); o.append(fur('lif',(0,0,.12),(.19,.19,.12),int(500*s.n),.2,s.lf,None,.5,9,.7,width=.004,flow=(0,0,-.5))); return o
        if p=='torso':
            P_=[(0,.02,2.16),(0,.02,2.02),(0,.03,1.55),(0,.04,.9),(0,.02,.2),(0,0,-.10)]; R_=[(.24,.22),(.66,.36),(.64,.42),(.54,.38),(.44,.32),(.36,.28)]; o=[s.clad_mesh('torso',P_,R_,.17,.40,2),tube('core',P_,[.2,.34,.38,.34,.29,.24],M['mouth'],20)]
            for sg in(-1,1): o.append(fur('lif',(sg*.64,0,2.02),(.30,.28,.26),int(900*s.n),.30,s.lf,None,.6,8+sg,.7,width=.0052,flow=(sg*.2,0,-.5)))
            o+=[fur('lif',(0,0,1.2),(.62,.42,.8),int(1500*s.n),.26,s.lf,None,.5,5,.7,width=.0052,flow=(0,0,-.6)),fur('lif',(0,0,.05),(.44,.34,.26),int(800*s.n),.26,s.lf,None,.5,6,.6,width=.0052,flow=(0,0,-.8))]; return o
        if p=='sack':
            sp=sphere('sack',1,M['sack'],(0,.98,1.05),96,(.86,.72,.95)); 
            for q,k,ns in((sp,.30,.5),(sp,.09,.15)): tx=D.textures.new('sk','CLOUDS'); tx.noise_scale=ns; d=q.modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=k; d.texture_coords='LOCAL'
            o=[sp]; r=np.random.default_rng(3)
            for i in range(9):
                an=i*2.4; a=np.array([.35*math.cos(an),.95+.32*math.sin(an),1.6]); b=a+np.array([r.normal(0,.28),r.normal(.05,.2),r.uniform(.45,.95)]); q=np.linspace(a,b,12); rr=r.uniform(.034,.05); o.append(tube('bone',q,rr*np.interp(np.linspace(0,1,12),[0,.15,.8,1],[1.4,.8,.8,1.35]),M['bone'],14)); o+=[sphere('kn',rr*1.35,M['bone'],b+np.array([k*rr*.85,0,0]),16) for k in(-1,1)]
            for sg in(-1,1):
                c=catmull([(sg*.38,1.0,1.95),(sg*.50,.28,2.28),(sg*.42,-.48,1.98),(sg*.12,-.74,1.30),(sg*.36,-.66,.72),(sg*.72,-.10,.42),(sg*.62,.55,.40)],26); T_,N_,B_=frames(c); u=np.arange(len(c)); 
                for i in range(3): an=u*.5+i*2.094; o.append(tube('rope',c+(N_*np.cos(an)[:,None]+B_*np.sin(an)[:,None])*.024,.026,M['rope'],8))
            return o
        return []
    def make_head(s):
        M=s.M; r=np.random.default_rng(1); h=sculpt(M); E,Ls,G=eyes(M); ho,st=hat(M); s.L,s.G=Ls,G; HC,K=Z.HC,Z.K
        for o in [h]+E+[l[0] for l in Ls]+G+[ho,st]: o.location=Vector(o.location)+HC
        for o in(ho,st): o.rotation_euler=(math.radians(-7),0,0)
        s.H=[]; k=14; u=np.linspace(0,1,k); hm=hair_mat('hair','#17120f',.38)
        def strands(N,th,rx,ry,z0,ln,clump,g,mat,w,out):
            ng=max(6,N//g); gi=r.integers(0,ng,N); a=th(ng)[gi]+r.normal(0,.05,N); gl=ln(ng)[gi]*r.uniform(.82,1.08,N); root=np.stack([np.sin(a)*rx,-np.cos(a)*ry+.04,np.full(N,z0)+r.normal(0,.015,N)],-1)*K+np.array(HC); ph=r.uniform(0,6.28,ng)[gi]; sw=r.normal(0,.05,(ng,2))[gi]; p=np.repeat(root[:,None],k,1); dn=np.stack([np.sin(a),-np.cos(a)],-1); sp_=np.sin(np.clip(u*2.2,0,np.pi/2))
            p[...,2]-=(gl[:,None]*u); p[...,:2]+=dn[:,None]*(out*sp_)[None,:,None]*K+sw[:,None]*u[None,:,None]*2; jit=r.normal(0,.030,(N,2))*clump; p[...,:2]+=jit[:,None]*(np.interp(u,[0,.4,1],[1,.8,.30]))[None,:,None]; p[...,0]+=.045*np.sin(u*8+ph[:,None])*u; p[...,1]+=.022*np.cos(u*8+ph[:,None])*u
            o=curves('hair',p,w,mat,.7); s.H.append((o,p.astype(np.float32),root,ph))
        q=.85; strands(int(2600*s.n),lambda m:(lambda q:np.where(q>0,.95,-.95)+q*.85)(r.uniform(-1,1,m)*2.5),.350,.40,.20,lambda m:r.uniform(1.1,2.5,m)*q,1.9,13,hm,.0056/s.n**.5,.15); strands(int(420*s.n),lambda m:r.uniform(-.75,.75,m),.08,.235,-.62,lambda m:r.uniform(.25,.62,m)*q,.8,14,s.lf,.0036/s.n**.5,.02)
        s.lb=[Euler((0,0,0)) for _ in Ls]; return [h,ho,st]+E+[l[0] for l in Ls]+G
    def hair(s,HM,t):
        """HM(t): مصفوفة الراس. الشعر يتأخر عن الراس ويتدلّى"""
        M0=[HM(t-.30*q) for q in np.linspace(0,1,14)]
        for o,P0,root,ph in s.H:
            k=14; u=np.linspace(0,1,k); Q=P0.copy()
            for j in range(k):
                m=M0[j]; R=np.array(m.to_3x3()); T=np.array(m.translation); sc=np.cbrt(np.linalg.det(R)); yaw=math.atan2(R[1,0],R[0,0]); c_,s_=math.cos(yaw),math.sin(yaw); Y=np.array([[c_,-s_,0],[s_,c_,0],[0,0,1]])*sc; a=1-.75*u[j]
                Q[:,j]=root@R.T+T+(P0[:,j]-root)@(R*a+Y*(1-a)).T; Q[:,j,0]+=.055*u[j]**1.5*np.sin(2.4*t+ph*.35-2.2*u[j]); Q[:,j,1]+=.03*u[j]**1.5*np.cos(2*t+ph-2*u[j])
            o.data.attributes['position'].data.foreach_set('vector',Q.reshape(-1).astype(np.float32)); o.data.update_tag()
    def pose(s,f,HM=None):
        for q in s.P.values():
            for g in q: g[2]=False
        cnt={}
        for pn,a in Fr[str(f)]['parts']:
            if pn=='sf_hat': continue
            i=cnt.get(pn,0); cnt[pn]=i+1; L=s.P.setdefault(pn,[])
            if i>=len(L):
                src=L[0] if L else None
                if src: obs=[]; [obs.append(link(o.copy())) for o in src[0]]
                else: obs=s.make_head() if pn=='sf_head' else s.make(pn)
                if not src and pn!='sf_head':
                    for q in obs:
                        if q.type=='MESH' and max(abs(v-1) for v in q.scale)>1e-4: bpy.ops.object.select_all(action='DESELECT'); q.select_set(True); bpy.context.view_layer.objects.active=q; bpy.ops.object.convert(target='MESH'); q.data.transform(Matrix.Diagonal((*q.scale,1))); q.scale=(1,1,1)
                C.view_layer.update(); L.append([obs,src[1] if src else [o.matrix_world.copy() for o in obs],True])
            g=L[i]; g[2]=True; W_=BM(a)
            for o,b in zip(g[0],g[1]): o.matrix_world=W_@b
            if pn=='sf_head':
                t=f/24; c=(t+.7)%3.4; op=1-max(0,1-abs(c-.09)/.09)
                for q in s.G: q.data.energy=max(.01,2.6*op)
                for o,up,sg in s.L: an=math.radians((23 if up>0 else 27)*op-10*(1-op)); j=g[0].index(o); o.matrix_world=W_@Matrix.Translation(Z.HC+Vector((sg*.140*Z.K,-.312*Z.K,.008*Z.K)))@Euler((-up*an,sg*math.radians(17 if up>0 else 3),0),'XYZ').to_matrix().to_4x4()
                if HM: s.hair(HM,t)
        for pn,L in s.P.items():
            for g in L:
                for o in g[0]: o.hide_render=not g[2]
        if getattr(s,'H',None):
            for o,*_ in s.H: o.hide_render=not any(p=='sf_head' for p,_ in Fr[str(f)]['parts'])
RIG={'hn':dict(rl=(5.5,'#a8ccff'),rr=(5.0,'#b4d2ff'),key=(2.4,'#a4c0ee'),low=(.8,'#ffc490'),amb=(.55,'#6a92e0')),
 'hin':dict(rl=(3.2,'#a8ccff'),rr=(1.6,'#b4d2ff'),key=(2.0,'#ffcf9a'),low=(.5,'#ffb070'),amb=(.5,'#b0a090')),
 'hp':dict(rl=(5.5,'#ffb890'),rr=(4.0,'#ffa878'),key=(1.6,'#d8b8e0'),low=(.4,'#ff9a80'),amb=(.7,'#b890c0')),
 'hmd':dict(rl=(2.6,'#c8d4ff'),rr=(1.6,'#c8d4ff'),key=(1.9,'#ffe6cc'),low=(.4,'#ffd0a0'),amb=(.5,'#a8a8c0'))}
def bbox(f,cm,lens_h,asp):
    EXT={'sf_head':((0,0,.55),1.9),'sf_torso':((0,.1,1.0),1.75),'sf_sack':((0,.95,1.3),1.7),'sf_uarm':((0,0,-1.15),1.45),'sf_farm':((0,0,-1.1),1.35),'sf_thigh':((0,0,-1),1.35),'sf_shin':((0,0,-1),1.25),'sf_foot':((0,-.2,0),.8),'sf_hand':((0,0,-.5),1.0),'sf_neck':((0,0,-.5),.8),'sf_palm':((0,0,-.1),.5),'sf_ph':((0,0,-.23),.4),'sf_claw':((0,0,-.3),.45)}
    I=cm.inverted(); x0=y0=9;x1=y1=-9
    for pn,a in Fr[str(f)]['parts']:
        if pn not in EXT: continue
        c,r=EXT[pn]; W_=BM(a); p=I@(W_@Vector(c)); r*=W_.to_scale().x; d=-p.z
        if d<r*1.1: 
            if d>-r: return (0,1,0,1)
            continue
        cx,cy,q=p.x/d/lens_h/asp,p.y/d/lens_h,r/math.sqrt(d*d-r*r)/lens_h; x0=min(x0,cx-q/asp);x1=max(x1,cx+q/asp);y0=min(y0,cy-q);y1=max(y1,cy+q)
    g=lambda v:min(1,max(0,.5+.5*v)); return g(x0),g(x1),g(y0),g(y1)
if __name__=='__main__':
    reset(); t0=time.time(); W=arg('W',720); spp=arg('spp',5); rig=Rig(arg('n',1.0)); s=setup(W,W*16//9,spp,bounces=2); 
    cd=D.cameras.new('c'); cam_=link(D.objects.new('c',cd)); C.scene.camera=cam_; cd.sensor_fit='VERTICAL'; cd.clip_start=.03; cd.clip_end=300; S={}
    for k in('rl','rr','key','low'): S[k]=light('SUN',(0,0,0),1,'#ffffff',.25 if k in('key','low') else .08)
    for sh in [int(q) for q in arg('shots','0').split(',')]:
        f0,f1=SH[sh]; Fs=[f for f in range(f0,f1) if Fr[str(f)]['parts']]
        if not Fs: continue
        todo=sorted(set([f for f in Fs if (f-Fs[0])%arg('step',2)==0]+[Fs[-1]])); sel=arg('F',''); todo=[Fs[int(float(q)*(len(Fs)-1))] for q in sel.split(',')] if sel else todo
        L=RIG[Fr[str(Fs[0])]['mood']]; world('moonlit_golf',L['amb'][0],tint=L['amb'][1]); fr.fast(s,spp,2); s.render.threads=arg('th',2); C.view_layer.use_pass_z=True
        for k in S: S[k].data.energy=L[k][0]; S[k].data.color=srgb(L[k][1])[:3]
        hs={f:next((BM(a) for p,a in Fr[str(f)]['parts'] if p=='sf_head'),None) for f in Fs}
        def HM(t): x=min(max(t*24,Fs[0]),Fs[-1]); a=int(x); b=min(a+1,Fs[-1]); return hs[a].lerp(hs[b],x-a)
        os.makedirs(ROOT,exist_ok=True); T=time.time()
        for n_,f in enumerate(todo):
            p=f'{ROOT}/m_{f:05d}.exr'
            if os.path.exists(p) and not sel: continue
            o=Fr[str(f)]; cm=CB@m16(o['cam']); cam_.matrix_world=cm; cd.angle=math.radians(o['fov']); R=cm.to_3x3()
            for k,d in dict(rl=(-.75,.55,-.60),rr=(.75,.55,-.45),key=(-.65,.12,.75),low=(.45,-.50,.75)).items(): S[k].matrix_world=(R@Vector(d)).to_track_quat('Z','Y').to_matrix().to_4x4()
            rig.pose(f,HM if hs[f] else None); bx=bbox(f,cm,math.tan(math.radians(o['fov'])/2),9/16); r=s.render
            if bx[1]-bx[0]<.01 or bx[3]-bx[2]<.01: continue
            r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=bx; fr.render_exr(s,p)
        print('SHOT',sh,len(todo),round(time.time()-T,1),flush=True)
    print('TOTAL rig',round(time.time()-t0,1),flush=True)
