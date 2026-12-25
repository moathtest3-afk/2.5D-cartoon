"""The thing stands at the end of the alley and turns its head (72 frames).  python beast_city.py plate|beast|look key=val"""
from iraq import *; import beast, figures_scene as a_scene
from film import fast
from beast import fur,claw_hand
FPS=24; N=72; AT=(0.05,11.7,6.0); CAM=dict(loc=(0.0,-0.9,0.75),lens=43.0,shift=0.335)
def ks(t,K):
    """smooth keys: eased between poses"""
    if t<=K[0][0]: return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b: u=(t-a)/(b-a); u=u*u*u*(u*(6*u-15)+10); return x+(y-x)*u
    return K[-1][1]
def pose(t):
    """degrees. it watches the roofs, notices us, turns, tilts its head, leans in"""
    b=math.sin(2.1*t+0.4)
    yaw=ks(t,[(0.25,-38),(0.95,5),(1.25,0),(2.55,3)])+0.8*math.sin(1.3*t); nod=ks(t,[(0.20,-5),(0.62,9),(1.05,1),(1.95,2),(2.65,11)])+1.0*b; roll=ks(t,[(0.25,4),(0.65,-4),(1.05,0),(1.35,0),(1.95,11),(2.75,8)])+0.6*math.sin(1.7*t)
    ey=ks(t,[(0.10,-14),(0.24,30),(0.38,30),(0.98,0)])                # the eyes get there first
    op=ks(t,[(0.0,0.85),(0.52,0.85),(0.60,0.0),(0.66,0.0),(0.80,1.0),(1.45,1.0),(1.95,0.72),(2.30,0.72),(2.42,1.0)])
    return dict(yaw=yaw,nod=nod,roll=roll,ey=ey,op=op,lean=ks(t,[(1.9,0),(2.75,1)]),br=0.5+0.5*b)
BODY=('bb','fb','fb2','lm','fing','claw','arm')
def limbs(n):
    """legs that reach the street, arms that hang in front with the claws out"""
    x,y,z=AT; M={k:D.materials[k] for k in('hide','claw')}; H=[m for m in D.materials if m.name.startswith('fur')][-1]; sk=[m for m in D.materials if m.name.startswith('bskin')][-1]; j=20
    def seg(c,R,cnt,L,flow=(0,-0.25,-0.5)):
        nonlocal j; sphere('lm',1,sk,c,32,R); j+=1; fur('fb2',c,R,int(cnt*n),L,H,None,0.7,j,0.55,width=0.0105,flow=flow)
    seg((x,y+0.55,0.95),(0.95,0.55,1.15),6000,0.5)
    for s in(-1,1):
        seg((x+s*1.02,y-0.15,1.75),(0.86,0.90,1.35),9000,0.55); seg((x+s*0.98,y-0.25,0.62),(0.64,0.70,0.72),5000,0.42); seg((x+s*0.98,y-0.65,0.20),(0.66,0.95,0.26),4000,0.26,(0,-0.3,-0.2))
        for i in range(4): a=-0.42+0.28*i; tube('claw',catmull([(x+s*0.98+a,y-1.42,0.24),(x+s*0.98+a*1.1,y-1.72,0.22),(x+s*0.98+a*1.16,y-1.95,0.05)],8),np.linspace(0.115,0.015,len(catmull([(0,0,0),(0,0,1),(0,1,1)],8))),M['claw'],14)
        q=catmull([(x+s*2.05,y-0.35,4.25),(x+s*1.95,y-1.05,3.35),(x+s*1.30,y-1.75,2.75)],8)
        for i in range(0,len(q),2): w=i/(len(q)-1); seg(tuple(q[i]),(0.62-0.20*w,0.55-0.15*w,0.60-0.18*w),3600,0.46-0.14*w,(-s*0.5,-0.45,-0.6))
        wx,wy,wz=q[-1]; W_=[];T_=[]
        for i in range(4): d=-0.33+0.22*i; W_.append((wx+d*0.5,wy,wz-0.12)); ln=(0.62,0.80,0.78,0.56)[i]; T_.append(((wx+d,wy-0.34,wz-0.28),(wx+d*1.15,wy-0.42,wz-0.28-ln*0.45),(wx+d*1.12,wy-0.30,wz-0.28-ln*0.85),(wx+d*1.02,wy-0.12,wz-0.36-ln*1.22)))
        claw_hand(M,W_,T_,th=0.125)
