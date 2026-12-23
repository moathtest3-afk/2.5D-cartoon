"""Six children of one age, each different from head to shoe.   python cast6.py who=saif|baneen|karrar|dania|ari|mustafa"""
from lib import *; import kid, face, faces, heroes, heads
S=kid.S; V3=lambda *a:np.array(a,float); _svg=face.face_svg
SH=dict(R=(0.26,0.24,0.236),jaw=0.0,sq=1.0,chin=0.0)
def on(u,v,k=1.0):
    d=V3(math.sin(u)*math.cos(v),-math.cos(u)*math.cos(v),math.sin(v)); return shape(d[None])[0]*k
def shape(d):
    """direction -> skull; jaw>0 wide below, <0 wide above; sq<1 boxier; chin = pointed bottom"""
    d=np.asarray(d,float); q=SH['sq']; e=np.sign(d)*np.abs(d)**q; n=np.linalg.norm(e,axis=-1,keepdims=True); e=e/np.maximum(n,1e-9)*(np.abs(d).max(-1,keepdims=True)*0+1)
    b=(1/np.maximum((np.abs(d)**(2/q)).sum(-1,keepdims=True),1e-9))**(q/2); p=d*b; z=p[...,2:3]; w=1-SH['jaw']*z*0.9-SH['chin']*np.clip(-z-0.15,0,1)**1.3; return np.concatenate([p[...,:1]*w,p[...,1:2]*(1-0.35*SH['jaw']*z),z],-1)*np.array(SH['R'])
heroes.on=on; lock=heroes.lock
def dirs(nu,nv): u,v=np.meshgrid(np.linspace(-np.pi,np.pi,nu),np.linspace(-np.pi/2,np.pi/2,nv),indexing='ij'); return u,v,np.stack([np.sin(u)*np.cos(v),-np.cos(u)*np.cos(v),np.sin(v)],-1)
def cloth(n,c,rough=0.8,bump=230,sheen=0.4): return pbr(n,c,rough,sheen=sheen,bump=(bump,0.18,0.004,3))
def shiny(n,c,r=0.3): return pbr(n,c,r,coat=0.7,coatr=0.15)
def svgtex(n,svg,rough=0.8,w=1024):
    import cairosvg; p=f'{HERE}/tex/{n}.png'; cairosvg.svg2png(svg.encode(),write_to=p,output_width=w); m=cloth(n,'#ffffff',rough); no,l=nodes(m); uv=no.new('ShaderNodeUVMap'); uv.uv_map='uv'; l.new(imgtex(m,p,uv.outputs[0]).outputs[0],P(m).inputs['Base Color']); return m
# -------- head
def head(M,c):
    u,v,d=dirs(120,80); uv=np.stack([0.5+u/np.pi,0.5+v/np.pi+0.022],-1); uv[np.abs(u)>np.pi/2]=(0.01,0.01); K=[mesh('head',shape(d).reshape(-1,3),grid_faces(120,80),M['face'],uv=uv.reshape(-1,2))]
    n=c['nose']; K.append(sphere('nose',0.030,M['skin'],on(0,-0.20,0.99)+V3(0,-0.004*n[1],n[3] if len(n)>3 else 0),32,(n[0],n[1],n[2]))); er=c.get('ear',1.0)
    for s in(-1,1): o=sphere('ear',0.056*er,M['skin'],on(s*1.52,-0.05,0.99),32,(0.42,0.8,1.05)); o.rotation_euler=(0,s*0.12,s*-0.45); K.append(o); K.append(sphere('earin',0.030*er,M['skin2'],on(s*1.44,-0.05,1.0)+V3(s*0.010*er,-0.022*er,0),20,(0.4,0.8,1.1)))
    return K
def scalp(M,front,back,side,k=0.05,mat='hair'):
    u,v,d=dirs(110,60); f=(np.cos(u)+1)/2; sd=np.abs(np.sin(u))**2; ln=(front*f+back*(1-f))*(1-sd)+side*sd; L=S(ln-0.05,ln+0.06,d[...,2]); return mesh('skull',(shape(d)*(0.94+(0.06+k)*L)[...,None]).reshape(-1,3),grid_faces(110,60),M[mat])
# -------- hair
def h_saif(M):      # close crop with a zigzag front and a small quiff
    g=np.random.default_rng(1); K=[scalp(M,0.60,-0.40,0.10,0.035)]
    for i,u in enumerate(np.linspace(-0.75,0.75,9)): K.append(lock(M,(u*0.95,0.64+0.05*(i%2)),(u*0.80+0.10,1.06),0.036,0.99,1.20+0.05*math.cos(u*2),0.05,tip=0.8))
    for i,u in enumerate(np.linspace(-0.9,0.9,8)): K.append(lock(M,(u,0.90),(u*0.9+0.12,1.36),0.036,1.0,1.17,0.05,tip=0.8))
    return K
