from cel import *; from ink import Art,ell; import ar
W,H=1080,1920; R=load('out/s3.exr',W,H); lit,idx,nor,dep=R['lit'],R['idx'],R['nor'],R['dep']; Y,X=np.mgrid[0:H,0:W].astype(f32); BK,WT,RD=hexc('#08080b'),hexc('#f3eee2'),hexc('#e01b24'); hz=int(np.nonzero((idx==1).any(1))[0][0])
sky=idx==0; mx,my,mr=560,560,205; d=np.hypot(X-mx,Y-my); cl=noise(W,H,420,60,3)*.6+noise(W,H,150,26,4)*.4
S=np.where(sky,np.clip((mr-d)*.8,0,1),0); 
S=np.maximum(S,np.where(sky&(d>=mr),(cl+.42*np.exp(-(d-mr)/150)>.86)*1.0,0)); S=np.where(sky&(d<mr+4)&(noise(W,H,260,24,9)>.66)&(Y>my+10),0,S)
n=noise(W,H,60,5,1)*.5+noise(W,H,14,3,2)*.5; far=np.clip((dep-26)/50,0,1); v=lit/np.percentile(lit[lit>0],60); L=np.clip((v-.45-(n-.5)*.7)*9,0,1)
L=np.where(idx==1,np.clip((v-.45-(n-.5)*1.2)*7,0,1),L); wx=(X-535)*dep/1884; L=np.where(idx==1,np.clip((1.75-np.abs(wx+.15)-(n-.5)*1.5)*6,0,1),L); L=np.where(idx==20,1,L); L=np.where(idx==21,0,L)
E=edges(nor,dep,kn=.22,kd=.05); M=np.where(sky,S,np.where(L>.5,L*(1-E),np.maximum(L,E*.92*(1-far*.7)))).astype(f32)
M=np.where(~sky,M*(1-far)+far*.9*(.75+.25*n),M); g=M[...,None]; I=BK*(1-g)+WT*g
def lay(A): a=A.img().astype(f32)/255; al=a[...,3:]; I[:]=I*(1-al)+a[...,:3]; return al[...,0]
# far lady with the red umbrella, her shadow, and a red neon
by=int(hz+95); A=Art(W,H); A.fill([(400,by-4),(436,by-4),(330,by+190),(215,by+190)],'#08080b',False); lay(A); paste(I,'lady',418,by,345)
import cairocffi as cairo
A=Art(W,H); A.fill([(60,690),(250,742),(250,1060),(60,1050)],'#08080b',False,line=('#e01b24',7)); A.fill([(74,708),(236,752),(236,1046),(74,1036)],'#08080b',False,line=('#f3eee2',2)); lay(A)
A=Art(W,H); c=A.c; c.set_source_rgb(*[int('e01b24'[i:i+2],16)/255 for i in(0,2,4)]); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
for t,y,s in(('مقهى',850,60),('الليل',960,58)):
    c.save(); c.translate(154,y+ (0)); c.transform(cairo.Matrix(1,.22,0,1,0,0)); 
    for sh in ar.polys(t,font='cairo900.ttf',size=s)[0]:
        for ring in [sh[0]]+list(sh[1]): c.move_to(ring[0][0],-ring[0][1]); [c.line_to(p[0],-p[1]) for p in ring[1:]]; c.close_path()
    c.fill(); c.restore()
neon=lay(A); gl=cv2.GaussianBlur(neon,(0,0),26)[...,None]*.9; I+= (RD-I)*np.clip(gl,0,.75)*(1-neon[...,None])
# wet street
fl=(idx==1); pud=np.clip((noise(W,H,330,70,12)*.65+noise(W,H,120,24,13)*.35-.44)*14,0,1)*fl; rip=(4+(Y-hz)*.018)*np.sin(Y/3.2+3*noise(W,H,90,20,5)); ry=np.clip(2*hz+14-Y+0*X,0,H-1); ry=np.where(Y>hz,hz-(Y-hz)*.98+20,Y); RF=cv2.remap(I,(X+rip).astype(f32),np.clip(ry,0,H-1).astype(f32),1); I=I*(1-pud[...,None])+(RF*.94)*pud[...,None]
# hero: long shadow, mirror image, figure
fx,fy,fh=715,1812,1290; s=cv2.imread('art/detective.png',-1)[...,3].astype(f32)/255; k=fh/s.shape[0]; h0,w0=s.shape
src=np.float32([[0,h0*.955],[w0,h0*.955],[0,0]]); x0=fx-w0*k/2; dst=np.float32([[x0,fy-40],[x0+w0*k,fy-40],[x0-900,fy+560]]); sh=cv2.warpAffine(s,cv2.getAffineTransform(src,dst),(W,H)); I=I*(1-sh[...,None])+BK*sh[...,None]
al=paste(I,'detective',fx,fy,fh)
# rain
A=Art(W,H); r=np.random.default_rng(8)
for i in range(330): x,y=r.uniform(-100,W+200),r.uniform(-100,H); l=r.uniform(50,230); w=r.uniform(1,3.4); A.line([(x,y),(x-l*.20,y+l)],[w,1.0],'#f3eee2' if r.random()<.8 else '#08080b',r.uniform(.35,.9),False)
for i in range(70): x,y=r.uniform(0,W),r.uniform(hz+120,H-10); q=(y-hz)/600; A.fill(ell(x,y,16*q+4,4*q+1),None,False,line=('#f3eee2',1.6)); [A.line([(x+dx*q*9,y-4*q),(x+dx*q*16,y-(20-abs(dx)*3)*q-4)],[2.4,1.0],'#f3eee2',.9,False) for dx in(-2,0,2)]
lay(A)
# print texture
gr=noise(W,H,2,2,21)-.5; I=I*(1+.10*gr[...,None])+.018*(noise(W,H,3,3,22)[...,None]); I=np.where((noise(W,H,2.5,2.5,30)>1.06)[...,None],WT,I); I*= (1-.22*np.clip(np.hypot(X/W-.5,Y/H-.5)-.36,0,1)*2)[...,None]; cv2.imwrite('out/s3.jpg',np.clip(I*255,0,255).astype(np.uint8),[1,94])
