from org import *
import cv2, cairocffi as cairo
W,H,spp,out=arg('W',540),arg('H',960),arg('spp',24),arg('out','out/oil.exr')
reset(); R=np.random.default_rng(3); IDX={'water':1,'boat':2,'girl':3,'gface':4,'boy':5,'reed':6,'hut':7,'buf':8,'lamp':9,'land':10,'bface':11,'hair':12}
def tag(o,k): o.pass_index=IDX[k]; return o
def M(n,c,r=.7,**k): return pbr(n,c,r,**k)
SK=M('sk','#d9935a',.6,sss=.15,sssc=.03); HAIR=M('hair','#1a1016',.75); RED=M('red','#c8241c',.7); WH=M('wh','#e8dcc2',.8); TAR=M('tar','#2a1a14',.35,coat=.4); WOOD=M('wd','#7a4a26',.7); REED=M('reed','#8a7a34',.8); REED2=M('reed2','#4e6a34',.8); GOLD=M('gd','#e0a030',.4,metal=.6); BUF=M('buf','#2c2830',.5); HORN=M('horn','#6a5a50',.5); BLUE=M('bl','#2a4c9a',.7); VEST=M('vest','#7a3a1e',.8)
# ---- the great fish: a glowing drawing under the water
X0,X1,Y0,Y1=-3.6,3.6,-4.2,4.8; TW,TH=1728,2160; FS=.46
sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,TW,TH); c=cairo.Context(sf); c.scale(TW/(X1-X0),TH/(Y1-Y0)); c.translate(-X0,Y1); c.scale(1,-1)
sp=catmull([(2.3,2.6),(1.95,1.2),(1.62,-.1),(1.25,-1.25),(.75,-2.05),(.1,-2.45),(-.62,-2.42)],40)[::-1]; n=len(sp); s_=np.linspace(0,1,n); wd=np.interp(s_,[0,.04,.12,.28,.5,.75,.92,1],[.05,.62,1.05,1.22,.98,.55,.2,.12])*FS
T_=np.gradient(sp,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True); N_=np.stack([-T_[:,1],T_[:,0]],1)
def poly(P,col,a=1): c.set_source_rgba(*[int(col[i:i+2],16)/255 for i in(1,3,5)],a); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.fill()
def fin(i,l,sd,sw,col): l*=FS; sw*=FS; b=sp[i]+N_[i]*wd[i]*.85*sd; k=[b+T_[i]*.2,b+N_[i]*sd*l*.9+T_[i]*sw,b+N_[i]*sd*l*.75+T_[i]*(sw+.27),b+N_[i]*sd*l*.4+T_[i]*(sw*.6+.3),b+T_[i]*.25]; q=catmull(k,12); poly(q,col); 
for i,l,sd in((int(n*.24),1.7,1),(int(n*.24),1.5,-1),(int(n*.55),.9,1),(int(n*.55),.9,-1)): fin(i,l,sd,.9,'#0fa0b0')
t0=sp[-1]; d0=T_[-1]; n0=N_[-1]; 
for sd in(1,-1): poly(catmull([t0-d0*.3*FS,t0+(d0*.9+n0*sd*.5)*FS,t0+(d0*2.4+n0*sd*1.75)*FS,t0+(d0*1.8+n0*sd*.5)*FS,t0+d0*.9*FS],14),'#12b4c0')
for k,(w,col) in enumerate(((1.0,'#0c7f9c'),(.84,'#14b3b8'),(.60,'#4fe0c4'),(.30,'#c8ffd8'))): poly(np.concatenate([sp+N_*wd[:,None]*w,(sp-N_*wd[:,None]*w)[::-1]]),col)
c.set_line_width(.022)
for i in range(int(n*.16),int(n*.93),7):
    for u in np.linspace(-.82,.82,7)+(i%2)*.12:
        if abs(u)>.9: continue
        p=sp[i]+N_[i]*wd[i]*u; r_=.17*wd[i]+.014; a=math.atan2(T_[i][1],T_[i][0]); c.set_source_rgba(.03,.36,.48,.9); c.new_sub_path(); c.arc(*p,r_,a+math.pi/2+.3,a+1.5*math.pi-.3); c.stroke()
        if R.random()<.28: c.set_source_rgba(1,.82,.35,1); c.arc(*p,r_*.45,0,7); c.fill()
