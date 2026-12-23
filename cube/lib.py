# مكتبة عالم المكعبات (بلندر): كل قطعة مجسم بحواف مشطوفة. y لفوك. python3 lib.py -> lib.bin, lib.json, cube.blend
import bpy, bmesh, math, json, struct, random, sys, os
import numpy as np
from mathutils import Matrix, Vector, noise
def lin(h): h=h.lstrip('#'); return [((int(h[i:i+2],16)/255)/12.92 if int(h[i:i+2],16)/255<=.04045 else ((int(h[i:i+2],16)/255+.055)/1.055)**2.4) for i in (0,2,4)]
MT={}; ML=[]
def mat(n,c='#ffffff',rough=.8,metal=0,emis=0,px=0,slot=0,kind=0): MT[n]=len(ML); ML.append((lin(c),rough,metal,emis,px,slot,kind)); return n
for s,n in ((1,'A'),(2,'B'),(3,'C')): mat(n,rough=.75,slot=s); mat(n+'p',rough=.85,px=.16,slot=s); mat(n+'g',rough=.25,slot=s); mat(n+'e',rough=.6,emis=1,slot=s); mat(n+'f',rough=.75,slot=s,kind=3); mat(n+'m',rough=.28,metal=1,slot=s)
mat('dark','#25232b',.55); mat('white','#f0ece4',.6); mat('wood','#8a5a34',.75,px=.2); mat('wood2','#5e3b24',.8,px=.2); mat('plank','#b8834e',.7,px=.2); mat('stone','#8d8c92',.85,px=.2); mat('stone2','#6a6972',.9,px=.22); mat('dirt','#7a5538',.95,px=.25); mat('grass','#6cab3c',.95,px=.26); mat('grass2','#5a9636',.95,px=.26); mat('sand','#e2c98e',.95,px=.14); mat('leaf','#4f9a3a',.9,px=.34); mat('leaf2','#3c7e34',.9,px=.34); mat('snow','#f2f6fb',.8,px=.05)
mat('iron','#3c4048',.42,1,px=.06); mat('steel','#b9c0cb',.25,1); mat('gold','#f2b53a',.24,1); mat('rust','#8a4526',.75,.3,px=.3); mat('red','#d8262c',.3); mat('redg','#e01c24',.16); mat('glass','#d8f2f0',.05,kind=1); mat('gglass','#8fb0a8',.05,kind=1); mat('water','#1f7fa6',.05,kind=2); mat('win','#ffd38a',.4,emis=1); mat('winoff','#26313f',.12); mat('lamp','#ffe2ae',.5,emis=6); mat('cyan','#5ff0ff',.5,emis=3); mat('ered','#ff2a20',.5,emis=4); mat('egrn','#4dff7a',.5,emis=3); mat('paper','#efe3c4',.9); mat('img',rough=.8,kind=3); mat('imge',rough=.8,emis=1,kind=4); mat('imgg',rough=.2,kind=3); mat('imga',rough=1,kind=5); mat('cloth','#c8bfae',.95,px=.08); mat('brick','#a8523c',.9,px=.24); mat('asph','#4b4c55',.9,px=.14); mat('pave','#b7b2a8',.9,px=.16); mat('black','#0b0b0e',.5); mat('fur','#2a2433',.9); mat('bone','#e8dcc0',.5); mat('pink','#f08aa0',.6); mat('cloud','#ffffff',1); mat('skinw','#6f8fa8',.35); mat('belly','#dfe8ec',.45)
MESH={}
class Mb:
    def __init__(s,name): s.name=name; s.P=[]; s.N=[]; s.U=[]; s.M=[]; s.T=Matrix.Identity(4); MESH[name]=s
    def addtri(s,P,N,U,m,T=None):
        A=np.array(s.T@(T or Matrix.Identity(4))); R=A[:3,:3]; P=np.asarray(P,float)@R.T+A[:3,3]; NM=np.linalg.inv(R).T; N=np.asarray(N,float)@NM.T; N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
        s.P.append(P); s.N.append(N); s.U.append(np.asarray(U,float)); n=len(P)//3; s.M.append(np.full(n,MT[m]) if isinstance(m,str) else np.asarray(m)); return s
    def bm(s,b,m,T=None,smooth=True):
        b.normal_update(); bmesh.ops.triangulate(b,faces=b.faces); b.normal_update(); vn={}
        if smooth:
            for v in b.verts:
                n=Vector((0,0,0))
                for f in v.link_faces: n+=f.normal*(f.calc_area()+1e-9)
                vn[v]=n.normalized() if n.length>1e-12 else Vector((0,1,0))
        P=[];N=[]
        for f in b.faces:
            for v in f.verts: P.append(v.co[:]); N.append((vn[v] if smooth else f.normal)[:])
        b.free(); return s.addtri(P,N,np.zeros((len(P),2)),m,T)
    def box(s,c,sz,m,b=.02,r=None,seg=2):
        k=(round(sz[0],4),round(sz[1],4),round(sz[2],4),b,seg)
        if k not in _BC:
            q=bmesh.new(); bmesh.ops.create_cube(q,size=1); bmesh.ops.scale(q,vec=sz,verts=q.verts)
            bb=min(b,min(sz)*.45)
            if bb>.001: bmesh.ops.bevel(q,geom=q.edges[:]+q.verts[:],offset=bb,segments=seg,profile=.6,affect='EDGES',clamp_overlap=True)
            t=Mb('_t'); t.bm(q,'white'); _BC[k]=(t.P[0],t.N[0]); del MESH['_t']
        P,N=_BC[k]; T=Matrix.Translation(c)
        if r: T=T@Matrix.Rotation(r[1],4,'Y')@Matrix.Rotation(r[0],4,'X')@Matrix.Rotation(r[2],4,'Z')
        return s.addtri(P,N,np.zeros((len(P),2)),m,T)
    def cyl(s,c,r,h,m,n=20,b=.02,r2=None,ax='y',rot=None):   # c مركز القاعدة
        q=bmesh.new(); bmesh.ops.create_cone(q,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h)
        if b>0: bmesh.ops.bevel(q,geom=[e for e in q.edges if any(len(f.verts)>4 for f in e.link_faces)],offset=b,segments=2,affect='EDGES',clamp_overlap=True)
        R=Matrix.Rotation(-math.pi/2,4,'X'); T=Matrix.Translation(c)
        if rot: T=T@rot
        elif ax=='x': T=T@Matrix.Rotation(-math.pi/2,4,'Z')
        elif ax=='z': T=T@Matrix.Rotation(math.pi/2,4,'X')
        return s.bm(q,m,T@Matrix.Translation((0,h/2,0))@R)
    def sph(s,c,r,m,sub=3,sc=(1,1,1),amp=0,seed=0,fr=1.6):
        q=bmesh.new(); bmesh.ops.create_icosphere(q,subdivisions=sub,radius=1)
        for v in q.verts:
            k=1+amp*noise.noise(v.co*fr+Vector((seed*3.7,seed,seed*1.3))); v.co=Vector((v.co.x*sc[0],v.co.y*sc[1],v.co.z*sc[2]))*r*k
        return s.bm(q,m,Matrix.Translation(c))
    def quad(s,c,w,h,m,face='z',flip=False):   # صورة: face جهة الوجه
        P=np.array([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)]); U=np.array([(0,0),(1,0),(1,1),(0,1)],float); ix=[0,1,2,0,2,3]
        R={'z':Matrix.Identity(4),'-z':Matrix.Rotation(math.pi,4,'Y'),'x':Matrix.Rotation(math.pi/2,4,'Y'),'-x':Matrix.Rotation(-math.pi/2,4,'Y'),'y':Matrix.Rotation(-math.pi/2,4,'X'),'-y':Matrix.Rotation(math.pi/2,4,'X')}[face]
        return s.addtri(P[ix],np.tile((0,0,1.),(6,1)),U[ix],m,Matrix.Translation(c)@R)
    def prism(s,c,w,h,d,m,ov=0):   # سقف مثلث، الحافة على طول x
        q=bmesh.new(); a=[q.verts.new(v) for v in ((-w/2,0,-d/2),(-w/2,0,d/2),(-w/2,h,0),(w/2,0,-d/2),(w/2,0,d/2),(w/2,h,0))]
        for f in ((0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(3,0,2,5)): q.faces.new([a[i] for i in f])
        bmesh.ops.recalc_face_normals(q,faces=q.faces); return s.bm(q,m,Matrix.Translation(c),False)
_BC={}
def remesh(objs_fn,vox,smooth=6,disp=0,fr=3,seed=0,dec=None):   # نحت بلندر: فوكسل ريمش + تنعيم
    b=bmesh.new(); objs_fn(b); me=bpy.data.meshes.new('t'); b.to_mesh(me); b.free(); o=bpy.data.objects.new('t',me); bpy.context.collection.objects.link(o)
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; sm=o.modifiers.new('s','SMOOTH'); sm.iterations=smooth; sm.factor=.5
    if dec: d=o.modifiers.new('d','DECIMATE'); d.ratio=dec
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); q=bmesh.new(); q.from_mesh(e.to_mesh())
    if disp:
        q.normal_update()
        for v in q.verts: v.co+=v.normal*disp*noise.noise(v.co*fr+Vector((seed,0,0)))
    bpy.data.objects.remove(o); return q
