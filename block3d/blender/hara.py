import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from setkit import *
s=Set('hara',21); R=s.R; PI=math.pi; s.core=[(-4.8,4.8,-16,22),(80,100,-10,10),(176.6,183.4,-3.4,3.4),(-183.4,-176.6,-3.4,3.4),(-95,-85,-7,4)]
# محلّة بغدادية: زقاق x -3.4..3.4 (z -26..34)، حايط الصور يمين x=3.4 من z=-4 لـ 8، سياج وحديقة يسار z -9..-1، مخبز يسار z 0..6، باب بيتنا يسار z=9.5
# x=90 مدرسة النخبة (الواجهة z=-8)، x=-90 المكب وغرفة عمو جاسم من برّه، x=180 غرفته من جوه، x=-180 غرفة الولد
s.box(700,.2,300,0,-.35,0,'#b89a70',r=0,to='far')
BR=['#d8a870','#cf9a62','#e0b684','#c98f5c','#d9ac7c']; WD=['#7a4a2a','#6a3e24','#8a5630']; SH=['#3f7f8a','#4a8a5e','#8a4a3a','#c8883a','#46688f']
def bricks(w,h,n,z=.004):
    for _ in range(n): c=hx(R.choice(BR)); k=R.uniform(.72,1.12); s.box(R.choice((.24,.24,.12)),.075,.02,R.uniform(-w/2+.2,w/2-.2),round(R.uniform(.5,h-.3)/.1)*.1,z,tuple(v*k for v in c),r=0)
def win(x,y,w,h,on=True,sh=None,arch=False):
    s.box(w+.22,h+.2,.08,x,y-.1,.03,'#f0e4cc',r=.02); s.box(w,h,.05,x,y,.06,'@win' if on else '@dark',r=0)
    if arch: s.cyl(w/2+.11,.08,x,y+h-.04,.03,'#f0e4cc',n=24,rot=(PI/2,0,0)); s.cyl(w/2,.05,x,y+h-.025,.065,'@win' if on else '@dark',n=24,rot=(PI/2,0,0))
    for i in range(1,4): s.cyl(.014,h,x-w/2+w*i/4,y,.12,'#2a2c34',n=6)
    for q in(.33,.7): s.box(w,.025,.025,x,y+h*q,.12,'#2a2c34',r=0)
    s.box(w+.34,.09,.22,x,y-.18,.10,'#e0cfae',r=.02)
    if sh:
        for k in(-1,1): s.box(w*.46,h+.04,.05,x+k*(w*.75+.12),y-.02,.05,sh,r=.02); [s.box(w*.36,.03,.02,x+k*(w*.75+.12),y+.12+j*h/6,.085,tuple(v*.7 for v in hx(sh)),r=0) for j in range(6)]
def door(x,c,w=1.1,h=2.15,arch=True):
    s.box(w+.36,h+.16,.10,x,0,.03,'#e8d4ae',r=.03); s.box(w,h,.10,x,0,.07,c,r=.02)
    if arch: s.cyl(w/2+.18,.10,x,h-.05+.05,.03,'#e8d4ae',n=28,rot=(PI/2,0,0)); s.cyl(w/2,.10,x,h,.07,'@lampw',n=28,rot=(PI/2,0,0))
    d=tuple(v*.62 for v in hx(c))
    for k in(-1,1):
        for j in range(3): s.box(w*.36,.50,.03,x+k*w*.235,.14+j*.66,.13,d,r=.02)
        s.sph(.045,x+k*.09,1.05,.17,'#e2b34a',n=10)
    s.box(.03,h,.03,x,0,.13,'#2a1a12',r=0); s.box(w+.5,.14,.5,x,0,.25,'#c8b48c',r=.03)
