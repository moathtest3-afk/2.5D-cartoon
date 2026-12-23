"""Old Baghdad kit: brick walls, shanasheel, doors, paving, lamps, jars. Local frame: x along the wall, -y out to the street, z up"""
from lib import *
import cairosvg
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
import ar
def mats(night=True):
    M={}
    b=pbr('brick','#c39a62',0.72,bump=(38,0.55,0.012,8)); n,l=nodes(b); oi=n.new('ShaderNodeObjectInfo'); rp=n.new('ShaderNodeValToRGB'); e=rp.color_ramp; T=['#a87c48','#c49a60','#b58850','#d6b47a','#9c7042','#caa36a','#b98f58']; e.elements[0].color=srgb(T[0]); e.elements[1].color=srgb(T[-1])
    for i,c in enumerate(T[1:-1]): e.elements.new((i+1)/(len(T)-1)).color=srgb(c)
    e.interpolation='CONSTANT'; tc=n.new('ShaderNodeTexCoord'); ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=9; ns.inputs['Detail'].default_value=5; mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=0.55; rr=n.new('ShaderNodeValToRGB'); rr.color_ramp.elements[0].position=0.3; rr.color_ramp.elements[0].color=(0.42,0.38,0.36,1); rr.color_ramp.elements[1].position=0.62
    l.new(oi.outputs['Random'],rp.inputs[0]); l.new(tc.outputs['Object'],ns.inputs['Vector']); l.new(ns.outputs['Fac'],rr.inputs[0]); l.new(rp.outputs[0],mx.inputs[6]); l.new(rr.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],P(b).inputs['Base Color']); M['brick']=b
    M['mortar']=pbr('mortar','#8b7a60',0.95,bump=(60,0.6,0.01,8))
    def wood(name,c1,c2,rough=0.5,coat=0.15):
        w=pbr(name,c1,rough,coat=coat,coatr=0.3); n,l=nodes(w); tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(9,9,1.1); ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=3.2; ns.inputs['Detail'].default_value=8; ns.inputs['Distortion'].default_value=1.2
        rp=n.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=0.33; rp.color_ramp.elements[0].color=srgb(c1); rp.color_ramp.elements[1].position=0.68; rp.color_ramp.elements[1].color=srgb(c2); bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.35; bp.inputs['Distance'].default_value=0.006
        l.new(tc.outputs['Object'],mp.inputs[0]); l.new(mp.outputs[0],ns.inputs['Vector']); l.new(ns.outputs['Fac'],rp.inputs[0]); l.new(rp.outputs[0],P(w).inputs['Base Color']); l.new(ns.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs[0],P(w).inputs['Normal']); return w
    M['wood']=wood('wood','#4a2a17','#8a5630'); M['wood2']=wood('wood2','#5d3a20','#a06a3c'); M['door']=wood('door','#1f5a5c','#3b8a84',0.45,0.25); M['darkwood']=wood('darkwood','#26160d','#4d2e1a')
    M['iron']=pbr('iron','#2a2624',0.42,metal=0.85,bump=(80,0.3,0.004,5)); M['brass']=pbr('brass','#c08a3a',0.28,metal=1.0,bump=(60,0.2,0.003,5))
    M['plaster']=pbr('plaster','#cdb48c',0.88,bump=(26,0.6,0.012,8)); M['clay']=pbr('clay','#b0673f',0.7,bump=(70,0.35,0.006,6)); M['wire']=pbr('wire','#0c0b0c',0.5); M['black']=pbr('blk','#0a0807',0.9)
    s=pbr('stone','#5d5a58',0.30,spec=0.6,bump=(16,0.5,0.014,8)); n,l=nodes(s); oi=n.new('ShaderNodeObjectInfo'); at=n.new('ShaderNodeAttribute'); at.attribute_name='tone'; rp=n.new('ShaderNodeValToRGB'); e=rp.color_ramp; e.elements[0].color=srgb('#3f3c40'); e.elements[1].color=srgb('#837a70'); e.elements.new(0.5).color=srgb('#5e5854'); l.new(at.outputs['Fac'],rp.inputs[0]); l.new(rp.outputs[0],P(s).inputs['Base Color'])
    tc=n.new('ShaderNodeTexCoord'); ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=1.6; ns.inputs['Detail'].default_value=6; rr=n.new('ShaderNodeMapRange'); rr.inputs[1].default_value=0.35; rr.inputs[2].default_value=0.65; rr.inputs[3].default_value=0.13; rr.inputs[4].default_value=0.52; l.new(tc.outputs['Object'],ns.inputs['Vector']); l.new(ns.outputs['Fac'],rr.inputs[0]); l.new(rr.outputs[0],P(s).inputs['Roughness']); M['stone']=s
    M['water']=pbr('water','#0b1014',0.03,spec=0.9); noise_bump(M['water'],5,0.05,0.01,3)
    return M
