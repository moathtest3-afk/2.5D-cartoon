import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from setkit import *
s=Set('mine',5); R=s.R; PI=math.pi
# منجم: برّه (z>0) طريق للجبل، نفق على -z (عرض 5، ارتفاع 4) لحد غرفة الباب الحديد عند z=-37 ، وسطح بيت عند x=60 بيه خزان ماي
def rock(r,x,y,z,c,sc=(1,1,1),l=.45,to=None,n=14): s.sph(r,x,y,z,c,sc,n=n,lump=l,jit=.12,to=to)
RC=['#6a5a58','#75635c','#5e5254','#7d6a60']
s.box(160,.2,120,0,-.3,55,'#4f6a4c',r=0,to='far')
s.terrain(-14,14,-.5,30,(56,50),lambda x,z:.05*math.sin(x*1.7+z)*math.cos(z*1.1)-.02 if abs(x)>2.4 else .02*math.sin(z*3+x),'#6f7f55',to='mid')
s.box(4.6,.10,31,0,-.06,15,'#9a7a58',r=.03); [s.box(R.uniform(.1,.35),.06,R.uniform(.1,.35),R.uniform(-2.2,2.2),.03,R.uniform(1,29),'#836648',r=.02,rot=(0,R.random()*3,0)) for i in range(90)]
# الجبل: صخور كبيرة حوالين الفتحة
for i in range(80):
    x=R.uniform(-32,32); h=26-abs(x)*.62; y=R.uniform(0,max(3,h)); z=-3-y*.75-R.uniform(0,3)
    if abs(x)<6.5 and y<8.2: continue
    rock(R.uniform(3.2,5.2),x,y,z,R.choice(RC),to='far',l=.5)
for a in range(-1,14):
    q=a/12*PI; x,y=math.cos(q)*4.6,math.sin(q)*4.9+.3
    rock(R.uniform(1.35,1.75),x,max(.4,y),-.9+R.uniform(-.3,.2),R.choice(RC),(1,1,.9))
for x,y in((-6.8,1.5),(6.9,1.6),(-7.4,4.8),(7.5,4.6),(-5.2,7.6),(5.2,7.7),(0,8.4),(2.6,8.0),(-2.7,8.2)): rock(2.6,x,y,-2.2,R.choice(RC),(1,1,.8),to='mid')
def frame(z,lamp=False,m=True):
    c=R.choice(['#8a5c34','#7d5230','#946238']); [s.box(.34,3.7,.34,k*2.2,0,z,c,r=.05,rot=(0,0,k*.05)) for k in(-1,1)]; s.box(5.1,.36,.38,0,3.62,z,c,r=.05); [s.box(.2,1.1,.2,k*1.72,2.75,z,c,r=.03,rot=(0,0,k*.75)) for k in(-1,1)]
    if lamp: s.cyl(.012,.5,0,3.15,z+.3,'#22262c',n=6); s.cyl(.17,.12,0,3.05,z+.3,'#2c3036',r2=.05,n=14); s.sph(.12,0,2.98,z+.3,'@lamp',n=12)
frame(.35); s.box(3.4,.62,.10,0,4.02,.42,'#b98a4e',r=.03)
Z=[-3.2,-6.6,-10,-13.4,-16.8,-20.2,-23.6,-27]
for i,z in enumerate(Z): frame(z,True)
# جدران النفق
def shell(z0,z1,w0,w1,h0,h1,nz,na=20):
    b=bmesh.new(); V=[]
    for j in range(nz+1):
        t=j/nz; z=z0+(z1-z0)*t; w=w0+(w1-w0)*t; h=h0+(h1-h0)*t; row=[]
        for i in range(na+1):
            q=PI*i/na; x=math.cos(q); y=math.sin(q)**.62; f=1+.10*noise.noise(Vector((x*2.2+5,y*2.2,z*.7)))+.05*noise.noise(Vector((x*6,y*6,z*2)))
            sx=math.copysign(abs(x)**.7,x); row.append(b.verts.new((sx*w*f,-z,y*h*f-.05)))
        V.append(row)
    for j in range(nz):
        for i in range(na): b.faces.new((V[j][i],V[j][i+1],V[j+1][i+1],V[j+1][i]))
    s._bm(b,'#806a60',None)