def shanasheel(x,y,w=2.6,h=1.7,on=True,c=None):
    c=c or R.choice(WD); d=.75; k2=tuple(v*.7 for v in hx(c)); l2=tuple(v*1.5 for v in hx(c))
    s.box(w,.16,d,x,y,d/2,k2,r=.03); s.box(w+.2,.14,d+.16,x,y+h,d/2,k2,r=.03); s.box(w,.55,d,x,y+.16,d/2,c,r=.02); s.box(w-.12,h-.75,d-.12,x,y+.7,d/2,'@win' if on else '@dark',r=0)
    n=6
    for i in range(n+1): s.box(.06,h-.7,.06,x-w/2+.03+(w-.06)*i/n,y+.7,d-.03,c,r=0)
    for k in(-1,1):
        for q in(.25,.6): s.box(.06,h-.7,.06,x+k*(w/2-.03),y+.7,d*q,c,r=0)
    for j in range(2): s.box(w,.05,.05,x,y+.7+(h-.75)*(j+1)/3,d-.02,c,r=0)
    for i in range(n): s.box((w-.5)/n,.36,.03,x-w/2+.06+(w-.12)*(i+.5)/n,y+.25,d+.005,l2,r=.02); s.cyl((w-.12)/n/2-.02,.03,x-w/2+.06+(w-.12)*(i+.5)/n,y+h-.36,d+.0,c,n=14,rot=(PI/2,0,0))
    for k in(-1,1): s.poly([(0,0),(0,-.55),(.6,0)],.12,x+k*(w/2-.2),y,0,k2,rot=(0,-PI/2,0),r=0)
def fac(z0,z1,side,h,kind=0,col=None,dc=None):
    w=z1-z0-.03; s.at(side*3.4,0,(z0+z1)/2,-side*PI/2); c=col or R.choice(BR); s.box(w,h,5,0,0,-2.5,c,r=.02); s.box(w+.04,.45,.10,0,0,.02,'#a88a68',r=.02); s.box(w+.1,.22,.3,0,h-.05,.06,'#e6d0a4',r=.03); bricks(w,h,int(w*h*2.6))
    for i in range(int(w/.42)): s.box(.2,.16,.16,-w/2+.25+i*.42,h-.22,.08,'#d8bc8c',r=.01)
    if kind==0: door(-w*.26,dc or R.choice(SH)); win(w*.24,1.15,.95,1.2,R.random()>.3,R.choice(SH)); shanasheel(0,3.0,min(3.0,w*.52),1.75,R.random()>.25)
    if kind==1: win(-w*.27,1.15,.9,1.2,R.random()>.4,R.choice(SH)); door(w*.22,dc or R.choice(SH)); win(-w*.25,3.6,.9,1.2,R.random()>.4,None,True); win(w*.25,3.6,.9,1.2,R.random()>.4,None,True)
    if kind==2: win(-w*.28,1.2,.9,1.2,True,R.choice(SH)); win(w*.05,1.2,.9,1.2,False,R.choice(SH)); door(w*.34,dc or R.choice(SH),1.0); shanasheel(-w*.2,3.0,2.4,1.7); win(w*.3,3.5,.8,1.1,False,None,True)
    s.at()
# گاع: بلاطات + مجرى بالنص
s.box(6.9,.1,64,0,-.13,3,'#8f7a62',r=0)
for i in range(58):
    for j in range(7): c=hx(R.choice(['#b79c78','#a98f6c','#c2a884','#b0946e'])); k=R.uniform(.88,1.1); s.box(.94,.06,1.04,-2.94+j*.98,-.055+R.uniform(-.006,.006),-26+i*1.08,tuple(v*k for v in c),r=.02)
