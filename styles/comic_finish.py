"""Comic engine: ink, print dots, hatching and plate slip, all from the render passes. S = working pixels per final pixel"""
from lib import *; import cv2
from shapely.geometry import Point
from shapely.ops import unary_union
def lin2s(x): x=np.clip(x,0,None); return np.where(x<=0.0031308,12.92*x,1.055*np.power(np.maximum(x,1e-8),1/2.4)-0.055).astype(np.float32)
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],np.float32)
def fnoise(h,w,cell,seed,oc=3):
    g=np.random.default_rng(seed); n=np.zeros((h,w),np.float32); a=1.0; t=0
    for o in range(oc): c=max(2,cell/2**o); n+=a*cv2.resize(g.random((int(h/c)+3,int(w/c)+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); t+=a; a*=0.5
    return np.clip(n/t,0,1)
def dots(h,w,p,ang,S,ox=0,oy=0):
    """0 at a dot centre, 1 at the far corner of its cell"""
    y,x=np.mgrid[0:h,0:w].astype(np.float32); c,s=math.cos(ang),math.sin(ang); u=(x*c+y*s)/(p*S)+ox; v=(-x*s+y*c)/(p*S)+oy; u=u-np.floor(u)-0.5; v=v-np.floor(v)-0.5; return np.sqrt(u*u+v*v)
def aa(d,r,p,S): return np.clip((r-d)*p*S+0.5,0,1)      # soft edged disc / line from a distance in cells
def lines(h,w,p,ang,S,wob=None):
    y,x=np.mgrid[0:h,0:w].astype(np.float32); v=(-x*math.sin(ang)+y*math.cos(ang))/(p*S); v=v if wob is None else v+wob; return np.abs(v-np.floor(v)-0.5)
def sky(h,w,S):
    y,x=np.mgrid[0:h,0:w].astype(np.float32); v=y/h; u=x/w; a,b,c,d=hx('#1f6f94'),hx('#58a9b4'),hx('#f7c98a'),hx('#fff0c4'); t=np.clip(v/0.27,0,1)
    base=np.where((t<0.45)[...,None],a+(b-a)*(t/0.45)[...,None],np.where((t<0.8)[...,None],b+(c-b)*((t-0.45)/0.35)[...,None],c+(d-c)*(np.clip((t-0.8)/0.2,0,1))[...,None])); q=np.floor(t*7+0.5)/7
    D_=dots(h,w,15,math.radians(45),S); r=np.clip(0.60-0.62*t,0,0.70); m=aa(D_,r,15,S)[...,None]*0.55; im=base*(1-m)+hx('#174f78')*m
    # cumulus: stacked discs, cream tops, coral bellies in dots
    g=np.random.default_rng(4)
    for cx,cy,s,sd in((0.16,0.105,0.20,1),(0.72,0.055,0.17,2),(0.96,0.175,0.20,3),(0.44,0.185,0.15,5),(0.03,0.215,0.13,6)):
        g=np.random.default_rng(sd); B_=[]; n=9
        for i in range(n): t_=(i+0.5)/n*2-1; r=s*0.34*(1-0.62*t_*t_)*g.uniform(0.8,1.2); B_.append((cx+s*t_*0.95,cy-r*0.45*9/16*1.0,r))
        yy=v*h/w; cyy=lambda q:q*h/w; d_=np.full((h,w),9,np.float32)
        for bx_,by,r in B_: d_=np.minimum(d_,np.hypot(u-bx_,yy-cyy(by))-r)
        flat_=yy-cyy(cy)-0.0025*np.sin(u*30+sd); d_=np.maximum(d_,flat_); px=w; m=np.clip(-d_*px+0.5,0,1); sh=np.full((h,w),9,np.float32)
        for bx_,by,r in B_: sh=np.minimum(sh,np.hypot(u-bx_+0.018,yy-cyy(by)+0.020)-r*0.93)
        k=np.clip((sh+0.012)/0.030,0,1); dd=aa(dots(h,w,9,math.radians(45),S),np.sqrt(k)*0.72,9,S); col=hx('#fff6e2')*(1-dd[...,None])+hx('#f0a58a')*dd[...,None]; im=im*(1-m[...,None])+col*m[...,None]
        e=np.clip(2.4*S*(0.7+0.6*np.sin(u*30+sd)**2)/2-np.abs(d_*px)+0.5,0,1)[...,None]; im=im*(1-e*0.9)+hx('#4a2f5c')*e*0.9
    return im.astype(np.float32)
HERO=(2,3,4,5,6,7,8,9,10,11)
def comp(src,dst,S=2.0,final=(1080,1920),sfx=True,speed=False,sun=None,head=None):
    R=read_exr(src); A=lin2s(R['Diffuse Color'][...,:3]); L=R['Diffuse Direct'][...,:3].mean(-1).astype(np.float32); N=R['Normal'].astype(np.float32); Z=np.minimum(R['Depth'].astype(np.float32),900); ID=np.rint(R['Object Index']).astype(np.int32); G=R['Glossy Direct'][...,:3].mean(-1).astype(np.float32); h,w=ID.shape; bg=ID==0; hero=np.isin(ID,HERO); face=ID==2; hair=ID==3; skin=face|(ID==9)
    y,x=np.mgrid[0:h,0:w].astype(np.float32)
    # ------------ colour: warm light, violet shade
    sat=lambda c,k:(lambda l:l+k*(c-l))(c@np.array([0.3,0.59,0.11],np.float32)[:,None])
    lt=np.clip(sat(A,1.04)*np.array([1.10,1.02,0.90],np.float32)+np.array([0.035,0.02,0.0],np.float32),0,1); sh=np.clip(sat(A,1.02)*np.array([0.50,0.39,0.62],np.float32)+np.array([0.055,0.015,0.10],np.float32),0,1)
    sh[skin]=np.clip(A[skin]*np.array([0.80,0.60,0.66],np.float32)+np.array([0.02,0.0,0.05],np.float32),0,1); hl=np.array([1.0,0.965,0.86],np.float32)
    # ------------ tone: solid light, a band of dots, solid shade
    p=8.5; dd=dots(h,w,p,math.radians(45),S); Ls=cv2.GaussianBlur(L,(0,0),0.8*S); a0,a1=0.10,0.52; k=np.clip((a1-Ls)/(a1-a0),0,1); m=np.where(L<0.012,1.0,aa(dd,np.sqrt(k)*0.74,p,S)).astype(np.float32); fine=face; m=np.where(fine,np.where(Ls<0.20,1,aa(dots(h,w,6.0,math.radians(45),S),np.sqrt(np.clip((0.42-Ls)/0.24,0,1))*0.74,6.0,S)),m)
    c=lt*(1-m[...,None])+sh*m[...,None]
    k2=np.clip((Ls-0.90)/0.10,0,1)*(~hair)*(~face); m2=aa(dd,np.sqrt(k2)*0.42,p,S)[...,None]*0.65; c=c*(1-m2)+hl*m2
    # ------------ hatching in the deep shade
    wob=(fnoise(h,w,70*S,3,2)-0.5)*0.9; hn=fnoise(h,w,46*S,9,2); la=lines(h,w,9.5,math.radians(58),S,wob); wd=np.clip((hn-0.36)*1.5,0,0.30)*np.clip((16-Z)/9,0,1); ht=np.where((L<0.05)&~face&~hair&~bg,aa(la,wd,9.5,S),0)[...,None]*0.62; c=c*(1-ht)+np.array([0.20,0.09,0.27],np.float32)*ht
    # hair: ink mass with blue ribbons of light
    if hair.any():
        Pp=R['Position'].astype(np.float32); hc=np.array(head,np.float32); nh=Pp-hc; nh/=np.linalg.norm(nh,axis=-1,keepdims=True)+1e-6; hv=np.array(sun,np.float32); big=np.clip((nh@hv-0.30)*3.2,0,1); b=np.clip((G-0.16)*5,0,1)*big; b=cv2.GaussianBlur(b,(0,0),1.3*S); b=np.clip((b-0.40)*4,0,1)*hair
        c=np.where(hair[...,None],hx('#241634')*(1-m[...,None]*0.35),c); c=c*(1-b[...,None])+hx('#7fa6f2')*b[...,None]
    # air: the far city goes pale and peach
    far=np.clip(1-np.exp(-np.maximum(Z-9,0)/38),0,0.80)[...,None]; c=c*(1-far)+hx('#fbd3a0')*far; s_=sky(h,w,S); c=np.where(bg[...,None],s_,c)
    # ------------ ink
    E=np.zeros((h,w),np.float32); near=np.where(bg,900,Z)
    def pair(ax):
        sl0=[slice(None)]*2; sl1=[slice(None)]*2; sl0[ax]=slice(0,-1); sl1[ax]=slice(1,None); s0,s1=tuple(sl0),tuple(sl1)
        i0,i1=ID[s0],ID[s1]; z0,z1=near[s0],near[s1]; zn=np.minimum(z0,z1); h0=np.where(z0<=z1,hero[s0],hero[s1]); ho=hero[s0]&hero[s1]; dz=np.abs(z0-z1)/np.maximum(zn,0.2); nd=(N[s0]*N[s1]).sum(-1); idn=i0!=i1
        sil=dz>0.075; crease=(nd<np.where(ho,0.80,0.62))&~idn&(zn<26)
        base=np.interp(zn,[0.6,1.4,3,7,16,40,90],[4.6,4.2,3.4,2.5,1.7,1.15,0.8]).astype(np.float32)
        W=np.where(idn|(sil&(zn<60)),base,0); W=np.where(h0&~ho&(idn|sil),6.2,W); W=np.where(ho&idn,3.7,W); W=np.where(ho&sil&~idn,2.9,W); W=np.where(crease&(W==0),base*0.55,W); 
        both=hair[s0]&hair[s1]; W=np.where(both,np.where((dz>0.011)|(nd<0.45),1.6,0),W); W=np.where(face[s0]&face[s1],np.where(sil,2.4,0),W)
        wr=(ID[s0]==11)|(ID[s1]==11); W=np.where(wr&idn&~sil,1.5,W)
        sub=idn&~sil&~ho&(dz<0.02); W=np.where(sub,W*0.66,W); E[s0]=np.maximum(E[s0],W)
    pair(0); pair(1); E*=S*0.5                               # to radii
    br=0.62+0.80*fnoise(h,w,34*S,21,3); br*=np.where(L<0.05,1.18,0.92); E*=br; hin=cv2.dilate((hair&(E>0)).astype(np.uint8),np.ones((3,3),np.uint8))
    ink=np.zeros((h,w),np.float32); lv=[0.42,0.62,0.85,1.15,1.5,1.9,2.4,3.0,3.8]
    for r in lv:
        q=(E>=r*S*0.86)&~((hair)&(cv2.erode(hair.astype(np.uint8),np.ones((3,3),np.uint8))>0)); 
        if q.any(): d=cv2.distanceTransform((~q).astype(np.uint8),cv2.DIST_L2,3); ink=np.maximum(ink,np.clip(r*S-d+0.5,0,1))
    hi=np.zeros((h,w),np.float32); q=(E>0)&hair
    if q.any(): d=cv2.distanceTransform((~q).astype(np.uint8),cv2.DIST_L2,3); hi=np.clip(1.0*S-d+0.5,0,1)*hair
    # a slightly unsteady hand
    nx,ny=(fnoise(h,w,60*S,31,2)-0.5)*4.2*S,(fnoise(h,w,60*S,32,2)-0.5)*4.2*S; ink=cv2.remap(ink,x+nx,y+ny,cv2.INTER_LINEAR); hi=cv2.remap(hi,x+nx,y+ny,cv2.INTER_LINEAR)
    hm=0.85*hi[...,None]*(0.35+0.65*np.clip(fnoise(h,w,120*S,77,2)*1.6-0.3,0,1))[...,None]; c=c*(1-hm)+hx('#6a56b8')*hm
    zi=cv2.erode(near,np.ones((int(5*S)|1,)*2,np.uint8)); fk=np.clip((zi-9)/45,0,1)[...,None]; ic=hx('#170c22')*(1-fk)+hx('#7a4f73')*fk; c=c*(1-ink[...,None])+ic*ink[...,None]
    # ------------ plates slip where a lens would blur
    sl=np.where(zi<0.98,np.clip((0.98-zi)/0.42,0,1)*6.5,np.clip((zi-7)/22,0,1)*3.4).astype(np.float32)*S; sl=np.where(hero&(zi>0.75),0,sl); sl=cv2.GaussianBlur(sl,(0,0),2*S)
    r_=cv2.remap(c[...,0],x+sl,y+sl*0.35,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); b_=cv2.remap(c[...,2],x-sl,y-sl*0.35,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); c=np.stack([r_,c[...,1],b_],-1)
    # ------------ speed lines from the rim of the page
    if speed:
        cx,cy=0.47*w,0.40*h; an=np.arctan2(y-cy,x-cx); rd=np.hypot((x-cx)/w,(y-cy)/h*1.25); g=np.random.default_rng(8); acc=np.zeros((h,w),np.float32)
        for i in range(90):
            a=g.uniform(-math.pi,math.pi); wdt=g.uniform(0.004,0.015); r0=g.uniform(0.66,0.86); da=np.abs((an-a+math.pi)%(2*math.pi)-math.pi); t=np.clip((rd-r0)/0.34,0,1); acc=np.maximum(acc,np.clip((wdt*t-da)*rd*w*0.9+0.5,0,1)*(t>0))
        acc*=~hero; c=c*(1-0.70*acc[...,None])+hx('#fff8e6')*0.70*acc[...,None]
    c=cv2.resize(np.clip(c,0,1),final,interpolation=cv2.INTER_AREA)
    # ------------ paper
    H,W=final[1],final[0]; g=np.random.default_rng(2); gr=cv2.GaussianBlur(g.normal(0,1,(H,W)).astype(np.float32),(0,0),0.9); pf=fnoise(H,W,5,41,3)-0.5; c=c*(1+0.028*gr+0.05*pf)[...,None]; c=c*np.array([1.0,0.988,0.955],np.float32)+0.012; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); c*=(1-0.20*np.clip(np.hypot(xx/W-0.5,(yy/H-0.5))-0.42,0,1)*2)[...,None]
    cv2.imwrite(dst,(np.clip(c,0,1)[...,::-1]*255+0.5).astype(np.uint8))
if __name__=='__main__':
    W=arg('W',1080); el,az=math.radians(arg('el',57.0)),math.radians(arg('az',-24.0)); d=np.array([-math.sin(el)*math.sin(az),math.sin(el)*math.cos(az),-math.cos(el)]); comp(sys.argv[1],sys.argv[2],S=arg('S',1.0),final=(W,W*16//9),sun=-d,head=(0.10,-0.18,7.35+1.02))
