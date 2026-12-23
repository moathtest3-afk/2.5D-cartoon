from lib import *; import cv2
def noise(h,w,seed,base=2,oct=5,fall=0.6):
    g=np.random.default_rng(seed); n=np.zeros((h,w),np.float32)
    for o in range(oct): k=base*2**o; n+=cv2.resize(g.random((k*2,k+1)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*fall**o
    return (n-n.min())/(n.max()-n.min())
def comp(src,dst,moonc=(0.545,0.300),moonr=0.192,cam=(0,-3.45,0.5)):
    R=read_exr(src); rgba=R['Combined'].astype(np.float32); c,a=rgba[...,:3],np.clip(rgba[...,3:],0,1); h,w=a.shape[:2]; e_=cv2.GaussianBlur(cv2.dilate(((a[...,0]>0.02)&(a[...,0]<0.98)).astype(np.float32),np.ones((5,5))),(0,0),1.6*w/1080)[...,None]*(np.arange(h)<0.47*h).astype(np.float32)[:,None,None]; bl=cv2.GaussianBlur(np.concatenate([c,a],-1),(0,0),2.0*w/1080); c=c*(1-e_)+bl[...,:3]*e_; a=a*(1-e_)+bl[...,3:]*e_; y,x=np.mgrid[0:h,0:w].astype(np.float32); u=(x+0.5)/w; v=(y+0.5)/h; as_=h/w
    mr=np.hypot(u-moonc[0],(v-moonc[1])*as_)
    # ---- sky: gradient, moon, torn cloud
    m=cv2.cvtColor(cv2.imread(f'{HERE}/tex/moon.png',cv2.IMREAD_UNCHANGED),cv2.COLOR_BGRA2RGBA).astype(np.float32)/255; q_=m.shape[0]//12; m=cv2.copyMakeBorder(m,q_,q_,q_,q_,cv2.BORDER_CONSTANT,value=(0,0,0,0)); D_=int(2*moonr*w*7/6); m=cv2.resize(m,(D_,D_),interpolation=cv2.INTER_AREA); m=cv2.GaussianBlur(m,(0,0),1.6*w/1080)
    sky=np.array([0.010,0.028,0.066],np.float32)*(1-v[...,None])+np.array([0.035,0.090,0.150],np.float32)*v[...,None]*1.7; sky=sky+np.array([0.30,0.46,0.56],np.float32)*(1.05*np.exp(-(mr/0.33)**1.4))[...,None]
    x0,y0=int(moonc[0]*w-D_/2),int(moonc[1]*h-D_/2); yy0,yy1=max(0,y0),min(h,y0+D_); xx0,xx1=max(0,x0),min(w,x0+D_); mm=m[yy0-y0:yy1-y0,xx0-x0:xx1-x0]; sky[yy0:yy1,xx0:xx1]=sky[yy0:yy1,xx0:xx1]*(1-mm[...,3:])+mm[...,:3]**1.6*np.array([3.1,3.0,2.62],np.float32)*mm[...,3:]
    n1=noise(h,w,8,2,6,0.58); band=np.clip((n1-0.50)*3.2,0,1)*np.exp(-((v-0.13)/0.16)**2); sky=sky*(1-0.62*band[...,None])+np.array([0.10,0.16,0.21],np.float32)*(band*np.exp(-(mr/0.62)**2))[...,None]
    f=c+sky*(1-a)
    # ---- moonlight streaming round the silhouettes
    s=max(1,w//270); src_=np.minimum(sky,2.2)*(1-a)*np.exp(-(mr/0.42)**2)[...,None]; sm=cv2.resize(src_,(w//s,h//s),interpolation=cv2.INTER_AREA); acc=np.zeros_like(sm); cx,cy=moonc[0]*w/s,moonc[1]*h/s; wt=1.0; tot=0
    for i in range(56):
        q=1+0.026*i; A=np.float32([[q,0,cx*(1-q)],[0,q,cy*(1-q)]]); acc+=cv2.warpAffine(sm,A,(sm.shape[1],sm.shape[0]),flags=cv2.INTER_LINEAR)*wt; tot+=wt; wt*=0.962
    ray=cv2.resize(cv2.GaussianBlur(acc/tot,(0,0),1.6),(w,h),interpolation=cv2.INTER_CUBIC); f+=ray*np.array([0.66,0.86,1.0],np.float32)*(0.18+0.55*np.clip((0.62-v)/0.35,0,1)[...,None])*(1-0.35*a)
    # ---- dust in the lantern light
    g=np.random.default_rng(5); du=np.zeros_like(f)
    for i in range(95):
        near=i<58; px,py=(g.normal(0.31,0.17),g.normal(0.74,0.12)) if near else (g.uniform(0,1),g.uniform(0.25,0.95)); r=(g.uniform(0.7,2.0) if g.random()<0.8 else g.uniform(4,9))*w/1080; b=g.uniform(0.25,1.1)*(1 if r<3*w/1080 else 0.10); col=(1.0,0.60,0.24) if near else (0.45,0.62,0.80)
        cv2.circle(du,(int(px*w*16),int(py*h*16)),int(max(r,0.6)*16),tuple(float(q*b) for q in col),-1,cv2.LINE_AA,4)
    f+=cv2.GaussianBlur(du,(0,0),0.8*w/1080+0.2)
    b=cv2.resize(np.minimum(np.maximum(f-0.80,0),5),(w//2,h//2),interpolation=cv2.INTER_AREA); B=sum(cv2.GaussianBlur(b,(0,0),k_*w/1080)*q for k_,q in((4,0.26),(16,0.18),(58,0.17))); f+=cv2.resize(B,(w,h),interpolation=cv2.INTER_LINEAR)
    f*=(1-0.62*np.clip(np.hypot((u-0.5)*1.0,(v-0.55)*0.95)-0.36,0,1)**1.25*2.0).clip(0.2,1)[...,None]
    o=agx(f*1.30,1.20,1.24); gr=np.random.default_rng(1).normal(0,0.0055,(h,w,1)).astype(np.float32); o=np.clip(o+gr,0,1); cv2.imwrite(dst,(o[...,::-1]*255+0.5).astype(np.uint8)); return o
if __name__=='__main__': comp(sys.argv[1],sys.argv[2])
