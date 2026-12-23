"""Three other heroes on the same rig.   python heroes.py who=allawi|noor|hammoudi [F=16]
patches kid/face, so act.Boy, film.py and the laptop file work with any of them"""
from lib import *; import kid, face, cairosvg
S=kid.S; _svg=face.face_svg; _mats=kid.mats; _head=kid.head
def on(u,v,k=1.0): return np.array([math.sin(u)*math.cos(v)*kid.RX,-math.cos(u)*math.cos(v)*kid.RY,math.sin(v)*kid.RZ])*k
def lock(M,a,b,r,k0=1.0,k1=1.05,bulge=0.05,n=5,mat='hair',tip=0.12,sx=1.0):
    """a thick clay lock lying on the skull from a=(u,v) to b=(u,v)"""
    t=np.linspace(0,1,n); P_=[on(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q,k0+(k1-k0)*q+bulge*math.sin(math.pi*q)) for q in t]; p=catmull(P_,7); s=np.linspace(0,1,len(p)); return tube('lok',p,r*(tip+(1-tip)*np.sin(np.pi*np.clip(0.16+0.84*s,0,1))**0.65),M[mat],14,sx=sx)
def scalp(M,front,back,side,k=0.10,name='skull'):
    nu,nv=90,50; u,v=np.meshgrid(np.linspace(-np.pi,np.pi,nu),np.linspace(-np.pi/2,np.pi/2,nv),indexing='ij'); d=np.stack([np.sin(u)*np.cos(v),-np.cos(u)*np.cos(v),np.sin(v)],-1); f=(np.cos(u)+1)/2; sd=np.abs(np.sin(u))**2
    line=(front*f+back*(1-f))*(1-sd)+side*sd; lift=S(line-0.10,line+0.08,d[...,2]); return mesh(name,(d*np.array([kid.RX,kid.RY,kid.RZ])*(0.93+(0.07+k)*lift)[...,None]).reshape(-1,3),grid_faces(nu,nv),M['hair'])
def group(K): e=empty('hair'); parent(K,e); return e
# ---------------------------------------------------------------- Allawi: embroidered cap, straight messy fringe, freckles, waistcoat
def cap_png(p):
    W,H=1600,400; o=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#f1e6cf"/>'
    o+=f'<rect y="268" width="{W}" height="132" fill="#1f5f63"/><rect y="262" width="{W}" height="9" fill="#d9932b"/>'
    for i in range(20):
        x=i*80+40; o+=f'<path d="M{x},284 L{x+30},330 L{x},376 L{x-30},330Z" fill="#e9b24a"/><path d="M{x},304 L{x+16},330 L{x},356 L{x-16},330Z" fill="#a8322a"/><circle cx="{x+40}" cy="330" r="7" fill="#f1e6cf"/>'
        o+=f'<path d="M{x},150 L{x+22},196 L{x},242 L{x-22},196Z" fill="none" stroke="#1f5f63" stroke-width="7"/><circle cx="{x}" cy="196" r="6" fill="#a8322a"/>'
    for y in (30,75,120): o+=f'<path d="M0,{y} H{W}" stroke="#c9a869" stroke-width="5" stroke-dasharray="16 14"/>'
    cairosvg.svg2png((o+'</svg>').encode(),write_to=p)