shell(-.4,-28.5,2.75,2.75,4.25,4.25,60); shell(-28.4,-31,2.75,5.4,4.25,6.4,6); shell(-31,-37.6,5.4,5.2,6.4,6.0,14)
s.terrain(-2.9,2.9,-29,-.2,(16,80),lambda x,z:.03*math.sin(x*4+z*2)+.05*(abs(x)/2.6)**4,'#8a6c50'); s.terrain(-5.6,5.6,-37.8,-29,(26,22),lambda x,z:.04*math.sin(x*3+z*2)+.05,'#8a6c50')
b=bmesh.new()
s.poly([(-6,-.2),(6,-.2),(6,7),(-6,7)],.6,0,0,-37.9,'#75625a',r=0)
for i in range(70):
    x=R.uniform(-5.3,5.3); y=R.uniform(0,6)
    if abs(x)<2.1 and y<4.3: continue
    rock(R.uniform(.45,.9),x,y,-37.5,R.choice(RC),(1,1,.6))
for i in range(60): k=R.choice((-1,1)); z=R.uniform(-28,-1); rock(R.uniform(.12,.34),k*R.uniform(2.0,2.5),.05,z,R.choice(RC),n=9)
for i in range(26): rock(R.uniform(.15,.5),R.choice((-1,1))*R.uniform(2.6,4.9),.08,R.uniform(-37,-30),R.choice(RC),n=9)
# سكة وعربة
for k in(-1,1): s.box(.08,.10,40,-1.25+k*.38,.02,-9,'#7a828c',r=.01)
for i in range(52): s.box(1.15,.07,.2,-1.25,-.01,10.6-i*.76,'#6a4a30',r=.01)
s.at(-1.25,0,5.4); s.box(.95,.62,1.3,0,.34,0,'#7c5a4a',r=.06); s.box(1.05,.08,1.4,0,.92,0,'#5a6470',r=.02); [s.cyl(.17,.07,a*.42,.14,c*.42,'#3a4048',rot=(0,0,PI/2),n=14) for a in(-1,1) for c in(-1,1)]; [rock(.24,R.uniform(-.3,.3),.95,R.uniform(-.45,.45),R.choice(RC),n=9) for i in range(9)]; s.at()
# الباب الحديد
s.box(3.7,4.1,.4,0,0,-37.25,'#4a5058',r=.08); s.box(3.0,3.6,.22,0,.08,-37.05,'#6d7680',r=.05); s.box(.06,3.5,.08,0,.1,-36.94,'#30363e',r=0)
for x in(-1.4,-.2,.2,1.4):
    for i in range(9): s.sph(.055,x,.3+i*.4,-36.93,'#98a2ac',(1,1,.6),n=8)
for y in(.7,1.9,3.1): s.box(2.9,.16,.08,0,y,-36.92,'#59626c',r=.02)
s.box(.10,.55,.16,-.42,1.35,-36.86,'#c8a24a',r=.03); s.box(.10,.55,.16,.42,1.35,-36.86,'#c8a24a',r=.03)
for k in(-1,1): [s.box(.3,.26,.24,k*1.56,y,-36.95,'#3c434b',r=.04) for y in(.6,1.9,3.2)]
# لمبات الغرفة + فوانيس برّه
for x,z in((-4.2,-32.2),(4.2,-32.2),(-3.6,-36.4),(3.6,-36.4)): s.box(.2,3.2,.2,x,0,z,'#7d5230',r=.03); s.sph(.15,x,3.35,z,'@lamp',n=12); s.cyl(.2,.1,x,3.46,z,'#2c3036',r2=.05,n=12)
for x,z in((-3.0,3.5),(3.0,3.5),(-3.0,11),(3.0,11),(-3.0,19),(3.0,19)): s.box(.16,2.6,.16,x,0,z,'#7d5230',r=.03); s.box(.7,.1,.1,x*.92,2.45,z,'#7d5230',r=.02); s.sph(.13,x*.82,2.2,z,'@lamp',n=12); s.cyl(.17,.09,x*.82,2.3,z,'#2c3036',r2=.05,n=12)
for i in range(46):
    x=R.choice((-1,1))*R.uniform(7,40); s.pine(x,R.uniform(3,45),R.uniform(5,11),far=True,c=R.choice(['#2f5b4a','#3a6a50','#28503f']))
