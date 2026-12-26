"""دوال مساعدة: مفاتيح حركة، ضباب، گمر"""
import numpy as np,cv2
def ks(t,K):
    """smooth keys: eased between poses"""
    if t<=K[0][0]: return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b: u=(t-a)/(b-a); u=u*u*u*(u*(6*u-15)+10); return x+(y-x)*u
    return K[-1][1]
def noise(h,w,seed,base=2,oct=5,fall=0.6):
    g=np.random.default_rng(seed); n=np.zeros((h,w),np.float32)
    for o in range(oct): k=base*2**o; n+=cv2.resize(g.random((k*2,k+1)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*fall**o
    return (n-n.min())/(n.max()-n.min())
def moon_png(p):
    r=np.random.default_rng(11); n=1024; y,x=np.mgrid[0:n,0:n]/n*2-1; rr=np.hypot(x,y); f=np.zeros((n,n),np.float32)
    for o in range(6): k=2**(o+2); f+=cv2.resize(r.random((k,k)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)*0.55**o
    f=(f-f.min())/(f.max()-f.min()); m=0.78+0.34*np.clip((f-0.42)*2.2,-0.6,0.6)
    for i in range(70):
        cx,cy=r.uniform(-0.8,0.8,2); q=r.uniform(0.015,0.085); d=np.hypot(x-cx,y-cy)/q; m+=0.10*np.exp(-((d-1)/0.16)**2)-0.07*np.exp(-(d/0.8)**4)
    m*=np.sqrt(np.clip(1-rr**2*0.55,0,1)); a=np.clip((1-rr)*n/3,0,1); im=np.dstack([m*1.0,m*0.965,m*0.86,a]); cv2.imwrite(p,(np.clip(im,0,1)*255).astype(np.uint8))