class Beast:
    def __init__(s,n=0.7):
        k=set(D.objects); beast.build(AT,n=n,open_=1,grin=1); limbs(n); new=[o for o in D.objects if o not in k]; x,y,z=AT; s.pv=Vector((x,y+0.35,z-0.75)); s.root=empty('head',s.pv); s.body=empty('bodyr',(x,y+0.75,z-4.6)); C.view_layer.update()
        s.eyes=[o for o in new if o.name.startswith('eye')]; s.lids=[o for o in new if o.name.startswith('lid')]; s.lights=[o for o in new if o.type=='LIGHT']
        for o in new:
            p=s.body if o.name.split('.')[0] in BODY else s.root; o.parent=p; o.matrix_parent_inverse=p.matrix_world.inverted()
        s.er=[o.rotation_euler.to_matrix() for o in s.eyes]; s.F=[]
        for o in new:
            if o.name.split('.')[0] in('fh','fh2','fb','fb2'): a=o.data.attributes['position']; P0=np.empty(len(a.data)*3,np.float32); a.data.foreach_get('vector',P0); P0=P0.reshape(-1,7,3); s.clear(o,P0); s.F.append((o,P0,o.name.startswith('fb')))
        s.E=[l.data.energy for l in s.lights]
    def clear(s,o,P0):
        """no locks across the eyes and the teeth, only a few strands"""
        if o.name.startswith('fb'): return
        q=P0-np.array(AT,np.float32); e=(np.hypot(np.abs(q[...,0])-0.56,q[...,2]-0.22)<0.37)&(q[...,1]<-0.6); m=(np.abs(q[...,0])<1.0)&(np.abs(q[...,2]+0.56-0.19*q[...,0]**2)<0.24)&(q[...,1]<-0.6)
        bad=(e|m).any(1)&(np.random.default_rng(3).random(len(P0))>0.06); P0[bad]=P0[bad][:,:1]
    def rot(s,p): return (Matrix.Rotation(math.radians(p['yaw']),3,'Z')@Matrix.Rotation(math.radians(p['roll']),3,'Y')@Matrix.Rotation(math.radians(p['nod']),3,'X'))
    def set(s,t):
        p=pose(t); s.root.rotation_mode='XYZ'; s.root.rotation_euler=s.rot(p).to_euler(); s.root.location=s.pv+Vector((-0.012*p['roll'],-0.75*p['lean'],-0.28*p['lean']+0.05*p['br'])); s.body.scale=(1+0.012*p['br'],1+0.015*p['br'],1+0.018*p['br'])
        for o,e in zip(s.eyes,s.er): o.rotation_euler=(Matrix.Rotation(math.radians(p['ey']),3,'Z')@e).to_euler()
        for l,e in zip(s.lights,s.E): l.data.energy=max(0.01,e*p['op'])
        for i,o in enumerate(s.lids):
            up=1 if i%2==0 else -1; sg=-1 if i<2 else 1; an=math.radians((58.0 if up>0 else 46.0)*p['op']-5*(1-p['op'])); o.rotation_euler=Euler((-up*an,-sg*math.radians(13 if up>0 else 4),0),'XYZ')
        # the fur drags behind the head, and a slow wind goes through it
        A=np.array(s.rot(p)); B=np.array(s.rot(pose(t-0.11))); k=(np.linspace(0,1,7)**1.6)[None,:,None].astype(np.float32)
        for o,P0,bd in s.F:
            r=P0[:,:1]; q=P0-r; w=np.sin(2.6*t+r[...,0]*1.9+r[...,2]*1.3)*0.035+np.sin(5.3*t+r[...,2]*3.1)*0.012; off=np.zeros_like(q); off[...,0]=w; off[...,2]=0.4*w
            if not bd:
                c=(r-np.array(s.pv,np.float32))[:,0]; d=(c@B.T-c@A.T)@A; ln=np.linalg.norm(d,axis=1,keepdims=True); d=d*np.minimum(1,0.34/np.maximum(ln,1e-6))*0.9; off=off+d[:,None]
            P_=q+off*k; l0=np.linalg.norm(q[:,1:]-q[:,:-1],axis=2,keepdims=True); d_=P_[:,1:]-P_[:,:-1]; d_=d_/np.maximum(np.linalg.norm(d_,axis=2,keepdims=True),1e-6)*l0; P_=np.concatenate([r,r+np.cumsum(d_,1)],1)
            o.data.attributes['position'].data.foreach_set('vector',P_.astype(np.float32).reshape(-1)); o.data.update_tag()
        return p
