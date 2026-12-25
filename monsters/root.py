"""ساكن البستان: جذوع ملفوفة ولحاء، ليف نخل، سعف يابس وقرون غصون، وعيون خضرا جوّا راس خشب مجوّف. نفس مفاصل المحرك"""
from common import *
P_=P
def bark(name,c1,c2,sc=5,dist=.06):
    m=pbr(name,c1,.85,spec=.25); n,l=nodes(m); tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.30); l.new(tc.outputs['Object'],mp.inputs[0]); a=n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=sc*2.2; a.inputs['Detail'].default_value=9; a.inputs['Roughness'].default_value=.68; l.new(mp.outputs[0],a.inputs[0]); v=n.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=sc*2.6; mx=n.new('ShaderNodeMix'); mx.data_type='VECTOR'; mx.inputs[0].default_value=.12; l.new(mp.outputs[0],mx.inputs[4]); l.new(a.outputs['Color'],mx.inputs[5]); l.new(mx.outputs[1],v.inputs[0])
    r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.02; r.color_ramp.elements[1].position=.22; l.new(v.outputs[0],r.inputs[0]); mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; mu.inputs[1].default_value=.65; l.new(r.outputs[0],mu.inputs[0]); l.new(a.outputs['Fac'],mu.inputs[2]); b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1; b.inputs['Distance'].default_value=dist; l.new(mu.outputs[0],b.inputs['Height']); l.new(b.outputs[0],P_(m).inputs['Normal'])
    c=n.new('ShaderNodeValToRGB'); c.color_ramp.elements[0].color=srgb('#1c110d'); c.color_ramp.elements[0].position=.25; c.color_ramp.elements[1].color=srgb(c2); c.color_ramp.elements[1].position=1.15; e=c.color_ramp.elements.new(.75); e.color=srgb(c1); l.new(mu.outputs[0],c.inputs[0]); l.new(c.outputs[0],P_(m).inputs['Base Color']); return m
