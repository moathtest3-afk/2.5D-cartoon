"""The Iraqi hero, six ways: a sailor boy of the old tales, shmagh round his neck.   python iraqi6.py who=q1..q6"""
import cast6 as c6; from cast6 import *; import heads
def fold(M,rows,m,r_,k,tail=None):
    """cloth wound round the head"""
    for i,(v0,am,ph) in enumerate(rows): a=np.linspace(0,2*np.pi,90); tk.append(tube('wrap',[on(x,v0+am*math.sin(x+ph),k-0.012*i) for x in a],r_*(1+0.09*np.sin(a*5+i*2)+0.05*np.sin(a*11+i))*(1-0.05*i),M[m],20,uvs=(6,1.1)))
    u,v,d=dirs(90,50); tk.append(mesh('crown',(shape(d)*np.where(d[...,2]>math.sin(rows[-1][0])-0.12,k-0.03,0.9)[...,None]*np.array([1,1,1.03])).reshape(-1,3),grid_faces(90,50),M[m],uv=np.stack([u*1.0,v*1.4],-1).reshape(-1,2)))
    if tail:
        s,l=tail; p=on(s*1.25,rows[0][0]+0.05,k+0.10); q=surf('wt',np.array([[p+V3(s*(0.012+0.05*t)+w*0.040*(1+0.5*t)*0.5,0.03*t+w*0.030*(1+0.5*t),-l*t+0.012*math.sin(6*t+w*2)) for w in np.linspace(-1,1,10)] for t in np.linspace(0,1,20)]),M[m],uvs=(2,0.8)); solid(q,0.008); tk.append(q); tk.append(sphere('kn',0.034,M[m],p,20,(1,0.8,1)))
tk=[]
def curl(M,drop=None,**k):
    e=heads.curls(M,**k)
    for o in list(e.children):
        if drop and o.name.startswith('c') and drop(np.array(o.matrix_basis.translation)): D.objects.remove(o)
    return [e]
def h1(M): tk.clear(); K=curl(M,drop=lambda p:p[2]>0.085,size=0.80,n=620,line=-0.10); fold(M,((0.50,0.05,0.4),(0.72,-0.10,1.2),(0.94,0.10,0.2),(1.16,-0.06,2.0)),'turb',0.062,1.22,(1,0.24)); return K+list(tk)
def h2(M):
    tk.clear(); bv=lambda x:0.52-0.40*(1-math.cos(x))/2; K=curl(M,drop=lambda p:abs(math.asin(max(-1,min(1,p[2]/kid.RZ/np.linalg.norm(p/np.array([kid.RX,kid.RY,kid.RZ])))))-bv(math.atan2(p[0]/kid.RX,-p[1]/kid.RY)))<0.17,size=0.95,n=760,vol=0.16,line=-0.06); a=np.linspace(0,2*np.pi,90); tk.append(tube('bandh',[on(x,bv(x),1.10) for x in a],0.036,M['turb'],16,uvs=(6,1)))
    p=on(1.35,bv(1.35),1.22); tk.append(sphere('kn',0.030,M['turb'],p,20))
    for j,(dx,l) in enumerate(((0.05,0.13),(0.085,0.10))): q=surf('be',np.array([[p+V3(dx*t+0.004*j,-0.012*w,-l*t+w*0.022*(1-0.2*t)+0.008*math.sin(6*t)) for w in np.linspace(-1,1,6)] for t in np.linspace(0,1,12)]),M['turb']); solid(q,0.008); tk.append(q)
    return K+list(tk)
