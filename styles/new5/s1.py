from org import *
import os
W,H,spp,out=arg('W',540),arg('H',960),arg('spp',32),arg('out','out/s1.png')
s=reset(); R=np.random.default_rng(4)
def card(name,h,loc,rough=.75,emit=0,bump=1.0,vis=True,rot=0,flat=False):
    i=img(f'art/{name}.png'); w=h*i.size[0]/i.size[1]; m=pbr(name,rough=rough,spec=.25); n,l=nodes(m); b=P(m); t=imgtex(m,f'art/{name}.png',None,False,'CLIP'); l.new(t.outputs['Alpha'],b.inputs['Alpha'])
    if flat: b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Specular IOR Level'].default_value=0; l.new(t.outputs['Color'],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    else:
        ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=9; ns.inputs['Detail'].default_value=5; tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.35); l.new(tc.outputs['Object'],mp.inputs[0]); l.new(mp.outputs[0],ns.inputs['Vector']); h_=n.new('ShaderNodeHueSaturation'); mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.7; mr.inputs[3].default_value=.82; mr.inputs[4].default_value=1.16; l.new(ns.outputs[0],mr.inputs[0]); l.new(mr.outputs[0],h_.inputs['Value']); l.new(t.outputs['Color'],h_.inputs['Color']); l.new(h_.outputs[0],b.inputs['Base Color'])
        nt=imgtex(m,f'art/{name}_n.png',None,True,'CLIP'); nm=n.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value=bump; l.new(nt.outputs['Color'],nm.inputs['Color']); l.new(nm.outputs[0],b.inputs['Normal'])
        if emit: l.new(t.outputs['Color'],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    o=mesh(name,[(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[(0,1,2,3)],m,uv=[(0,0),(1,0),(1,1),(0,1)],smooth=False,loc=loc,rot=(0,0,rot)); o.visible_shadow=vis; return o
def brick(name,c1,c2,mo,sc=2.2,bs=.5):
    m=pbr(name,rough=.92,spec=.2); n,l=nodes(m); tc=n.new('ShaderNodeTexCoord'); b=n.new('ShaderNodeTexBrick'); b.inputs['Color1'].default_value=srgb(c1); b.inputs['Color2'].default_value=srgb(c2); b.inputs['Mortar'].default_value=srgb(mo); b.inputs['Scale'].default_value=sc; b.inputs['Mortar Size'].default_value=.018; b.inputs['Mortar Smooth'].default_value=.6; b.inputs['Bias'].default_value=-.1
    ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=2.2; ns.inputs['Detail'].default_value=8; ad=n.new('ShaderNodeVectorMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=(.10,.10,.10); l.new(ns.outputs['Color'],ad.inputs[0]); l.new(tc.outputs['UV'],ad.inputs[2]); l.new(tc.outputs['Object'],ns.inputs['Vector']); l.new(ad.outputs[0],b.inputs['Vector']); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.75; rm=n.new('ShaderNodeValToRGB'); rm.color_ramp.elements[0].position=.32; rm.color_ramp.elements[0].color=(.35,.33,.40,1); rm.color_ramp.elements[1].position=.66; rm.color_ramp.elements[1].color=(1.15,1.1,1,1); l.new(ns.outputs[0],rm.inputs[0]); l.new(b.outputs['Color'],mx.inputs[6]); l.new(rm.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],P(m).inputs['Base Color'])
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bs; bp.inputs['Distance'].default_value=.05; bp.invert=True; l.new(b.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs[0],P(m).inputs['Normal']); return m
BR=brick('br','#b27a4a','#8f5a38','#5c4334'); FL=brick('fl','#8a7464','#6c5a52','#3a3030',1.5,.7); WD=pbr('wd','#6a4026',.75,bump=(14,.5,.03)); WD2=pbr('wd2','#452a1e',.8,bump=(14,.5,.03)); CL=pbr('cl','#b8693c',.8,bump=(20,.3,.02)); CL2=pbr('cl2','#7d5a3c',.8,bump=(20,.3,.02))
def wall(a,b,h,m,z=0): L=math.hypot(b[0]-a[0],b[1]-a[1]); return mesh('w',[(*a,z),(*b,z),(*b,h),(*a,h)],[(0,1,2,3)],m,uv=[(0,0),(L,0),(L,h-z),(0,h-z)],smooth=False)
mesh('fl',[(-8,-9,0),(8,-9,0),(8,30,0),(-8,30,0)],[(0,1,2,3)],FL,uv=[(0,0),(16,0),(16,39),(0,39)],smooth=False)
# left house turns a corner: its front wall carries the shadow
wall((-6,2.2),(.78,2.2),7.2,BR); wall((.78,2.2),(.78,14),7.2,BR); wall((2.75,-3),(2.75,14),8,BR); wall((-2.9,-4),(-2.9,2.2),7,BR); wall((-1,14),(5,14),5,BR)
for x,y,z,q in((2.35,3.4,4.0,-1),(1.0,6.2,3.9,1),(2.35,8.0,4.0,-1)):   # shanasheel boxes
    box('sh',(.85,2.0,2.1),WD,.03,loc=(x,y,z+1)); box('sh',(1.0,2.2,.14),WD2,.03,loc=(x,y,z)); box('sh',(1.05,2.3,.16),WD2,.03,loc=(x,y,z+2.1))
    for k in range(3): box('g',(.05,.42,1.1),emis('win',['#ffb648','#ff8a3a','#ffd070'][k],.9),.02,loc=(x+q*.43,y-.62+.62*k,z+1.1)); box('g',(.42/1.4,.05,1.1),emis('win2','#ffb648',.8),.02,loc=(x-.2+.2*k,y-1.0,z+1.1))
box('door',(.10,1.3,2.5),WD2,.03,loc=(2.7,4.4,1.25)); box('beam',(3.4,.24,.24),WD2,.04,loc=(1.7,10.5,3.9))
for z in(6.6,): [tube('log',[(-6+.8*i+.3,2.5,z),(-6+.8*i+.3,1.75,z)],.09,WD2,10) for i in range(8)]
jar=lambda x,y,k,m: lathe('jar',[(.12*k,0),(.30*k,.16*k),(.40*k,.45*k),(.34*k,.75*k),(.17*k,.93*k),(.16*k,1.02*k),(.23*k,1.10*k),(.21*k,1.10*k),(.12*k,1.0*k)],m,40,loc=(x,y,0))
jar(-2.15,1.4,1.15,CL); jar(-1.45,1.75,.8,CL2); jar(2.25,1.2,1.0,CL2); jar(-2.5,-1.6,1.0,CL2)
for i in range(3): box('cr',(.7,.6,.5),WD,.02,loc=(2.2,-1.0+.05*i,.25+.5*i) if i<1 else (2.25,-.2,.25))
tube('wire',catmull([(-2.9,-1,5.6),(0,1,4.9),(2.8,2,5.5)],20),.018,WD2,6)
for i,t in enumerate(np.linspace(.12,.88,7)): x=-2.9+5.7*t; z=5.6-2.6*t*(1-t); box('fl',(.34,.02,.42),pbr(f'f{i%4}',['#b03a2e','#e0b050','#2f7a74','#e8dcc2'][i%4],.9),.004,loc=(x,-1+3*t,z-.22),rot=(.2,0,R.normal(0,.12)))
G=card('guard',3.55,(.80,-.75,-.05),rot=.06); K=card('kitten',1.0,(-.98,-1.25,-.02),rot=-.06)
LPt=(-.135,-.95,2.17); lan=card('lantern',.66,(LPt[0]+.02,-.98,LPt[2]-.64),emit=0,vis=False); m=lan.data.materials[0]; P(m).inputs['Emission Strength'].default_value=2.0
n,l=nodes(m); t=[q for q in n if q.type=='TEX_IMAGE' and '_n.png' not in q.image.name][0]; l.new(t.outputs['Color'],P(m).inputs['Emission Color'])
B=card('beast',4.75,(-.95,2.13,.02),flat=True,emit=.9,vis=False)
mb=B.data.materials[0]; nn,ll=nodes(mb); tb=[q for q in nn if q.type=='TEX_IMAGE'][0]; mu=nn.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.86; ll.new(tb.outputs['Alpha'],mu.inputs[0]); ll.new(mu.outputs[0],P(mb).inputs['Alpha'])
light('POINT',(LPt[0],-1.35,LPt[2]-.40),120,'#ffb066',.12); light('POINT',(LPt[0]-.3,.5,2.3),130,'#ffac5c',.3); light('POINT',(1.7,7.5,2.4),90,'#ff8a3a',.3)
light('AREA',(1.7,12.5,8.5),900,'#4d7dff',4,target=(1.4,-1,.6)); light('AREA',(5,-5,7),260,'#5a78d8',4,target=(0,0,1)); light('AREA',(3.0,.6,4.4),150,'#6d9bff',1.4,target=(1,-.8,2)); light('POINT',(.05,-2.2,2.75),16,'#ffc890',.3); light('AREA',(-1,-8,3),130,'#ffb878',4,target=(0,0,1.5))
sphere('moon',1.5,emis('moon','#fff0c8',1.5),(5.6,30,17.6),40)
world(color='#16245c',strength=.9); camera((-.05,-9.6,1.75),(0,0,2.42),36/2/math.tan(math.radians(15.4))*1.0,focus=8.7,fstop=2.0) if 0 else camera((-.05,-9.6,1.75),(0,0,2.62),36/2/math.tan(math.radians(20.6)))
setup(W,H,spp,bounces=5,exposure=.55); render(out)
