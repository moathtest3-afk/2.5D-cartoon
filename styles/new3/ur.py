from org import *
W,H,spp,out=arg('W',360),arg('H',640),arg('spp',24),arg('out','out/ur.png')
reset(); R=np.random.default_rng(5)
def island(m,sc,ramp,base='Base Color'):
    n,l=nodes(m); g=n.new('ShaderNodeNewGeometry'); rp=n.new('ShaderNodeValToRGB'); e=rp.color_ramp; e.elements[0].color=srgb(ramp[0]); e.elements[1].color=srgb(ramp[-1])
    for i,c in enumerate(ramp[1:-1]): e.elements.new((i+1)/(len(ramp)-1)).color=srgb(c)
    l.new(g.outputs['Random Per Island'],rp.inputs[0]); return rp.outputs[0]
def lapis(name,ramp,fleck=0.635,vein=0.30):
    m=pbr(name,ramp[0],0.24,coat=0.35,coatr=0.08); n,l=nodes(m); tc=n.new('ShaderNodeTexCoord'); c=island(m,1,ramp)
    ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=1.7; ns.inputs['Detail'].default_value=9; ns.inputs['Distortion'].default_value=1.6; l.new(tc.outputs['Object'],ns.inputs['Vector'])
    r1=n.new('ShaderNodeValToRGB'); r1.color_ramp.elements[0].position=0.60; r1.color_ramp.elements[0].color=(0,0,0,1); r1.color_ramp.elements[1].position=0.78; r1.color_ramp.elements[1].color=(vein,)*3+(1,); l.new(ns.outputs['Fac'],r1.inputs[0])
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; l.new(r1.outputs[0],mx.inputs['Factor']); l.new(c,mx.inputs[6]); mx.inputs[7].default_value=srgb('#8fa9d8')
    fl=n.new('ShaderNodeTexNoise'); fl.inputs['Scale'].default_value=15; fl.inputs['Detail'].default_value=5; l.new(tc.outputs['Object'],fl.inputs['Vector']); r2=n.new('ShaderNodeValToRGB'); r2.color_ramp.elements[0].position=fleck; r2.color_ramp.elements[0].color=(0,0,0,1); r2.color_ramp.elements[1].position=fleck+0.03; l.new(fl.outputs['Fac'],r2.inputs[0])
    m2=n.new('ShaderNodeMix'); m2.data_type='RGBA'; l.new(r2.outputs[0],m2.inputs['Factor']); l.new(mx.outputs[2],m2.inputs[6]); m2.inputs[7].default_value=srgb('#f0b548'); l.new(m2.outputs[2],P(m).inputs['Base Color']); l.new(r2.outputs[0],P(m).inputs['Metallic'])
    noise_bump(m,3.5,0.10,0.05,4); return m
LAP=lapis('lap',['#04105a','#0a1f86','#061673','#1230a0','#040d48','#0c2892']); LAPD=lapis('lapd',['#050f48','#0a1c6c'],0.60,0.25); LAPL=lapis('lapl',['#2f62d0','#3f78dc'],0.7,0.7)
def stone(name,ramp,rough=0.3,sss=0.0,bump=0.12,coat=0.25):
    m=pbr(name,ramp[0],rough,coat=coat,coatr=0.12,sss=sss,sssr=(1,.7,.45),sssc=0.08); n,l=nodes(m); tc=n.new('ShaderNodeTexCoord'); c=island(m,1,ramp); ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=2.2; ns.inputs['Detail'].default_value=7; ns.inputs['Distortion'].default_value=2.4; l.new(tc.outputs['Object'],ns.inputs['Vector']); rr=n.new('ShaderNodeValToRGB'); rr.color_ramp.elements[0].position=.3; rr.color_ramp.elements[0].color=(.72,.66,.60,1); rr.color_ramp.elements[1].position=.6; mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs['Factor'].default_value=.6; l.new(ns.outputs['Fac'],rr.inputs[0]); l.new(c,mx.inputs[6]); l.new(rr.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],P(m).inputs['Base Color']); noise_bump(m,5,bump,0.04,5); return m