def h3(M): tk.clear(); K=[scalp(M,0.55,-0.45,-0.05,0.05)]+[lock(M,(u*0.9,0.80),(u+0.10,0.42+0.05*math.sin(u*9)),0.034,1.03,1.09,0.04,tip=0.4) for u in np.linspace(-0.85,0.85,9)]+[lock(M,(s*u,0.5),(s*u,-0.12 if u<1.7 else -0.42),0.036,1.02,1.08,0.03) for s in(-1,1) for u in np.linspace(1.15,3.0,8)]; fold(M,((0.56,0.10,0.9),(0.76,-0.12,0.3),(0.96,0.09,1.6)),'shmagh',0.052,1.15,(-1,0.16)); return K+list(tk)
def drape(M,m,open_=0.86,ln=0.50):
    nu,nt=140,60; U=np.linspace(-np.pi,np.pi,nu); T=np.linspace(0,1,nt); Q=np.zeros((nu,nt,3))
    for i,u in enumerate(U):
        a=S(open_-0.12,open_+0.22,abs(u)); ve=0.50*(1-a)+0.10*a; L=ln*a*(1-0.12*math.cos(u*2))
        n1=int(nt*(1.0-0.55*a)) if a>0 else nt; n1=max(12,min(nt,n1))
        for j in range(nt):
            if j<n1: q=j/(n1-1); Q[i,j]=on(u,np.pi/2+(ve-np.pi/2)*q,1.10+0.02*math.sin(u*9)*q)
            else: q=(j-n1+1)/(nt-n1); b=on(u,ve,1.10); f=1+0.30*q**0.8+0.075*math.sin(u*10+1)*q; Q[i,j]=V3(b[0]*f*(1-0.10*q),b[1]*f+0.02*q,b[2]-L*q)
    o=surf('ghut',Q,M[m]); u_=o.data.uv_layers['uv'] if 'uv' in o.data.uv_layers else None
    n=len(o.data.loops); vi=np.empty(n,int); o.data.loops.foreach_get('vertex_index',vi); uv=np.stack([np.repeat(U*1.0,nt),np.tile(T*2.0,nu)],-1)
    if u_ and len(o.data.vertices)==nu*nt: u_.data.foreach_set('uv',uv[vi].reshape(-1).astype(np.float32))
    solid(o,0.009,1); return o
def h4(M):
    K=[scalp(M,0.50,-0.45,0.0,0.03)]+[lock(M,(u*0.8,0.80),(u+0.12,0.40+0.05*math.sin(u*8)),0.032,1.02,1.09,0.03,tip=0.4) for u in np.linspace(-0.55,0.55,7)]; K.append(drape(M,'shmagh'))
    for i,v in enumerate((0.74,0.89)): a=np.linspace(0,2*np.pi,90); K.append(tube('agal',[on(x,v+0.04*math.cos(x),1.145) for x in a],0.0215*(1+0.06*np.sin(a*46)),M['black'],14))
    return K
def h5(M): o=heroes.hair_allawi(M); return [o]
def h6(M): return [heads.tousled(M)]
# clothes
def sirwal(M,m,w=1.0):
    for s in(-1,1): p=catmull([(s*0.050,0,0.43),(s*0.108,0,0.32),(s*0.110,0,0.20),(s*0.078,0.004,0.112)],14); t=np.linspace(0,1,len(p)); tube('shw',p,np.interp(t,[0,.3,.65,.9,1],[0.110,0.126*w,0.116*w,0.060,0.050])*(1+0.05*np.sin(t*26)),M[m],40)
    legs(M,m,0.12,(0.03,0.03),0.072,'sandal')
def sash(M,m,s=1.0,end=True):
    for i,(z,r_) in enumerate(((0.415,0.142),(0.450,0.148),(0.485,0.144))): a=np.linspace(0,2*np.pi,80); tube('sash',np.stack([np.sin(a)*r_*s,-np.cos(a)*r_*0.86*s,z+0.010*np.sin(a+i*2)],-1),0.027*(1+0.12*np.sin(a*6+i*2)),M[m],16,uvs=(12,2))
    if end:
        for k,(x,l) in enumerate(((-0.075,0.17),(-0.045,0.13))): q=surf('se',np.array([[V3(x+w*0.022*(1+0.5*t),-0.150*s-0.018-0.012*k-0.006*math.sin(5*t),0.425-l*t) for w in np.linspace(-1,1,6)] for t in np.linspace(0,1,12)]),M[m],uvs=(1.5,0.6)); solid(q,0.008)
