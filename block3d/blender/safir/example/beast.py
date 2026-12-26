"""The thing at the end of the alley: a hill of fur with ram horns, round lamps for eyes and a mouth full of blunt teeth"""
from lib import *
S=lambda a,b,t: np.clip((t-a)/(b-a),0,1)**2*(3-2*np.clip((t-a)/(b-a),0,1))
def hair_mat(name,color,rough=0.35,c2=None):
    m=D.materials.new(name); m.use_nodes=True; n,l=nodes(m); n.clear(); h=n.new('ShaderNodeBsdfHairPrincipled'); h.parametrization='COLOR'; h.inputs['Color'].default_value=srgb(color); h.inputs['Roughness'].default_value=rough
    try: h.inputs['Radial Roughness'].default_value=0.4
    except Exception: pass
    try: h.inputs['Random Roughness'].default_value=0.3; h.inputs['Random Color'].default_value=0.3
    except Exception: pass
    o=n.new('ShaderNodeOutputMaterial'); l.new(h.outputs[0],o.inputs[0]); return m
def fur(name,C_,R,n,L,mat,keep=None,droop=0.55,seed=0,clump=0.5,k=7,width=0.0075,col=None,out=0.75,flow=(0,0,0)):
    r=np.random.default_rng(seed); C_=np.array(C_,float); R=np.array(R,float); q=r.normal(size=(int(n*2.2),3)); q/=np.linalg.norm(q,axis=1,keepdims=True)
    if keep is not None: q=q[keep(q)]
    q=q[:n]; n=len(q); nm=q/R; nm/=np.linalg.norm(nm,axis=1,keepdims=True); root=C_+q*R*0.97
    # clumps: every strand leans to the direction of its nearest guide
    g=q[r.choice(n,max(8,n//28),False)]; from_=np.empty(n,int)
    for i in range(0,n,4000): from_[i:i+4000]=np.argmax(q[i:i+4000]@g.T,axis=1)
    gd=r.normal(0,0.55,(len(g),3)); gl=r.uniform(0.65,1.3,len(g)); d=nm*out+gd[from_]*clump+r.normal(0,0.13,(n,3))+np.array(flow); d/=np.linalg.norm(d,axis=1,keepdims=True); ln=L*gl[from_]*r.uniform(0.8,1.15,n)
    t=np.linspace(0,1,k); P_=root[:,None]+d[:,None]*(ln[:,None]*t)[...,None]; P_[...,2]-=droop*(ln[:,None]*t**2)
    side=np.cross(d,nm+1e-6); P_+=side[:,None]*(0.10*ln[:,None]*np.sin(t*5+from_[:,None]*1.7)*t)[...,None]
    h=D.hair_curves.new(name); h.add_curves([k]*n); h.attributes['position'].data.foreach_set('vector',P_.reshape(-1).astype(np.float32)); ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); ra.data.foreach_set('value',np.tile(width*(1-0.85*t**1.5),n).astype(np.float32)); h.materials.append(mat); o=D.objects.new(name,h); return link(o,col)
def horn(M,base,s=1,col=None,size=1.0):
    t=np.linspace(0,1,70); a=0.35+t*3.5; R=0.62*(1-0.45*t); p=np.stack([s*(0.62*np.sin(t*2.55)-0.10*t),0.05-0.40*t*np.sin(t*2.6),0.50*t+0.95*t**1.5],-1)*size; r=0.225*size*(1-t)**0.70+0.012; r=r*(1+0.075*np.sign(np.sin(t*80))*np.abs(np.sin(t*80))**0.5*(1-t*0.7)); o=tube('horn',p+np.array(base),r,M['horn'],28,sx=0.86,col=col); return o
def claw_hand(M,wrist,tips,s=1,col=None,th=0.105):
    """fingers from a wrist to finger tips, knuckles raised, each ends in a blunt claw"""
    K=[]
    for i,(kn,mid,tip,cl) in enumerate(tips):
        p=catmull([wrist[i],kn,mid,tip],14); t=np.linspace(0,1,len(p)); r=th*(1-0.42*t)*(1+0.13*np.exp(-((t-0.36)/0.05)**2)+0.15*np.exp(-((t-0.68)/0.05)**2)); K.append(tube('fing',p,r,M['hide'],20,col=col)); q=catmull([p[-2],np.array(tip)+(np.array(cl)-np.array(tip))*0.45,cl],8); K.append(tube('claw',q,np.linspace(r[-1]*0.92,0.012,len(q)),M['claw'],14,col=col))
    return K
def materials():
    M={'horn':pbr('horn','#3a2f28',0.42,coat=0.25,coatr=0.3,bump=(7,0.7,0.05,9)),'hide':pbr('hide','#5a4036',0.85,spec=0.25,bump=(24,1.0,0.03,9)),'claw':pbr('claw','#cbb893',0.35,coat=0.5,bump=(9,0.3,0.02,6)),'tooth':pbr('tooth','#eadcb4',0.32,coat=0.6,sss=0.2,sssc=0.05,bump=(10,0.25,0.02,5)),'gum':pbr('gum','#2a0d10',0.5,coat=0.4),'skin':pbr('bskin','#1d1514',0.7)}
    return M,hair_mat('fur','#2b1d18',0.32)
def build(at=(0,11.4,6.2),scale=1.0,col=None,n=1.0,look=(0,-1,-0.42),glow='#ffd86a',open_=1.0,grin=1.0):
    M,H=materials(); x,y,z=at; c=np.array(at,float)
    sphere('bh',1,M['skin'],(x,y,z),64,(1.48,1.15,1.28),col=col); sphere('bb',1,M['skin'],(x,y+0.75,z-2.75),64,(3.3,1.55,2.35),col=col)
    fy=y-1.10
    # face mask: no fur over eyes and mouth
    ex,ez,er=0.56,0.22,0.335
    def keep(q):
        px,pz=q[:,0]*1.48,q[:,2]*1.28; f=q[:,1]<0; e=((np.abs(px)-ex)**2+(pz-ez)**2)<(er*1.12)**2; m=(np.abs(px)<0.98)&(np.abs(pz+0.50-0.18*(px/0.98)**2)<0.235); return ~(f&(e|m))
    fur('fh',(x,y,z),(1.48,1.15,1.28),int(30000*n),0.60,H,keep,0.75,1,0.55,col=col,width=0.0095); fur('fh2',(x,y,z),(1.46,1.13,1.26),int(16000*n),0.30,H,keep,0.35,2,0.4,col=col,width=0.0085)
    fur('fb',(x,y+0.75,z-2.75),(3.3,1.55,2.35),int(46000*n),0.85,H,lambda q:(q[:,2]>-0.35)&(q[:,1]<0.55),0.9,3,0.6,col=col,width=0.0115)
    eye=D.materials.new('beye'); eye.use_nodes=True; nn,l=nodes(eye); nn.clear()     # iris that burns at the rim
    tc=nn.new('ShaderNodeUVMap'); tc.uv_map='uv'; t=nn.new('ShaderNodeTexImage'); t.image=img(f'{HERE}/tex/beast_eye.png'); e=nn.new('ShaderNodeEmission'); e.inputs[1].default_value=5.0; g=nn.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=0.06; g.inputs[0].default_value=(0.12,0.12,0.12,1); a=nn.new('ShaderNodeAddShader'); o=nn.new('ShaderNodeOutputMaterial'); l.new(tc.outputs[0],t.inputs[0]); l.new(t.outputs[0],e.inputs[0]); l.new(e.outputs[0],a.inputs[0]); l.new(g.outputs[0],a.inputs[1]); l.new(a.outputs[0],o.inputs[0])
    d=Vector(look).normalized()
    for s in (-1,1):
        nu,nv=64,40; u,v=np.meshgrid(np.linspace(-np.pi,np.pi,nu),np.linspace(-np.pi/2,np.pi/2,nv),indexing='ij'); p=np.stack([np.sin(u)*np.cos(v),-np.cos(u)*np.cos(v),np.sin(v)],-1); uv=np.stack([0.5+u/np.pi*0.5*1.0,0.5+v/np.pi],-1); uv=np.stack([0.5+0.5*p[...,0]/(1+np.maximum(-p[...,1],-0.2)+0.35)*1.75,0.5+0.5*p[...,2]/(1+np.maximum(-p[...,1],-0.2)+0.35)*1.75],-1)
        o=mesh('eye',(p*er).reshape(-1,3),grid_faces(nu,nv),eye,uv=uv.reshape(-1,2),col=col); o.location=(x+s*ex,y-0.93,z+ez); o.rotation_euler=d.to_track_quat('-Y','Z').to_euler(); o.visible_shadow=False
        light('POINT',(x+s*ex*0.95,y-1.75,z+ez-0.12),26*open_,glow,0.25)
        # lids: two half shells that turn over the eyeball
        for up,oa in((1,58.0),(-1,46.0)):
            nu_,nv_=40,14; uu,vv=np.meshgrid(np.linspace(0,2*np.pi,nu_),np.linspace(0,np.pi/2,nv_),indexing='ij'); q_=np.stack([np.cos(uu)*np.cos(vv),np.sin(uu)*np.cos(vv),up*np.sin(vv)],-1)*er*1.07; o=surf('lid',q_,M['hide'],col=col); solid(o,0.022,1); an=math.radians(oa*open_-5*(1-open_)); o.location=(x+s*ex,y-0.93,z+ez); o.rotation_euler=Euler((-up*an,-s*math.radians(13 if up>0 else 4),0),'XYZ')
            t_=np.linspace(np.pi+0.05,2*np.pi-0.05,30); rm=tube('rim',np.stack([np.cos(t_)*er*1.10,np.sin(t_)*er*1.10,np.zeros(30)],-1),0.050 if up>0 else 0.036,M['hide'],12,col=col); rm.location=o.location; rm.rotation_euler=o.rotation_euler
        horn(M,(x+s*0.60,y-0.05,z+0.92),s,col,1.22)
        er_=tube('ear',catmull([(x+s*1.25,y-0.05,z+0.35),(x+s*1.75,y-0.18,z+0.22),(x+s*2.15,y-0.22,z-0.20)],12),np.interp(np.linspace(0,1,25),[0,0.35,1],[0.16,0.24,0.03]),M['hide'],18,sx=0.35,col=col)
    # mouth: a wide crescent with uneven blunt teeth
    gr_=0.05+0.95*grin; a=np.linspace(-1,1,44)*(0.72+0.28*grin); my=lambda q:y-1.13*np.sqrt(np.clip(1-(q*0.98/1.55)**2-0.17,0.05,1))-0.06; mz=lambda q:z-0.56+0.20*q*q
    top=np.stack([a*0.98,my(a),mz(a)+0.165*gr_*np.sqrt(np.maximum(1-(a/(0.72+0.28*grin))**2*0.98,0))],-1); bot=np.stack([a*0.98,my(a),mz(a)-0.185*gr_*np.sqrt(np.maximum(1-(a/(0.72+0.28*grin))**2*0.98,0))],-1); top[:,0]+=x; bot[:,0]+=x
    surf('gum',np.stack([top+np.array([0,0.05,0]),(top+bot)/2+np.array([0,0.16,0]),bot+np.array([0,0.05,0])],1),M['gum'],col=col); tube('lipt',top,0.055,M['hide'],12,col=col); tube('lipb',bot,0.060,M['hide'],12,col=col)
    r=np.random.default_rng(4)
    for row,(base,sg,nt) in enumerate(((top,-1,13),(bot,1,12))):
        for i in range(nt):
            q=(-0.86+1.72*(i+0.5)/nt)*(0.72+0.28*grin); p=np.array([np.interp(q,a,base[:,k]) for k in range(3)]); w=0.98*1.72/nt*0.5*r.uniform(0.82,1.02); h=r.uniform(0.17,0.25)*(1-0.45*q*q)*gr_; tt=np.linspace(0,1,9); o=lathe('tooth',[(max(w*(1-0.45*k_**1.7)*math.sqrt(max(1-k_**6,0)),1e-4),h*k_) for k_ in tt],M['tooth'],20,col=col); o.scale=(1,0.62,sg); o.location=(p[0],p[1]+0.015,p[2]-sg*0.02); o.rotation_euler=(0,r.normal(0,0.09)+0.12*q*sg*-1,0)
    return M
def eye_png(path):
    import cairosvg
    r=np.random.default_rng(1); s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs><radialGradient id="g"><stop offset="0" stop-color="#fff6c8"/><stop offset=".42" stop-color="#ffe07a"/><stop offset=".78" stop-color="#f7a52a"/><stop offset="1" stop-color="#a8460c"/></radialGradient></defs><rect width="512" height="512" fill="#3a1503"/><circle cx="256" cy="256" r="232" fill="url(#g)"/>'
    for i in range(90): a=r.uniform(0,6.283); r0=r.uniform(70,120); r1=r.uniform(150,228); s+=f'<path d="M{256+r0*math.cos(a):.1f},{256+r0*math.sin(a):.1f} L{256+r1*math.cos(a+0.03):.1f},{256+r1*math.sin(a+0.03):.1f}" stroke="#c9680f" stroke-width="{r.uniform(1.5,5):.1f}" opacity="{r.uniform(.12,.45):.2f}"/>'
    s+='<ellipse cx="256" cy="256" rx="50" ry="66" fill="#120500"/><circle cx="210" cy="196" r="26" fill="#fffdf0"/></svg>'; cairosvg.svg2png(s.encode(),write_to=path,output_width=512)
eye_png(f'{HERE}/tex/beast_eye.png')
if __name__=='__main__':
    reset(); build((0,0,6.2),n=arg('n',0.5)); world('studio_small_09',0.5); light('AREA',(-4,-7,9),900,'#ffffff',3,(0,0,5.5)); light('AREA',(3,5,11),1500,'#9cc4ff',3,(0,0,6)); camera((0,-11,1.5),(0,0,5.6),42); setup(480,560,16); render('out/beast.png')