# ---- brick wall with openings
_br={}
def brick_proto(M,L=0.29,H=0.088,W=0.12):
    key=(L,H,W)
    if key not in _br:
        r=np.random.default_rng(1); out=[]
        for k in range(6):
            o=box('br',(L*r.uniform(0.95,0.985),W,H*r.uniform(0.86,0.92)),M['brick'],bev=0.011,seg=2); apply_mods(o); me=o.data; co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); co+=0.0035*np.sin(co[:,[1,2,0]]*70+r.uniform(0,6,3)); me.vertices.foreach_set('co',co.reshape(-1)); me.update(); D.objects.remove(o); out.append(me)
        _br[key]=out
    return _br[key]
def arch(cx,z0,w,h,n=18,pointed=0.0):
    """opening outline: rectangle with a round (or slightly pointed) head"""
    r=w/2; zs=z0+h-r*(1+pointed); a=np.linspace(0,np.pi,n); return [(cx-r,z0),(cx+r,z0)]+[(cx+r*math.cos(t),zs+r*(math.sin(t)*(1+pointed*math.sin(t)**3))) for t in a]
def wall(M,T,L,H,holes=(),col=None,seed=0,bw=0.29,bh=0.088,deco=(),skip=0.0,z0=0):
    """T = 4x4 matrix placing the wall frame"""
    r=np.random.default_rng(seed); pr=brick_proto(M,bw,bh); hp=unary_union([Polygon(h) for h in holes]) if holes else None; K=[]
    ny=int(H/bh); 
    for j in range(ny):
        z=z0+(j+0.5)*bh; off=(j%2)*bw/2
        for i in range(int(L/bw)+1):
            x=i*bw+off
            if x>L+0.01: continue
            if hp is not None and hp.intersects(sbox(x-bw*0.36,z-bh*0.3,x+bw*0.36,z+bh*0.3)): continue
            if skip and r.random()<skip: continue
            out=r.normal(0,0.0045)
            for d in deco:
                if d[0]<=z<d[1]: out-= d[2] if (i%2==0 or d[3]) else 0
            m=Matrix.Translation((x,out,z))@Euler((r.normal(0,0.012),r.normal(0,0.010),r.normal(0,0.014))).to_matrix().to_4x4(); K.append(inst(pr[r.integers(6)],T@m,col,'b'))
    outer=[(-0.15,z0),(L+0.15,z0),(L+0.15,z0+H),(-0.15,z0+H)]; g=sbox(-0.15,z0,L+0.15,z0+H)
    if hp is not None: g=g.difference(hp)
    for q in ([g] if g.geom_type=='Polygon' else g.geoms):
        o=fan2d('mortar',list(q.exterior.coords)[:-1],M['mortar'],0.12,0.001,[list(i.coords)[:-1] for i in q.interiors],col); o.matrix_world=T@Matrix.Translation((0,0.014,0))@Matrix.Rotation(math.pi/2,4,'X')
    for h in holes:                               # voussoirs around arched heads
        h=np.array(h)
        if len(h)<8: continue
        a=h[2:]; seg=np.linalg.norm(np.diff(a,axis=0),axis=1).sum(); nb=max(9,int(seg/0.092)); L_=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(a,axis=0),axis=1))]); c=np.array([a[:,0].mean(),a[0,1]])
        for k in range(nb):
            s=(k+0.5)/nb*L_[-1]; p=np.array([np.interp(s,L_,a[:,0]),np.interp(s,L_,a[:,1])]); d=p-c; d/=np.linalg.norm(d)+1e-9; q=p+d*0.09
            m=Matrix.Translation((q[0],-0.022,q[1]))@Matrix.Rotation(-math.atan2(d[1],d[0]),4,'Y')@Matrix.Diagonal((0.62,1.1,0.94,1)); K.append(inst(pr[r.integers(6)],T@m,col,'v'))
    return K