def h_baneen(M):    # two high puffs of tight curls
    K=[scalp(M,0.55,-0.45,-0.05,0.05)]; r=np.random.default_rng(3); pr=[]
    for j in range(6): t=np.linspace(0,1,40); a=2*np.pi*r.uniform(1.2,1.7)*t*(1 if j%2 else -1); R=0.034*(1-0.4*t); o=tube(f'p{j}',np.stack([R*np.cos(a)-R[0],R*np.sin(a),0.055*t],-1),0.018*(1-0.4*t),M['hair'],10,cap=True); apply_mods(o); pr.append(o.data); D.objects.remove(o)
    for s in(-1,1):
        c0=on(s*1.02,0.72,1.0)+V3(s*0.075,0.0,0.075); K.append(sphere('core',0.092,M['hair'],c0,28)); K.append(tube('tie',[on(s*1.02,0.72,1.03),on(s*1.02,0.72,1.03)+V3(s*0.022,0,0.022)],0.050,M['acc'],20))
        n=120
        for i in range(n):
            z=1-2*(i+0.5)/n; a=i*2.39996; d=V3(math.cos(a)*math.sqrt(1-z*z),math.sin(a)*math.sqrt(1-z*z),z); o_=d+r.normal(0,0.25,3); o_/=np.linalg.norm(o_); x=np.cross(o_,r.normal(size=3)); x/=np.linalg.norm(x); y=np.cross(o_,x); m=Matrix.Identity(4); m.col[0][:3]=x; m.col[1][:3]=y; m.col[2][:3]=o_; m.translation=c0+d*0.086; K.append(inst(pr[i%6],m,None,'k'))
        for q in np.linspace(0.05,1.15,5): K.append(lock(M,(s*q,0.60-0.42*q),(s*1.0,0.70),0.036,1.03,1.05,0.03,tip=0.5))
        K.append(lock(M,(s*0.95,0.10),(s*0.92,-0.22),0.016,1.04,1.12,0.03))
    return K
def h_karrar(M):    # shaggy brown hair pushed out by a flat cap
    g=np.random.default_rng(5); K=[scalp(M,0.55,-0.55,-0.10,0.05)]
    for u in np.linspace(-2.9,2.9,24): f=(math.cos(u)+1)/2; e=(0.36 if f>0.62 else -0.22-0.25*(1-f)); K.append(lock(M,(u,0.75),(u+g.normal(0.12,0.10),e+g.normal(0,0.06)),0.040,1.04,1.13+0.05*g.random(),0.05))
    R=SH['R']; a=np.linspace(0,2*np.pi,90); t=np.linspace(0,1,30); rr=np.interp(t,[0,.12,.35,.6,.85,1],[1.05,1.16,1.24,1.05,.55,.001]); zz=np.interp(t,[0,.12,.35,.6,.85,1],[0,.03,.17,.30,.37,.385]); A,T=np.meshgrid(a,t,indexing='ij'); Q=np.stack([np.sin(A)*rr*R[0],-np.cos(A)*rr*R[1]*1.06,zz*R[2]*(1+0.25*np.cos(A))],-1); o=mesh('capb',Q.reshape(-1,3),grid_faces(90,30),M['acc'],uv=np.stack([A*1.6,T*3],-1).reshape(-1,2)); solid(o,0.010,1)
    b=np.linspace(-1.05,1.05,40); w=np.linspace(0,1,8); B_,W_=np.meshgrid(b,w,indexing='ij'); q=np.stack([np.sin(B_)*R[0]*1.10,-np.cos(B_)*R[1]*1.10-W_*0.105*np.cos(B_*1.35),0.012-0.030*W_-0.03*B_**2],-1); br=surf('peak',q,M['acc'],uvs=(3,1)); solid(br,0.014,1); bt=sphere('capn',0.016,M['acc'],(0,0,R[2]*0.40),16); e=empty('cap'); parent([o,br,bt],e); e.location=(0.0,0.012,R[2]*0.62); e.rotation_euler=(math.radians(-7),math.radians(6),math.radians(8)); return K+[e]
def h_dania(M):     # glossy bob with a straight fringe, one clip
    K=[scalp(M,0.42,-0.75,-0.40,0.07)]
    for u in np.linspace(-0.92,0.92,15): K.append(lock(M,(u*0.25,1.30),(u,0.30-0.03*u*u),0.040,1.06,1.11,0.09,7,tip=0.75))
    for s in(-1,1):
        for u in np.linspace(1.05,3.1,13): K.append(lock(M,(s*u*0.95,1.15),(s*u*(0.98 if u<1.4 else 1),-0.62-0.05*math.sin(u*3)),0.050,1.06,1.16,0.10,7,tip=0.55))
    p=on(-0.98,0.44,1.20)
    for k in range(5): a=k*2*np.pi/5; K.append(sphere('clip',0.018,M['acc'],p+V3(math.cos(a)*0.022,-0.012,math.sin(a)*0.022),16,(1,0.5,1)))
    K.append(sphere('clip',0.013,M['btn'],p+V3(0,-0.024,0),16)); return K
def h_ari(M):       # wavy copper hair swept back, wrapped with a patterned cloth
    g=np.random.default_rng(7); K=[scalp(M,0.60,-0.60,-0.10,0.05)]
    for u in np.linspace(-1.0,1.0,9): K.append(lock(M,(u*0.8-0.05,0.80),(u*1.05+0.20,0.40+0.10*g.random()),0.034,1.03,1.11+0.04*g.random(),0.05,tip=0.4))
    for u in np.linspace(1.2,5.08,18): uu=u if u<=math.pi else u-2*math.pi; K.append(lock(M,(uu,0.55),(uu+g.normal(0,0.1),(0.02 if abs(uu)<1.9 else -0.35)+g.normal(0,0.05)),0.032,1.02,1.09,0.03))
    for i,(v0,am,r_,k) in enumerate(((0.70,0.05,0.046,1.13),(0.90,-0.07,0.046,1.13),(1.10,0.05,0.042,1.12))):
        a=np.linspace(0,2*np.pi,80); K.append(tube('wrap',[on(x,v0+am*math.sin(x*1+i*1.5),k) for x in a],r_*(1+0.10*np.sin(a*7+i)),M['acc'],18,uvs=(14,2.0)))
    u,v,d=dirs(80,50); K.append(mesh('skc',(shape(d)*np.where(d[...,2]>0.70,1.07,0.9)[...,None]).reshape(-1,3),grid_faces(80,50),M['acc2'])); 
    for k,(du,l) in enumerate(((0.0,0.15),(0.14,0.12))): p=on(1.45+du,0.70,1.26); K.append(tube('endc',catmull([p,p+V3(0.040,0.01,-0.04),p+V3(0.050,0.02,-l)],8),np.linspace(0.016,0.034,17),M['acc'],14,sx=0.45,uvs=(2,1)))
    return K
