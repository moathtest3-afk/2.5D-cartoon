# مصدر الفريمات للتركيب: op (افتتاحية بلندر) ثم bl (إدخالات بلندر) ثم br+cl (لقطة من القصة مرندرة ببلندر + طبقة الشخصيات الحادة) ثم fr (three.js)
import cv2, numpy as np, os, json, subprocess, functools
class Frames:
    def __init__(s,R,bl=lambda f:None,W=1080,H=1920,op=36):
        s.R,s.bl,s.W,s.H=R,bl,W,H; s.SL=json.loads(subprocess.run(['node','/root/c25d/x/shotlist.mjs',R],capture_output=True,text=True,check=True).stdout); s.op=op if os.path.exists(R+'/op/00000.png') else 0; s.dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); s.C={}
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); q=((xx/W-.5)**2+((yy/H-.5)*.8)**2); s.vig=cv2.merge([np.clip(1-q*.42,0,1)]*3).astype(np.float32)
        x=np.linspace(0,1,256); k=.32; s.lut=(np.clip(x*(1-k)+k*x*x*(3-2*x),0,1)*255).astype(np.uint8)
    def rd(s,p):
        if p not in s.C:
            if len(s.C)>6: s.C.pop(next(iter(s.C)))
            s.C[p]=cv2.imread(p)
        return s.C[p]
    def up(s,im):                                   # تكبير ناعم + توهج + تباين + تعتيم أطراف
        im=cv2.resize(im,(s.W,s.H),interpolation=cv2.INTER_CUBIC); b=cv2.GaussianBlur(im,(0,0),1.6); im=cv2.addWeighted(im,1.35,b,-.35,0)
        q=cv2.resize(im,(s.W//4,s.H//4),interpolation=cv2.INTER_AREA); q=cv2.subtract(q,(196,196,196,0)); q=cv2.GaussianBlur(q,(0,0),9); im=cv2.LUT(im,s.lut); im=cv2.addWeighted(im,1,cv2.resize(q,(s.W,s.H)),1.1,0)
        h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); h[...,1]=cv2.multiply(h[...,1],1.02); im=cv2.cvtColor(h,cv2.COLOR_HSV2BGR); return cv2.multiply(im,s.vig,dtype=cv2.CV_8U)
    def mid(s,a,b,u):                               # فريم بين فريمين بالـoptical flow (الخلفية بلا شخصيات)
        if a is None or b is None: return a if b is None else b
        g=lambda i: cv2.cvtColor(i,cv2.COLOR_BGR2GRAY); f=s.dis.calc(g(a),g(b),None); r=s.dis.calc(g(b),g(a),None); h,w=a.shape[:2]; gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
        A=cv2.remap(a,gx-f[...,0]*u,gy-f[...,1]*u,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); B=cv2.remap(b,gx-r[...,0]*(1-u),gy-r[...,1]*(1-u),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return cv2.addWeighted(A,1-u,B,u,0)
    def br(s,f):
        p=lambda k: s.R+'/br/%05d.png'%k
        if os.path.exists(p(f)): return s.rd(p(f))
        sh=next(x for x in s.SL if x[1]<=f<=x[2]); a=next((k for k in range(f-1,max(sh[1]-1,f-4),-1) if os.path.exists(p(k))),None); b=next((k for k in range(f+1,min(sh[2]+1,f+4)) if os.path.exists(p(k))),None)
        if a is None or b is None: return None
        return s.mid(s.rd(p(a)),s.rd(p(b)),(f-a)/(b-a))
    def get(s,f):
        if f<s.op: return s.up(cv2.imread(s.R+'/op/%05d.png'%f))
        k=s.bl(f)
        if k is not None: return s.up(cv2.imread(s.R+'/bl/%05d.png'%k))
        b=s.br(f)
        if b is None: im=cv2.imread(s.R+'/fr2/f%05d.jpg'%f); return im if im.shape[0]==s.H else cv2.resize(im,(s.W,s.H))
        im=s.up(b); c=cv2.imread(s.R+'/cl/f%05d.png'%f,-1); a=cv2.merge([c[...,3]]*3); return cv2.add(cv2.multiply(im,255-a,scale=1/255),cv2.multiply(c[...,:3],a,scale=1/255))
