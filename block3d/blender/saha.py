import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from setkit import *
s=Set('saha',11); R=s.R; s.core=[(-9.5,9.5,-10,12),(9.4,15.5,4,12),(-16,-9.4,2.5,11)]; PI=math.pi
# ساحة المدينة: بلاط دائري نصف قطر 9، قاعدة التمثال بالمركز (الارتفاع 1.25)، بيوت ملونة دايرها، والطريق يطلع من +z
s.box(300,.2,300,0,-.25,0,'#6fae4e',r=0,to='far')
def ring(r0,r1,y,c,n=48,g='near',jit=.05,a0=0,a1=2*PI):
    for i in range(n):
        a,b=a0+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n; b_=b-.006*9/r1; P=[(math.cos(a)*r0,math.sin(a)*r0),(math.cos(a)*r1,math.sin(a)*r1),(math.cos(b_)*r1,math.sin(b_)*r1),(math.cos(b_)*r0,math.sin(b_)*r0)]
        b=bmesh.new(); v=[b.verts.new((x,-z,y)) for x,z in P]; f=b.faces.new(v[::-1]); 
        if f.normal.z<0 or True: bmesh.ops.recalc_face_normals(b,faces=b.faces[:]); f.normal_update(); (f.normal.z<0) and f.normal_flip()
        s._bm(b,c,g,jit)
s.cyl(9.3,.1,0,-.115,0,'#8a8078',n=64)
for k,(r0,r1,c) in enumerate(((1.2,2.4,'#e8c890'),(2.45,3.9,'#d8a878'),(3.95,5.6,'#e8d4a8'),(5.65,7.4,'#d0a080'),(7.45,9.2,'#e4cfa6'))): ring(r0,r1,0,c,n=16+k*8)
ring(9.25,9.7,.06,'#f4ecdc',n=60); ring(9.75,13.0,-.02,'#7a7c86',n=48,g='mid',jit=.02); ring(13.05,14.6,.05,'#d8ccb8',n=60,g='mid')
s.box(7,.1,60,0,-.145,42,'#7a7c86',r=0,to='mid'); [s.box(.16,.012,1.8,0,-.018,14+i*4,'#f0e2b0',r=0,to='mid') for i in range(14)]; [s.box(1.5,.12,60,k*4.4,-.06,43,'#d8ccb8',r=0,to='mid') for k in(-1,1)]
# pedestal
s.cyl(1.15,.22,0,0,0,'#cfc6b6',n=8); s.cyl(.92,.80,0,.2,0,'#e4dccc',r2=.80,n=8); s.cyl(.98,.22,0,1.0,0,'#cfc6b6',n=8); s.box(.95,.42,.06,0,.42,.86,'#b08a3a',r=.03,rot=(-.13,0,0))
def house(ang,rad,w,h,wall,roof,door,shop=None,d=6,lit=True):
    a=ang*PI/180; s.at(math.sin(a)*rad,0,math.cos(a)*rad,PI+a if False else a+PI); W=lambda c,k:tuple(v*k for v in hx(c))
    s.box(w,h,d,0,0,-d/2,wall,r=.04); s.box(w+.12,.5,d+.12,0,0,-d/2,'#a89a8c',r=.03)
    T=h+w*.52; s.poly([(-w/2,h),(w/2,h),(0,T)],d,0,0,-d/2,wall,r=0); L=math.hypot(w/2+.35,T-h+.25); an=math.atan2(T-h,w/2)
    for k in(-1,1): s.box(L+.15,.2,d+.9,k*(w/4+.12),(h+T)/2-.02,-d/2+.1,roof,r=.05,rot=(0,0,-k*an)); s.box(L+.15,.24,.12,k*(w/4+.12),(h+T)/2-.08,.52,'#f6efe2',r=.02,rot=(0,0,-k*an))
    for k in(-1,1): s.box(.18,h,.14,k*(w/2-.02),0,.0,'#f6efe2',r=.02)
    s.box(w+.1,.16,.12,0,h*.5+.15,.02,'#f6efe2',r=.02)
    def win(x,y,ww,wh,on):
        s.box(ww+.24,wh+.24,.1,x,y-.12,.03,'#f6efe2',r=.02); s.box(ww,wh,.06,x,y,.07,'@win' if on else '@dark',r=0); s.box(.05,wh,.04,x,y,.11,'#f6efe2',r=0); s.box(ww,.05,.04,x,y+wh/2,.11,'#f6efe2',r=0); s.box(ww+.3,.16,.26,x,y-.30,.16,door,r=.03)
        for i in range(4): s.sph(.10,x-ww/2+.1+i*(ww-.2)/3,y-.10,.18,R.choice(['#e8506a','#f0c23a','#fff','#e87a3a']),n=8)
    for x in(-w*.26,w*.26): win(x,h*.5+.75,.9,1.15,R.random()>.4 and lit)
    win(0,h+.35,.7,.8,R.random()>.5 and lit)
    if shop:
        s.box(w*.86,2.3,.1,0,.1,.04,'#f6efe2',r=.03); s.box(w*.50,1.55,.06,-w*.14,.62,.09,'@win',r=0); s.box(w*.24,2.05,.10,w*.28,.1,.08,door,r=.03); s.sph(.05,w*.20,1.1,.2,'#e2b34a')
        n=8
        for i in range(n): s.box(w*.9/n,.07,1.25,-w*.45+w*.9*(i+.5)/n,2.62,.62,shop if i%2 else '#fff6e6',r=.01,rot=(.36,0,0)); s.box(w*.9/n,.26,.04,-w*.45+w*.9*(i+.5)/n,2.28,1.21,shop if i%2 else '#fff6e6',r=.01)
        s.box(w*.8,.56,.10,0,h*.5+.02,.10,W(shop,.8),r=.04)
    else:
        s.box(1.25,2.3,.1,0,.1,.03,'#f6efe2',r=.02); s.box(1.0,2.1,.1,0,.1,.08,door,r=.03); s.sph(.05,.36,1.1,.18,'#e2b34a'); s.box(1.7,.12,.8,0,2.5,.4,roof,r=.03); s.box(1.5,.14,.7,0,0,.4,'#c9bfae',r=.03); s.box(.14,.22,.14,.85,1.95,.14,'@lampw',r=.02)
        for x in(-w*.32,w*.32): win(x,.95,.8,1.05,R.random()>.5 and lit)
    s.at()