def vest(M,m,z0=0.455,wide=0.30,k=1.0):
    zz=np.linspace(z0,0.700,18); W=np.interp(zz,[0.30,0.455,0.52,0.62,0.67,0.70],[0.182,0.152,0.157,0.154,0.128,0.092])*k; R=[]
    for z,w in zip(zz,W): op=wide+0.10*S(0.60,0.70,z); a=np.concatenate([np.linspace(op,np.pi,36),np.linspace(-np.pi+0.02,-op,36)]); R.append(np.stack([np.sin(a)*w*1.03,-np.cos(a)*w*0.90,np.full(72,z)],-1))
    R=np.array(R); solid(surf('vst',R,M[m]),0.012,1)
    for e in(0,-1): tube('trm',R[:,e]+V3(0,-0.008,0),0.0072,M['trim'],10)
    tube('trm',R[0],0.0072,M['trim'],10)
def neck(M,n=2,m='shmagh'):
    Z=dict(M); Z['shmagh']=M[m]; T_=[([(0.10,0.085,0.00),(0.22,0.14,0.045),(0.36,0.12,-0.01),(0.52,0.17,0.075),(0.68,0.13,0.055)],(0.045,0.085,0.105,0.115,0.105)),([(0.085,0.10,-0.02),(0.18,0.20,-0.055),(0.30,0.24,-0.12),(0.43,0.22,-0.10)],(0.04,0.075,0.09,0.085))]; kid.scarf(Z,(0,0,0.712),T_[:n])
def knot(M,m='shmagh'):
    """worn close, a triangle on the chest"""
    Z=dict(M); Z['shmagh']=M[m]; kid.scarf(Z,(0,0,0.716),[]); q=surf('tri',np.array([[V3(x*0.135*(1-t)**0.75,-0.186-0.012*math.sin(t*3)+0.03*abs(x)*(1-t)+0.012*t,0.690-0.205*t+0.010*math.sin(x*6)) for x in np.linspace(-1,1,20)] for t in np.linspace(0,0.985,18)]),M[m],uvs=(0.75,0.85)); solid(q,0.009)
SL=(0.054,0.058,0.064,0.070)
LAN=dict(p=[(-0.112,0.006,0.640),(-0.215,-0.040,0.560),(-0.262,-0.128,0.640),(-0.272,-0.178,0.715)],d=(-0.03,-0.22,0.42))
def lantern(M,cl): g=arm(M,LAN['p'],cl,SL,None,'grip',1,palm=(0.05,-1,-0.1),dir_=LAN['d'])+V3(0,-0.030,0); kid.lantern(M,(g[0],g[1],g[2]-0.294*1.32+0.006),1.32,15.0,None,rot=0.5,flame=70)
def b1(M):
    torso(M,'shirt',0.42,[0.062,0.138,0.148,0.146,0.140],0.02); sirwal(M,'trs'); sash(M,'acc'); vest(M,'vest'); neck(M); arm(M,HIP(1),'shirt',SL,None,'grip',-1,palm=(-0.3,0.2,-1),dir_=(-0.7,-0.2,-0.5))
    g=arm(M,UP(-1),'shirt',SL,None,'grip',1,palm=(0.1,-1,0)); d=V3(-0.62,-0.30,0.36); d/=np.linalg.norm(d); g=g+V3(0,-0.03,0)
    for a,b,r_,m in((-0.11,0.0,0.021,'brass'),(-0.01,0.10,0.027,'leather'),(0.09,0.19,0.033,'brass'),(0.183,0.196,0.038,'brass'),(-0.122,-0.108,0.026,'brass')): tube('spy',[g+d*a,g+d*b],r_,M[m],28)
    tube('len',[g+d*0.194,g+d*0.199],0.031,M['glass'],28)
def b2(M):
    torso(M,'shirt',0.42,[0.062,0.138,0.148,0.146,0.140],0.02); sirwal(M,'trs',1.05); sash(M,'acc'); vest(M,'vest',wide=0.42); neck(M,2,'shm2'); arm(M,HANG(1),'shirt',SL,0.55,'grip',-1); lantern(M,'shirt')