SHELL=stone('shell',['#f3e6cb','#fbf1dc','#e9d8b6'],0.26,0.15); SKIN=stone('skin',['#e3a263','#ebb27c'],0.20,0.15); WHITE=stone('white',['#fffaf0','#ffffff'],0.14,0.1,0.04); RED=stone('red',['#b3241a','#c93420','#9a1a14','#d8472a'],0.22); GREY=stone('grey',['#7f8aa2','#9aa6bc'],0.20); GREYL=stone('greyl',['#d6d5d2','#e4e2dc'],0.35)
BIT=pbr('bit','#0b0808',0.55,bump=(9,0.5,0.05,6)); PUP=pbr('pup','#050a2c',0.05,coat=1,coatr=0.02)
GOLD=pbr('gold','#ffb52e',0.20,metal=1.0); noise_bump(GOLD,2.6,0.22,0.09,5); GOLD2=pbr('gold2','#f7a51e',0.30,metal=1.0); noise_bump(GOLD2,6,0.35,0.05,5)
GLOW=emis('glow','#ffb63a',34)
# ---------- tesserae: one mesh per material, rings of stone around the sun
def tiles(name,Q,mat,th=0.16,bev=0.035,y=0.0):
    """Q (n,k,2) convex polygons (x,z)"""
    Q=np.asarray(Q,float); n,k=Q.shape[:2]; c=Q.mean(1,keepdims=True); d=Q-c; L=np.linalg.norm(d,axis=2,keepdims=True); I=c+d*(1-bev*1.4/np.maximum(L,.05)); yy=y+R.normal(0,0.018,(n,1)); tl=R.normal(0,0.035,(n,1,2))
    def ring(P,off): h=yy+off+((P-c)*tl).sum(2); return np.stack([P[...,0],h,P[...,1]],-1)
    V=np.stack([ring(Q,th),ring(Q,-th/2+bev),ring(I,-th/2)],1).reshape(-1,3); F=[]
    for t in range(n):
        b=t*3*k
        for a in range(2): F+=[(b+a*k+i,b+a*k+(i+1)%k,b+(a+1)*k+(i+1)%k,b+(a+1)*k+i) for i in range(k)]
        F.append(tuple(b+2*k+i for i in range(k)))
    o=mesh(name,V,F,mat,smooth=False); return o
SUN=np.array([0,10.55]); B={'lap':[], 'lapd':[], 'red':[], 'shell':[], 'gold':[]}; rad=3.95
rings=[]; r=rad; i=0
while r<17:
    w=0.30+0.10*R.random()+0.012*r; kind='lap'
    if i in(3,): kind='shell'; w=.2
    if i in(2,4): kind='gold'; w=.09
    if i==9: kind='red'; w=.22
    if i in(8,10): kind='gold'; w=.07
    rings.append((r,r+w,kind)); r+=w; i+=1
for r0,r1,kind in rings:
    rm=(r0+r1)/2; ln={'gold':1.1,'shell':.34,'red':.42}.get(kind,.52); n=int(2*np.pi*rm/ln); a=np.linspace(0,2*np.pi,n,endpoint=False)+R.random()*6; a+=R.normal(0,.16,n)*(ln/rm)*(kind=='lap'); a=np.sort(a); b=np.append(a[1:],a[0]+2*np.pi); g=.016/rm; gp=.014
    for s,t in zip(a+g,b-g):
        q=np.array([[rr*math.cos(u),rr*math.sin(u)] for rr,u in((r0+gp,s),(r1-gp,s),(r1-gp,t),(r0+gp,t))]); 
        if kind=='lap': q+=R.normal(0,.018,q.shape)
        q=q+SUN
        if abs(q[:,0].mean())<6.6 and -1.5<q[:,1].mean()<18: B['lapd' if kind=='lap' and R.random()<.22 else kind].append(q[::-1])
for k,m in(('lap',LAP),('lapd',LAPD),('red',RED),('shell',SHELL),('gold',GOLD)): tiles(k,B[k],m)
box('back',(16,.3,24),BIT,0,loc=(0,.22,8))
# ---------- the sun disc: rays of gold and carnelian
for k in range(48):
    a0,a1=2*np.pi*k/48,2*np.pi*(k+1)/48; g=.012; am=(a0+a1)/2; lng=k%2==0; r1=3.86 if lng else 3.3
    q=Polygon([(2.0*math.cos(a0+g),2.0*math.sin(a0+g)),(2.0*math.cos(a1-g),2.0*math.sin(a1-g)),(r1*.93*math.cos(a1-g*.5),r1*.93*math.sin(a1-g*.5)),(r1*math.cos(am),r1*math.sin(am)),(r1*.93*math.cos(a0+g*.5),r1*.93*math.sin(a0+g*.5))]); cut(affinity.translate(q,*SUN),GOLD if lng else RED,-.16 if lng else -.06,.2,.045)