def hair_allawi(M,col=None,seed=3,wind=(0,0,0),n=0):
    g=np.random.default_rng(4); K=[scalp(M,0.62,-0.45,-0.02,0.045)]
    for i,u in enumerate(np.linspace(-0.95,0.95,10)): K.append(lock(M,(u*0.85-0.10,0.98),(u+0.16+g.normal(0,0.05),0.40+0.12*abs(u)+g.normal(0,0.05)),0.040+0.006*g.random(),1.03,1.12,0.05))
    for s in(-1,1):
        for u,e in((1.15,-0.02),(1.42,-0.18),(1.95,-0.35),(2.25,-0.45),(2.6,-0.5),(2.95,-0.52)): K.append(lock(M,(s*u,0.65),(s*(u+0.10),e+g.normal(0,0.04)),0.044,1.03,1.10,0.03))
    K.append(lock(M,(0.25,1.0),(0.62,0.62),0.034,1.10,1.34,0.06))
    p=f'{HERE}/tex/cap.png'; cap_png(p); c=pbr('capm','#f1e6cf',0.75,sheen=0.4,bump=(260,0.18,0.004,3)); no,l=nodes(c); uv=no.new('ShaderNodeUVMap'); uv.uv_map='uv'; l.new(imgtex(c,p,uv.outputs[0]).outputs[0],P(c).inputs['Base Color'])
    nu,nv=120,40; a=np.linspace(0,2*np.pi,nu); t=np.linspace(0,1,nv); prof=np.array([(1.10,0.0),(1.115,0.16),(1.09,0.34),(1.00,0.52),(0.80,0.64),(0.45,0.70),(0.001,0.715)]); rr=np.interp(t,np.linspace(0,1,7),prof[:,0]); zz=np.interp(t,np.linspace(0,1,7),prof[:,1]); kk=np.ones(5)/5; rr=np.convolve(np.pad(rr,2,'edge'),kk,'valid'); rr[-1]=0.001; zz=np.convolve(np.pad(zz,2,'edge'),kk,'valid')
    A,_=np.meshgrid(a,t,indexing='ij'); V=np.stack([np.sin(A)*rr*kid.RX*0.93,-np.cos(A)*rr*kid.RY*0.95,np.broadcast_to(zz*kid.RZ,A.shape)],-1); U=np.stack([A/(2*np.pi),np.broadcast_to(t**0.9,A.shape)],-1)
    o=mesh('topi',V.reshape(-1,3),grid_faces(nu,nv),c,uv=U.reshape(-1,2)); solid(o,0.012,1); o.location=(0.006,0.028,kid.RZ*0.60); o.rotation_euler=(math.radians(-13),math.radians(-7),0); K.append(o); return group(K)
# ---------------------------------------------------------------- Noor: parted hair, two braids with ribbons
def hair_noor(M,col=None,seed=3,wind=(0,0,0),n=0):
    K=[scalp(M,0.52,-0.60,-0.15,0.06)]; g=np.random.default_rng(6)
    for s in(-1,1):
        for i,q in enumerate(np.linspace(0,1,13)):                 # from the parting down to behind the ear
            v0=0.70+0.86*min(1,q*1.6); u0=0.05 if q<0.55 else math.pi-0.05; v0=v0 if q<0.55 else 1.5-1.7*(q-0.55)
            K.append(lock(M,(s*u0,v0),(s*(1.05+0.75*q),0.05-0.50*q),0.040,1.02,1.07,0.10,6,tip=0.35))
        for u1,v1 in((0.42,0.40),(0.70,0.24)): K.append(lock(M,(s*0.08,0.98),(s*u1,v1),0.034,1.04,1.10,0.05))
        # the braid
        P_=catmull([on(s*1.55,-0.42,1.12)+np.array(q) for q in((0,0,0),(s*0.055,-0.045,-0.085),(s*0.070,-0.095,-0.20),(s*0.045,-0.120,-0.315))],12); m=11
        for i in range(m):
            q=i/(m-1); c=P_[int(q*(len(P_)-1))]; w=0.052*(1-0.38*q)
            for h in(-1,1): o=sphere('plait',w,M['hair'],c+np.array([h*w*0.42,-0.004*h,(h>0)*w*0.42]),20,(0.80,0.78,1.02)); o.rotation_euler=(0,-h*0.75,0); K.append(o)
        e=P_[-1]; K.append(tube('band',[e+np.array([0,0,0.004]),e+np.array([0,0,-0.022])],0.036,M['ribbon'],20)); K.append(tube('brush',[e+np.array([0,0,-0.02]),e+np.array([s*0.008,-0.006,-0.060]),e+np.array([s*0.014,-0.008,-0.112])],[0.026,0.040,0.006],M['hair'],16))
        for h in(-1,1): o=sphere('bow',0.036,M['ribbon'],e+np.array([h*0.040,-0.030,-0.004]),20,(1.15,0.42,0.72)); o.rotation_euler=(0,h*0.45,0); K.append(o)
        K.append(sphere('knot',0.017,M['ribbon'],e+np.array([0,-0.040,-0.005]),16))
    return group(K)