def flat(name,pts,mat,th,T,y=0,holes=(),bev=0.004,col=None):
    o=fan2d(name,pts,mat,th,bev,holes,col); o.matrix_world=T@Matrix.Translation((0,y,0))@Matrix.Rotation(math.pi/2,4,'X'); return o
def bx(name,size,mat,T,loc,bev=0.008,seg=2,rot=(0,0,0),col=None):
    o=box(name,size,mat,bev,seg,col=col); o.matrix_world=T@Matrix.Translation(loc)@Euler(rot).to_matrix().to_4x4(); return o
# ---- glowing window art
def window_art(path,seed=0,warm='#ffb14a',lit=1.0,figure=False):
    r=np.random.default_rng(seed); W,H=300,560; R=W/2; cy=R; pal=['#ff8a1e','#e2361e','#1f8f7c','#2b63c9','#ffc23a','#c9252f','#2f9e52']
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd27a"/><stop offset=".55" stop-color="{warm}"/><stop offset="1" stop-color="#b8561a"/></linearGradient><radialGradient id="h" cx=".5" cy=".42" r=".6"><stop offset="0" stop-color="#fff0c0" stop-opacity=".95"/><stop offset="1" stop-color="#ffb14a" stop-opacity="0"/></radialGradient></defs><rect width="{W}" height="{H}" fill="url(#g)"/><rect y="{cy}" width="{W}" height="{H-cy}" fill="url(#h)"/>'
    if figure: s+=f'<path d="M96,{H} C96,400 120,372 150,366 C182,372 206,400 206,{H}Z M150,300 a34,38 0 1,0 .1,0Z" fill="#5a2408" opacity=".72"/>'
    n=7; o=r.integers(7)
    for k in range(n):
        a0,a1=math.pi*k/n,math.pi*(k+1)/n
        for (ra,rb),c in zip(((0.30,0.66),(0.66,1.02)),(pal[(k*2+o)%7],pal[(k*2+3+o)%7])):
            p=[(R+R*q*math.cos(t),cy-R*q*math.sin(t)) for q,t in((ra,a0),(rb,a0),(rb,(a0+a1)/2),(rb,a1),(ra,a1))]; s+='<path d="M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in p)+f'Z" fill="{c}" stroke="#1a0c06" stroke-width="7"/>'
    s+=f'<path d="M{R-R*.3},{cy} A{R*.3},{R*.3} 0 0 1 {R+R*.3},{cy}Z" fill="#ffd257" stroke="#1a0c06" stroke-width="7"/>'
    for y in (cy,cy+(H-cy)*0.34,cy+(H-cy)*0.67): s+=f'<rect y="{y-5}" width="{W}" height="{10 if y>cy else 14}" fill="#1a0c06"/>'
    for x in (W/3,2*W/3): s+=f'<rect x="{x-4}" y="{cy}" width="8" height="{H-cy}" fill="#1a0c06"/>'
    cairosvg.svg2png((s+'</svg>').encode(),write_to=path,output_width=384)
def glow_mat(name,png,strength):
    m=D.materials.new(name); m.use_nodes=True; n,l=nodes(m); n.clear(); t=n.new('ShaderNodeTexImage'); t.image=img(png); t.extension='EXTEND'; e=n.new('ShaderNodeEmission'); e.inputs[1].default_value=strength; g=n.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=0.12; g.inputs[0].default_value=(0.05,0.05,0.05,1); a=n.new('ShaderNodeAddShader'); o=n.new('ShaderNodeOutputMaterial'); l.new(t.outputs[0],e.inputs[0]); l.new(e.outputs[0],a.inputs[0]); l.new(g.outputs[0],a.inputs[1]); l.new(a.outputs[0],o.inputs[0]); return m