def h_mustafa(M):   # hair standing up like a hedgehog, goggles on it
    g=np.random.default_rng(9); K=[scalp(M,0.52,-0.42,0.02,0.05)]; n=130
    for i in range(n):
        z=1-2*(i+0.5)/n; a=i*2.39996; d=V3(math.cos(a)*math.sqrt(1-z*z),math.sin(a)*math.sqrt(1-z*z),z); f=max(0,-d[1]); l=0.66*f**0.8-0.38*(1-f)
        if d[2]<l+0.04: continue
        p=shape(d[None])[0]; o_=p/np.linalg.norm(p)+V3(0,0.05,0.35)+g.normal(0,0.10,3); o_/=np.linalg.norm(o_); L=0.085+0.055*max(0,d[2])+0.02*g.random(); K.append(tube('spk',[p*0.98,p+o_*L*0.5,p+o_*L+V3(0,0,0.004)],[0.036,0.028,0.003],M['hair'],12))
    a=np.linspace(0,2*np.pi,90); K.append(tube('strap',[on(x,0.56-0.42*(1-math.cos(x))/2,1.09) for x in a],0.017,M['leather'],12,sx=0.5))
    for s in(-1,1): c=on(s*0.30,0.60,1.17); nrm=c/np.linalg.norm(c); K.append(tube('gog',[c-nrm*0.03,c+nrm*0.026],0.058,M['brass'],36)); K.append(sphere('gls',0.047,M['glass'],c+nrm*0.030,28)); 
    K.append(tube('gb',[on(-0.12,0.60,1.22),on(0.12,0.60,1.22)],0.011,M['brass'],12)); return K
# -------- body
def arm(M,pts,cl,r,short=None,pose='grip',side=1,palm=(0,-1,0),dir_=None,glove=None):
    M=dict(M); M['robe']=M[cl]; q0=np.array(pts[0],float); sg=np.sign(q0[0]); pts=[q0+V3(-sg*0.045,0,0.022),q0+V3(sg*0.012,0,-0.012)]+list(pts[1:]); r=(r[0]*0.62,r[0]*0.92)+tuple(r[1:]); P_=catmull(pts,16)
    if short: n=int(len(P_)*short); kid.sleeve(M,P_[:n:6],r); tube('fore',P_[max(0,n-6):],np.linspace(0.036,0.030,len(P_)-max(0,n-6)),M['skin'],18)
    else: kid.sleeve(M,pts,r)
    if glove: M['skin']=M[glove]
    w=np.array(pts[-1],float); d=np.array(dir_ if dir_ is not None else w-np.array(pts[-2]),float); d/=np.linalg.norm(d); h=kid.place(kid.hand(M,pose,None,side),w+d*0.012,d,palm); return w+d*0.075
def torso(M,cl,z1,rad,fold=0.03,nf=9,blow=(0.01,0,0),z0=0.735,uv=None,sq=0.84):
    M=dict(M); M['robe']=M[cl]; o,_=kid.robe(M,[(0,0,z0),(0,0.002,z0-(z0-z1)*0.33),(0.002,0.002,z0-(z0-z1)*0.66),(0.004,0,z1)],rad,fold=fold,nf=nf,blow=blow,sq=sq,stripes=uv or 26); return o
def legs(M,cl,cuff,r,gap=0.070,shoe='sneaker',col='shoe',sole='sole',sock=None,out=0.2):
    for s in(-1,1):
        p=catmull([(s*gap*0.9,0,0.40),(s*gap*1.02,-0.004,0.25),(s*gap*1.08,0.006,0.10)],16); z=p[:,2]; n=int((z>cuff).sum()); t=np.linspace(0,1,n); tube('trs',p[:n],np.interp(t,np.linspace(0,1,len(r)),r)*(1+0.02*np.sin(t*30)),M[cl],28); tube('shin',p[max(0,n-4):],0.034,M['skin'],18); a=p[-1]
        if sock: tube('sock',[a+V3(0,0,-0.02),a+V3(0,0,0.075)],0.044,M[sock],20)
        e=empty('sh'); K=[]
        if shoe in('sneaker','boot'):
            K+=[sphere('up',0.058,M[col],(0,-0.030,-0.052),32,(0.92,1.62,0.86)),sphere('toe',0.050,M['toe'] if 'toe' in M else M[col],(0,-0.082,-0.062),28,(1.0,1.0,0.72)),tube('sol',[(0,0,-0.106),(0,0,-0.080)],0.060,M[sole],36)]; K[-1].scale=(0.95,1.62,1); K[-1].location=(0,-0.032,0)
            if shoe=='boot': K+=[tube('shaft',[(0,0.006,-0.06),(0,0.008,0.075)],[0.050,0.056],M[col],26),tube('lip',[(0,0.008,0.066),(0,0.008,0.082)],0.060,M[sole],26)]
            else:
                for y in(-0.045,-0.028,-0.011): K.append(tube('lace',[(-0.024,y,-0.006+y*0.35),(0,y-0.004,0.003+y*0.35),(0.024,y,-0.006+y*0.35)],0.0052,M[sole],8))
        else: K.append(kid.sandal(M))
        parent(K,e); kid.place(e,a,(0,0,1),(s*out,-1,0))