# ---------- the golden bull
bc=np.array([0,-2.0,10.35]); g=G((-2.6,-2.6,-2.6),(2.6,2.4,2.6),.045)
g.add(g.ell((0,.35,.75),(1.32,1.25,1.12))).add(g.cap((0,-.45,.25),(0,-1.45,-1.05),1.02,.80),.35).add(g.ell((0,-1.62,-1.22),(.92,.62,.62)),.25)
for s in(1,-1): g.add(g.ell((s*.78,-.62,.92),(.46,.42,.22),(0,s*.28,0)),.18); g.add(g.ell((s*1.0,.0,.0),(.45,.7,.75)),.35); g.add(g.ell((s*.42,-2.05,-1.1),(.30,.22,.24)),.12)
g.add(g.cap((0,.6,.2),(0,2.3,-.2),1.15,1.5),.4)
for s in(1,-1): g.sub(g.ell((s*.42,-2.32,-1.10),(.15,.24,.12),(0,s*.5,0)),.06); g.sub(g.ell((s*.80,-.98,.50),(.44,.36,.36)),.08)
g.sub(g.cap((-.62,-2.2,-1.50),(.62,-2.2,-1.50),.055),.06)
for z in(-.62,-.45,-.28): g.sub(g.path([(-.55,-1.72+z*.55,z+.06),(0,-1.86+z*.6,z-.05),(.55,-1.72+z*.55,z+.06)],[.03]*3),.05)
bull=g.mesh('bull',GOLD,loc=bc)
for s in(1,-1):
    e=G((-1.3,-.6,-.7),(1.3,.6,.7),.04); e.add(e.ell((0,0,0),(1.05,.26,.44))); e.sub(e.ell((.1,-.26,0),(.78,.2,.27)),.06); o=e.mesh('ear',GOLD,loc=bc+(s*2.05,.25,.92),rot=(0,s*-.18+(math.pi if s<0 else 0),s*.0)); 
    P_=catmull([(s*.72,.35,1.55),(s*1.35,.30,2.0),(s*1.85,.05,2.75),(s*1.62,-.25,3.6),(s*1.15,-.35,4.15)],14); tube('horn',P_+bc,np.interp(np.linspace(0,1,len(P_)),[0,.5,1],[.42,.32,.07]),GOLD,20); i0=int(len(P_)*.70); tube('tip',P_[i0:]+bc,np.interp(np.linspace(0,1,len(P_)-i0),[0,1],[.265,.075]),LAPD,20)
    ec=bc+(s*.80,-.86,.50); sphere('ew',.36,WHITE,ec,scale=(1.08,.62,.92)); sphere('ei',.23,LAPL,ec+(s*-.03,-.16,-.02),scale=(1,.5,1)); sphere('ep',.13,GLOW,ec+(s*-.03,-.235,-.02),scale=(1.15,.4,1.15))
    lid=catmull([(s*.34,-1.14,.42),(s*.52,-1.24,.62),(s*.86,-1.22,.80),(s*1.20,-1.0,.74)],10); tube('lid',lid+bc,.075,LAPD,12); lid=catmull([(s*.36,-1.12,.44),(s*.6,-1.22,.20),(s*.95,-1.12,.18),(s*1.2,-.95,.42)],10); tube('lid',lid+bc,.05,LAPD,12)
    br=catmull([(s*.20,-1.16,.72),(s*.55,-1.20,1.02),(s*.98,-1.04,1.28),(s*1.34,-.70,1.20)],10); tube('brow',br+bc,.125,LAPD,12)
