"""The jar story: every shot.   jar.py shots=all|a,b [F=mid|all] [W=1080 spp=16 step=2 dir=out]"""
from places import *; from places import _MC; import places
FPS=24
sm=lambda a,b,t: float(np.clip((t-a)/(b-a+1e-9),0,1)**2*(3-2*np.clip((t-a)/(b-a+1e-9),0,1)))
def key(t,*ks):
    if t<=ks[0][0]: return np.array(ks[0][1],float)
    for (a,u),(b,v) in zip(ks,ks[1:]):
        if t<=b: q=sm(a,b,t); return np.array(u,float)*(1-q)+np.array(v,float)*q
    return np.array(ks[-1][1],float)
mix=lambda A,B,k:[tuple(np.array(a)*(1-k)+np.array(b)*k) for a,b in zip(A,B)]
def flap(t,seq=('oh','flat','gasp','flat','oh','smile'),r=9): return seq[int(t*r)%len(seq)]
HP=dict(Rp=(0.3,0.2,-1),Lp=(-0.3,0.2,-1),Rd=(0.7,-0.2,-0.5),Ld=(-0.7,-0.2,-0.5))
FWD2=lambda s:[(s*0.112,0.004,0.640),(s*0.215,-0.030,0.545),(s*0.205,-0.150,0.545),(s*0.165,-0.255,0.590)]
AIM=lambda s:[(s*0.112,0.004,0.640),(s*0.210,-0.060,0.610),(s*0.190,-0.180,0.640),(s*0.160,-0.290,0.670)]
UPH=lambda s:[(s*0.112,0.004,0.640),(s*0.245,-0.010,0.620),(s*0.290,-0.030,0.740),(s*0.265,-0.060,0.860)]
CALL=lambda s:[(s*0.112,0.004,0.640),(s*0.250,-0.050,0.610),(s*0.250,-0.150,0.690),(s*0.150,-0.235,0.760)]
SWING=lambda s,a:[(s*0.112,0.004,0.640),(s*0.200,0.016-a*0.06,0.520),(s*0.215,-0.020-a*0.16,0.425+abs(a)*0.03),(s*0.190,-0.058-a*0.24,0.370+max(0,a)*0.10)]
bl=lambda t,*cs:min(1,1.25*max([max(0,1-abs(t-c)/0.09) for c in cs]+[0]))
def laugh(t,ph=0,k=1.0): 
    s=math.sin(2*np.pi*4.3*t+ph); return dict(mouth='grin',pitch=-0.15*k+0.055*k*s,sq=1+0.022*k*s,roll=0.05*k*math.sin(5*t+ph),fx=dict(browi=9,browy=-14,lid=0.93,gx=0,gy=0))
def walk(t,v=1.6,amp=0.075,sw=1.0,ph=0): p=t*v+ph; a=math.sin(2*np.pi*p); return dict(step=p,amp=amp,R=SWING(-1,a*sw),L=SWING(1,-a*sw),sway=0.05*a)
DY=[]
def Pn(who,at,f=0,**p): r=person(who,at,f,**p); DY.append(r); return r
S_={}
def shot(n,a,b,st):
    def d(fn): S_[n]=(a,b,st,fn); return fn
    return d
J=lambda: places.CUR['jar']
CUR=places.CUR={}
def thin(n,col,ior):
    """see-through with a clear reflection; light passes straight"""
    m=D.materials.new(n); m.use_nodes=True; no,l=nodes(m); no.clear(); a=no.new('ShaderNodeBsdfTransparent'); a.inputs[0].default_value=srgb(col); b=no.new('ShaderNodeBsdfAnisotropic') if hasattr(bpy.types,'ShaderNodeBsdfAnisotropic') else no.new('ShaderNodeBsdfGlossy'); b.inputs['Roughness'].default_value=0.04; lw=no.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=0.5; f=no.new('ShaderNodeMapRange'); f.inputs[1].default_value=0.35; f.inputs[2].default_value=1.0; f.inputs[3].default_value=0.03; f.inputs[4].default_value=0.30; l.new(lw.outputs['Facing'],f.inputs[0]); x=no.new('ShaderNodeMixShader'); o=no.new('ShaderNodeOutputMaterial'); l.new(f.outputs[0],x.inputs[0]); l.new(a.outputs[0],x.inputs[1]); l.new(b.outputs[0],x.inputs[2]); l.new(x.outputs[0],o.inputs[0]); return m
JX=(0.92,0.10,0.032)
# ---------------- places
def st_hall():
    M=iraq.mats(); hall(M); hall_light(); CUR['jar']=jar8(JX); CUR['M']=M
def st_hallc():                                  # the same hall with the jar in the middle, for close views
    M=iraq.mats(); hall(M); hall_light(); CUR['jar']=jar8((0,0,0.032)); CUR['M']=M; light('AREA',(-1.3,-2.2,1.9),40,'#ffe2b8',0.8,(0,-0.5,0.9))