for sd in(1,-1):
    e=sp[int(n*.085)]+N_[int(n*.085)]*wd[int(n*.085)]*.56*sd
    for r_,col in((.17,(.02,.10,.2)),(.14,(1,.86,.35)),(.095,(.02,.05,.12)),(.03,(1,1,1))): c.set_source_rgba(*col,1); c.arc(*(e+(np.array([.025,.035]) if r_==.03 else 0)),r_,0,7); c.fill()
    b=sp[4]+N_[4]*.16*sd; w=catmull([b,b-T_[4]*.35+N_[4]*sd*.2,b-T_[4]*.5+N_[4]*sd*.55,b-T_[4]*.3+N_[4]*sd*.85],12); c.set_line_width(.035); c.set_source_rgba(.4,.9,.8,1); c.move_to(*w[0]); [c.line_to(*q) for q in w[1:]]; c.stroke()
A=np.ndarray((TH,TW,4),np.uint8,sf.get_data()).copy(); cv2.imwrite('out/fish.png',A); 
g=cv2.GaussianBlur(A,(0,0),2.5); halo=cv2.GaussianBlur(A,(0,0),45).astype(float); f=np.clip(g[...,:3]*.95+halo[...,:3]*.55,0,255); cv2.imwrite('out/fish_e.png',f)
w=pbr('water','#04141f',.10,spec=.6); nn,l=nodes(w); tc=nn.new('ShaderNodeTexCoord'); t=imgtex(w,'out/fish_e.png',None,False,'CLIP'); mp=nn.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/(X1-X0),1/(Y1-Y0),1); mp.inputs['Location'].default_value=(-X0/(X1-X0),-Y0/(Y1-Y0),0); l.new(tc.outputs['Object'],mp.inputs[0]); l.new(mp.outputs[0],t.inputs[0]); l.new(t.outputs[0],P(w).inputs['Emission Color']); P(w).inputs['Emission Strength'].default_value=.80
no=nn.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.0; no.inputs['Detail'].default_value=3; m2=nn.new('ShaderNodeMapping'); m2.inputs['Scale'].default_value=(.9,3.2,1); bp=nn.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.45; bp.inputs['Distance'].default_value=.12; l.new(tc.outputs['Object'],m2.inputs[0]); l.new(m2.outputs[0],no.inputs['Vector']); l.new(no.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],P(w).inputs['Normal'])
tag(mesh('water',[(-90,-12,0),(90,-12,0),(90,160,0),(-90,160,0)],[(0,1,2,3)],w,smooth=False),'water')
# ---- the mashhoof
st,pr=np.array([1.55,2.6]),np.array([-1.35,-1.65]); d=(pr-st)/np.linalg.norm(pr-st); nr=np.array([-d[1],d[0]]); L=np.linalg.norm(pr-st); G_=[]; 
for u in np.linspace(-.10,1.16,60):
    b=st+d*L*u; hw=.52*max(0,math.sin(np.clip((u+.10)/1.26,0,1)*math.pi))**.55+.015; up=.95*max(0,(u-.72)/.44)**2.2+.35*max(0,(.12-u)/.22)**2; top=.36+up; bot=-.12+up*.9
    ring=[(hw,top),(hw*.93,(top*.6+bot*.4)),(hw*.6,bot),(0,bot-.03),(-hw*.6,bot),(-hw*.93,top*.6+bot*.4),(-hw,top),(-hw*.88,top),(-hw*.8,top*.6+bot*.4+.05),(-hw*.5,bot+.07),(0,bot+.05),(hw*.5,bot+.07),(hw*.8,top*.6+bot*.4+.05),(hw*.88,top)]
    G_.append([(*(b+nr*x),z) for x,z in ring])
