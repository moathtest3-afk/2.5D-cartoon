import cv2,numpy as np,math
from lib import read_exr
f32=np.float32
def hexc(h): return np.array([int(h[i:i+2],16)/255 for i in(5,3,1)],f32)   # BGR
def load(p,W,H):
    R=read_exr(p); g=lambda k,i=cv2.INTER_LINEAR: cv2.resize(next(v for q,v in R.items() if q.replace(' ','').lower()==k).astype(f32),(W,H),interpolation=i)
    return dict(alb=g('diffusecolor')[...,:3][...,::-1],lit=g('diffusedirect')[...,:3].max(-1),idx=np.round(g('objectindex',0)).astype(int),nor=g('normal'),dep=g('depth',0),names=list(R))
def edges(nor,dep,w=1.6,kn=.35,kd=.03):
    dn=sum(np.abs(cv2.Sobel(nor[...,c],-1,1,0,ksize=3))+np.abs(cv2.Sobel(nor[...,c],-1,0,1,ksize=3)) for c in range(3))/8; d=np.log(np.clip(dep,.1,900)); dd=np.abs(cv2.Laplacian(d,-1,ksize=3)); e=np.maximum(np.clip((dn-kn)*6,0,1),np.clip((dd-kd)*30,0,1)); return cv2.GaussianBlur(cv2.dilate(e,np.ones((2,2))),(0,0),.7)*1.3
def paste(I,name,x,y,h,flip=False,tint=None,a=1,rot=0):
    """x = centre, y = bottom edge"""
    s=cv2.imread(f'art/{name}.png',-1); k=h/s.shape[0]; s=s.astype(f32)/255; s[...,:3]*=s[...,3:]; s=cv2.resize(s,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); s=np.clip(s,0,1)
    if flip: s=s[:,::-1]
    if rot: M=cv2.getRotationMatrix2D((s.shape[1]/2,s.shape[0]/2),rot,1); s=cv2.warpAffine(s,M,(s.shape[1],s.shape[0]))
    M=np.float32([[1,0,x-s.shape[1]/2],[0,1,y-s.shape[0]]]); L=cv2.warpAffine(s,M,(I.shape[1],I.shape[0])); al=L[...,3:]*a; c=L[...,:3]*a
    if tint is not None: c=c*(1-tint[1])+tint[0]*tint[1]*al
    I[:]=I*(1-al)+c; return al[...,0]
def noise(W,H,sx,sy,s): return cv2.resize(np.random.default_rng(s).random((max(2,int(H/sy)),max(2,int(W/sx))),dtype=f32),(W,H),interpolation=cv2.INTER_CUBIC)