def b3(M):
    torso(M,'robe3',0.165,[0.060,0.140,0.158,0.165,0.180,0.205,0.236],0.08,uv=26,blow=(0.028,0.006,0)); legs(M,'white',0.12,(0.056,0.056),0.070,'sandal'); vest(M,'vest',0.375,0.24,1.10); knot(M,'shm2'); arm(M,HANG(1),'robe3',(0.060,0.058,0.056,0.066),None,'grip',-1); lantern(M,'robe3')
def b4(M):
    torso(M,'robe3',0.165,[0.060,0.140,0.158,0.165,0.180,0.205,0.236],0.09,blow=(0.02,0.006,0)); legs(M,'white',0.12,(0.056,0.056),0.070,'sandal'); a=np.linspace(0,2*np.pi,70); tube('blt',np.stack([np.sin(a)*0.166,-np.cos(a)*0.166*0.84,np.full(70,0.455)],-1),0.018,M['leather'],14,sx=0.6); knot(M); arm(M,HIP(1),'robe3',SL,None,'grip',-1,palm=(-0.3,0.2,-1),dir_=(-0.7,-0.2,-0.5))
    g=arm(M,[(-0.112,0.004,0.640),(-0.225,-0.010,0.530),(-0.270,-0.080,0.520),(-0.300,-0.135,0.560)],'robe3',SL,None,'grip',1,palm=(0.3,-1,0),dir_=(-0.05,-0.15,0.6)); x,y=g[0],g[1]-0.03; tube('oar',[(x+0.02,y,0.26),(x-0.03,y,1.36)],0.0135,M['wood'],14)
    q=np.array([[V3(x+0.02+w*0.052*math.sin(math.pi*min(1,0.15+t*0.62))**0.6,y,0.30-0.30*t) for w in np.linspace(-1,1,8)] for t in np.linspace(0,1,14)]); solid(surf('bld',q,M['wood']),0.016,0)
def b5(M):
    torso(M,'shirt',0.42,[0.062,0.138,0.148,0.146,0.140],0.02); sirwal(M,'trs'); sash(M,'acc'); vest(M,'vest',wide=0.26); neck(M); arm(M,HANG(1),'shirt',SL,None,'grip',-1)
    g=arm(M,FWD(-1),'shirt',SL,None,'open',1,palm=(0,0.1,1),dir_=(0.25,-0.75,0.10)); c=g+V3(0.0,-0.015,0.050); boat(M,c)
def boat(M,c):
    """a little palm-wood belem"""
    t=np.linspace(-1,1,40); w=np.linspace(-1,1,14); Q=np.array([[V3(0.155*x,-0.046*y*(1-abs(x)**2.4),0.020*0-0.034*(1-y*y)*(1-abs(x)**3)+0.075*abs(x)**3.2) for y in w] for x in t]); o=surf('hull',Q,M['wood']); solid(o,0.008,0); m=tube('mst',[(0,0,-0.03),(0,0,0.20)],0.006,M['leather'],10); sl=surf('sail',np.array([[V3(-0.075*(1-v)*1.0+0.105*u*(1-v),-0.030*math.sin(math.pi*u)*(1-v)-0.004,0.03+0.165*v) for v in np.linspace(0,0.97,12)] for u in np.linspace(0,1.4,14)]),M['white2']); solid(sl,0.004,0); e=empty('boat'); parent([o,m,sl],e); e.location=c; e.rotation_euler=(0,-0.06,0.25)
