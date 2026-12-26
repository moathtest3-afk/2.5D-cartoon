"""سما وگمر ونخل بعيد وضباب والوحش والنفس وسعف قدّام وتوهج وألوان"""
from lib import *; import cv2; from extra import noise
W,H=1080,1920; f32=np.float32; O='safir'; cv2.setNumThreads(2); B=arg('b','b')
def C4(p): return np.maximum(read_exr(p)['Combined'].astype(f32),0)
def fit(p): return cv2.resize(p,(W,H),interpolation=cv2.INTER_CUBIC) if p.shape[1]!=W else p
def zoom(im,k,cx=.5,cy=.42,dx=0,dy=0,b=cv2.BORDER_REPLICATE): return cv2.warpAffine(im,f32([[k,0,cx*W*(1-k)+dx],[0,k,cy*H*(1-k)+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=b)
over=lambda a,b:a[...,:3]+b*(1-np.clip(a[...,3:],0,1))
import safir as Z
def mouth(t):
    p=Z.pose(t); off=Vector((-.010*p['roll'],-.30*p['lean'],.035*p['br']-.06*p['lean'])); w=Z.PV+off+Z.Rm(p)@(Z.HC+Vector((0,-.43,-.368))*Z.K-Z.PV); L=Vector(Z.CAM['loc']); f=(Vector(Z.CAM['tg'])-L).normalized(); r=f.cross(Vector((0,0,1))).normalized(); u=r.cross(f); q=w-L; h=18/Z.CAM['lens']*q.dot(f); return .5+q.dot(r)/h*.5*H/W,.5-q.dot(u)/h*.5
class Comp:
    def __init__(s):
        s.far=cv2.GaussianBlur(fit(C4(f'{O}/far.exr')),(0,0),3.2); s.near=cv2.GaussianBlur(fit(C4(f'{O}/near.exr')),(0,0),1.7); s.fg=cv2.GaussianBlur(fit(C4(f'{O}/fg.exr')),(0,0),8)
        y,x=np.mgrid[0:H,0:W].astype(f32); s.u=x/W; s.v=y/H; u,v=s.u,s.v; s.mc=(.27,.205); s.mr=mr=np.hypot(u-s.mc[0],(v-s.mc[1])*H/W)
        m=cv2.cvtColor(cv2.imread('tex/moon.png',-1),cv2.COLOR_BGRA2RGBA).astype(f32)/255; q=m.shape[0]//12; m=cv2.copyMakeBorder(m,q,q,q,q,cv2.BORDER_CONSTANT,value=(0,0,0,0)); D_=int(2*.235*W*7/6); m=cv2.GaussianBlur(cv2.resize(m,(D_,D_),interpolation=cv2.INTER_AREA),(0,0),1.8); mm=cv2.warpAffine(m,f32([[1,0,s.mc[0]*W-D_/2],[0,1,s.mc[1]*H-D_/2]]),(W,H))
        sky=np.array([.008,.022,.050],f32)*(1-v[...,None])+np.array([.035,.080,.125],f32)*v[...,None]*1.4+np.array([.20,.33,.42],f32)*(.75*np.exp(-(mr/.42)**1.3))[...,None]; r=np.random.default_rng(5); st=np.zeros((H,W),f32)
        for _ in range(150): cv2.circle(st,(int(r.uniform(0,W)),int(r.uniform(0,H*.6))),1,float(r.uniform(.05,.45)),-1,cv2.LINE_AA)
        sky+=(st*np.clip((mr-.35)*2,0,1))[...,None]; s.sky=sky*(1-mm[...,3:])+mm[...,:3]**1.5*np.array([1.9,1.86,1.62],f32)*mm[...,3:]
        s.n1=noise(H,W+500,6,3,6,.58).astype(f32); s.n3=noise(H,W+600,9,5,6,.62).astype(f32); s.n2=noise(H,W+600,5,3,6,.6).astype(f32); s.gr=[np.random.default_rng(100+i).normal(0,.0065,(H,W,1)).astype(f32) for i in range(4)]; s.vig=(1-.60*np.clip(np.hypot(u-.5,(v-.44)*.9)-.36,0,1)**1.2*2).clip(.16,1)[...,None]
        g=np.random.default_rng(7); s.du=[(g.uniform(0,1),g.uniform(.1,1),g.uniform(.8,2.4) if g.random()<.88 else g.uniform(6,13),g.uniform(.2,.9),g.uniform(0,6.28),g.uniform(-.03,.01)) for _ in range(70)]
        s.puff=[(.02+.085*k+g.uniform(-.02,.02),g.uniform(-.5,.5),g.uniform(0,500)) for k in range(23)]
    def beast(s,i):
        b=np.maximum(cv2.resize(C4(f'{O}/{B}_{i:03d}.exr'),(W,H),interpolation=cv2.INTER_CUBIC),0); b=np.maximum(b*1.45-cv2.GaussianBlur(b,(0,0),1.7)*.45,0); b[...,3]=np.minimum(b[...,3],1); return b
    def frame(s,i):
        t=i/24; e=t/3; e=e*e*(3-2*e)*.6+e*.4; u,v=s.u,s.v; b=s.beast(i); b=zoom(b,1+.085*e)
        ox=int(30+t*22); band=np.clip((s.n1[:,ox:ox+W]-.50)*3,0,1)*np.exp(-((v-.20)/.13)**2); sky=s.sky*(1-.62*band[...,None])+np.array([.08,.12,.155],f32)*(band*np.exp(-(s.mr/.5)**2))[...,None]
        f=over(zoom(s.far,1+.018*e),sky); ox=int(50+t*30); n=s.n1[:,ox:ox+W]
        def fog(f,a,y0,w,col): m=(a*np.clip((v-y0)/w,0,1)*(.45+.95*np.clip(n*1.6-.4,0,1)))[...,None].clip(0,.95); return f*(1-m)+np.array(col,f32)*(1+1.3*np.exp(-(s.mr/.55)**2))[...,None]*m
        f=fog(f,.72,.28,.34,(.055,.095,.135)); f=over(zoom(s.near,1+.04*e),f); f=fog(f,.45,.40,.42,(.048,.082,.115)); bg=f
        # هالة الگمر على حافة الوحش
        lw=cv2.resize(cv2.GaussianBlur(cv2.resize(bg*(1-b[...,3:]),(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9),(W,H)); f=over(b,bg)+lw*b[...,3:]*.16
        # بخار الصفير من الحلگ
        pf=np.zeros((H//4,W//4),f32); U,V_=s.u[::4,::4]*W/4,s.v[::4,::4]*H/4
        for t0,a,q in s.puff:
            g=t-t0
            if 0<g<1.6:
                d=1-math.exp(-2.2*g); m=mouth(t0); c=(m[0]-.17*d+.05*a*d, m[1]+.030*d-.075*g*g*.55+.02*a*d); sx,sy=1.6+13*d**1.1,1.4+9*d**1.1; pf+=.105*math.exp(-1.7*g)*min(1,g*9)*np.exp(-((U-c[0]*W/4)**2/(2*sx*sx)+(V_-c[1]*H/4)**2/(2*sy*sy))).astype(f32)
        w1=s.n1[::4,::4][:,30:30+W//4]-.5; w2=s.n2[::4,::4][:,60:60+W//4]-.5; pf=cv2.remap(pf,(np.mgrid[0:H//4,0:W//4][1]+w1*26).astype(f32),(np.mgrid[0:H//4,0:W//4][0]+w2*26).astype(f32),cv2.INTER_LINEAR)
        ox=int(260-t*70); pf=cv2.resize(pf,(W,H),interpolation=cv2.INTER_CUBIC)*np.clip(s.n3[:,ox:ox+W]*4.2-1.6,0,1.4); f=f*(1-.4*np.clip(pf,0,1)[...,None])+np.array([.46,.58,.70],f32)*pf[...,None]*.8
        f=fog(f,.50,.72,.30,(.050,.085,.118))
        du=np.zeros((H,W,3),f32)
        for px,py,r,a,ph,vy in s.du: X=(px+.014*math.sin(1.4*t+ph)+.012*t)*W; Y=((py+vy*t)%1)*H; a_=a*(.55 if r<4 else .05)*(.7+.3*math.sin(4*t+ph)); cv2.circle(du,(int(X*16),int(Y*16)),int(r*16),tuple(float(c*a_) for c in(.55,.70,.85)),-1,cv2.LINE_AA,4)
        f=f+cv2.GaussianBlur(du,(0,0),1.1); f=over(zoom(s.fg,1+.17*e,dx=6*math.sin(1.7*t),dy=5*math.sin(1.3*t+1)),f)
        g=cv2.resize(np.minimum(np.maximum(f-.75,0),4),(W//4,H//4),interpolation=cv2.INTER_AREA); f=f+cv2.resize(cv2.GaussianBlur(g,(0,0),1.3)*.22+cv2.GaussianBlur(g,(0,0),5)*.20+cv2.GaussianBlur(g,(0,0),16)*.20,(W,H),interpolation=cv2.INTER_CUBIC); f=f*s.vig
        k=1.012; f=zoom(f,k,dx=2.2*math.sin(1.9*t)+1.2*math.sin(4.1*t),dy=2*math.sin(2.3*t+1))
        return (np.clip(agx(f*1.18,1.22,1.16)+s.gr[i%4],0,1)[...,::-1]*255+.5).astype(np.uint8)
if __name__=='__main__':
    t0=time.time(); c=Comp(); F=range(72) if arg('F','all')=='all' else [int(x) for x in arg('F','').split(',')]
    for i in F: cv2.imwrite(f'{O}/f_{i:03d}.jpg',c.frame(i),[1,95])
    print('TOTAL comp',round(time.time()-t0,1))
