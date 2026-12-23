"""Layered film pipeline for the figures style: the street once, everything that moves on its own layer.
   python film.py plate|geo|beast|hand|kid|cat ..."""
from iraq import *; import kid, beast, cat; import figures_scene as a_scene
FPS=24; N=110; LENS=39.0; PL=dict(loc=(-0.005,-3.45,0.515),lens=35.0,shift=0.25,W=1296,H=2304)
sm=lambda a,b,t: float(np.clip((t-a)/(b-a),0,1)**2*(3-2*np.clip((t-a)/(b-a),0,1)))
def cam_at(t):
    """slow push in with a breath of handheld"""
    s=sm(-0.4,4.1,t); x=-0.05+0.09*s+0.006*math.sin(1.95*t+0.5)+0.003*math.sin(5.2*t); y=-3.72+0.54*s; z=0.50+0.03*s+0.004*math.sin(2.6*t+1.3); sh=0.270+0.031*s+0.0012*math.sin(3.4*t+2); return (x,y,z,sh)
def setcam(loc,lens,shift): return camera(tuple(loc),(loc[0],loc[1]+1,loc[2]),lens,shifty=shift)
def hide(objs):
    for o in objs: o.visible_camera=False
def fast(s,spp,pre='FAST'):
    s.cycles.samples=spp; s.cycles.adaptive_min_samples=min(8,spp); s.cycles.denoising_prefilter=pre; s.cycles.denoising_quality='FAST' if pre=='FAST' else 'HIGH'; s.render.film_transparent=True
if __name__=='__main__':
    m=sys.argv[1]; reset(); t0=time.time()
    if m=='plate':
        b=arg('beast',0); a_scene.build(1.0,'set'); k0=set(D.objects); a_scene.build(0.5,'hero'+(' beast hand' if b else '')); hide(set(D.objects)-k0); a_scene.lights(); setcam(PL['loc'],PL['lens'],PL['shift']); s=setup(PL['W'],PL['H'],arg('spp',10),bounces=2); fast(s,arg('spp',10)); a_scene.haze(); print('built',round(time.time()-t0,1)); render_exr(f'film/plate{b}.exr')
    if m=='geo':                                       # one clean ray per pixel: where every point of the street is
        a_scene.build(1.0,'set'); setcam(PL['loc'],PL['lens'],PL['shift']); s=setup(PL['W'],PL['H'],1,bounces=0,denoise=False); s.cycles.use_adaptive_sampling=False; s.cycles.filter_width=0.01; s.render.film_transparent=True; s.view_layers[0].use_pass_position=True; world(color='#000000',strength=0); render_exr('film/geo.exr')
def beast_state(op,gr): return f'film/beast_{int(op*100):03d}_{int(gr*100):03d}.exr'
BST=[(0,0),(0.3,0),(0.65,0),(1,0),(1,0.3),(1,0.65),(1,1)]
def hand_pose(B,H,press,rise):
    """four fingers come down over the cornice one after another"""
    yf,zc=3.02,4.52; ks=[1.13,1.325,1.515,1.70]; tl=[0.56,0.78,0.72,0.52]; q_=1-rise; dz=Vector((0.26*q_,0.5*q_,-1.25*q_)); dp=dz+Vector((0.42*q_,0.35*q_,0)); W_=[];T_=[]
    for i,k in enumerate(ks):
        pv=Vector((k,yf+0.62,zc+0.46)); R_=Matrix.Rotation(-math.radians(66)*(1-press[i]),3,'X'); f=lambda p:tuple(R_@(Vector(p)-pv)+pv+dz); W_.append(tuple(Vector((k*0.55+1.0,4.55,zc+0.62))+dp)); T_.append((tuple(Vector((k+0.02,yf+0.62,zc+0.46))+dz),f((k,yf+0.02,zc+0.30)),f((k-0.012,yf-0.10,zc-tl[i]*0.52)),f((k-0.006,yf+0.05,zc-tl[i]*0.88))))
    beast.claw_hand(B,W_,T_,th=0.086); beast.fur('hb',tuple(Vector((1.62,4.55,zc+0.60))+dp),(0.62,0.95,0.30),5000,0.34,H,lambda q:q[:,1]>-0.55,0.5,9,0.5,width=0.006)
    box('pm',(0.84,1.5,0.80),B['hide'],0.12,loc=tuple(Vector((1.70,4.55,zc+0.36))+dp))      # the flesh of the palm, so no sky shows under it
    for i,k in enumerate(ks): beast.fur('hf',tuple(Vector((k+0.01,yf+0.42,zc+0.42))+dz),(0.080,0.40,0.080),1500,0.12,H,lambda q:q[:,2]>-0.2,0.5,20+i,0.5,width=0.005,flow=(0,-0.8,0))
    tube('arm',catmull([tuple(Vector((1.62,4.6,zc+0.52))+dp),(2.2,7.0,5.6),(2.6,10.5,5.2)],12),[0.36]*12+[0.5]*13,B['hide'],20)
HT=[2.292,2.375,2.458,2.542,2.625,2.708]                # the drawings of the hand
def hand_at(t):
    e=lambda a,b:sm(a,b,t); return [e(2.40+0.055*i,2.49+0.055*i) for i in(0,1,2,3)],e(2.24,2.46)