H=[(28,16.6,5.2,5.4,'#f0a860','#8a4438','#2f6f78',None),(56,16.4,5.6,5.0,'#8fc8d0','#4a5676','#d85a3a','#e0503a'),(84,16.6,5.0,6.0,'#f4d27a','#9a4a3a','#3a6a8a',None),(110,16.6,5.2,5.2,'#e88a8a','#5a4664','#3a7a5a',None),(136,17,5.4,5.8,'#a8d08a','#7a4a34','#a83a4a',None),(163,17.4,5.6,6.4,'#f6e4c0','#3f6a78','#8a4a2a',None),(191,17.4,5.4,5.6,'#b8a0d8','#4a4a66','#e0a03a',None),(217,17,5.2,6.0,'#f0b8a0','#8a3a3a','#2f6f58',None),(243,16.6,5.2,5.2,'#88b8e8','#6a4636','#e8c04a',None),(269,16.6,5.4,5.6,'#f4c890','#465a6e','#b8403a',None),(297,16.4,5.8,5.0,'#f2e2b0','#a8503a','#5a3a2a','#3a8a6a'),(332,16.6,5.2,5.6,'#d8a0b0','#5a4a44','#3a6a78',None)]
for h in H: house(*h[:7],shop=h[7])
for i in range(26):
    a=(i+.5)/26*2*PI; 
    if math.cos(a)>.86: continue
    r=R.uniform(26,31); s.at(math.sin(a)*r,0,math.cos(a)*r,a+PI); c=R.choice(['#e8b070','#a8c8d8','#e8d08a','#d89a98','#b8c8a0','#c8b0d8']); w=R.uniform(4,6); hh=R.uniform(6,10); s.box(w,hh,5,0,0,0,c,r=0,to='far'); s.poly([(-w/2-.3,hh),(w/2+.3,hh),(0,hh+w*.5)],5.4,0,0,0,R.choice(['#8a4438','#4a5676','#6a4636']),r=0,to='far'); [s.box(.7,1.0,.1,x,y,2.52,'@win2' if R.random()>.5 else '@dark',r=0) for x in(-1.1,1.1) for y in(hh-1.8,hh-4)]; s.at()