def wires():
    M=mats(); W=a_scene.W
    for a,b,g in(((-W+.1,3.0,4.9),(W-.1,4.2,5.0),0.30),((-W+.1,8.6,3.55),(W-.1,6.6,3.75),0.25)): wire(M,a,b,g,0.010)
def extra():
    light('AREA',(-2.6,6.6,4.6),arg('bk',230),'#ffb070',1.6,(0,11.2,5.2),spec=True); light('AREA',(3.2,13.4,8.2),arg('br',420),'#a8ccff',1.6,(0.4,11.6,6.4)); light('AREA',(-3.2,13.2,8.0),arg('br',420)*0.8,'#a8ccff',1.6,(-0.4,11.6,6.2))
def cam(): return camera(CAM['loc'],(CAM['loc'][0],CAM['loc'][1]+1,CAM['loc'][2]),CAM['lens'],shifty=CAM['shift'])
if __name__=='__main__':
    m=sys.argv[1]; reset(); t0=time.time(); W=arg('W',1080); H=W*16//9; sp=arg('spp',12)
    if m in('look','plate'):
        a_scene.build(1.0,'set'); wires(); a_scene.lights(); [D.objects.remove(o) for o in list(D.objects) if o.type=='LIGHT' and abs(o.data.energy-33)<1e-3]
        if m=='plate':
            k0=set(D.objects); b=Beast(0.25); b.set(1.3); extra(); [setattr(o,'visible_camera',False) for o in set(D.objects)-k0]
        if m=='look': b=Beast(arg('n',0.3)); b.set(arg('t',1.3)); extra()
        cam(); s=setup(W,H,sp,bounces=3); fast(s,sp,'ACCURATE' if m=='plate' else 'FAST'); a_scene.haze(); render_exr(arg('out',f'beast_city/{m}.exr'))
        if m=='look': import figures_finish as a_comp; a_comp.comp(f'beast_city/look.exr','beast_city/look.jpg',(0.5,0.235),0.33)
    if m=='beast':
        b=Beast(arg('n',0.7)); a_scene.lights(); extra(); cam(); s=setup(W,H,sp,bounces=2); fast(s,sp); r=s.render; r.use_border=True; r.border_min_x=0; r.border_max_x=1; r.border_min_y=arg('y0',0.3); r.border_max_y=1
        F=arg('F','all'); 
        for i in(range(arg('a',0),N,arg('step',1)) if F=='all' else [int(x) for x in str(F).split(',')]):
            p=f'beast_city/b_{i:03d}.exr'
            if F=='all' and os.path.exists(p): continue
            b.set(i/FPS); render_exr(p)
    print('T',round(time.time()-t0))
