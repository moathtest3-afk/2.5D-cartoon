"""sky + creature + street with a slow push, dust, moon rays, glow, grade -> frames"""
from lib import *; import cv2; from figures_finish import noise
W,H=1080,1920; f32=np.float32; HZ=0.5+0.335
def C4(p): return read_exr(p)['Combined'].astype(f32)
class Comp:
    def __init__(s):
        s.pl=C4('beast_city/plate.exr'); a=s.pl[...,3]; e=cv2.GaussianBlur(cv2.dilate(((a>0.02)&(a<0.98)).astype(f32),np.ones((3,3))),(0,0),1.2)[...,None]*0.7; s.pl=s.pl*(1-e)+cv2.GaussianBlur(s.pl,(0,0),1.1)*e
        s.y,s.x=np.mgrid[0:H,0:W].astype(f32); s.u=(s.x+0.5)/W; s.v=(s.y+0.5)/H; u,v=s.u,s.v; s.mc=(0.5,0.235); mr=np.hypot(u-s.mc[0],(v-s.mc[1])*H/W); s.mr=mr
        m=cv2.cvtColor(cv2.imread(f'{HERE}/tex/moon.png',-1),cv2.COLOR_BGRA2RGBA).astype(f32)/255; q=m.shape[0]//12; m=cv2.copyMakeBorder(m,q,q,q,q,cv2.BORDER_CONSTANT,value=(0,0,0,0)); D_=int(2*0.33*W*7/6); m=cv2.GaussianBlur(cv2.resize(m,(D_,D_),interpolation=cv2.INTER_AREA),(0,0),1.6); mm=cv2.warpAffine(m,f32([[1,0,s.mc[0]*W-D_/2],[0,1,s.mc[1]*H-D_/2]]),(W,H))
        sky=np.array([0.010,0.028,0.066],f32)*(1-v[...,None])+np.array([0.035,0.090,0.150],f32)*v[...,None]*1.7+np.array([0.30,0.46,0.56],f32)*(0.80*np.exp(-(mr/0.42)**1.5))[...,None]; s.sky=sky*(1-mm[...,3:])+mm[...,:3]**1.6*np.array([2.5,2.42,2.12],f32)*mm[...,3:]; s.n1=noise(H,W+300,8,2,6,0.58)
        g=np.random.default_rng(5); s.du=[(g.uniform(0,1),g.uniform(0.25,1.0),g.uniform(0.7,2.2) if g.random()<0.85 else g.uniform(5,11),g.uniform(0.25,1.0),g.uniform(0,6.28),g.uniform(-0.035,-0.008),g.random()<0.6) for _ in range(80)]
        s.gr=[np.random.default_rng(100+i).normal(0,0.0055,(H,W,1)).astype(f32) for i in range(4)]; s.vig=(1-0.62*np.clip(np.hypot(u-0.5,(v-0.5)*0.85)-0.40,0,1)**1.25*2.0).clip(0.2,1)[...,None]
    def z(s,im,k,src=1.0): return cv2.warpAffine(im,f32([[k*src,0,0.5*W*(1-k)+0.5*(k*src-1)*0],[0,k*src,HZ*H*(1-k)]]),(W,H),flags=cv2.INTER_CUBIC if src>1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    def frame(s,i,b):
        t=i/24; e=t/3.0; e=e*e*(3-2*e); u,v=s.u,s.v; pl=s.z(s.pl,1+0.050*e); b=np.maximum(s.z(b,1+0.030*e,W/b.shape[1]),0); b[...,3]=np.minimum(b[...,3],1); b=cv2.GaussianBlur(b,(0,0),0.8)
        ox=int(40+t*16); band=np.clip((s.n1[:,ox:ox+W]-0.50)*3.2,0,1)*np.exp(-((v-0.16)/0.16)**2); sky=s.sky*(1-0.55*band[...,None])+np.array([0.10,0.16,0.21],f32)*(band*np.exp(-(s.mr/0.7)**2))[...,None]
        bg=b[...,:3]+sky*(1-b[...,3:]); f=pl[...,:3]+bg*(1-pl[...,3:]); clear=(1-pl[...,3:])*(1-b[...,3:])
        S=4; sm=cv2.resize(np.minimum(sky,2.0)*clear*np.exp(-(s.mr/0.48)**2)[...,None],(W//S,H//S),interpolation=cv2.INTER_AREA); acc=np.zeros_like(sm); cx,cy=s.mc[0]*W/S,s.mc[1]*H/S; wt=1.0; tot=0
        for j in range(40): q=1+0.036*j; acc+=cv2.warpAffine(sm,f32([[q,0,cx*(1-q)],[0,q,cy*(1-q)]]),(W//S,H//S))*wt; tot+=wt; wt*=0.945
        ray=cv2.resize(cv2.GaussianBlur(acc/tot,(0,0),1.6),(W,H),interpolation=cv2.INTER_CUBIC); f=f+ray*np.array([0.66,0.86,1.0],f32)*(0.10+0.34*np.clip((0.62-v)/0.35,0,1)[...,None])*(0.45+0.55*clear)
        du=np.zeros((H,W,3),f32)
        for px,py,r,a,ph,vy,warm in s.du: X=(px+0.012*math.sin(1.7*t+ph))*W; Y=((py+vy*t)%1.0)*H; a_=a*(1 if r<4 else 0.09)*(0.7+0.3*math.sin(5*t+ph)); cv2.circle(du,(int(X*16),int(Y*16)),int(r*16),tuple(float(c*a_) for c in((1.0,0.58,0.22) if warm else (0.45,0.62,0.80))),-1,cv2.LINE_AA,4)
        f=f+cv2.GaussianBlur(du,(0,0),1.0); g=cv2.resize(np.minimum(np.maximum(f-0.80,0),5),(W//4,H//4),interpolation=cv2.INTER_AREA); f=f+cv2.resize(cv2.GaussianBlur(g,(0,0),1.2)*0.24+cv2.GaussianBlur(g,(0,0),4)*0.17+cv2.GaussianBlur(g,(0,0),14.5)*0.16,(W,H),interpolation=cv2.INTER_CUBIC); f=f*s.vig
        return (np.clip(agx(f*1.30,1.20,1.24)+s.gr[i%4],0,1)[...,::-1]*255+0.5).astype(np.uint8)
if __name__=='__main__':
    c=Comp(); F=[int(x) for x in str(arg('F','0,45')).split(',')]
    for i in F: cv2.imwrite(f'beast_city/f_{i:03d}.jpg',c.frame(i,C4(f'beast_city/b_{i:03d}.exr')),[1,95])