def bsph(b,c,r,sc=(1,1,1),rot=None,sub=3):
    T=Matrix.Translation(c)@(rot or Matrix.Identity(4))@Matrix.Diagonal((*[r*k for k in sc],1)); bmesh.ops.create_icosphere(b,subdivisions=sub,radius=1,matrix=T)
def btube(b,pts,rs,n=12):   # سلسلة كرات متقاربة = طرف عضوي
    for (p,q),(r0,r1) in zip(zip(pts,pts[1:]),zip(rs,rs[1:])):
        p,q=Vector(p),Vector(q); k=max(2,int((q-p).length/(min(r0,r1)*.5)))
        for i in range(k+1): bsph(b,p.lerp(q,i/k),r0+(r1-r0)*i/k,sub=2)
def export(fn='lib.bin',names='lib.json',blend='cube.blend'):
    f=open(fn,'wb'); f.write(struct.pack('i',len(ML)))
    for c,r,me,e,px,sl,k in ML: f.write(struct.pack('7f2i',*c,r,me,e,px,sl,k))
    nm=[k for k in MESH]; f.write(struct.pack('i',len(nm))); info={}
    for k in nm:
        s=MESH[k]; P=np.concatenate(s.P).astype('f4'); N=np.concatenate(s.N).astype('f4'); U=np.concatenate(s.U).astype('f4'); M=np.concatenate(s.M).astype('i4'); f.write(struct.pack('i',len(M))); f.write(P.tobytes()+N.tobytes()+U.tobytes()+M.tobytes()); info[k]=[P.min(0).tolist(),P.max(0).tolist(),len(M)]
        if blend:
            me=bpy.data.meshes.new(k); me.from_pydata([(p[0],-p[2],p[1]) for p in P.tolist()],[],[(i,i+1,i+2) for i in range(0,len(P),3)]); o=bpy.data.objects.new(k,me); bpy.context.collection.objects.link(o)
            for mi in sorted(set(M.tolist())):
                bm_=[n for n,i in MT.items() if i==mi][0]; ma=bpy.data.materials.get(bm_) or bpy.data.materials.new(bm_); ma.diffuse_color=(*ML[mi][0],1); me.materials.append(ma)
            idx={mi:i for i,mi in enumerate(sorted(set(M.tolist())))}; me.polygons.foreach_set('material_index',[idx[i] for i in M.tolist()])
    f.close(); json.dump(info,open(names,'w'))
    if blend: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(blend),compress=True)
    print(len(nm),'meshes',sum(v[2] for v in info.values()),'tris')
