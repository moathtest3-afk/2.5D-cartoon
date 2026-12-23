# افتتاحية «بمدينتنا»: الكاميرا تبدي قريبة من الشخصية وتبتعد وتصعد والمدينة كلها تبين (Cycles).
# python3 x/blender/city.py <ground|food|robo|house|million> [فريمات]   -> <المشروع>/op/%05d.png     RES=720 SMP=10 OUT=مجلد/
import sys, os, json, subprocess, math, random
A='/root/c25d'; K=sys.argv[1]; N=int(os.environ.get('N','36')); fr=[int(a) for a in sys.argv[2].split(',')] if len(sys.argv)>2 else range(N)
sys.path.insert(0,A+'/blender/props'); sys.path.insert(0,'/root/2.5D/blender/props')
for p in ('house','robo','food','ground'): sys.path.insert(0,f'{A}/{p}/blender')
import bpy; from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); import houses as h, giant, sham, robo as rb
sc=bpy.context.scene; O=bpy.data.objects; m=h.mat; pi=math.pi; R=random.Random({'ground':3,'food':5,'robo':7,'house':11,'million':13}[K])
if K=='ground': giant.build()
if K=='food': sham.build(1)
if K=='robo': rb.build(); h.cur=[]; h.build()
if K=='house': h.build()
if K=='million': sham.build(1); h.cur=[]; h.build()
for o in list(O): o.hide_render=True
h.cur=[]
def cp(n,x=0,y=0,z=0,s=1,rz=0):
    o=O[n].copy(); o.hide_render=False; sc.collection.objects.link(o); M=O[n].matrix_basis.copy(); o.location=(x+(M.translation.x*math.cos(rz)-M.translation.y*math.sin(rz))*s,y+(M.translation.x*math.sin(rz)+M.translation.y*math.cos(rz))*s,z+M.translation.z*s); o.scale=(s,)*3; o.rotation_euler=(0,0,rz); return o
def tree(x,y,s=1,c='4f8f4a',z=0):
    h.cyl(x,y,z+1.2*s,.16*s,2.4*s,m('7a5230'),10)
    for dx,dy,dz,r in ((0,0,3,1.1),(.7,.2,2.6,.75),(-.7,.1,2.7,.8),(.1,-.5,2.5,.7)): sham.sph(x+dx*s,y+dy*s,z+dz*s,r*s,r*s,r*s,m(c),18)
def palm(x,y,s=1):
    for i in range(7): h.cyl(x+.03*i*s,y,(.35+i*.62)*s,(.2-.01*i)*s,.66*s,m('8a6238' if i%2 else '7a5530'),10,r2=(.23-.01*i)*s)
    for i in range(9):
        a=i/9*2*pi
        for k in range(4): b=h.box(x+.2*s+math.cos(a)*(.45+k*.55)*s,y+math.sin(a)*(.45+k*.55)*s,(4.7-.1*k*k)*s,.62*s,(.42-.07*k)*s,.05*s,m('4e9a48' if i%2 else '62ad52'),.01,a); b.rotation_euler.y=.12+.26*k
def cloud(x,y,z,s):
    for a,b,d in ((0,0,1),(1.1,-.1,.75),(-1.1,-.12,.8),(.4,.45,.7),(-.5,.5,.65),(2,-.3,.45),(-2,-.3,.5)): sham.sph(x+a*s,y,z+b*s*.8,d*s,d*s*.8,d*s*.75,m('fdfcf8'),18)
def hill(x,y,r,c): sham.sph(x,y,-r*.42,r*1.3,r*.7,r,m(c),44)
def pave(x0,x1,y0,y1,cols,step=1.15):
    y=y0; row=0
    while y<y1:
        x=x0+(row%2)*.5
        while x<x1-.05: w=R.uniform(.95,1.45); w=x1-x if x1-x-w<.6 else w; h.box(x+w/2,y+step/2,-.02,w-.07,step-.08,.12,m(R.choice(cols)),.03); x+=w
        y+=step; row+=1
