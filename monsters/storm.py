"""وحش الغيمة: كتل غيم منفوخة بلا شعر، برق، أنياب، زوبعة. الوجه صوب -Y (يعني +z بالمحرك)"""
from common import *
RL=np.array([1.50,1.12,1.10]); ZM=-.20; EX,EZ,ER=.47,.40,.285
rg=np.random.default_rng(11); LC=rg.normal(size=(26,3)); LC/=np.linalg.norm(LC,axis=1,keepdims=True); LA=rg.uniform(.10,.24,26); LA[(LC[:,1]<-.45)&(np.abs(LC[:,2])<.7)&(np.abs(LC[:,0])<.75)]*=.12
def surfd(d): f=.94+(LA*np.exp(9*(d@LC.T-1))).sum(-1); return d*RL*f[...,None]
def norm(d): n=d/RL; return n/np.linalg.norm(n,axis=-1,keepdims=True)
def prof(x,m): w=.60+.20*m; return np.sqrt(np.clip(1-(x/w)**2,0,1)),w
def jaw(P,up,m):
    """انفتاح الحلگ: النص الفوقاني يصعد والجواني ينزل"""
    P=np.array(P,float); x,y,z=P[...,0],P[...,1],P[...,2]; p,w=prof(x,m); fr_=ss(.15,-.55,y); d=np.exp(-np.abs(z-ZM)/.60); dz=np.where(up,.20*m*p,-.66*m*p)*fr_*d; P[...,2]=z+dz; P[...,1]=y-np.where(up,.02,.10)*m*p*d*fr_; return P
P_=P
def puffs(d,sets):
    """كتل غيم: أنصاف كرات متراكبة بأحجام. ترجع الارتفاع ونسبة البروز"""
    H=np.zeros(len(d)); K=np.zeros(len(d))
    for C_,a,amp,wt in sets:
        c=1-np.cos(a); h=np.zeros(len(d))
        for i in range(0,len(d),20000): h[i:i+20000]=(np.sqrt(np.clip(1-(1-d[i:i+20000]@C_.T)/c[None],0,1))*a[None]).max(1)
        H+=h*amp; K+=wt*h/a.mean()
    return H,K
def fib(n,r,j=.35): i=np.arange(n)+.5; z=1-2*i/n; p=np.pi*(1+5**.5)*i; q=np.stack([np.sqrt(1-z*z)*np.cos(p),np.sqrt(1-z*z)*np.sin(p),z],-1)+r.normal(0,j/np.sqrt(n)*2,(n,3)); return q/np.linalg.norm(q,axis=1,keepdims=True)
def cloud_mat(name,rough=.95):
    m=pbr(name,'#ffffff',rough,sss=.25,sssr=(1,.95,1.05),sssc=.10,spec=.15,bump=(7,.35,.05,8)); n,l=nodes(m); a=n.new('ShaderNodeAttribute'); a.attribute_name='cc'; l.new(a.outputs['Color'],P_(m).inputs['Base Color']); return m
