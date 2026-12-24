import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from setkit import *
s=Set('street',7); R=s.R; s.core=(-6.2,6.2,-9,9)
# الشارع يمشي مع x (الطريق z 8..14). بيت البطل بالنص: الباب عند (0, .45, 0) والطارمة z 0..2.2 . الغابة وراه.
s.box(260,.2,200,0,-.22,-20,'#4d7d3f',r=0,to='far')
for i in range(-5,6):
    X=i*12; s.box(12,.2,24.5,X,-.2,-4.2,'#5d9548',r=0); s.box(12,.2,12,X,-.2,22,'#5d9548',r=0); s.box(12,.14,6,X,-.13,11,'#50525c',r=0,to='near' if i==0 else None)
    for z in(7.6,14.4): s.box(12,.16,1.3,X,-.13,z,'#b9b4ac',r=0)
for i in range(-14,15): s.box(1.6,.012,.14,i*4,.012,11,'#e8d9a0',r=0)
for i in range(-28,29):
    for z in(7.6,14.4): s.box(.02,.012,1.3,i*2,.026,z,'#8f8a84',r=0)
def house(x,z,ry,wall,roof,door,w=9,h=3.5,d=8,hero=False,lit='win',two=True):
    s.at(x,0,z,ry); y0=.45
    s.box(w+.2,y0+.05,d+.2,0,0,-d/2,'#8a7f78',r=.04); s.box(w,h,d,0,y0,-d/2,wall,r=.03)
    for i in range(int(h/.32)): s.box(w+.03,.02,.03,0,y0+.3+i*.32,.005,tuple(v*.80 for v in hx(wall)),r=0)
    H=h+y0; top=H+3.1 if two else H+2.2
    s.poly([(-w/2,H),(w/2,H),(0,top)],d,0,0,-d/2,wall,r=0)
    L=math.hypot(w/2+.5,top-H+.32); a=math.atan2(top-H,w/2)
    for k in(-1,1):
        s.box(L+.2,.2,d+1.1,k*(w/4+.18),(H+top)/2-.02,-d/2+.1,roof,r=.04,rot=(0,0,-k*a))
        for j in range(5): t=(j+.5)/5; s.box(.05,.05,d+1.12,k*(w/2+.35)*(1-t),H-.12+(top-H+.17)*t+.18,-d/2+.1,tuple(v*.72 for v in hx(roof)),r=0,rot=(0,0,-k*a))
        s.box(L+.2,.26,.12,k*(w/4+.18),(H+top)/2-.10,.62,'#f1ebe0',r=.02,rot=(0,0,-k*a))
    s.box(.8,1.7,.8,w*.27,top-1.5,-d*.55,'#9a5a48',r=.03); s.box(.95,.18,.95,w*.27,top+.2,-d*.55,'#c9b9a8',r=.03)
    def win(px,py,ww,wh,on=True):
        s.box(ww+.26,wh+.26,.10,px,py-.13,.03,'#f4eee2',r=.02); s.box(ww,wh,.06,px,py,.07,'@'+(lit if on else 'dark'),r=0); s.box(.06,wh,.04,px,py,.11,'#f4eee2',r=.01); s.box(ww,.06,.04,px,py+wh*.5,.11,'#f4eee2',r=.01); s.box(ww+.42,.08,.22,px,py-.2,.08,'#f4eee2',r=.02)
        for q in(-1,1): s.box(.30,wh+.12,.05,px+q*(ww/2+.30),py-.06,.03,door,r=.015)
    win(-2.75,y0+1.0,1.25,1.45); win(2.75,y0+1.0,1.25,1.45,R.random()>.35 or hero)
    if two: win(0,H+.55,1.15,1.15,R.random()>.4 or hero)
    # door
    s.box(1.36,2.36,.10,0,y0,.03,'#f4eee2',r=.02)
    if hero: s.box(1.06,2.16,.05,0,y0,.055,'#1a1412',r=0); D=dict(to='door')
    else: D={}
    s.box(1.05,2.15,.09,0,y0+.01,.08,door,r=.02,**D)
    for px in(-.24,.24):
        for py,ph in((.18,.75),(1.12,.72)): s.box(.34,ph,.03,px,y0+py,.125,tuple(v*.75 for v in hx(door)),r=.02,**D)
    s.sph(.05,.42,y0+1.02,.18,'#e2b34a',**D); s.sph(.022,0,y0+1.72,.135,'#e2b34a',**D)
    # porch
    s.box(w*.62,y0,2.3,0,0,1.15,'#b98b62',r=.02)
    for i in range(12): s.box(w*.62,.012,.012,0,y0+.001,.12+i*.19,'#8a6040',r=0)
    for i in range(3): s.box(2.0,y0*(1-(i+1)/4),.36,0,0,2.3+.18+i*.36-.02,'#a87a54',r=.02)
    pw=w*.31-.18
    for k in(-1,1):
        s.box(.2,2.5,.2,k*pw,y0,2.08,'#f4eee2',r=.03); s.box(.3,.16,.3,k*pw,y0,2.08,'#f4eee2',r=.02); s.box(.3,.16,.3,k*pw,y0+2.4,2.08,'#f4eee2',r=.02)
        s.box(pw-1.15,.08,.08,k*(pw+1.1)/2,y0+.85,2.08,'#f4eee2',r=.02)
        for i in range(5): s.box(.05,.8,.05,k*(1.25+i*(pw-1.35)/4),y0+.05,2.08,'#f4eee2',r=.01)
    s.box(w*.68,.16,2.75,0,y0+2.55,1.22,'#f4eee2',r=.03); s.box(w*.70,.12,2.95,0,y0+2.70,1.22,roof,r=.04,rot=(.09,0,0))
    s.box(.10,.16,.10,.95,y0+1.9,.10,'#2a2422',r=.02); s.box(.15,.24,.15,.95,y0+1.68,.2,'@porch' if hero else '@porch2',r=.03); s.box(.2,.05,.2,.95,y0+1.93,.2,'#2a2422',r=.02)
    s.box(1.1,.03,.6,0,y0+.002,.6,'#7b4a3a',r=.01)
    for k in(-1,1):
        for i in range(3): s.bush(k*(w*.31+.55+i*.62),.5,.5)
    s.box(1.5,.05,4.0,0,.0,5.05,'#c4bdb2',r=.02); s.at()