# ---------- الشخصيات ----------
def chars():
    h=Mb('head'); h.box((0,.28,0),(.62,.56,.56),'C',.06,seg=3); h.quad((0,.28,.2815),.56,.5,'Cf')
    t=Mb('torso'); t.box((0,.31,0),(.62,.62,.34),'A',.045); t.box((0,.035,0),(.632,.07,.352),'B',.02); t.quad((0,.36,.1715),.52,.44,'Af'); t.quad((0,.36,-.1715),.52,.44,'Af','-z')
    a=Mb('arm'); a.box((0,-.17,0),(.22,.46,.26),'A',.04); a.box((0,-.47,0),(.205,.18,.24),'C',.05)
    a=Mb('armb'); a.box((0,-.10,0),(.22,.3,.26),'A',.04); a.box((0,-.38,0),(.2,.34,.235),'C',.045)
    l=Mb('leg'); l.box((0,-.26,0),(.27,.54,.3),'B',.035); l.box((0,-.56,.03),(.285,.13,.38),'white',.04); l.box((0,-.605,.03),(.295,.05,.39),'dark',.02)
    k=Mb('skirt'); 
    for i in range(5): w=.64+.05*i; k.box((0,.02-.1*i,0),(w,.13,.36+.05*i),'A',.03)
    # شعر زورو: خصل مدببة لكل الجهات
    z=Mb('h_zoro'); z.box((0,.56,-.03),(.66,.12,.58),'A',.04); z.box((0,.36,-.27),(.65,.4,.1),'A',.03); z.box((-.32,.42,-.08),(.06,.26,.36),'A',.02); z.box((.32,.42,-.08),(.06,.26,.36),'A',.02)
    for x,y,zz,sx,sy,r in ((-.24,.68,.14,.2,.3,(.5,0,.6)),(0,.73,.16,.22,.34,(.6,0,.08)),(.24,.67,.14,.2,.28,(.5,0,-.6)),(-.3,.66,-.12,.2,.3,(-.1,0,.95)),(.3,.66,-.12,.2,.3,(-.1,0,-.95)),(-.1,.76,-.08,.22,.32,(-.05,0,.25)),(.14,.75,-.1,.22,.32,(-.1,0,-.3)),(-.16,.62,-.34,.22,.32,(-1.1,0,.3)),(.16,.62,-.34,.22,.32,(-1.1,0,-.3)),(0,.46,-.36,.24,.3,(-1.7,0,0))):
        q=bmesh.new(); bmesh.ops.create_cone(q,cap_ends=True,segments=4,radius1=sx*.75,radius2=sx*.12,depth=sy); bmesh.ops.bevel(q,geom=q.edges[:],offset=.015,segments=1,affect='EDGES'); z.bm(q,'A',Matrix.Translation((x,y,zz))@Matrix.Rotation(r[0],4,'X')@Matrix.Rotation(r[2],4,'Z')@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Rotation(math.pi/4,4,'Z'),False)
    for x in (-.2,-.02,.17): z.box((x,.53,.27),(.15,.13,.07),'A',.02,(0,0,.25))
    q=Mb('h_short'); q.box((0,.57,-.02),(.66,.13,.6),'A',.04); q.box((0,.38,-.28),(.65,.36,.08),'A',.03); q.box((-.32,.45,-.06),(.06,.2,.44),'A',.02); q.box((.32,.45,-.06),(.06,.2,.44),'A',.02); q.box((.08,.64,.1),(.42,.1,.34),'A',.04); q.box((-.16,.52,.28),(.26,.1,.06),'A',.02)
    q=Mb('h_side'); q.box((0,.57,-.02),(.66,.13,.6),'A',.04); q.box((0,.4,-.28),(.65,.34,.08),'A',.03); q.box((.1,.56,.27),(.46,.14,.08),'A',.03,(0,0,-.12)); q.box((-.32,.45,-.06),(.06,.22,.42),'A',.02); q.box((.32,.45,-.06),(.06,.22,.42),'A',.02); q.box((-.12,.66,0),(.36,.1,.46),'A',.04,(0,0,.1))
    q=Mb('h_long'); q.box((0,.57,-.02),(.68,.13,.62),'A',.04); q.box((0,.14,-.29),(.68,.86,.1),'A',.04); q.box((-.34,.2,-.08),(.09,.74,.46),'A',.03); q.box((.34,.2,-.08),(.09,.74,.46),'A',.03); q.box((-.13,.53,.28),(.38,.1,.07),'A',.03,(0,0,.14)); q.box((.22,.54,.28),(.2,.08,.07),'A',.03,(0,0,-.2))
    q=Mb('h_tail'); q.box((0,.57,-.02),(.67,.13,.61),'A',.04); q.box((0,.4,-.28),(.66,.34,.09),'A',.03); q.box((0,.52,.28),(.6,.09,.07),'A',.03); q.box((-.44,.3,-.1),(.2,.46,.22),'A',.05,(0,0,-.25)); q.box((.44,.3,-.1),(.2,.46,.22),'A',.05,(0,0,.25)); q.box((-.36,.47,-.1),(.1,.1,.16),'B',.02); q.box((.36,.47,-.1),(.1,.1,.16),'B',.02); q.box((-.32,.44,0),(.05,.2,.4),'A',.02); q.box((.32,.44,0),(.05,.2,.4),'A',.02)
    q=Mb('h_bald'); q.box((0,.26,-.27),(.65,.2,.09),'A',.03); q.box((-.32,.26,-.08),(.06,.2,.36),'A',.02); q.box((.32,.26,-.08),(.06,.2,.36),'A',.02)
    q=Mb('h_hijab'); q.box((0,.57,-.02),(.7,.13,.64),'A',.05); q.box((0,.24,-.29),(.7,.62,.13),'A',.05); q.box((-.33,.22,.0),(.1,.62,.6),'A',.04); q.box((.33,.22,.0),(.1,.62,.6),'A',.04); q.box((0,.53,.285),(.66,.09,.07),'A',.03); q.box((0,-.04,.02),(.7,.16,.66),'A',.06); q.box((-.1,-.14,.2),(.44,.2,.12),'A',.05,(0,0,.12))
    q=Mb('h_shem'); q.box((0,.58,-.02),(.7,.12,.64),'A',.05); q.box((0,.1,-.31),(.76,.9,.12),'A',.05); q.box((-.35,.3,-.12),(.08,.5,.4),'A',.03); q.box((.35,.3,-.12),(.08,.5,.4),'A',.03); q.box((0,.56,-.01),(.73,.06,.67),'dark',.025); q.box((0,.625,-.01),(.71,.05,.65),'dark',.02)
    q=Mb('h_chef'); q.box((0,.58,0),(.66,.12,.6),'white',.03); q.box((0,.78,0),(.78,.32,.72),'white',.12,seg=3)
    q=Mb('h_hat'); q.box((0,.56,0),(.92,.05,.86),'A',.02); q.box((0,.76,0),(.6,.36,.56),'A',.05); q.box((0,.62,0),(.62,.08,.58),'B',.02)
    q=Mb('h_cap'); q.box((0,.6,-.02),(.68,.2,.62),'A',.07); q.box((0,.53,.38),(.52,.05,.28),'B',.02)
    q=Mb('x_glass'); 
    for x in (-.15,.15):
        for (dx,dy,w,h_) in ((0,.09,.23,.025),(0,-.09,.23,.025),(-.105,0,.025,.2),(.105,0,.025,.2)): q.box((x+dx,.3+dy,.31),(w,h_,.03),'A',.006)
    q.box((0,.32,.31),(.08,.025,.03),'A',.005); q.box((-.31,.33,.12),(.02,.03,.38),'A',.005); q.box((.31,.33,.12),(.02,.03,.38),'A',.005)
    q=Mb('x_stache'); q.box((-.09,.16,.3),(.18,.06,.05),'A',.02,(0,0,.12)); q.box((.09,.16,.3),(.18,.06,.05),'A',.02,(0,0,-.12))
    q=Mb('x_beard'); q.box((0,.04,.26),(.5,.16,.1),'A',.04); q.box((-.28,.14,.2),(.08,.3,.2),'A',.03); q.box((.28,.14,.2),(.08,.3,.2),'A',.03); q.box((0,.165,.3),(.34,.05,.05),'A',.02); q.box((0,-.06,.24),(.32,.12,.1),'A',.04)
    q=Mb('x_scarf'); q.box((0,.0,0),(.52,.13,.46),'A',.05); q.box((.14,-.2,.21),(.14,.36,.06),'A',.02,(0,0,.08)); q.box((.14,-.36,.215),(.15,.05,.065),'B',.01,(0,0,.08))
    q=Mb('x_tie'); q.box((0,.54,.18),(.1,.08,.04),'A',.01); q.box((0,.34,.18),(.12,.36,.03),'A',.012)
    q=Mb('x_apron'); q.box((0,.24,.185),(.5,.5,.03),'A',.012); q.box((0,-.1,.17),(.54,.26,.03),'A',.012)
    q=Mb('x_pack'); q.box((0,.32,-.28),(.46,.5,.24),'A',.07); q.box((0,.24,-.42),(.32,.24,.08),'B',.03); q.box((-.2,.34,.178),(.07,.5,.02),'B',.005); q.box((.2,.34,.178),(.07,.5,.02),'B',.005)
    q=Mb('x_coat'); q.box((0,.14,0),(.67,.94,.38),'A',.04); q.box((0,.18,.192),(.02,.8,.01),'B',.002); q.quad((0,.36,.1925),.52,.44,'Af')
    q=Mb('x_blanket'); q.box((0,.24,0),(1.2,.86,.56),'A',.12,seg=3); q.box((0,-.17,0),(1.26,.09,.62),'B',.03); q.box((0,.62,0),(.66,.14,.52),'A',.06)
    # عيون وخشم 3D ما نحتاج: الوجه مرسوم