for z0,z1,k,h in((-26,-19,0,6.6),(-19,-12,1,6.0),(-12,-4,2,6.8),(8,15,0,6.4),(15,22,1,6.0),(22,28,0,6.8),(28,34,2,6.2)): fac(z0,z1,1,h,k)
for z0,z1,k,h in((-26,-17,2,6.4),(-17,-9,0,6.9),(6,13,0,6.2),(13,20,2,6.6),(20,27,1,6.1),(27,34,0,6.7)): fac(z0,z1,-1,h,k,None,'#3f7f8a' if z0==6 else None)
# حايط الصور: لبخ فاتح عريض
s.box(.34,4.3,12.06,3.57,0,2,'#ead6b0',r=.02); s.box(.46,.5,12.1,3.53,0,2,'#b0946e',r=.02); s.box(.56,.18,12.2,3.55,4.3,2,'#d0b488',r=.04)
for _ in range(16): s.box(.02,R.uniform(.05,.10),R.uniform(.2,.7),3.394,R.uniform(.7,4.0),R.uniform(-3.7,7.7),'#d9c096',r=0)
for _ in range(26): s.box(.02,.08,.24,3.394,round(R.uniform(.55,1.2)/.1)*.1,R.uniform(-3.7,7.7),R.choice(BR),r=0)
for z in(-2.5,1.5,5.6): s.tree(5.8,z,R.uniform(5,6),c=R.choice(['#5fa04a','#4f9450']))
# حديقة بيها سياج خشب (مكان الضم)
s.box(8,.12,8,-7.4,-.10,-5,'#6fa850',r=0)
for i in range(20): s.box(.09,1.12,.34,-3.45,0,-8.8+i*.40,tuple(v*R.uniform(.85,1.1) for v in hx('#a8744a')),r=.02)
for y in(.3,.8): s.box(.05,.09,8,-3.52,y,-5,'#7a4e30',r=0)
s.tree(-6.6,-7.2,5.2,c='#5fa04a'); s.tree(-6.2,-2.4,4.2,c='#78a84a'); s.bush(-4.5,-1.6,.55); s.bush(-4.6,-8.2,.6); s.box(.3,5.6,8.4,-10.8,0,-5,'#d8a870',r=.02)
# مخبز
s.at(-3.4,0,2.5,PI/2); W=6.96; s.box(W,6.2,.3,0,3.0,-.15,'#cf9a62',r=.02); s.box(W+.1,.22,.3,0,6.1,.06,'#e6d0a4',r=.03); s.box(.5,3,.3,-W/2+.25,0,-.15,'#cf9a62',r=0); s.box(.5,3,.3,W/2-.25,0,-.15,'#cf9a62',r=0); s.box(W,9.2,.2,0,0,-3.4,'#e8c890',r=0); s.box(W,.1,3.3,0,3.0,-1.7,'#caa26e',r=0); [s.box(.2,3,3.3,k*(W/2-.1),0,-1.7,'#dab27c',r=0) for k in(-1,1)]; s.box(W,.02,3.3,0,-.005,-1.7,'#b8825a',r=0)
s.box(4.6,1.0,.7,-.5,0,-.55,'#a8643a',r=.04); s.box(4.8,.08,.84,-.5,1.0,-.55,'#e8d4ae',r=.03); [s.box(.7,.7,.04,-2.3+i*.9,.15,-.19,'#c8844e',r=.02) for i in range(5)]
for i in range(12): s.sph(.13,-2.4+i*.36,1.16,-.62+R.uniform(-.14,.14),R.choice(['#d89a4a','#e0a858','#c8843a']),(1.5,.7,.9),n=12)
s.box(2.4,2.3,1.4,-1.8,0,-2.6,'#9a5a3a',r=.08); s.cyl(.55,.1,-1.8,1.0,-1.9,'#2a1410',n=26,rot=(PI/2,0,0)); s.cyl(.42,.1,-1.8,1.05,-1.86,'@fire',n=26,rot=(PI/2,0,0))
for y in(1.0,1.6,2.2): s.box(2.6,.06,.4,1.6,y,-3.1,'#7a4a2a',r=0); [s.sph(.11,.5+i*.3,y+.13,-3.1,R.choice(['#d89a4a','#e0a858']),(1.4,.7,1),n=10) for i in range(8)]
for i in range(9): s.box(W/9,.07,1.5,-W/2+W*(i+.5)/9,2.86,.66,'#c8443a' if i%2 else '#f4ead4',r=.01,rot=(.38,0,0))
shanasheel(-1.6,4.0,2.4,1.6); win(1.7,4.3,.9,1.2,True,'#3f7f8a'); s.at()
# نهايات الزقاق
for z,q in((-26.5,1),(35,-1)):
    s.box(2.2,6,1,-2.6,0,z,'#cf9a62',r=.02); s.box(2.2,6,1,2.6,0,z,'#cf9a62',r=.02); s.box(7.4,2.2,1,0,3.8,z,'#cf9a62',r=.02); s.box(7.6,.25,1.3,0,6,z,'#e6d0a4',r=.03)
    for i in range(12): a=i/11*PI; s.box(.34,.30,1.1,math.cos(a)*1.65,2.2+math.sin(a)*1.6-.15,z,'#e6d0a4',r=.03,rot=(0,0,a-PI/2))
