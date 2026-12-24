import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from setkit import *
s=Set('balda',9); R=s.R; PI=math.pi; s.core=[(-13,13,16,46)]
# مدينة العملاق: دائرة كونكريت بالمركز (العملاق بـ0,0)، كشافات دايرها r=21، شارع رئيسي z 22..75 بيوت على الجهتين، بساتين وحفرة عند x=-90، غرفة كهرباء x=140
# الگاع بيها فتحة مربعة فوگ الحفرة (x=-90) حتى تبين من جوه
s.box(108,.2,420,-156,-.3,0,'#5a7f4c',r=0,to='far'); s.box(288,.2,420,66,-.3,0,'#5a7f4c',r=0,to='far'); s.box(24,.2,198,-90,-.3,-111,'#5a7f4c',r=0,to='far'); s.box(24,.2,198,-90,-.3,111,'#5a7f4c',r=0,to='far')
def away(x,z,need):
    # يبعّد التلال عن منطقة الحفرة والوحش
    dx,dz=x+90,z+35; d=math.hypot(dx,dz)
    return (x,z) if d>=need else (-90+dx/d*need,-35+dz/d*need)
s.cyl(17,.5,0,-.35,0,'#8a8c94',n=64,to='mid'); s.cyl(15.6,.52,0,-.33,0,'#9a9ca4',n=64,to='mid')
for i in range(24): a=i/24*2*PI; s.box(.5,.06,3.0,math.sin(a)*13.8,.17,math.cos(a)*13.8,'#e8b83a' if i%2 else '#3a3c44',r=0,rot=(0,a,0),to='mid')
for i in range(40):
    a=(i+.5)/40*2*PI
    if abs(math.sin(a)*19)<4.2 and math.cos(a)>0: continue
    s.box(2.7,1.0,.4,math.sin(a)*18.6,0,math.cos(a)*18.6,'#b8b4ac',r=.05,rot=(0,a,0),to='mid')
# شارع
s.box(9,.10,64,0,-.10,50,'#5c606c',r=0); [s.box(.2,.012,2.2,0,.003,20+i*4.4,'#f0e2b0',r=0) for i in range(14)]
for k in(-1,1):
    s.box(2.4,.16,64,k*5.7,-.04,50,'#cfc4b2',r=.02); s.box(.22,.18,64,k*4.5,-.04,50,'#e8e0d0',r=.02)
def house(x,z,ry,w,h,wall,roof,door,lit=True,far=False):
    s.at(x,0,z,ry); t='far' if far else None; d=6
    s.box(w,h,d,0,0,-d/2,wall,r=.05,to=t); s.box(w+.15,.5,d+.15,0,0,-d/2,'#a89a8c',r=.03,to=t); T=h+w*.50; s.poly([(-w/2,h),(w/2,h),(0,T)],d,0,0,-d/2,wall,r=0,to=t); L=math.hypot(w/2+.35,T-h+.25); an=math.atan2(T-h,w/2)
    for k in(-1,1): s.box(L+.15,.2,d+.9,k*(w/4+.12),(h+T)/2-.02,-d/2+.1,roof,r=.05,rot=(0,0,-k*an),to=t); s.box(L+.15,.24,.12,k*(w/4+.12),(h+T)/2-.08,.52,'#f6efe2',r=.02,rot=(0,0,-k*an),to=t)
    def win(x,y,ww,wh,on):
        s.box(ww+.24,wh+.24,.1,x,y-.12,.03,'#f6efe2',r=.02,to=t); s.box(ww,wh,.06,x,y,.07,'@win' if on else '@dark',r=0); s.box(.05,wh,.04,x,y,.11,'#f6efe2',r=0,to=t); s.box(ww,.05,.04,x,y+wh/2,.11,'#f6efe2',r=0,to=t); s.box(ww+.3,.14,.24,x,y-.28,.15,door,r=.03,to=t)
    for q in(-w*.26,w*.26): win(q,h*.5+.75,.9,1.15,R.random()>.35 and lit)
    win(0,h+.35,.7,.8,R.random()>.4 and lit)
    s.box(1.25,2.3,.1,0,.1,.03,'#f6efe2',r=.02,to=t); s.box(1.0,2.1,.1,0,.1,.08,door,r=.03,to=t); s.box(1.7,.12,.8,0,2.5,.4,roof,r=.03,to=t); s.box(1.5,.14,.7,0,0,.4,'#c9bfae',r=.03,to=t); s.box(.14,.22,.14,.85,1.95,.14,'@lampw',r=.02)
    for q in(-w*.33,w*.33): win(q,.95,.8,1.05,R.random()>.4 and lit)
    s.at()
