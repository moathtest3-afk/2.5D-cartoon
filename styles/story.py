"""The copper jar (original tale after Zhang Heng's seismoscope): jar, people, palace.   python story.py [out=film/st_court.exr W=1080]"""
import iraqi6 as q; from iraqi6 import *; import iraq, cast6 as c6
q.boat=lambda *a:None
from iraq import wall, arch, quad, bx, window_art, glow_mat
Tm=lambda x,y,z,a=0: Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')
# ---------------------------------------------------------------- the jar
def jar_mats():
    J={}; m=pbr('copper','#c4703c',0.30,metal=0.85,coat=0.3,coatr=0.2,bump=(26,0.25,0.004,5)); no,l=nodes(m); tc=no.new('ShaderNodeTexCoord'); ns=no.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=4; ns.inputs['Detail'].default_value=7; rp=no.new('ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].position=0.36; e[0].color=srgb('#6e8f78'); e[1].position=0.50; e[1].color=srgb('#c4703c'); e.new(0.72).color=srgb('#e0935a'); l.new(tc.outputs['Object'],ns.inputs['Vector']); l.new(ns.outputs['Fac'],rp.inputs[0]); l.new(rp.outputs[0],P(m).inputs['Base Color']); J['cu']=m
    o='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 200"><rect width="1600" height="200" fill="#1c6a72"/>'+''.join(f'<g transform="translate({i*100+50} 100)"><path d="M0-78L22-22L78 0L22 22L0 78L-22 22L-78 0L-22-22Z" transform="scale(.62)" fill="#e9b24a"/><circle r="13" fill="#7d2430"/><path d="M50-90L58-70L50-50L42-70Z M50 90L58 70L50 50L42 70Z" fill="#f1e6cf"/></g>' for i in range(16))+'</svg>'
    J['band']=svgtex('jband',o,0.35,1600); J['gold']=pbr('jgold','#e8b04a',0.22,metal=0.9,coat=0.5); J['ball']=pbr('jball','#f6cf6b',0.12,metal=0.95,coat=1); J['lf']=pbr('jlf','#f0b765',0.30,metal=0.55,coat=0.6,coatr=0.2); J['mane']=pbr('jmane','#a8452a',0.34,metal=0.6,coat=0.5,coatr=0.2); J['mane2']=pbr('jmane2','#7d2f22',0.36,metal=0.6,coat=0.5,coatr=0.2); J['mouth']=pbr('jmouth','#5a1420',0.5); J['tong']=pbr('jtong','#e0707a',0.4,coat=0.5); J['eyew']=shiny('jeyew','#fbf3e2'); J['eye']=shiny('jeye','#120c0a'); J['turt']=pbr('jturt','#3f8f7c',0.35,coat=0.7,coatr=0.2); J['shell']=pbr('jshell','#2a5f58',0.35,coat=0.7,coatr=0.2); J['dark']=pbr('jdark','#1a0f0a',0.9); return J
def lion(J,open_=0.0,ball=True):
    """head looks along -Y from the origin; open_=0 holds the ball, 1 = jaw dropped"""
    e=empty('lion'); K=[sphere('lh',0.105,J['lf'],(0,-0.02,0.005),40,(1.04,0.95,1.02)),sphere('ln',0.026,J['dark'],(0,-0.158,0.012),18,(1.35,0.7,0.8))]
    for s in(-1,1): K.append(sphere('mz',0.043,J['lf'],(s*0.030,-0.122,-0.016),26,(1.0,0.85,0.78)))
    for ring,(n,r0,r1,w,y,m) in enumerate(((11,0.085,0.198,0.046,0.030,'mane2'),(10,0.075,0.172,0.042,-0.006,'mane'))):
        for i in range(n):
            a=2*np.pi*(i+0.5*ring)/n+np.pi/2; c=lambda r,t,yy:(math.cos(a+t)*r,yy,math.sin(a+t)*r); P_=catmull([c(r0,0,y-0.03),c((r0+r1)/2,-0.05,y-0.035),c(r1,0.13,y+0.012)],8); u=np.linspace(0,1,len(P_)); K.append(tube('mn',P_,w*np.sqrt(np.clip(1-u**2.6,0.0004,1))*(0.80+0.35*np.sin(u*np.pi)),J[m],16,sx=0.62))
    for s in(-1,1): K+=[sphere('ea',0.036,J['lf'],(s*0.084,-0.045,0.092),20,(1,0.6,1)),sphere('ei',0.022,J['mane'],(s*0.084,-0.062,0.092),16,(1,0.5,1)),sphere('ew',0.0235,J['eyew'],(s*0.044,-0.100,0.044),18,(1,0.7,1.05)),sphere('ey',0.0165,J['eye'],(s*0.043,-0.113,0.043),16),tube('br',[(s*0.014,-0.120,0.066),(s*0.044,-0.117,0.082),(s*0.076,-0.092,0.078)],0.0105,J['mane'],10)]
    jp=empty('jp',(0,-0.050,-0.050)); jw=sphere('jw',0.050,J['lf'],(0,-0.036,-0.030),26,(1.05,1.05,0.42)); jw.parent=jp; jp.rotation_euler=(0.55+0.65*open_,0,0); K+=[jp,sphere('mo',0.044,J['dark'],(0,-0.092,-0.052),20,(1.05,0.9,0.75))]
    if ball: K.append(sphere('bl',0.046,J['ball'],(0,-0.148,-0.066),32))
    parent(K,e); return e
def turtle(J,open_=1.0):
    e=empty('turt'); K=[sphere('sh',0.115,J['shell'],(0,0.03,0.055),32,(1.0,1.15,0.66)),tube('rm',[(math.cos(a)*0.112,0.03+math.sin(a)*0.128,0.045) for a in np.linspace(0,2*np.pi,40)],0.017,J['gold'],10)]
    for x,y in((0,0.03),(0.052,-0.012),(-0.052,-0.012),(0.052,0.075),(-0.052,0.075)): K.append(sphere('sp',0.030,J['turt'],(x,y,0.128-7*(x*x+(y-0.03)**2)),18,(1,1,0.35)))
    h=empty('th',(0,-0.118,0.098),(-0.42,0,0)); up=empty('up',(0,0.03,0.0),(-0.50*open_,0,0)); lo=empty('lo',(0,0.03,0.0),(0.42*open_,0,0)); H=[up,lo,tube('nk',[(0,0.02,0.0),(0,0.075,-0.035)],0.042,J['turt'],18)]
    U=[sphere('hd',0.066,J['turt'],(0,-0.046,0.020),30,(1,1.15,0.62)),sphere('m1',0.057,J['mouth'],(0,-0.050,0.000),24,(0.98,1.12,0.40))]+[sphere('ty',0.015,J['eye'],(s*0.044,-0.052,0.054),16) for s in(-1,1)]
    L=[sphere('jw',0.062,J['turt'],(0,-0.046,-0.014),28,(0.98,1.12,0.38)),sphere('m2',0.054,J['mouth'],(0,-0.048,0.000),24,(0.96,1.10,0.32)),sphere('tg',0.032,J['tong'],(0,-0.055,0.012),18,(0.9,1.3,0.35))]
    parent(U,up); parent(L,lo)
    parent(H,h); K.append(h)
    for sx in(-1,1):
        for y in(-0.055,0.115): K.append(sphere('ft',0.032,J['turt'],(sx*0.092,y,0.022),16,(1,1.2,0.75)))
    parent(K,e); return e
PROF=[(0.02,0.0),(0.36,0.0),(0.38,0.04),(0.33,0.10),(0.42,0.22),(0.56,0.45),(0.615,0.70),(0.60,0.92),(0.50,1.12),(0.34,1.26),(0.255,1.34),(0.245,1.42),(0.30,1.48),(0.31,1.52),(0.27,1.53)]
rad=lambda z: float(np.interp(z,[p[1] for p in PROF],[p[0] for p in PROF]))
def jar8(at=(0,0,0),fallen=(),opened=(),rot=0.0,s=1.0,skip=(),turts=True):
    J=jar_mats(); e=empty('jar8'); p=catmull(PROF,8)[:, :2] if False else np.array(catmull([(r,0,z) for r,z in PROF],8))[:,[0,2]]; K=[lathe('body',p,J['cu'],96)]
    for z0,z1 in((0.60,0.80),): t=np.linspace(z0,z1,8); a=np.linspace(0,2*np.pi,121); K.append(surf('bnd',np.array([[(math.cos(x)*(rad(z)+0.012),math.sin(x)*(rad(z)+0.012),z) for z in t] for x in a]),J['band'],uvs=(1,1)))
    for z,r_ in((0.585,0.014),(0.815,0.014),(0.30,0.012),(1.20,0.014),(1.335,0.018),(1.50,0.020),(0.03,0.022)): a=np.linspace(0,2*np.pi,90); R=rad(z)+0.006; K.append(tube('ring',np.stack([np.cos(a)*R,np.sin(a)*R,np.full(90,z)],-1),r_,J['gold'],12))
    K.append(lathe('lid',[(0.285,1.52),(0.27,1.56),(0.20,1.64),(0.10,1.70),(0.05,1.72),(0.045,1.75),(0.075,1.79),(0.05,1.84),(0.012,1.90),(1e-4,1.96)],J['cu'],64)); K.append(sphere('lb',0.052,J['gold'],(0,0,1.79),24))
    H=dict(lions=[],jaws=[],balls=[],dirs=[],turts=[]); skip=set(skip)
    for i in range(8):
        a=2*np.pi*i/8+rot-np.pi/2; d=(math.cos(a),math.sin(a)); H['dirs'].append(d)
        if i in skip: H['jaws'].append(None); H['balls'].append(None); continue
        l=lion(J,1.0 if i in fallen or i in opened else 0.0,False); l.location=(d[0]*(rad(0.99)+0.045),d[1]*(rad(0.99)+0.045),0.99); l.rotation_euler=(0.10,0,a+np.pi/2); l.scale=(1.22,)*3; K.append(l); H['lions'].append(l); H['jaws'].append([o for o in l.children if o.name.startswith('jp')][0])
        if turts: t=turtle(J); t.location=(d[0]*0.90,d[1]*0.90,0); t.rotation_euler=(0,0,a+np.pi/2+np.pi); t.scale=(1.15,)*3; K.append(t); H['turts'].append(t)
        bl=sphere('bl',0.056,J['ball'],(0,0,0),32); H['balls'].append(bl); K.append(bl)
    parent(K,e); e.location=at; e.scale=(s,)*3; e['h']=1; HD[e.name]=H; H['root']=e; H['at']=at; H['s']=s; jar_state(H,{i:9 for i in fallen}); return H
HD={}
B0=(0.822,0.905); B1=(0.722,0.200)                       # ball: radius, height in the lion's mouth and in the turtle's
def jar_state(H,drop,shake=0.0,t=0.0):
    """drop {lion: seconds since it let go}; shake 0..1"""
    e=H['root']; e.location=(H['at'][0]+0.012*shake*math.sin(47*t),H['at'][1]+0.010*shake*math.sin(39*t+1),H['at'][2]); e.rotation_euler=(0.020*shake*math.sin(43*t),0.020*shake*math.sin(51*t+2),0)
    for i in range(8):
        if H['balls'][i] is None: continue
        u=drop.get(i,-1); d=H['dirs'][i]; H['jaws'][i].rotation_euler=(0.55+0.65*float(np.clip((u+0.10)/0.10,0,1)),0,0); r,z=B0
        if u>0:
            T_=0.44; k=min(1,u/T_); r=B0[0]+0.05*math.sin(math.pi*min(1,k*0.9))+(B1[0]-B0[0])*k; z=B0[1]-(B0[1]-B1[1])*k*k; v=u-T_
            if v>0: z=B1[1]+abs(math.sin(v*16))*0.05*math.exp(-v*9)
        H['balls'][i].location=(d[0]*r,d[1]*r,z)
# ---------------------------------------------------------------- people: rebuilt for every drawing from a pose
PZ={}
def pz(k,d): return PZ.get(k,d)
def stride(s):
    """foot offset (y, z) of the walk; step = phase in turns, amp = half stride"""
    ph=pz('step',None)
    if ph is None: return 0.0,0.0
    a=2*np.pi*ph+(np.pi if s>0 else 0); A=pz('amp',0.075); return -A*math.cos(a),A*0.75*max(0,math.sin(a))
def legs(M,cl,cuff,r,gap=0.070,shoe='sandal',out=0.2,**k):
    for s in(-1,1):
        y,z=stride(s); p=catmull([(s*gap*0.9,0,0.40),(s*gap*1.02,-0.012+y*0.45+(-0.03 if z else 0),0.25+z*0.7),(s*gap*1.08,0.006+y,0.10+z)],16); h=p[:,2]; n=max(2,int((h>cuff+z).sum())); t=np.linspace(0,1,n); tube('trs',p[:n],np.interp(t,np.linspace(0,1,len(r)),r),M[cl],28); tube('shin',p[max(0,n-4):],0.034,M['skin'],18); e=kid.sandal(M); kid.place(e,p[-1],(0,0.9*z*4,1),(s*out,-1,0))
def sirwal(M,m,w=1.0):
    for s in(-1,1):
        y,z=stride(s); p=catmull([(s*0.050,0,0.43),(s*0.108,y*0.3-(0.03 if z else 0),0.32+z*0.4),(s*0.110,y*0.65,0.20+z*0.8),(s*0.078,0.004+y,0.112+z)],14); t=np.linspace(0,1,len(p)); tube('shw',p,np.interp(t,[0,.3,.65,.9,1],[0.110,0.126*w,0.116*w,0.060,0.050])*(1+0.05*np.sin(t*26)),M[m],40)
    legs(M,m,0.12,(0.03,0.03),0.072)
c6.legs=legs; q.legs=legs; q.sirwal=sirwal
def beard(M,l=0.22,w=1.0,mat='beard',mous=1.0):
    K=[]; g=np.random.default_rng(2)
    for r_,(v0,k0) in enumerate(((-0.50,1.0),(-0.68,1.02),(-0.88,1.03))):
        for u in np.linspace(-1.25,1.25,15-3*r_): p=on(u,v0-0.10*math.cos(u*1.2)+0.10,k0); f=math.cos(u*0.9); K.append(tube('bd',catmull([p*0.98,p+V3(u*0.012,-0.030*f,-l*0.35*f-0.02),p+V3(-u*0.030*w,-0.022*f,-l*f-0.035+g.normal(0,0.012))],6),[0.026]*4+[0.030,0.031,0.030,0.028,0.024,0.019,0.013,0.008,0.003][:9],M[mat],12))
    for s in(-1,1): K.append(tube('ms',catmull([on(s*0.02,-0.335,1.05),on(s*0.22,-0.34,1.10),on(s*0.46*mous,-0.42+0.10*(mous-1),1.09),on(s*0.66*mous,-0.36+0.34*(mous-1),1.10)],6),[0.012]+[0.024]*3+[0.028,0.029,0.029,0.028,0.027,0.026,0.024,0.022,0.020,0.018,0.015,0.012,0.009,0.006,0.003],M[mat],12))
    return K
def turban(M,m,r_=0.060,k=1.20,n=4,gem=None):
    tk.clear(); fold(M,((0.50,0.06,0.4),(0.72,-0.10,1.2),(0.94,0.10,0.2),(1.16,-0.06,2.0))[:n],m,r_,k); K=list(tk)
    if gem: p=on(0,0.62,k+0.26); K+=[sphere('gm',0.032,M[gem],p,24,(1,0.6,1.25)),tube('gr',[p+V3(math.cos(a)*0.040,0.004,math.sin(a)*0.048) for a in np.linspace(0,2*np.pi,30)],0.009,M['trim'],8)]+[tube('fe',catmull([p+V3(x*0.3,0.01,0.03),p+V3(x*0.8,0.02,0.13),p+V3(x*1.9,0.03,0.22)],6),[0.014,0.020,0.024,0.026,0.026,0.024,0.021,0.018,0.014,0.010,0.007,0.004,0.002],M['trim'],10,sx=0.4) for x in(-0.05,0.0,0.05)]
    return K
def arms(M,cl,r=SL,w=1.0,short=None):
    wd=lambda P_:[(x*(1+(w-1)*(1 if i<3 else 0.7)),y,z) for i,(x,y,z) in enumerate(P_)]; out=[]
    for s,k in((-1,'R'),(1,'L')): P_=pz(k,HANG(s)); out.append(arm(M,wd(P_),cl,r,short,pz(k+'h','grip'),-s,palm=pz(k+'p',(0.1*-s,-1,0)),dir_=pz(k+'d',None)))
    return out
POINT=lambda s:[(s*0.112,0.004,0.640),(s*0.215,-0.045,0.560),(s*0.225,-0.150,0.610),(s*0.200,-0.215,0.710)]
CHEST=lambda s:[(s*0.112,0.004,0.640),(s*0.215,0.0,0.535),(s*0.165,-0.110,0.535),(s*0.085,-0.180,0.580)]
def bn(M):      # Nu'man the coppersmith
    torso(M,'robe3',0.130,[0.062,0.140,0.156,0.162,0.176,0.198,0.222],0.075); legs(M,'white',0.10,(0.05,0.05),0.066,'sandal'); arms(M,'robe3')
    x=np.linspace(-1,1,16); z=np.linspace(0.200,0.600,22); D_=lambda h:np.interp(h,[0.2,0.33,0.45,0.6],[0.212,0.186,0.166,0.152]); wd=lambda h:0.115-0.045*S(0.48,0.58,h); solid(surf('apr',np.array([[(math.sin(a*wd(h)/D_(h))*D_(h)*1.05,-math.cos(a*wd(h)/D_(h))*D_(h)*0.94,h) for h in z] for a in x]),M['apron']),0.010,1)
    a=np.linspace(0,2*np.pi,70); tube('blt',np.stack([np.sin(a)*0.178,-np.cos(a)*0.178*0.86,np.full(70,0.42)],-1),0.014,M['leather'],12)
    for s in(-1,1): tube('stp',catmull([(s*0.066,-0.142,0.592),(s*0.080,-0.105,0.690),(s*0.060,0.03,0.735)],10),0.011,M['leather'],10,sx=0.5)
def bw(M):      # the governor
    torso(M,'robe3',0.110,[0.080,0.190,0.236,0.262,0.262,0.258,0.262],0.04,sq=0.92); legs(M,'white',0.09,(0.05,0.05),0.080,'sandal'); arms(M,'cloak',(0.070,0.078,0.088,0.104),1.45)
    zz=np.linspace(0.12,0.705,26); W=np.interp(zz,[0.12,0.30,0.42,0.52,0.62,0.68,0.705],[0.318,0.298,0.288,0.270,0.228,0.165,0.118]); R=[]
    for z,w in zip(zz,W): op=0.42; a=np.concatenate([np.linspace(op,np.pi,36),np.linspace(-np.pi+0.02,-op,36)]); f=1+0.03*np.sin(a*8)*S(0.45,0.12,z); R.append(np.stack([np.sin(a)*w*f,-np.cos(a)*w*0.93*f,np.full(72,z)],-1))
    R=np.array(R); solid(surf('clk',R,M['cloak']),0.013,1)
    for e in(0,-1): tube('trm',R[:,e]+V3(0,-0.008,0),0.014,M['trim'],10)
    tube('trm',R[0],0.013,M['trim'],10); a=np.linspace(0,2*np.pi,80)
    for i,z in enumerate((0.335,0.375)): tube('sash',np.stack([np.sin(a)*0.262,-np.cos(a)*0.262*0.95,z+0.006*np.sin(a*2+i)],-1),0.026,M['acc'],16,uvs=(12,2))
    lathe('bk',[(1e-4,0),(0.050,0),(0.052,0.012),(0.030,0.022),(1e-4,0.026)],M['trim'],28,loc=(0,-0.272,0.355)).rotation_euler=(math.pi/2,0,0)
def bg(M):      # the gate guard
    torso(M,'robe3',0.290,[0.070,0.160,0.176,0.176,0.196],0.05); sirwal(M,'trs',0.95); torso(M,'leather',0.440,[0.080,0.168,0.184,0.182],0.0,z0=0.700); a=np.linspace(0,2*np.pi,70); tube('blt',np.stack([np.sin(a)*0.186,-np.cos(a)*0.186*0.86,np.full(70,0.425)],-1),0.026,M['acc'],14,sx=0.6); arms(M,'robe3',(0.060,0.064,0.068,0.074),1.15)
    for z in(0.50,0.56,0.62):
        for x in(-0.10,-0.05,0,0.05,0.10): sphere('rv',0.009,M['brass'],(x,-math.sqrt(max(0,0.184**2-x*x))*0.86-0.004,z),10)
def hn(M): return turban(M,'turb',0.052,1.17,3)+beard(M,0.24)+[lock(M,(s*u,0.3),(s*u,-0.35),0.034,1.02,1.07,0.03,mat='beard') for s in(-1,1) for u in(1.15,1.4,1.8,2.2,2.7)]
def hw(M): return turban(M,'turb',0.072,1.24,4,'gem')+beard(M,0.07,mat='beard',mous=1.35)
def hg(M):
    K=[lathe('helm',[(kid.RX*1.15,0),(kid.RX*1.16,0.03),(kid.RX*1.06,0.10),(kid.RX*0.72,0.19),(kid.RX*0.30,0.25),(0.022,0.29),(0.016,0.36),(1e-4,0.39)],M['steel2'],60),tube('hr',[(math.cos(a)*kid.RX*1.15,math.sin(a)*kid.RX*1.15,0.012) for a in np.linspace(0,2*np.pi,60)],0.018,M['brass'],12)]; e=empty('hl'); parent(K,e); e.location=(0,0.008,0.085); e.rotation_euler=(-0.10,0.05,0)
    return [e]+beard(M,0.0,mat='beard',mous=1.5)[-2:]+[lock(M,(s*u,0.3),(s*u,-0.40),0.036,1.02,1.08,0.03) for s in(-1,1) for u in(1.3,1.7,2.2,2.7)]
C.update(
 numan={**B_,'H':hn,'B':bn,'R':(0.226,0.222,0.246),'skin':'#bd8157','hair':'#cfc8bd','brow':(24,0.80,'#d8d2c6',4),'nose':(1.25,1.5,1.15),'mouth':'flat','h':1.40,'sc':0.78},
 wali={**B_,'H':hw,'B':bw,'R':(0.272,0.246,0.236),'jaw':0.18,'skin':'#d19a70','hair':'#17100e','brow':(24,0.76,'#17100e',2),'nose':(1.3,1.1,1.05),'mouth':'grin','h':1.36,'sc':0.80},
 haris={**B_,'H':hg,'B':bg,'R':(0.250,0.236,0.244),'jaw':0.10,'sq':0.92,'skin':'#b0744a','hair':'#1b1310','brow':(28,0.85,'#1b1310',2),'nose':(1.5,1.2,1.1),'mouth':'grin','h':1.34,'sc':0.80})
COL.update(numan=('#b58a4a','#5b4432','#5a3726','#7d2430'),wali=('#e9dfc6','#5b4432','#5a3726','#c9962e'),haris=('#7d3b2c','#39455c','#5a3726','#d9a032'))
def ba(M):      # Abu al-Araqchin, the apprentice
    torso(M,'shirt',0.42,[0.062,0.138,0.148,0.146,0.140],0.02); sirwal(M,'trs'); q.sash(M,'acc'); q.vest(M,'vest',wide=0.26); q.neck(M); arms(M,'shirt')
def bt(M):      # a merchant of the court
    torso(M,'robe3',0.130,[0.075,0.165,0.190,0.200,0.205,0.215,0.232],0.05); legs(M,'white',0.10,(0.05,0.05),0.070,'sandal'); arms(M,'robe3',(0.064,0.066,0.068,0.080),1.12); q.sash(M,'acc',1.33)
def bh(M):      # a sheikh of the court
    torso(M,'robe3',0.130,[0.062,0.145,0.162,0.170,0.180,0.200,0.222],0.07); legs(M,'white',0.10,(0.05,0.05),0.066,'sandal'); arms(M,'robe3')
def ht(M): return turban(M,'turb',0.060,1.20,4)+beard(M,0.12)
def hh(M): return q.h4(M)+beard(M,0.05,mous=1.2)
C.update(abu={**C['q5'],'B':ba,'h':1.12},tajir={**C['wali'],'H':ht,'B':bt,'R':(0.262,0.240,0.226),'skin':'#c08a5e','brow':(24,0.8,'#3a261a',3),'h':1.30},shaikh={**C['numan'],'H':hh,'B':bh,'R':(0.230,0.226,0.250),'skin':'#a56f48','hair':'#1a1210','brow':(22,0.8,'#1a1210',3),'h':1.42})
COL.update(abu=COL['q5'],tajir=('#2f6b62','#5b4432','#5a3726','#e0b64e'),shaikh=('#efe7d6','#5b4432','#5a3726','#7d2430'))
_m6=c6.mats; _MC={}; _FC={}
def mats7(who):
    c=C[who]; bk=(dict(c['fx']),c['mouth'],c['yaw']); c['fx'].update(pz('fx',{})); c['mouth']=pz('mouth',c['mouth']); c['yaw']=pz('yaw',c['yaw']); fx=c['fx']; key=(who,)+tuple(round(float(x),2) for x in(fx.get('gx',.05),fx.get('gy',0),fx['browi'],fx['browy'],fx.get('lid',0),fx.get('eh',128),fx.get('ew',104)))+(c['mouth'],)
    if who not in _MC:
        M,_=_m6(who)
        M.update(beard=pbr('beard',BEARD.get(who,'#1a1210'),0.45,coat=0.4,coatr=0.3),apron=pbr('apr7','#6b4226',0.6,bump=(120,0.3,0.004,4)),cloak=cloth('clk7',CLOAK.get(who,'#5a1f4a'),sheen=0.7),gem=pbr('gem','#d5243a',0.05,coat=1,emit='#d5243a',estr=0.25),steel2=pbr('st7','#8f9aa6',0.35,metal=0.7,coat=0.3))
        if who in TURB: M['turb']=cloth('tu_'+who,TURB[who])
        for k in('skin','face'):                                   # no light scattering under the skin
            i=P(M[k]).inputs['Subsurface Weight']
            for l in list(i.links): M[k].node_tree.links.remove(l)
            i.default_value=0
        _MC[who]=(M,face.face_svg,face.eye,face.brow,faces.SK)
    M,face.face_svg,face.eye,face.brow,faces.SK=_MC[who]
    if key not in _FC:
        fp=f'{HERE}/film/f_{who}_{len(_FC)}.png'; face.png(dict(gx=fx.get('gx',0.05),gy=fx.get('gy',0),mouth=c['mouth'],brows=(fx['browi'],-fx['browi']),browy=fx['browy'],lid=fx.get('lid',0),eh=fx.get('eh',128),ew=fx.get('ew',104)),fp,1200); _FC[key]=D.images.load(fp)
    M['faceimg'].image=_FC[key]; c2=dict(c); c['fx'],c['mouth'],c['yaw']=bk; return M,c2
BEARD={'numan':'#ddd7cb','tajir':'#3a261a'}; TURB={'numan':'#2f5f73','wali':'#f4eee0','tajir':'#c2702c'}; CLOAK={}
c6.mats=mats7
def person(who,at=(0,0,0),face_to=0.0,**p):
    """one character in one pose; face_to = turn in degrees (0 = to the camera)"""
    PZ.clear(); PZ.update(p); r=c6.build(who); r.location=at; s=C[who]['h']; k=p.get('sq',1.0); r.scale=(s*(2-k),s*(2-k),s*k); r.rotation_euler=(p.get('lean',0),p.get('sway',0),math.radians(face_to))
    h=[o for o in r.children if o.name.startswith('hd')]; 
    if h: h[0].rotation_euler=(p.get('pitch',0),p.get('roll',0),h[0].rotation_euler[2])
    return r
# ---------------------------------------------------------------- the governor's hall
def hall(M):
    T=Tm(-3.2,3.6,0); H=[arch(1.25,0.0,1.25,3.0,pointed=0.25),arch(3.2,0.0,1.75,4.1,pointed=0.25),arch(5.15,0.0,1.25,3.0,pointed=0.25)]
    wall(M,T,6.4,6.4,H,deco=[(4.45,4.55,0.05,True),(4.75,4.83,0.05,False)],seed=3)
    tile='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" fill="#1d6b73"/><path d="M100 8L128 72L192 100L128 128L100 192L72 128L8 100L72 72Z" fill="#e8c06a"/><path d="M100 46L116 84L154 100L116 116L100 154L84 116L46 100L84 84Z" fill="#123f52"/><circle cx="100" cy="100" r="15" fill="#f1e6cf"/><path d="M0 0H46L0 46Z M200 0H154L200 46Z M0 200H46L0 154Z M200 200H154L200 154Z" fill="#b5532f"/></svg>'
    tl=svgtex('ktile',tile,0.25,512); no,l=nodes(tl); mp=[n for n in no if n.type=='UVMAP'][0]
    back=mesh('nich',[(-1.0,4.5,0),(1.0,4.5,0),(1.0,4.5,4.4),(-1.0,4.5,4.4)],[(0,1,2,3)],tl,uv=np.array([(0,0),(4,0),(4,8.8),(0,8.8)],float),smooth=False)
    for x in(-1.95,1.95): mesh('nich2',[(x-0.8,4.5,0),(x+0.8,4.5,0),(x+0.8,4.5,3.4),(x-0.8,4.5,3.4)],[(0,1,2,3)],tl,uv=np.array([(0,0),(3,0),(3,6.4),(0,6.4)],float),smooth=False)
    fl=svgtex('kfloor','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" fill="#cbb48c"/><rect x="100" width="100" height="100" fill="#8c5a3c"/><rect y="100" width="100" height="100" fill="#8c5a3c"/><path d="M100 70L130 100L100 130L70 100Z" fill="#1d4a4e"/></svg>',0.18,512); mesh('flr',[(-5,-6,0),(5,-6,0),(5,5,0),(-5,5,0)],[(0,1,2,3)],fl,uv=np.array([(0,0),(12,0),(12,13.2),(0,13.2)],float),smooth=False)
    rug=svgtex('rug','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 520"><rect width="300" height="520" fill="#7d1f28"/><rect x="14" y="14" width="272" height="492" fill="none" stroke="#e3b654" stroke-width="9"/><rect x="34" y="34" width="232" height="452" fill="#9e2a2c" stroke="#1d3f52" stroke-width="12"/>'+''.join(f'<path d="M150 {y-62}L212 {y}L150 {y+62}L88 {y}Z" fill="#1d3f52"/><path d="M150 {y-36}L186 {y}L150 {y+36}L114 {y}Z" fill="#e3b654"/><circle cx="150" cy="{y}" r="12" fill="#9e2a2c"/>' for y in(120,260,400))+'</svg>',0.95,1024)
    o=box('rug',(2.5,4.2,0.03),rug,0.0,loc=(0,-0.1,0.015)); z=mesh('rugt',[(-1.25,-2.2,0.032),(1.25,-2.2,0.032),(1.25,2.0,0.032),(-1.25,2.0,0.032)],[(0,1,2,3)],rug,uv=np.array([(0,0),(1,0),(1,1),(0,1)],float),smooth=False)
    st=pbr('step','#d8c39c',0.5,bump=(20,0.4,0.006,6))
    for i in range(3): box('stp',(2.7-0.35*i,1.7-0.35*i,0.18),st,0.02,loc=(0,3.2+0.17*i,0.09+0.18*i))
    # the seat
    w=M['darkwood']; g=pbr('tgold','#e2ac48',0.25,metal=0.9,coat=0.4); cu=cloth('cush','#8a1f2c'); box('seat',(1.25,0.70,0.30),w,0.03,loc=(0,3.55,0.70)); box('cus',(1.15,0.62,0.14),cu,0.05,loc=(0,3.52,0.92)); bk=flat3([(-0.62,0.8),(-0.62,1.9),(-0.45,2.2),(0,2.55),(0.45,2.2),(0.62,1.9),(0.62,0.8)],w,3.90,0.09); 
    tube('tg',[(x,3.85,z) for x,z in((-0.62,0.8),(-0.62,1.9),(-0.45,2.2),(0,2.55),(0.45,2.2),(0.62,1.9),(0.62,0.8))],0.035,g,12); sphere('tb',0.09,g,(0,3.85,2.62),24)
    for s in(-1,1): tube('arm',[(s*0.62,3.25,1.02),(s*0.62,3.85,1.02)],0.05,g,14); bo=sphere('bol',0.13,cu,(s*0.45,3.45,1.05),24,(1,1.5,0.9))
    # columns and hanging lamps
    for s in(-1,1):
        lathe('col',[(0.24,0),(0.24,0.12),(0.17,0.20),(0.15,0.35),(0.145,3.4),(0.17,3.5),(0.26,3.72),(0.26,3.85)],M['wood'],40,loc=(s*2.15,1.6,0)); lathe('cb',[(0.26,0),(0.26,0.13),(0.18,0.22)],g,40,loc=(s*2.15,1.6,0)); box('beam',(0.4,6,0.35),M['wood2'],0.03,loc=(s*2.15,1.2,4.02))
        lm=lathe('lamp',np.array(catmull([(0.02,0,0.36),(0.05,0,0.33),(0.045,0,0.28),(0.13,0,0.20),(0.15,0,0.10),(0.10,0,0.0),(0.02,0,-0.05)],8))[:,[0,2]],emis('lampg','#ffb35a',5.0),32,loc=(s*1.25,1.3,3.0)); tube('ch',[(s*1.25,1.3,3.34),(s*1.25,1.3,5.5)],0.010,M['iron'],8); light('POINT',(s*1.25,1.15,2.9),55,'#ffae5c',0.12)
def flat3(P2,mat,y,th):
    from shapely.geometry import Polygon as _P
    n=len(P2); V=[(x,y,z) for x,z in P2]+[(x,y+th,z) for x,z in P2]; return mesh('fl3',V,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],mat,smooth=False)