def rope(a,b,w=.05,c='c9a86a'):
    a,b=Vector(a),Vector(b); d=b-a; o=h.cyl(*((a+b)/2),w,d.length,m(c),8); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
def flags(a,b,n=9,sag=.5):
    a,b=Vector(a),Vector(b); P=[a.lerp(b,i/n)-Vector((0,0,sag*math.sin(pi*i/n))) for i in range(n+1)]
    for i in range(n): rope(P[i],P[i+1],.018,'5a3a26'); q=(P[i]+P[i+1])/2; h.box(q.x,q.y,q.z-.3,.5,.03,.55,m(['d8574a','f2e6c8','4f9ad0','f0b03a'][i%4]),.0,math.atan2((b-a).y,(b-a).x))
# ---- الشخصيات: كروت PNG متحركة ----
SP={}; CARDS=[]
def who(name,x,y,z=0,view=0,anim=None,s=1.3,**o):
    ks=[]
    for f in range(0,N,2 if anim else N): k=f'{K}_{name}_{f:02d}'; oo=dict(view=view or .01,blink=False,**o); oo.update(anim(f/24) if anim else {}); SP[k]=[name,oo]; ks.append(k)
    CARDS.append((ks,x,y,z,s,bool(anim)))
def make_cards():
    d=f'{A}/{K}/work/cards'; os.makedirs(d,exist_ok=True); json.dump(SP,open(d+'/s.json','w')); subprocess.run(['node',A+'/x/card.mjs',d,d+'/s.json'],check=True); out=[]
    for ks,x,y,z,s,an in CARDS:
        bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; o.scale=(2.25*.6*s,2.25*s,1); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); im=[bpy.data.images.load(f'{d}/{k}.png') for k in ks]
        mt=bpy.data.materials.new('c'); mt.use_nodes=True; nt=mt.node_tree; nt.nodes.clear(); t=nt.nodes.new('ShaderNodeTexImage'); t.image=im[0]; e=nt.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value=.96; tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader'); ou=nt.nodes.new('ShaderNodeOutputMaterial')
        nt.links.new(t.outputs[0],e.inputs[0]); nt.links.new(t.outputs[1],mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(e.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],ou.inputs[0]); mt.cycles.emission_sampling='NONE'; o.data.materials.append(mt); out.append((o,t,im,x,y,z,s))
    return out
