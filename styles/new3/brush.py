"""turns the oil.py render into thick, lit oil paint:  python brush.py in.exr out.jpg [seed]"""
import sys,time,ctypes,math,numpy as np,cv2
from lib import read_exr,agx
t0=time.time(); src,out=sys.argv[1:3]; seed=int(sys.argv[3]) if len(sys.argv)>3 else 11
W,H=1080,1920; R=read_exr(src); f32=np.float32
up=lambda a,i=cv2.INTER_CUBIC: cv2.resize(a.astype(f32),(W,H),interpolation=i)
rgb=up(np.clip(agx(R['Combined'][...,:3]*1.55,1.12,1.3),0,1)); idx=np.round(cv2.resize(R['Object Index'].astype(f32),(W,H),interpolation=0)).astype(np.uint8); Nn=up(R['Normal'][...,:3])
Y,X=np.mgrid[0:H,0:W].astype(f32); rng=np.random.default_rng(5)
def noise(sx,sy,s): return cv2.resize(np.random.default_rng(s).random((max(2,int(H/sy)),max(2,int(W/sx))),dtype=f32),(W,H),interpolation=cv2.INTER_CUBIC)
hexc=lambda h: np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],f32)
# ---- sky painted from scratch: moon glow, a river of light, stars
sky=(idx==0)|(idx==20); mo=idx==20; ys,xs=np.nonzero(mo); cx,cy=xs.mean(),ys.mean(); mr=math.sqrt(len(xs)/math.pi)
r=np.hypot(X-cx,(Y-cy)*mr/max(1,(ys.max()-ys.min())/2)*1.0); u=(X*.62+Y*.78)/900; band=Y-(330+.55*(W-X)+70*np.sin(X/210)); flow=np.arctan2(-.55+.35*np.cos(X/210)*.9,np.ones_like(X))
pal=[hexc(h) for h in('#0a1c55','#123a8c','#1f64b8','#3f9fd0','#8fd6d8','#ffe08a')]
v=np.clip(.10+.30*(Y/900)+.42*np.exp(-(band/150)**2)+.62*np.exp(-np.maximum(r-mr,0)/120)+.26*(noise(170,60,1)-.5)+.12*np.sin(band/26+3*noise(260,260,2)),0,.98)*5; i=np.floor(v).astype(int).clip(0,4); f=(v-i)[...,None]; P=np.stack(pal); S=P[i]*(1-f)+P[i+1]*f
S=np.where((np.exp(-np.maximum(r-mr,0)/42)*.8)[...,None]>.02,S+(hexc('#ffe9a0')-S)*(np.exp(-np.maximum(r-mr,0)/42)*.8)[...,None],S)
disk=np.clip((mr-r)/3,0,1)[...,None]; crat=.5+.5*np.sin(r/11); M=hexc('#fff6cf')*(.93+.07*crat[...,None])-np.array([0,.05,.20],f32)*(np.clip(noise(70,70,8)-.45,0,1)*1.6)[...,None]; S=S*(1-disk)+M*disk
ang=np.where(r<mr*2.6,np.arctan2(Y-cy,X-cx)+math.pi/2,flow)
for k in range(34):
    a,b=rng.uniform(0,W),rng.uniform(0,820); 
    if math.hypot(a-cx,b-cy)<mr*1.7: continue
    q=rng.uniform(5,12); d=np.hypot(X-a,Y-b); g=np.exp(-(d/(q*1.0))**2)+.42*np.exp(-d/(q*2.2)); S=S+(hexc('#fff3c0')-S)*np.clip(g,0,1)[...,None]