s.box(40,.1,40,0,-.12,-48,'#c0a47c',r=0,to='mid')
def city(cx,cz,n,r0,r1,skip):
    for _ in range(n):
        a=R.uniform(0,2*PI); r=R.uniform(r0,r1); x,z=cx+math.sin(a)*r,cz+math.cos(a)*r
        if skip(x,z): continue
        w=R.uniform(5,9); h=R.uniform(4.5,10); d=R.uniform(5,8); c=R.choice(BR); s.at(x,0,z,R.choice((0,PI/2))); s.box(w,h,d,0,0,0,c,r=0,to='far'); s.box(w+.3,.3,d+.3,0,h,0,'#e0c898',r=0,to='far'); [s.box(.9,1.2,.1,q,y,k*(d/2+.02),'@win2' if R.random()>.5 else '@dark',r=0) for q in(-w*.27,w*.27) for y in(1.3,h-2.1) for k in(-1,1)]
        if R.random()>.6: s.cyl(.7,1.2,w*.2,h+.3,0,'#9aa4ac',n=12,to='far')
        s.at()
city(0,4,70,20,72,lambda x,z:abs(x)<11.5 and -34<z<42 or abs(x)<9 and z<0)
for x,z,r in((-14,-62,7),(20,-70,5.5)): s.cyl(r*.98,6,x,0,z,'#d8a870',n=28,to='far'); s.sph(r,x,6,z,'#3fa0a8',(1,1.05,1),n=28,to='far'); s.cyl(.12,2.4,x,6+r,z,'#e2b34a',n=8,to='far')
for x,z in((-26,-58),(8,-66)): s.cyl(1.2,20,x,0,z,'#d8b07c',n=16,to='far'); s.cyl(1.7,1.0,x,17,z,'#3fa0a8',n=16,to='far'); s.cyl(1.25,3.2,x,20,z,'#3fa0a8',r2=.1,n=16,to='far')
def palm(x,z,h,far=False):
    t='far' if far else None; s.cyl(.20,h,x,0,z,'#8a6a48',r2=.13,n=9,to=t)
    for i in range(11):
        a=i/11*2*PI; P=[(x+math.cos(a)*q*1.0,h+.55*math.sin(q*1.5)-.16*q*q,z+math.sin(a)*q*1.0) for q in(0,.7,1.4,2.0,2.5)]; s.tube(P,.07,'#5a9a4a',to=t,n=5)
        for p,q in zip(P[1:],P[2:]): s.box(.95,.03,.5,(p[0]+q[0])/2,(p[1]+q[1])/2,(p[2]+q[2])/2,'#5fa04e',r=0,rot=(0,-a,0),to=t)
for x,z,h in((-8.5,-3,7.5),(7.5,3.6,8.2),(8.4,-1.6,7.0)): palm(x,z,h)
# فوانيس الزقاق
LZ=[(-3.28,-15),(3.28,-9),(-3.28,-.4),(3.28,8.6),(-3.28,13.2),(3.28,21),(-3.28,27)]
for x,z in LZ: k=1 if x<0 else -1; s.box(.55,.05,.05,x+k*.25,3.72,z,'#23262e',r=0); s.cyl(.13,.34,x+k*.5,3.30,z,'@lamp',r2=.17,n=10); s.cyl(.24,.14,x+k*.5,3.62,z,'#23262e',r2=.03,n=10); s.cyl(.10,.05,x+k*.5,3.26,z,'#23262e',n=10)
for z in(-8,11,18): s.tube([(-3.3,5.4,z),(-1.6,5.0,z+.3),(0,4.85,z+.4),(1.6,5.0,z+.5),(3.3,5.4,z+.6)],.016,'#2a2420',n=5); [s.box(.5,.62,.02,-2.2+i*.95,4.42+abs(i-2)*.10,z+.2+i*.08,c,r=.02,rot=(0,.1*i,0)) for i,c in enumerate(['#e8e0d0','#d8584a','#5a90c0','#e8c050','#8ab080'])]
for x,z in((-2.9,8.2),(2.85,-6.5),(2.9,10.6)): s.cyl(.26,.42,x,0,z,'#b8643a',r2=.34,n=16); s.bush(x,z,.42,.42)
s.cyl(.34,.85,2.8,0,-10.6,'#6a7480',n=18); s.cyl(.37,.07,2.8,.85,-10.6,'#7f8a94',n=18)
# ---------------- مدرسة النخبة x=90
X=90; s.box(60,.1,50,X,-.13,10,'#b8b0a0',r=0,to='mid')
for i in range(14):
    for j in range(13): s.box(1.94,.05,1.94,X-13+i*2,-.05,-6+j*2,'#e4dccb' if (i+j)%2 else '#d2c6b0',r=.02)
