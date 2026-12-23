# يلگي الفريمات الوسطية اللي ما ينفع بيها الـoptical flow (غرض سريع) حتى تنرندر حقيقي: python3 x/refine.py <مشروع> [حد]
import sys,re,os,cv2,numpy as np; sys.path.insert(0,'/root/c25d/x'); from frames import Frames
R='/root/c25d/'+sys.argv[1]; T=float(sys.argv[2]) if len(sys.argv)>2 else 34; F=Frames(R); out=[]
for i,a,b in F.SL:
    ks=[k for k in range(a,b+1) if os.path.exists(R+'/br/%05d.png'%k)]
    for p,q in zip(ks,ks[1:]):
        if q-p<2: continue
        x,y=F.rd(R+'/br/%05d.png'%p),F.rd(R+'/br/%05d.png'%q); g=lambda i: cv2.cvtColor(i,cv2.COLOR_BGR2GRAY); f=F.dis.calc(g(x),g(y),None); r=F.dis.calc(g(y),g(x),None); h,w=x.shape[:2]; gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
        A=cv2.remap(x,gx-f[...,0]*.5,gy-f[...,1]*.5,1,borderMode=cv2.BORDER_REPLICATE); B=cv2.remap(y,gx-r[...,0]*.5,gy-r[...,1]*.5,1,borderMode=cv2.BORDER_REPLICATE); d=cv2.blur(g(cv2.absdiff(A,B)),(15,15))[20:-20,20:-20].max()
        if d>T: out+=[(k,int(d)) for k in range(p+1,q)]
print(len(out),file=sys.stderr); print(','.join(str(k) for k,_ in out)); print(out,file=sys.stderr)
