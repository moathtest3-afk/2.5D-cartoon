from org import *
src=open('s1.py').read(); 
W,H,spp,out=arg('W',540),arg('H',960),arg('spp',32),arg('out','out/s5.png'); reset(); R=np.random.default_rng(5)
exec(src[src.index('def card('):src.index('def brick(')])
def felt(name,c,scale=1.0):
    m=pbr(name,c,.95,sheen=.6,spec=.1); n,l=nodes(m); tc=n.new('ShaderNodeTexCoord'); a=n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=60*scale; a.inputs['Detail'].default_value=8; a.inputs['Distortion'].default_value=2.0; b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.55; b.inputs['Distance'].default_value=.02; l.new(tc.outputs['Object'],a.inputs['Vector']); l.new(a.outputs[0],b.inputs['Height']); l.new(b.outputs[0],P(m).inputs['Normal'])
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[6].default_value=srgb(c); r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.62,.62,.66,1); r.color_ramp.elements[1].color=(1.25,1.22,1.18,1); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.65; l.new(a.outputs[0],r.inputs[0]); l.new(r.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],P(m).inputs['Base Color']); return m
F={k:felt(k,c) for k,c in dict(sky='#1d2f7a',sky2='#2c4aa0',sand='#e0a050',s2='#d4843a',s3='#f0c070',s4='#c4643a',tq='#1fa3a0',red='#c8303a',cr='#f6ead0',gd='#f2b632',dk='#4a2a3a',gr='#3f8f5a').items()}
YA={k:pbr('y'+k,c,.8,sheen=.4,bump=(60,.6,.02)) for k,c in dict(cr='#fff0d0',gd='#f2b632',rd='#c8303a',nv='#141c48',tq='#38c0c0',wh='#ffffff').items()}
def yarn(p,r,m,n=8,tw=30):      # two plies twisted together
    p=np.asarray(p,float); T,N,B=frames(p); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; g=np.linspace(0,s[-1],max(8,int(s[-1]/r*1.3))); I=lambda A: np.stack([np.interp(g,s,A[:,i]) for i in range(3)],1); a=g/r*.55
    for k in(0,math.pi): tube('y',I(p)+(I(N)*np.cos(a+k)[:,None]+I(B)*np.sin(a+k)[:,None])*r*.5,r*.62,m,n)
