import cv2,numpy as np,sys
def finish(src,dst,bloom=.5,thr=.72,vig=.35,sat=1.08,con=1.06,grain=.012,W=None,size=None,tint=(1,1,1)):
    a=cv2.imread(src)[:,:,::-1].astype(np.float32)/255; h,w=a.shape[:2]
    b=np.clip(a-thr,0,1)/(1-thr); q=cv2.resize(b,(w//4,h//4),interpolation=cv2.INTER_AREA); g=sum(cv2.GaussianBlur(q,(0,0),s*w/1080/4)*k for s,k in((10,.5),(36,.35),(110,.3))); a=1-(1-a)*(1-np.clip(cv2.resize(g,(w,h))*bloom*np.array(tint),0,1))
    l=a@np.array([.3,.59,.11],np.float32); a=l[...,None]+(a-l[...,None])*sat; a=.5+(a-.5)*con
    y,x=np.mgrid[0:h,0:w]; d=((x/w-.5)**2*1.1+(y/h-.5)**2); a*=(1-vig*np.clip(d*2.1,0,1))[...,None]
    a+=np.random.default_rng(1).normal(0,grain,(h,w,1)); cv2.imwrite(dst,(np.clip(a,0,1)*255+.5).astype(np.uint8)[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,95])
if __name__=='__main__': finish(sys.argv[1],sys.argv[2],**{k:float(v) for k,v in(x.split('=') for x in sys.argv[3:])})