HANG=lambda s:[(s*0.112,0.004,0.640),(s*0.200,0.016,0.520),(s*0.222,-0.020,0.425),(s*0.220,-0.058,0.350)]
HIP=lambda s:[(s*0.112,0.004,0.640),(s*0.245,0.030,0.545),(s*0.262,-0.010,0.455),(s*0.182,-0.062,0.425)]
UP=lambda s:[(s*0.112,0.004,0.640),(s*0.225,-0.020,0.575),(s*0.285,-0.050,0.655),(s*0.300,-0.075,0.760)]
FWD=lambda s:[(s*0.112,0.004,0.640),(s*0.210,-0.010,0.535),(s*0.195,-0.110,0.500),(s*0.130,-0.185,0.530)]
def flat(p,n,sv): return p
def b_saif(M):
    o=torso(M,'shirt',0.375,[0.066,0.140,0.150,0.150,0.162],0.03); torso(M,'shorts',0.27,[0.12,0.150,0.160,0.176],0.05,z0=0.42); tube('col',[(0,0,0.715),(0,0,0.742)],0.074,M['shorts'],28)
    legs(M,'shorts',0.30,(0.080,0.090),shoe='sneaker',sock='white2'); arm(M,HANG(-1),'shirt',(0.060,0.062,0.066,0.070),0.52,'grip',1); arm(M,HIP(1),'shirt',(0.060,0.062,0.066,0.070),0.45,'grip',-1,palm=(-0.3,0.2,-1),dir_=(-0.7,-0.2,-0.5))
    import cairosvg; q=quad('num',-0.055,-0.07,0.055,0.07,M['num'],Matrix.Translation((0,-0.142,0.560)),0) if False else None
    b=sphere('ball',0.105,M['ball'],(-0.30,-0.20,0.105),260)
    n=len(b.data.vertices); P_=np.array([v.co for v in b.data.vertices]); nn=P_/np.linalg.norm(P_,axis=1,keepdims=True); g=(1+5**.5)/2; ic=np.array([(0,a,b_*g) for a in(-1,1) for b_ in(-1,1)]+[(a,b_*g,0) for a in(-1,1) for b_ in(-1,1)]+[(b_*g,0,a) for a in(-1,1) for b_ in(-1,1)],float); ic/=np.linalg.norm(ic,axis=1,keepdims=True); rot=np.array(Euler((0.5,0.3,0.2)).to_matrix()); ic=ic@rot.T
    b.data.materials.append(M['black']); 
    for f in b.data.polygons: c=np.mean([nn[i] for i in f.vertices],0); f.material_index=int((ic@c).max()>0.935)
    pl=surf('plst',np.array([[on_leg(x,z) for z in np.linspace(0.205,0.232,4)] for x in np.linspace(-0.5,0.9,10)]),M['plaster']); solid(pl,0.004,1)
def on_leg(a,z): return V3(0.074+0.0365*math.sin(a),0.000-0.0365*math.cos(a),z)
def b_baneen(M):
    torso(M,'shirt',0.42,[0.066,0.138,0.148,0.150,0.150],0.02); tube('col',[(0,0,0.712),(0,0,0.745)],0.074,M['shirt'],28); torso(M,'denim',0.345,[0.150,0.158,0.164,0.166],0.02,z0=0.53); legs(M,'denim',0.165,(0.090,0.086,0.080,0.078)); legs_cuffs(M,'cuff',0.165,0.090)
    x=np.linspace(-1,1,12); z=np.linspace(0.51,0.625,8); bib=surf('bib',np.array([[(a*0.082,-0.130-0.012*(1-a*a)-0.010*(0.6-abs(h-0.56)*4),h) for h in z] for a in x]),M['denim']); solid(bib,0.010,1); pk=surf('pkt',np.array([[(a*0.045,-0.152-0.006*(1-a*a),h) for h in np.linspace(0.52,0.585,6)] for a in x]),M['cuff']); solid(pk,0.007,1)
    for s in(-1,1): tube('stp',catmull([(s*0.074,-0.140,0.615),(s*0.082,-0.112,0.690),(s*0.080,-0.030,0.722),(s*0.066,0.090,0.670),(s*0.04,0.130,0.55)],10),0.017,M['denim'],12,sx=0.45); lathe('bt',[(1e-4,0),(0.013,0),(0.013,0.005),(1e-4,0.006)],M['btn'],20,loc=(s*0.070,-0.150,0.606)).rotation_euler=(math.pi/2,0,0)
    arm(M,UP(-1),'shirt',(0.058,0.060,0.062,0.050),None,'open',1,palm=(0.1,-1,0)); arm(M,FWD(1),'shirt',(0.058,0.060,0.058,0.050),None,'grip',-1,palm=(-0.8,0.3,0)); bk=box('book',(0.135,0.034,0.175),M['acc'],0.006,loc=(0.075,-0.215,0.530)); bk.rotation_euler=(-0.15,0.12,0.15); pg=box('page',(0.128,0.026,0.180),M['white2'],0.002,loc=(0.077,-0.215,0.532)); pg.rotation_euler=bk.rotation_euler; st=sphere('star',0.026,M['btn'],(0.066,-0.236,0.545),20,(1,0.25,1))
def legs_cuffs(M,m,z,r,gap=0.070):
    for s in(-1,1): tube('cuf',[(s*gap*1.06,0.004,z-0.004),(s*gap*1.05,0.003,z+0.028)],r,M[m],28)