house(0,0,0,'#e9dcc2','#7d3b34','#2f6f78',hero=True)
house(-13,-.5,0,'#9fc0c8','#44506a','#c4573d'); house(13,-.3,0,'#e3b98a','#5a4a44','#466a48'); house(-26,.2,0,'#d8c9e0','#5d4668','#7a5236',lit='win'); house(26,0,0,'#c9d6a8','#6a4a3c','#a8433a')
PI=math.pi
house(-7,21.5,PI,'#e8c3b0','#4c4a5e','#3a6a86'); house(7,22,PI,'#b7cdb0','#7a4a38','#8a3a3a'); house(-21,21.7,PI,'#ead9a6','#3f5a6a','#5a4a7a'); house(21,21.6,PI,'#cfd3da','#6a3c3c','#2f6f58')
# lamps, fence, mailboxes, trees
for x,z,k in((-6.6,7.3,1),(6.6,14.7,-1),(-20,14.7,-1),(19.5,7.3,1)):
    s.cyl(.14,.3,x,0,z,'#2c3038'); s.cyl(.055,4.3,x,.2,z,'#2c3038',n=10); s.box(.07,.07,1.1,x,4.42,z+k*.5,'#2c3038',r=.02); s.box(.36,.14,.5,x,4.32,z+k*1.05,'#2c3038',r=.04); s.box(.26,.05,.38,x,4.28,z+k*1.05,'@lamp',r=.02)
for sx in(-1,1):
    for i in range(18):
        x=sx*(1.4+i*.30)
        if abs(x)>6.4: continue
        s.box(.13,.72,.05,x,0,6.7,'#f4f0e6',r=.02)
    s.box(5.0,.07,.04,sx*3.9,.22,6.66,'#f4f0e6',r=.01); s.box(5.0,.07,.04,sx*3.9,.5,6.66,'#f4f0e6',r=.01)