SKY=('ffe3c2','4a94e0'); SUN=(4.0,(1,.87,.7),(.92,0,-.62)); GROUND='c2a878'
wave=lambda t:{'expr':'beam','L':'hang','R':'wave' if int(t*6)%2 else 'up'}
# ================= المدن =================
if K=='ground':
    GROUND='84ad5a'; H=[('st1',-4.4,-1,-.75),('st2',4.5,0,.75),('st3',-4.7,5,-.6),('st1',4.8,6.5,.6),('st2',-4.7,11.5,-.5),('st3',4.8,13,.5)]
    for n,x,y,r in H: cp(n,x,y,0,1.12,r*.6)
    for row,(y0,xs) in enumerate(((2,(-11,11,17.5,-17.5)),(9,(-11.5,11.8,18,-18.5)),(17,(-12,-5.4,1,6.6,12.4,19,-19)),(25,(-16,-9,-2.4,4.4,10.6,17,24,-23)),(34,(-20,-12,-5,2,9,16,24)))):
        for i,x in enumerate(xs): cp(('st1','st2','st3')[(i*2+row)%3],x+R.uniform(-.6,.6),y0+R.uniform(-1.2,1.2),0,1.12+R.uniform(-.06,.14),R.uniform(-.5,.5))
    P=3.62
    for a,b in (((-3.3,-1.6,P),(3.4,-1.0,P)),((-3.6,4.6,P),(3.7,5.6,P)),((-3.6,11,P),(3.7,12.2,P)),((-9.6,2,P),(-5.6,.4,P)),((9.8,2,P),(5.8,.8,P)),((-10,9,P),(-5.9,6,P)),((10.4,9,P),(6,7,P)),((-10.6,17,P),(-6.6,16.8,P)),((-4.2,17,P),(-.2,17,P)),((2.2,17,P),(5.4,17,P)),((8,17,P),(11,17,P)),((-7.8,25,P),(-3.7,25,P)),((-1.2,25,P),(3.2,25,P)),((5.7,25,P),(9.4,25,P)),((-15.8,2,P),(-12.4,2,P)),((16,2,P),(12.4,2,P))): rope(a,b,.06)
    rope((-3.3,-1.9,P+1.7),(3.4,-1.3,P+1.7),.025); flags((-3.6,3.4,7.4),(3.8,4.0,7.4),8); flags((-4,15.4,8),(5,15.8,8),9); flags((-10,8,7.6),(-5,5,7.4),6); flags((10.4,8,7.6),(5.4,6,7.4),6)
    for x,y,s in ((-8,-3.5,1),(8.6,-3,1.1),(-14.5,6,1.3),(15,6,1.2),(-8,14,1.1),(9,14.4,1.2),(-21,14,1.6),(22,13,1.6),(-13,30,1.7),(14,30,1.6),(0,31,1.5),(-26,28,2),(27,28,2)): tree(x,y,s,R.choice(('4f8f4a','5f9c4c','437f44')))
    for i in range(170):
        x,y=R.uniform(-20,20),R.uniform(-12,18)
        for k in range(3): h.cyl(x+R.uniform(-.2,.2),y+R.uniform(-.15,.15),.2,.07,.45,m(R.choice(('5f8f3f','77a84c'))),5,r2=0)
        if i%4==0: sham.sph(x+.1,y,.42,.09,.09,.09,m(R.choice(('ff8fb0','ffd34a','ffffff'))),8)
    for a in ((-34,70,24,'8fb56a'),(2,84,30,'a2bf82'),(38,72,25,'86aa62')): hill(*a)
    who('zero',-.45,-1.35,P+.06,anim=lambda t:{'expr':'beam','L':'up','R':'wave' if int(t*6)%2 else 'up','lean':round(math.sin(t*6)*6)}); who('hammoudi',1.35,-1.22,P+.06,-20,expr='nervous',L='up',R='up'); who('umzero',-1.6,5.0,P+.06,70,expr='smile',L='up',R='up'); who('abuali',1.4,5.35,P+.06,-70,expr='smile',L='up',R='up'); who('zainab',.6,11.8,P+.06,-60,expr='beam',L='up',R='up'); who('jiddo',-2.4,17,P+.06,60,expr='smile',L='up',R='up'); who('mayyar',4,17,P+.06,-60,expr='beam',L='up',R='up'); who('bibi',1,25,P+.06,60,expr='smile',L='up',R='up')
    CAM=((.1,-6.2,5.0),(-.1,-1,5.1),(1.6,-23,15.5),(0,8,3.6),27,25)
if K in ('food','million'):
    GROUND='c8b187'; B=('b1','b2','b3','b4') if K=='food' else ('home',)
    def bl(n,x,y,rz,s=1): 
        cp(n,x,y,0,s,rz)
        if n=='home': cp('home_door',x,y,0,s,rz)