def b_karrar(M):
    torso(M,'shirt',0.40,[0.060,0.118,0.126,0.124,0.116],0.03,uv=30); legs(M,'trs',0.200,(0.074,0.082,0.080,0.070),0.060,'boot','leather','sole'); legs_cuffs(M,'trs',0.198,0.066,0.060); torso(M,'trs',0.335,[0.132,0.137,0.139],0.005,z0=0.45); a_=np.linspace(0,2*np.pi,70); tube('belt',np.stack([np.sin(a_)*0.128,-np.cos(a_)*0.128*0.84,np.full(70,0.446)],-1),0.013,M['leather'],10)
    for s in(-1,1): tube('sus',catmull([(s*0.066,-0.112,0.425),(s*0.074,-0.116,0.56),(s*0.066,-0.085,0.685),(s*0.055,0.02,0.722),(s*0.03,0.112,0.60),(s*0.02,0.118,0.44)],10),0.014,M['leather'],10,sx=0.4); tube('clr',catmull([(s*0.008,-0.082,0.690),(s*0.048,-0.090,0.690),(s*0.068,-0.045,0.722),(s*0.066,0.02,0.738)],6),0.019,M['shirt'],12,sx=0.5)
    for s in(-1,1): o=sphere('bowt',0.030,M['acc3'],(s*0.030,-0.108,0.690),20,(1.1,0.5,0.75)); o.rotation_euler=(0,s*-0.3,0)
    sphere('bowk',0.013,M['acc3'],(0,-0.118,0.690),16)
    g=arm(M,UP(-1),'shirt',(0.050,0.048,0.048,0.042),None,'grip',1,palm=(0.1,-1,0)); arm(M,HANG(1),'shirt',(0.050,0.048,0.048,0.042),None,'grip',-1)
    c=V3(-0.40,-0.02,1.32); W_,H_=0.155,0.205; A=[c+V3(0,0,H_),c+V3(W_,0.01,0.03),c+V3(0,0,-H_),c+V3(-W_,0.01,0.03)]; m=c+V3(0,-0.012,0.03)
    for i,k in enumerate(('kr','ky','kr','ky')): o=mesh('kite',[A[i],A[(i+1)%4],m],[(0,1,2)],M[k],smooth=False); solid(o,0.004,0)
    tube('ks',[A[0],m,A[2]],0.005,M['leather'],8); tube('ks',[A[1],m,A[3]],0.005,M['leather'],8); T_=catmull([A[2],A[2]+V3(0.05,0,-0.09),A[2]+V3(-0.02,0,-0.17),A[2]+V3(0.05,0,-0.25)],10); tube('kt',T_,0.003,M['white2'],6)
    for i in(8,18,28):
        for s in(-1,1): o=sphere('kb',0.018,M['kr' if i!=18 else 'ky'],T_[i]+V3(s*0.017,0,0),12,(1.1,0.35,0.7)); o.rotation_euler=(0,s*0.4,0)
    tube('str',catmull([m,(m+g)/2+V3(-0.03,-0.01,-0.03),g+V3(0,-0.03,0)],10),0.0022,M['white2'],6)
def b_dania(M):
    torso(M,'coat',0.265,[0.070,0.142,0.160,0.176,0.196,0.226],0.055,7,(0.018,0,0)); legs(M,'tights',0.02,(0.040,0.040),0.064,'boot','boot','sole'); tube('col',catmull([(-0.085,-0.055,0.705),(0,-0.095,0.690),(0.085,-0.055,0.705),(0.080,0.045,0.735),(0,0.085,0.745),(-0.080,0.045,0.735),(-0.085,-0.055,0.705)],8),0.030,M['coat'],16)
    hd=sphere('hood',0.125,M['coat'],(0,0.120,0.690),32,(1.0,0.62,0.85))
    for z in(0.60,0.525,0.45): lathe('bt',[(1e-4,0),(0.019,0),(0.020,0.006),(1e-4,0.010)],M['btn'],24,loc=(0.0,-0.140-0.012*(0.60-z)/0.075,z)).rotation_euler=(math.pi/2,0,0)
    for s in(-1,1): o=box('pock',(0.075,0.016,0.060),M['coat2'],0.008,loc=(s*0.090,-0.150,0.415)); o.rotation_euler=(0.10,0,s*0.55)
    g=arm(M,UP(1),'coat',(0.060,0.062,0.066,0.072),None,'grip',-1,palm=(-0.1,-1,0)); arm(M,HANG(-1),'coat',(0.060,0.062,0.066,0.072),None,'open',1)
    c=V3(0.40,0.05,1.40); b=sphere('bal',0.150,M['bal'],c,48,(0.92,0.92,1.08)); tube('knt',[c+V3(0,0,-0.160),c+V3(0,0,-0.182)],[0.006,0.018],M['bal'],14); tube('str',catmull([c+V3(0,0,-0.18),c+V3(0.02,-0.03,-0.36),g+V3(0,-0.03,0.02),g+V3(0.02,-0.03,-0.12)],10),0.0024,M['white2'],6)
