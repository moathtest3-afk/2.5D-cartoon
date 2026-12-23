from iraq import *; import kid, beast, cat
def TR(x,y,z,a): return Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')
W=1.72; SD=0.56
def moon_png(p):
    import cv2
    r=np.random.default_rng(11); n=1024; y,x=np.mgrid[0:n,0:n]/n*2-1; rr=np.hypot(x,y); f=np.zeros((n,n),np.float32)
    for o in range(6): k=2**(o+2); f+=cv2.resize(r.random((k,k)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)*0.55**o
    f=(f-f.min())/(f.max()-f.min()); m=0.78+0.34*np.clip((f-0.42)*2.2,-0.6,0.6)
    for i in range(70):
        cx,cy=r.uniform(-0.8,0.8,2); q=r.uniform(0.015,0.085); d=np.hypot(x-cx,y-cy)/q; m+=0.10*np.exp(-((d-1)/0.16)**2)-0.07*np.exp(-(d/0.8)**4)
    m*=np.sqrt(np.clip(1-rr**2*0.55,0,1)); a=np.clip((1-rr)*n/3,0,1); im=np.dstack([m*1.0,m*0.965,m*0.86,a]); cv2.imwrite(p,(np.clip(im,0,1)*255).astype(np.uint8))
def build(fur=1.0,parts='set wires hero cat beast hand'):
    M=mats(); L=TR(-W,2.0,0,math.pi/2); R=TR(W,11.0,0,-math.pi/2); rx=lambda y:11.0-y
    lx=lambda y:y-2.0
    if 'set' in parts:
        dl=door(M,L,lx(3.75),0.98,1.98); w1=small_window(M,L,lx(5.05),1.12,seed=1,lit=3.4); d2=door(M,L,lx(7.9)); w2=small_window(M,L,lx(6.6),1.15,seed=2,lit=3.0); w0=small_window(M,L,lx(2.75),1.15,seed=0,lit=3.2)
        wall(M,L,9.0,4.95,[dl,w0,w1,w2,d2],deco=[(2.28,2.36,0.03,True),(2.36,2.45,0.035,False)],seed=1)
        shanasheel(M,L@Matrix.Translation((lx(2.55),0,2.70)),2.35,2.05,SD,4,lit=3.6,seed=1); shanasheel(M,L@Matrix.Translation((lx(5.6),0,2.48)),2.4,1.95,SD,4,lit=3.2,seed=2,wd='darkwood')
        dr=door(M,R,rx(5.15)); w3=small_window(M,R,rx(4.0),1.15,seed=3,lit=3.2); w4=small_window(M,R,rx(6.7),1.15,seed=4,lit=3.4); w5=small_window(M,R,rx(8.6),1.2,seed=5,lit=2.6); w6=small_window(M,R,rx(2.9),1.2,seed=2,lit=3.0)
        wall(M,R,9.0,4.6,[dr,w3,w4,w5,w6],deco=[(2.28,2.36,0.03,True),(2.36,2.45,0.035,False)],seed=2)
        shanasheel(M,R@Matrix.Translation((rx(5.75),0,2.42)),2.5,2.0,SD,5,lit=3.5,seed=3); shanasheel(M,R@Matrix.Translation((rx(9.0),0,2.62)),2.3,1.95,SD,4,lit=3.0,seed=4,wd='darkwood')
        paving(M,-2.0,-3.0,2.0,14.0,0.27,seed=3,water=-0.008)
        sign(M,L,'چايخانة',lx(5.05),2.02,0.92,0.32); sign(M,R,'عطّار',rx(4.0),2.03,0.72,0.30,bg='#6b2a1c')
        bulb_lamp(M,L,lx(4.55),2.20,0.46,16); bulb_lamp(M,R,rx(6.0),2.12,0.46,13); bulb_lamp(M,L,lx(8.6),2.2,0.4,8)
    if 'wires' in parts:
        for a,b,s in (((-W+.1,3.2,4.9),(W-.1,4.4,4.55),0.42),((-W+.1,5.4,4.9),(W-.1,3.4,4.6),0.34),((-W+.1,7.4,4.6),(W-.1,8.0,4.6),0.3),((-W+.1,8.6,4.2),(W-.1,6.6,4.3),0.25)): wire(M,a,b,s,0.010)
    if 'set' in parts:
        jar(M,(-1.42,2.62,0),0.98); jar(M,(-1.28,3.02,0),0.60,rot=1); jar(M,(1.40,4.62,0),0.92); jar(M,(-1.42,6.05,0),0.85)
        gltf('wooden_crate_01',0.95,(1.36,3.02,0.01),(0,0,1.45)); gltf('wicker_basket_01',1.2,(1.36,3.02,0.35),(0,0,1.2)); gltf('brass_pot_01',1.0,(-1.36,4.62,0),(0,0,0.4)); gltf('planter_pot_clay',1.3,(1.34,3.72,0),(0,0,0.4)); gltf('brass_vase_01',0.9,(1.42,2.62,0.0),(0,0,0.4))
    # the hero, the cat, the thing
    if 'hero' in parts: K=kid.mats('uneasy'); root,hd=kid.standing(K,lantern_power=arg('lp',15.0),headrot=(0.02,0.045,math.radians(9)),flame=70); root.location=(-0.03,0,0.0); root.rotation_euler=(0,0,math.radians(-6))
    if 'cat' in parts: cat.build((0.56,0.42,0.0),math.radians(-14),1.12)
    if 'beast' in parts: beast.build((0.08,11.7,6.15),n=fur)
    if 'hand' in parts:
        B={'hide':D.materials['hide'],'claw':D.materials['claw']}
        # long fingers over the roof edge on the right and round the shanasheel on the left
        # its hand rests on the near roof on the right: four fingers hang over the cornice
        yf,zc=3.02,4.52; ks=[1.13,1.325,1.515,1.70]; tl=[0.56,0.78,0.72,0.52]
        beast.claw_hand(B,[(k*0.55+1.0,4.55,zc+0.62) for k in ks],[((k+0.02,yf+0.62,zc+0.46),(k,yf+0.02,zc+0.30),(k-0.012,yf-0.10,zc-tl[i]*0.52),(k-0.006,yf+0.05,zc-tl[i]*0.88)) for i,k in enumerate(ks)],th=0.086)
        beast.fur('hb',(1.62,4.55,zc+0.60),(0.62,0.95,0.30),5000,0.34,D.materials['fur'],lambda q:q[:,1]>-0.55,0.5,9,0.5,width=0.006)
        for i,k in enumerate(ks): beast.fur('hf',(k+0.01,yf+0.42,zc+0.42),(0.080,0.40,0.080),1500,0.12,D.materials['fur'],lambda q:q[:,2]>-0.2,0.5,20+i,0.5,width=0.005,flow=(0,-0.8,0))
        tube('arm',catmull([(1.62,4.6,zc+0.52),(2.2,7.0,5.6),(2.6,10.5,5.2)],12),[0.36]*12+[0.5]*13,B['hide'],20)
    moon_png(f'{HERE}/tex/moon.png')
    return M
def haze_png(p):
    import cv2
    g=np.random.default_rng(4); n=512; f=np.zeros((n,n*2),np.float32)
    for o in range(6): k=2**(o+1); f+=cv2.resize(g.random((k,k*4)).astype(np.float32),(n*2,n),interpolation=cv2.INTER_CUBIC)*0.6**o
    f=(f-f.min())/(f.max()-f.min()); cv2.imwrite(p,(f*255).astype(np.uint8))
def haze():
    """lit mist as thin emissive sheets inside the scene, so edges and lens blur stay right"""
    p=f'{HERE}/tex/haze.png'; haze_png(p); g=np.random.default_rng(2)
    for i,(y,a,top,bright) in enumerate(((2.3,0.050,2.6,1.0),(3.4,0.075,3.0,1.0),(4.6,0.095,3.4,1.0),(5.9,0.11,3.9,1.05),(7.2,0.13,4.4,1.1),(8.6,0.15,4.9,1.15),(10.0,0.17,5.2,1.25))):
        m=D.materials.new('haze'); m.use_nodes=True; n,l=nodes(m); n.clear(); uv=n.new('ShaderNodeUVMap'); uv.uv_map='uv'; mp=n.new('ShaderNodeMapping'); mp.inputs[1].default_value=(g.random(),g.random(),0); mp.inputs[3].default_value=(0.55,0.35,1); t=n.new('ShaderNodeTexImage'); t.image=img(p,True); sx=n.new('ShaderNodeSeparateXYZ'); l.new(uv.outputs[0],mp.inputs[0]); l.new(mp.outputs[0],t.inputs[0]); l.new(uv.outputs[0],sx.inputs[0])
        r=n.new('ShaderNodeValToRGB'); e=r.color_ramp; H=12.0; e.elements[0].position=0.0; e.elements[0].color=(1.15,1.15,1.15,1); e.elements[1].position=1.0; e.elements[1].color=(0.05,)*3+(1,); e.elements.new(top/H*0.55).color=(0.85,)*3+(1,); e.elements.new(top/H*1.35).color=(0.30,)*3+(1,)
        c=n.new('ShaderNodeValToRGB'); q=c.color_ramp; q.elements[0].position=0.05; q.elements[0].color=(0.55,0.235,0.075,1); q.elements[1].position=0.62; q.elements[1].color=(0.10,0.19,0.27,1); q.elements.new(0.14).color=(0.36,0.19,0.10,1); q.elements.new(0.26).color=(0.055,0.105,0.165,1)
        mr=n.new('ShaderNodeMapRange'); mr.inputs[3].default_value=0.45; mr.inputs[4].default_value=1.55; m1=n.new('ShaderNodeMath'); m1.operation='MULTIPLY'; m2=n.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=a*arg('haze',1.0); m2.use_clamp=True
        em=n.new('ShaderNodeEmission'); em.inputs[1].default_value=bright; tr=n.new('ShaderNodeBsdfTransparent'); mx=n.new('ShaderNodeMixShader'); o=n.new('ShaderNodeOutputMaterial')
        l.new(sx.outputs[1],r.inputs[0]); l.new(sx.outputs[1],c.inputs[0]); l.new(t.outputs[0],mr.inputs[0]); l.new(mr.outputs[0],m1.inputs[0]); l.new(r.outputs[0],m1.inputs[1]); l.new(m1.outputs[0],m2.inputs[0]); l.new(c.outputs[0],em.inputs[0]); l.new(m2.outputs[0],mx.inputs[0]); l.new(tr.outputs[0],mx.inputs[1]); l.new(em.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0])
        k=quad('haze',-9,-0.3,9,11.7,m,Matrix.Translation((0,y,0)),0); k.visible_shadow=False; k.visible_diffuse=False; k.visible_glossy=False