# ---------- المدينة ----------
def win(b,x,y,z,w,h,face='z',glow='win'):
    s=1 if face in('z','x') else -1
    if face in('z','-z'):
        b.box((x,y,z),(w,h,.06),glow,.004); b.box((x,y+h/2+.05,z+.03*s),(w+.16,.09,.1),'C',.015); b.box((x,y-h/2-.05,z+.05*s),(w+.22,.09,.16),'C',.015); b.box((x-w/2-.03,y,z+.03*s),(.07,h,.09),'C',.012); b.box((x+w/2+.03,y,z+.03*s),(.07,h,.09),'C',.012); b.box((x,y,z+.03*s),(.045,h,.05),'C',.006); b.box((x,y,z+.03*s),(w,.045,.05),'C',.006)
    else:
        b.box((x,y,z),(.06,h,w),glow,.004); b.box((x+.03*s,y+h/2+.05,z),(.1,.09,w+.16),'C',.015); b.box((x+.05*s,y-h/2-.05,z),(.16,.09,w+.22),'C',.015); b.box((x+.03*s,y,z-w/2-.03),(.09,h,.07),'C',.012); b.box((x+.03*s,y,z+w/2+.03),(.09,h,.07),'C',.012); b.box((x+.03*s,y,z),(.05,h,.045),'C',.006); b.box((x+.03*s,y,z),(.05,.045,w),'C',.006)