def quad(name,x0,z0,x1,z1,mat,T,y,col=None):
    o=mesh(name,[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[(0,1,2,3)],mat,uv=[(0,0),(1,0),(1,1),(0,1)],smooth=False,col=col); o.matrix_world=T; return o
def lattice(M,T,x0,z0,x1,z1,y,cell=0.058,bar=0.011,mat=None,col=None):
    """diagonal turned-wood lattice clipped to the panel, with a bead on every crossing"""
    from shapely.geometry import LineString
    R=sbox(x0,z0,x1,z1); V=[];F=[]; dx,dz=x1-x0,z1-z0; c=cell
    for s in (1,-1):
        for k in np.arange(-(dz+dx)/c-2,(dz+dx)/c+2):
            xs=x0+k*c; ln=LineString([(xs,z0 if s>0 else z1),(xs+dz,(z0+dz) if s>0 else z1-dz)]).intersection(R)
            if ln.is_empty or ln.length<0.01: continue
            (ax,az),(bx_,bz)=ln.coords[0],ln.coords[-1]; d=np.array([bx_-ax,bz-az]); d/=np.linalg.norm(d); nn=np.array([-d[1],d[0]])*bar/2; b=len(V); yy=y+(0.004 if s>0 else -0.004)
            for px,pz in((ax,az),(bx_,bz)):
                for sg,yo in((1,-0.006),(-1,-0.006),(-1,0.006),(1,0.006)): V.append((px+sg*nn[0],yy+yo,pz+sg*nn[1]))
            F+=[(b,b+1,b+5,b+4),(b+1,b+2,b+6,b+5),(b+2,b+3,b+7,b+6),(b+3,b,b+4,b+7)]
    o=mesh('lat',V,F,mat or M['wood2'],smooth=False,col=col); o.matrix_world=T
    BV=[];BF=[]; oct_=[(1,0,0),(0,0,1),(-1,0,0),(0,0,-1),(0,-1,0)]
    nx=int(dx/(c/2)); nz=int(dz/(c/2))
    for i in range(1,nx+1):
        for j in range(1,nz+1):
            if (i+j)%2: continue
            px,pz=x0+i*c/2,z0+j*c/2
            if px>x1-0.008 or pz>z1-0.008: continue
            b=len(BV); q=bar*1.15; BV+=[(px+q*a,y-0.010+q*bb*0.9,pz+q*cc) for a,bb,cc in oct_]; BF+=[(b,b+1,b+4),(b+1,b+2,b+4),(b+2,b+3,b+4),(b+3,b,b+4)]
    if BV: o=mesh('bead',BV,BF,mat or M['wood2'],col=col); o.matrix_world=T
def shanasheel(M,T,w=2.0,h=2.0,d=0.62,bays=4,lit=4.0,seed=0,col=None,sides=(True,True),wd='wood'):
    r=np.random.default_rng(seed); W,W2=M[wd],M['wood2']
    bx('base',(w+0.10,d+0.06,0.10),W,T,(w/2,-d/2,0.05),col=col); bx('mold',(w+0.18,d+0.12,0.035),W2,T,(w/2,-d/2-0.01,0.118),col=col); bx('mold0',(w+0.04,d,0.03),W2,T,(w/2,-d/2,-0.012),col=col)
    n=max(4,int(w/0.17)); sc=[(0,0.01)]; 
    for i in range(n):
        x0,x1=w*i/n,w*(i+1)/n; c=(x0+x1)/2; q=(x1-x0)/2; sc+=[(c-q*math.cos(t),-0.035-0.085*math.sin(t)**0.8) for t in np.linspace(0,np.pi,9)]
    sc+=[(w,0.01)]; flat('skirt',sc,W2,0.022,T,-d-0.012,[[(w*(i+.5)/n+0.013*math.cos(t),-0.066+0.013*math.sin(t)) for t in np.linspace(0,6.283,9)[:-1]] for i in range(n)],col=col)
    for s,yes in((0,sides[0]),(1,sides[1])):       # side skirts
        if yes:
            Ts=T@Matrix.Translation((0.0 if s==0 else w,0,0))@Matrix.Rotation(-math.pi/2,4,'Z'); m=max(2,int(d/0.17)); q=[(0,0.01)]
            for i in range(m): c=(i+.5)*d/m; q+=[(c-d/m/2*math.cos(t),-0.035-0.085*math.sin(t)**0.8) for t in np.linspace(0,np.pi,9)]
            flat('sk',q+[(d,0.01)],W2,0.022,Ts,0,col=col)
    # corbels
    cp=[(0,0),(d*0.92,0),(d*0.92,-0.07)]+[(d*0.92*(1-t)**1.25*(1-0.10*math.sin(t*9)),-0.07-0.52*t**0.8) for t in np.linspace(0.06,1,18)]+[(0,-0.62)]
    for x in np.linspace(0.12,w-0.12,3 if w>1.5 else 2):
        Tc=T@Matrix.Translation((x,0,-0.02))@Matrix.Rotation(-math.pi/2,4,'Z'); flat('corb',cp,W,0.10,Tc,0,bev=0.012,col=col)
    zl,zm,zt=0.14,0.70,h-0.40
    def face(Tf,L,nb):
        bw=L/nb
        bx('rail',(L,0.05,0.055),W2,Tf,(L/2,-0.012,zm),col=col); bx('rail2',(L,0.05,0.05),W2,Tf,(L/2,-0.012,zt+0.01),col=col); bx('sill',(L+0.03,0.075,0.022),W,Tf,(L/2,-0.02,zm+0.036),col=col)
        quad('bk',0,zl,L,zm,M['black'],Tf,0.05,col); quad('bk2',0,zm,L,zt,M['black'],Tf,0.075,col)
        for i in range(nb+1): bx('post',(0.052,0.06,h-0.42),W,Tf,(bw*i,-0.010,zl+(h-0.42)/2-0.02),col=col)
        for i in range(nb):
            a,b=bw*i+0.026,bw*(i+1)-0.026; o=sbox(a,zl,b,zm-0.02); inn=sbox(a+0.035,zl+0.045,b-0.035,zm-0.06); flat('pf',list(o.exterior.coords)[:-1],W2,0.026,Tf,0,[list(inn.exterior.coords)[:-1]],col=col); lattice(M,Tf,a+0.03,zl+0.04,b-0.03,zm-0.055,0.004,col=col)
            wz0,wz1=zm+0.05,zt-0.02; hole=arch((a+b)/2,wz0+0.03,(b-a)-0.07,wz1-wz0-0.07,pointed=0.10); flat('wf',[(a,wz0),(b,wz0),(b,wz1),(a,wz1)],W,0.028,Tf,0,[hole],col=col)
            on=r.random()<0.86; k=f'win{seed}_{i}_{int(L*100)}'; p=f'{HERE}/tex/win_{r.integers(6)}.png'; quad('glass',a+0.03,wz0+0.025,b-0.03,wz1-0.03,glow_mat(k,p,lit*r.uniform(0.75,1.2) if on else 0.10),Tf,0.030,col)
    Tf=T@Matrix.Translation((0,-d,0)); face(Tf,w,bays)
    if sides[0]: face(T@Matrix.Translation((0,0,0))@Matrix.Rotation(-math.pi/2,4,'Z'),d,1)
    if sides[1]: face(T@Matrix.Translation((w,-d,0))@Matrix.Rotation(math.pi/2,4,'Z'),d,1)
    z=zt+0.04
    for i,(o_,hh) in enumerate(((0.05,0.06),(0.11,0.05),(0.17,0.045),(0.24,0.06))): bx('cor',(w+o_*1.6,d+o_,hh),W if i%2 else W2,T,(w/2,-d/2-o_*0.2,z+hh/2),0.010,col=col); z+=hh
    for i in range(int(w/0.10)): bx('dent',(0.045,0.05,0.04),W2,T,(0.05+i*0.10,-d-0.045,zt+0.085),0.004,col=col)
    n=max(4,int(w/0.20)); cr=[(-0.08,0)]
    for i in range(n): c=-0.08+(w+0.16)*(i+.5)/n; q=(w+0.16)/n/2; cr+=[(c-q*0.98,0.035),(c-q*0.55,0.055),(c-q*0.35,0.105),(c,0.165),(c+q*0.35,0.105),(c+q*0.55,0.055),(c+q*0.98,0.035)]
    cr+=[(w+0.08,0)]; flat('crest',cr,W2,0.024,T@Matrix.Translation((0,0,z-0.004)),-d-0.10,col=col); return z
def door(M,T,cx,w=0.95,h=1.95,col=None,open_=0.0,glow=0):
    hole=arch(cx,0.10,w,h,pointed=0.08); H=np.array(hole); y=0.05
    for s in (-1,1):
        half=Polygon(hole).buffer(-0.035).intersection(sbox(cx if s>0 else cx-w,0,cx+w if s>0 else cx,h+1)).buffer(-0.006); c=list(half.exterior.coords)[:-1]
        flat('leaf',c,M['door'],0.05,T,y,col=col)
        for k in range(3): xx=cx+s*w*(0.09+0.145*k); flat('plank',[(xx-0.003,0.2),(xx+0.003,0.2),(xx+0.003,h*0.72),(xx-0.003,h*0.72)],M['black'],0.004,T,y-0.026,bev=0.0005,col=col)
        for z in (0.34,0.78,1.22,1.52):
            bx('band',(w*0.40,0.014,0.055),M['iron'],T,(cx+s*w*0.235,y-0.032,z),0.004,col=col)
            for k in range(4): o=sphere('stud',0.017,M['brass'],n=16,col=col); o.matrix_world=T@Matrix.Translation((cx+s*w*(0.09+k*0.095),y-0.042,z))@Matrix.Diagonal((1,0.7,1,1))
    o=tube('ring',[(cx-0.07+0.045*math.cos(t),y-0.055,0.98+0.05*math.sin(t)) for t in np.linspace(0,6.28,22)],0.009,M['brass'],8,cap=False,col=col); o.matrix_world=T
    out=Polygon(hole); fr=out.difference(out.buffer(-0.05)); 
    for q in ([fr] if fr.geom_type=='Polygon' else fr.geoms): flat('dframe',list(q.exterior.coords)[:-1],M['wood'],0.12,T,0.0,[list(i.coords)[:-1] for i in q.interiors],col=col)
    for k in range(2): bx('step',(w+0.5-0.12*k,0.36-0.14*k,0.07),M['plaster'],T,(cx,-0.16+0.06*k,0.035+0.07*k),0.012,col=col)
    return hole
def small_window(M,T,cx,z0,w=0.5,h=0.62,lit=3.0,col=None,seed=0,bars=True):
    hole=arch(cx,z0,w,h,pointed=0.06); quad('sw',cx-w/2,z0,cx+w/2,z0+h,glow_mat(f'sw{seed}{cx:.2f}',f'{HERE}/tex/win_{seed%6}.png',lit),T,0.075,col)
    if bars:
        for x in np.linspace(cx-w/2+0.07,cx+w/2-0.07,5): o=tube('bar',[(x,-0.01,z0),(x,-0.01,z0+h)],0.008,M['iron'],8,col=col); o.matrix_world=T
        for z in (z0+0.16,z0+h*0.55): o=tube('bar',[(cx-w/2,-0.01,z),(cx+w/2,-0.01,z)],0.008,M['iron'],8,col=col); o.matrix_world=T
    bx('sill',(w+0.16,0.14,0.05),M['plaster'],T,(cx,-0.04,z0-0.025),0.01,col=col); return hole
def paving(M,x0,y0,x1,y1,cell=0.27,seed=0,col=None,water=-0.014,rough=0.020):
    from scipy.spatial import Voronoi
    r=np.random.default_rng(seed); nx,ny=int((x1-x0)/cell)+2,int((y1-y0)/cell)+2; g=np.stack(np.meshgrid(np.arange(-1,nx+1),np.arange(-1,ny+1),indexing='ij'),-1).reshape(-1,2).astype(float); g[:,0]+=0.5*(g[:,1]%2); g+=r.uniform(-0.27,0.27,g.shape); g=g*cell+np.array([x0,y0]); v=Voronoi(g); V=[];F=[];tone=[]
    for i,ri in enumerate(v.point_region):
        q=v.regions[ri]
        if -1 in q or len(q)<4: continue
        p=Polygon(v.vertices[q]).buffer(-0.030,join_style=1).buffer(0.018,quad_segs=3)
        if p.is_empty or p.geom_type!='Polygon' or not sbox(x0,y0,x1,y1).contains(p.centroid): continue
        c=np.array(p.exterior.coords)[:-1]; c=c[::-1] if p.exterior.is_ccw is False else c; m=p.centroid
        low=0.022*math.sin(m.x*1.9+0.6)*math.sin(m.y*1.3+1.0); z=low+r.normal(0,rough*0.35); ti=r.normal(0,0.018,2); n=len(c); b=len(V); k=np.array([m.x,m.y]); t=r.random()
        for s,dz in((1.0,-0.08),(1.0,-0.016),(0.955,-0.004),(0.86,0.0)):
            for a in c: d=(a-k)*s; V.append((k[0]+d[0],k[1]+d[1],z+dz+d@ti))
        V.append((k[0],k[1],z+0.003))
        for L in range(3): F+=[(b+L*n+j,b+L*n+(j+1)%n,b+(L+1)*n+(j+1)%n,b+(L+1)*n+j) for j in range(n)]
        F+=[(b+3*n+j,b+3*n+(j+1)%n,b+4*n) for j in range(n)]; tone+=[t]*(4*n+1)
    o=mesh('paving',V,F,M['stone'],col=col); at=o.data.attributes.new('tone','FLOAT','POINT'); at.data.foreach_set('value',np.array(tone,np.float32))
    mesh('water',[(x0,y0,water),(x1,y0,water),(x1,y1,water),(x0,y1,water)],[(0,1,2,3)],M['water'],col=col); return o
def wire(M,a,b,sag=0.25,r=0.008,n=24,col=None,mat=None):
    t=np.linspace(0,1,n); p=np.array(a)[None]*(1-t[:,None])+np.array(b)[None]*t[:,None]; p[:,2]-=sag*4*t*(1-t); return tube('wire',p,r,mat or M['wire'],6,col=col)
def jar(M,loc,s=1.0,col=None,mat=None,rot=0):
    o=lathe('jar',[(1e-4,0),(0.10,0),(0.12,0.02),(0.21,0.16),(0.235,0.30),(0.20,0.45),(0.125,0.54),(0.115,0.58),(0.15,0.615),(0.152,0.635),(0.125,0.635),(0.10,0.58),(0.10,0.50),(1e-4,0.48)],mat or M['clay'],48,loc=loc,col=col); o.scale=(s,)*3; o.rotation_euler=(0,0,rot); return o
def bulb_lamp(M,T,x,z,out=0.42,power=14,color='#ffb257',col=None,strength=40):
    o=tube('arm',catmull([(x,0.0,z-0.10),(x,-out*0.35,z+0.10),(x,-out*0.85,z+0.10),(x,-out,z-0.02)],8),0.012,M['iron'],8,col=col); o.matrix_world=T
    sh=lathe('shade',[(0.022,0.07),(0.03,0.055),(0.07,0.035),(0.125,-0.005),(0.14,-0.035),(0.134,-0.035),(0.118,-0.006),(0.065,0.028),(0.02,0.045)],M['door'],36,col=col); sh.matrix_world=T@Matrix.Translation((x,-out,z-0.09)); b=sphere('bulb',0.032,emis('bulb',color,strength),n=20,col=col); b.matrix_world=T@Matrix.Translation((x,-out,z-0.12)); b.visible_shadow=False
    p=T@Vector((x,-out,z-0.145)); return light('POINT',p,power,color,0.035)
def sign(M,T,text,cx,z,w=0.9,h=0.34,col=None,bg='#1d4a4e',fg='#f2d9a0',y=-0.05):
    px=900; ph=int(px*h/w); d,tw=ar.path(text,px/2,ph*0.66,size=ph*0.62); k=min(1,px*0.80/tw); cx_=px/2
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {px} {ph}"><rect width="{px}" height="{ph}" fill="{bg}"/><rect x="18" y="18" width="{px-36}" height="{ph-36}" fill="none" stroke="{fg}" stroke-width="6"/><rect x="32" y="32" width="{px-64}" height="{ph-64}" fill="none" stroke="{fg}" stroke-width="2.5"/><g transform="translate({cx_} {ph*0.5}) scale({k}) translate({-cx_} {-ph*0.5})"><path d="{d}" fill="{fg}"/></g></svg>'
    p=f'{HERE}/tex/sign_{abs(hash(text))%99999}.png'; cairosvg.svg2png(s.encode(),write_to=p,output_width=1024); m=pbr('sign','#ffffff',0.5,coat=0.3,coatr=0.3); t=imgtex(m,p,ext='EXTEND'); nodes(m)[1].new(t.outputs[0],P(m).inputs['Base Color']); noise_bump(m,14,0.25,0.004,6)
    bx('board',(w+0.07,0.04,h+0.07),M['wood'],T,(cx,y,z),0.01,col=col); quad('signp',cx-w/2,z-h/2,cx+w/2,z+h/2,m,T,y-0.0215,col)
for i in range(6):
    p=f'{HERE}/tex/win_{i}.png'
    if not os.path.exists(p): window_art(p,i,figure=(i==4))
