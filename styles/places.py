"""Places of the jar story: city gate, hill, ruins, the cut-open jar, the block of earth"""
from story import *; from story import _MC
def sky(top,hor,low,light,strength=1.0,hdr=None,stars=0,hz=0.0):
    """gradient sky; light = colour that falls on the scene"""
    w=D.worlds.new("w"); bpy.context.scene.world=w; w.use_nodes=True; n,l=w.node_tree.nodes,w.node_tree.links; n.clear(); out=n.new('ShaderNodeOutputWorld'); g=n.new('ShaderNodeNewGeometry'); sp=n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Incoming'],sp.inputs[0]); mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0.12+hz; mr.inputs[2].default_value=-0.62+hz; l.new(sp.outputs[2],mr.inputs[0]); rp=n.new('ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].position=0.0; e[0].color=srgb(low); e[1].position=1.0; e[1].color=srgb(top); e.new(0.24).color=srgb(hor); l.new(mr.outputs[0],rp.inputs[0]); c=rp.outputs[0]
    if stars:
        v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=70; l.new(g.outputs['Incoming'],v.inputs['Vector']); m=n.new('ShaderNodeMapRange'); m.inputs[1].default_value=0.055; m.inputs[2].default_value=0.02; m.inputs[4].default_value=stars; l.new(v.outputs['Distance'],m.inputs[0]); a=n.new('ShaderNodeMix'); a.data_type='RGBA'; a.blend_type='ADD'; a.inputs['Factor'].default_value=1; l.new(c,a.inputs[6]); l.new(m.outputs[0],a.inputs[7]); c=a.outputs[2]
    b1=n.new('ShaderNodeBackground'); l.new(c,b1.inputs[0]); b2=n.new('ShaderNodeBackground'); b2.inputs[0].default_value=srgb(light); b2.inputs[1].default_value=strength; lp=n.new('ShaderNodeLightPath'); mx=n.new('ShaderNodeMixShader'); l.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); l.new(b2.outputs[0],mx.inputs[1]); l.new(b1.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],out.inputs[0])
LIGHTS={
 'day':lambda:(sky('#3f8fc4','#bfe0e6','#e8d6ae','#bcd8ee',0.75),light('SUN',(0,0,9),4.2,'#fff0cf',0.03,rot=(0.75,0.12,-0.65))),
 'sunset':lambda:(sky('#5b5fa8','#f6a65e','#ffd896','#c7a3b8',0.70),light('SUN',(0,0,9),3.6,'#ffb878',0.03,rot=(1.22,0.0,0.95)),light('SUN',(0,0,9),0.8,'#ffb98a',0.3,rot=(0.7,0,-0.6))),
 'night':lambda:(sky('#0a1636','#28509a','#3b6bb0','#34589c',0.42,stars=1.1),light('SUN',(0,0,9),1.7,'#8fb6ff',0.04,rot=(0.80,0.1,-0.7))),
 'dawn':lambda:(sky('#6d86a8','#e6c3a4','#cfa88c','#b9b3bd',0.70,hz=-0.05),light('SUN',(0,0,9),2.4,'#ffd2a0',0.05,rot=(1.15,0,-0.8)))}
def mats2():
    M=iraq.mats(); M['sand']=pbr('sand','#d3a76a',0.92,bump=(7,0.6,0.05,8)); M['teal']=pbr('teal','#1f8f8f',0.22,coat=0.7,coatr=0.15,bump=(30,0.15,0.01,3)); M['gold']=pbr('gld','#e8b04a',0.25,metal=0.85,coat=0.4); M['adobe']=pbr('adobe','#d8b27c',0.85,bump=(16,0.4,0.012,7)); M['adobe2']=pbr('adobe2','#c4935f',0.85,bump=(16,0.4,0.012,7)); M['leaf']=pbr('leaf','#3f7a45',0.5,coat=0.3); M['trunk']=pbr('trunk','#7a5534',0.8,bump=(30,0.8,0.02,4)); M['rock']=pbr('rock','#9a6a4c',0.85,bump=(5,0.6,0.05,7)); M['hole']=pbr('hole','#2a1a14',0.9); return M