if K=='food':
    pave(-5.2,5.2,-14,40,['b9a184','a8906f','b2977a','bfa98c'])
    for s in (-1,1):
        for i in range(11): bl(B[(i*3+(s>0)*2)%4],s*(7.6+R.uniform(-.15,.2)),-6+i*4.25,-s*pi/2)
        for i in range(6): cp('flamp',s*5.3,-4+i*7,0,1.1)
        for row in range(1,4):
            for i in range(9): bl(B[(i+row)%4],s*(8.2+row*6.6),-2+i*5+R.uniform(-.5,.5),-s*pi/2 if row%2 else s*pi/2)
    for i in range(3): flags((-5.6,3+i*8,8.2),(5.6,3+i*8,8.2),11,.7)
    for i in range(8): bl(B[i%4],-15+i*4.3,46,0,1.1)
    for x,y in ((-11.6,3),(11.8,8),(-11.8,18),(12,22),(-18.5,10),(18.6,14)): palm(x,y,1.25)
    for a in ((-40,86,24,'c9b27a'),(6,96,30,'d3bf8c'),(44,88,26,'bfa870')): hill(*a)
    who('hammoudi',-.5,-1.2,0,anim=lambda t:{'expr':'beam' if t<.9 else 'shock','L':'chin','R':'hang' if t<.9 else 'up'}); L=cp('lafa',-.3,-1.65,.78,.6); L.rotation_euler=(.1,-.25,.3)
    CAM=((.25,-5.6,1.9),(-.1,-1,1.75),(1.8,-22,17.5),(0,11,1.0),27,25)
if K=='robo':
    GROUND='9fb0b8'; SKY=('e6e6e2','4a8fd0'); pave(-6,6,-14,24,['c4ccd0','b4bfc6','cfd6d8','aab7bf'],1.5); cp('tower',0,28,0,1.15)
    for s in (-1,1):
        for i in range(7): cp('home',s*8.4,-5+i*4.3,0,1.35,-s*pi/2); cp('home_door',s*8.4,-5+i*4.3,0,1.35,-s*pi/2)
        for i in range(5): cp('lamp',s*5.9,-3+i*6,0,1.15)
        for i in range(2): cp('spy',s*5.6,1+i*10,0,1.3,s*.5)
        for row in range(1,4):
            for i in range(9): cp('home',s*(8.6+row*6),-3+i*5+R.uniform(-.4,.4),0,1.3+R.uniform(-.1,.2),-s*pi/2); 
    for i in range(9): cp('home',-26+i*6.5,40+R.uniform(0,3),0,1.6)
    for s in (-1,1):
        for z in (3.1,3.6): rope((s*6.4,-8,z),(s*6.4,24,z),.07,'d9782a')
    BOT=[]
    def bot(x,y,rz,s): BOT.append([cp('rbody',x,y,0,s,rz),cp('rhead',x,y,2.0*s,s,rz),x,y,rz]); 
    CAM=((.3,-5.8,1.9),(0,-1,1.8),(2.0,-23,16.5),(0,12,4.2),27,25)
if K=='house':
    GROUND='c0a468'; pave(-3.4,3.4,-14,40,['c9a878','b98f62','c49d6c','ad8558'])
    def home(x,y,s,rz=0): cp('home',x,y,0,s,rz); cp('home_door',x,y,0,s,rz)
    def palace(x,y,s,rz=0,fl=2):
        for n,z in (('p0',0),('p1',3.34))[:max(1,fl)]: cp(n,x,y,z*s,s,rz)
        cp('pdoorL',x,y,0,s,rz); cp('pdoorR',x,y,0,s,rz)
        if fl>2: cp('p2',x,y+.2*s,6.1*s,s,rz); cp('pdome',x,y+.4*s,8.7*s,s,rz)
        elif fl==2: cp('pdome',x,y+.2*s,6.1*s,s*.9,rz)
        for n,dx in (('tw1',-4.3),('tw2',4.3)): cp(n,x+dx*s*math.cos(rz),y+dx*s*math.sin(rz),0,s*(.9 if fl>2 else .72),rz)
    palace(-9.5,17,1.05,-.25,3); palace(11.5,26,1.1,.3,3); palace(-17,34,1.2,0,3); palace(3,44,1.3,0,3)
    for x,y,s,r in ((-5.6,-1.5,1.0,.25),(5.8,.5,.62,-.3),(5.4,4.2,1.5,-.3),(-5.4,4.2,.5,.3),(-6.2,7.4,1.25,.3),(5.8,9.4,.8,-.3),(9.8,3,1.2,-.4),(-10.6,3.6,1.0,.4),(10.6,11,1.7,-.3),(6.2,15,1.1,-.2),(-14.6,8,1.5,.3),(16,7,1.3,-.3),(17.5,16,1.8,-.3),(-19,17,1.4,.3),(-3.8,27,1.3,.1),(3.8,31,1.0,0),(20,30,1.6,0),(-24,26,1.6,.2),(24,40,2,0),(-9,41,1.6,0)): home(x,y,s,r)
    for x,y,s in ((-8.4,-3,1),(8.6,-2,1.1),(-12.5,12,1.3),(13.6,1.5,1.1),(-4.4,12.6,.9),(4.4,20,1),(-21,9,1.4),(21,22,1.6),(-13,25,1.4),(9,36,1.6),(-28,36,2),(29,33,2)): tree(x,y,s)
    for a in ((-38,84,24,'8ab066'),(4,96,30,'9fbd7c'),(42,86,25,'7fa65a')): hill(*a)
    who('zero',-.35,-1.4,0,anim=wave); who('mayyar',2.2,3.6,0,-50,expr='beam',L='hang',R='up'); who('abuali',-2.3,7,0,40,expr='smile',L='hang',R='hang'); who('hammoudi',1.6,10,0,-30,expr='beam',L='up',R='up'); who('bibi',-1.6,14,0,30,expr='smile',L='hang',R='hang')
    CAM=((.2,-5.7,1.8),(-.1,-1,1.7),(2.0,-22,16),(0,12,3.0),27,25)