def st_halln():
    M=iraq.mats(); hall(M); CUR['jar']=jar8(JX); CUR['M']=M; world('warm_restaurant_night',0.16,tint='#8fa6e0',cam=None); light('AREA',(0.2,-4.6,2.6),75,'#b9ccff',2.2,(0.8,0,0.8)); light('AREA',(2.6,-1.9,0.9),20,'#ffc48a',0.7,(1.7,0.1,0.3)); light('AREA',(-3.2,-2.0,4.5),260,'#86aaff',1.2,(0.6,0,0.6)); light('AREA',(2.5,-3,2.2),28,'#ffb877',1.0,(0.9,0,0.9)); light('AREA',(0.4,2.6,5.0),90,'#ffc48a',1.0,(0.4,3.2,1.0))
def st_gated(): M=mats2(); gate(M,'day'); CUR['M']=M; army(M)
def st_gates(): M=mats2(); gate(M,'sunset'); CUR['M']=M; CUR['jar']=jar8((0,-2,0.26),turts=False,s=0.86); sled(M)
def st_gaten(): M=mats2(); gate(M,'night'); CUR['M']=M; light('AREA',(0.9,-6.0,2.4),150,'#ffd2a6',1.8,(0,-1.2,1.2)); light('AREA',(-2.2,-2.6,1.6),35,'#a9c4ff',1.0,(0,-1.0,1.2)); light('AREA',(-1.5,-15.0,4.0),420,'#ffd2a6',2.5,(0.2,-7.5,0.8))
def st_hills(): M=mats2(); hill(M,'sunset'); CUR['M']=M; CUR['jar']=jar8((0,0,9),turts=False,s=0.80); sled(M)
def st_hillk(): M=mats2(); hill(M,'sunset'); CUR['M']=M; z=float(hz(0.1,0.0)); CUR['jar']=jar8((0.1,0.0,z-0.02),s=0.86)
def st_hilln(): M=mats2(); hill(M,'night'); CUR['M']=M; z=float(hz(0.1,0.0)); CUR['jar']=jar8((0.1,0.0,z-0.02),s=0.86); light('AREA',(-1.6,-3.4,z+1.6),34,'#bcd2ff',1.0,(0.1,0,z+0.7)); light('AREA',(1.9,-2.0,z+0.8),16,'#ffb877',0.6,(0.1,0,z+0.8))
def st_ruin(): M=mats2(); ruins(M); CUR['M']=M
def st_cut(): M=iraq.mats(); CUR['jar']=cutjar(M); CUR['M']=M
def st_block(): M=mats2(); block(M); CUR['M']=M; CUR['jar']=jar8((-0.75,-0.75,0),s=0.42)
def sled(M):
    e=empty('sled'); K=[box('sl',(1.5,1.35,0.07),M['wood'],0.02,loc=(0,0,0.20))]+[box('sl',(1.55,0.12,0.12),M['darkwood'],0.03,loc=(0,y,0.12)) for y in(-0.55,0.55)]
    for x in(-0.6,0.6):
        for y in(-0.72,0.72): w=lathe('wh',[(0.02,-0.05),(0.20,-0.05),(0.22,0),(0.20,0.05),(0.02,0.05)],M['wood'],28,loc=(x,y,0.21)); w.rotation_euler=(np.pi/2,0,0); K+=[w,sphere('hb',0.05,M['brass'],(x,y*1.09,0.21),14)]; K[-2].name='wheel'
    parent(K,e); CUR['sled']=e; CUR['wh']=[o for o in K if o.name.startswith('wheel')]
def move_cart(x,y,z,tilt=0,roll=0,yaw=0):
    e=CUR['sled']; e.location=(x,y,z); e.rotation_euler=(0,tilt,yaw)
    for w in CUR['wh']: w.rotation_euler=(np.pi/2,roll,0)
    r=CUR['jar']['root']; h=0.235; r.location=(x+h*math.sin(tilt)*math.cos(yaw),y+h*math.sin(tilt)*math.sin(yaw),z+h*math.cos(tilt)); r.rotation_euler=(0,tilt,yaw)
def army(M):
    P2=[]
    for k in range(4):
        b=set(D.objects); PZ.clear(); p=k/4+0.02; r=person('haris',(0,0,0),0,step=p,amp=0.06,R=SWING(-1,math.sin(2*np.pi*p)*0.8),L=CHEST(1),mouth='flat',fx=dict(browi=-12,browy=0,gx=0,gy=0),yaw=0); bpy.context.view_layer.update(); o=[q_ for q_ in D.objects if q_ not in b and q_.type=='MESH']
        for q_ in o: mw=q_.matrix_world.copy(); q_.parent=None; q_.matrix_world=mw
        for q_ in o: q_.data=q_.data if q_.data.users==1 else q_.data.copy()
        j=join(o,'gd'); j.data.transform(j.matrix_world); j.matrix_world=Matrix.Identity(4); P2.append(j.data); D.objects.remove(j)
    for q_ in [q_ for q_ in D.objects if q_.name.startswith(('root','hd','sh','foot','hand','hl','e.')) and q_.type=='EMPTY']: D.objects.remove(q_)
    CUR['ar']=P2; CUR['men']=[]
    for i in range(9):
        for j in range(7):
            x=(j-3)*0.92+(0.0 if i%2 else 0.0); y=0.6-i*1.02; o=D.objects.new('man',P2[0]); link(o); CUR['men'].append((o,x,y,(i*3+j)%4))
            if j in(0,6) and i%2==0: q_=[tube('pole',[(x+(-0.45 if j==0 else 0.45),y,0),(x+(-0.45 if j==0 else 0.45),y,2.9)],0.022,M['wood'],10)]; CUR.setdefault('fl',[]).append((x+(-0.45 if j==0 else 0.45),y))
    CUR['fm']=cloth('flag','#1c6a72'); CUR['fm2']=cloth('flag2','#a8322a')