s.at(X,0,-8,0); s.box(26,9,10,0,0,-5,'#efe2c8',r=.03); s.box(26.6,.6,10.6,0,9,-5,'#d8c49c',r=.06); s.box(26.1,.9,.2,0,0,.05,'#c4ae86',r=.03)
for i in range(4): s.box(11-i*.5,.18,2.6-i*.55,0,i*.18,1.3-i*.27,'#d8ccb4',r=.03)
for i in range(6): x=-4.6+i*1.84; s.cyl(.30,5.4,x,.72,.75,'#f8f0dc',r2=.26,n=20); s.box(.8,.22,.8,x,.72,.75,'#e6d8b8',r=.03); s.box(.8,.26,.8,x,6.05,.75,'#e6d8b8',r=.03)
s.box(11.4,.9,1.9,0,6.3,.35,'#e6d8b8',r=.04); s.poly([(-5.9,0),(5.9,0),(0,2.3)],1.8,0,7.2,.35,'#efe2c8',r=.03); s.cyl(.7,.12,0,7.7,1.28,'#e2b34a',n=28,rot=(PI/2,0,0))
s.box(2.6,3.9,.12,0,.72,.05,'#c4ae86',r=.03); [s.box(1.12,3.6,.12,k*.6,.72,.12,'#2f5a7a',r=.02) for k in(-1,1)]; [s.box(.8,1.4,.05,k*.6,1.0+j*1.7,.2,'#254a66',r=.03) for k in(-1,1) for j in(0,1)]; [s.sph(.07,k*.12,2.2,.26,'#e2b34a',n=10) for k in(-1,1)]
for k in(-1,1):
    for i in range(3):
        for y in(1.5,5.2): x=k*(7+i*2.3); s.box(1.5,2.5,.10,x,y,.03,'#f8f0dc',r=.02); s.box(1.2,2.2,.08,x,y+.15,.07,'@win2',r=0); s.box(.06,2.2,.04,x,y+.15,.13,'#f8f0dc',r=0); s.box(1.2,.06,.04,x,y+1.2,.13,'#f8f0dc',r=0)
s.at(); 
for k in(-1,1): s.box(1.0,3.4,1.0,X+k*3.0,0,9,'#efe2c8',r=.05); s.box(1.3,.25,1.3,X+k*3.0,3.4,9,'#d8c49c',r=.05); s.sph(.34,X+k*3.0,4.0,9,'@lamp',n=16); s.box(9.5,1.0,.5,X+k*8.2,0,9,'#efe2c8',r=.04); [s.cyl(.035,1.5,X+k*(4+i*.42),1.0,9,'#2a3440',n=6) for i in range(20)]; s.box(8.6,.06,.06,X+k*8.0,2.3,9,'#2a3440',r=0)
for x,z,h in((79.5,-4,4.6),(100.5,-4,4.4),(80,4,5),(100,4.4,4.8)): s.tree(x,z,h,c='#5fa04a'); s.cyl(1.1,.35,x,0,z,'#c4ae86',n=20)
s.box(3.3,.12,.12,X-6,3.0,-3.2,'#7a4a2a',r=.03); s.box(3.1,2.1,.08,X-6,.95,-3.2,'#e8d8b0',r=.02); [s.box(.12,3.1,.12,X-6+k*1.6,0,-3.2,'#7a4a2a',r=.03) for k in(-1,1)]
city(90,-8,26,38,70,lambda x,z:abs(x-90)<18 and z>-22 or x<58)
# ---------------- المكب x=-90
X=-90; s.terrain(X-24,X+24,-26,22,(48,48),lambda x,z:.06*math.sin(x*1.3)*math.cos(z*1.1)-.05,'#a08258',to='mid')
s.at(X,0,-4,0); s.box(5.4,3.0,4,0,0,-2,'#c98f5c',r=.03); s.box(5.9,.16,4.6,0,3.0,-1.9,'#7a8490',r=.02,rot=(.05,0,0)); [s.box(.05,.05,4.6,-2.8+i*.4,3.14,-1.9,'#5f6872',r=0,rot=(.05,0,0)) for i in range(15)]; bricks(5.4,3.0,70); s.box(1.2,2.2,.1,-1.2,0,.03,'#6a4a34',r=.02); s.box(1.0,2.05,.1,-1.2,0,.08,'#4a8a5e',r=.02); s.sph(.05,-.85,1.05,.16,'#e2b34a',n=8); win(1.2,1.1,1.1,1.0,True,'#4a8a5e'); s.cyl(.16,.3,-.35,2.35,.25,'@lamp',n=10); s.at()
TC=['#d8584a','#5a90c0','#e8c050','#8ab080','#e8e0d0','#7a5ab0','#e8883a','#3a4a5a','#c8ccd0']
def heap(x,z,r,h,n,t=None):
    s.sph(r,x,-h*.25,z,'#8a7458',(1,h/r,.9),n=16,lump=.3,to=t)
    for _ in range(n): a=R.uniform(0,2*PI); q=math.sqrt(R.random())*r*.95; y=h*(1-(q/r)**1.6)*.78; e=R.uniform(.12,.42); f=R.random(); px,pz=x+math.cos(a)*q,z+math.sin(a)*q; c=R.choice(TC); ro=(R.uniform(-.6,.6),R.uniform(0,3),R.uniform(-.6,.6)); (s.box(e*1.4,e,e*1.1,px,y,pz,c,r=.03,rot=ro,to=t) if f<.45 else s.sph(e*.8,px,y+e*.4,pz,c,(1,.85,1),n=10,lump=.25,to=t) if f<.8 else s.cyl(e*.45,e*1.6,px,y,pz,c,n=10,rot=ro,to=t))