def stitch(p,m,L=.13,r=.018):   # running stitch
    p=np.asarray(p,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; 
    for a in np.arange(0,s[-1],L*1.7): g=np.linspace(a,min(a+L,s[-1]),5); tube('s',np.stack([np.interp(g,s,p[:,i]) for i in range(3)],1),r,m,6)
# quilted sky cloth with folds
u,v=np.meshgrid(np.linspace(-9,9,120),np.linspace(-2,17,120),indexing='ij'); wy=9+.30*np.sin(u*1.3+.4*np.sin(v*.6))+.16*np.sin(u*3.1+v*.35); surf('sky',np.stack([u,wy,v],-1),F['sky'])
for k in range(9): t=np.linspace(-7,7,90); z=3.6+k*1.25+.55*np.sin(t*.7+k*.8); stitch(np.stack([t,9-.22+.30*np.sin(t*1.3+.4*np.sin(z*.6))+.16*np.sin(t*3.1+z*.35)-.12,z],1),YA['tq'] if k%3==1 else YA['wh'],.22,.022)
# stuffed moon, stars and wool clouds on threads
def puffs(sh,m,y,th=.35,seam=None):
    o=cut(sh,m,y,th,th*.46); 
    for q in o: q.data.bevel_resolution=6
    if seam: c=np.array(sh.buffer(-.10).exterior.coords); stitch(np.stack([c[:,0],np.full(len(c),y-th/2-.012),c[:,1]],1),seam,.12,.016)
mo=Point(-1.75,8.2).buffer(1.15,40).difference(Point(-1.15,8.55).buffer(.92,40)); puffs(mo,F['gd'],5.6,.5,YA['rd']); tube('th',[(-2.3,5.6,9.1),(-2.3,5.6,14)],.012,YA['wh'],5)
for x,z,r in((.35,9.6,.42),(2.6,9.0,.34),(-3.1,6.4,.30),(3.1,7.1,.27),(1.6,8.0,.22),(-.4,7.3,.2),(-3.0,10.2,.3)):
    a0=R.uniform(0,1); puffs(Polygon([(x+(r if k%2==0 else r*.48)*math.sin(k*math.pi/5+a0*.4),z+(r if k%2==0 else r*.48)*math.cos(k*math.pi/5+a0*.4)) for k in range(10)]).buffer(.04),[F['gd'],F['cr'],F['red']][int(x*7)%3],5.4,.26,YA['nv']); tube('th',[(x,5.4,z+r*.8),(x,5.4,14)],.010,YA['wh'],5)
def cloud(cx,y,cz,w,n,s):
    me=sphere('c0',1,felt('wool','#f7f2ea',.5),(0,0,-50),20).data
    for i in range(n): t=R.uniform(-1,1); r=s*R.uniform(.45,1)*(1.1-.6*abs(t)); inst(me,Matrix.Translation((cx+t*w,y+R.normal(0,.12),cz+R.uniform(0,.6)*s*(1-abs(t))))@Matrix.Diagonal((r,r*.8,r*.85,1)))
cloud(-2.9,2.6,5.0,1.1,16,.46); cloud(3.2,3.4,5.6,1.0,14,.42); cloud(2.3,-1.9,.55,1.3,22,.42); cloud(-2.35,-2.0,.35,1.15,20,.42)
# patchwork dunes and the cushion city
for k,(y,z,m,a) in enumerate(((6.6,1.9,'s4',.5),(5.0,1.35,'s2',.42),(3.0,.75,'sand',.32),(1.0,.15,'s3',.26))):
    t=np.linspace(-6,6,60); top=z+a*np.sin(t*.8+k*1.9)+.15*np.sin(t*1.9+k); sh=Polygon(list(zip(t,top))+[(6,-3),(-6,-3)]); cut(sh,F[m],y,.5,.2); stitch(np.stack([t,np.full(60,y-.27),top-.22],1),YA['cr'] if k%2 else YA['rd'],.17,.02)
def house(x,y,z,w,h,m,kind=0):
    o=box('h',(w,.8,h),F[m],.12,6,loc=(x,y,z+h/2)); f=y-.415
    e=.08; stitch([(x-w/2+e,f,z+.1),(x-w/2+e,f,z+h-e),(x+w/2-e,f,z+h-e),(x+w/2-e,f,z+.1)],YA['cr'],.10,.014)
    dw=w*.3; dr=sbox(x-dw/2,z+.05,x+dw/2,z+h*.36).union(Point(x,z+h*.36).buffer(dw/2,16)); cut(dr,F['dk'],f,.05,.02)
    for s in(-1,1): q=Point(x+s*w*.25,z+h*.72).buffer(w*.10,12); cut(q,[F['gd'],F['tq']][int(R.integers(2))],f,.06,.02)
    if kind==1:
        r=w*.46; lathe('d',[(r,0),(r*1.05,r*.35),(r*.98,r*.75),(r*.72,r*1.15),(r*.35,r*1.45),(.04,r*1.75)],F['tq'],40,loc=(x,y,z+h-.03)); sphere('pm',.10,F['red'],(x,y,z+h+r*1.8),16)
        for k in range(6): a=k/6*math.pi+math.pi; g=np.linspace(.05,1.35,14); pr=np.interp(g,[0,.35,.75,1.15,1.45],[r,r*1.05,r*.98,r*.72,r*.35]); stitch(np.stack([x+(pr+.012)*np.cos(a),y+(pr+.012)*np.sin(a),z+h+g*r],1),YA['gd'],.08,.013)
    elif kind==2: [box('cr',(w/4.4,.8,.18),F[m],.05,4,loc=(x-w/2+w*(i+.5)/4,y,z+h+.07)) for i in(0,1.5,3)]
for x,y,z,w,h,m,k in((-2.6,5.6,1.2,1.1,1.5,'cr',1),(-1.2,5.7,1.1,.9,1.3,'red',2),(.2,5.6,1.0,1.2,1.7,'s3',1),(1.7,5.7,1.2,.9,1.2,'cr',2),(2.9,5.6,1.3,1.1,1.6,'tq',2),(-2.0,3.6,.5,1.0,1.2,'s3',2),(2.2,3.6,.35,1.2,1.35,'cr',1),(-3.1,1.7,-.1,1.0,1.3,'red',1),(3.05,1.7,-.2,1.0,1.2,'s3',2)): house(x,y,z,w,h,m,k)
for x,y,z in((-1.05,3.4,.6),(1.2,3.3,.5),(3.4,3.2,.6),(-2.2,1.5,.2)):
    tube('tr',catmull([(x,y,z-.4),(x+.06,y,z+.6),(x-.02,y,z+1.2)],8),.07,F['s4'],10)
    for i in range(7): a=math.radians(-15+35*i); cut(blob([(x,z+1.2),(x+.32*math.cos(a)-.08*math.sin(a),z+1.28+.30*math.sin(a)+.1),(x+.72*math.cos(a),z+1.15+.5*math.sin(a)),(x+.32*math.cos(a)+.08*math.sin(a),z+1.12+.28*math.sin(a))]).buffer(.02),F['gr'],y-.1-.02*i,.06,.025)
card('jinn',5.15,(.08,.9,1.65),rough=.62,bump=1.0,rot=.05); card('rider',2.75,(-.10,-1.5,.72),rough=.62,bump=1.0,rot=-.05)
light('AREA',(-4.5,-6,8.5),700,'#ffd9a8',2.0,target=(0,1,3)); light('AREA',(5,-3,6),190,'#7aa0ff',3,target=(0,2,3)); light('AREA',(0,6.5,-.2),0,'#ffffff',1); light('AREA',(0,-8,2),90,'#ffc8a0',5,target=(0,0,3)); light('POINT',(0,4.4,4.2),120,'#ffb060',.8); world(color='#20306a',strength=.55)
camera((0,-11.5,3.2),(0,0,3.75),36/2/math.tan(math.radians(19.2)),fstop=1.1 if 0 else 2.0,focus=(0,-1.2,3)); setup(W,H,spp,bounces=4,exposure=.95); render(out)