def ground(M,r=60,h=lambda x,y:0*x,n=2,ext=9):
    if n==2: return mesh('gnd',[(-r,-r,0),(r,-r,0),(r,r,0),(-r,r,0)],[(0,1,2,3)],M['sand'],smooth=False)
    u=np.linspace(-1,1,n); u=np.sign(u)*np.abs(u)**2.2*r; X,Y=np.meshgrid(u,u,indexing='ij'); return mesh('gnd',np.stack([X,Y,h(X,Y)],-1).reshape(-1,3),grid_faces(n,n),M['sand'])
def tower(M,x,y,R,H,seed=0,cren=True):
    r=np.random.default_rng(seed); pr=iraq.brick_proto(M,0.29,0.088); n=int(2*np.pi*R/0.29); m0=lathe('tw',[(R-0.05,0),(R-0.05,H)],M['mortar'],48,loc=(x,y,0))
    for j in range(int(H/0.088)):
        z=(j+0.5)*0.088; k=0.06 if H-0.75<z<H-0.6 or z>H-0.12 or z<0.3 else 0
        for i in range(n):
            a=2*np.pi*(i+0.5*(j%2))/n
            if math.sin(a)>0.35: continue
            inst(pr[r.integers(6)],Matrix.Translation((x+math.cos(a)*(R+k),y+math.sin(a)*(R+k),z))@Matrix.Rotation(a+np.pi/2+r.normal(0,0.012),4,'Z'),None,'b')
    if cren:
        for i in range(10): a=2*np.pi*i/10; o=box('cr',(R*0.36,0.20,0.34),M['adobe2'],0.03,loc=(x+math.cos(a)*R,y+math.sin(a)*R,H+0.15)); o.rotation_euler=(0,0,a+np.pi/2)
        lathe('tt',[(1e-3,H-0.05),(R,H-0.05)],M['adobe2'],40,loc=(x,y,0))
def dome(M,x,y,z,r,m='teal'): return [lathe('dm',np.array(catmull([(r*0.94,0,0),(r*1.04,0,r*0.35),(r*0.86,0,r*0.85),(r*0.42,0,r*1.22),(0.02,0,r*1.45)],10))[:,[0,2]],M[m],56,loc=(x,y,z)),lathe('fn',[(0.03*r,0),(0.10*r,0.10*r),(0.03*r,0.2*r),(0.06*r,0.28*r),(1e-3,0.5*r)],M['gold'],24,loc=(x,y,z+r*1.42)),tube('dr',[(x+math.cos(a)*r*0.97,y+math.sin(a)*r*0.97,z) for a in np.linspace(0,2*np.pi,48)],r*0.07,M['gold'],10)]
def hole(M,x,y,z,w,h,m='hole'): q=np.array(arch(x,z,w,h,pointed=0.2)); return mesh('ho',[(a,y,b) for a,b in q],[tuple(range(len(q)))],M[m] if isinstance(m,str) else m,smooth=False)
def palace(M,x,y,s=1.0,lit=0):
    """palace seen from outside; front faces -Y"""
    b=set(D.objects); g=emis('winl','#ffb35a',lit) if lit else M['hole']
    box('pb',(4.4,3.0,2.4),M['adobe'],0.06,loc=(0,0,1.2)); box('pc',(2.2,2.2,1.2),M['adobe'],0.06,loc=(0,0,2.9)); dome(M,0,0,3.5,1.05)
    for sx in(-1,1):
        lathe('mn',[(0.40,0),(0.34,3.6),(0.44,3.7),(0.44,3.95),(0.32,4.0)],M['adobe2'],32,loc=(sx*2.35,-1.3,0)); dome(M,sx*2.35,-1.3,4.0,0.33); dome(M,sx*1.5,-0.4,2.4,0.42)
    hole(M,0,-1.53,0,0.95,1.75,M['wood'])
    for i in(-3,-2,2,3): hole(M,i*0.52,-1.53,0.7,0.30,0.95,g); 
    for i in range(-3,4): hole(M,i*0.55,-1.53,1.80,0.20,0.38,g)
    for i in(-1,0,1): hole(M,i*0.6,-1.13,2.65,0.30,0.6,g)
    for i in range(12): box('cr',(0.2,0.12,0.18),M['adobe2'],0.02,loc=(-2.1+i*0.382,-1.45,2.48))
    e=empty('pal'); parent([o for o in set(D.objects)-b if o is not e],e); e.location=(x,y,0); e.scale=(s,)*3; return e
