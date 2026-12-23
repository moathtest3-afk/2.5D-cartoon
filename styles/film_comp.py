"""Put the layers together: sky, creature, street (camera moved over it), hand, cat, hero, dust, glow, grade"""
from lib import *; import cv2, ctypes, film, glob
from film import FPS,N,LENS,PL,cam_at,sm,HT,BST
W,H=1080,1920; f32=np.float32; lib_=ctypes.CDLL(f'{HERE}/warp.so'); pf=np.ctypeslib.ndpointer(np.float32,flags='C'); lib_.warp.argtypes=[pf,pf,ctypes.c_int,ctypes.c_int]+[ctypes.c_float]*5+[pf,pf,ctypes.c_int,ctypes.c_int]
from act import key,perf,TB
LK=LENS/36.0
def C4(p): return np.ascontiguousarray(read_exr(p)['Combined'].astype(f32))
def over(dst,src): return src[...,:3]+dst*(1-src[...,3:])
def noise(h,w,seed,base=2,oct=5,fall=0.6):
    g=np.random.default_rng(seed); n=np.zeros((h,w),f32)
    for o in range(oct): k=base*2**o; n+=cv2.resize(g.random((k*2,k+1)).astype(f32),(w,h),interpolation=cv2.INTER_CUBIC)*fall**o
    return (n-n.min())/(n.max()-n.min())