for x,z in((2.0,7.1),(-11,7.1),(15,7.1),(-9,14.9),(5,14.9)): s.box(.09,1.0,.09,x,0,z,'#7a5236',r=.02); s.box(.24,.24,.46,x,.98,z,'#c4483a',r=.08)
for x,z,h in((-5.6,4.2,4.6),(7.4,4.4,4.0),(-18.5,4.5,5),(19.4,3.6,4.6),(-14.4,17.5,4.8),(14.2,17.6,4.4),(0,18.0,4.2)): s.tree(x,z,h)
for i in range(130):
    x=R.uniform(-62,62); z=R.uniform(-46,-12.5) if i<100 else R.uniform(33,52); near=abs(x)<20 and z>-19 and z<0
    s.pine(x,z,R.uniform(7,13)*(1 if z<0 else 1.0),c=R.choice(['#2b5f45','#34704c','#275a4c']),far=not near,n=4)
for i in range(26): x=-31+i*2.45+R.uniform(-.6,.6); s.pine(x,-11.5+R.uniform(-1.4,1.0),R.uniform(6.5,10),far=abs(x)>16)
# bus stop (بيت أبو حسن قدّامه)
s.cyl(.05,2.6,-10.2,0,14.5,'#5a6270',n=10); s.box(.62,.62,.05,-10.2,2.25,14.5,'#f0c23a',r=.08)
moods={
 'night':dict(sky='#2a4a8c',skyI=.34,lights=[('sun',(-.55,.62,-.42),'#8fb2ff',1.25,.05),('pt',(.95,2.05,.75),'#ffb45a',55,.12),('spot',(-6.6,4.2,8.4),'#ffc070',420,(-6.6,0,8.6),2.0),('spot',(6.6,4.2,13.6),'#ffc070',420,(6.6,0,13.4),2.0),('spot',(-20,4.2,13.6),'#ffc070',420,(-20,0,13.4),2.0),('spot',(19.5,4.2,8.4),'#ffc070',420,(19.5,0,8.6),2.0)]+[('pt',(x,2.05,z),'#ffb45a',26,.12) for x,z in((-12,.3),(14,.5),(-8,20.7),(6,21.2))]+[('area',(k*2.75,2.2,.2),'#ffb860',26,(k*2.75,.4,3.6),(1.2,1.4)) for k in(-1,1)],emit=dict(win=('#ffb650',2.6),dark=('#22335c',.25),porch=('#ffcf80',14),porch2=('#ffc474',8),lamp=('#ffdca0',14)),vis=dict(win=1.5,porch=3.2,porch2=2.2,lamp=3.2,dark=.35)),
 'dusk':dict(sky='#8a7ac0',skyI=.75,lights=[('sun',(-.75,.26,-.55),'#ff9a58',3.4,.05),('pt',(.95,2.05,.75),'#ffb45a',34,.12)],emit=dict(win=('#ffb650',1.8),dark=('#5a5a90',.5),porch=('#ffcf80',9),porch2=('#ffc474',6),lamp=('#ffdca0',6)),vis=dict(win=1.3,porch=2.2,porch2=1.8,lamp=2,dark=.6)),
 'day':dict(sky='#a8d4ff',skyI=1.0,lights=[('sun',(-.45,.75,.55),'#fff0d2',4.2,.04)],emit=dict(win=('#9cc4dc',.6),dark=('#86aec8',.5),porch=('#f4ead2',.6),porch2=('#f4ead2',.6),lamp=('#f0ead8',.6))),
 'dawn':dict(sky='#b8a8dc',skyI=.7,lights=[('sun',(.8,.22,-.5),'#ffb880',2.8,.05)],emit=dict(win=('#e8a860',1.0),dark=('#7a86b8',.5),porch=('#ffcf80',5),porch2=('#ffc474',3),lamp=('#ffdca0',3)),vis=dict(porch=1.8)),
}
s.bake(moods,res=(2048,1024,512),spp=int(os.environ.get('SPP','48')),only=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None)