def lights():
    world('moonlit_golf',arg('w',1.5),tint='#5a8ae0',cam=None)
    light('SUN',(0,10,8),arg('sun',3.2),'#a9cdff',0.05,rot=(math.radians(-58),0,math.radians(-10)))          # moon, from behind and high
    light('AREA',(0,13.2,7.6),arg('back',900),'#9cc6ff',3.2,(0,2,1.2),name='haze')                              # sky glow pouring down the alley
    light('AREA',(-0.95,-1.25,0.75),arg('key',33),'#ffc891',0.95,(0,0,0.95),spec=False)                         # lantern bounce on the face
    light('AREA',(1.5,-1.9,1.9),arg('fill',20),'#a9c0ff',1.4,(0,0,0.7),spec=False)                             # cool fill
    light('AREA',(0.75,1.75,2.0),arg('rim',46),'#b9d6ff',0.7,(0.0,0.1,1.0))                                     # hair and shoulder rim
    light('AREA',(0.2,0.4,3.9),16,'#ffcf9a',0.8,(1.42,3.0,4.3),spec=False)
    light('AREA',(0,8.9,4.5),60,'#ffe29a',1.2,(0,11,5.9),spec=False)
    light('POINT',(0,5.5,1.7),30,'#ffab5e',0.5); light('POINT',(0,8.5,1.7),30,'#ff9f55',0.6)
if __name__=='__main__':
    reset(); t=time.time(); build(arg('fur',0.5)); print('built',round(time.time()-t,1),len(D.objects)); lights()
    camera((0.0,-3.45,0.50),(0,0,0.50),39,shifty=0.285,fstop=arg('f',1.75),focus=(0,-0.2,0.9)); s=setup(arg('W',405),arg('H',720),arg('spp',24),); s.render.film_transparent=True; haze()
    render_exr(arg('out','out/a.exr'))
