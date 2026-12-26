"""يكمّل الصور الوسطية لكل لقطات الوحش، على مستطيل الوحش وحده"""
import sys,os,json,time; src=open('../tools/rife_fill.py').read().rsplit('main()',1)[0]; __file__=os.path.abspath('../tools/rife_fill.py'); exec(src)
EX=os.environ.get('MON','mon')+'/ex'; T=json.load(open(os.environ.get('MON','mon')+'/track.json')); S=model(); t0=time.time(); n=0
enc=lambda c:np.sqrt(np.maximum(c,0)/(1+np.maximum(c,0))); dec=lambda e:(lambda q:q/(1-q))(np.minimum(e*e,.985))
def go(a,b):
    h,w=a.shape[:2]; p=lambda x:x.transpose(2,0,1)[None].astype(f32); return S.run(None,{'img0':p(a),'img1':p(b),'timestep':np.full((1,1,1,1),.5,f32)})[0][0].transpose(1,2,0)
P=lambda f:f'{EX}/m_{f:05d}.exr'; keep={}
def get(f):
    if f not in keep:
        for k in[k for k in keep if k<f-2]: del keep[k]
        keep[f]=load(P(f))
    return keep[f]
for a,b in T['info']['shots'][1:]:
    F=[f for f in range(a,b) if T['f'][str(f)]['parts']]
    for f in F[1:-1]:
        if os.path.exists(P(f)) or not(os.path.exists(P(f-1)) and os.path.exists(P(f+1))): continue
        X,Y=get(f-1),get(f+1); m=(X[...,3]+Y[...,3])>.004; H_,W_=m.shape
        if not m.any(): continue
        ys,xs=np.where(m.any(1))[0],np.where(m.any(0))[0]; g=lambda lo,hi,N:(lambda s:(max(0,min(lo-8,N-s)),s))(min(-(-(hi-lo+17)//64)*64,-(-N//64)*64)); y0,sh=g(ys[0],ys[-1],H_); x0,sw=g(xs[0],xs[-1],W_)
        c=lambda q:np.pad(q[y0:y0+sh,x0:x0+sw],((0,sh-min(sh,H_-y0)),(0,sw-min(sw,W_-x0)),(0,0)),mode='edge'); A_,B_=c(X),c(Y); r=np.dstack([dec(go(enc(A_[...,:3]),enc(B_[...,:3]))),go(np.repeat(A_[...,3:],3,2),np.repeat(B_[...,3:],3,2))[...,:1]])
        O=np.zeros_like(X); hh,ww=min(sh,H_-y0),min(sw,W_-x0); O[y0:y0+hh,x0:x0+ww]=r[:hh,:ww]; save(P(f)+'.tmp.exr',O); os.replace(P(f)+'.tmp.exr',P(f)); n+=1
print('filled',n,round(time.time()-t0))