# ---------------------------------------------------------------- Hammoudi: chubby, bowl of brown hair with a cowlick, round glasses
def hair_hammoudi(M,col=None,seed=3,wind=(0,0,0),n=0):
    K=[scalp(M,0.50,-0.42,0.0,0.07)]; g=np.random.default_rng(8)
    for ring,(v0,off) in enumerate(((1.30,0.0),(0.95,0.5))):
        m=20 if ring==0 else 24
        for i in range(m):
            u=-math.pi+2*math.pi*(i+off)/m; f=(math.cos(u)+1)/2; sd=abs(math.sin(u))**2; e=(0.44*f-0.42*(1-f))*(1-sd)+(-0.06)*sd; K.append(lock(M,(u-0.25,v0),(u+0.16,e+g.normal(0,0.04)+0.05*ring),0.050,1.05,1.10,0.07,tip=0.25))
    for u,v,k in((0.3,1.05,1.36),(1.0,1.15,1.30),(-0.7,1.2,1.26)): K.append(lock(M,(0.0,1.45),(u,v),0.030,1.06,k,0.02))
    r=0.066; cs=[]
    for s in(-1,1):
        c=on(s*0.285,-0.125,1.0)+np.array([s*0.006,-0.020,0]); a=np.linspace(0,2*np.pi,41); yaw=s*0.20; pts=np.stack([c[0]+r*np.cos(a)*math.cos(yaw),c[1]+r*np.cos(a)*math.sin(yaw)*1.0,c[2]+r*np.sin(a)],-1); K.append(tube('rim',pts,0.0072,M['rim'],12)); cs.append(c)
        K.append(tube('arm',catmull([c+np.array([s*r*0.98,0.014,0.012]),on(s*0.95,0.0,1.05),on(s*1.50,0.02,1.05)],8),0.0060,M['rim'],10))
    K.append(tube('bridge',catmull([cs[0]+np.array([r*0.92,-0.010,0.020]),(cs[0]+cs[1])/2+np.array([0,-0.016,0.034]),cs[1]+np.array([-r*0.92,-0.010,0.020])],8),0.0066,M['rim'],10)); return group(K)
WHO={
 'allawi':dict(skin='#c98a5f',hair='#1d1411',hairf=hair_allawi,RX=0.236,RY=0.226,RZ=0.252,robe=('#c9b48a','#b39a6c','#a98f60'),scarf=(0.62,0.75,0.95),body=(0.94,0.94,1.04),iris='#4d6b3a',eye=(0.88,0.92),brow=1.0,freckles=1,vest='#6a2f22'),
 'noor':dict(skin='#dda179',hair='#4a2817',hairf=hair_noor,RX=0.258,RY=0.236,RZ=0.236,robe=('#e58a78','#f3d9c0','#c9564f'),scarf=(0.62,1.05,1.75),body=(0.95,0.95,0.97),iris='#6b3f1f',eye=(1.04,1.03),brow=0.72,lash=1,ribbon='#e2a52c'),
 'hammoudi':dict(skin='#b97a50',hair='#5b3420',hairf=hair_hammoudi,RX=0.286,RY=0.246,RZ=0.226,robe=('#4f7f78','#3c655f','#8fb3a6'),scarf=(0.5,0.0,0.75),body=(1.17,1.17,0.94),iris='#5a3a1e',eye=(0.84,0.84),brow=1.25,rim='#2a1a12')}
def use(who):
    c=WHO[who]; kid.RX,kid.RY,kid.RZ=c['RX'],c['RY'],c['RZ']; kid.hair=c['hairf']; dk=lambda h,f:'#'+''.join('%02x'%int(int(h[i:i+2],16)*f) for i in(1,3,5))
    def svg(**k):
        k['ew']=k.get('ew',104)*c['eye'][0]; k['eh']=k.get('eh',128)*c['eye'][1]; b=face.brow; e=face.eye
        face.brow=lambda cx,cy,w,ang,th=27,flip=1,arch=10:b(cx,cy,w*(0.9 if c['brow']<1 else 1.05),ang,th*c['brow'],flip,arch); face.eye=lambda *a,**q:e(*a,**{**q,'iris':c['iris']})
        try: s=_svg(**k)
        finally: face.brow,face.eye=b,e
        s=s.replace('#cf8d66',dk(c['skin'],0.97)); x=''
        if c.get('freckles'):
            g=np.random.default_rng(3)
            for m in(-1,1):
                for _ in range(9): x+=f'<circle cx="{500+m*g.uniform(62,170):.0f}" cy="{g.uniform(592,642):.0f}" r="{g.uniform(3.2,5.6):.1f}" fill="#8a4a2a" opacity=".72"/>'
        if c.get('lash'):
            for m,X in((-1,412),(1,588)):
                w=k['ew']/2
                for dx,dy,lx,ly in((0.86,-0.40,22,-20),(1.0,-0.24,26,-9)): x+=f'<path d="M{X+m*w*dx:.0f},{520+k["eh"]*dy:.0f} q{m*lx*0.6:.0f},{ly*0.2:.0f} {m*lx},{ly}" stroke="#1b1012" stroke-width="8" fill="none" stroke-linecap="round"/>'
        return s.replace('</svg>',x+'</svg>')
    face.face_svg=svg
    def mats(*a,**k):
        M=_mats(*a,**k); sk=srgb(c['skin']); P(M['skin']).inputs['Base Color'].default_value=sk
        for n in M['face'].node_tree.nodes:
            if n.type=='MIX': n.inputs[6].default_value=sk
        P(M['hair']).inputs['Base Color'].default_value=srgb(c['hair'])
        rp=[n for n in M['robe'].node_tree.nodes if n.type=='VALTORGB'][0].color_ramp.elements
        for i,q in enumerate((0,1,0,2,0)): rp[i].color=srgb(c['robe'][q])
        n,l=nodes(M['shmagh']); b=P(M['shmagh']).inputs['Base Color']; f=b.links[0].from_socket; h=n.new('ShaderNodeHueSaturation')
        for nm,v in zip(('Hue','Saturation','Value'),c['scarf']): h.inputs[nm].default_value=v
        l.new(f,h.inputs['Color']); l.new(h.outputs[0],b)
        for nm in('ribbon','rim'):
            if nm in c: M[nm]=pbr(nm,c[nm],0.35 if nm=='rim' else 0.5,coat=0.6,coatr=0.2)
        if 'vest' in c: M['vest']=pbr('vest',c['vest'],0.8,sheen=0.5,bump=(240,0.2,0.005,3)); M['trim']=pbr('trim','#d9a43a',0.45,coat=0.4)
        return M
    kid.mats=mats; return c