class Root:
    def __init__(s,n=1.0):
        r=np.random.default_rng(3); s.r=r; W=s.W=bark('bark','#8a5f45','#d9ab7c'); W2=bark('bark2','#6a4736','#b48a62',7,.04); H=hair_mat('leef',.55); LV=pbr('leaf','#6f7d3a',.55,coat=.15,bump=(30,.4,.01,3)); DRY=pbr('dry','#a98548',.65,bump=(30,.4,.01,3)); MS=np.array(srgb('#5f7a34')[:3]); CL=pbr('claw','#1a1210',.3,coat=.7); IN=pbr('in','#0b0606',.9); T=pbr('tooth','#d9c79a',.4,coat=.4,sss=.15,sssc=.03,bump=(14,.3,.02,5))
        s.root=empty('root'); s.bb=empty('bb'); s.bb.parent=s.root; s.F=[]
        def twist(par,q,rad,k=3,tw=5.0,mat=W,ph=0.,name='tw'):
            """جذور ملفوفة وحدة على الثانية"""
            q=np.asarray(q,float); m=len(q); rad=np.interp(np.linspace(0,1,m),np.linspace(0,1,len(rad)),rad); Tn,N,Bn=frames(q); t=np.linspace(0,1,m)
            for i in range(k): a=ph+i*2*np.pi/k+tw*t; c=q+rad[:,None]*.52*(np.cos(a)[:,None]*N+np.sin(a)[:,None]*Bn); rr=rad*(.60+.10*np.sin(t*17+i*2))*(1+.12*np.sin(t*41+i)); o=tube(name,c,rr,mat if i%2==0 else W2,14); o.parent=par
        def leef(par,root,nn_,L,flow,c='#a8651c',w=.0075,droop=.7,k=8,clump=.55,curl=.2,moss=0,out=.55):
            P=strands(root,nn_,L,k,r,clump=clump,droop=droop,flow=flow,curl=curl,out=out,ng=16); N=len(root); t=np.linspace(0,1,k); col=np.array(srgb(c)[:3])*r.uniform(.45,1.7,(N,1)); g=r.random(N)<moss; col[g]=MS*r.uniform(.5,1.4,(g.sum(),1)); o=curves('leef',P,w*(1-.7*t**1.5),col,H); o.parent=par; s.F.append((o,P))
        def around(q,rad,N,span=(0,1)):
            q=np.asarray(q,float); m=len(q); u=r.uniform(*span,N); Tn,Nn,Bn=frames(q); i=np.minimum((u*(m-1)).astype(int),m-2); a=r.uniform(0,2*np.pi,N); d=np.cos(a)[:,None]*Nn[i]+np.sin(a)[:,None]*Bn[i]; rr=np.interp(u,np.linspace(0,1,len(rad)),rad); return q[i]+(q[i+1]-q[i])*(u*(m-1)-i)[:,None]+d*rr[:,None],d,Tn[i]
        # ---- الجذع: ضلوع جذور حوالي صدر مجوّف بيه جمرة خضرا
        sp=catmull([(0,.04,1.20),(0,.10,1.70),(0,.06,2.25),(0,.02,2.75),(0,-.06,3.0)],10); twist(s.bb,sp,[.24,.20,.30,.30,.17],4,4.2)
        for sd in(-1,1):
            for i in range(6): z=1.62+i*.19; w=.30+.16*math.sin(i/5*2.6+.3); o=tube('rib',catmull([(sd*.05,.20,z+.10),(sd*w*1.05,.10,z+.06),(sd*w,-.22,z-.05),(sd*.07,-.36+.02*i,z-.12-.02*i)],9),np.linspace(.070,.038,28),W if i%2 else W2,12); o.parent=s.bb
            q=catmull([(0,-.02,2.72),(sd*.24,-.10,2.80),(sd*.46,-.02,2.62)],9); twist(s.bb,q,[.15,.17,.16],3,3)
        R,d,Tn=around(sp,[.26,.28,.36,.38,.24],int(700*n),(0,.35)); leef(s.bb,R,d,np.full(len(R),.34),np.array([0,0,-.8]),moss=.12,droop=.35)
        th=np.linspace(0,2*np.pi,int(1500*n),endpoint=False); R=np.stack([.52*np.cos(th),.30*np.sin(th)+.02,2.74+.06*np.sin(th*7)],-1); d=np.stack([np.cos(th),np.sin(th),0*th],-1); leef(s.bb,R,d,np.where(np.sin(th)<0,.34,.72),np.array([0,0,-.7]),c='#d88a26',droop=.3,moss=.06)      # شال ليف
        R=np.stack([.30*np.cos(th),.22*np.sin(th),1.36+0*th],-1); leef(s.bb,R,d,np.full(len(th),.50),np.array([0,0,-1.0]),c='#c27a22',droop=.2,moss=.15)
        s.em=emis('ember','#8dff4a',9); o=sphere('emb',.085,s.em,(0,-.08,2.12),20,(1,1,1.3)); o.parent=s.bb; s.EL=light('POINT',(0,-.12,2.12),7,'#8dff4a',.08); s.EL.parent=s.bb
        # ---- الراس
        h=s.hd=empty('hd',(0,-.28,3.05),scale=1.28); h.parent=s.bb
        nu,nv=72,44; u,v=np.meshgrid(np.linspace(0,2*np.pi,nu,endpoint=False),np.linspace(-np.pi/2,np.pi/2,nv),indexing='ij'); dx,dy,dz=np.cos(v)*np.sin(u),-np.cos(v)*np.cos(u),np.sin(v)
        X=.36*dx*(1-.22*ss(0,-1,dz)); Y=.34*dy; Z=.47*dz+.12
        g=lambda x0,z0,sx,sz:np.exp(-(((X-x0)/sx)**2+((Z-z0)/sz)**2))*(dy<0)
        dep=.17*(g(-.145,.20,.085,.075)+g(.145,.20,.085,.075))+.05*g(0,.02,.05,.08); br_=.075*(g(-.15,.34,.13,.05)+g(.15,.34,.13,.05))+.05*(g(-.22,.04,.07,.06)+g(.22,.04,.07,.06)); ln=.018*np.sin(u*13+Z*6)+.012*np.sin(u*29-Z*9); Y=Y+dep-br_; X=X*(1+ln*2); mk=(np.abs(X)<.25)&(np.abs(Z+.115-.10*(X/.25)**2)<.085*np.sqrt(np.clip(1-(X/.26)**2,0,1)))&(dy<0); Y=np.where(mk,Y+.13,Y); o=surf('skull',np.stack([X,Y,Z],-1),W,closeu=True); subsurf(o,1); o.parent=h
        for sd in(-1,1):
            e=sphere('eye',.060,emis('eyeG','#a6ff2e',5),(sd*.145,-.215,.205),20,(1.0,.7,.85)); e.parent=h; p=sphere('pup',.022,IN,(sd*.140,-.257,.203),14,(.6,.5,1.6)); p.parent=h; L=light('POINT',(sd*.145,-.33,.20),.9,'#a8ff4a',.03); L.parent=h
            q=catmull([(sd*.03,-.37,.255),(sd*.16,-.40,.315),(sd*.33,-.24,.375)],8); o=tube('brow',q,np.interp(np.linspace(0,1,len(q)),[0,.4,1],[.028,.050,.022]),W2,12); o.parent=h
            for i,(a,b_,c_,rr) in enumerate((((sd*.18,.02,.50),(sd*.42,.06,.86),(sd*.36,.02,1.30),.050),((sd*.30,.04,.72),(sd*.62,.08,.94),(sd*.80,.02,1.20),.030),((sd*.34,.04,.98),(sd*.20,-.04,1.18),(sd*.16,-.08,1.42),.024),((sd*.26,.0,.40),(sd*.52,.02,.56),(sd*.62,-.04,.84),.032))): q=catmull([a,b_,c_],10); q=q+np.stack([.012*np.sin(np.arange(len(q))*1.9),0*q[:,0],.012*np.cos(np.arange(len(q))*1.5)],-1); o=tube('ant',q,np.linspace(rr,.006,len(q)),W2,10); o.parent=h
        mo=np.linspace(0,2*np.pi,40); mx_=.262*np.cos(mo); mz_=-.115+.12-.10+.10*(mx_/.25)**2+.098*np.sin(mo)*np.sqrt(np.clip(1-(np.cos(mo))**8,0,1)); my_=-.34*np.sqrt(np.clip(1-(mx_/.36)**2,.05,1)); LP=np.stack([mx_,my_-.005,mz_],-1); o=tube('lip',LP,.026,W2,10,up=(0,1,0),cap=False); o.parent=h; o=surf('mo',np.stack([LP+[0,.015,0],LP*np.array([.5,1,.5])+np.array([0,.05,.0]),np.repeat(LP.mean(0)[None]+[0,.02,0],40,0)],1),IN); o.parent=h; s.ML=light('POINT',(0,-.36,-.02),.5,'#8dff4a',.04); s.ML.parent=h; o=sphere('thr',.10,emis('thr','#5fc22a',1.6),(0,-.12,-.005),16,(1.5,.4,.6)); o.parent=h
        for up in(1,0):
            for i in range(8):
                x=-.205+.41*(i+.5)/8; zc=-.095+.10*(x/.25)**2+(.088 if up else -.088)*math.sqrt(max(.05,1-(x/.25)**2)); L_=.082*r.uniform(.7,1.3)*(1.35 if i in(1,6) and up else 1); y=-.34*math.sqrt(max(.1,1-(x/.36)**2))*1.0-.012; tt=np.linspace(0,1,8); o=lathe('tooth',[(max(.024*(1-k_**1.4),1e-4),L_*k_) for k_ in tt],T,10); o.location=(x,y,zc); o.scale=(1,.8,-1 if up else 1); o.rotation_euler=(0,r.normal(0,.14),0); o.parent=h
        N=int(3600*n); th=r.uniform(-1.62,1.62,N)+np.pi/2; zz=r.uniform(-.05,.56,N); f=np.sqrt(np.clip(1-((zz-.12)/.47)**2,.02,1)); d=np.stack([np.cos(th),np.sin(th),.3+0*th],-1); d/=np.linalg.norm(d,axis=1,keepdims=True); leef(h,np.stack([.35*f*np.cos(th),.33*f*np.sin(th),zz],-1),d,np.where(np.abs(th-np.pi/2)>1.15,.44,.66),np.array([0,.22,-.25]),c='#bf7722',droop=.75,moss=.12)   # شعر ليف
        N=int(1000*n); x=r.uniform(-.24,.24,N); leef(h,np.stack([x,-.31*np.sqrt(1-(x/.38)**2),-.24+.25*x**2],-1),np.stack([0*x,-1+0*x,-.4+0*x],-1),np.full(N,.42),np.array([0,0,-1.1]),c='#a8661c',droop=.3,moss=.25)   # لحية
        # سعف
        def frond(par,b_,dr,L,mat,seed):
            q=np.random.default_rng(seed); dr=np.array(dr,float); dr/=np.linalg.norm(dr); t=np.linspace(0,1,16); C_=np.array(b_)+dr*(L*t)[:,None]; C_[:,2]-=.42*L*t**2; o=tube('rach',C_,np.linspace(.020,.004,16),DRY,8); o.parent=par; Tn,Nn,Bn=frames(C_); V=[];F=[]
            for i in range(2,16):
                for sd in(-1,1):
                    side=np.cross(Tn[i],[0,0,1.]); side/=np.linalg.norm(side)+1e-6; ln=.34*L*math.sin(math.pi*min(1,.18+.8*t[i]))*q.uniform(.75,1.15); d=side*sd*.8+Tn[i]*.75+np.array([0,0,-.30])+q.normal(0,.10,3); d/=np.linalg.norm(d); w=np.cross(d,[0,0,1.]); w/=np.linalg.norm(w)+1e-6; k=len(V)
                    for a,ww in((0,.010),(.35,.017),(.7,.012),(1,.001)): c=C_[i]+d*ln*a+np.array([0,0,-.22*ln*a*a]); V+=[c-w*ww,c+w*ww]
                    F+=[(k+2*j,k+2*j+1,k+2*j+3,k+2*j+2) for j in range(3)]
            o=mesh('fr',np.array(V),F,mat); solid(o,.003); o.parent=par
        for i in range(9): a=math.pi/2+(-1.75+3.5*i/8); frond(h,(.24*math.cos(a),.05+.22*math.sin(a),.34),(math.cos(a),.75*math.sin(a),.95+.45*(i%2)),1.05+.2*(i%3),DRY if i%3==0 else LV,i)
        for sd in(-1,1):
            for i in range(4): frond(s.bb,(sd*(.38+.06*i),.08+.05*i,2.80),(sd*(.95-.1*i),.25*(i-1),.40-.10*i),.80,DRY if i%2 else LV,20+i+10*sd)
        # ---- أطراف
        s.arm=[];s.fore=[];s.leg=[]
        for sd in(-1,1):
            a=empty('a',(sd*.42,0,2.66)); a.parent=s.bb; q=catmull([(0,0,.06),(sd*.10,.03,-.45),(sd*.04,-.08,-1.05)],12); twist(a,q,[.17,.115,.125],3,5.5,ph=sd); R,d,Tn=around(q,[.17,.12,.12],int(420*n),(0,.45)); leef(a,R,d,np.full(len(R),.30),np.array([0,0,-.7]),moss=.22,droop=.35)
            f=empty('f',(sd*.04,-.10,-1.05)); f.parent=a; q=catmull([(0,0,.08),(sd*.03,-.02,-.42),(0,-.05,-.92)],12); twist(f,q,[.135,.10,.075],3,6,ph=sd*2); R,d,Tn=around(q,[.14,.10,.08],int(420*n),(0,.35)); leef(f,R,d,np.full(len(R),.30),np.array([0,0,-.7]),moss=.18,droop=.35)
            for i in range(5): an=-.85+.42*i; b_=np.array([.055*math.sin(an)*sd,-.05-.04*math.cos(an),-.90]); L_=(.30,.46,.52,.48,.36)[i]; d1=np.array([math.sin(an)*.55*sd,-.20,-1]); d1/=np.linalg.norm(d1); q=catmull([b_,b_+d1*L_*.42+[math.sin(an)*.06*sd,-.03,0],b_+d1*L_*.80+[0,-.01,0],b_+d1*L_+[-math.sin(an)*.05*sd,.05,-.05]],7); rr=np.linspace(.036,.010,len(q))*(1+.30*np.exp(-((np.linspace(0,1,len(q))-.36)/.06)**2)+.25*np.exp(-((np.linspace(0,1,len(q))-.68)/.06)**2)); o=tube('fing',q,rr,W2,10); o.parent=f; c_=catmull([q[-1],q[-1]+d1*.09,q[-1]+d1*.14+[0,.06,0]],6); o=tube('cl',c_,np.linspace(.012,.002,len(c_)),CL,8); o.parent=f
            l=empty('l',(sd*.20,0,1.36)); l.parent=s.root; q=catmull([(0,0,.06),(sd*.06,-.07,-.55),(sd*.02,.05,-1.24)],12); twist(l,q,[.19,.13,.12],3,5,ph=sd); R,d,Tn=around(q,[.19,.13,.12],int(500*n),(.0,.4)); leef(l,R,d,np.full(len(R),.30),np.array([0,0,-.7]),moss=.3,droop=.35)
            for i in range(6): an=-1.9+3.8*i/5; b_=np.array([sd*.02,.04,-1.20]); d1=np.array([math.sin(an),-math.cos(an),0]); L_=.34+.10*(i%2); q=catmull([b_,b_+d1*L_*.4+[0,0,-.05],b_+d1*L_*.8+[0,0,-.12],b_+d1*L_+[0,0,-.145]],7); o=tube('toe',q,np.linspace(.055,.008,len(q)),W2,10); o.parent=l
            s.arm.append((a,sd)); s.fore.append(f); s.leg.append(l)
    def set(s,o):
        g=o.get; t=g('t',0); arm=g('arm',[[.2,.1],[.2,.1]]); fo=g('fore',[.4,.4]); hd=g('head',[0,0,0]); wk=g('walk',None); S=g('s',1); s.root.location=B((g('x',0),g('y',0) or 0,g('z',0))); s.root.rotation_euler=(0,0,g('ry',0)); s.root.scale=(S,)*3
        s.bb.rotation_euler=(g('lean',0),-.03*math.sin(t*1.7),.04*math.sin(t*1.3)); s.bb.location=(0,0,(.03*math.sin(t*2) if wk is None else .1*abs(math.sin(wk*2*math.pi)))); s.hd.rotation_euler=(hd[0],-hd[2],hd[1])
        for i,(a,sd) in enumerate(s.arm):
            w=0 if wk is None else .7*math.sin(wk*2*math.pi+(math.pi if i else 0)); a.rotation_euler=Euler((-arm[i][0]+w,-sd*arm[i][1],0),'XYZ'); s.fore[i].rotation_euler=(-fo[i],0,0); s.leg[i].rotation_euler=(0 if wk is None else .75*math.sin(wk*2*math.pi+(0 if i else math.pi)),0,0)
        for q,P in s.F: k=P.shape[1]; w=(np.linspace(0,1,k)**1.6)[None,:]; r0=P[:,:1]; O=np.zeros_like(P); O[...,0]=(np.sin(2.1*t+r0[...,0]*4+r0[...,2]*2.3)*.045+np.sin(4.7*t+r0[...,2]*5)*.018)*w; O[...,1]=np.sin(1.7*t+r0[...,0]*3)*.03*w-(0 if wk is None else -.10)*w; setpos(q,P+O)
        fl=.85+.15*math.sin(t*7)*math.sin(t*3.1); s.EL.data.energy=7*fl*S*S; o0=s.root.location; return [o0+Vector((a*S*1.9,b_*S*1.6,c_*S)) for a in(-1,1) for b_ in(-1,1) for c_ in(-.1,4.75)]