tag(surf('boat',np.array(G_),TAR,closev=True),'boat')
for sd in(6,0): q=np.array(G_)[:,sd]; tag(tube('rail',q,.035,WOOD,8),'boat')
for u in(.18,.42,.66): b=st+d*L*u; tag(tube('seat',[(*(b+nr*.46),.27),(*(b-nr*.46),.27)],.07,WOOD,8,sx=.4),'boat')
# ---- people
def face(c,r,yaw,pitch,skin,look=(0,0),brow=0.05,mouth='o',k=''):
    e=empty('f',c,(math.radians(pitch),0,math.radians(yaw)),r); K=[]
    for s in(1,-1):
        K.append(sphere('ew',.235,M('ew','#fff6e6',.25),(s*.37,-.86,.05),24,scale=(1,.35,1.2))); K.append(sphere('ei',.15,M('ei','#1b0d0a',.12),(s*.37+look[0],-.945,.05+look[1]),20,scale=(1,.3,1.15))); K.append(sphere('eh',.045,emis('eh','#ffffff',2.5),(s*.37+look[0]-.05,-1.0,.12+look[1]),10))
        K.append(tube('br',catmull([(s*.16,-.95,.40+brow),(s*.38,-.95,.50+brow),(s*.60,-.80,.40+brow)],8),.045,HAIR,8)); K.append(sphere('ck',.17,M('ck','#e8683c',.8),(s*.58,-.78,-.24),16,scale=(1,.25,.7)))
    K.append(sphere('no',.095,skin,(0,-1.03,-.12),16)); K.append(sphere('mo',.12,M('mo','#5a1414',.5),(0,-.965,-.42),16,scale=(1.1,.25,.8 if mouth=='o' else .35)))
    for q in K: q.parent=e; tag(q,k)