def finish(boy,c):
    """body build and extra clothes, after each pose"""
    boy.body.scale=[a*b for a,b in zip(boy.body.scale,c['body'])]; k=c['body']; boy.hd.scale=(1/k[0],1/k[1],1/k[2])
    for o in(boy.lan,boy.hR,boy.hL): o.matrix_basis=o.matrix_basis@Matrix.Diagonal((1/k[0],1/k[1],1/k[2],1))
    if 'vest' not in c: return
    robe=[o for o in boy.dyn if o.name.startswith('robe')][0]; me=robe.data; co=np.array([v.co for v in me.vertices]); m_=161 if len(co)%161==0 else 160; nu=len(co)//m_; Q=co.reshape(nu,m_,3)[:,:160]
    Q=Q[np.argsort(-Q[:,:,2].mean(1))]; z=Q[:,:,2].mean(1); a=np.arange(160)/160*2*np.pi; cen=Q.mean(1,keepdims=True); ang=np.arctan2(Q[:,:,0]-cen[:,:,0],-(Q[:,:,1]-cen[:,:,1])); keep=[i for i in range(nu) if 0.375<z[i]<0.70]; R=[]
    for i in keep:
        o_=np.argsort(ang[i]); A=ang[i][o_]; q=Q[i][o_]; op=0.16+0.55*S(0.52,0.70,z[i])+0.14*S(0.44,0.375,z[i]); t=np.concatenate([np.linspace(op,np.pi*0.999,40),np.linspace(-np.pi*0.999,-op,40)]); p=np.stack([np.interp(t,A,q[:,j]) for j in range(3)],-1); d=p-cen[i]; R.append(cen[i]+d*1.045+np.array([0,0,0]))
    R=np.array(R); o=surf('vestc',R,boy.M['vest']); solid(o,0.010,1); K=[o]
    for e in(0,-1): K.append(tube('trimc',R[:,e]*1.0+np.array([0,-0.006,0]),0.0065,boy.M['trim'],10))
    K.append(tube('trimc',R[-1],0.0065,boy.M['trim'],10))
    for x in K: x.parent=boy.body; boy.dyn.append(x)
if __name__=='__main__':
    import film, act, figures_scene as a_scene; from film import *
    who=arg('who','allawi'); reset(); c=use(who); boy=act.Boy(); dry(boy.M); a_scene.lights(); i=arg('F',16); t=i/FPS; x,y,z,sh=cam_at(t); cam=setcam((x,y,z),LENS,sh); s=setup(1080,1920,arg('spp',6),bounces=2); fast(s,arg('spp',6))
    p=act.perf; act.perf=lambda t_,d=0:{**p(t_,d),'mouth':arg('mouth','smile'),'gx':0.0,'gy':0.0,'lid':0,'yaw':4,'browi':2,'browy':0}
    boy.pose(t,i//2,facedir=who); finish(boy,c); fit_border(s,cam,[o for o in D.objects if o.type=='MESH']); render_exr(f'film/hero_{who}.exr')
