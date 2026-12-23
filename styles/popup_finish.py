from lib import *; import cv2
def comp(src,dst):
    f=read_exr(src)['Combined'][...,:3].astype(np.float32); h,w=f.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); u=(x+0.5)/w; v=(y+0.5)/h
    b=cv2.resize(np.minimum(np.maximum(f-0.95,0),7),(w//2,h//2),interpolation=cv2.INTER_AREA); B=sum(cv2.GaussianBlur(b,(0,0),k*w/1080)*q for k,q in((3,0.22),(13,0.15),(48,0.13))); f=f+cv2.resize(B,(w,h),interpolation=cv2.INTER_LINEAR)
    # lamp warmth from the upper left, cooler shade to the lower right, and a soft fall-off
    t=np.clip(0.5+0.62*((0.5-u)*0.8+(0.45-v)*0.55),0,1)[...,None]; f=f*(np.array([1.045,1.0,0.935],np.float32)*t+np.array([0.955,0.995,1.065],np.float32)*(1-t))
    f*=(1-0.62*np.clip(np.hypot((u-0.5)*1.02,(v-0.52)*0.92)-0.37,0,1)**1.25*2.0).clip(0.2,1)[...,None]
    g=np.random.default_rng(5)
    du=np.zeros_like(f)
    for i in range(46):
        r=(g.uniform(0.7,1.7) if g.random()<0.8 else g.uniform(4,8))*w/1080; cv2.circle(du,(int(g.uniform(0,1)*w*16),int(g.uniform(0.05,0.9)*h*16)),int(max(r,0.6)*16),tuple(float(q*g.uniform(0.15,0.6)*(1 if r<3*w/1080 else 0.09)) for q in(1.0,0.86,0.62)),-1,cv2.LINE_AA,4)
    f+=cv2.GaussianBlur(du,(0,0),0.7*w/1080+0.2)
    o=agx(f*1.42,1.27,1.20); o=np.clip(o+np.random.default_rng(1).normal(0,0.007,(h,w,1)).astype(np.float32),0,1); cv2.imwrite(dst,(o[...,::-1]*255+0.5).astype(np.uint8)); return o
if __name__=='__main__': comp(sys.argv[1],sys.argv[2])