W=['#e8a868','#8fbcc8','#ecc878','#d88a88','#a8c48a','#efdcb8','#a898cc','#e8a890','#88b0dc']; Q=['#8a4438','#4a5676','#6a4636','#3f6a78','#5a4664']; DR=['#2f6f78','#d85a3a','#3a6a8a','#a83a4a','#e0a03a','#2f6f58']
for i in range(8):
    z=24+i*7.0
    for k in(-1,1): house(k*(7.4+R.uniform(0,.5)),z+R.uniform(-.4,.4),-k*PI/2,R.uniform(5.2,5.9),R.uniform(4.6,6.2),W[(i*2+(k>0))%9],R.choice(Q),R.choice(DR))
for i in range(60):
    a=R.uniform(0,2*PI); r=R.uniform(30,72); x,z=math.sin(a)*r,math.cos(a)*r
    if abs(x)<16 and z>10: continue
    if z<-20 and abs(x)<14: continue
    if x<-52: continue
    c=R.choice(W); w=R.uniform(5,7); h=R.uniform(4.5,8); s.at(x,0,z,R.choice((0,PI/2,-PI/2,PI))); s.box(w,h,6,0,0,0,c,r=0,to='far'); s.poly([(-w/2-.3,h),(w/2+.3,h),(0,h+w*.5)],6.5,0,0,0,R.choice(Q),r=0,to='far'); [s.box(.9,1.1,.1,q,y,sg*3.02,'@win2' if R.random()>.45 else '@dark',r=0) for q in(-1.5,1.5) for y in(1.2,h-1.8) for sg in(-1,1)]; s.at()
# أعمدة شارع، أشجار، مقاعد، صندوگ بريد
for i in range(5):
    for k in(-1,1):
        z=26+i*10.5+(k>0)*4; s.cyl(.10,4.2,k*4.95,.1,z,'#2c3a44',n=10); s.box(.9,.10,.12,k*4.6,4.25,z,'#2c3a44',r=.02); s.sph(.20,k*4.2,4.12,z,'@lamp',n=12); s.cyl(.25,.10,k*4.2,4.22,z,'#2c3a44',r2=.06,n=12)
for i in range(6):
    for k in(-1,1): z=29+i*9.5+(k<0)*3; s.tree(k*6.0,z,R.uniform(2.6,3.4),y=.1,c=R.choice(['#5fa04a','#6ab04a','#4f9450']))
s.at(4.95,0,33.0,-PI/2); s.box(.5,.55,.4,0,.9,0,'#d8483a',r=.12); s.box(.10,.9,.10,0,.05,0,'#6a4a30',r=.02); s.at()
for i in range(70):
    a=R.uniform(0,2*PI); r=R.uniform(76,150); q=(R.uniform(9,17),R.choice(['#3a7a55','#458a60','#2f6b4a'])); x,z=math.sin(a)*r,math.cos(a)*r
    if abs(x+90)<34 and -75<z<75: continue
    s.pine(x,z,q[0],far=True,c=q[1])
for i in range(18):
    a=PI+(-1.5+i*.176); r=R.uniform(150,175); q=R.uniform(38,58); x,z=away(math.sin(a)*r,math.cos(a)*r,q*1.45+62); s.sph(q,x,-6,z,R.choice(['#6a7ea0','#5a7090','#7286a6']),(1.3,R.uniform(.9,1.35),1),n=16,to='far',lump=.35)
for i in range(16): a=R.uniform(-1.4,1.4); r=R.uniform(160,185); q=R.uniform(30,44); x,z=away(math.sin(a)*r,math.cos(a)*r,q*1.6+55); s.sph(q,x,-10,z,'#5a8a68',(1.5,.6,1),n=16,to='far')
# البساتين والحفرة x=-90
X=-90
def cr(x,z):
    r=math.hypot(x-X,z); return -3.2*max(0,1-(r/9)**2)+1.1*math.exp(-((r-9.8)/1.5)**2)+.06*math.sin(x*1.3+z)*math.cos(z*.9)