def hall_light():
    world('warm_restaurant_night',0.30,tint='#ffcf9a',cam=None); light('AREA',(-2.6,-3.2,4.2),330,'#ffd9a8',1.6,(0,0.6,1.0)); light('AREA',(3.0,-1.5,3.0),110,'#ffb26a',1.2,(0,0.5,1.0)); light('AREA',(0,2.0,5.4),190,'#ffe3b5',1.4,(0,2.8,1.0)); light('AREA',(0,4.2,3.6),60,'#7fc4e8',0.9,(0,2.0,1.0)); light('AREA',(-1.2,2.6,2.6),70,'#ffdcae',0.6,(0,0,1.2))
if __name__=='__main__':
    reset(); M=iraq.mats(); hall(M); hall_light(); t0=time.time()
    v=arg('v','hall')
    if v!='line': jar8((0.92,0.10,0.032),rot=0.0)
    if v in('hall','jar'):
        person('numan',(-0.98,-0.35,0.03),20,R=HANG(-1),L=POINT(1),Lh='grip',mouth='oh',fx=dict(gx=0.6,gy=-0.2,browi=-6,browy=-4),yaw=20)
        person('wali',(-0.05,2.9,0.56),-6,R=HIP(-1),L=HIP(1),Rp=(0.3,0.2,-1),Lp=(-0.3,0.2,-1),Rd=(0.7,-0.2,-0.5),Ld=(-0.7,-0.2,-0.5),fx=dict(gx=0.2,gy=0.3,browi=8,browy=-8))
    if v=='line':
        for w,x,y,t,p in(('numan',-0.98,-0.1,12,dict(L=POINT(1),mouth='oh')),('wali',-0.28,0.60,4,dict(R=HIP(-1),L=HIP(1),Rp=(0.3,0.2,-1),Lp=(-0.3,0.2,-1),Rd=(0.7,-0.2,-0.5),Ld=(-0.7,-0.2,-0.5))),('haris',0.96,0.0,-12,{}),('q5',0.33,-0.85,-6,{})): person(w,(x,y,0.03),t,**p)
    V={'hall':((-0.62,-5.7,1.60),(0.10,0,1.52),40,-0.2,3.2),'jar':((0.55,-3.2,1.12),(0.86,0,0.90),46,-0.6,3.5),'line':((0,-5.5,1.35),(0,0,0.98),44,-0.3,5.0)}[v]
    print('built',round(time.time()-t0,1)); W=arg('W',540); camera(V[0],V[1],V[2],fstop=V[4],focus=(V[1][0],V[3],1)); s=setup(W,W*16//9,arg('spp',16),bounces=3); s.cycles.denoising_prefilter='FAST'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=arg('ex',-0.15); render(arg('out',f'film/st_{v}.png'))