# ---------------- the shots; each returns (camera, look at, lens, f-stop, focus point)
L0=lambda s,i=0:(0.822*s,)
@shot('01',0.0,1.12,'hallc')
def f(t,u):
    jar_state(J(),{0:t-0.50}); z=float(key(t,(0.0,(0.93,)),(0.52,(0.92,)),(0.92,(0.42,)),(1.2,(0.40,)))[0]); y=float(key(t,(0,(-2.05,)),(0.5,(-1.75,)),(1.0,(-2.15,)))[0]); return (0.30,y,z+0.10),(0.0,-0.60,z),50,2.8,(0,-0.82,z)
@shot('02',1.12,3.28,'hall')
def f(t,u):
    k=sm(1.12,1.35,t); w=math.sin(t*16)*0.018; Pn('numan',(-0.35,-0.6,0.03),6,R=mix(HANG(-1),UPH(-1),k),L=mix(HANG(1),UPH(1),k),Rh='open',Lh='open',Rp=(0,-1,0),Lp=(0,-1,0),mouth=flap(t,('yelp','oh','gasp','yelp','flat')),fx=dict(gx=0.05,gy=0.02,browi=-20,browy=-22,eh=146,ew=112,lid=bl(t,2.42)),roll=0.05*math.sin(t*7),pitch=-0.03+0.05*math.sin(t*9),yaw=2,lean=0.05*k,sq=1+w); return (-0.28,-3.15+0.42*u,1.42),(-0.33,-0.6,1.28),50,2.4,(-0.35,-0.85,1.3)
@shot('03',3.28,5.52,'hall')
def f(t,u):
    jar_state(J(),{}); Pn('numan',(-0.98,-0.35,0.03),20,R=HANG(-1),L=mix(HANG(1),POINT(1),sm(3.3,3.7,t)),mouth=flap(t),fx=dict(gx=0.6,gy=-0.2,browi=-6,browy=-6,lid=bl(t,4.2)),yaw=20,pitch=0.04*math.sin(t*6)); Pn('wali',(-0.05,2.9,0.56),-6,R=HIP(-1),L=HIP(1),**HP,mouth='flat',fx=dict(gx=0.2,gy=0.3,browi=8,browy=-8,lid=bl(t,3.8,5.1)),roll=0.05*sm(4,4.6,t)); Pn('haris',(1.75,2.2,0),-20,mouth='flat',fx=dict(gx=-0.6,browi=6,browy=0),yaw=-10); Pn('abu',(0.02,0.95,0.03),-8,R=HANG(-1),L=CHEST(1),mouth='smile',fx=dict(gx=0.5,gy=-0.2,browi=6,browy=-8,lid=bl(t,4.6)),yaw=-10); return (-0.75+0.30*u,-6.3+0.75*u,1.75-0.1*u),(0.08,0,1.50),40,4,(-0.2,0,1)
@shot('04',5.52,7.02,'hall')
def f(t,u):
    Pn('wali',(-0.05,2.9,0.56),0,R=CHEST(-1),L=mix(HANG(1),AIM(1),sm(5.6,5.9,t)),Lh='grip',yaw=0,**{**laugh(t),'pitch':-0.20+0.06*math.sin(27*t)}); return (0.02,0.15-0.0+0.35*u,1.62),(-0.05,2.9,1.58),50,2.8,(-0.05,2.7,1.6)
@shot('05',7.02,8.50,'hall')
def f(t,u):
    for i,(w,x,y,a) in enumerate((('tajir',-0.86,1.15,14),('shaikh',-0.30,1.50,4),('haris',0.30,1.10,-6),('tajir2',0.90,1.50,-14))): Pn(w,(x,y,0.0),a,R=CHEST(-1),L=(CHEST,AIM,CHEST,HANG)[i](1),yaw=(6,-10,4,-6)[i],**laugh(t,i*1.7,1.1))
    J()['root'].location=(9,0,0); return (0.30-0.4*u,-3.55+0.2*u,1.55),(0.03,1.2,1.30),42,4,(0,1.2,1.4)
@shot('06',8.50,10.58,'hallc')
def f(t,u):
    jar_state(J(),{}); Pn('abu',(-0.86,-0.62,0.03),24,R=HANG(-1),L=mix(HANG(1),POINT(1),sm(8.7,9.2,t)),mouth=('oh','smile')[t>9.6],pitch=-0.16*sm(8.7,9.6,t),fx=dict(gx=0.6,gy=-0.6,browi=6,browy=-14,lid=bl(t,9.3)),yaw=24); z=0.35+1.0*sm(8.5,10.5,t); return (-0.42,-4.35+0.1*u,z),(-0.24,0,z*0.55+0.62),38,3.5,(-0.2,-0.4,1)
@shot('07',10.58,12.18,'hallc')
def f(t,u):
    jar_state(J(),{}); a=-0.62+0.95*u; return (math.sin(a)*2.05,-math.cos(a)*2.05,1.16),(math.sin(a+0.16)*0.35,-math.cos(a+0.16)*0.35,1.00),42,2.8,(math.sin(a+0.1)*0.8,-math.cos(a+0.1)*0.8,1)