rgb[sky]=S[sky].astype(f32); idx[mo]=0
# ---- water: colour bands and broken light
wa=idx==1; hy=np.nonzero(wa.any(1))[0][0]; rgb[wa]=(rgb*(1+.34*(noise(110,14,3)-.5))[...,None]+hexc('#0b3a66')*.16)[wa]
g=cv2.GaussianBlur(sky.astype(f32),(0,0),2)
# ---- direction of the brush
gr=cv2.cvtColor(cv2.GaussianBlur(rgb,(0,0),3),cv2.COLOR_RGB2GRAY); gx,gy=cv2.Sobel(gr,-1,1,0),cv2.Sobel(gr,-1,0,1); bl=lambda a:cv2.GaussianBlur(a,(0,0),9); jx,jy,jz=bl(gx*gx),bl(gy*gy),bl(gx*gy); st=.5*np.arctan2(2*jz,jx-jy)+math.pi/2; coh=np.sqrt((jx-jy)**2+4*jz**2)
nt=np.arctan2(-Nn[...,2],Nn[...,0])+math.pi/2; w=np.clip(coh*260,0,1); mix=lambda a,b,w: .5*np.arctan2(np.sin(2*a)*(1-w)+np.sin(2*b)*w,np.cos(2*a)*(1-w)+np.cos(2*b)*w)
ori=mix(nt,st,w); ori[sky]=mix(ang,ang+.35*(noise(130,130,4)-.5),1)[sky]; wv=.14*np.sin(X/60+Y/16)+.3*(noise(120,30,6)-.5); ori[wa]=mix(wv,st,np.clip(w-.45,0,1)*.9)[wa]; hu=idx==7; ori=ori.astype(f32)
# ---- where the small brushes go
lum=cv2.absdiff(rgb,cv2.GaussianBlur(rgb,(0,0),7)).max(2); det=np.clip(cv2.GaussianBlur(lum,(0,0),6)*9,0,1); face=np.isin(idx,(4,11,9)).astype(f32); fig=np.isin(idx,(3,5,12,2)).astype(f32); near=np.isin(idx,(6,8)).astype(f32); det=np.clip(np.maximum(det,face*1.0),0,1)
fs=np.zeros((H,W),f32); 
body=np.isin(idx,(2,3,5,12)); det=np.where(body,np.clip(det,.30,.58),det); det=np.where(wa,np.minimum(det,.47),det); det=np.where(idx==7,np.minimum(det,.55),det); det=np.maximum(det,near*.45); L=ctypes.CDLL('./paint.so'); pt=lambda a:a.ctypes.data_as(ctypes.c_void_p); F=ctypes.c_float
rgb=np.ascontiguousarray(np.clip(rgb,0,1).astype(f32)); cv=np.ascontiguousarray(np.full((H,W,3),(.20,.11,.07),f32)); hh=np.zeros((H,W),f32); idc=np.ascontiguousarray(idx); det=np.ascontiguousarray(det.astype(f32)); ori=np.ascontiguousarray(ori)
def lay(Rr,ln,st,dm,th,j,rl,s): 
    k=max(.8,Rr*.42); ref=np.ascontiguousarray(cv2.GaussianBlur(rgb,(0,0),k)) if Rr>3 else rgb
    L.layer(W,H,pt(cv),pt(hh),pt(ref),pt(ori),pt(idc),pt(det),F(Rr),F(ln),F(st),F(dm),F(th),F(j),F(rl),ctypes.c_uint32(seed*97+s))
lay(30,240,20,-1,0,.34,.10,1); lay(17,170,13,-1,.05,.36,.16,2); lay(10,105,8,-1,.09,.32,.20,3); lay(6.5,62,5,.22,.10,.28,.24,4); lay(3.6,30,3,.43,.09,.16,.22,5); lay(2.0,15,1.9,.60,.055,.06,.18,6); lay(1.25,7,1.3,.86,.06,.03,.12,7)
# eyes and mouths keep their drawing
fk=cv2.GaussianBlur(np.clip(face*np.clip(lum*14,0,1),0,1),(0,0),2.2)[...,None]*.55; cv+=(rgb-cv)*fk
# ---- raking light over the paint
h=cv2.GaussianBlur(hh,(0,0),.8); wv=(np.sin(X*1.05)*np.sin(Y*1.05)); h=h+wv*.10; hx,hy=cv2.Sobel(h,-1,1,0)/8,cv2.Sobel(h,-1,0,1)/8; k=1.05*(1-.55*cv2.GaussianBlur(face,(0,0),5)); nx,ny=-hx*k,-hy*k; nz=1/np.sqrt(1+nx*nx+ny*ny); nx*=nz; ny*=nz; l=np.array([-.52,-.62,.59]); dif=nx*l[0]+ny*l[1]+nz*l[2]; q=np.array([-.30,-.36,.88]); sp=np.clip(nx*q[0]+ny*q[1]+nz*q[2],0,1)**60
res=cv*(dif/l[2])[...,None].clip(.45,1.5); res=res+np.clip(sp-.10,0,1)[...,None]*0+np.clip(np.clip(nx*-.707+ny*-.707,0,1)*1.6-.28,0,1)[...,None]*.42*np.array([1,.98,.92],f32)
glow=cv2.resize(cv2.GaussianBlur(cv2.resize(np.clip(res-.72,0,1),(W//4,H//4),interpolation=3),(0,0),11),(W,H)); res=res+glow*.55; vg=1-.32*np.clip((np.hypot((X/W-.5)*1.05,(Y/H-.5))-.32)/.42,0,1)**1.6; res*=vg[...,None]
cv2.imwrite(out,(np.clip(res,0,1)*255).astype(np.uint8)[...,::-1],[1,93]); print('PAINT %.1fs'%(time.time()-t0))