s.terrain(X-26,X+26,-26,26,(70,70),cr,'#7a5c40',to='mid')
for i in range(60): a=R.uniform(0,2*PI); r=R.uniform(3,12.5); x,z=X+math.sin(a)*r,math.cos(a)*r; s.sph(R.uniform(.2,.75),x,cr(x,z)+.05,z,R.choice(['#6a5a50','#7d6a5a','#5a4c44']),(1,.8,1),n=8,to='mid',lump=.4)
for i in range(34):
    a=R.uniform(0,2*PI); r=R.uniform(14.5,25)
    if abs(math.sin(a)*r)<3.5 and math.cos(a)>0: continue
    x,z=X+math.sin(a)*r,math.cos(a)*r; s.tree(x,z,R.uniform(3.6,5),y=0,c=R.choice(['#5fa04a','#4f9450','#78a84a']))
# غرفة الكهرباء x=140
s.at(140,0,0); s.box(7,.1,7,0,-.1,0,'#7a7f88',r=0); s.box(7,4,.2,0,0,-3,'#8c98a0',r=0); s.box(.2,4,7,-3.4,0,0,'#7f8b94',r=0); s.box(.2,4,7,3.4,0,0,'#7f8b94',r=0); s.box(7,.2,7,0,4,0,'#6a747c',r=0); s.box(2.6,1.3,.1,1.5,1.35,-2.92,'#22303c',r=.02); s.box(2.4,1.1,.06,1.5,1.45,-2.87,'@view',r=0); [s.box(.07,1.1,.08,1.5+q,1.45,-2.83,'#22303c',r=0) for q in(-.6,0,.6)]
s.box(2.6,2.3,.5,-1.3,0,-2.65,'#4f6a78',r=.05); s.box(2.4,.9,.06,-1.3,1.2,-2.38,'#38505c',r=.02)
for i in range(7):
    for j in range(2): s.sph(.06,-2.2+i*.3,1.42+j*.32,-2.33,'@g' if (i+j)%3 else '@red',n=8)
s.box(.5,.8,.12,-1.3,.25,-2.36,'#e8b83a',r=.03); s.box(1.1,.95,.6,.2,0,-2.4,'#4f6a78',r=.04); s.box(1.0,.06,.62,.2,.95,-2.35,'#c8ccd0',r=.02)
for y in(3.2,3.5): s.tube([(-3.3,y,-2.7),(3.3,y,-2.7)],.06,'#b8703a')
s.box(1.6,.08,.3,0,3.92,-.5,'@tube',r=.02); s.box(1.3,.45,.5,2.4,0,1.2,'#8a5a34',r=.04); s.at()
LP=[('pt',(k*4.2,4.0,26+i*10.5+(k>0)*4),'#ffb45a',130,.2) for i in range(5) for k in(-1,1)]
room=[('pt',(140,3.4,-.5),'#ffe8c0',70,.5)]
E0=dict(win=('#ffa840',1.8),win2=('#ffa840',1.4),dark=('#22335c',.25),lamp=('#ffd890',10),lampw=('#ffcf80',7),view=('#3a5a9c',.8),g=('#5aff9a',3),red=('#ff4a3a',3),tube=('#fff2d8',4))
moods={'lit':dict(sky='#2a4a8c',skyI=.40,lights=[('sun',(.45,.70,-.40),'#8fb2ff',1.0,.05),('pt',(0,12,0),'#fff2d0',9000,2.5)]+LP+room,emit=E0,vis=dict(win=1.15,win2=1.0,lamp=2.8,lampw=2.0,dark=.35,view=.9,g=1.6,red=1.6,tube=1.8)),
 'blk':dict(sky='#3a5aa8',skyI=.55,lights=[('sun',(.45,.62,-.50),'#9ab8ff',2.4,.05),('pt',(140,3.0,.5),'#ff6a4a',26,.4)],emit=dict(dark=('#22335c',.25),win=('#22335c',.3),win2=('#22335c',.3),red=('#ff4a3a',4),g=('#20402c',.2),view=('#2a4078',.5),tube=('#403030',.2)),vis=dict(win=.35,win2=.35,dark=.3,red=2.4,view=.7),dead=dict(lamp='#7a8090',lampw='#7a8090')),
 'day':dict(sky='#ffd8b8',skyI=.85,lights=[('sun',(-.45,.42,-.78),'#ffd29a',4.4,.04)]+room,emit=dict(win=('#ffd8a8',.6),win2=('#e8c8a8',.6),dark=('#8aa8c4',.5),lamp=('#fff6e0',.8),lampw=('#fff6e0',.7),view=('#ffd0a0',1.4),g=('#5aff9a',2),red=('#ff4a3a',2),tube=('#fff2d8',2)))}
s.bake(moods,res=(2048,1024,1024),spp=int(os.environ.get('SPP','12')),only=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None)