def city(M,x0,x1,y0,y1,n,seed=0,s=1.0,lit=0,z=0,avoid=None):
    r=np.random.default_rng(seed); g=emis('cwl','#ffb35a',lit) if lit else M['hole']; e=empty('city'); K=[]
    for i in range(n):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1)
        if avoid and avoid(x,y): continue
        w,d,h=r.uniform(0.9,1.8)*s,r.uniform(0.9,1.5)*s,r.uniform(0.8,2.3)*s; zz=z if not callable(z) else z(x,y); K.append(box('hs',(w,d,h),M[('adobe','adobe2')[r.integers(2)]],0.04*s,loc=(x,y,zz+h/2)))
        for k in range(r.integers(1,4)): q=hole(M,x-w*0.3+k*w*0.3,y-d/2-0.012*s,zz+h*0.45,0.16*s,0.32*s,g if r.random()<0.7 else M['hole']); K.append(q)
        if r.random()<0.30: K+=dome(M,x,y,zz+h,w*0.34)
    parent(K,e); return e
def palm(M,x,y,h=3.2,seed=0,z=0,s=1.0):
    r=np.random.default_rng(seed); b=set(D.objects); t=np.linspace(0,1,24); q=np.stack([0.35*t**2*r.choice([-1,1]),0*t,h*t],-1); tube('pt',q,(0.15-0.05*t)*(1+0.10*np.sin(t*70)),M['trunk'],16)
    for i in range(13):
        a=2*np.pi*i/13+r.normal(0,0.1); L=r.uniform(1.1,1.5); u=np.linspace(0,1,14); up=r.uniform(0.35,0.75); ax=np.stack([np.cos(a)*L*u,np.sin(a)*L*u,up*u*1.2-1.25*u**2],-1)+q[-1]; sd=np.array([-math.sin(a),math.cos(a),0]); w=0.17*np.sin(np.pi*np.clip(u*0.95+0.05,0,1))**0.7; Q=np.array([[ax[k]+sd*w[k]*v-np.array([0,0,0.10*abs(v)]) for v in(-1,-0.5,0,0.5,1)] for k in range(14)]); solid(surf('lf',Q,M['leaf']),0.012)
    for i in range(4): sphere('dt',0.10,M['gold'],tuple(q[-1]+np.array([0.16*math.cos(i*1.6),0.16*math.sin(i*1.6),-0.22])),14,(1,1,1.6))
    e=empty('palm'); parent([o for o in set(D.objects)-b if o is not e],e); e.location=(x,y,z); e.scale=(s,)*3
def moon(x,y,z,r): sphere('moon',r,emis('moon','#fff2cf',3.0),(x,y,z),48); sphere('halo',r*0.01,emis('mh','#fff2cf',1),(x,y,z),8)
def gate(M,when='day'):
    LIGHTS[when](); ground(M); lit=0 if when in('day','dawn') else 6.0; T=Tm(-7.25,2.0,0); wall(M,T,14.5,4.3,[arch(7.25,0,2.2,3.35,pointed=0.25)],deco=[(3.6,3.7,0.05,True),(3.85,3.95,0.05,False)],seed=5)
    for i in range(20):
        x=-7.0+i*0.74
        box('cr',(0.42,0.26,0.40),M['adobe2'],0.03,loc=(x,2.05,4.48))
    tower(M,-2.35,1.75,0.85,5.2,1); tower(M,2.35,1.75,0.85,5.2,2); box('back',(14,0.1,4.2),M['mortar'],0,loc=(0,2.25,2.1)).hide_render=True
    for s in(-1,1): o=box('dl',(1.08,0.10,3.0),M['door'],0.02,loc=(s*1.36,2.75,1.5)); o.rotation_euler=(0,0,s*-1.15)
    palace(M,0,13,1.5,lit*0.6); city(M,-13,13,7,20,46,4,1.15,lit*0.6,avoid=lambda x,y:abs(x)<4.6)
    palm(M,-4.4,-0.6,3.6,1); palm(M,4.7,0.1,4.2,2); palm(M,5.9,-1.8,3.0,3)
    if when=='night':
        for s in(-1,1): sphere('lp',0.13,emis('lampg','#ffb35a',14),(s*1.38,1.20,2.55),20); light('POINT',(s*1.38,0.9,2.5),140,'#ff9d45',0.15)
        light('AREA',(-2,-4,3.2),60,'#9fc0ff',2.0,(0,0,1)); moon(-7,30,17,1.7)