if __name__=='__main__':
    MID=(PL['loc'],LENS,0.2875)
    if m=='beast':
        tt=time.time()
        for op,gr in BST:
            reset(); beast.build((0.08,11.7,6.15),n=0.6,open_=op,grin=gr); a_scene.lights(); setcam(*MID); s=setup(540,960,arg('spp',6),bounces=2); fast(s,arg('spp',6)); r=s.render; r.use_border=True; r.border_min_x=0.12; r.border_max_x=0.92; r.border_min_y=0.38; r.border_max_y=0.88; render_exr(beast_state(op,gr))
        print('LAYER beast',round(time.time()-tt,1))
    if m=='hand':
        tt=time.time()
        for i,t in enumerate(HT):
            reset(); MM=mats(); k0=set(D.objects); shanasheel(MM,a_scene.TR(a_scene.W,11.0,0,-math.pi/2)@Matrix.Translation((11.0-5.75,0,2.42)),2.5,2.0,a_scene.SD,5,lit=0,seed=3); box('wl',(0.5,9,4.6),MM['mortar'],0,loc=(a_scene.W+0.25,6.5,2.3)); box('w2',(0.62,2.50,2.02),MM['mortar'],0,loc=(1.47,4.51,3.42)); box('w3',(0.70,9,3.0),MM['mortar'],0,loc=(a_scene.W+0.10,6.5,1.5))
            house=set(D.objects)-k0
            B,H=beast.materials(); hand_pose(B,H,*hand_at(t)); a_scene.lights(); setcam(*MID); s=setup(1080,1920,arg('spp',6),bounces=2); fast(s,arg('spp',6)); r=s.render; r.use_border=True; r.border_min_x=0.55; r.border_max_x=1.0; r.border_min_y=0.52; r.border_max_y=1.0; 
            for L_ in 'bf':
                for o in house: o.is_holdout=True; o.hide_render=L_=='b'      # f: the roof hides whatever is behind it
                render_exr(f'film/hand_{L_}{i}.exr')
        print('LAYER hand',round(time.time()-tt,1))
def dry(M):
    """no light scattering under the skin: same look at this size, less work"""
    for k in('skin','face'):
        i=P(M[k]).inputs['Subsurface Weight']
        for l in list(i.links): M[k].node_tree.links.remove(l)
        i.default_value=0
def fit_border(s,cam,objs,pad=0.012):
    """render only the box the figure sits in"""
    C.view_layer.update(); o=cam.data; k=o.lens/36; X=[];Y=[]; cx,cy,cz=cam.location
    for q in objs:
        if q.type!='MESH': continue
        M_=q.matrix_world
        for c in q.bound_box: p=M_@Vector(c); d=max(0.2,p.y-cy); X.append(0.5+(p.x-cx)/d*k*H_W); Y.append(0.5+(p.z-cz)/d*k-o.shift_y)
    r=s.render; r.use_border=True; r.border_min_x=max(0,min(X)-pad); r.border_max_x=min(1,max(X)+pad); r.border_min_y=max(0,min(Y)-pad*0.6); r.border_max_y=min(1,max(Y)+pad*0.6); return r.border_max_x>r.border_min_x+0.01 and r.border_max_y>r.border_min_y+0.01
H_W=16/9
CT0,CT1=0.50,1.86                                       # the cat's run
def cat_at(t):
    u=(t-CT0)/(CT1-CT0); P_=catmull([(1.10,5.4,0),(0.98,4.2,0),(0.74,2.5,0),(0.60,0.9,0),(0.60,-0.55,0),(0.78,-1.7,0),(1.10,-2.75,0)],20); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]); s=u*L[-1]; p=np.array([np.interp(s,L,P_[:,k]) for k in range(3)]); q=np.array([np.interp(min(s+0.1,L[-1]),L,P_[:,k]) for k in range(3)])-np.array([np.interp(max(0,s-0.1),L,P_[:,k]) for k in range(3)]); return p,math.atan2(q[0],-q[1]),(s/1.35)%1
if __name__=='__main__':
    SP=arg('spp',4)
    if m=='kid':
        import act; boy=act.Boy(); dry(boy.M); a_scene.lights(); cam=setcam(cam_at(0)[:3],LENS,cam_at(0)[3]); s=setup(1080,1920,SP,bounces=2); fast(s,SP); s.render.use_persistent_data=True; key_=[o for o in D.objects if o.type=='LIGHT' and abs(o.data.energy-33)<1e-3][0]; tt=time.time(); st=arg('step',2)
        want=[int(x) for x in arg('F','').split(',')] if arg('F','') else range(0,N,st)
        for i in want:
            t=i/FPS; x,y,z,sh=cam_at(t); cam.location=(x,y,z); cam.data.shift_y=sh; p=boy.pose(t,i//2); key_.data.energy=33*(0.04+0.96*max(0,p['fl'])); fit_border(s,cam,[o for o in D.objects if o.type=='MESH']); render_exr(f'film/kid_{i:03d}.exr')
        print('LAYER kid',len(list(want)),round(time.time()-tt,1))
    if m=='cat':
        a_scene.lights(); cam=setcam(cam_at(0)[:3],LENS,cam_at(0)[3]); s=setup(1080,1920,SP,bounces=2); fast(s,SP); tt=time.time(); n=0
        for i in range(N):
            t=i/FPS
            if not CT0<=t<=CT1: continue
            x,y,z,sh=cam_at(t); cam.location=(x,y,z); cam.data.shift_y=sh; p,yaw,ph=cat_at(t); b=set(D.objects); cat.build(tuple(p),yaw,1.12,phase=ph); new=[o for o in set(D.objects)-b]
            if fit_border(s,cam,new): render_exr(f'film/cat_{i:03d}.exr'); n+=1
            for o in new:
                me=o.data; D.objects.remove(o)
                if me is not None: D.meshes.remove(me)
        print('LAYER cat',n,round(time.time()-tt,1))