def b_ari(M):
    torso(M,'shirt',0.42,[0.062,0.138,0.148,0.146,0.140],0.02,uv=20); 
    for s in(-1,1):
        p=catmull([(s*0.050,0,0.43),(s*0.110,0.0,0.32),(s*0.112,0.0,0.20),(s*0.078,0.004,0.112)],14); t=np.linspace(0,1,len(p)); tube('shw',p,np.interp(t,[0,.3,.65,.9,1],[0.110,0.128,0.118,0.062,0.050])*(1+0.05*np.sin(t*26)),M['trs'],40)
    legs(M,'trs',0.12,(0.03,0.03),0.072,'sandal')
    for i,(z,r_) in enumerate(((0.415,0.142),(0.450,0.148),(0.485,0.144))): a=np.linspace(0,2*np.pi,80); tube('sash',np.stack([np.sin(a)*r_,-np.cos(a)*r_*0.86,z+0.010*np.sin(a+i*2)],-1),0.027*(1+0.12*np.sin(a*6+i*2)),M['acc'],16,uvs=(12,2))
    # open waistcoat
    zz=np.linspace(0.455,0.700,16); W=np.interp(zz,[0.455,0.52,0.62,0.67,0.70],[0.150,0.156,0.154,0.128,0.092]); R=[]
    for z,w in zip(zz,W): op=0.30+0.10*S(0.60,0.70,z); a=np.concatenate([np.linspace(op,np.pi,36),np.linspace(-np.pi+0.02,-op,36)]); R.append(np.stack([np.sin(a)*w*1.03,-np.cos(a)*w*0.90,np.full(72,z)],-1))
    R=np.array(R); solid(surf('vst',R,M['vest']),0.012,1)
    for e in(0,-1): tube('trm',R[:,e]+V3(0,-0.008,0),0.007,M['trim'],10)
    arm(M,HIP(-1),'shirt',(0.056,0.060,0.064,0.072),None,'grip',1,palm=(0.3,0.2,-1),dir_=(0.7,-0.2,-0.5)); a=[(0.112,0.004,0.640),(0.225,-0.010,0.530),(0.270,-0.080,0.520),(0.300,-0.135,0.560)]; g=arm(M,a,'shirt',(0.056,0.060,0.064,0.072),None,'grip',-1,palm=(-0.3,-1,0),dir_=(0.05,-0.15,0.6)); tube('stk',catmull([(g[0]+0.01,g[1]-0.03,0.0),(g[0],g[1]-0.03,0.60),(g[0]-0.005,g[1]-0.03,0.98),(g[0]+0.05,g[1]-0.03,1.07),(g[0]+0.11,g[1]-0.03,1.02)],12),0.0135,M['wood'],14)
def b_mustafa(M):
    torso(M,'shirt',0.36,[0.076,0.172,0.196,0.206,0.200],0.02,uv=24,sq=0.90); legs(M,'trs',0.150,(0.104,0.104,0.094,0.086),0.086,'boot','leather','sole'); legs_cuffs(M,'trs',0.148,0.086,0.086); torso(M,'trs',0.325,[0.198,0.196,0.186],0.02,z0=0.42,sq=0.9)
    x=np.linspace(-1,1,16); z=np.linspace(0.235,0.640,22); wd=lambda h:0.085+0.075*(1-S(0.50,0.60,h)); dep=lambda h:np.interp(h,[0.235,0.33,0.45,0.55,0.64],[0.205,0.204,0.198,0.186,0.158]); ap=surf('apr',np.array([[(math.sin(a*wd(h)/dep(h)*1.1)*dep(h)*1.06,-math.cos(a*wd(h)/dep(h)*1.1)*dep(h)*0.98,h) for h in z] for a in x]),M['apron']); solid(ap,0.010,1)
    o=box('apk',(0.125,0.018,0.075),M['leather'],0.008,loc=(0.0,-0.208,0.375)); 
    for i,(xx,mm) in enumerate(((-0.035,'brass'),(0.0,'acc'),(0.034,'brass'))): tube('tl',[(xx,-0.218,0.385),(xx,-0.222,0.450+0.012*i)],0.0085,M[mm],10)
    for s in(-1,1): tube('stp',catmull([(s*0.076,-0.158,0.632),(s*0.092,-0.120,0.700),(s*0.080,-0.01,0.735),(s*0.05,0.14,0.68)],10),0.012,M['leather'],10,sx=0.5)
    P1=lambda s:[(s*0.140,0.004,0.625),(s*0.255,0.0,0.525),(s*0.270,-0.085,0.480),(s*0.225,-0.170,0.510)]; P2=lambda s:[(s*0.140,0.004,0.625),(s*0.265,-0.010,0.560),(s*0.310,-0.050,0.650),(s*0.318,-0.080,0.755)]
    g=arm(M,P2(-1),'shirt',(0.068,0.066,0.064,0.062),0.60,'grip',1,palm=(0.1,-1,0),glove='glove'); arm(M,P1(1),'shirt',(0.068,0.066,0.064,0.062),0.60,'grip',-1,palm=(-0.4,-1,0.2),glove='glove')
    e=empty('wr'); K=[tube('wh',[(0,0,-0.10),(0,0,0.13)],0.0135,M['steel'],14,sx=0.6)]; a=np.linspace(-0.9,np.pi+0.9,30); K.append(tube('wj',np.stack([0.036*np.cos(a+np.pi),np.zeros(30),0.168+0.036*np.sin(a+np.pi)],-1),0.0155,M['steel'],14)); parent(K,e); e.location=g+V3(0,-0.030,0.0); e.rotation_euler=(0,-0.25,0); e.scale=(1.15,)*3