hz=lambda x,y:2.4*np.exp(-((np.asarray(x)/5.0)**2+(np.asarray(y)/4.2)**2))-0.8*np.exp(-((np.asarray(y)-16)/9)**2)
def hill(M,when='sunset'):
    LIGHTS[when](); lit=0 if when in('day','dawn') else 5.0; ground(M,70,hz,150); zz=lambda x,y:float(hz(x,y))-0.05; palace(M,-1.5,23,1.35,lit*0.6).location.z=-0.75; city(M,-14,13,14,30,60,8,1.1,lit*0.6,zz,avoid=lambda x,y:abs(x+1.5)<4 and y<27); r=np.random.default_rng(3)
    # hut
    hx,hy=2.0,1.5; z=float(hz(hx,hy))-0.25; box('hut',(1.7,1.4,1.5),M['adobe'],0.10,loc=(hx,hy,z+0.75)); dome(M,hx,hy,z+1.5,0.62,'adobe2'); hole(M,hx-0.25,hy-0.72,z+0.1,0.6,1.15,M['door']); hole(M,hx+0.50,hy-0.72,z+0.75,0.26,0.4,emis('hw','#ffb35a',7) if lit else M['hole'])
    for i in range(26):
        a=r.uniform(0,6.28); d=r.uniform(1.5,7); x,y=d*math.cos(a),d*math.sin(a)*0.8; k=r.uniform(0.05,0.13)
        if abs(y+0.4)<0.9 and x<1.5: continue
        sphere('rk',k,M['adobe2'],(x,y,float(hz(x,y))+k*0.2),12,(1.3,1,0.7))
    palm(M,-4.6,2.6,3.0,5,float(hz(-4.6,2.6))-0.1)
    if when=='night': light('POINT',(hx-0.2,hy-1.5,z+1.4),70,'#ff9d45',0.2); moon(5.5,34,17,1.8); light('AREA',(-3,-5,6),90,'#9fc0ff',2.0,(0,0,2.8))
def card(M,w,h,mat,loc,rx=0):
    o=mesh('card',[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],mat,uv=[(0,0),(1,0),(1,1),(0,1)],smooth=False); o.location=loc; o.visible_shadow=False; return o
def smoke_mat(name,col,a=0.7,seed=0.0,scale=2.2,st=1.0):
    m=bpy.data.materials.new(name); m.use_nodes=True; n,l=nodes(m); n.clear(); uv=n.new('ShaderNodeUVMap'); uv.uv_map='uv'; mp=n.new('ShaderNodeMapping'); mp.name='MV'; l.new(uv.outputs[0],mp.inputs[0]); mp.inputs['Location'].default_value=(seed,0,seed); ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=scale; ns.inputs['Detail'].default_value=5; ns.inputs['Distortion'].default_value=0.6; l.new(mp.outputs[0],ns.inputs['Vector']); g=n.new('ShaderNodeTexGradient'); g.gradient_type='SPHERICAL'; m2=n.new('ShaderNodeMapping'); m2.inputs['Location'].default_value=(-1,-1,0); m2.inputs['Scale'].default_value=(2,2,1); l.new(uv.outputs[0],m2.inputs[0]); l.new(m2.outputs[0],g.inputs[0]); mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0.42; mr.inputs[2].default_value=0.72; l.new(ns.outputs['Fac'],mr.inputs[0]); mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; l.new(mr.outputs[0],mu.inputs[0]); l.new(g.outputs['Color'],mu.inputs[1]); mv=n.new('ShaderNodeMath'); mv.operation='MULTIPLY'; mv.inputs[1].default_value=a*2.2; mv.use_clamp=True; l.new(mu.outputs[0],mv.inputs[0]); em=n.new('ShaderNodeEmission'); em.inputs[0].default_value=srgb(col); em.inputs[1].default_value=st; tr=n.new('ShaderNodeBsdfTransparent'); mx=n.new('ShaderNodeMixShader'); l.new(mv.outputs[0],mx.inputs[0]); l.new(tr.outputs[0],mx.inputs[1]); l.new(em.outputs[0],mx.inputs[2]); o=n.new('ShaderNodeOutputMaterial'); l.new(mx.outputs[0],o.inputs[0]); return m