def paint(o,c): a=o.data.attributes.new('cc','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1))],-1).astype(np.float32).reshape(-1))
class Storm:
    def __init__(s,n=1.0,small=False):
        s.small=small; s.t=0; r=np.random.default_rng(5); s.root=empty('root'); s.bd=empty('bd'); s.bd.parent=s.root
        s.dark=pbr('dark','#25262d',.9,sss=.1,sssc=.05,spec=.2,bump=(16,.5,.03,8)); s.sk=pbr('skin','#23232b',.8,bump=(9,.6,.04,8)); s.gum=pbr('gum','#3a1026',.35,coat=.6,sss=.3,sssc=.08,bump=(8,.5,.03,6)); s.ton=pbr('ton','#a3365a',.35,coat=.6,sss=.35,sssc=.1,bump=(14,.4,.02,6)); s.too=pbr('tooth','#efe6cc',.25,coat=.8,sss=.25,sssc=.05,bump=(9,.2,.02,5)); s.hor=pbr('horn','#2b2a33',.4,coat=.35,coatr=.25,bump=(7,.8,.05,9)); s.cla=pbr('claw','#14141a',.25,coat=.8); s.lidm=pbr('lid','#5c5f69',.85,sss=.1,sssc=.04,spec=.25,bump=(14,.4,.02,8)); H=hair_mat('fur',.38)
        # جسم الغيمة بنصّين (فوگ الحلگ وجواه) بشبكة ناعمة
        s.cm=cloud_mat('cloud'); s.F=[]; hi=int(640*n**.5); nu,nv=hi,hi//4; a=np.linspace(0,2*np.pi,nu,endpoint=False); th=math.asin(ZM/RL[2]/.94); s.S=[]
        sets=[(fib(30,r,.6),r.uniform(.36,.56,30),.95,.45),(fib(120,r,.6),r.uniform(.17,.29,120),.95,.35),(fib(420,r,.6),r.uniform(.08,.15,420),.62,.20)]
        lo_,mi_,hi_=[np.array(srgb(q)[:3]) for q in('#50525b','#878a93','#c2c4ca')]
        for up in (1,0):
            e=np.linspace(th,np.pi/2-.004,nv) if up else np.linspace(-np.pi/2+.004,th,nv); A,E=np.meshgrid(a,e,indexing='ij'); d=np.stack([np.cos(E)*np.cos(A),np.cos(E)*np.sin(A),np.sin(E)],-1).reshape(-1,3); R=surfd(d)*.93; nn=norm(d); f=R[:,1]<-.35
            dl=np.abs(R[:,2]-ZM)+np.maximum(0,np.abs(R[:,0])-.7)*1.2; d1,d2=[np.sqrt((R[:,0]-q*EX)**2+(R[:,2]-EZ)**2)-ER for q in(-1,1)]; near=np.where(f,ss(.0,.50,np.sqrt((R[:,2]-ZM)**2+np.maximum(0,np.abs(R[:,0])-.62)**2))*ss(-.02,.40,d1)*ss(-.02,.40,d2),1); near=np.where(R[:,1]<-.10,near+(1-near)*ss(-.55,-.10,R[:,1]),1); H_,K_=puffs(d,sets); P=R+nn*(H_*(.10+.90*near))[:,None]
            k_=np.clip(K_,0,1.1)*near+.62*(1-near); h_=np.clip((P[:,2]+1.5)/3.0,0,1); c=np.where(h_[:,None]<.5,lo_+(mi_-lo_)*(h_*2)[:,None],mi_+(hi_-mi_)*(h_*2-1)[:,None])*(.22+.98*k_)[:,None]
            o=mesh('sk',P,grid_faces(nu,nv,closeu=True),s.cm); o.parent=s.bd; paint(o,np.clip(c,0,1)); s.S.append((o,P,up))
        # عيون
        s.E=[]; em=D.materials.new('eyeM'); em.use_nodes=True; nn,l=nodes(em); b=P_(em); tc=nn.new('ShaderNodeTexCoord'); sp=nn.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'],sp.inputs[0]); le=nn.new('ShaderNodeVectorMath'); le.operation='LENGTH'; cx=nn.new('ShaderNodeCombineXYZ'); l.new(sp.outputs[0],cx.inputs[0]); l.new(sp.outputs[2],cx.inputs[1]); l.new(cx.outputs[0],le.inputs[0]); cr=nn.new('ShaderNodeValToRGB'); c=cr.color_ramp; c.elements[0].position=0; c.elements[0].color=(.004,.004,.008,1); c.elements[1].position=1; c.elements[1].color=srgb('#e9edf2')
        for p,h in((.115/.285,'#050508'),(.135/.285,'#ffd24a'),(.21/.285,'#e8862a'),(.232/.285,'#5a2a12'),(.262/.285,'#e9edf2')): e=c.elements.new(p); e.color=srgb(h)
        mu=nn.new('ShaderNodeMath'); mu.operation='DIVIDE'; mu.inputs[1].default_value=ER; l.new(le.outputs['Value'],mu.inputs[0]); fc=nn.new('ShaderNodeMath'); fc.operation='LESS_THAN'; fc.inputs[1].default_value=0; l.new(sp.outputs[1],fc.inputs[0]); mx=nn.new('ShaderNodeMix'); mx.data_type='RGBA'; l.new(fc.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=srgb('#e9edf2'); l.new(mu.outputs[0],cr.inputs[0]); l.new(cr.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],b.inputs['Base Color']); l.new(mx.outputs[2],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.55; b.inputs['Roughness'].default_value=.08; b.inputs['Coat Weight'].default_value=1
        for sd in(-1,1):
            y=-RL[1]*math.sqrt(max(.05,1-(EX/RL[0])**2-(EZ/RL[2])**2))*.94+.10; h=empty('eh',(sd*EX,y,EZ)); h.parent=s.bd; o=sphere('eye',ER,em,n=48); o.parent=h; L=[]
            for up in(1,-1):
                uu,vv=np.meshgrid(np.linspace(0,2*np.pi,40),np.linspace(0,np.pi/2,14),indexing='ij'); q=np.stack([np.cos(uu)*np.cos(vv),np.sin(uu)*np.cos(vv),up*np.sin(vv)],-1)*ER*1.07; li=surf('lid',q,s.lidm); solid(li,.02,1); li.parent=h; t_=np.linspace(np.pi,2*np.pi,30); rm=tube('rim',np.stack([np.cos(t_)*ER*1.10,np.sin(t_)*ER*1.10,0*t_],-1),.032,s.lidm,10); rm.parent=li; L.append(li)
            bh=empty('bh',(0,-.20,.25)); bh.parent=h; BP=[]
            for q in range(9): u_=-1+2*q/8; b_=sphere('bp',(.088-.028*abs(u_)**1.5)*(1.0+.22*((q*7)%3-1)*.5),s.dark,(u_*.32,.06*u_*u_-.02*(q%2),-.055*u_*u_+.018*((q*5)%3-1)),24,(1.05,.85,1)); b_.parent=bh; BP.append(b_)
            s.E.append((h,o,L,bh,sd))
        # حلگ
        s.nl=40; s.maw=surf('maw',np.zeros((2*s.nl,9,3)),s.gum,closeu=False); s.maw.parent=s.bd; s.lu=surf('lip',np.zeros((s.nl,10,3)),s.lidm,closev=False); s.ld=surf('lip',np.zeros((s.nl,10,3)),s.lidm); s.lu.parent=s.ld.parent=s.bd
        s.T=[]
        for up,nt in((1,11),(0,9)):
            for i in range(nt):
                q=-.88+1.76*(i+.5)/nt+r.normal(0,.02); big=(1.45 if (up and i in(2,8)) or (not up and i in(1,7)) else 1)*r.uniform(.8,1.12); w=.062*(1.05 if up else 1.12)*(.8+.2*big); tt=np.linspace(0,1,12); o=lathe('tooth',[(max(w*(1-k_**1.5)*(1+.25*math.sin(k_*3)),1e-4),.25*big*k_) for k_ in tt],s.too,18); o.parent=s.bd; s.T.append((o,q,up,r.normal(0,.10)))
        s.tg=surf('ton',np.zeros((16,14,3)),s.ton); s.tg.parent=s.bd
        # ألوان مبلوعة: كرات تضوي جوّا الفرو والحلگ
        s.G=[]
        for i,(d) in enumerate(((-.62,-.55,.72),(.70,-.60,.55),(-.86,-.45,.02),(.90,-.42,.05),(.05,-.45,.93),(-.55,-.7,-.55))):
            d=np.array(d,float); d/=np.linalg.norm(d); p=surfd(d[None])[0]*1.10; m=emis(f'g{i}','#ffffff',3.0); o=sphere('glo',.13,m,p,24); o.parent=s.bd; L=light('POINT',p+norm(d[None])[0]*.32,14,'#ffffff',.12); L.parent=s.bd; s.G.append((o,m,L))
        s.TL=light('POINT',(0,-.55,ZM-.1),6,'#7fa0ff',.15); s.TL.parent=s.bd
        # برق يلتف على الغيمة
        s.X=[]; s.BL=[]; s.bm=emis('bolt','#cfe6ff',16)
        for i in range(8):
            a0=(-2.75,-.40,.55,-2.2,-.95,2.6,1.4,-1.57)[i]; e0=(.55,.60,.2,-.75,-.70,.1,.5,1.05)[i]; m_=9; pa=a0+np.cumsum(np.r_[0,r.normal(.07,.10,m_-1)]); pe=e0+np.linspace(0,-.42 if i%2 else .42,m_)+.10*np.array([(-1)**q for q in range(m_)])*r.uniform(.5,1.2,m_); dd=np.stack([np.cos(pe)*np.cos(pa),np.cos(pe)*np.sin(pa),np.sin(pe)],-1); hp,_=puffs(dd,sets); q=surfd(dd)*.93+norm(dd)*(hp+.10)[:,None]; o=tube('bolt',q,np.linspace(.026,.006,m_),s.bm,8); o.parent=s.bd; L=light('POINT',q[m_//2]+norm(dd)[m_//2]*.15,1,'#a9ccff',.1); L.parent=s.bd; s.BL.append((o,L,i))
        # إيدين
        s.armm=pbr('armm','#6d7079',.95,sss=.2,sssc=.08,spec=.15,bump=(8,.6,.05,8))
        s.A=[]
        for sd in(-1,1):
            e=empty('arm',(sd*1.25,-.15,-.30)); e.parent=s.bd; q=catmull([(0,0,0),(sd*.62,-.18,-.42),(sd*.58,-.62,-.98),(sd*.34,-.92,-1.22)],8); m=len(q); AR=[]
            for i in range(26): u_=(i%13)/12*(m-1); i0=min(int(u_),m-2); c_=q[i0]+(q[i0+1]-q[i0])*(u_-i0); rr=float(np.interp(u_/(m-1),[0,.35,.7,1],[.36,.29,.23,.19]))*r.uniform(.8,1.12); AR.append((c_+r.normal(0,.09,3)*(1 if i>12 else .3),rr))
            for c_,rr in AR: b_=sphere('ap',rr,s.armm,c_,28,tuple(r.uniform(.9,1.12,3))); b_.parent=e
            wx=q[-1]
            for i in range(4):
                a=-.45+.3*i; ln=(.30,.40,.40,.30)[i]; d1=np.array([sd*(-.1)+a*.55,-.55,-.65]); f=catmull([wx+[a*.18,0,0],wx+d1*ln*.55+[a*.2,0,.05],wx+d1*ln+[a*.25,.02,-.06]],8); k=tube('fi',f,np.linspace(.072,.052,len(f)),s.lidm,12); k.parent=e; c_=catmull([f[-1],f[-1]+d1*.12+[0,0,-.06],f[-1]+d1*.12+[0,.10,-.22]],7); k=tube('cl',c_,np.linspace(.052,.004,len(c_)),s.cla,12); k.parent=e
            s.A.append((e,sd))
        # زوبعة
        s.tw=empty('tw',(0,.05,-.65)); s.tw.parent=s.root; nu,nv=160,190; aa,zz=np.meshgrid(np.linspace(0,2*np.pi,nu,endpoint=False),np.linspace(0,1,nv),indexing='ij'); sw=aa*2+zz*17; rp=np.abs(np.sin(sw*.5+.0))**.7; rb=np.interp(zz*2.5,[0,.4,1.2,2.5],[.86,.58,.32,.02]); R_=rb*(.80+.34*rp+.07*np.sin(aa*5-zz*31)); PT=np.stack([R_*np.cos(aa),R_*np.sin(aa),-zz*2.5],-1).reshape(-1,3); s.tc=mesh('tc',PT,grid_faces(nu,nv,closeu=True),s.cm); c0,c1=np.array(srgb('#3a3c45')[:3]),np.array(srgb('#a9abb3')[:3]); paint(s.tc,(c0+(c1-c0)*(rp**1.5)[...,None]).reshape(-1,3)); s.tc.parent=s.tw; s.TW=s.tc
        for i in range(22): z=r.uniform(.15,2.2); a_=r.uniform(0,6.28); rr=np.interp(z,[0,.4,1.2,2.5],[1.0,.78,.52,.20]); b_=sphere('tp',r.uniform(.05,.13)*(1.15-z*.3),s.armm,(rr*math.cos(a_),rr*math.sin(a_),-z),20); b_.parent=s.tw; s.X.append(b_)
        s.big=[*s.X,s.TW,s.tc]+[c for e,_ in s.A for c in e.children]
    def set(s,o):
        g=o.get; t=g('t',0); S=g('s',1.4); m=float(np.clip(g('mouth',0),0,1.15)); sh=g('shake',0); sq=g('squash',0); wd=g('wide',0); bw=g('brow',0); lk=g('look',[0,0]); s.S0=S
        s.root.location=B((g('x',0)+sh*.06*S*math.sin(t*61),g('y',4)+.1*S*math.sin(t*1.7),g('z',-6))); s.root.rotation_euler=(-(g('rx',0) or 0)*0,-((g('rz',0) or 0)+.04*math.sin(t*1.3)),g('ry',0)); s.root.scale=(S,)*3; b=1+.02*math.sin(t*2.6); s.bd.scale=(b*(1+sq*.5),b*(1+sq*.3),(2-b)*(1-sq))
        nt=bool(g('noTail',0)) or s.small
        for q in s.big: q.hide_render=nt
        for q,P,up in s.S: redo(q,jaw(P,bool(up),m))
        k7={}
        for q,P,up,R in s.F:
            if up is not None: P=P+(jaw(R,up,m)-R)[:,None]
            k=P.shape[1]; w=(np.linspace(0,1,k)**1.6)[None,:]; r0=P[:,:1]; wv=np.sin(2.3*t+r0[...,0]*2.1+r0[...,2]*1.7)*.055+np.sin(5.1*t+r0[...,2]*3.7+r0[...,1]*2)*.022; O=np.zeros_like(P); O[...,0]=wv*w; O[...,2]=.5*np.sin(2.9*t+r0[...,0]*2.7)*.04*w; setpos(q,P+O)
        # الشفايف والحلگ
        n=s.nl; x=np.linspace(-1,1,n); p_,w=prof(x*(.60+.20*m)*.999,m); X=x*(.60+.20*m); y=-RL[1]*.94*np.sqrt(np.clip(1-(X/RL[0]/.94)**2-(ZM/RL[2])**2,.05,1)); L0=np.stack([X,y,np.full(n,ZM)],-1); U=jaw(L0,True,m); Dn=jaw(L0,False,m); s.U,s.Dn,s.xq=U,Dn,x
        def lip(o,c,rad):
            T,N,Bn=frames(c,(0,1,0)); a=np.linspace(0,2*np.pi,10); rr=rad*(.35+.65*np.sqrt(np.clip(1-x**6,0,1))); redo(o,c[:,None]+rr[:,None,None]*(np.cos(a)[None,:,None]*N[:,None]+np.sin(a)[None,:,None]*Bn[:,None]))
        lip(s.lu,U,.050); lip(s.ld,Dn,.058)
        loop=np.concatenate([U,Dn[::-1]],0); cen=np.array([0,-.15,ZM-.16*m]); v=np.linspace(0,1,9); Mw=np.stack([loop*(1-q)+(cen+(loop-loop.mean(0))*np.array([.55,.2,.5]))*q+np.array([0,.55*math.sin(q*1.5),0]) if q<.99 else np.repeat((cen+[0,.42,0])[None],2*n,0) for q in v],1); redo(s.maw,Mw)
        for q,u,up,rz in s.T:
            c=U if up else Dn; pp=np.array([np.interp(u,x,c[:,i]) for i in range(3)]); h=np.interp(u,x,p_); q.location=pp+np.array([0,.035,(.02 if up else -.02)]); q.scale=(1,.8,(-1 if up else 1)*(.35+.65*min(1,m*2.2+.1))*(.5+.5*h)); q.rotation_euler=(0.12*(1 if up else -1),rz,0)
        bot=np.interp(0,x,Dn[:,2]); g_=np.linspace(0,1,16); a=np.linspace(0,2*np.pi,14); wt=.30*np.sin(np.pi*np.clip(.18+.70*g_,0,1))*(.6+.4*m); cz=(bot+.05+.16*m*np.sin(g_*2.4)); cy=np.interp(g_,[0,1],[.15,-.93]); TT=np.stack([wt[:,None]*np.cos(a)[None],cy[:,None]+0*a[None],cz[:,None]+(.09*np.sin(a)[None]-.05*np.exp(-(np.cos(a)[None]/.25)**2)*(np.sin(a)[None]>0))*np.sqrt(np.clip(1-(g_[:,None]*2-1)**8,0,1))],-1); TT[-1]=TT[-1].mean(0); redo(s.tg,TT); s.tg.hide_render=m<.2
        # العيون
        ld=g('lid',0)
        for h,e,L,bh,sd in s.E:
            k=1+.22*wd; h.scale=(k,)*3; e.rotation_euler=(math.radians(-22*lk[1]*-1),0,math.radians(26*lk[0])); op=(1-ld)*(1-.30*max(0,bw))
            for li,up in zip(L,(1,-1)):
                an=math.radians((62 if up>0 else 52)*op*(1+.25*wd)-6*(1-op)); li.rotation_euler=Euler((-up*an,(sd*math.radians(20*bw) if up>0 else 0),0),'XYZ')
            bh.location=(sd*-.03*bw,-.21-.02*wd,.27+.13*wd+(.06 if bw<0 else -.03*bw)-.1*ld); bh.rotation_euler=(0,-sd*math.radians(24*bw),0)
        for o,L,i in s.BL:
            k_=int(t*6+.001); on=((k_*7+i*5)%8)<(3 if m>.3 or bw>.5 else 1) and not nt; o.hide_render=L.hide_render=not on; L.data.energy=22*S*S
        eat=g('eat',[]) or []
        for i,(q,mt,L) in enumerate(s.G):
            on=i<len(eat); q.hide_render=L.hide_render=not on
            if on:
                c=srgb(eat[i] if eat[i]!='#0a0a10' else '#101018'); N_=mt.node_tree.nodes; em=[z for z in N_ if z.type=='EMISSION'][0]; em.inputs[0].default_value=c; pu=.8+.2*math.sin(t*4+i); em.inputs[1].default_value=(3.2 if eat[i]!='#0a0a10' else .02)*pu; L.data.color=c[:3]; L.data.energy=(20 if eat[i]!='#0a0a10' else 0)*pu*S*S
        s.TL.data.energy=(1.5+7*m)*S*S; c=np.array([.35,.45,1.])
        if eat: q=np.array([srgb(z)[:3] for z in eat if z!='#0a0a10'] or [[.3,.3,.4]]); i=int(t*3)%len(q); f=(t*3)%1; c=q[i]*(1-f)+q[(i+1)%len(q)]*f+.08
        s.TL.data.color=c
        for e,sd in s.A: e.rotation_euler=(math.radians(-14*m+6*math.sin(t*1.9+sd)),math.radians(-sd*(16*m+4*math.sin(t*1.6))),math.radians(sd*6*math.sin(t*1.3)))
        s.tw.rotation_euler=(0,0,t*5.5); s.tw.scale=(1,1,float(np.clip((g('y',4)/S-.70)/2.5,.12,1))); w=S; o0=s.root.location; 
        return [o0+Vector((a*S*(2.35 if not nt else 1.9),b_*S*1.9,c_*S)) for a in(-1,1) for b_ in(-1,1) for c_ in((2.05,-3.25) if not nt else (1.5,-1.6))]

def day():
    world(color='#cfd8e4',strength=.62); light('SUN',(0,0,9),3.6,'#fff0d8',.12,rot=(math.radians(48),0,math.radians(-34))); light('SUN',(0,0,9),1.7,'#e6eefc',.2,rot=(math.radians(-55),0,math.radians(25))); light('SUN',(0,0,9),1.3,'#eaf0ff',.4,rot=(math.radians(80),0,math.radians(20)))
if __name__=='__main__':
    reset(); q=Storm(arg('n',.5)); day(); cm=cam_new(); s=base(arg('W',400),arg('spp',6)); r=s.render; r.resolution_x=arg('W',400); r.resolution_y=arg('H',480); r.film_transparent=False; os.makedirs('look',exist_ok=True)
    TS=[dict(brow=1,mouth=.15,look=[0,-.4],t=1),dict(brow=1,mouth=1,look=[-.5,-.5],t=1.4,eat=['#ff3b30','#2f9df0','#ffd93a','#45c95a','#9a4fe0']),dict(wide=1,mouth=.12,brow=0,t=2,look=[.1,.1]),dict(wide=.5,brow=-1,noTail=1,t=2.4)]
    for i,o in enumerate(TS):
        if arg('i',-1) not in(-1,i): continue
        q.set({**o,'x':0,'y':0,'z':0,'s':1}); cm.location=(0.8,-9.5,-.1); cm.rotation_euler=(Vector((0,0,-.35))-cm.location).to_track_quat('-Z','Y').to_euler(); cm.data.lens=38; print(i,look_png(f'look/s{i}.png',0,0),flush=True)
