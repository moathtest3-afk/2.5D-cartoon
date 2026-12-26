"""يركّب الوحش (Cycles) على مشهد three.js: عمق لكل بكسل، ضباب بلون الخلفية، توهج العيون.   python3 safir_mix.py ex=DIR bg=DIR out=DIR W=1080 [F=..]"""
from lib import read_exr,agx,arg; import cv2,json,glob,os,sys,time,numpy as np
f32=np.float32; cv2.setNumThreads(1); W=arg('W',1080); H=W*16//9; EX=arg('ex',os.environ.get('MON','mon')+'/ex'); BG=arg('bg',os.environ.get('MON','mon')+'/bg'); OUT=arg('out',os.environ.get('MON','mon')+'/fr'); os.makedirs(OUT,exist_ok=True)
Fr=json.load(open(os.environ.get('MON','mon')+'/track.json'))['f']; EXPO={'hn':1.15,'hin':1.0,'hp':1.05,'hmd':1.05}
def ex(f):
    p=f'{EX}/m_{f:05d}.exr'
    if not os.path.exists(p): return None,None
    R=read_exr(p); c=np.maximum(R['Combined'].astype(f32),0); z=next((v for k,v in R.items() if k.split('.')[-1] in('Depth','Z')),None)
    if z is not None: z=z.astype(f32); z=z[...,0] if z.ndim==3 else z
    return c,z
def zmon(f):
    zs=[z for z in(ex(g)[1] for g in((f,) if ex(f)[1] is not None else (f-1,f+1))) if z is not None]
    if not zs: return None
    zs=[cv2.erode(np.where((z<=0)|(z>1e4),1e4,z),np.ones((3,3))) for z in zs]; return cv2.resize(np.minimum.reduce(zs),(W,H),interpolation=cv2.INTER_NEAREST)
def mix(f):
    bg=cv2.imread(f'{BG}/{f:05d}.jpg'); bg=(cv2.resize(bg,(W,H),interpolation=cv2.INTER_CUBIC) if bg.shape[1]!=W else bg).astype(f32)/255; c,_=ex(f)
    if c is None: return (bg*255).astype(np.uint8)
    if c.shape[1]!=W: c=np.maximum(cv2.resize(c,(W,H),interpolation=cv2.INTER_CUBIC),0); c=np.maximum(c*1.4-cv2.GaussianBlur(c,(0,0),1.6)*.4,0)
    a=np.minimum(c[...,3:],1); zp=cv2.imread(f'{BG}/{f:05d}.png')[...,::-1].astype(f32); zb=(zp[...,0]+zp[...,1]/255)/255*100
    if zb.shape[1]!=W: zb=cv2.resize(zb,(W,H),interpolation=cv2.INTER_NEAREST)
    zm=zmon(f); o=Fr[str(f)]; vis=cv2.GaussianBlur((zb>zm-(.10 if zb.max()>30 else .02)).astype(f32),(0,0),.8)[...,None] if zm is not None else 1.
    em=np.maximum(c[...,:3]-1.1,0)*vis; rgb=agx(c[...,:3]/np.maximum(a,1e-3)*EXPO[o['mood']]*(1.35 if o['shot'] in(17,18,49) else 1.15 if o['shot'] in(19,16,22) else 1),1.16,1.14)[...,::-1].astype(f32)
    q=cv2.resize(cv2.GaussianBlur(cv2.resize(bg,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),12),(W,H)); d=np.where(zm<1e3,zm,0) if zm is not None else 0; k=(1-np.exp(-np.maximum(d-3,0)*o['fog'][1]*1.5))[...,None] if o['mood'] in('hn','hp') else 0
    rgb=rgb*(1-k)+(q*.85)*k; m=a*vis; f_=bg*(1-m)+(rgb*.97+q*.05)*m
    if em.max()>0: e=cv2.resize(np.minimum(em[...,::-1],6),(W//4,H//4),interpolation=cv2.INTER_AREA); f_=f_+cv2.resize(cv2.GaussianBlur(e,(0,0),1.5)*.10+cv2.GaussianBlur(e,(0,0),6)*.12+cv2.GaussianBlur(e,(0,0),20)*.10,(W,H))
    return (np.clip(f_,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    F=[int(x) for x in arg('F','').split(',')] if arg('F','') else sorted(int(os.path.basename(p)[2:7]) for p in glob.glob(EX+'/m_*.exr')); k,m=arg('K',0),arg('MOD',1); t=time.time()
    for i,f in enumerate(F):
        if i%m==k and not (os.path.exists(f'{OUT}/{f:05d}.jpg') and not arg('F','')): cv2.imwrite(f'{OUT}/{f:05d}.jpg',mix(f),[1,95])
    print('mix',len(F),round(time.time()-t,1))