SM=[]
def ruins(M):
    LIGHTS['dawn'](); ground(M); r=np.random.default_rng(11); pr=iraq.brick_proto(M,0.29,0.088); city(M,-16,16,16,30,40,6,1.0,0,avoid=lambda x,y:abs(x)<3)
    jag=[(-0.5,6.7),(-0.5,2.6),(0.5,2.9),(0.9,2.2),(1.35,2.5),(1.7,3.3),(2.3,3.5),(2.55,2.6),(3.0,2.0),(3.5,1.2),(4.1,0.9),(4.6,1.7),(5.0,2.4),(5.5,2.1),(6.0,3.0),(6.9,2.7),(6.9,6.7)]
    wall(M,Tm(-3.2,5.2,0),6.4,6.4,[jag,arch(1.25,0,1.1,2.0,pointed=0.25)],seed=3)
    for i in range(2200):
        c=r.integers(4); cx,cy,R,H=((0.3,3.6,2.6,1.25),(-2.6,3.4,1.5,0.7),(2.7,3.2,1.7,0.9),(0,1.5,3.4,0.22))[c]; a=r.uniform(0,6.28); d=R*math.sqrt(r.random()); x,y=cx+d*math.cos(a),cy+d*0.6*math.sin(a); z=H*(1-(d/R)**1.5)*r.uniform(0.7,1.05)+0.04; inst(pr[r.integers(6)],Matrix.Translation((x,y,z))@Euler((r.normal(0,0.6),r.normal(0,0.6),r.uniform(0,6.28))).to_matrix().to_4x4(),None,'b')
    for cx,cy,R,H in((0.3,3.6,2.5,1.15),(-2.6,3.4,1.4,0.6),(2.7,3.2,1.6,0.8)): sphere('mnd',1.0,M['sand'],(cx,cy,-0.05),40,(R,R*0.6,H))
    b=set(D.objects); K=dome(M,0,0,0,1.25); e=empty('fd'); parent(K,e); e.location=(0.95,3.35,0.85); e.rotation_euler=(0.35,0.75,0.2)
    lathe('col',[(0.20,0),(0.16,0.15),(0.145,2.6),(0.2,2.8)],M['wood'],32,loc=(-2.9,2.2,0.18)).rotation_euler=(1.35,0,-0.9); w=M['darkwood']
    for i,(x,y,z,a) in enumerate(((-1.2,2.6,0.9,0.6),(1.9,2.4,0.7,-0.7),(-0.2,2.3,0.5,1.2))): box('bm',(0.16,0.16,1.9),w,0.02,loc=(x,y,z)).rotation_euler=(0.5,a,0.3*i)
    SM.clear()
    for i,(x,y,z,s_,c) in enumerate(((-1.6,4.6,2.7,4.2,'#8d8480'),(1.7,4.9,3.2,5.0,'#9a8f88'),(0.2,2.9,1.5,4.2,'#b9a594'),(0,6.0,4.6,7.5,'#8f8a90'))): m=smoke_mat(f'smk{i}',c,0.55,i*3.1,2.0,0.75); card(M,s_,s_*1.15,m,(x,y,z)); SM.append(m)