for i in range(40): a=R.uniform(.5,2*PI-.5); r=R.uniform(36,70); s.pine(math.sin(a)*r,math.cos(a)*r,R.uniform(8,15),far=True,c=R.choice(['#3a7a55','#458a60','#2f6b4a']))
for i in range(9): a=.7+i*(2*PI-1.4)/8; b_=R.uniform(90,130); s.sph(R.uniform(26,44),math.sin(a)*b_,-8,math.cos(a)*b_,R.choice(['#5a9a5a','#6aaa62','#4a8a58']),(1.4,.7,1),n=20,to='far')
# lamps, benches, trees, planters, bunting
LP=[(-5.8,5.8),(5.8,5.8),(-6.2,-5.2),(6.2,-5.2)]
for x,z in LP:
    s.cyl(.17,.3,x,0,z,'#2c3a44',n=12); s.cyl(.06,3.7,x,.2,z,'#2c3a44',n=10); s.cyl(.22,.08,x,3.86,z,'#2c3a44',n=14); s.sph(.24,x,4.16,z,'@lamp',n=16); s.cyl(.26,.10,x,4.36,z,'#2c3a44',r2=.05,n=14)
s.cyl(.09,6.2,3.3,0,-1.6,'#2c3a44',n=10); s.box(.9,.5,.5,3.0,6.0,-1.2,'#2c3a44',r=.05,rot=(.7,.9,0)); s.sph(.22,2.86,6.02,-1.0,'@spot',n=12)
for a in(40,140,220,320):
    q=a*PI/180; s.at(math.sin(q)*7.9,0,math.cos(q)*7.9,q+PI); [s.box(1.7,.05,.12,0,.44,-.16+i*.15,'#b8743c',r=.01) for i in range(3)]; [s.box(1.7,.13,.05,0,.60+i*.17,-.26,'#b8743c',r=.01) for i in range(2)]; [s.box(.08,.44,.5,k*.7,0,-.02,'#2c3a44',r=.02) for k in(-1,1)]; [s.box(.07,.5,.06,k*.7,.4,-.29,'#2c3a44',r=.02) for k in(-1,1)]; s.at()
for a in(75,180,285):
    q=a*PI/180; x,z=math.sin(q)*8.0,math.cos(q)*8.0; s.cyl(.75,.5,x,0,z,'#d8896a',r2=.85,n=16); s.cyl(.70,.06,x,.46,z,'#5a3a2a',n=16); s.tree(x,z,3.4,y=.4,c='#6ab04a')
for x,z in((-13.6,9.6),(13.6,9.6),(-15,-3),(15,-3.5)): s.tree(x,z,4.2,c='#5fa04a')
for (a,b) in ((0,1),(1,3),(3,2),(2,0)):
    p,q=LP[a],LP[b]; n=22; pts=[(p[0]+(q[0]-p[0])*i/n,3.75-1.0*math.sin(PI*i/n)*.75,p[1]+(q[1]-p[1])*i/n) for i in range(n+1)]; s.tube(pts,.012,'#3a3a40',n=5); an=math.atan2(q[0]-p[0],q[1]-p[1])+PI/2
    for i in range(1,n): x,y,z=pts[i]; s.poly([(-.13,0),(.13,0),(0,-.30)],.012,x,y,z,['#e8503a','#f0c23a','#3a9ab0','#f6efe2','#6ab04a'][i%5],rot=(0,an,0),r=0)
moods={'day':dict(sky='#a8d4ff',skyI=1.0,lights=[('sun',(-.55,.70,.50),'#fff0d2',4.4,.04)],emit=dict(win=('#8fc0dc',.7),dark=('#7aa6c4',.5),win2=('#9cc8e0',.6),lamp=('#fff6e0',.8),lampw=('#fff6e0',.7),spot=('#e8e4d8',.5))),
 'dusk':dict(sky='#9a86c8',skyI=.8,lights=[('sun',(-.80,.22,.42),'#ff9450',3.6,.05)]+[('pt',(x,4.16,z),'#ffb860',90,.2) for x,z in LP],emit=dict(win=('#ffb050',1.8),dark=('#5a5a90',.5),win2=('#ffb050',1.4),lamp=('#ffd890',9),lampw=('#ffcf80',7),spot=('#e8e4d8',.3)),vis=dict(win=1.2,lamp=2.4,lampw=1.8,win2=1.1)),
 'night':dict(sky='#2a4a8c',skyI=.36,lights=[('sun',(.45,.70,-.40),'#8fb2ff',1.3,.05),('spot',(2.86,6.0,-1.0),'#ffe6b0',900,(-.2,0,3.4),.62)]+[('pt',(x,4.16,z),'#ffb45a',80,.2) for x,z in LP],emit=dict(win=('#ffa840',1.8),dark=('#22335c',.25),win2=('#ffa840',1.3),lamp=('#ffd890',10),lampw=('#ffcf80',8),spot=('#fff0c8',16)),vis=dict(win=1.15,lamp=2.8,lampw=2.2,spot=3.4,dark=.35,win2=1.0))}
s.bake(moods,res=(2048,1024,1024),spp=int(os.environ.get('SPP','16')),only=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None)