for i in range(12): s.bush(R.choice((-1,1))*R.uniform(3.8,7),R.uniform(2,24),R.uniform(.4,.7),c='#456a40')
# --- السطح
X=60; s.at(X,0,0)
s.box(9,.3,9,0,-.3,0,'#c8a884',r=.02); [s.box(.98,.02,.98,-4+i,.0,-4+j,R.choice(['#c8a884','#bf9d78','#d0b28e']),r=.01) for i in range(9) for j in range(9)]
for a,b_,w,d in((0,-4.5,9.3,.3),(-4.5,0,.3,9),(4.5,0,.3,9)): s.box(w,.8,d,a,0,b_,'#e0c8a4',r=.04); s.box(w+.1,.1,d+.1,a,.8,b_,'#f0e0c4',r=.03)
s.box(2.2,2.3,2.0,-3.2,0,3.2,'#d8bc94',r=.03); s.box(.9,1.9,.08,-2.4,0,2.16,'#4a7a86',r=.02)
for x in(-3.6,-.2): s.cyl(.05,2.1,x,0,-1.6 if x<-1 else -2.8,'#7a828c',n=8)
s.at(X+9,-4,-15); LG=[(-2.0,-2.0),(2.0,-2.0),(-2.0,2.0),(2.0,2.0)]
for x,z in LG: s.cyl(.17,9,x,0,z,'#8a4a3a',n=10,r2=.15)
for y in(3,6): [s.box(4.1,.14,.14,0,y,z,'#8a4a3a',r=.02) for z in(-2,2)]; [s.box(.14,.14,4.1,x,y,0,'#8a4a3a',r=.02) for x in(-2,2)]
s.cyl(3.3,.3,0,9,0,'#7a4436',n=30); s.cyl(3.0,4.2,0,9.3,0,'#b86a4c',n=30); [s.cyl(3.06,.14,0,y,0,'#7a4436',n=30) for y in(9.9,11.2,12.7)]; s.cyl(3.3,1.6,0,13.5,0,'#8a4a3a',r2=.2,n=30); s.sph(.22,0,15.2,0,'@red',n=12)
s.at(X,-4,0)
for i in range(44):
    x=R.uniform(-45,45); z=R.uniform(-60,-12)
    if abs(x-9)<5 and z>-22: continue
    w=R.uniform(4,6); h=R.uniform(3,6); s.box(w,h,5,x,0,z,R.choice(['#e8b070','#a8c8d8','#e8d08a','#d89a98','#b8c8a0','#c8b0d8']),r=0,to='far'); s.poly([(-w/2-.3,h),(w/2+.3,h),(0,h+w*.5)],5.4,x,0,z,R.choice(['#8a4438','#4a5676','#6a4636']),r=0,to='far'); [s.box(.7,.9,.1,x+a,h*.45,z+2.52,'@win2' if R.random()>.55 else '@dark',r=0) for a in(-1.1,1.1)]
s.box(160,.2,100,0,-.2,-40,'#4f7a4c',r=0,to='far')
for i in range(9): rock(R.uniform(14,22),-50+i*14,-3,-78,'#5a6a86',(1.2,1.0,1),to='far',n=18)
s.at()
L=[('pt',(0,2.86,z+.3),'#ffb45a',95,.12) for z in Z]+[('pt',(x*.93,3.1,z+.15),'#ffb45a',120,.15) for x,z in((-4.2,-32.2),(4.2,-32.2),(-3.6,-36.4),(3.6,-36.4))]+[('pt',(x*.78,2.05,z),'#ffb45a',75,.12) for x in(-3,3) for z in(3.5,11,19)]
moods={'night':dict(sky='#2a4a8c',skyI=.42,lights=[('sun',(.40,.62,.62),'#8fb2ff',1.5,.05)]+L,emit=dict(lamp=('#ffd890',10),win2=('#ffa840',1.4),dark=('#22335c',.25),red=('#ff4a3a',5)),vis=dict(lamp=2.8,win2=1.0,dark=.35,red=2.2))}
s.bake(moods,res=(2048,1024,1024),spp=int(os.environ.get('SPP','14')),only=None if os.environ.get('ONLY')!='none' else ['none'])