def spiral(c,r,mat,turn=1,n=2.4,t=.07,ax=(1,0,0),up=(0,0,1)):
    a=np.linspace(0,2*np.pi*n,60); rr=np.linspace(.03,r,60); ax=np.array(ax,float); up=np.array(up,float); tube('sp',np.array(c)+np.outer(rr*np.cos(a)*turn,ax)+np.outer(rr*np.sin(a),up)+np.outer(np.linspace(-.12,0,60),(0,1,0)),np.linspace(t*1.1,t*.75,60),mat,8)
for j,(z,nn,y) in enumerate(((1.98,4,-.35),(1.62,5,-.68),(1.28,4,-.90),(.98,3,-1.02),(.70,2,-1.10))):
    for i in range(nn): x=(i-(nn-1)/2)*.40; spiral(bc+(x,y+abs(x)*.25,z),.19,LAPD,1 if x>0 else -1)
bn=11
for i in range(bn):
    t=(i-(bn-1)/2)/((bn-1)/2); x0=t*.92; L=2.75-1.0*abs(t)**1.4; y0=-1.55+.75*abs(t)
    zz=np.linspace(0,1,60); wv=.045*np.sin(zz*26+i); X=x0+t*.55*zz+wv; Y=y0-.18*np.sin(zz*np.pi)+.25*zz; Z=-1.62+.25*abs(t)-L*zz
    P_=np.stack([X,Y,Z],-1)+bc; tube('bd',P_,.135*(1+.16*np.sin(zz*52))*np.interp(zz,[0,.85,1],[1,.95,.8]),LAPD if i%2 else LAP,12); spiral(P_[-1]+(0,-.06,-.05),.19,LAPD if i%2 else LAP,1 if t>=0 else -1,1.9,.075)
    for q in(.30,.62): k=int(q*59); d=P_[k+1]-P_[k-1]; tube('bg',np.array([P_[k]-d*1.1,P_[k]+d*1.1]),.17,GOLD,14)
# ---------- cartoon people of Ur
def eye(c,r,look,y,lid=None,k=1.0):
    cut(Point(*c).buffer(r*1.17,32),LAPD,y,.12,.04); cut(ell2(c,r,r*k),WHITE,y-.07,.12,.05); p=(c[0]+look[0]*r*.42,c[1]+look[1]*r*.42); cut(Point(*p).buffer(r*.52,32),LAPL,y-.14,.08,.03); cut(Point(*p).buffer(r*.33,32),PUP,y-.19,.08,.03); cut(Point(p[0]-r*.18,p[1]+r*.22).buffer(r*.13,16),WHITE,y-.245,.05,.02)
def tufts(poly,y,rows,mat=SHELL,dz=.46,w=.30):
    x0,z0,x1,z1=poly.bounds; cut(poly,SHELL,y,.14,.04)
    for j in range(rows):
        z=z0+j*dz; off=(j%2)*w/2; n=int((x1-x0)/w)+2
        for i in range(-1,n):
            x=x0+i*w+off+R.normal(0,.01); 
            if not poly.buffer(.05).contains(Point(x,z+dz*.62)): continue
            b=x*0+R.normal(0,.03); leaf=blob([(x-w*.46,z+dz*.95),(x-w*.44,z+dz*.35),(x+b,z-.14),(x+w*.44,z+dz*.35),(x+w*.46,z+dz*.95),(x,z+dz*1.05)],6); cut(leaf,mat,y-.10-j*.012,.10,.045); cut(stroke([(x,z+dz*.75),(x+b*.6,z+.10)],.022,smooth=False),BIT,y-.155-j*.012,.03,.006)
def lines(L,y,w=.035,mat=BIT):
    for l in L: cut(stroke(l,w),mat,y,.05,.012)