heap(X-7.5,-5,3.6,3.0,150); heap(X+7.5,-5.5,3.8,3.4,160); heap(X-12,4,4,2.6,90,'mid'); heap(X+13,3,4,2.8,90,'mid'); heap(X-3,-13,7,4.6,110,'mid'); heap(X+8,-15,7,5.2,110,'mid')
for x,z in((X-3.6,-2.6),(X+3.5,-2.4),(X+4.2,-1.4)): s.cyl(.42,.2,x,0,z,'#2a2c32',n=18); s.cyl(.42,.2,x+.05,.2,z-.04,'#34363c',n=18)
s.box(1.5,.08,.6,X+1.9,.42,-2.6,'#8a5630',r=.02); [s.box(.08,.42,.5,X+1.9+k*.6,0,-2.6,'#6a3e24',r=.02) for k in(-1,1)]
# ---------------- غرفة عمو جاسم من جوه x=180
X=180; FL='#9a6540'
def room(X,wall,fl,W=6.4,D=6.4):
    for i in range(int(D/.32)): s.box(W,.05,.31,X,-.05,-D/2+.16+i*.32,tuple(v*R.uniform(.85,1.12) for v in hx(fl)),r=0)
    s.box(W,.1,D,X,3.0,0,'#efe6d6',r=0); s.box(W,3,.1,X,0,-D/2,wall,r=0) if X>0 else None; [s.box(.1,3,D,X+k*W/2,0,0,wall,r=0) for k in(-1,1)]; s.box(W,3,.1,X,0,D/2+1.2,wall,r=0); s.box(W,.05,1.4,X,-.05,D/2+.6,fl,r=0); s.box(W,.1,1.4,X,3.0,D/2+.6,'#efe6d6',r=0); [s.box(.1,3,1.4,X+k*W/2,0,D/2+.6,wall,r=0) for k in(-1,1)]
    s.box(W,.14,.05,X,0,-D/2+.07,'#6a3e24',r=0)
room(X,'#c98f5c',FL); BC=['#c8443a','#3f7f8a','#e0a83a','#4a8a5e','#46688f','#8a5ab0','#e8dcc0','#7a4a2a','#d8784a','#2f5a7a','#a83a5a']
def shelf(x,z,w,ry,n=5,y0=.1,dy=.52):
    s.at(x,0,z,ry); s.box(w,.05,.32,0,y0+n*dy,.16,'#6a3e24',r=.01); [s.box(.06,n*dy+.1,.32,k*w/2,y0-.1,.16,'#6a3e24',r=.01) for k in(-1,1)]; s.box(w,n*dy,.03,0,y0,.015,'#4a2c1a',r=0)
    for j in range(n):
        s.box(w,.04,.32,0,y0+j*dy,.16,'#7a4a2a',r=.01); q=-w/2+.06
        while q<w/2-.10:
            t=R.uniform(.035,.085); h=R.uniform(.28,.42)
            if R.random()<.08: q+=R.uniform(.06,.16); continue
            s.box(t,h,R.uniform(.18,.25),q+t/2,y0+j*dy+.04,.17,R.choice(BC),r=.006,rot=(0,0,R.choice((0,0,0,0,.10)))); q+=t+.006
    s.at()