# -------- the six
def stripes(a,b,n=8,v=True): return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80">'+f'<rect width="80" height="80" fill="{a}"/>'+''.join(f'<rect {"x" if v else "y"}="{i*80/n}" {"width" if v else "height"}="{40/n}" {"height" if v else "width"}="80" fill="{b}"/>' for i in range(n))+'</svg>'
PLAID='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80"><rect width="80" height="80" fill="#8a7455"/><g fill="#5d4a36" opacity=".6"><rect width="80" height="14" y="8"/><rect width="80" height="14" y="48"/><rect width="14" height="80" x="8"/><rect width="14" height="80" x="48"/></g><g stroke="#d8b878" stroke-width="2"><path d="M0 35H80M0 75H80M35 0V80M75 0V80"/></g></svg>'
FLOR='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80"><rect width="80" height="80" fill="#b5342c"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#f2c14a"/><circle cx="{x}" cy="{y}" r="2.6" fill="#1f5b57"/>' for x,y in((20,20),(60,60)))+''.join(f'<path d="M{x} {y-7}l6 7-6 7-6-7z" fill="#f4e6cd"/>' for x,y in((60,20),(20,60)))+'</svg>'
C={
 'saif':dict(R=(0.236,0.226,0.232),jaw=0.05,sq=0.90,chin=0.0,skin='#a96a42',hair='#17100e',H=h_saif,B=b_saif,eye=1,brow=(22,0.72,'#17100e',4),nose=(1.25,0.9,0.85),mouth='grin',ear=1.15,h=1.0,sc=0.90,yaw=6,fx=dict(browi=-6,browy=-6)),
 'baneen':dict(R=(0.250,0.236,0.226),jaw=0.10,sq=1.0,chin=0.0,skin='#8f5836',hair='#20130f',H=h_baneen,B=b_baneen,eye=2,esc=0.95,brow=(14,0.72,'#20130f',-2),nose=(1.1,0.8,0.75),mouth='smile',lash=1,glasses='#e8b13a',h=0.95,sc=0.90,yaw=-4,fx=dict(browi=4,browy=-8)),
 'karrar':dict(R=(0.200,0.214,0.262),jaw=-0.04,sq=0.95,chin=0.16,skin='#e0ab82',hair='#5a3a24',H=h_karrar,B=b_karrar,eye=1,esc=0.86,brow=(17,0.80,'#4a2e1c',2),nose=(1.05,1.75,1.25,-0.008),mouth='smile',ear=1.25,h=1.10,sc=0.90,yaw=-3,fx=dict(browi=10,browy=-4)),
 'dania':dict(R=(0.248,0.232,0.218),jaw=0.16,sq=1.0,chin=0.10,skin='#efc09c',hair='#14100f',H=h_dania,B=b_dania,eye=4,esc=1.05,brow=(12,0.66,'#1c1412',10),nose=(0.72,0.6,0.62),mouth='oh',lash=0,h=0.90,sc=0.96,yaw=5,fx=dict(gy=-0.35,gx=0.35,browi=8,browy=-6)),
 'ari':dict(R=(0.232,0.226,0.242),jaw=0.0,sq=0.86,chin=0.10,skin='#e2a57c',hair='#9c4a22',H=h_ari,B=b_ari,eye=2,esc=0.88,iris=('#2f5b3c','#4f8a55','#a9cf86'),brow=(22,0.95,'#7a3818',-2),nose=(0.95,1.2,1.0),mouth='smile',freckles=1,h=1.02,sc=0.88,yaw=6,fx=dict(browi=-8,browy=0)),
 'mustafa':dict(R=(0.292,0.250,0.222),jaw=0.20,sq=0.95,chin=0.0,skin='#d1936a',hair='#38231a',H=h_mustafa,B=b_mustafa,eye=3,esc=0.80,brow=(24,0.76,'#38231a',-6),nose=(1.55,1.25,1.2),mouth='grin',h=0.95,sc=0.92,yaw=-5,fx=dict(gx=0.10,browi=6,browy=-12)),
}
def mats(who):
    c=C[who]; import re
    def svg(**q):
        q['ew']=q.get('ew',104)*c.get('esc',1); q['eh']=q.get('eh',128)*c.get('esc',1); s=_svg(**q); s=re.sub(r'<path d="M\d+,630 l10,-15"[^>]*/><path d="M\d+,630 l10,-15"[^>]*/>','',s)
        for a,b in zip(('#4a2412','#7d4520','#c98240'),c.get('iris',())): s=s.replace(a,b)
        x=''; g=np.random.default_rng(3)
        if c.get('freckles'): x+=''.join(f'<circle cx="{500+m*g.uniform(58,170):.0f}" cy="{g.uniform(590,645):.0f}" r="{g.uniform(3.2,5.8):.1f}" fill="#8f4722" opacity=".75"/>' for m in(-1,1) for _ in range(10))
        if c.get('lash'): x+=''.join(f'<path d="M{500+m*(88+q["ew"]*0.5*a):.0f},{520-q["eh"]*b:.0f} l{m*dx},{dy}" stroke="#2a1510" stroke-width="8" stroke-linecap="round"/>' for m in(-1,1) for a,b,dx,dy in((0.86,0.36,17,-15),(1.02,0.20,21,-8)))
        if who=='saif': x+='<rect x="487" y="631" width="13" height="19" rx="3" fill="#4a1214"/>'      # the missing milk tooth
        return s.replace('</svg>',x+'</svg>')
    face.face_svg=svg; face.eye={1:faces.e1,2:faces.e2,3:faces.e3,4:faces.e4}[c['eye']]; face.brow=faces.brow(*c['brow'])
    M=kid.mats('uneasy'); sk=srgb(c['skin']); P(M['skin']).inputs['Base Color'].default_value=sk
    for n in M['face'].node_tree.nodes:
        if n.type=='MIX': n.inputs[6].default_value=sk
    dk=lambda h,f:'#'+''.join('%02x'%int(int(h[i:i+2],16)*f) for i in(1,3,5)); faces.SK=dk(c['skin'],0.96); M['skin2']=pbr('skin2',dk(c['skin'],0.80),0.5); P(M['hair']).inputs['Base Color'].default_value=srgb(c['hair'])
    fp=f'{HERE}/film/face_c_{who}.png'; face.png(dict(gx=c['fx'].get('gx',0.05),gy=c['fx'].get('gy',0),mouth=c['mouth'],brows=(c['fx']['browi'],-c['fx']['browi']),browy=c['fx']['browy']),fp,1400); M['faceimg'].image=D.images.load(fp)
    M.update(white2=cloth('white2','#efe8da'),black=shiny('black','#1b1a1d'),sole=pbr('sole','#e9e2d3',0.6),btn=shiny('btn','#f2c14a'),brass=shiny('brass','#d69a3c'),steel=shiny('steel','#b9c4cf'),wood=pbr('wood','#7a4f2c',0.6,bump=(60,0.3,0.004,4)))
    if who=='saif': M.update(shirt=svgtex('c_saif',stripes('#1f8a5b','#177049',4),0.7),shorts=cloth('shorts','#f1ede2'),shoe=shiny('shoe','#e2502f'),ball=shiny('ball','#f5f1e8',0.35),plaster=cloth('plaster','#e8c79a'))
    if who=='baneen': M.update(shirt=svgtex('c_ban',stripes('#f6d35b','#f3ecd9',6,False)),denim=cloth('denim','#3b5f8f',bump=420),cuff=cloth('cuff','#7f9fc4',bump=420),shoe=shiny('shoe','#d8455f'),acc=cloth('acc','#d8455f'))
    if who=='karrar': M.update(shirt=svgtex('c_kar',stripes('#e9e3d2','#a9bccb',8)),trs=cloth('trs','#5b4a3a'),acc=svgtex('c_pl',PLAID),acc3=shiny('acc3','#7d2430',0.5),sole=pbr('sole2','#2b211b',0.7),kr=cloth('kr','#d6402f'),ky=cloth('ky','#f3bd3d'))
    if who=='dania': M.update(coat=pbr('coat','#c9262f',0.34,coat=0.6,coatr=0.2),coat2=pbr('coat2','#a81c26',0.34,coat=0.6,coatr=0.2),tights=cloth('tights','#2c2a3a'),boot=shiny('boot','#f0b429'),sole=pbr('sole3','#d08f1a',0.5),acc=shiny('accd','#ffffff'),bal=pbr('bal','#3f8fd6',0.12,coat=1,coatr=0.05))
    if who=='ari': M.update(shirt=cloth('shirta','#efe7d4'),trs=cloth('trsa','#6d7348'),acc=svgtex('c_flo',FLOR),acc2=cloth('acc2','#7d2a22'),vest=cloth('vesta','#8a4b27',sheen=0.6),trim=pbr('trim','#e2b04a',0.45,coat=0.4))
    if who=='mustafa': M.update(shirt=svgtex('c_mus',stripes('#e98a3a','#f4ead6',5,False)),trs=cloth('trsm','#39455c'),apron=pbr('apron','#8d6a45',0.6,bump=(120,0.3,0.004,4)),glove=cloth('glove','#d9b14a'),glass=pbr('glass','#8fdcec',0.35,coat=0.5,coatr=0.25,emit='#6fc3d6',estr=0.25),acc=shiny('accm','#d6402f'),sole=pbr('sole4','#2b211b',0.7))
    return M,c