def night(): world(color='#6a7cc4',strength=.95); light('SUN',(0,0,9),6.0,'#dfe6ff',.06,rot=(math.radians(50),0,math.radians(-38))); light('SUN',(0,0,9),4.2,'#7fa0ff',.1,rot=(math.radians(-60),0,math.radians(30)))
def eve(): world(color='#d88a90',strength=.55); light('SUN',(0,0,9),3.0,'#ff9a5a',.1,rot=(math.radians(-68),0,math.radians(-25))); light('SUN',(0,0,9),1.3,'#a0a8ff',.2,rot=(math.radians(60),0,math.radians(30)))
if __name__=='__main__':
    reset(); q=Root(arg('n',.7)); night(); cm=cam_new(); s=base(arg('W',400),arg('spp',6)); r=s.render; r.resolution_x=arg('W',400); r.resolution_y=arg('H',600); r.film_transparent=False; os.makedirs('look',exist_ok=True); cl=lambda k:dict(arm=[[.35*k,.22],[.35*k,.22]],fore=[.7*k,.7*k])
    TS=[(dict(t=1,**cl(1)),(1.2,-8.6,2.0),(0,0,2.2),36),(dict(t=1.4,walk=.2,lean=.16,**cl(1.3)),(1.6,-7.5,1.0),(0,0,2.2),34),(dict(t=1),(.5,-3.2,3.1),(0,-.2,3.2),46),(dict(t=1,arm=[[1,.9],[1,.9]],fore=[1.2,1.2],ry=.4),(-1.2,-8.0,1.8),(0,0,2.3),34)]
    for i,(o,a,b,l_) in enumerate(TS):
        if arg('i',-1) not in(-1,i): continue
        q.set({**o,'x':0,'z':0}); cm.location=a; cm.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler(); cm.data.lens=l_; print(i,look_png(f'look/r{i}.png',0,0),flush=True)
