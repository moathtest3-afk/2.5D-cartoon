"""embroidered patches: every colour area is filled with satin stitches that have a direction, a sheen and a thickness"""
from ink import *; import cairocffi as cairo
f32=np.float32
class Sew:
    def __init__(s,w,h,k=1.6,tw=9.5):
        s.k=k; s.W,s.H=int(w*k),int(h*k); s.tw=tw; s.c=np.zeros((s.H,s.W,3),f32); s.a=np.zeros((s.H,s.W),f32); s.n=np.zeros((s.H,s.W,2),f32); s.Y,s.X=np.mgrid[0:s.H,0:s.W].astype(f32); r=np.random.default_rng(1); s.r=r; s.wob=[cv2.resize(r.random((s.H//90+2,s.W//90+2),dtype=f32),(s.W,s.H),interpolation=2)-.5 for _ in range(2)]; s.hash=r.random(8192).astype(f32)
    def mask(s,p,clip=None):
        m=cairo.ImageSurface(cairo.FORMAT_A8,s.W,s.H); q=cairo.Context(m); q.scale(s.k,s.k)
        if clip is not None: q.move_to(*clip[0]); [q.line_to(*z) for z in clip[1:]]; q.clip()
        q.move_to(*p[0]); [q.line_to(*z) for z in p[1:]]; q.close_path(); q.fill(); m.flush(); return np.frombuffer(m.get_data(),np.uint8).reshape(s.H,-1)[:,:s.W].copy().copy()
    def put(s,b,col,ang,puff,L=46,tw=None,var=.10,edge=True):
        ys,xs=np.nonzero(b.any(1))[0],np.nonzero(b.any(0))[0]
        if not len(ys): return
        y0,y1,x0,x1=max(ys[0]-4,0),ys[-1]+5,max(xs[0]-4,0),xs[-1]+5; sl=np.s_[y0:y1,x0:x1]; b=b[sl]; X,Y=s.X[sl],s.Y[sl]; tw=tw or s.tw; a=math.radians(ang); u=X*math.cos(a)-Y*math.sin(a)+s.wob[0][sl]*10; v=X*math.sin(a)+Y*math.cos(a)+s.wob[1][sl]*16
        i=np.floor(v/tw); fr=v/tw-i-.5; h=s.hash[(i.astype(int)*37)%8192]; t=u/(L*s.k)+h*7.3; j=np.floor(t); ft=t-j; h2=s.hash[(i.astype(int)*37+j.astype(int)*911)%8192]
        prof=np.sqrt(np.clip(1-(fr*2)**2,0,1)); dip=np.clip(np.minimum(ft,1-ft)*L*s.k/(tw*.8),0,1)**.5; ply=.5+.5*np.sin((u*.9+fr*tw*2.6)/tw*4.2); hg=prof*dip
        shade=(.44+.60*hg)*(.93+.10*ply)*(1-var+2*var*h2)*(1+.16*math.cos(2*(a-math.radians(60)))); c=np.array(hx(col)[::-1],f32)*shade[...,None]
        d=cv2.distanceTransform((b>127).astype(np.uint8),cv2.DIST_L2,5); R=puff*s.k; q=np.clip(1-d/R,0,1); hh=np.sqrt(np.clip(1-q*q,0,1))*R*.55; hh=cv2.GaussianBlur(hh.astype(f32),(0,0),max(1,R*.1)); gx=cv2.Sobel(hh,-1,1,0)/8-math.sin(a)*fr*1.5*dip*-1; gy=cv2.Sobel(hh,-1,0,1)/8+math.cos(a)*fr*1.5*dip
        c*=(1-.38*np.clip(1-d/(5*s.k),0,1))[...,None] if edge else 1; z=1/np.sqrt(1+gx*gx+gy*gy); al=(b/255.).astype(f32); s.c[sl]=s.c[sl]*(1-al[...,None])+c*al[...,None]; s.n[sl]=s.n[sl]*(1-al[...,None])+np.stack([-gx*z,gy*z],-1)*al[...,None]; s.a[sl]=np.maximum(s.a[sl],al)
    def fill(s,p,col,ang=20,sm=True,puff=26,clip=None,cord=None,cw=9,L=46,tw=None):
        p=cat(p) if sm else np.asarray(p,float); s.put(s.mask(p,clip),col,ang,puff,L,tw)
        if cord: s.cord(np.concatenate([p,p[:2]]),cw,cord)
        return p
    def cord(s,p,w,col,sm=False):
        """twisted couching cord along a line"""
        p=cat(p,12,False) if sm else np.asarray(p,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; n=max(2,int(d[-1]/(w*.72))); g=np.linspace(0,d[-1],n); q=np.stack([np.interp(g,d,p[:,i]) for i in(0,1)],1); t=np.gradient(q,axis=0); an=np.arctan2(t[:,1],t[:,0]); rad=w*s.k*.62; ks=int(rad*1.5)+2; yy,xx=np.mgrid[-ks:ks+1,-ks:ks+1].astype(f32)
        for (x,y),a in zip(q*s.k,an):
            a+=.62; X0,Y0=int(x),int(y)
            if X0-ks<0 or Y0-ks<0 or X0+ks+1>s.W or Y0+ks+1>s.H: continue
            ex=xx*math.cos(a)+yy*math.sin(a); ey=-xx*math.sin(a)+yy*math.cos(a); e=(ex/(rad*1.15))**2+(ey/(rad*.62))**2; al=np.clip((1-e)*3.2,0,1); hg=np.sqrt(np.clip(1-e,0,1)); c=np.array(hx(col)[::-1],f32)*(.50+.62*hg)[...,None]*(.9+.2*s.r.random()); sl=np.s_[Y0-ks:Y0+ks+1,X0-ks:X0+ks+1]; s.c[sl]=s.c[sl]*(1-al[...,None])+c*al[...,None]; nx=ex/(rad*1.15)*math.cos(a)-ey/(rad*.62)*math.sin(a); ny=ex/(rad*1.15)*math.sin(a)+ey/(rad*.62)*math.cos(a); s.n[sl]=s.n[sl]*(1-al[...,None])+np.stack([nx*.75,-ny*.75],-1)*al[...,None]; s.a[sl]=np.maximum(s.a[sl],al)
    def save(s,f,border='#f3e6c8',bw=13):
        # felt backing with an overlocked edge
        k=int(bw*s.k); m=(s.a>.5).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(2*k+1,2*k+1))); g=cv2.dilate(m,cv2.getStructuringElement(2,(2*k+1,2*k+1))); g=(cv2.GaussianBlur(g.astype(f32),(0,0),4)>.5).astype(np.uint8); back=np.array(hx(border)[::-1],f32)*(.82+.2*s.r.random((s.H,s.W,1)).astype(f32)); C=np.where(s.a[...,None]>0,s.c*s.a[...,None]+back*(1-s.a[...,None]),back); al=cv2.GaussianBlur(g.astype(f32),(0,0),.8)
        cs,_=cv2.findContours(g,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); A=(C,al); s.c,s.a=C,al
        for c in cs:
            c=c[:,0].astype(float); 
            if len(c)>200: c=np.stack([np.convolve(np.r_[c[-6:,i],c[:,i],c[:6,i]],np.ones(13)/13,'valid') for i in(0,1)],1); s.cord(c/s.k,bw*.95,border)
        C,al=s.c,s.a; cv2.imwrite(f,np.dstack([np.clip(C*255,0,255),np.clip(al*255,0,255)]).astype(np.uint8)); x,y=s.n[...,0],s.n[...,1]; z=np.sqrt(np.clip(1-x*x-y*y,.05,1)); cv2.imwrite(f.replace('.png','_n.png'),np.clip(np.stack([z,y,x],-1)*127.5+127.5,0,255).astype(np.uint8))
def rider():
    A=Sew(1500,1150); G='#f2b632'; f=A.fill; K='#1c1420'
    top=[(90,700),(260,640),(480,700),(740,740),(1000,690),(1230,600),(1410,640)]; bot=[(1370,800),(1180,770),(960,860),(720,920),(440,880),(240,820),(120,860)]
    P=f(top+bot,'#c8202c',8,cord=G,cw=13,puff=40); m=lambda x: 700+60*math.sin((x-250)/190.)+(-60 if x>1000 else 0)*((x-1000)/250.)+80
    for i in range(9):
        x=215+i*135; y=np.interp(x,[90,260,480,740,1000,1230,1410],[785,735,792,832,778,690,722]); r=54; f([(x-r,y),(x,y-r*.86),(x+r,y),(x,y+r*.86)],['#17457e','#1b8c86'][i%2],60,False,puff=14,clip=P,cord=G,cw=7); f([(x-20,y),(x,y-18),(x+20,y),(x,y+18)],'#ffe9b8',-40,False,puff=8,clip=P)
    for x0,y0,x1,y1,s in((90,705,120,860,-1),(1412,645,1372,800,1)):
        for k in range(7): t=k/6; x,y=x0+(x1-x0)*t,y0+(y1-y0)*t; A.cord([(x,y),(x+s*30,y+12),(x+s*58,y+34)],9,G,True)
    # boy
    f([(470,740),(500,640),(620,600),(880,596),(1000,640),(1040,740),(900,800),(740,812),(590,800)],'#2c62b8',10,puff=60,cord=K); f([(600,730),(700,690),(800,694),(900,730),(760,780)],'#23508f',80,puff=24)
    for x,s in((545,-1),(965,1)): f([(x-58,770),(x-50,720),(x+20,705),(x+66,740),(x+60,792),(x,806)],'#8a4a24',20,puff=26,cord=K,cw=7)
    f([(610,690),(622,520),(680,450),(820,450),(884,520),(900,690),(760,730)],'#f6efe0',88,puff=70,cord=K); f([(630,690),(636,530),(684,462),(716,470),(704,600),(712,712)],'#e07b1e',84,puff=22,cord=G,cw=7); f([(880,690),(872,530),(818,462),(786,470),(800,600),(792,712)],'#e07b1e',96,puff=22,cord=G,cw=7)
    for s,pts in((-1,[(655,510),(540,480),(430,370)]),(1,[(850,510),(970,470),(1080,350)])):
        f(ribbon(pts,[86,78,64],True),'#f6efe0',40 if s<0 else -40,False,puff=30,cord=K); e=pts[-1]; f(ell(e[0]+s*22,e[1]-24,38,40),'#d8935c',20,False,puff=24,cord=K,cw=7)
        for k in(-1,0,1): f(ribbon([(e[0]+s*24+k*20,e[1]-44),(e[0]+s*30+k*34,e[1]-94)],[24,22],False),'#d8935c',80,False,puff=10,cord=K,cw=6)
    f([(640,440),(700,470),(800,470),(862,440),(850,500),(750,520),(652,500)],'#d42a33',10,puff=20,cord=K,cw=7)
    F=f([(588,300),(596,380),(650,452),(750,480),(850,452),(904,380),(912,300),(870,200),(750,170),(630,200)],'#dc9a62',14,puff=90,cord=K)
    for s in(-1,1): f(ell(750+s*172,322,28,38),'#cf8850',20,False,puff=18,cord=K,cw=7)
    for s in(-1,1):
        x=750+s*66; f(ell(x,312,42,50),'#fffdf2',80,False,puff=20,cord=K,cw=7,tw=7); f(ell(x+6,318,24,30),'#3a1c10',40,False,puff=12,tw=6); f(ell(x-3,304,9),'#ffffff',10,False,puff=5,tw=5); f(ell(x+s*48,392,30,20),'#e8604a',30,False,puff=9); A.cord([(x-40,242),(x,222),(x+40,240)],15,K,True)
    f([(730,350),(750,338),(772,352),(766,374),(738,374)],'#c87a44',30,puff=12); M=f([(672,392),(750,404),(828,392),(806,442),(750,462),(694,442)],'#7c1424',10,puff=14,cord=K,cw=7); f([(676,390),(750,402),(824,390),(812,414),(750,424),(690,414)],'#fffdf2',88,puff=8,clip=M,tw=6); f(ell(750,452,34,16),'#f0606a',10,False,puff=8,clip=M)
    f([(596,262),(640,214),(700,230),(760,212),(820,232),(872,212),(906,262),(880,180),(750,150),(622,180)],'#22141c',60,puff=20)
    f([(600,232),(610,150),(660,92),(750,72),(842,92),(892,150),(900,232),(750,196)],'#fbf6e6',88,puff=60,cord=K); 
    for i in range(6): x=640+i*44; y=200-28*math.sin((i+.0)/5*math.pi); f([(x-18,y-26),(x,y-52),(x+18,y-26),(x,y)],['#d42a33','#1b8c86'][i%2],60,False,puff=8,cord=G,cw=5)
    A.cord([(604,226),(680,196),(750,186),(826,196),(898,226)],11,G,True); A.save('art/rider.png')
def jinn():
    A=Sew(1600,1750); f=A.fill; K='#141430'; T,TL,TD='#2a9fc0','#5fd0dc','#1b5f98'; G='#f2b632'
    f([(700,1000),(560,1180),(640,1340),(860,1400),(900,1500),(780,1570),(640,1600),(560,1700),(700,1690),(900,1650),(1060,1540),(1040,1380),(900,1260),(930,1120),(980,1000)],T,60,puff=80,cord=K,cw=11); 
    for q in([(760,1060),(660,1190),(760,1300),(940,1380),(960,1490),(840,1590)],[(840,1060),(780,1180),(860,1270),(1000,1400)]): A.cord(q,14,TL,True)
    # arms
    for s in(-1,1):
        X=lambda x:800+s*x; f(ribbon([(X(240),720),(X(520),800),(X(610),560),(X(560),400)],[210,170,140,116],True),T,30*s,False,puff=80,cord=K,cw=11); f(ribbon([(X(610),520),(X(588),430)],[158,146],False),G,90,False,puff=36,cord=K,cw=9); f(ell(X(550),330,96,86),T,20*s,False,puff=60,cord=K,cw=11)
        for k,(dx,dy,a) in enumerate(((-100,-10,-50),(-62,-92,-20),(4,-120,4),(72,-88,28))): bx,by=X(550+dx*.72),330+dy*.6; d=np.array([s*math.sin(math.radians(a)),-math.cos(math.radians(a))]); f(ribbon([(bx,by),tuple(np.array([bx,by])+d*100)],[60,50],False),T,60,False,puff=26,cord=K,cw=9); e=np.array([bx,by])+d*108; n=np.array([-d[1],d[0]]); f([tuple(e-n*24),tuple(e+d*66),tuple(e+n*24)],'#ffe9b8',80,False,puff=12,cord=K,cw=7)
    f([(520,690),(560,600),(800,560),(1040,600),(1080,690),(1010,900),(960,1040),(800,1080),(640,1040),(590,900)],T,70,puff=120,cord=K,cw=11); f([(660,760),(800,740),(940,760),(920,960),(800,1010),(680,960)],TL,88,puff=50); A.cord([(660,800),(730,850),(800,820),(870,850),(940,800)],10,TD,True)
    f([(610,960),(800,1010),(990,960),(972,1050),(800,1096),(628,1050)],'#c8202c',10,puff=30,cord=G,cw=12)
    # head
    for s in(-1,1): X=lambda x:800+s*x; f([(X(262),330),(X(420),240),(X(400),380),(X(276),450)],T,30*s,puff=30,cord=K,cw=9); a=np.linspace(0,2*np.pi,30); A.cord(np.stack([X(356)+34*np.cos(a),452+40*np.sin(a)],1),13,G)
    f([(740,130),(690,60),(740,-0+20),(830,14),(900,70),(860,140)],K,60,puff=40); f([(730,128),(870,128),(880,164),(720,164)],G,90,puff=16,cord=K,cw=7)
    f([(530,360),(560,230),(680,160),(800,146),(920,160),(1040,230),(1070,360),(1050,500),(950,620),(800,660),(650,620),(550,500)],T,14,puff=130,cord=K,cw=11)
    f([(560,470),(640,520),(800,500),(960,520),(1040,470),(1020,600),(900,690),(850,800),(800,850),(750,800),(700,690),(580,600)],K,80,puff=50)
    M=f([(600,480),(700,500),(800,492),(900,500),(1000,480),(960,600),(800,650),(640,600)],'#8c1230',10,puff=20,cord=K,cw=9); f([(660,610),(800,560),(940,610),(800,660)],'#f0606a',20,puff=20,clip=M)
    for i in range(8): x=634+i*47.5; f([(x-24,478),(x+24,478),(x,548 if i in(1,6) else 520)],'#fffdf2',88,False,puff=8,clip=M,tw=7,cord=None)
    for i in range(6): x=690+i*44; f([(x-18,650),(x+18,650),(x,604)],'#fffdf2',88,False,puff=8,clip=M,tw=7)
    for s in(-1,1):
        X=lambda x:800+s*x; f([(X(50),372),(X(90),290),(X(190),282),(X(226),350),(X(170),410),(X(90),412)],'#ffe04a',80,puff=30,cord=K,cw=9); f(ell(X(126),362,30,36),K,30,False,puff=14); f(ell(X(126)-10,348,10),'#ffffff',10,False,puff=6,tw=6); f([(X(26),330),(X(60),262),(X(200),214),(X(268),270),(X(180),276),(X(80),318)],K,30*s,puff=20)
    f([(740,430),(760,380),(800,360),(840,380),(860,430),(830,462),(770,462)],TL,20,puff=36,cord=K,cw=8); f(ell(800,232,34,40),'#e02840',50,False,puff=22,cord=G,cw=9)
    A.save('art/jinn.png',border='#101a3e')
if __name__=='__main__':
    import time; t=time.time(); rider(); jinn(); print(time.time()-t); S=np.full((1500,2700,3),(120,150,170),np.uint8)
    for n,x,y,hh in(('rider',0,200,1000),('jinn',1330,0,1480)):
        a=cv2.imread(f'art/{n}.png',-1); a=cv2.resize(a,None,fx=hh/a.shape[0],fy=hh/a.shape[0],interpolation=3); h,w=min(a.shape[0],1500-y),min(a.shape[1],2700-x); al=a[:h,:w,3:]/255.; S[y:y+h,x:x+w]=S[y:y+h,x:x+w]*(1-al)+a[:h,:w,:3]*al
    cv2.imwrite('out/sheet5.jpg',S)