# -- the runaway scribe
hx,hz=-1.95,4.95; y=-1.05
cut(limb([(-2.15,2.35),(-2.95,1.75),(-3.55,1.98)],[.27,.21,.15]),SKIN,y+.12,.22,.08); cut(blob([(-3.42,1.72),(-3.36,2.1),(-3.62,2.34),(-3.86,2.24),(-3.72,1.92)]),SKIN,y+.10,.2,.07)
cut(limb([(-1.62,2.35),(-1.20,1.62),(-1.42,.92)],[.29,.22,.15]),SKIN,y-.04,.22,.08); cut(blob([(-1.60,1.0),(-1.24,.98),(-1.05,.78),(-.92,.66),(-1.02,.55),(-1.62,.56)]),SKIN,y-.06,.22,.07)
cut(limb([(-2.45,3.68),(-3.15,3.55),(-3.62,4.35)],[.21,.17,.14]),SKIN,y+.10,.2,.07)
hand=lambda c,a:unary_union([Point(*c).buffer(.23)]+[capsule(c,(c[0]+.44*math.cos(a+t),c[1]+.44*math.sin(a+t)),.10,.075) for t in(-.75,-.25,.25,.75)]+[capsule(c,(c[0]+.36*math.cos(a+1.5),c[1]+.36*math.sin(a+1.5)),.10,.08)])
cut(hand((-3.70,4.62),1.75),SKIN,y+.06,.2,.06)
body=blob([(-2.55,3.9),(-1.35,3.9),(-1.28,3.2),(-1.38,2.75),(-2.45,2.75),(-2.62,3.2)]); cut(body,SKIN,y,.24,.09); lines([[(-2.32,3.32),(-2.1,3.22),(-1.95,3.32)],[(-1.95,3.32),(-1.78,3.22),(-1.56,3.32)]],y-.13)
tufts(blob([(-2.62,2.95),(-1.28,2.95),(-.92,1.75),(-1.75,1.55),(-2.75,1.85)]),y-.10,3); cut(stroke([(-2.62,2.98),(-1.95,2.88),(-1.28,2.98)],.22),GOLD2,y-.28,.14,.05)
cut(limb([(-1.45,3.68),(-.72,3.62),(-.36,4.30)],[.21,.17,.14]),SKIN,y-.12,.2,.07)
tab=affinity.rotate(sbox(-.72,4.42,.24,5.62).buffer(.10),-14); cut(tab,stone('clay',['#b8703f','#c17a48'],.6,0,.3,0),y-.06,.26,.07)
for i in range(5):
    for k in range(4): 
        p=affinity.rotate(Polygon([(-.60+k*.21,5.40-i*.20),(-.50+k*.21,5.44-i*.20),(-.50+k*.21,5.33-i*.20)]) if (i+k)%3 else Polygon([(-.55+k*.21,5.46-i*.20),(-.50+k*.21,5.46-i*.20),(-.525+k*.21,5.30-i*.20)]),-14,origin=tab.centroid); cut(p,BIT,y-.20,.03,.006)