shelf(X-1.9,-3.12,2.4,0); shelf(X+1.95,-3.12,2.3,0); shelf(X-3.12,-.6,3.6,PI/2); shelf(X+3.12,-1.2,2.8,-PI/2)
s.box(.95,1.05,.08,X+.05,1.35,-3.12,'#f0e4cc',r=.02); s.box(.8,.9,.06,X+.05,1.42,-3.09,'@dark',r=0); s.box(.05,.9,.05,X+.05,1.42,-3.05,'#f0e4cc',r=0); s.box(.8,.05,.05,X+.05,1.85,-3.05,'#f0e4cc',r=0)
s.box(1.7,.07,.9,X+.1,.74,-.5,'#8a5630',r=.02); [s.box(.08,.74,.08,X+.1+a*.76,0,-.5+b*.36,'#6a3e24',r=.01) for a in(-1,1) for b in(-1,1)]
for x,z,n in((X-.5,-.65,5),(X+.72,-.62,4),(X-2.4,1.5,9),(X-2.0,1.9,6),(X+1.3,-2.6,8),(X+2.5,.6,7),(X-1.2,-2.7,6)):
    y=.81 if abs(x-X)<.9 and z>-1 else 0
    for i in range(n): h=R.uniform(.045,.08); s.box(R.uniform(.26,.34),h,R.uniform(.2,.25),x+R.uniform(-.02,.02),y,z,R.choice(BC),r=.008,rot=(0,R.uniform(-.4,.4),0)); y+=h