if K=='million':
    SKY=('ffd9b0','5b8fd6'); SUN=(4.2,(1,.8,.58),(1.0,0,-.75)); GROUND='c49a68'; pave(-4.4,4.4,-14,40,['d0a574','bd9060','c99a68','b48658'])
    for s in (-1,1):
        for i in range(9): bl('home',s*(6.7+R.uniform(-.1,.2)),-6+i*4.6,-s*pi/2,1.45+R.uniform(-.15,.35))
        for i in range(6): cp('lantern',s*4.6,-3+i*6.5,2.9,1.6); h.cyl(s*4.6,-3+i*6.5,1.5,.06,3.0,m('4a3626'),8)
        for row in range(1,4):
            for i in range(8): bl('home',s*(7+row*6.2),-2+i*5.2+R.uniform(-.5,.5),-s*pi/2 if row%2 else 0,1.4+R.uniform(-.2,.6))
    for i in range(3): flags((-4.8,2+i*8,6),(4.8,2+i*8,6),10,.6)
    cp('p0',0,44,0,1.4); cp('p1',0,44,4.7,1.4); cp('pdome',0,44,8.6,1.3); cp('tw1',-6.4,44,0,1.2); cp('tw2',6.4,44,0,1.1)
    for x,y in ((-10.4,2),(10.6,7),(-10.6,17),(10.8,21),(-16.8,9),(17,13),(-5.4,30),(5.6,33)): palm(x,y,1.3)
    for a in ((-40,90,24,'c98f5e'),(6,100,30,'d8a676'),(44,92,26,'bd8456')): hill(*a)
    def num(x,y,n,s=1.0,c='2ff0c0'):       # عدّاد فوگ الراس
        bpy.ops.object.text_add(location=(x,y-.06,3.35*s if s<1.2 else 3.5),rotation=(pi/2,0,0)); t=bpy.context.object; t.data.body=n; t.data.size=.42; t.data.align_x='CENTER'; t.data.align_y='CENTER'; t.data.extrude=.01; t.data.materials.append(m(c,3.0)); h.box(x,y,t.location.z,1.95,.08,.62,m('141a20'),.05); return t
    for w,x,y,v,n in (('mayyar',2.0,3.4,-40,'748,201'),('abuali',-2.1,6.4,40,'412,530'),('umsinan',1.4,9.5,-30,'561,088'),('hammoudi',-1.0,12.5,20,'998,450'),('jiddo',2.4,15,-40,'90,310'),('bibi',-2.4,18,40,'37,905')): who(w,x,y,0,v,expr='smile',L='hang',R='hang'); num(x,y,n)
    who('sinan',-.3,-1.4,0,anim=wave)
    CAM=((.2,-5.7,1.8),(-.1,-1,1.75),(1.9,-21,14.5),(0,12,2.2),27,25)