def cutjar(M):
    """the jar with its front cut away: a heavy column hangs inside"""
    J=jar_mats(); sky('#0d2c33','#16474e','#0c2328','#6fa3a8',0.30); bk=pbr('bkc','#174b52',0.75,bump=(5,0.2,0.02,4)); P_=np.array([[(x,3.2 if t<0.0 else 0,0) for t in(0,)] for x in(0,)]); y=np.concatenate([np.linspace(-6,2.2,8),2.2+1.6*np.sin(np.linspace(0.1,np.pi/2,14)),np.full(6,3.8)]); z=np.concatenate([np.zeros(8),1.6*(1-np.cos(np.linspace(0.1,np.pi/2,14))),np.linspace(2.2,9,6)]); surf('cyc',np.array([[(x,b,c) for b,c in zip(y,z)] for x in(-8,8)]),bk)
    light('AREA',(-2.8,-3.0,3.6),260,'#ffd9a8',1.4,(0,0,0.9)); light('AREA',(2.8,-2.2,2.2),90,'#ffb26a',1.0,(0,0,0.9)); light('AREA',(0,2.6,3.4),150,'#7fd0d8',1.2,(0,0,1.2)); light('AREA',(0,-1.8,0.9),22,'#ffe0b0',0.5,(0,0,0.9))
    H=jar8((0,0,0),skip=(7,0,1)); e=H['root']
    for o in list(e.children):
        if o.name.startswith(('body','bnd','ring','lid')): D.objects.remove(o)
    p=np.array(catmull([(r,0,z) for r,z in PROF],8))[:,[0,2]]; p=p[4:]; A0=np.radians(-90+66); A1=np.radians(270-66); a=np.linspace(A0,A1,84); K=[]; solid(surf('hb',np.array([[(math.cos(x)*r,math.sin(x)*r,z) for r,z in p] for x in a]),J['cu']),0.022,-1)
    K.append([o for o in D.objects if o.name.startswith('hb')][0]); t=np.linspace(0.60,0.80,8); K.append(surf('bnd',np.array([[(math.cos(x)*(rad(z)+0.012),math.sin(x)*(rad(z)+0.012),z) for z in t] for x in a]),J['band'],uvs=(0.7,1)))
    for x in(A0,A1): K.append(tube('eg',[(math.cos(x)*r,math.sin(x)*r,z) for r,z in p],0.017,J['gold'],12))
    for z,w in((0.585,0.014),(0.815,0.014),(0.30,0.012),(1.20,0.014),(1.335,0.018),(1.50,0.020)): R=rad(z)+0.006; K.append(tube('ring',np.stack([np.cos(a)*R,np.sin(a)*R,np.full(84,z)],-1),w,J['gold'],12))
    K.append(lathe('lid',[(0.285,1.52),(0.27,1.56),(0.20,1.64),(0.10,1.70),(0.05,1.72),(0.045,1.75),(0.075,1.79),(0.05,1.84),(0.012,1.90),(1e-4,1.96)],J['cu'],64)); K.append(lathe('base',[(1e-3,0.0),(0.37,0.0),(0.38,0.05),(0.33,0.10),(1e-3,0.10)],J['cu'],64))
    stl=pbr('stl','#d9dde0',0.25,metal=0.8,coat=0.5); red=pbr('redw','#c23a2c',0.3,coat=0.8); piv=empty('piv',(0,0,1.50)); q=[tube('chn',[(0,0,0.0),(0,0,-0.30)],0.016,J['gold'],12)]+[tube('lk',[(math.cos(b)*0.030,0,-0.04-0.052*k+math.sin(b)*0.024) if k%2 else (0,math.cos(b)*0.030,-0.04-0.052*k+math.sin(b)*0.024) for b in np.linspace(0,2*np.pi,20)],0.008,stl,8) for k in range(6)]+[lathe('clm',[(1e-3,-0.30),(0.07,-0.31),(0.085,-0.36),(0.075,-0.42),(0.075,-0.70),(0.11,-0.76),(0.185,-0.86),(0.195,-1.02),(0.15,-1.16),(0.06,-1.22),(1e-3,-1.23)],red,56),tube('cb',[(math.cos(b)*0.197,math.sin(b)*0.197,-0.95) for b in np.linspace(0,2*np.pi,60)],0.014,J['gold'],10),tube('cb',[(math.cos(b)*0.079,math.sin(b)*0.079,-0.50) for b in np.linspace(0,2*np.pi,40)],0.012,J['gold'],10)]
    parent(q,piv); rods=[]
    for i in range(2,7): d=H['dirs'][i]; o=tube('rod',[(0.105,0,0),(0.56,0,0)],0.013,stl,12); kn=sphere('rk',0.026,J['gold'],(0.10,0,0),16); s=empty('rd'); parent([o,kn],s); s.rotation_euler=(0,0,math.atan2(d[1],d[0])); s.location=(0,0,0.985); rods.append((i,s,d))
    parent(K+[piv]+[s for _,s,_ in rods],e); H['piv']=piv; H['rods']=rods; return H
