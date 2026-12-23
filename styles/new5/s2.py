from org import *
W,H,spp,out=arg('W',1080),arg('H',1920),arg('spp',12),arg('out','out/s2.exr'); reset(); R=np.random.default_rng(6)
c=lambda n,h: pbr(n,h,.9); WL=[c(f'w{i}',h) for i,h in enumerate(('#e8b27a','#d99a62','#f0c890','#c98458','#e6a877','#f3d3a4'))]; WD,DK,TU,TD,GO,LF,LF2,TR,RED,WHI=[c(*q) for q in(('wd','#8a4f38'),('dk','#4a3358'),('tu','#2fa7ad'),('td','#1f7f96'),('go','#f3bd4a'),('lf','#4f9a5a'),('lf2','#38794f'),('tr','#8c5a44'),('rd','#d8483a'),('wh','#fff0dc'))]
def T(o,k): o.pass_index=k; return o
T(mesh('gr',[(-200,-5,-9),(200,-5,-9),(200,400,-9),(-200,400,-9)],[(0,1,2,3)],WL[1],smooth=False),1); T(mesh('rv',[(9,-5,-8.9),(26,-5,-8.9),(48,400,-8.9),(-8,400,-8.9)],[(0,1,2,3)],TU,smooth=False),7)
def palm(x,y,z,h):
    p=catmull([(x,y,z),(x+.15*h*R.normal(0,.5),y,z+h*.5),(x+.12*h*R.normal(0,1),y,z+h)],8); T(tube('t',p,np.linspace(.20,.13,len(p)),TR,8),3); q=p[-1]
    for i in range(11): a=i/11*2*np.pi+R.random()*.4; l=R.uniform(1.7,2.3); d=np.array([math.cos(a),math.sin(a),0]); g=catmull([q,q+d*l*.45+(0,0,.55),q+d*l*.85+(0,0,.15),q+d*l*1.02-(0,0,.75)],7); sd=np.array([-d[1],d[0],0]); w=np.interp(np.linspace(0,1,len(g)),[0,.3,.8,1],[.06,.32,.26,.02])[:,None]; T(surf('lf',np.stack([g-sd*w-(0,0,.12),g,g+sd*w-(0,0,.12)],1),LF if i%2 else LF2,smooth=False),4)
    for k in range(5): T(sphere('dt',.15,GO,q+(R.normal(0,.2),-.15,-.35-R.random()*.2),10),3)
def house(x,y,w,d,h,m,z=-9):
    T(box('h',(w,d,h),m,.0,loc=(x,y,z+h/2)),2); t=z+h
    for sx,sy,lx,ly in((0,-1,w,.25),(0,1,w,.25),(-1,0,.25,d),(1,0,.25,d)): T(box('p',(lx+.1,ly+.1,.55),m,.0,loc=(x+sx*(w/2-.1),y+sy*(d/2-.1),t+.25)),2)
    nx=max(1,int(w/1.7)); nz=max(1,int(h/2.4))
    for i in range(nx):
        for j in range(nz):
            X=x-w/2+(i+.5)*w/nx; Z=t-1.5-j*2.3; r=R.random()
            if r<.25: T(box('b',(1.15,.8,1.6),WD,.0,loc=(X,y-d/2-.35,Z)),2); [T(box('g',(.22,.06,.9),GO if k!=1 else TU,.0,loc=(X-.33+.33*k,y-d/2-.77,Z+.1)),2) for k in range(3)]
            elif r<.85: T(box('w',(.6,.1,1.0),DK,.0,loc=(X,y-d/2-.02,Z)),2); T(box('w',(.8,.35,.1),WD,.0,loc=(X,y-d/2-.12,Z+.6)),2)
    r=R.random()
    if r<.3: T(sphere('tank',.55,WHI,(x+w*.2,y,t+.8),20,scale=(1,1,1.1)),2)
    elif r<.55: T(tube('ln',[(x-w*.4,y,t+1.5),(x+w*.4,y,t+1.5)],.03,DK,5),2); [T(box('cl',(.55,.03,.8),[RED,WHI,TU][k%3],.0,loc=(x-w*.3+k*.68,y,t+1.1)),2) for k in range(int(w*.7/.68))]
    elif r<.7: T(box('rm',(w*.45,d*.4,1.7),m,.0,loc=(x-w*.2,y+d*.2,t+.85)),2)
for r in range(13):
    y=9+r*5.2+r*r*.35; x=-34-r*3
    while x<34+r*3:
        w=R.uniform(4,7); X=x+w/2; lo,hi=9-4.0*(y/60)*0+ -1.5-(y*.02), 27+y*.04
        if not (lo-1<X<hi): house(X,y+R.uniform(-1,1),w,R.uniform(4,5.5),R.uniform(4,7.4)*(1+.05*r*.4),WL[R.integers(6)]); 
        if R.random()<.28 and not(lo<x<hi): palm(x-.2,y-2.9,-9,R.uniform(7,10))
        x+=w+R.uniform(.3,1.6)
def dome(x,y,z,r): T(lathe('d',[(r*1.0,0),(r*1.06,r*.35),(r*1.02,r*.75),(r*.78,r*1.2),(r*.40,r*1.55),(r*.10,r*1.85),(.02,r*2.0)],TU,48,loc=(x,y,z)),5); T(lathe('dr',[(r*1.08,-1.6),(r*1.08,0),(r*1.14,0),(r*1.14,.35),(r,.35)],GO,48,loc=(x,y,z)),5); T(tube('fi',[(x,y,z+r*1.95),(x,y,z+r*2.5)],.08,GO,8),5); T(box('bs',(r*3,r*3,7),WL[2],0,loc=(x,y,z-5)),2)
dome(4.6,40,-1.6,2.9); dome(-24,58,.6,3.6); dome(33,62,.5,3.4)
for x,y,h in((9.0,41,15.5),(-30,60,19),(40,66,18)): T(lathe('mn',[(1.0,0),(.85,h*.62),(1.35,h*.66),(1.35,h*.70),(.72,h*.70),(.66,h*.86),(.95,h*.88),(.80,h*.94),(.3,h*1.0),(.02,h*1.06)],WL[5],24,loc=(x,y,-9)),5); T(lathe('mb',[(.93,h*.50),(.93,h*.56)],TD,24,loc=(x,y,-9)),5)
# our roof
T(box('pa',(14,.7,1.0),WL[0],.0,loc=(0,-.2,-.62)),8); [T(box('pc',(1.25,.86,.24),WL[2],.02,loc=(-6.5+i*1.3,-.2,-.05)),8) for i in range(11)]; [T(box('ti',(.5,.1,.42),TU if i%2 else TD,.0,loc=(-6.5+i*1.3,-.56,-.62)),8) for i in range(11)]
light('SUN',(0,0,0),4,'#ffffff',.001,target=(-9,4.5,-7)); world(color='#000000',strength=0); camera((0,-7.6,1.75),(0,0,2.55),36/2/math.tan(math.radians(25)))
setup(W,H,spp,bounces=1,denoise=False,passes=('use_pass_object_index','use_pass_normal','use_pass_z','use_pass_diffuse_direct','use_pass_diffuse_color')); render_exr(out)