s.box(.9,.34,2.0,X+2.55,0,2.0,'#6a4a34',r=.04); s.box(.86,.18,1.94,X+2.55,.34,2.0,'#4a8a7a',r=.07); s.box(.6,.14,.4,X+2.55,.5,2.75,'#f0e8d8',r=.06)
s.tube([(X+.1,3.0,-.5),(X+.1,2.15,-.5)],.012,'#2a2420'); s.cyl(.28,.22,X+.1,1.98,-.5,'#d8584a',r2=.08,n=20); s.sph(.09,X+.1,1.97,-.5,'@bulb',n=12)
s.box(1.6,.015,1.2,X-1.0,0,1.0,'#a83a4a',r=0); s.box(1.4,.017,1.0,X-1.0,0,1.0,'#e0b060',r=0); s.box(1.1,.019,.7,X-1.0,0,1.0,'#a83a4a',r=0)
# ---------------- غرفة الولد x=-180 (شباك بالحايط الورّاني)
X=-180; room(X,'#6f9ab8','#b0804e')
for x,w in((-2.05,2.3),(2.05,2.3)): s.box(w,3,.1,X+x,0,-3.2,'#6f9ab8',r=0)
s.box(1.8,1.0,.1,X,0,-3.2,'#6f9ab8',r=0); s.box(1.8,.7,.1,X,2.3,-3.2,'#6f9ab8',r=0)
for a in((1.98,.12,.18,0,.94),(1.98,.10,.18,0,2.28)): s.box(a[0],a[1],a[2],X+a[3],a[4],-3.14,'#f4ecdc',r=.02)
for k in(-1,0,1): s.box(.08 if k else .05,1.3,.12,X+k*.92,1.0,-3.16,'#f4ecdc',r=.01)
s.box(1.8,.04,.05,X,1.62,-3.16,'#f4ecdc',r=0)
s.box(1.15,.36,2.1,X-2.45,0,-1.9,'#8a5630',r=.04); s.box(1.05,.2,2.0,X-2.45,.36,-1.9,'#f0e8d8',r=.07); s.box(1.1,.10,1.35,X-2.45,.52,-1.55,'#d8584a',r=.05); s.box(.7,.15,.42,X-2.45,.54,-2.62,'#ffffff',r=.06); s.box(1.15,.95,.1,X-2.45,0,-3.02,'#8a5630',r=.04)
s.box(1.3,.06,.62,X+2.35,.74,-2.7,'#c8935c',r=.02); [s.box(.06,.74,.5,X+2.35+k*.6,0,-2.7,'#a87444',r=.01) for k in(-1,1)]; s.cyl(.09,.03,X+2.8,.80,-2.75,'#d8584a',n=14); s.cyl(.015,.32,X+2.8,.82,-2.75,'#2a2c34',n=6); s.cyl(.13,.16,X+2.74,1.10,-2.70,'@bulb',r2=.07,n=16); [s.box(.05,.26,.2,X+1.9+i*.058,.80,-2.8,R.choice(BC),r=.005) for i in range(7)]
s.box(1.1,.05,.24,X+2.4,1.7,-3.05,'#c8935c',r=.01); [s.box(.05,.26,.18,X+2.0+i*.06,1.75,-3.05,R.choice(BC),r=.005) for i in range(6)]; s.sph(.13,X+2.7,1.88,-3.05,'#e8883a',n=16)
s.cyl(1.15,.015,X+.2,0,-.6,'#e8c050',n=36); s.cyl(.9,.018,X+.2,0,-.6,'#d8584a',n=36); s.cyl(.6,.021,X+.2,0,-.6,'#f0e8d8',n=36)
for x,y,c in((-2.4,1.5,'#e8c050'),(-1.65,1.75,'#8ab080')): s.box(.55,.7,.02,X+x,y,-3.13,'#f8f0dc',r=0); s.box(.45,.6,.02,X+x,y+.05,-3.12,c,r=0)
s.box(.08,2.2,1.1,X+3.16,0,1.1,'#f4ecdc',r=.02); s.box(.08,2.05,.95,X+3.13,0,1.1,'#8a5630',r=.02)
LP=[('pt',(x+(.5 if x<0 else -.5),3.35,z),'#ffb45a',70,.15) for x,z in LZ]+[('pt',(-4.9,2.6,2.5),'#ffc070',60,.3),('pt',(90-3,4.0,9.5),'#ffd890',90,.3),('pt',(93,4.0,9.5),'#ffd890',90,.3),('pt',(90,5.6,-5.6),'#ffd8a0',240,.4),('pt',(-90.35,2.4,-3.3),'#ffb45a',90,.15)]
RM=[('pt',(180.1,1.75,-.5),'#ffc880',95,.12),('pt',(178.6,2.4,2.4),'#ffb870',22,.5)]; BN=[('pt',(-177.26,1.25,-2.4),'#ffc070',14,.10),('pt',(-180,2.5,2.6),'#8aa8ff',16,.8)]; BD=[('area',(-180,1.7,-3.0),'#fff0d8',90,(-180,.6,1),(1.7,1.2)),('pt',(-180,2.6,2.4),'#ffe8c8',40,.6)]
moods={'night':dict(sky='#2a4a8c',skyI=.42,lights=[('sun',(.42,.72,-.30),'#8fb2ff',1.3,.05)]+LP+RM+BN,emit=dict(win=('#ffa840',1.8),win2=('#ffa840',1.4),dark=('#22335c',.3),lamp=('#ffd890',9),lampw=('#ffcf80',4),fire=('#ff7a2a',6),bulb=('#ffe0a0',10)),vis=dict(win=1.15,win2=1.0,lamp=2.6,lampw=1.5,dark=.4,fire=2.2,bulb=2.8)),
 'day':dict(sky='#bfe0ff',skyI=.95,lights=[('sun',(-.38,.72,.42),'#ffe6c0',4.2,.03)]+RM+BD+[('pt',(-4.9,2.6,2.5),'#ffc070',40,.3)],emit=dict(win=('#7aa8c8',.6),win2=('#8ab8d8',.6),dark=('#4a6a88',.4),lamp=('#fff6e0',.8),lampw=('#e8d0a0',.5),fire=('#ff7a2a',5),bulb=('#ffe0a0',8)),vis=dict(lamp=.9,fire=2.0,bulb=2.6))}
s.bake(moods,res=(3072,1536,1024),spp=int(os.environ.get("SPP","12")),only=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None)