cut(hand((-.34,4.52),1.35),SKIN,y-.24,.18,.06)
cut(capsule((hx,3.8),(hx,4.3),.24),SKIN,y+.02,.2,.06)
for s in(-1,1): cut(ell2((hx+s*1.08,hz-.02),.24,.32),SKIN,y+.0,.2,.07); cut(Point(hx+s*1.14,hz-.42).buffer(.12),GOLD,y-.06,.14,.05)
cut(blob([(hx-1.08,hz+.02),(hx-.98,hz+.72),(hx-.45,hz+1.12),(hx+.45,hz+1.12),(hx+.98,hz+.72),(hx+1.08,hz+.02),(hx+.88,hz-.72),(hx+.40,hz-1.12),(hx-.40,hz-1.12),(hx-.88,hz-.72)]),SKIN,y-.10,.34,.14)
eye((hx-.44,hz+.16),.42,(.35,.85),y-.32,k=1.08); eye((hx+.46,hz+.16),.42,(.35,.85),y-.32,k=1.08)
cut(stroke([(hx-.98,hz+.66),(hx-.62,hz+.88),(hx-.18,hz+.74),(hx+.18,hz+.74),(hx+.62,hz+.88),(hx+.98,hz+.66)],.17),BIT,y-.34,.10,.04)
cut(blob([(hx-.02,hz+.05),(hx+.20,hz-.26),(hx,hz-.36),(hx-.17,hz-.26)]),SKIN,y-.34,.18,.07)
mo=blob([(hx-.42,hz-.55),(hx,hz-.50),(hx+.42,hz-.55),(hx+.30,hz-.93),(hx,hz-1.02),(hx-.30,hz-.93)]); cut(mo,BIT,y-.28,.06,.02); cut(mo.buffer(-.05),RED,y-.31,.05,.02); cut(mo.buffer(-.05).intersection(sbox(hx-1,hz-.66,hx+1,hz)),WHITE,y-.345,.05,.018)
# -- the donkey musician with the lyre
dx,dz=2.05,4.55; y=-1.15
cut(limb([(1.95,2.3),(2.55,1.62),(3.25,1.75)],[.30,.21,.15]),GREY,y+.12,.22,.08); cut(blob([(3.12,1.55),(3.10,1.98),(3.42,2.12),(3.62,1.86),(3.50,1.52)]),BIT,y+.10,.2,.06)
cut(limb([(1.65,2.3),(1.18,1.55),(1.38,.88)],[.32,.23,.15]),GREY,y-.04,.22,.08); cut(blob([(1.18,.98),(1.56,.98),(1.66,.56),(1.02,.56)]),BIT,y-.06,.22,.06)
cut(blob([(1.20,3.75),(2.75,3.75),(2.80,2.9),(2.62,2.55),(1.32,2.55),(1.10,3.0)]),GREY,y,.26,.10); tufts(blob([(1.20,2.85),(2.70,2.85),(3.05,1.85),(2.0,1.55),(.98,1.80)]),y-.10,3,RED); cut(stroke([(1.18,2.90),(1.95,2.80),(2.72,2.90)],.22),GOLD2,y-.28,.14,.05)
tl=stroke([(2.75,2.7),(3.35,2.95),(3.75,2.55),(4.05,2.75)],.13); cut(tl,GREY,y+.14,.14,.05); cut(blob([(3.95,2.6),(4.15,2.62),(4.42,3.02),(4.2,3.1),(3.98,2.92)]),BIT,y+.12,.14,.05)
# lyre
ly=y-.34; cut(blob([(2.35,2.55),(3.95,2.55),(4.05,3.05),(3.75,3.40),(2.75,3.40),(2.30,3.05)]),GOLD,ly,.30,.09); cut(blob([(2.52,2.70),(3.80,2.70),(3.86,3.02),(3.65,3.22),(2.85,3.22),(2.50,3.02)]),LAP,ly-.16,.06,.02)
for x0,x1 in((2.62,2.50),(3.80,4.02)): cut(limb([(x0,3.3),(x1,5.15)],[.10,.10]),GOLD,ly+.02,.22,.07)
cut(limb([(2.28,5.20),(4.26,5.20)],[.11,.11]),GOLD,ly-.02,.26,.08)
for i in range(7): x=2.78+i*.155; cut(LineString([(x,3.1),(x+.03*(i-3),5.2)]).buffer(.013),SHELL,ly-.18,.02,.006)
for i in range(6): cut(Point(2.72+i*.20,2.94).buffer(.07),RED if i%2 else SHELL,ly-.20,.05,.02)
cut(limb([(2.55,3.62),(3.10,3.25),(3.05,3.95)],[.21,.17,.14]),GREY,ly-.22,.2,.07); cut(ell2((3.05,4.12),.22,.24),BIT,ly-.24,.2,.07)
cut(limb([(1.35,3.58),(.72,3.45),(.52,4.15)],[.21,.17,.14]),GREY,y-.12,.2,.07); cut(ell2((.50,4.34),.23,.25),BIT,y-.14,.2,.07)
cut(capsule((1.95,3.6),(1.95,4.3),.44,.40),GREY,y-.02,.24,.08)
for s,a in((-1,16),(1,-24)):
    c=(dx-.08+s*.52,dz+1.62); cut(ell2(c,.27,.80,a),GREY,y-.0,.2,.08); cut(ell2((c[0],c[1]-.05),.14,.58,a),RED,y-.12,.06,.025)
