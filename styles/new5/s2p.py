from cel import *; from ink import Art,ell,cat
W,H=1080,1920; R=load('out/s2.exr',W,H); alb,lit,idx,nor,dep=(R[k] for k in('alb','lit','idx','nor','dep')); Y,X=np.mgrid[0:H,0:W].astype(f32); sky=idx==0; hz=int(np.nonzero((idx==1).any(1))[0][0])
G=[hexc(c) for c in('#1e5fb8','#3f93d6','#8fcbe6','#ffe0b0','#ffb98a')]; t=np.clip(Y/hz,0,1)*4; i=np.clip(t.astype(int),0,3); f=(t-i)[...,None]; P=np.stack(G); I=(P[i]*(1-f)+P[i+1]*f).astype(f32)
# cumulus: thousands of soft balls, lit once, then cut into flat tones
def cloud(I,cx,cy,w,h,seed,tones,n=1700,rs=1.0,haze=0,flip=1):
    r=np.random.default_rng(seed); Z=np.full((H,W),-1e4,f32); 
    towers=[(r.uniform(-.42,.42),r.uniform(.35,1.0),r.uniform(.16,.34)) for _ in range(7)]; towers.append((.05*flip,1.0,.36))
    for k in range(n):
        tx,th,tw=towers[r.integers(len(towers))]; v=r.random()**.8; a=r.uniform(-1,1); x=cx+(tx+a*tw*(1-v*.55))*w; y=cy-v*th*h*(1-.45*a*a); rad=rs*(80*(1-v)*.5+16+58*r.random()**2.2)*(1-.35*abs(a))*w/900; z=r.uniform(-30,60)*w/900
        x0,x1,y0,y1=int(max(0,x-rad)),int(min(W,x+rad+1)),int(max(0,y-rad)),int(min(H,y+rad+1))
        if x1<=x0 or y1<=y0: continue
        q=rad*rad-(X[y0:y1,x0:x1]-x)**2-(Y[y0:y1,x0:x1]-y)**2; zz=np.where(q>0,z+np.sqrt(np.maximum(q,0)),-1e4); Z[y0:y1,x0:x1]=np.maximum(Z[y0:y1,x0:x1],zz)
    m=(Z>-9e3); fl=np.where(m,Z,cv2.erode(Z,np.ones((3,3)))*0); s=cv2.GaussianBlur(fl,(0,0),6.5); gx,gy=cv2.Sobel(s,-1,1,0)/8,cv2.Sobel(s,-1,0,1)/8; nz=1/np.sqrt(1+gx*gx+gy*gy); l=(-gx*nz*.60+gy*nz*.62+nz*.40)+.42*np.clip((cy-Y)/h-.35,-.7,.6); l=cv2.GaussianBlur(l,(0,0),1.3); T=[hexc(c) for c in tones]; C=np.broadcast_to(T[0],(H,W,3)).copy()
    for a,c in zip((.10,.46,.80),T[1:]): k=np.clip((l-a)*9,0,1)[...,None]; C=C*(1-k)+c*k
    al=cv2.GaussianBlur(m.astype(f32),(0,0),.9); al=al*np.clip((cy+30-Y)/150+.0,0,1) if haze else al; al=al[...,None]; I[:]=I*(1-al)+C*al
cloud(I,250,hz+40,1100,620,3,('#8fb4d8','#b9cfe4','#f3dcc8','#fff1da'),haze=1)
cloud(I,900,hz+90,1200,1010,11,('#7f8fc8','#b3a6d2','#ffd0b0','#fff6df'),n=3200,haze=1)
bx,byy,bh=350,1915,1150; k_=bh/1500; hx_,hy_=bx-1300*k_/2+965*k_,byy-bh+262*k_
def KITE():
    global I
    A=Art(W,H); s=cat([(hx_,hy_),(640,700),(430,470),(285,300)],20,False); A.line(s,[4,3],'#fff6df',1,False); a=A.img().astype(f32)/255; I=I*(1-a[...,3:])+a[...,:3]