def build(who):
    M,c=mats(who); SH.update(R=c['R'],jaw=c['jaw'],sq=c['sq'],chin=c['chin']); kid.RX,kid.RY,kid.RZ=c['R']; b=set(D.objects); K=head(M,c)+c['H'](M)
    if c.get('glasses'):
        m=shiny('gl',c['glasses'],0.25); cs=[]
        for s in(-1,1):
            q=on(s*0.285,-0.115,1.0)+V3(s*0.004,-0.024,0); a=np.linspace(0,2*np.pi,41); r=0.059; y=s*0.2; K.append(tube('rim',np.stack([q[0]+r*np.cos(a)*math.cos(y),q[1]+r*np.cos(a)*math.sin(y),q[2]+r*np.sin(a)],-1),0.0078,m,12)); cs.append(q); K.append(tube('tmp',catmull([q+V3(s*r*0.98,0.014,0.010),on(s*0.98,0.0,1.05),on(s*1.45,0.02,1.04)],8),0.006,m,10))
        K.append(tube('brg',catmull([cs[0]+V3(0.054,-0.008,0.02),(cs[0]+cs[1])/2+V3(0,-0.014,0.034),cs[1]+V3(-0.054,-0.008,0.02)],8),0.007,m,10))
    hd=empty('hd'); parent(K,hd); hd.scale=(c['sc'],)*3; low=-shape(V3(0,0,-1)[None])[0][2]; hd.location=(0,-0.012,0.715+low*c['sc']); hd.rotation_euler=(0,0,math.radians(c['yaw'])); tube('neck',[(0,0,0.68),(0,-0.004,0.80)],0.052,M['skin'],20); c['B'](M)
    root=empty('root'); 
    for o in set(D.objects)-b:
        if o.parent is None and o is not root: o.parent=root
    root.scale=(1,1,c['h']) if False else (c['h'],)*3; root.location=(-0.03,0,0); root.rotation_euler=(0,0,math.radians(-3)); return root
if __name__=='__main__':
    import film, figures_scene as a_scene; from film import cam_at,setcam,fast,dry,fit_border,LENS,FPS
    who=arg('who','saif'); reset(); build(who); 
    class B: pass
    dry({'skin':D.materials['skin'],'face':D.materials['face']}); a_scene.lights(); i=16; t=i/FPS; x,y,z,sh=cam_at(t); cam=setcam((x,y,z),LENS,sh); s=setup(1080,1920,8,bounces=2); fast(s,8); fit_border(s,cam,[o for o in D.objects if o.type=='MESH']); render_exr(f'film/cast_{who}.exr')