class Comp:
    def __init__(s):
        s.p0=C4('film/plate0.exr'); s.p1=C4('film/plate1.exr'); g=read_exr('film/geo.exr'); pos=g['Position'][...,:3].astype(f32); a=g['Combined'][...,3]; h,w=a.shape
        y,x=np.mgrid[0:h,0:w].astype(f32); k=PL['lens']/36*h; cx,cy,cz=PL['loc']; dx=(x+0.5-w/2)/k; dz=-(y+0.5-h/2)/k+PL['shift']*36/PL['lens']; bad=(a<0.5)|(pos[...,1]-cy<0.1)      # open air: hang the mist on a far sheet
        far=np.stack([cx+dx*15.4,np.full_like(dx,cy+15.4),cz+dz*15.4],-1); s.pos=np.ascontiguousarray(np.where(bad[...,None],far,pos).astype(f32))
        s.beast={(o,g_):s.longer(C4(film.beast_state(o,g_))) for o,g_ in BST}; s.hand={L:[C4(f'film/hand_{L}{i}.exr') for i in range(len(HT))] for L in 'bf'}
        m=cv2.cvtColor(cv2.imread(f'{HERE}/tex/moon.png',cv2.IMREAD_UNCHANGED),cv2.COLOR_BGRA2RGBA).astype(f32)/255; q=m.shape[0]//12; m=cv2.copyMakeBorder(m,q,q,q,q,cv2.BORDER_CONSTANT,value=(0,0,0,0)); D_=int(2*0.192*W*7/6); s.moon=cv2.GaussianBlur(cv2.resize(m,(D_,D_),interpolation=cv2.INTER_AREA),(0,0),1.6); s.n1=noise(H,W+400,8,2,6,0.58)
        s.y,s.x=np.mgrid[0:H,0:W].astype(f32); s.u=(s.x+0.5)/W; s.v=(s.y+0.5)/H; g=np.random.default_rng(5); s.du=[(g.normal(0.31,0.17),g.normal(0.72,0.13),1,g) if i<58 else (g.uniform(0,1),g.uniform(0.2,0.95),0,g) for i in range(95)]; s.dr=[(g.uniform(0.7,2.0) if g.random()<0.8 else g.uniform(4,9),g.uniform(0.25,1.1),g.uniform(0,6.28),g.uniform(0.004,0.016),g.uniform(-0.010,0.004)) for _ in s.du]
        g=np.random.default_rng(12); s.fall=[(g.uniform(1.10,1.72),g.uniform(2.9,3.3),4.45+g.uniform(-0.05,0.1),g.uniform(-0.25,0.10),g.uniform(-0.9,0.1),2.44+0.055*g.integers(0,4)+g.uniform(0,0.05),g.uniform(0.9,2.6)) for _ in range(90)]
        s.gr=[np.random.default_rng(100+i).normal(0,0.0055,(H,W,1)).astype(f32) for i in range(4)]; s.vig=(1-0.62*np.clip(np.hypot(s.u-0.5,(s.v-0.55)*0.95)-0.36,0,1)**1.25*2.0).clip(0.2,1)[...,None].astype(f32)
        a_=[((-1.62,3.2,4.9),(1.62,4.4,4.55),0.42),((-1.62,5.4,4.9),(1.62,3.4,4.6),0.34),((-1.62,7.4,4.6),(1.62,8.0,4.6),0.3),((-1.62,8.6,4.2),(1.62,6.6,4.3),0.25)]; s.wires=[]
        for a,b,sg in a_: t=np.linspace(0,1,60)[:,None]; p=np.array(a)*(1-t)+np.array(b)*t; p[:,2]-=(sg*4*t*(1-t))[:,0]; s.wires.append(p)
    def longer(s,a):
        h=int(960*(1-0.38))-4; r=cv2.GaussianBlur(a[h-14:h].mean(0,keepdims=True),(0,0),7); a[h:]=r; k=np.linspace(0,1,40)[:,None,None].astype(f32); a[h-40:h]=a[h-40:h]*(1-k)+r*k; return a
    def proj(s,cam,p): d=p[...,1]-cam[1]; return W/2+(p[...,0]-cam[0])/d*LK*H-0.5,H/2-(p[...,2]-cam[2])/d*LK*H+cam[3]*H-0.5,d
    def plane(s,src,cam0,cam1,yp,scale=1.0,dz=0.0,bx=0):
        """slide / scale a flat layer shot from cam0 so it sits right for cam1; yp = its depth in the world"""
        d0,d1=yp-cam0[1],yp-cam1[1]; h,w=src.shape[:2]; r=d0/d1/scale; kk=LK*H; ax=W/2-0.5-(w/2-0.5)*r+(cam0[0]-cam1[0]+bx)/d1*kk; ay=H/2-0.5-(h/2-0.5)*r-(cam0[2]-cam1[2]+dz)/d1*kk+cam1[3]*H-cam0[3]*H*d0/d1
        return cv2.warpAffine(src,np.float32([[r,0,ax],[0,r,ay]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    def frame(s,i,kid=None,kcam=None,cat=None,caty=None):
        t=i/FPS; cam=cam_at(t); mid=(*PL['loc'],0.2875); u,v=s.u,s.v; T={}
        fl=max(0.0,perf(t)['fl'])
        # sky and moon stay put in the distance while the frame slides over them
        mx=0.5+0.0234*LK*H/W; my=0.5-(0.4477*LK-cam[3]); mr=np.hypot(u-mx,(v-my)*H/W); vv=np.clip(v+(cam[3]-0.285),0,1)[...,None]; sky=np.array([0.010,0.028,0.066],f32)*(1-vv)+np.array([0.035,0.090,0.150],f32)*vv*1.7; sky=sky+np.array([0.30,0.46,0.56],f32)*(1.05*np.exp(-(mr/0.33)**1.4))[...,None]
        D_=s.moon.shape[0]; M_=np.float32([[1,0,mx*W-D_/2],[0,1,my*H-D_/2]]); mm=cv2.warpAffine(s.moon,M_,(W,H),flags=cv2.INTER_LINEAR); sky=sky*(1-mm[...,3:])+mm[...,:3]**1.6*np.array([3.1,3.0,2.62],f32)*mm[...,3:]
        ox=int(60+t*14); band=np.clip((s.n1[:,ox:ox+W]-0.50)*3.2,0,1)*np.exp(-((v-0.13)/0.16)**2); sky=sky*(1-0.62*band[...,None])+np.array([0.10,0.16,0.21],f32)*(band*np.exp(-(mr/0.62)**2))[...,None]
        # the thing: rises out of the mist, opens its eyes, then grins
        rz=key(t,[(1.18,-5.2),(1.92,0.14),(2.12,-0.04),(2.35,0.0)])+0.025*math.sin(2.4*t); tr=np.zeros((H,W,1),f32); be=None
        if t>1.1:
            op=key(t,[(1.96,0.0),(2.02,0.3),(2.08,0.65),(2.14,1.0),(3.02,1.0),(3.06,0.3),(3.10,0.0),(3.14,0.3),(3.20,1.0)],False); gn=key(t,[(2.70,0.0),(2.80,0.3),(2.90,0.65),(3.02,1.0)],False)
            def mixs(vals,x): 
                for (a,b) in zip(vals,vals[1:]):
                    if x<=b: return a,b,(x-a)/(b-a)
                return vals[-1],vals[-1],0
            if gn<=0: a,b,q=mixs([0,0.3,0.65,1],op); L=s.beast[(a,0)]*(1-q)+s.beast[(b,0)]*q
            elif op<1: L=s.beast[(1,1)].copy(); a,b,q=mixs([0,0.3,0.65,1],op); E=s.beast[(a,0)]*(1-q)+s.beast[(b,0)]*q; hh=int(0.372*960); mk=np.clip((hh-np.arange(960))/10+0.5,0,1).astype(f32)[:,None,None]; L=E*mk+L*(1-mk)
            else: a,b,q=mixs([0,0.3,0.65,1],gn); L=s.beast[(1,a)]*(1-q)+s.beast[(1,b)]*q
            ln=sm(3.76,4.75,t); be=s.plane(L,mid,cam,10.9-2.1*ln,scale=0.5,dz=rz-0.55*ln); be=cv2.GaussianBlur(be,(0,0),2.6)
        # the street, seen from where the camera is now
        q=film.sm(1.45,2.35,t); pl=s.p0*(1-q)+s.p1*q if q>0 else s.p0; out=np.empty((H,W,4),f32); zb=np.empty((H,W),f32); lib_.warp(np.ascontiguousarray(pl),s.pos,pl.shape[1],pl.shape[0],cam[0],cam[1],cam[2],LK*H,cam[3]*H,out,zb,W,H)
        miss=(zb>1e8)&(v>0.45); out[miss]=(0.012,0.014,0.020,1.0); d=np.minimum(zb,15.4); fd=3.28+(cam[1]+3.45)*-1; r=np.clip(np.abs(d-fd)/d*7.4,0,8); b1,b2=cv2.GaussianBlur(out,(0,0),1.5),cv2.GaussianBlur(out,(0,0),3.2); r=cv2.GaussianBlur(r,(0,0),2.0)[...,None]; w1=np.clip(r/2.4,0,1); w2=np.clip((r-2.4)/3.0,0,1); st=(out*(1-w1)+b1*w1)*(1-w2)+b2*w2
        f=sky if be is None else over(sky,be); clear=(1-st[...,3:])*(1 if be is None else (1-be[...,3:])); hk=max([j for j,q_ in enumerate(HT) if q_<=t+1e-3],default=-1)
        if hk>=0: hb=cv2.GaussianBlur(s.plane(s.hand['b'][hk],mid,cam,3.9),(0,0),1.5); f=over(f,hb); clear=clear*(1-hb[...,3:])
        dim=0.40+0.60*min(1,fl); near=np.exp(-((u-0.42)/0.30)**2-((v-0.80)/0.17)**2)[...,None]; st=np.concatenate([st[...,:3]*(1-near*(1-dim)*np.array([1.0,0.92,0.80],f32)),st[...,3:]],-1); f=over(f,st)
        # wires
        wl=np.zeros((H,W),f32)
        for p in s.wires:
            X,Y,dd=s.proj(cam,p); pts=(np.stack([X,Y],-1)*16).round().astype(np.int32); xm=np.clip(((X[1:]+X[:-1])/2).astype(int),0,W-1); ym=np.clip(((Y[1:]+Y[:-1])/2).astype(int),0,H-1); vis=zb[ym,xm]>(dd[1:]+dd[:-1])/2-0.12
            for j_ in np.flatnonzero(vis): cv2.line(wl,tuple(map(int,pts[j_])),tuple(map(int,pts[j_+1])),1.0,max(1,int(round(0.020/dd.mean()*LK*H))),cv2.LINE_AA,4)
        wl=cv2.GaussianBlur(wl,(0,0),1.7)[...,None]*0.80; f=f*(1-wl)+np.array([0.012,0.022,0.034],f32)*wl
        # moonlight streaming past the silhouettes
        S=4; sm_=cv2.resize(np.minimum(sky,2.2)*clear*np.exp(-(mr/0.42)**2)[...,None],(W//S,H//S),interpolation=cv2.INTER_AREA); acc=np.zeros_like(sm_); X0,Y0=mx*W/S,my*H/S; wt=1.0; tt=0
        for j in range(40): z=1+0.036*j; acc+=cv2.warpAffine(sm_,np.float32([[z,0,X0*(1-z)],[0,z,Y0*(1-z)]]),(W//S,H//S),flags=cv2.INTER_LINEAR)*wt; tt+=wt; wt*=0.945
        ray=cv2.resize(cv2.GaussianBlur(acc/tt,(0,0),1.6),(W,H),interpolation=cv2.INTER_CUBIC); f=f+ray*np.array([0.66,0.86,1.0],f32)*(0.18+0.55*np.clip((0.62-v)/0.35,0,1)[...,None])*(0.45+0.55*clear)
        # the hand, on twos, and the dust it knocks loose
        if hk>=0: f=over(f,cv2.GaussianBlur(s.plane(s.hand['f'][hk],mid,cam,3.05),(0,0),1.5))
        du=np.zeros((H,W,3),f32)
        for x0,y0,z0,vx,vz,t0,sz in s.fall:
            q_=t-t0
            if 0<q_<1.1: p=np.array([x0+vx*q_,y0-0.15*q_,z0+vz*q_-2.6*q_*q_]); X,Y,dd=s.proj(cam,p); 
            else: continue
            if p[2]>0.02: cv2.circle(du,(int(X*16),int(Y*16)),int(sz*16),tuple(float(c*(1-q_/1.1)*0.55) for c in(0.85,0.62,0.42)),-1,cv2.LINE_AA,4)
        if du.any(): f=f+cv2.GaussianBlur(du,(0,0),1.6)
        if cat is not None:
            X,Y,dd=s.proj(cam,np.array([film.cat_at(t)[0][0],caty+0.08,0.0])); q_=0.21/dd*LK*H; sh=np.zeros((H//4,W//4),f32); cv2.ellipse(sh,(int(X*4),int(Y*4)),(int(q_*4),int(q_*1.1)),0,0,360,1.0,-1,cv2.LINE_AA,4); sh=cv2.resize(cv2.GaussianBlur(sh,(0,0),max(1.0,q_*0.045)),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; f=f*(1-0.55*sh)
            d_=caty-cam[1]; rr=abs(d_-3.3)/d_*4.4; c_=cv2.GaussianBlur(cat,(0,0),max(0.3,rr)) if rr>0.4 else cat; mist=np.clip((caty-1.6)*0.075,0,0.42); c_=np.concatenate([c_[...,:3]*(1-mist)+np.array([0.34,0.17,0.075],f32)*mist*c_[...,3:],c_[...,3:]],-1); f=over(f,c_)
        if kid is not None: f=over(f,s.plane(kid,kcam,cam,-0.05) if kcam!=cam else kid)
        du=np.zeros((H,W,3),f32)
        for (px,py,nr,_),(rad,b,ph,ax,vy) in zip(s.du,s.dr): X=(px+ax*math.sin(1.7*t+ph))*W; Y=((py+vy*t)%1.0)*H; bb=b*(1 if rad<3 else 0.10)*(fl if nr else 1)*(0.75+0.25*math.sin(5*t+ph)); cv2.circle(du,(int(X*16),int(Y*16)),int(max(rad,0.6)*16),tuple(float(c*bb) for c in((1.0,0.60,0.24) if nr else (0.45,0.62,0.80))),-1,cv2.LINE_AA,4)
        f=f+cv2.GaussianBlur(du,(0,0),1.0)
        b=cv2.resize(np.minimum(np.maximum(f-0.80,0),5),(W//4,H//4),interpolation=cv2.INTER_AREA); B=cv2.GaussianBlur(b,(0,0),1.2)*0.26+cv2.GaussianBlur(b,(0,0),4)*0.18+cv2.GaussianBlur(b,(0,0),14.5)*0.17; f=f+cv2.resize(B,(W,H),interpolation=cv2.INTER_CUBIC); f=f*s.vig
        # a jolt when the claws land
        j=0.0
        for q_ in(2.45,2.505,2.56,2.615): 
            if t>=q_: j+=2.4*math.exp(-(t-q_)/0.07)*math.sin(70*(t-q_)+1)
        if abs(j)>0.15: f=cv2.warpAffine(f,np.float32([[1.004,0,-0.002*W+j*0.6],[0,1.004,-0.002*H+j]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        o=np.clip(agx(f*1.30,1.20,1.24)+s.gr[i%4],0,1); return (o[...,::-1]*255+0.5).astype(np.uint8)
if __name__=='__main__':
    c=Comp(); t0=time.time()
    for i in [int(x) for x in arg('F','0,24,48,72,95').split(',')]: cv2.imwrite(f'film/t_{i:03d}.jpg',c.frame(i),[1,93])
    print('sec/frame',round((time.time()-t0)/len(arg('F','0,24,48,72,95').split(',')),2))