def cut_state(H,drop,tx=0.0,ty=0.0,shake=0,t=0):
    """column leaning tx to +x, ty to +y"""
    jar_state(H,drop,shake,t); H['piv'].rotation_euler=(ty,-tx,0)
    for i,s,d in H['rods']: k=max(0,(tx*d[0]+ty*d[1]))*0.42; s.location=(d[0]*k,d[1]*k,0.985)
def block(M):
    """a slice of the earth with the city on top"""
    sky('#0d2c33','#1a4f57','#0c2328','#7fb0b4',0.45); light('SUN',(0,0,9),3.0,'#ffe2b4',0.06,rot=(0.85,0.1,-0.6)); light('AREA',(3,-7,1),160,'#ffc58a',3,(0,0,-1.5)); X=np.linspace(-7,7,90); f=lambda k,a:-a+0.16*np.sin(X*0.9+k*1.7)+0.08*np.sin(X*2.3+k); 
    L=[0*X]+[f(1,0.75),f(2,1.6),f(3,2.7),f(4,3.8)]+[0*X-6.5]; cs=('#c99a5c','#a9673d','#7d4632','#54303a','#33222f')
    for k in range(5): m=pbr(f'str{k}',cs[k],0.9,bump=(5,0.7,0.05,7)); n=len(X); V=[(x,-1.6,z) for x,z in zip(X,L[k])]+[(x,-1.6,z) for x,z in zip(X,L[k+1])]; mesh('st',V,[(i,i+1,n+i+1,n+i) for i in range(n-1)],m)
    mesh('top',[(-7,-1.6,0),(7,-1.6,0),(7,3,0),(-7,3,0)],[(0,1,2,3)],M['sand'],smooth=False); r=np.random.default_rng(5)
    for i in range(46): x=r.uniform(-7,7); z=r.uniform(-5.5,-0.5); k=r.uniform(0.05,0.16); sphere('peb',k,D.materials[f'str{r.integers(1,4)}'],(x,-1.62,z),14,(1.3,0.5,0.9))
    palace(M,-3.0,0.9,0.42); city(M,-5.0,-0.7,-0.5,2.4,26,2,0.42,0,avoid=lambda x,y:abs(x+3)<1.15 and y<1.7 or (abs(x+1.75)<0.55 and y<0.2)); 
    for i in range(9):
        x,y=r.uniform(3.2,6.6),r.uniform(0,2.4); h=r.uniform(0.9,2.0); o=lathe('mt',[(h*0.90,0),(h*0.62,h*0.30),(h*0.44,h*0.52),(h*0.20,h*0.80),(0.02,h)],M['rock'],11,loc=(x,y,0)); g_=np.random.default_rng(i)
        for v in o.data.vertices: f_=1+g_.normal(0,0.09); v.co.x*=f_; v.co.y*=f_; v.co.z*=1+g_.normal(0,0.05)
    for i in range(3): palm(M,r.uniform(0.2,2.4),r.uniform(-0.6,1.5),2.4,i,0,0.3)
def rings(src,r0s,z1=-0.06,col='#ff5200',st=1.3,w=0.05):
    """waves in the ground face"""
    K=[]; m=D.materials.get('wave') or emis('wave',col,st)
    for r,a in r0s:
        if a<=0.02 or r<0.05: continue
        t=np.linspace(0,2*np.pi,160); x=src[0]+r*np.cos(t); z=src[1]+r*np.sin(t); ok=(z<z1)&(np.abs(x)<6.95)&(z>-6.4); seg=[]; cur=[]
        for i in range(len(t)):
            if ok[i]: cur.append((x[i],-1.63,z[i]))
            elif cur: seg.append(cur); cur=[]
        if cur: seg.append(cur)
        for s in seg:
            if len(s)>4: K.append(tube('wv',s,w*a*np.sin(np.linspace(0.12,np.pi-0.12,len(s)))**0.3,m,8))
    return K
def crack(pts,g,w=0.09,mat='crk'):
    m=D.materials.get(mat) or emis(mat,'#ff2400',1.6); P_=np.array(pts,float); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]); n=max(3,int(40*g)); s=np.linspace(0,L[-1]*g,n); q=np.stack([np.interp(s,L,P_[:,k]) for k in range(3)],-1); return tube('ck',q,w*np.linspace(1,0.12,n),m,8)