gp=np.array([*(st+d*L*.72),.06]); hc=gp+(0.02,-.02,1.32); hr=.41
g=G((-1.1,-1.1,-.1),(1.1,1.1,1.2),.03); g.add(g.cap((0,.02,.28),(0,0,.82),.36,.18)).add(g.ell((0,-.10,.30),(.35,.36,.20)),.12); o=tag(g.mesh('dress',RED,loc=gp),'girl')
for a,b_,c_ in(((.17,-.02,.80),(.44,-.22,.72),(.60,-.36,1.14)),((-.17,-.02,.80),(-.36,-.24,.56),(-.16,-.44,.50))): g=G((-1,-1,0),(1,1,1.6),.025); g.add(g.path([a,b_,c_],[.125,.115,.085])); tag(g.mesh('sl',RED,loc=gp),'girl'); tag(sphere('hd',.085,SK,gp+c_,16),'gface')
tag(sphere('head',hr,SK,hc,40,scale=(1,.96,.98)),'gface'); face(hc,hr,-14,4,SK,(.05,.05),.06,'o','gface')
g=G((-.9,-.9,-1.1),(.9,.9,.9),.028); g.add(g.ell((0,.07,.07),(.455,.44,.445))); g.sub(g.ell((.05,-.36,-.10),(.36,.36,.36)),.05); g.add(g.path([(.03,-.27,.33),(-.19,-.33,.21),(-.36,-.21,.02)],[.07,.07,.05]),.09).add(g.path([(.03,-.27,.33),(.23,-.30,.22),(.37,-.18,.04)],[.07,.065,.05]),.09)
for s in(1,-1): g.add(g.path([(s*.36,.02,-.16),(s*.47,-.06,-.42),(s*.42,-.16,-.72)],[.12,.10,.05]),.05)
o=tag(g.mesh('ghair',HAIR,loc=hc),'hair'); 
for s in(1,-1): tag(sphere('rb',.075,GOLD,hc+(s*.47,-.08,-.44),12),'girl')
a=np.linspace(math.pi*1.2,math.pi*1.8,26); hb=np.stack([hc[0]+.475*np.cos(a),hc[1]+.07+.462*np.sin(a),hc[2]+.27+.05*np.sin(a*1)**2],1); [tag(sphere('coin',.034,GOLD,q,10),'girl') for q in hb[::2]]
lp=gp+(.60,-.40,1.16); tag(tube('lh',catmull([lp+(-.10,0,-.10),lp+(-.09,0,.02),lp+(0,0,.06),lp+(.09,0,.02),lp+(.10,0,-.10)],8),.014,TAR,6),'lamp'); tag(lathe('lb',[(.001,-.46),(.12,-.46),(.13,-.40),(.09,-.37)],TAR,20,loc=lp),'lamp'); tag(lathe('lt',[(.10,-.16),(.12,-.13),(.05,-.06),(.001,-.05)],TAR,20,loc=lp),'lamp'); tag(sphere('lg',.105,emis('lg','#ffbf5a',22),lp+(0,0,-.265),24,scale=(1,1,1.1)),'lamp'); LP=lp+np.array((0,0,-.265))
bp_=np.array([*(st+d*L*.10),.12]); g=G((-1,-1,-.1),(1,1,1.9),.03); g.add(g.cap((0,0,.62),(0,-.02,1.18),.27,.20)).add(g.cap((0,0,.12),(0,0,.66),.30,.26),.10); tag(g.mesh('bd',WH,loc=bp_),'boy'); g=G((-1,-1,.5),(1,1,1.6),.03); g.add(g.cap((0,0,.80),(0,-.02,1.16),.285,.235)); g.sub(g.rbox((0,-.35,1),(.07,.3,.5),.02),.03); tag(g.mesh('vs',VEST,loc=bp_),'boy')
P0=bp_+(-.62,-.55,-.8); P1=bp_+(.36,.10,2.75); pd=P1-P0
for s,q in((1,.60),(-1,.42)): h=P0+pd*q; g=G((-1.2,-1.2,0),(1.2,1.2,2.4),.03); g.add(g.path([(s*.22,0,1.12),tuple((np.array((s*.22,0,1.12))+(h-bp_))/2+(s*.20,-.05,-.06)),tuple(h-bp_)],[.105,.09,.07])); tag(g.mesh('ar',WH,loc=bp_),'boy'); tag(sphere('h',.085,SK,h,14),'bface')
tag(tube('pole',[P0,P1],.032,WOOD,8),'boy'); bh=bp_+(-.02,-.04,1.55); tag(sphere('bh',.32,SK,bh,32),'bface'); face(bh,.32,-30,16,SK,(-.02,-.05),.02,'s','bface')
g=G((-.8,-.8,-.9),(.8,.8,.7),.028); g.add(g.ell((0,.05,.08),(.365,.365,.35))); g.sub(g.ell((-.10,-.28,-.10),(.30,.30,.32)),.04); g.add(g.path([(.18,.18,-.05),(.30,.28,-.38),(.44,.36,-.62)],[.20,.15,.05]),.06); tag(g.mesh('sh',RED,loc=bh),'boy'); a=np.linspace(0,2*np.pi,40); [tag(tube('ag',np.stack([bh[0]+.355*np.cos(a),bh[1]+.05+.355*np.sin(a),np.full(40,bh[2]+z)],1),.03,TAR,8,cap=False),'boy') for z in(.16,.215)]
# ---- buffalo
def buffalo(x,y,z,r,yaw):
    g=G((-1.6,-1.6,-1.0),(1.6,1.6,1.4),.05); g.add(g.ell((0,.1,.2),(.42,.55,.42))).add(g.cap((0,-.2,.12),(0,-.82,-.16),.34,.25),.15).add(g.ell((0,1.0,-.15),(.62,1.0,.45)),.3); 
    for s in(1,-1): g.add(g.ell((s*.62,.05,.18),(.30,.10,.13),(0,s*.3,0)),.05)
    e=empty('bu',(x,y,z),(0,0,math.radians(yaw)),r); o=tag(g.mesh('bf',BUF),'buf'); o.parent=e
    for s in(1,-1): h=tag(tube('hn',catmull([(s*.26,.05,.50),(s*.75,.25,.62),(s*1.05,.50,.86),(s*.86,.62,1.18)],10),np.linspace(.13,.03,31),HORN,10),'buf'); h.parent=e; q=tag(sphere('by',.075,M('by','#0a0608',.05,coat=1),(s*.31,-.36,.34),12),'buf'); q.parent=e; q=tag(sphere('ns',.05,M('ns','#0a0608',.3),(s*.11,-1.06,-.10),8),'buf'); q.parent=e
buffalo(-2.75,4.6,.10,.95,38); buffalo(3.5,6.4,.12,1.0,-28); buffalo(-1.55,7.2,.10,.85,12)
# ---- reed house with a lit door
hx,hy=-3.6,17; ns_=9
for i in range(ns_):
    y=hy+i*1.35; a=np.linspace(0,math.pi,26); tag(tube('rib',np.stack([hx+2.7*np.cos(a),np.full(26,y),3.9*np.sin(a)**.8],1),np.interp(np.sin(a),[0,1],[.32,.16]),REED,10),'hut')
