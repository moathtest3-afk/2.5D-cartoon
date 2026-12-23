from org import *
W,H,spp,out=arg('W',1080),arg('H',1920),arg('spp',12),arg('out','out/s3.exr'); reset(); R=np.random.default_rng(2)
m=pbr('m','#cccccc',.9); dk=pbr('dk','#111111',.9); wi=pbr('wi','#ffffff',.9)
def T(o,k): o.pass_index=k; return o
T(mesh('fl',[(-30,-14,0),(30,-14,0),(30,140,0),(-30,140,0)],[(0,1,2,3)],m,smooth=False),1)
for sd in(-1,1):
    for i in range(14):
        y=-3+i*4.4; x=sd*3.5; T(lathe('col',[(.42,0),(.42,.25),(.32,.34),(.29,.5),(.27,3.5),(.30,3.7),(.44,3.9),(.44,4.15)],m,40,loc=(x,y,0)),2)
        h=R.uniform(8.5,12.5); X=sd*(3.2+3); T(box('b',(6,4.34,h-4.1),m,.02,loc=(X,y+2.2,4.1+(h-4.1)/2)),3); T(box('co',(6.3,4.4,.28),m,.02,loc=(X-sd*.12,y+2.2,h)),3); T(box('co',(6.25,4.4,.2),m,.02,loc=(X-sd*.1,y+2.2,4.2)),3)
        for r in range(int((h-4.8)/2.2)):
            z=5.0+r*2.2
            for q in(-1,1):
                yy=y+2.2+q*1.05; lit=R.random()<.30; T(box('w',(.12,.8,1.35),m,.01,loc=(sd*3.2,yy,z+.72)),20 if lit else 21); T(box('sh',(.35,1.0,.08),m,.01,loc=(sd*3.08,yy,z+1.46)),3)
                if R.random()<.55: T(box('sl',(.05,.42,1.3),m,.01,loc=(sd*2.95,yy-.62,z+.72),rot=(0,0,sd*.5)),3)
            if r==0 and i%2==0:
                T(box('ba',(.95,3.2,.12),m,.02,loc=(sd*2.75,y+2.2,z-.12)),3); T(box('rl',(.05,3.2,.05),m,.01,loc=(sd*2.3,y+2.2,z+.75)),3); [T(box('rb',(.035,.035,.8),m,.0,loc=(sd*2.3,y+.65+.26*k,z+.35)),3) for k in range(13)]
        T(box('back',(.2,4.4,4.1),m,.01,loc=(sd*6.2,y+2.2,2.05)),4)
for x,y in((-2.35,3.2),(2.35,12)): T(tube('po',[(x,y,0),(x,y,4.6)],np.array([.09,.05]),m,12),5); T(tube('ar',catmull([(x,y,4.5),(x*.86,y,4.95),(x*.62,y,4.8)],10),.035,m,8),5); T(sphere('lp',.2,m,(x*.62,y,4.62),20),20)
for y in(2,9,15): T(tube('wi',catmull([(-3.2,y,8.2),(0,y+.5,7.1),(3.2,y+1,8.0)],20),.015,m,5),6)
light('SUN',(0,0,0),4,'#ffffff',0.001,target=(-10.5,-13,-9.2)); world(color='#000000',strength=0); camera((.25,-10.2,1.25),(0,0,3.55),36/2/math.tan(math.radians(27)))
setup(W,H,spp,bounces=1,denoise=False,passes=('use_pass_object_index','use_pass_normal','use_pass_z','use_pass_diffuse_direct','use_pass_diffuse_color')); render_exr(out)