def KITE2():
    global I
    A=Art(W,H); c=[(285,300),(195,200),(245,75),(350,170)]; A.fill(c,'#e23b34',False,line=('#2b1a33',5)); A.fill([(285,300),(245,75),(350,170)],'#f6b53c',False); A.line([(245,75),(285,300)],4,'#2b1a33',1,False); A.line([(195,200),(350,170)],4,'#2b1a33',1,False)
    for j,(x,y) in enumerate(((300,350),(280,395),(308,435))): A.fill([(x,y),(x-30,y-14),(x-26,y+16)],('#2fa7ad','#f6b53c','#e23b34')[j],False,line=('#2b1a33',3)); A.fill([(x,y),(x+30,y-14),(x+26,y+16)],('#2fa7ad','#f6b53c','#e23b34')[j],False,line=('#2b1a33',3))
    A.line([(285,300),(300,350),(280,395),(308,435),(290,480)],[3,2],'#2b1a33'); a=A.img().astype(f32)/255; I=I*(1-a[...,3:])+a[...,:3]
KITE()
fe=paste(I,'roc',745,1000,830,rot=-13,tint=(hexc('#ffd9b0'),.10))
KITE2()
cloud(I,860,1180,620,190,21,('#8d8fca','#bfaed6','#ffd6b8','#fff6df'),n=900,rs=.9,haze=1)
for x,y,s in((150,520,1),(215,480,.8),(110,440,.6),(300,560,.7),(960,980,.7)): 
    A=Art(W,H); [A.line([(x,y),(x+d*22*s,y-14*s),(x+d*46*s,y-2*s)],[5*s+1,5*s+1,1.2],'#4a4a86') for d in(-1,1)]; a=A.img().astype(f32)/255; I=I*(1-a[...,3:])+a[...,:3]
# city in two flat tones plus haze
k=np.clip((lit/max(np.percentile(lit,97),1e-3)-.16)*14,0,1)[...,None]; sh=alb*np.array([.86,.60,.62],f32)+np.array([.10,.03,.045],f32); C=sh*(1-k)+np.clip(alb*np.array([.93,1.05,1.12],f32),0,1)*k; e=edges(nor,dep,kn=.30,kd=.06)*np.clip(1-(dep-14)/80,.0,1); C=C*(1-(e*.80)[...,None])+hexc('#5a2f4a')*(e*.80)[...,None]
rv=idx==7; sp=(np.sin(Y*.9+4*noise(W,H,60,8,3))+2.4*(noise(W,H,46,5,4)-.5)>.85); C[rv]=(hexc('#5fc0cf')*.55+hexc('#ffe0b0')*.45)[None]; C[rv&sp]=hexc('#fff6df')
hzf=np.clip(1-np.exp(-(np.clip(dep,0,900)-9)/75),0,.86)[...,None]; hc=hexc('#ffc9a0')*(1-np.clip((X/W),0,1)[...,None]*.0); C=C*(1-hzf)+hc*hzf; g=(~sky).astype(f32); g=cv2.GaussianBlur(g,(0,0),.6)[...,None]; I=I*(1-g)+C*g
# cloud shadow bands + sun shafts from the upper right
an=np.arctan2(Y+260,W+240-X); ray=noise(4000,4,60,4,5)[0]; ry=np.interp(an.ravel(),np.linspace(.2,1.7,4000),ray).reshape(H,W); I=I+(np.clip(ry-.52,0,1)*.62*np.clip(1.15-np.hypot(X-W,Y)/1900,0,1))[...,None]*hexc('#ffe6b0')
# boy with the string and a red kite
B=I.copy(); paste(I,'boy',bx,byy+10,bh)
pm=cv2.GaussianBlur(((idx==8)&(Y>H-10000)).astype(f32),(0,0),.6)[...,None]; I=I*(1-pm)+B*pm
# drifting petals of light and bloom
A=Art(W,H); r=np.random.default_rng(3)
for _ in range(46): x,y,q=r.uniform(0,W),r.uniform(500,H),r.uniform(3,11); A.fill(ell(x,y,q,q*.45,r.uniform(0,180)),('#fff6df','#ffd27a','#f7a04a')[r.integers(3)],False,a=.9)
a=A.img().astype(f32)/255; I=I*(1-a[...,3:])+a[...,:3]
b=cv2.resize(np.clip(I-.80,0,1),(W//4,H//4),interpolation=3); I=I+cv2.resize(cv2.GaussianBlur(b,(0,0),16),(W,H))*1.1; I=I*(1-.16*np.clip(np.hypot(X/W-.5,Y/H-.5)-.4,0,1)*2)[...,None]; cv2.imwrite('out/s2.jpg',np.clip(I*255,0,255).astype(np.uint8),[1,94])