a=np.linspace(0,math.pi,26); tag(surf('vault',np.array([[(hx+2.6*math.cos(t),y,3.75*math.sin(t)**.8) for t in a] for y in(hy,hy+11)]),M('mat','#6a5426',.9)),'hut'); tag(mesh('front',[(hx+2.6*math.cos(t),hy+.05,3.75*math.sin(t)**.8) for t in a],[tuple(range(26))],M('mat2','#7a6230',.9),smooth=False),'hut')
tag(mesh('door',[(hx-.75,hy-.05,.1),(hx+.75,hy-.05,.1),(hx+.75,hy-.05,1.7),(hx+.4,hy-.05,2.2),(hx-.4,hy-.05,2.2),(hx-.75,hy-.05,1.7)],[(0,1,2,3,4,5)],emis('door','#ff9a30',7),smooth=False),'hut')
for s in(1,-1): tag(tube('col',[(hx+s*2.2,hy-.5,0),(hx+s*2.25,hy-.5,4.6)],np.array([.34,.14]),REED,10),'hut')
light('POINT',(hx,hy-1.5,1.4),260,'#ff9a40',.4); tag(sphere('isle',1,M('isle','#1c2418',.9),(hx,hy+4,-.35),40,scale=(6.5,9,.55)),'land'); tag(sphere('isle2',1,M('isle','#1c2418',.9),(9,30,-.35),40,scale=(9,8,.9)),'land')
# ---- reeds
def clump(cx,cy,n,sp_,h,lean):
    for k in range(n):
        x=cx+R.normal(0,sp_); y=cy+R.normal(0,sp_); hh=h*R.uniform(.6,1.1); ln=lean+R.normal(0,.13); P_=catmull([(x,y,-.1),(x+ln*.25*hh,y,hh*.5),(x+ln*.9*hh+R.normal(0,.05),y+R.normal(0,.1),hh)],8); tag(tube('r',P_,np.linspace(.030,.006,len(P_)),REED2 if k%3 else REED,5),'reed')
        if k%4==0: q=P_[-1]; tag(tube('pl',catmull([q,q+(ln*.2,0,.22),q+(ln*.5+.04,0,.42)],6),np.array([.01,.05,.06,.055,.05,.045,.04,.035,.03,.025,.02,.015,.005]),M('pl','#c9a566',.9),6),'reed')
        for j in range(2): b=P_[int(len(P_)*(.3+.25*j))]; s=R.choice([-1,1]); q=catmull([b,b+(s*.22,0,.25),b+(s*.55,0,.22),b+(s*.8,0,-.02)],6); tag(tube('lf',q,np.interp(np.linspace(0,1,len(q)),[0,.3,1],[.012,.03,.003]),REED2,4,sx=.3),'reed')
clump(-2.55,-2.6,26,.28,2.6,.10); clump(2.75,-2.9,30,.30,2.9,-.12); clump(-3.4,1.6,22,.35,2.9,.06); clump(3.7,2.2,26,.40,3.1,-.05); clump(1.9,-4.6,16,.35,1.5,-.2); clump(-2.0,-4.9,14,.3,1.3,.2)
for k in range(12): clump(R.uniform(-14,14),R.uniform(12,24),14,.5,2.6,0)
# ---- light: one lantern against the moon
MO=np.array([2.9,60,15.0]); light('SUN',(0,0,0),1.7,'#8fb4ff',.05,target=(-2.9,-60,-22)); light('POINT',LP,170,'#ff9a3c',.09); light('POINT',LP+(-.1,-.9,.3),40,'#ffb060',.3); light('POINT',bp_+(-.7,-1.0,1.5),30,'#ffb060',.3); light('SPOT' if 0 else 'POINT',(-2.6,2.6,2.6),60,'#7fa8ff',.6); light('POINT',(3.0,4.2,2.4),60,'#7fa8ff',.6); light('AREA',(-5,-7,6),130,'#4a78d8',5,target=(0,0,.6)); light('POINT',(-.5,-2.6,.15),16,'#4fe0c4',.8)
tag(sphere('moon',4.6,emis('moon','#ffe9a6',.75),MO,48),'land').pass_index=20
world(color='#16306a',strength=.55); camera((0,-8.6,3.5),(0.05,0,2.12),36/2/math.tan(math.radians(25)))
s=setup(W,H,spp,bounces=4,exposure=0,passes=('use_pass_object_index','use_pass_normal','use_pass_z')); render_exr(out)