@shot('08',12.18,13.56,'hallc')
def f(t,u): jar_state(J(),{}); return (0.62-0.14*u,-1.85+0.22*u,0.98),(0.06,-0.80,0.955),58,2.4,(0.0,-0.88,0.94)
@shot('09',13.56,16.62,'hallc')
def f(t,u): jar_state(J(),{}); z=float(key(t,(13.56,(0.93,)),(14.7,(0.20,)))[0]); return (1.42-0.10*u,-1.95+0.25*u,z*0.7+0.20),(0.74,0,z),50,3.2,(0.80,-0.05,z)
@shot('10',16.62,19.02,'gated')
def f(t,u):
    n=int(t*12); 
    for o,x,y,p in CUR['men']: k=(n//2+0)%4; o.data=CUR['ar'][k]; o.location=(x,y-0.5*(t-16.62),0.035*(k%2)); 
    for i,(x,y) in enumerate(CUR['fl']): 
        yy=y-0.5*(t-16.62)*0; q_=surf('flg',np.array([[(x+0.02+a*0.72,yy+0.10*math.sin(a*6-t*9+i)*a,2.86-b*0.46-0.06*a) for b in np.linspace(0,1,6)] for a in np.linspace(0,1,18)]),CUR['fm'] if i%2 else CUR['fm2']); solid(q_,0.012); DY.append(q_)
    return (0.9-0.7*u,-10.2+0.5*u,1.35+1.9*u),(0,-2.0,1.75+0.2*u),34,8,(0,-6,1)
@shot('11',19.02,20.18,'hall')
def f(t,u):
    J()['root'].location=(0.62,1.72,0); J()['root'].scale=(0.92,)*3; Pn('wali',(-0.35,1.75,0.0),24,R=HIP(-1),L=HIP(1),**HP,mouth=flap(t,('grin','oh','smile','grin')),lean=0.05,fx=dict(gx=0.8,gy=-0.1,browi=16,browy=-12,lid=0.25+bl(t,19.8)),yaw=16,roll=-0.10+0.03*math.sin(t*5)); return (-0.35+0.1*u,-1.35+0.25*u,1.52),(0.0,1.7,1.34),50,2.8,(-0.3,1.5,1.4)
@shot('12',20.18,21.42,'halln')
def f(t,u): jar_state(J(),{}); return (-0.45+0.1*u,-5.2+0.9*u,1.25),(0.55,0,1.15),40,4,(0.92,-0.6,0.9)
@shot('13',21.42,23.14,'halln')
def f(t,u): jar_state(J(),{2:t-21.50}); z=float(key(t,(21.42,(0.95,)),(21.55,(0.93,)),(21.95,(0.26,)))[0]); x=JX[0]; return (x+1.05-0.15*u,-1.95+0.40*u,z*0.7+0.30),(x+0.76,0.1,z),54,3.2,(x+0.8,0.05,z)
@shot('14',23.14,24.50,'halln')
def f(t,u):
    jar_state(J(),{2:9}); k=lambda a:sm(22.86+a,23.55+a,t); x0=JX[0]
    for w,a,b,f_,d,g in(('wali',(-1.9,-0.2),(0.10,-0.20),42,0.0,0.7),('haris',(-2.2,0.9),(0.36,1.05),40,0.12,0.7),('numan',(3.0,-0.3),(1.70,-0.25),-42,0.05,-0.7)):
        q_=k(d); p=dict(walk(t,3.0,0.09)) if q_<0.98 else dict(R=CHEST(-1),L=CHEST(1)); Pn(w,(a[0]*(1-q_)+b[0]*q_,a[1]*(1-q_)+b[1]*q_,0.03),f_,**{**p,'lean':0.10,'pitch':0.16*q_,'mouth':'oh','yaw':0,'fx':dict(gx=g*0.5,gy=0.5,browi=6,browy=-22,eh=142)})
    return (0.80,-5.1+0.35*u,1.50),(0.88,0,1.12),40,4,(0.9,-0.3,1)
@shot('15',24.50,26.62,'halln')
def f(t,u):
    J()['root'].location=(9,0,0)
    if 'cup' not in CUR:
        M=CUR['M']; g=thin('gls','#f4fbff',1.45); w=thin('wtr','#d8f2fa',1.33); n_=w.node_tree; mx_=[x for x in n_.nodes if x.type=='MIX_SHADER'][0]; em_=n_.nodes.new('ShaderNodeEmission'); em_.inputs[0].default_value=srgb('#6fc0dc'); em_.inputs[1].default_value=0.55; [n_.links.remove(k_) for k_ in list(mx_.inputs[2].links)+list(mx_.inputs[0].links)]; mx_.inputs[0].default_value=0.55; n_.links.new(em_.outputs[0],mx_.inputs[2]); lathe('cup',[(1e-3,0.0),(0.075,0.0),(0.082,0.02),(0.098,0.23),(0.092,0.23),(0.077,0.03),(1e-3,0.022)],g,64,loc=(0.13,-1.6,0.86)); lathe('wtr',[(1e-3,0.024),(0.0765,0.032),(0.0885,0.165),(1e-3,0.165)],w,64,loc=(0.13,-1.6,0.86)); lathe('tray',[(1e-3,0),(0.33,0),(0.36,0.03),(0.35,0.035),(0.32,0.012),(1e-3,0.012)],M['brass'],64,loc=(0.13,-1.6,0.84)); lathe('tb',[(1e-3,0.79),(0.55,0.79),(0.57,0.815),(0.55,0.84),(1e-3,0.84)],M['wood'],64,loc=(0,-1.6,0)); lathe('tl',[(0.25,0),(0.06,0.1),(0.05,0.7),(0.2,0.79)],M['darkwood'],32,loc=(0,-1.6,0)); CUR['cup']=1; sc_=bpy.context.scene.cycles; sc_.max_bounces=10; sc_.transmission_bounces=10; light('AREA',(-0.9,-2.0,1.7),14,'#ffd9a8',0.4,(0,-1.6,0.95)); light('AREA',(0.7,-0.8,1.5),12,'#9fc0ff',0.4,(0,-1.6,0.95))
    Pn('wali',(-0.17,-0.72,0.0),6,R=HANG(-1),L=HANG(1),lean=0.16,pitch=0.22,mouth=('oh','flat')[t>25.5],yaw=0,fx=dict(gx=0.1,gy=0.7,browi=(6,-14)[t>25.7],browy=-14,eh=140,lid=bl(t,25.4,25.75))); return (0.06,-3.05+0.22*u,1.10),(0.0,-1.5,1.16),50,5.0,(0.1,-1.45,1.0)
@shot('16',26.62,29.90,'hall')
def f(t,u):
    J()['root'].location=(0.70,1.6,0.0); la=t>28.9; k=sm(27.6,28.0,t); p=laugh(t) if la else dict(mouth=flap(t,('grin','oh','grin','flat','gasp')),fx=dict(gx=0.5*(1-k),gy=0,browi=14,browy=-12,lid=bl(t,27.5,28.6)),pitch=0.05*math.sin(t*8),roll=0.06*math.sin(t*4)); Pn('wali',(-0.42,1.7,0.0),10,R=HIP(-1),L=mix(HANG(1),AIM(1),k),Rp=HP['Rp'],Rd=HP['Rd'],yaw=10,**p); Pn('shaikh',(-1.35,2.4,0),18,R=CHEST(-1),L=HANG(1),yaw=6,**laugh(t,2,0.8)); return (-0.1,-2.0+0.45*u,1.45),(-0.05,1.7,1.30),42,3.5,(-0.4,1.5,1.4)
@shot('17',29.90,32.46,'gates')
def f(t,u):
    x=0.0; y=-3.0-0.55*(t-29.9); jar_state(J(),{}); move_cart(x,y,0,0,-(t-29.9)*2.6,np.pi/2); w=walk(t,1.35,0.07,0.4); Pn('numan',(x+0.05,y-1.45,0),0,**{**w,'R':FWD(-1),'L':HANG(1)},lean=0.12,pitch=0.22,mouth='wobble',fx=dict(gx=0,gy=0.6,browi=-26,browy=-6,lid=0.35),yaw=0); Pn('abu',(x+1.0,y-0.3,0),-4,**walk(t,1.5,0.06,0.5,0.3),pitch=0.12,mouth='uneasy',fx=dict(gx=-0.5,gy=0.3,browi=-24,browy=-6,lid=bl(t,31.0)),yaw=-16); Pn('haris',(-1.40,-1.1,0),4,R=HIP(-1),L=AIM(1),Rp=HP['Rp'],Rd=HP['Rd'],mouth=flap(t,('yelp','oh','grin')),fx=dict(gx=0.2,gy=0.2,browi=-18,browy=0),yaw=6,pitch=0.04*math.sin(t*11)); return (0.55,-10.4-0.25*u,1.15+0.1*u),(0.05,-2,1.95),36,6,(0,-5.5,1)
@shot('18',32.46,35.30,'hills')
def f(t,u):
    x=-3.3+0.75*(t-32.46); y=-1.3; h=lambda a:float(hz(a,y)); sl=math.atan((h(x+0.4)-h(x-0.4))/0.8); jar_state(J(),{}); move_cart(x,y,h(x)-0.02,-sl,(t-32.46)*3.4,0); xn=x+1.75; Pn('numan',(xn,y,h(xn)-0.03),90,**{**walk(t,1.5,0.08,0.3),'R':FWD(-1),'L':FWD(1)},lean=0.22,mouth='wobble',fx=dict(gx=0.2,gy=0.1,browi=-16,browy=-4,lid=bl(t,33.6)),yaw=-28,pitch=0.05); DY.append(tube('rope',catmull([(xn-0.28,y-0.16,h(xn)+0.72),(xn-0.7,y-0.05,h(xn)+0.35),(x+0.72,y,h(x+0.7)+0.22)],8),0.022,CUR['M']['wood'],8)); xb=x-1.22; Pn('abu',(xb,y-0.05,h(xb)-0.03),90,**{**walk(t,1.8,0.08,0.2),'R':FWD2(-1),'L':FWD2(1)},Rh='open',Lh='open',lean=0.30,mouth='uneasy',fx=dict(gx=0.2,gy=-0.1,browi=-14,browy=-6,lid=bl(t,34.2)),yaw=-30); return (x+0.72,-10.4,h(x)+1.05),(x+0.62,0,h(x)+1.25),40,6,(x,y,1)
@shot('19',35.30,36.50,'hillk')
def f(t,u):
    jar_state(J(),{}); Pn('numan',(-1.05,-0.6,float(hz(-1.05,-0.6))-0.02),200,R=HANG(-1),L=HANG(1),pitch=0.05,mouth='flat'); Pn('abu',(-1.75,-0.8,float(hz(-1.75,-0.8))-0.02),190,R=HANG(-1),L=HANG(1),mouth='flat'); return (0.35,-9.5-1.0*u,3.5+0.35*u),(0.0,2,3.05),36,8,(0,0,2)
@shot('20',36.50,38.66,'hilln')
def f(t,u):
    z=J()['at'][2]; jar_state(J(),{0:t-37.93}); k=sm(38.02,38.2,t); y=-1.05; x=-1.02; g=float(hz(x,y)); Pn('abu',(x,y,g-0.02),20,R=HANG(-1),L=HANG(1),pitch=0.30*(1-k)-0.02,roll=0.18*(1-k),mouth=('flat','gasp')[k>0.5],fx=dict(gx=0.7*k,gy=0.3*k,browi=(2,-10)[k>0.5],browy=-20*k,lid=1-k,eh=128+22*k),yaw=18+10*k,sq=1+0.012*math.sin(3*t)); return (-0.46,-5.3+0.45*u,z+1.0),(-0.42,0,z+0.98),42,3.5,(-0.4,-0.9,z+0.8)
@shot('21',38.66,39.36,'hilln')
def f(t,u): z=J()['at'][2]; s=0.86; jar_state(J(),{0:9,1:t-38.72}); y=float(key(t,(38.7,(0.90,)),(39.12,(0.25,)))[0]); return (1.55,-1.62,z+s*(y*0.5+0.45)),(0.52,-0.50,z+s*y),46,2.8,(0.5,-0.5,z+s*y)
@shot('22',39.36,41.44,'hilln')
def f(t,u):
    z=J()['at'][2]; q_=sm(39.4,40.2,t); jar_state(J(),{0:9,1:9,**{i:t-40.30-0.03*((i*3)%6) for i in range(2,8)}},shake=q_*(1 if t<40.95 else 0.6),t=t); k=math.sin(t*61)*0.012*q_; return (-0.55+0.5*u+k,-3.6,z+2.05+k),(0.1,0,z+0.62),40,4,(0.1,-0.7,z+0.7)
@shot('23',41.44,43.04,'gaten')
def f(t,u):
    y=-9.0+3.7*(t-41.44); w=walk(t,2.7,0.13,1.5); Pn('abu',(0.25,y,0.05*abs(math.sin(2*np.pi*2.7*t))),180,**w,lean=0.26,mouth='yelp'); Pn('haris',(1.0,0.85,0),-6,R=HIP(-1),L=HIP(1),**HP,mouth='flat',fx=dict(gx=-0.1,gy=0.2,browi=6,browy=-4),yaw=0); return (-0.35,y-3.9,1.35),(0.15,1.0,1.62),36,6,(0.2,y,1)
@shot('24',43.04,45.0,'gaten')
def f(t,u):
    s=math.sin(t*13); Pn('abu',(0,-1.6,0),2,R=CALL(-1),L=CALL(1),Rh='open',Lh='open',Rp=(1,0,0),Lp=(-1,0,0),Rd=(0.25,-0.3,1),Ld=(-0.25,-0.3,1),mouth=flap(t,('yelp','yelp','gasp','yelp','oh'),8),fx=dict(gx=0.05*s,gy=0,browi=-26,browy=-24,eh=152,ew=114),pitch=-0.10+0.05*s,sq=1+0.02*s,yaw=4*s,roll=0.04*math.sin(t*6)); return (0.06,-4.0+0.35*u,1.10),(0.0,-1.6,1.08),50,2.6,(0,-1.85,1.1)
@shot('25',45.0,46.16,'gaten')
def f(t,u): Pn('haris',(0.0,0.3,0),0,R=CHEST(-1),L=HIP(1),Lp=HP['Lp'],Ld=HP['Ld'],yaw=0,**laugh(t,0,1.2)); return (0.05,-2.6+0.2*u,1.05),(0,0.3,1.42),44,3,(0,0.1,1.4)
@shot('26',46.16,47.92,'gaten')
def f(t,u):
    Pn('haris',(0.52,-1.0,0),-34,R=HANG(-1),L=mix(HANG(1),AIM(1),sm(46.2,46.5,t)),lean=0.12,pitch=0.16+0.04*math.sin(t*9),mouth=flap(t,('grin','oh','grin','smile')),fx=dict(gx=-0.5,gy=0.4,browi=14,browy=-14,lid=0.3+bl(t,47.3)),yaw=-10,roll=0.08); Pn('abu',(-0.55,-1.45,0),40,R=HANG(-1),L=HANG(1),pitch=-0.12,mouth='wobble',fx=dict(gx=0.7,gy=-0.4,browi=-28,browy=-14,eh=142,lid=bl(t,46.7)),yaw=6); return (-0.12,-4.75+0.25*u,1.22),(0.0,-1.2,1.18),44,3.5,(0,-1.4,1.2)
@shot('27',47.92,50.02,'ruin')
def f(t,u):
    for i,m in enumerate(places.SM): m.node_tree.nodes['MV'].inputs['Location'].default_value=(i*3.1+0.05*t,-0.16*t,i*3.1)
    Pn('numan',(-0.42,-1.6,0),184,R=HANG(-1),L=HANG(1),pitch=0.10*sm(48.2,49.2,t)); Pn('abu',(0.42,-1.7,0),176,R=HANG(-1),L=HANG(1),pitch=-0.05); return (0.05,-6.6-0.7*u,1.45+0.35*u),(0,2,1.55),36,8,(0,0,1.2)
@shot('28',50.02,53.44,'cut')
def f(t,u): cut_state(J(),{},0.035*math.sin(t*2.2)*(t>51.2),0.02*math.sin(t*1.7)); q_=sm(50.0,52.4,t); return (0.25*math.sin(u*2),-6.1+2.9*q_,1.35-0.25*q_),(0,0,0.98-0.05*q_),44,5,(0,-0.1,0.9)
@shot('29',53.44,55.44,'block')
def f(t,u):
    jar_state(J(),{},0.5*sm(54.9,55.3,t),t); r=lambda d:(t-53.75-d)*4.0; DY.extend(rings((4.7,-1.7),[(r(d),float(np.clip(1.25-r(d)/8,0,1))) for d in(0,0.28,0.56,0.84)])); DY.append(sphere('src',0.16+0.05*math.sin(t*22),D.materials.get('wave') or emis('wave','#ff5200',1.3),(4.7,-1.62,-1.7),24)); x=float(key(t,(53.6,(4.2,)),(55.2,(-0.9,)))[0]); return (x,-8.2,0.35),(x,0,-0.55),42,8,(x,-1.2,0)
@shot('30',55.44,58.46,'cut')
def f(t,u):
    k=sm(56.45,57.25,t); q_=k*(1+0.10*math.exp(-3*max(0,t-57.25))*math.sin(18*(t-57.25))*(t>57.25)); cut_state(J(),{2:t-57.55},0.235*q_+0.01*math.sin(t*30)*(1-k)*(t>55.9),0,0.25*(55.6<t<56.6),t); a=sm(56.6,57.6,t); return (0.55*a+0.05,-3.5+0.35*a,1.10-0.05*a),(0.50*a,0,0.90-0.18*sm(57.6,58.0,t)),44,5,(0.2,-0.1,0.9)
@shot('31',58.46,61.86,'block')
def f(t,u):
    jar_state(J(),{0:t-59.0},0.4*(58.6<t<59.4),t); r=lambda d:(t-59.7-d)*3.4; DY.extend(rings((4.7,-1.7),[(r(d),float(np.clip(1.25-r(d)/8,0,1))) for d in(0,0.3,0.6,0.9,1.2)])); x=float(key(t,(59.2,(-1.1,)),(60.6,(3.9,)))[0]); d=float(key(t,(59.2,(-5.6,)),(60.6,(-8.4,)))[0]); q_=min(1,max(0,(t-60.0)/1.2)); m_=[o_ for o_ in D.objects if o_.name.startswith('mt')]
    for i,o_ in enumerate(m_): o_.rotation_euler=(0.02*q_*math.sin(t*47+i),0.03*q_*math.sin(t*53+i*2),0)
    if q_>0:
        for i in range(3): m=D.materials.get(f'dst{i}') or smoke_mat(f'dst{i}','#d9b184',0.9,i*2.3,2.0,0.9); m.node_tree.nodes['MV'].inputs['Location'].default_value=(i*2.3,-0.4*q_,i*2.3); DY.append(card(None,(1.2+1.6*q_),(0.6+1.3*q_),m,(3.5+i*1.1,-0.5-0.05*i,0.35+0.35*q_)))
    return (x,d,0.75),(x,0,0.0+0.15),42,8,(x,-0.7,0.3)
@shot('32',61.86,63.50,'cut')
def f(t,u):
    w=t*15; cut_state(J(),{i:t-62.15-0.05*((i*3)%5) for i in(2,3,4,5,6)},0.16*math.sin(w),0.10*math.cos(w*0.8),1.0,t); k=0.02*math.sin(t*70); return (k,-3.9+0.4*u,1.15+k),(0,0,0.92),44,5,(0,-0.1,0.9)
@shot('33',63.50,66.3,'block')
def f(t,u):
    q_=sm(63.7,65.0,t); g=sm(63.9,65.2,t); sh=0.02*sm(64.6,65.3,t); jar_state(J(),{i:9 for i in range(8)},0.6,t); s=(-2.9,-3.4)
    r=lambda d:(t-64.3-d)*2.4; DY.extend(rings(s,[(r(d),float(np.clip(1.1-r(d)/5,0,1))) for d in(0,0.35,0.7,1.05)])); DY.append(crack([(-2.9,-1.64,-3.5),(-2.65,-1.64,-2.9),(-3.1,-1.64,-2.4),(-2.75,-1.64,-1.8),(-3.05,-1.64,-1.2),(-2.8,-1.64,-0.7),(-2.95,-1.64,-0.15)],max(0.08,g),0.11)); t>64.75 and DY.append(crack([(-2.75,-1.64,-1.9),(-2.2,-1.64,-1.5),(-1.9,-1.64,-0.9)],max(0.05,sm(64.6,65.3,t)),0.06)); DY.append(sphere('src',0.26+0.05*math.sin(t*24),D.materials.get('crk') or emis('crk','#ff2400',1.6),(-2.9,-1.55,-3.5),24)); z=float(key(t,(63.5,(0.75,)),(65.0,(-1.35,)))[0]); x=-2.75+sh*math.sin(t*70); return (x,-7.2-1.2*q_,z+0.35),(x,0,z-0.05),42,8,(x,-1.6,0)
C['tajir2']={**C['tajir'],'skin':'#9a6640','R':(0.240,0.232,0.244),'h':1.36}; COL['tajir2']=('#7a4a86','#5b4432','#5a3726','#c2502c'); import story as _st; _st.TURB['tajir2']='#efe4cc'; _st.BEARD['tajir2']='#1a1210'
# ---------------- render
EX=dict(hall=-0.15,hallc=-0.15,halln=0.75,gated=-0.25,gates=-0.1,gaten=0.55,hills=-0.1,hillk=-0.1,hilln=0.50,ruin=0.0,cut=0.0,block=0.0)
def eevee(s):
    """the real-time engine of Blender: fast on the graphics card"""
    s.render.engine=[x.identifier for x in s.render.bl_rna.properties['engine'].enum_items if 'EEVEE' in x.identifier][0]; e=s.eevee
    def put(k,v):
        try: setattr(e,k,v)
        except Exception as x: print('no',k,x)
    put('taa_render_samples',arg('taa',48)); put('use_raytracing',True); put('shadow_pool_size','1024'); put('ray_tracing_method','SCREEN'); put('fast_gi_method','GLOBAL_ILLUMINATION'); put('fast_gi_distance',3.0); put('fast_gi_ray_count',3); put('fast_gi_step_count',12); put('use_shadows',True); put('shadow_ray_count',2); put('shadow_step_count',8); put('use_shadow_jitter_viewport',True); put('bokeh_max_size',120); put('clamp_surface_indirect',6)
    try: e.ray_tracing_options.resolution_scale='1'; e.ray_tracing_options.trace_max_roughness=0.6
    except Exception as x: print('rt',x)
    for o in D.objects:
        if o.type=='LIGHT':
            o.data.use_shadow=True
            try: o.data.use_shadow_jitter=True
            except Exception: pass
    for m in D.materials:
        try: m.surface_render_method='DITHERED'
        except Exception: pass
def clear():
    for r in DY:
        for o in [r]+list(r.children_recursive):
            me=o.data; ty=o.type; D.objects.remove(o)
            if ty=='MESH' and me and me.users==0: D.meshes.remove(me)
    DY.clear()
def run():
    names=arg('shots','all'); names=sorted(S_) if names=='all' else names.split(','); names.sort(key=lambda n:(list(EX).index(S_[n][2]),n)); W=arg('W',1080); spp=arg('spp',16); step=arg('step',2); out=arg('dir','out'); cur=None; T0=time.time()
    for n in names:
        a,b,st,fn=S_[n]
        if st!=cur or 'cup' in CUR or n=='14':
            t0=time.time(); reset(); CUR.clear(); DY.clear(); _MC.clear(); _st._FC.clear(); iraq._br.clear(); globals()['st_'+st](); cur=st; cam=camera((0,-5,1),(0,0,1),40,fstop=4,focus=(0,0,1)); s=setup(W,W*16//9,spp,bounces=3); s.cycles.denoising_prefilter='FAST'; s.render.use_persistent_data=True;
            if arg('eevee',0): eevee(s)
            s.view_settings.exposure=EX[st]; bpy.context.scene.world.cycles.sampling_method='NONE' if st not in('hall','hallc','halln') else 'AUTOMATIC'; print('SET',st,round(time.time()-t0,1),flush=True)
        f0,f1=round(a*FPS),round(b*FPS); F=arg('F','all'); fr=range(f0,f1,step) if F=='all' else [int(f0+(f1-f0)*float(x)) for x in F.split(',')]; os.makedirs(f'{out}/{n}',exist_ok=True)
        for i in fr:
            p=f'{out}/{n}/{i:04d}.jpg'
            if F=='all' and os.path.exists(p) and not arg('redo',0): continue
            t1=time.time(); clear(); t=i/FPS; c=fn(t,(t-a)/(b-a)); loc,tg,lens,fst,foc=c; cam.location=loc; d=Vector(tg)-Vector(loc); cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); cam.data.lens=lens; cam.data.dof.aperture_fstop=fst; cam.data.dof.focus_distance=max(0.1,(Vector(foc)-Vector(loc)).dot(d.normalized())); fm=s.render.image_settings; fm.file_format='JPEG'; fm.quality=96; s.render.filepath=os.path.abspath(p); t2=time.time(); bpy.ops.render.render(write_still=True); print(f'FR {n} {i} build {t2-t1:.1f} render {time.time()-t2:.1f}',flush=True)
    print('ALL',round(time.time()-T0),flush=True)
if __name__=='__main__': run()