def b6(M):
    torso(M,'shirt',0.435,[0.064,0.140,0.150,0.150,0.152],0.03); sirwal(M,'trs'); a=np.linspace(0,2*np.pi,70); tube('blt',np.stack([np.sin(a)*0.153,-np.cos(a)*0.153*0.86,np.full(70,0.44)],-1),0.030,M['leather'],14,sx=0.45); box('bkl',(0.058,0.014,0.052),M['brass'],0.006,loc=(0,-0.142,0.44)); tube('bag',catmull([(-0.088,-0.10,0.665),(0.0,-0.145,0.575),(0.105,-0.118,0.475),(0.150,-0.04,0.40)],10),0.012,M['leather'],10,sx=0.5); o=box('bg',(0.115,0.050,0.100),M['leather'],0.016,loc=(0.178,-0.045,0.355)); o.rotation_euler=(0,0.05,0.5); neck(M,2)
    arm(M,HIP(1),'shirt',SL,0.60,'grip',-1,palm=(-0.3,0.2,-1),dir_=(-0.7,-0.2,-0.5)); g=arm(M,UP(-1),'shirt',SL,0.55,'grip',1,palm=(0.1,-1,0)); g=g+V3(0,-0.03,0); tube('map',[g+V3(-0.125,0,-0.02),g+V3(0.110,0,0.03)],0.026,M['paper'],24); tube('rib',[g+V3(0.045,0,0.012),g+V3(0.062,0,0.016)],0.0285,M['acc'],24)
B_=dict(R=(0.246,0.232,0.238),jaw=0.0,sq=1.0,chin=0.0,skin='#c98a60',hair='#1a110e',eye=1,brow=(20,0.68,'#1a110e',6),nose=(0.95,0.9,0.85),mouth='smile',h=1.0,sc=0.90,yaw=4,fx=dict(browi=2,browy=-2))
C.update(q1={**B_,'H':h1,'B':b1,'mouth':'grin','fx':dict(browi=-5,browy=-6)},q2={**B_,'H':h2,'B':b2},q3={**B_,'H':h3,'B':b3},q4={**B_,'H':h4,'B':b4},q5={**B_,'H':h5,'B':b5,'mouth':'smile','fx':dict(browi=4,browy=-8)},q6={**B_,'H':h6,'B':b6,'mouth':'grin','fx':dict(browi=-7,browy=-2)})
base=c6.mats
COL=dict(q1=('#efe6d2','#2b3f63','#7d2430','#d9a032'),q2=('#f3ecdc','#e6dcc6','#1f6a63','#c2502c'),q3=('#efe6d2','#5b4432','#5a3726','#a8322a'),q4=('#c9b48a','#5b4432','#5a3726','#a8322a'),q5=('#e9e1cd','#7a3b2a','#23615f','#d9a032'),q6=('#e8dcc0','#5f4a35','#5a3726','#a8161e'))
def mats6(who):
    M,c=base(who); a,b,v,s=COL[who]; M.update(shirt=cloth('sh6',a),trs=cloth('tr6',b),vest=cloth('ve6',v,sheen=0.6),acc=cloth('ac6',s),trim=pbr('trim','#e2b04a',0.45,coat=0.4),turb=cloth('tu6','#f1e9d8' if who=='q1' else '#c2502c'),glass=pbr('glass','#8fdcec',0.2,coat=1),paper=cloth('paper','#e6cf9c'))
    M['robe3']=M['robe'] if who=='q3' else cloth('ro6',a)
    import cv2; im=cv2.imread(f'{HERE}/tex/shmagh.png'); g=im[...,2].astype(np.float32)*0.15+im[...,1]*0.45+im[...,0]*0.40; g=np.clip((g-35)*1.18,18,245).astype(np.uint8); cv2.imwrite(f'{HERE}/tex/shmagh_bw.png',np.dstack([g]*3)); m=cloth('shm2','#ffffff'); no,l=nodes(m); uv=no.new('ShaderNodeUVMap'); uv.uv_map='uv'; l.new(imgtex(m,f'{HERE}/tex/shmagh_bw.png',uv.outputs[0]).outputs[0],P(m).inputs['Base Color']); M['shm2']=m; return M,c
c6.mats=mats6
if __name__=='__main__':
    import film, figures_scene as a_scene; from film import cam_at,setcam,fast,dry,fit_border,LENS,FPS
    who=arg('who','q1'); reset(); c6.build(who); dry({'skin':D.materials['skin'],'face':D.materials['face']}); a_scene.lights(); i=16; t=i/FPS; x,y,z,sh=cam_at(t); cam=setcam((x,y,z),LENS,sh); s=setup(1080,1920,8,bounces=2); fast(s,8); fit_border(s,cam,[o for o in D.objects if o.type=='MESH']); render_exr(f'film/cast_{who}.exr')
