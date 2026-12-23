# البالون والسلة فوگ الأرض (Cycles)
import os; R0=os.environ['C25D']; os.chdir(R0)
exec(open('quffaz/blender/quffaz.py').read().split('\nbake()')[0]); exec(open('x/blender/ins.py').read())
O={o.name:o for o in OUT}
for o in O.values(): o.hide_render=True
for n in ('gond','ropes'): O[n].hide_render=False
b=O['balon']; b.hide_render=False; b.location=V(0,8.6,0); b.scale=(1.45,)*3
for p in b.data.polygons: p.use_smooth=True
bm_=pmat('bmm',(236,240,248),0,.32); bm_.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.15; b.data.materials.clear(); b.data.materials.append(bm_)
def nodes(m): return m.node_tree.nodes, m.node_tree.links
e=ell((0,0,0),(1,1,1),WSU,sub=6); e.scale=(60,)*3; e.location=V(0,-67,-36)
for p in e.data.polygons: p.use_smooth=True
m=pmat('erth',(40,110,200),0,.7); N,L=nodes(m); B_=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord')
def noi(sc,det,off): a=N.new('ShaderNodeMapping'); a.inputs['Location'].default_value=off; L.new(tc.outputs['Object'],a.inputs[0]); q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=det; q.inputs['Roughness'].default_value=.62; L.new(a.outputs[0],q.inputs['Vector']); return q
def ramp(q,st):
    r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=st[0][0]; r.color_ramp.elements[0].color=(*st[0][1],1); r.color_ramp.elements[1].position=st[-1][0]; r.color_ramp.elements[1].color=(*st[-1][1],1)
    for p,c in st[1:-1]: x=r.color_ramp.elements.new(p); x.color=(*c,1)
    L.new(q.outputs[0],r.inputs[0]); return r
land=ramp(noi(3.4,9,(1.3,.4,2.2)),[(.40,(.02,.12,.42)),(.485,(.04,.28,.58)),(.50,(.52,.32,.14)),(.57,(.36,.2,.09)),(.64,(.14,.24,.08)),(.75,(.4,.26,.14))]); cl=ramp(noi(7.5,12,(5,2,1)),[(.52,(0,0,0)),(.66,(1,1,1))])
mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(cl.outputs[0],mx.inputs[0]); L.new(land.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.95,.97,1,1); L.new(mx.outputs[2],B_.inputs['Base Color']); L.new(mx.outputs[2],B_.inputs['Emission Color']); B_.inputs['Emission Strength'].default_value=.10; e.data.materials.clear(); e.data.materials.append(m)
for k,s0,pw in ((1.012,1.5,3.0),(1.022,.35,3.5)):
    a=ell((0,0,0),(1,1,1),WSU,sub=6); a.scale=(60*k,)*3; a.location=e.location; m2=bpy.data.materials.new('atm'); m2.use_nodes=True; N2,L2=nodes(m2); N2.clear(); out=N2.new('ShaderNodeOutputMaterial'); lw=N2.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; mt=N2.new('ShaderNodeMath'); mt.operation='POWER'; mt.inputs[1].default_value=pw*3; L2.new(lw.outputs['Facing'],mt.inputs[0]); em=N2.new('ShaderNodeEmission'); em.inputs[0].default_value=(.18,.5,1,1); em.inputs[1].default_value=s0; tr=N2.new('ShaderNodeBsdfTransparent'); ms=N2.new('ShaderNodeMixShader'); L2.new(mt.outputs[0],ms.inputs[0]); L2.new(tr.outputs[0],ms.inputs[1]); L2.new(em.outputs[0],ms.inputs[2]); L2.new(ms.outputs[0],out.inputs[0]); a.data.materials.clear(); a.data.materials.append(m2); a.visible_shadow=False
    for p in a.data.polygons: p.use_smooth=True
st=pmat('stm',(255,250,240),0,.9,3.0); so=[]
for i in range(260): x,y=R.uniform(-80,80),R.uniform(-30,90); so.append(ell((x,y,-110),(.09+.16*R.random()**3,)*3,st,sub=1))
join(so,'stars')
# الطيار (بدلة خضرا وخوذة) واگف بالباب
ju=pmat('ju',(104,122,74),0,.7); hw=pmat('hw',(240,242,246),0,.25); vs=pmat('vs',(30,44,70),.3,.06); rd=pmat('rdd',(206,62,48),0,.4); s_=.16
ell((0,s_+.82,.35),(.24,.36,.2),ju,sub=4); ell((0,s_+1.32,.35),(.25,.26,.25),hw,sub=4); ell((0,s_+1.33,.46),(.19,.17,.18),vs,sub=4)
for q in (-1,1): bar((q*.1,s_+.5,.35),(q*.11,s_+.03,.37),.075,ju,14); ell((q*.11,s_+.05,.43),(.08,.05,.13),BLK,sub=3); bar((q*.22,s_+1.0,.35),(q*.36,s_+.68,.46),.065,ju,14)
ell((.38,s_+.62,.48),(.13,.15,.1),OLV2,sub=3); ell((-.38,s_+.62,.48),(.08,.09,.07),OLV2,sub=3); box((0,s_+.86,.55),(.24,.12,.05),rd,.02)
cam=setup(540,960,10,(.004,.006,.018),.8,4); sunl((-.55,-.5,-.75),(1,.95,.86),4.2,.01); area((3,3,6),(0,1.5,0),2,(1,.9,.75),120); area((-5,-1,3),(0,1.5,0),3,(.35,.6,1),110)
def fn(t,u):
    a=-.55+.5*u; d=16-3.2*u; look(cam,(d*math.sin(a),2.2+2.6*u,d*math.cos(a)),(0,2.9-.5*u,0),50); e.rotation_euler=Euler((.5+t*.004,.2,.35))
shoot(788,837,fn,'quffaz/frames',3)