if K=='robo':
    for x,y,rz,s in ((3.0,2.5,-.5,1.0),(-3.2,7.5,.5,1.05),(2.6,13,-.4,1.1)):
        b=[cp('rbody',x,y,0,s,rz),cp('rhead',x,y,2.0*s,s,rz),cp('rtrack',x,y,0,s,rz)]; BOT.append((b,x,y,rz,s))
    who('zero',-.5,-1.4,0,anim=wave); who('mayyar',-1.8,4,0,30,expr='nervous',L='hang',R='mouth'); who('abuzero',1.2,8,0,-30,expr='bored',L='hang',R='hang'); who('hammoudi',-.8,11,0,20,expr='nervous',L='hang',R='hang'); who('umzero',3.4,17,0,-30,expr='nervous',L='hang',R='hang')
    for a in ((-42,92,24,'9db3b0'),(46,94,26,'93aaa8')): hill(*a)
h.box(0,60,-.35,400,300,.5,m(GROUND),0)
for x,y,z,s in ((-17,52,27,3.6),(15,60,32,4.2),(0,70,40,3.4),(-34,72,36,4.6),(36,70,30,4.4)): cloud(x,y,z,s)
C=make_cards()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; bg.inputs[1].default_value=.9; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs['Z'],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0]); rp.color_ramp.elements[0].color=h.lin(SKY[0]); rp.color_ramp.elements[1].color=h.lin(SKY[1]); rp.color_ramp.elements[1].position=.5
l=bpy.data.lights.new('s','SUN'); l.energy,l.color=SUN[0],SUN[1]; l.angle=.03; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=SUN[2]
cam=bpy.data.cameras.new('c'); cam.clip_end=2000; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
RES=int(os.environ.get('RES','720')); sc.render.engine='CYCLES'; sc.cycles.samples=int(os.environ.get('SMP','10')); sc.cycles.use_denoising=True; sc.cycles.max_bounces=3; sc.cycles.transparent_max_bounces=12; sc.render.use_persistent_data=True; sc.view_settings.view_transform='Standard'; [setattr(q.cycles,'emission_sampling','NONE') for q in bpy.data.materials]; sc.render.resolution_x,sc.render.resolution_y=RES,RES*16//9
OUT=os.environ.get('OUT',f'{A}/{K}/op/'); os.makedirs(OUT,exist_ok=True); p0,l0,p1,l1,f0,f1=CAM; V=Vector
for f in fr:
    t=f/24; u=min(1,f/(N-1)); e=u*u*(3-2*u); e=.35*u+.65*e; pos=V(p0).lerp(V(p1),e); pos.z=p0[2]+(p1[2]-p0[2])*e**1.35; tgt=V(l0).lerp(V(l1),min(1,e*1.05)); cam.lens=f0+(f1-f0)*e; co.location=pos; co.rotation_euler=(tgt-pos).to_track_quat('-Z','Y').to_euler()
    for i,(o,tx,im,x,y,z,s) in enumerate(C): tx.image=im[min(len(im)-1,f//2)] if len(im)>1 else im[0]; o.location=(x,y,z+(1.125-.056)*s+(0 if len(im)>1 else .05*abs(math.sin(t*7+i)))); o.rotation_euler=(pi/2,0,math.atan2(pos.x-x,-(pos.y-y))); 
    if K=='robo':
        for i,(b,x,y,rz,s) in enumerate(BOT[-3:]): b[1].rotation_euler.z=rz+.35*math.sin(t*3+i)
    sc.render.filepath=OUT+'%05d.png'%f; bpy.ops.render.render(write_still=True)