cut(blob([(dx-.88,dz+.45),(dx-.78,dz+.95),(dx,dz+1.18),(dx+.72,dz+.95),(dx+.84,dz+.45),(dx+.72,dz-.25),(dx+.66,dz-.85),(dx+.30,dz-1.12),(dx-.42,dz-1.12),(dx-.76,dz-.85),(dx-.80,dz-.25)]),GREY,y-.12,.34,.14)
cut(blob([(dx-.72,dz-.38),(dx-.04,dz-.22),(dx+.64,dz-.38),(dx+.72,dz-.85),(dx+.32,dz-1.18),(dx-.42,dz-1.18),(dx-.80,dz-.85)]),GREYL,y-.32,.22,.10)
for s in(-1,1): cut(ell2((dx-.05+s*.26,dz-.55),.075,.10,s*20),BIT,y-.45,.04,.015)
cut(stroke([(dx-.52,dz-.86),(dx-.25,dz-.78),(dx-.03,dz-.88),(dx+.2,dz-.78),(dx+.45,dz-.86)],.07),BIT,y-.45,.05,.018)
eye((dx-.45,dz+.32),.36,(-.5,.8),y-.32,k=1.12); eye((dx+.36,dz+.32),.36,(-.5,.8),y-.32,k=1.12)
for s in(-1,1): cut(stroke([(dx-.05+s*.16,dz+.82),(dx-.05+s*.42,dz+.90),(dx-.05+s*.72,dz+.70)],.11),BIT,y-.33,.08,.03)
for i,x in enumerate((-.34,-.12,.10,.30)): cut(blob([(dx+x-.13,dz+1.02),(dx+x-.05,dz+1.50-abs(x)*.4),(dx+x+.16,dz+1.02)]),BIT,y-.26-.02*i,.14,.05)
# ---------- ground band and borders
def band(z,h,n,y0=-1.3):
    Wd=9.6; s=Wd/n
    for i in range(n):
        x=-Wd/2+i*s; g_=.02; cut(Polygon([(x+g_,z+g_),(x+s-g_,z+g_),(x+s/2,z+h-g_)]),SHELL if i%2 else RED,y0,.2,.045); cut(Polygon([(x+s/2+g_,z+h-g_),(x+s*1.5-g_,z+h-g_),(x+s,z+g_)]),LAP,y0,.2,.045)
for z,h in((.42,.10),(-.62,.10)): cut(sbox(-5,z,5,z+h),GOLD,-1.36,.34,.05)
box('ledge',(10.4,1.7,1.2),BIT,.04,loc=(0,-.45,-.1)); band(-.50,.90,14)
# ---------- stones shaken loose
def chip(p,s,mat):
    a=np.sort(R.uniform(0,6.28,5)); q=np.stack([np.cos(a),np.sin(a)],-1)*s*R.uniform(.7,1.1,(5,1)); o=tiles('ch',[q[::-1]],mat,s*.5,s*.16); o.location=p; o.rotation_euler=R.uniform(0,6.28,3)
for k in range(95):
    a=R.uniform(0,6.28); r_=R.uniform(2.6,5.6); z=10.4+r_*math.sin(a)*1.15; x=r_*math.cos(a)
    if abs(x)<5.2 and z>5.6: chip((x,R.uniform(-5.5,-1.2),z),R.uniform(.07,.21),[LAP,LAP,LAPL,GOLD,RED,SHELL][R.integers(6)])
for p,s,m in(((-3.0,-11,7.6),.22,LAP),((3.3,-12,6.6),.20,GOLD),((2.6,-13,11.6),.17,RED),((-2.4,-13,12.6),.15,LAPL)): chip(p,s,m)
# ---------- light
world('photo_studio_loft_hall',.20,rot=40,tint='#bcc8ff')
light('AREA',(-10,-9,18),2700,'#ffd9a4',2.6,target=(0,0,8)); light('AREA',(-3.5,-20,12.5),900,'#ffe9c4',7,target=(0,-3,10.2)); light('AREA',(11,-6,10),620,'#5f8cff',4,target=(0,0,7)); light('AREA',(0,-13,-3),300,'#ff9c50',5,target=(0,0,5)); light('POINT',(0,-.85,10.7),2300,'#ff9a30',.5); [light('POINT',(3.0*math.cos(a),-1.0,10.55+3.0*math.sin(a)),160,'#ffa038',.3) for a in np.linspace(0,6.28,7)[:-1]]; light('SPOT',(-2,-17,14),3600,'#fff0d6',.5,target=(0,-1,4.1),spot=21,blend=.8)
camera((1.7,-27,4.4),(.12,0,7.72),57,fstop=1.4*.02,focus=(0,-1.3,6))
bpy.context.scene.camera.data.dof.aperture_fstop=.11
setup(W,H,spp,bounces=5,exposure=.30,look='AgX - Medium High Contrast',thr=.02)
render(out)
