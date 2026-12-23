"""The chosen hero (iraqi6 q5: embroidered cap, shmagh, waistcoat, sirwal) on the acting rig.
   python hero5.py kid [F=0,24,..]   |   python hero5.py plate beast=0|1"""
from lib import *; import kid, act, cast6 as c6, iraqi6 as q, heroes, face
_robe,_sleeve,_pose=kid.robe,kid.sleeve,act.Boy.pose; CFG=c6.C['q5']; V3=c6.V3
_mats=kid.mats
def mats(*a,**k):
    kid.mats=_mats; M,_=c6.mats('q5'); kid.mats=mats; M['robe']=M['shirt']; c6.SH.update(R=CFG['R'],jaw=CFG['jaw'],sq=CFG['sq'],chin=CFG['chin']); kid.RX,kid.RY,kid.RZ=CFG['R']; return M
def head(M,col=None): e=empty('head'); parent(c6.head(M,CFG),e); return e
_n=[0]
def leg(M,*a,**k):
    _n[0]+=1
    if _n[0]%2: q.sirwal(M,'trs')
    return []
def robe(M,spine,rad,fold=0.05,blow=(0,0,0),**k):
    kid.robe,kid.sleeve=_robe,_sleeve
    try: c6.torso(M,'shirt',0.42,[0.062,0.138,0.148,0.146,0.140],0.02); q.sash(M,'acc'); q.vest(M,'vest',wide=0.26)
    finally: kid.robe,kid.sleeve=robe,sleeve
def sleeve(M,pts,r=(0.054,0.058,0.064,0.070),**k):
    p0=np.array(pts[0],float); s=np.sign(p0[0]); r=(0.054,0.058,0.064,0.070); return _sleeve(M,[p0+V3(-s*0.045,0,0.022),p0+V3(s*0.012,0,-0.012)]+list(pts[1:]),(r[0]*0.62,r[0]*0.92)+r[1:],**k)
def pose(s,t,d=0,facedir='h5'):
    p=_pose(s,t,d,facedir); k=CFG['sc']; s.hd.scale=(k,)*3; s.hd.location=(0,-0.012,0.743+CFG['R'][2]*k); return p
kid.mats,kid.head,kid.leg,kid.robe,kid.sleeve,kid.hair,kid.buttons,act.Boy.pose=mats,head,leg,robe,sleeve,heroes.hair_allawi,(lambda *a,**k:None),pose
if __name__=='__main__':
    import film, figures_scene as a_scene; from film import *
    m=sys.argv[1]; reset(); t0=time.time()
    if m=='kid':
        boy=act.Boy(); dry(boy.M); a_scene.lights(); cam=setcam(cam_at(0)[:3],LENS,cam_at(0)[3]); s=setup(1080,1920,arg('spp',4),bounces=2); fast(s,arg('spp',4)); s.render.use_persistent_data=True; key_=[o for o in D.objects if o.type=='LIGHT' and abs(o.data.energy-33)<1e-3][0]
        for i in ([int(x) for x in arg('F','').split(',')] if arg('F','') else range(0,N,2)):
            t=i/FPS; x,y,z,sh=cam_at(t); cam.location=(x,y,z); cam.data.shift_y=sh; p=boy.pose(t,i//2); key_.data.energy=33*(0.04+0.96*max(0,p['fl'])); fit_border(s,cam,[o for o in D.objects if o.type=='MESH']); render_exr(f'film/kid_{i:03d}.exr')
    if m=='plate':
        b=arg('beast',0); a_scene.build(1.0,'set'); k0=set(D.objects); boy=act.Boy(); boy.pose(1.05,12); 
        if b: a_scene.build(0.5,'beast hand')
        hide(set(D.objects)-k0); a_scene.lights(); setcam(PL['loc'],PL['lens'],PL['shift']); s=setup(PL['W'],PL['H'],10,bounces=2); fast(s,10); a_scene.haze(); render_exr(f'film/plate{b}.exr')
    print('LAYER',m,round(time.time()-t0,1))