def house(n,w,d,fl,glow='win',chim=True,door=True,seed=1):
    R=random.Random(seed); b=Mb(n); H=fl*2.6+.3; b.box((0,.15,0),(w+.2,.3,d+.2),'stone',.03); b.box((0,H/2,0),(w,H,d),'Ap',.03)
    for x in (-w/2,w/2):
        for z in (-d/2,d/2): b.box((x,H/2,z),(.2,H,.2),'C',.03)
    for f in range(1,fl): b.box((0,f*2.6+.3,0),(w+.12,.16,d+.12),'C',.02)
    nx=max(1,int(w/1.7))
    for f in range(fl):
        y=f*2.6+1.75
        for i in range(nx):
            x=(i-(nx-1)/2)*w/nx
            if not(f==0 and door and i==nx//2): win(b,x,y,d/2,.72,1.0,'z',glow)
            win(b,x,y,-d/2,.72,1.0,'-z',glow)
        nz=max(1,int(d/2))
        for i in range(nz):
            z=(i-(nz-1)/2)*d/nz; win(b,w/2,y,z,.72,1.0,'x',glow); win(b,-w/2,y,z,.72,1.0,'-x',glow)
    if door:
        x=(nx//2-(nx-1)/2)*w/nx; b.box((x,1.2,d/2),(1.0,1.9,.12),'wood2',.02); b.box((x,2.22,d/2+.05),(1.24,.14,.2),'C',.02); b.box((x-.56,1.2,d/2+.03),(.12,2.0,.16),'C',.02); b.box((x+.56,1.2,d/2+.03),(.12,2.0,.16),'C',.02); b.box((x+.34,1.15,d/2+.09),(.07,.07,.07),'gold',.02); b.box((x,.12,d/2+.4),(1.3,.24,.6),'stone',.03)
    rh=d*.42; b.prism((0,H,0),w,rh,d,'Ap'); n_=int((d/2+.35)/.42)+1; sl=math.hypot(d/2,rh); an=math.atan2(rh,d/2)
    for s in (-1,1):
        for i in range(n_):
            k=(i+.5)/n_; z=s*(d/2+.32)*(1-k); y=H-.12+(rh+.12)*k; b.box((0,y+.1,z),(w+.6,.13,(sl+.4)/n_*1.18),'Bp',.03,(s*(an-.12),0,0))
    b.box((0,H+rh+.1,0),(w+.64,.2,.28),'B',.05)
    if chim: b.box((w*.28,H+rh*.8,d*.16),(.55,1.5,.55),'brick',.03); b.box((w*.28,H+rh*.8+.78,d*.16),(.7,.16,.7),'stone',.03)
    return b
def town():
    for g,suf in (('win',''),('winoff','_o')):
        house('house1'+suf,4.4,4,1,g,seed=1); house('house2'+suf,4.2,4.2,2,g,seed=2); house('house3'+suf,6,4.6,2,g,seed=3); house('house4'+suf,4,4,3,g,seed=4)
    # محل بمظلة
    b=Mb('shop'); b.box((0,.15,0),(6.2,.3,5.2),'stone',.03); b.box((0,2.2,0),(6,4.2,5),'Ap',.03); b.box((0,4.4,0),(6.3,.3,5.3),'C',.04); b.box((0,4.75,0),(6,.5,5),'Ap',.04); b.box((-.9,1.55,2.5),(3.6,1.9,.08),'win',.01); b.box((1.95,1.3,2.5),(1.1,2.1,.12),'wood2',.02)
    for x in (-2.75,-1.55,-.35,.95): b.box((x,1.55,2.54),(.1,1.95,.1),'C',.02)
    b.box((-.9,.5,2.56),(3.8,.35,.3),'wood',.03)
    for i in range(10): b.box((-2.7+i*.6,2.95,3.1),(.6,.08,1.5),'B' if i%2 else 'white',.015,(.42,0,0)); b.box((-2.7+i*.6,2.6,3.78),(.6,.24,.05),'B' if i%2 else 'white',.015)
    b.box((0,3.75,2.56),(4.4,.8,.12),'C',.03); b.quad((0,3.75,2.63),4.2,.7,'Cf')
    # برج الساعة
    b=Mb('tower'); b.box((0,5.5,0),(3.4,11,3.4),'Ap',.04); b.box((0,.3,0),(3.9,.6,3.9),'stone',.05); b.box((0,2.2,1.7),(1.2,2.6,.14),'wood2',.02)
    for y in (4,7,11): b.box((0,y,0),(3.7,.25,3.7),'C',.04)
    for f,x,z in (('z',0,1.72),('x',1.72,0),('-x',-1.72,0),('-z',0,-1.72)):
        for y in (5.5,): win(b,x*1.0,y,z*1.0,.6,1.2,f)
    b.cyl((0,9,1.7),1.25,.12,'C',28,.03,ax='z'); b.cyl((0,9,1.78),1.08,.08,'white',28,.01,ax='z')
    for i in range(12): a=i*math.pi/6; b.box((.88*math.sin(a),9+.88*math.cos(a),1.88),(.07,.16,.03),'dark',.005,(0,0,-a))
    b.box((0,9.32,1.89),(.09,.66,.03),'dark',.005); b.box((.22,9.12,1.89),(.07,.5,.03),'dark',.005,(0,0,-1.1))
    for i in range(7): k=1-i/7; b.box((0,11.35+i*.55,0),(4*k,.56,4*k),'Bp',.05)
    b.box((0,15.4,0),(.12,1,.12),'gold',.02)
    b=Mb('lamp'); b.box((0,.12,0),(.44,.24,.44),'iron',.04); b.box((0,1.6,0),(.12,3,.12),'iron',.02); b.box((0,3.1,0),(.42,.08,.42),'iron',.02); b.box((0,3.36,0),(.3,.42,.3),'lamp',.02); b.box((0,3.62,0),(.46,.1,.46),'iron',.03); b.box((0,3.74,0),(.2,.14,.2),'iron',.03)
    for i in range(3):
        R=random.Random(i+5); b=Mb(f'tree{i+1}'); h=1.7+i*.5; b.box((0,h/2,0),(.42,h,.42),'wood2',.04)
        for k in range(12):
            y=h+.2+R.random()*1.7; r=1.15-.36*abs(y-h-.8); s=R.uniform(.8,1.25); b.box((R.uniform(-r,r),y,R.uniform(-r,r)),(s,s*.9,s),'Ap',.07)
        b.box((0,h+.9,0),(1.8,1.7,1.8),'Ap',.1)
    b=Mb('bush'); R=random.Random(3)
    for k in range(6): s=R.uniform(.45,.75); b.box((R.uniform(-.4,.4),s*.4,R.uniform(-.3,.3)),(s,s*.85,s),'Ap',.06)
    b=Mb('fence'); 
    for x in (-.9,-.3,.3,.9): b.box((x,.5,0),(.14,1,.1),'A',.03)
    b.box((0,.35,0),(2.4,.1,.07),'A',.02); b.box((0,.75,0),(2.4,.1,.07),'A',.02)
    b=Mb('bench'); b.box((0,.45,0),(1.6,.1,.5),'plank',.02); b.box((0,.8,-.24),(1.6,.4,.08),'plank',.02,(-.15,0,0)); b.box((-.65,.22,0),(.1,.44,.44),'iron',.02); b.box((.65,.22,0),(.1,.44,.44),'iron',.02)
    for i in range(3):
        b=Mb(f'cloud{i+1}'); R=random.Random(i+20)
        for k in range(9): s=R.uniform(1.6,3.4); b.box((R.uniform(-4,4),R.uniform(-.4,.5),R.uniform(-1.5,1.5)),(s*1.5,s*.55,s),'cloud',.12)
    for i in range(3):
        b=Mb(f'rock{i+1}'); R=random.Random(i+40)
        for k in range(5): s=R.uniform(.4,.9); b.box((R.uniform(-.4,.4),s*.3,R.uniform(-.4,.4)),(s,s*.7,s*.9),'Ap',.06,(R.uniform(-.2,.2),R.uniform(0,1.5),0))
    # جبل مدرّج
    for i in range(2):
        b=Mb(f'mount{i+1}'); n=11
        for a in range(-n,n+1):
            for c in range(-n,n+1):
                r=math.hypot(a,c)/n
                if r<1:
                    hh=(1-r)**1.25*20*(1+.55*noise.noise(Vector((a*.23+i*9,c*.23,i))))+1.4*noise.noise(Vector((a*.7,c*.7,i*5))); hh=round(hh/.8)*.8
                    if hh>.4: b.box((a*2,hh/2,c*2),(2,hh,2),'Ap' if hh<13 else 'snow',.06)
    b=Mb('fountain'); b.cyl((0,0,0),2.1,.5,'stone',12,.05); b.cyl((0,.42,0),1.85,.1,'water',12,0); b.cyl((0,0,0),.35,1.5,'stone',10,.04); b.cyl((0,1.4,0),.95,.2,'stone',12,.05)
    b=Mb('mailbox'); b.box((0,.5,0),(.12,1,.12),'wood2',.02); b.box((0,1.1,.05),(.36,.34,.56),'A',.06)
    b=Mb('sign'); b.box((0,.6,0),(.12,1.2,.12),'wood2',.02); b.box((0,1.45,0),(1.9,1.0,.1),'wood',.03); b.quad((0,1.45,.053),1.76,.88,'img')
    b=Mb('board'); b.box((0,0,0),(1,1,.06),'C',.02); b.quad((0,0,.0325),.94,.94,'img')
    b=Mb('screen'); b.box((0,0,0),(1.04,1.04,.08),'dark',.02); b.quad((0,0,.0425),.98,.98,'imge')
    b=Mb('sheet'); b.box((0,0,0),(1,1,.012),'paper',.002); b.quad((0,0,.0075),1,1,'img')
    b=Mb('flat'); b.quad((0,0,0),1,1,'img'); b=Mb('flate'); b.quad((0,0,0),1,1,'imge'); b=Mb('flata'); b.quad((0,0,0),1,1,'imga')
    b=Mb('car'); b.box((0,.55,0),(1.7,.55,3.7),'Ag',.12,seg=3); b.box((0,1.0,-.15),(1.45,.55,1.9),'Ag',.14,seg=3); b.box((0,1.02,-.15),(1.47,.34,1.5),'winoff',.03); b.box((0,1.02,-.15),(1.2,.34,1.93),'winoff',.03)
    for x in (-.82,.82):
        for z in (-1.15,1.15): b.cyl((x-.12 if x>0 else x-.14,.34,z),.36,.26,'dark',16,.04,ax='x'); b.cyl((x-.14 if x>0 else x-.16,.34,z),.2,.3,'steel',10,.02,ax='x')
    for x in (-.6,.6): b.box((x,.62,1.85),(.3,.16,.06),'lamp',.02); b.box((x,.62,-1.85),(.3,.14,.06),'ered',.02)
    b.box((0,.36,1.84),(1.5,.14,.1),'steel',.03); b.box((0,.36,-1.84),(1.5,.14,.1),'steel',.03)
    b=Mb('truck'); b.box((0,1.0,1.7),(2,1.5,1.4),'A',.1); b.box((0,1.35,2.1),(1.7,.6,.7),'winoff',.04); b.box((0,1.5,-.7),(2.1,2.3,3.3),'white',.05); b.box((0,.5,0),(1.8,.25,4.8),'dark',.03)
    for x in (-.95,.95):
        for z in (-1.7,-.7,1.7): b.cyl((x-.14,.42,z),.42,.28,'dark',16,.05,ax='x')
def furn():
    b=Mb('bed'); b.box((0,.22,0),(1.3,.28,2.2),'wood',.03); b.box((0,.44,0),(1.2,.2,2.1),'white',.07); b.box((0,.5,.3),(1.26,.18,1.55),'A',.07); b.box((0,.6,-.8),(.8,.16,.42),'white',.07); b.box((0,.6,-1.12),(1.36,1.1,.1),'wood',.04); b.box((0,.4,1.12),(1.36,.6,.1),'wood',.04)
    b=Mb('bedg'); b.box((0,.32,0),(1.3,.08,2.2),'wood',.02); b.box((0,.44,0),(1.2,.16,2.1),'white',.06); b.box((0,.5,.3),(1.26,.16,1.55),'A',.07); b.box((0,.6,-.8),(.8,.16,.42),'white',.07); b.box((0,.6,-1.12),(1.36,1.1,.1),'wood',.04)
    for x in (-.58,.58):
        for z in (-1,1): b.box((x,.15,z),(.12,.3,.12),'wood',.02)
    b=Mb('table'); b.box((0,.78,0),(1.6,.1,1),'plank',.03)
    for x in (-.7,.7):
        for z in (-.4,.4): b.box((x,.38,z),(.11,.76,.11),'wood',.02)
    b=Mb('chair'); b.box((0,.45,0),(.5,.08,.5),'plank',.02); b.box((0,.85,-.22),(.5,.7,.07),'plank',.02)
    for x in (-.2,.2):
        for z in (-.2,.2): b.box((x,.22,z),(.08,.44,.08),'wood',.015)
    b=Mb('shelf'); b.box((0,1.1,-.2),(1.6,2.2,.06),'wood2',.01)
    for y in (.04,.75,1.45,2.17): b.box((0,y,0),(1.6,.07,.42),'wood',.015)
    b.box((-.78,1.1,0),(.07,2.2,.42),'wood',.015); b.box((.78,1.1,0),(.07,2.2,.42),'wood',.015); R=random.Random(8)
    for y in (.08,.79,1.49):
        x=-.7
        while x<.62: w=R.uniform(.06,.13); h=R.uniform(.34,.54); b.box((x+w/2,y+h/2,.02),(w*.92,h,.28),R.choice(['A','B','C','red','white','leaf2']),.01); x+=w
    b=Mb('gift'); b.box((0,.3,0),(.62,.56,.62),'A',.03); b.box((0,.6,0),(.68,.12,.68),'A',.03); b.box((0,.34,0),(.13,.68,.7),'B',.012); b.box((0,.34,0),(.7,.68,.13),'B',.012); b.box((-.13,.74,0),(.24,.16,.12),'B',.05,(0,0,.5)); b.box((.13,.74,0),(.24,.16,.12),'B',.05,(0,0,-.5))
    b=Mb('crate'); b.box((0,.4,0),(.76,.76,.76),'plank',.02)
    for s in (-1,1):
        for y in (.06,.74): b.box((0,y,s*.38),(.82,.1,.06),'wood',.012); b.box((s*.38,y,0),(.06,.1,.82),'wood',.012)
        for x in (-.37,.37): b.box((x,.4,s*.38),(.1,.8,.06),'wood',.012)
    b=Mb('barrel'); b.cyl((0,0,0),.4,1,'A',14,.04); b.cyl((0,.2,0),.42,.07,'iron',14,.01); b.cyl((0,.72,0),.42,.07,'iron',14,.01)
    b=Mb('telescope'); 
    for a in range(3): t=a*2.094; b.cyl((.42*math.sin(t),0,.42*math.cos(t)),.035,1.15,'wood',8,0,rot=Matrix.Rotation(t,4,'Y')@Matrix.Rotation(-.36,4,'X'))
    b.cyl((0,1.05,0),.09,.16,'iron',12,.01)
    b=Mb('scope'); b.cyl((0,-.45,0),.09,.5,'gold',18,.01); b.cyl((0,.03,0),.115,.5,'red',18,.01); b.cyl((0,.5,0),.15,.36,'gold',18,.015); b.cyl((0,.855,0),.125,.01,'winoff',18,0); b.cyl((0,-.52,0),.06,.1,'dark',14,.01)
    b=Mb('phone'); b.box((0,0,0),(.2,.4,.03),'dark',.02); b.quad((0,0,.0155),.18,.37,'imge')
    b=Mb('torch'); b.cyl((0,0,0),.05,.3,'A',12,.01,ax='z'); b.cyl((0,0,.3),.09,.12,'dark',12,.01,ax='z'); b.cyl((0,0,.42),.075,.01,'lamp',12,0,ax='z')
    b=Mb('box1'); b.box((0,0,0),(1,1,1),'Ap',.015); b=Mb('box'); b.box((0,0,0),(1,1,1),'A',.03); b=Mb('boxg'); b.box((0,0,0),(1,1,1),'Ag',.02); b=Mb('boxe'); b.box((0,0,0),(1,1,1),'Ae',.02); b=Mb('boxm'); b.box((0,0,0),(1,1,1),'Am',.02); b=Mb('boxr'); b.box((0,0,0),(1,1,1),'A',.3,seg=5)
    b=Mb('glassp'); b.box((0,0,0),(1,1,1),'gglass',.0); b=Mb('waterp'); b.box((0,0,0),(1,1,1),'water',0)
    b=Mb('cylA'); b.cyl((0,0,0),.5,1,'A',28,.01); b=Mb('cylm'); b.cyl((0,0,0),.5,1,'Am',28,.01); b=Mb('cyle'); b.cyl((0,0,0),.5,1,'Ae',20,0); b=Mb('sphA'); b.sph((0,0,0),.5,'A',4); b=Mb('sphe'); b.sph((0,0,0),.5,'Ae',3); b=Mb('discA'); b.cyl((0,0,0),.5,1,'Ap',48,0)
    # أرضية بلوكات: 8x8 بلوك بارتفاعات شوي مختلفة
    for nm,ms in (('t_grass',('grass','grass2')),('t_pave',('pave','stone')),('t_sand',('sand','sand')),('t_dirt',('dirt','dirt')),('t_stone',('stone','stone2')),('t_plank',('plank','plank')),('t_snow',('snow','snow'))):
        b=Mb(nm); R=random.Random(2)
        for i in range(8):
            for j in range(8): b.box((i-3.5,-.5+(R.random()-.5)*.03,j-3.5),(1,1,1),ms[0] if R.random()<.72 else ms[1],.025,seg=1)
    b=Mb('t_road'); 
    for i in range(4):
        for j in range(4): b.box((i*2-3,-.5,j*2-3),(2,1,2),'asph',.012,seg=1)
    for j in range(2): b.box((0,.004,j*4-2),(.18,.01,1.8),'white',.002)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'extra.py')).read()) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'extra.py')) else None
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); chars(); town(); furn()
    if 'extra' in globals(): extra()
    export()
