from org import *
from shapely.ops import voronoi_diagram
from shapely.geometry import MultiPoint
W,H,spp,out=arg('W',540),arg('H',960),arg('spp',40),arg('out','out/s4.png'); reset(); R=np.random.default_rng(12)
S=.00365; OX,OZ=560,1000
q=lambda pts: [((x-OX)*S,(OZ-y)*S) for x,y in pts]
_g={}
def glass(h):
    if h in _g: return _g[h]
    m=bpy.data.materials.new('gl'+h); m.use_nodes=True; n,l=nodes(m); n.clear(); o=n.new('ShaderNodeOutputMaterial'); tr=n.new('ShaderNodeBsdfTransparent'); tl=n.new('ShaderNodeBsdfTranslucent'); gs=n.new('ShaderNodeBsdfGlossy'); em=n.new('ShaderNodeEmission'); gs.inputs['Roughness'].default_value=.12
    c=np.array(srgb(h)[:3]); oi=n.new('ShaderNodeObjectInfo'); hs=n.new('ShaderNodeHueSaturation'); hs.inputs['Color'].default_value=(*np.clip(c**1.35,0,1),1); hs.inputs['Saturation'].default_value=1.15; mr=n.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.68; mr.inputs[4].default_value=1.35; l.new(oi.outputs['Random'],mr.inputs[0]); l.new(mr.outputs[0],hs.inputs['Value']); m2=n.new('ShaderNodeMapRange'); m2.inputs[3].default_value=.475; m2.inputs[4].default_value=.525; l.new(oi.outputs['Random'],m2.inputs[0]); l.new(m2.outputs[0],hs.inputs['Hue'])
    ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=7; ns.inputs['Detail'].default_value=4; ns.inputs['Distortion'].default_value=1.5; tc=n.new('ShaderNodeTexCoord'); l.new(tc.outputs['Object'],ns.inputs['Vector']); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.55; rp=n.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.3; rp.color_ramp.elements[0].color=(.35,.35,.4,1); rp.color_ramp.elements[1].position=.62; rp.color_ramp.elements[1].color=(1.5,1.5,1.4,1); l.new(ns.outputs[0],rp.inputs[0]); l.new(hs.outputs[0],mx.inputs[6]); l.new(rp.outputs[0],mx.inputs[7]); C=mx.outputs[2]
    for b in(tr,tl,em): l.new(C,b.inputs[0])
    em.inputs[1].default_value=.45; bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.02; l.new(ns.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],gs.inputs['Normal'])
    a=n.new('ShaderNodeMixShader'); a.inputs[0].default_value=.55; l.new(tr.outputs[0],a.inputs[1]); l.new(tl.outputs[0],a.inputs[2]); ad=n.new('ShaderNodeAddShader'); l.new(a.outputs[0],ad.inputs[0]); l.new(em.outputs[0],ad.inputs[1]); fr=n.new('ShaderNodeFresnel'); fr.inputs[0].default_value=1.6; l.new(bp.outputs[0],fr.inputs['Normal']); b=n.new('ShaderNodeMixShader'); l.new(fr.outputs[0],b.inputs[0]); l.new(ad.outputs[0],b.inputs[1]); l.new(gs.outputs[0],b.inputs[2]); lp=n.new('ShaderNodeLightPath'); t2=n.new('ShaderNodeBsdfTransparent'); v=np.clip(c,.012,1)**.62; t2.inputs[0].default_value=(*(v/max(v.max(),1e-3)),1); z=n.new('ShaderNodeMixShader'); l.new(lp.outputs['Is Shadow Ray'],z.inputs[0]); l.new(b.outputs[0],z.inputs[1]); l.new(t2.outputs[0],z.inputs[2]); l.new(z.outputs[0],o.inputs[0]); _g[h]=m; return m
LEAD=pbr('lead','#17151c',.35,metal=.9,bump=(30,.3,.01)); GOLD=pbr('gold','#c98a2a',.3,metal=1)
def split(shape,size):
    x0,y0,x1,y1=shape.bounds; n=max(1,int(shape.area/size/size))
    if n<2: return [shape]
    P=[]; 
    while len(P)<n:
        c=max(((lambda p:(min([math.hypot(p[0]-a,p[1]-b) for a,b in P] or [9]),p))((R.uniform(x0,x1),R.uniform(y0,y1))) for _ in range(6)),key=lambda t:t[0])[1]; P.append(c)
    out=[]
    for v in voronoi_diagram(MultiPoint(P),envelope=sbox(x0-1,y0-1,x1+1,y1+1)).geoms:
        g=v.intersection(shape); out+=[k for k in getattr(g,'geoms',[g]) if k.geom_type=='Polygon' and k.area>2e-4]
    return out
def figure(parts,y,lw=.021,th=.05):
    done=None; panes=[]; vis=[]
    for sh,c,sz in reversed(parts):             # nearest part first
        v=sh if done is None else sh.difference(done); done=sh if done is None else done.union(sh); vis.append((v,c,sz))
    for v,c,sz in vis:
        for g in(getattr(v,'geoms',[v])):
            if g.geom_type!='Polygon' or g.area<4e-4: continue
            for p in split(g,sz):
                b=p.buffer(-lw*.5,join_style=1)
                for k in getattr(b,'geoms',[b]):
                    if k.geom_type=='Polygon' and k.area>1.5e-4: cut(k,glass(c),y+R.uniform(-.006,.006),.03,.009); panes.append(k)
    net=done.buffer(lw*.8).difference(unary_union(panes).buffer(-.003)); cut(net,LEAD,y,th,.015)
B=lambda pts: blob(q(pts)); E=lambda x,y,rx,ry,r=0: ell2(q([(x,y)])[0],rx*S,ry*S,-r); L=lambda pts,rs: limb(q(pts),[r*S for r in rs])
P=[]
# wing: three rows of feathers fanning up
def feather(x,y,a,l,w,c,sz): a=math.radians(a); d=np.array([math.cos(a),-math.sin(a)]); n=np.array([-d[1],d[0]]); o=np.array([x,y]); P.append((B([tuple(o),tuple(o+d*l*.35+n*w),tuple(o+d*l*.8+n*w*.9),tuple(o+d*l),tuple(o+d*l*.8-n*w*.9),tuple(o+d*l*.35-n*w)]),c,sz))
for i in range(9): feather(660+i*9,470,97-i*12.2,690-i*34,42,['#0fae9e','#16c9d8'][i%2],.26)
for i in range(8): feather(660+i*8,480,94-i*12.6,500-i*24,38,['#22d07a','#8fe04a'][i%2],.22)
for i in range(7): feather(665+i*8,490,90-i*12.6,330-i*14,34,['#ffe04a','#ffb52e'][i%2],.2)
# tail, far legs, body
P+=[(L([(860,520),(960,560),(1010,480),(985,390),(1020,330)],[26,22,18,16,14]),'#ff9a1f',.16),(E(1030,300,42,60,20),'#d81e3a',.15)]
for a in(([(470,600),(500,760),(480,930)],[62,46,40]),([(770,600),(740,740),(770,930)],[74,50,40])): P.append((L(*a),'#b8480f',.2))
P+=[(E(462,945,56,30),'#d8761a',.2),(E(752,945,56,30),'#d8761a',.2),(B([(330,480),(420,410),(600,400),(760,410),(860,480),(880,590),(810,670),(620,660),(450,680),(350,620)]),'#ff9a1f',.25),(E(620,590,150,60),'#ffc23a',.24)]
for a in(([(400,600),(370,770),(390,930)],[76,54,44]),([(830,590),(870,740),(850,930)],[86,56,44])): P.append((L(*a),'#ffae2a',.22))
P+=[(E(364,950,64,34),'#ffd76a',.2),(E(826,950,64,34),'#ffd76a',.2)]
# girl
P+=[(B([(610,410),(650,250),(700,228),(752,250),(800,420),(740,452),(670,450)]),'#c01fd0',.17),(L([(742,280),(812,226),(836,150)],[24,20,16]),'#e24ae8',.15),(E(838,128,20,22),'#f2b07a',.3),(L([(664,290),(610,346),(560,372)],[24,20,16]),'#e24ae8',.15),(E(548,378,20,20),'#f2b07a',.3)]
P+=[(B([(610,190),(618,80),(700,28),(784,78),(800,190),(830,290),(770,270),(700,236),(640,270),(580,300)]),'#a8123e',.15),(E(702,150,72,74),'#f7bd8a',.4),(B([(626,140),(640,84),(704,60),(770,88),(778,140),(740,104),(690,98)]),'#e0245e',.16)]
star=[(838+ (62 if k%2==0 else 27)*math.sin(k*math.pi/5),44-(62 if k%2==0 else 27)*math.cos(k*math.pi/5)) for k in range(10)]; P.append((Polygon(q(star)),'#fff0a0',.13))
# mane and face
for ring,(n,r0,l,w,cs) in enumerate(((17,110,150,36,('#c4122c','#8e0f3a')),(15,90,105,34,('#ff5a1f','#e0301f')))):
    for i in range(n): feather(300+math.cos(i/n*2*math.pi+ring*.2)*r0*.6,400-math.sin(i/n*2*math.pi+ring*.2)*r0*.6,math.degrees(i/n*2*math.pi+ring*.2),l+40,w,cs[i%2],.2)
P+=[(E(205,300,36,38),'#ff9a1f',.2),(E(395,300,36,38),'#ff9a1f',.2),(E(300,400,122,126),'#ffb52e',.16),(B([(270,300),(300,280),(330,300),(326,400),(300,420),(274,400)]),'#ffe07a',.2),(E(262,452,48,40),'#ffe9b0',.3),(E(338,452,48,40),'#ffe9b0',.3),(B([(248,488),(300,478),(352,488),(336,540),(300,556),(264,540)]),'#7a0f20',.3),(E(300,532,24,16),'#ff5a6a',.3),(B([(268,398),(332,398),(300,436)]),'#5a1430',.3)]
for s in(-1,1): P+=[]
figure(P,0)
INK=pbr('ink','#0c0a10',.6)
def ink(sh): cut(sh,INK,-.03,.02,.004)
for s in(-1,1):
    cut(B([(300+s*20,376),(300+s*48,340),(300+s*96,344),(300+s*78,392)]),INK,-.030,.02,.004); cut(B([(300+s*30,374),(300+s*52,350),(300+s*84,352),(300+s*70,384)]),emis('ey','#ffd83a',1.0),-.048,.016,.003); cut(E(300+s*57,366,6,14),INK,-.062,.012,.002); ink(stroke(q([(300+s*14,346),(300+s*52,322),(300+s*104,314)]),11*S)); ink(Polygon(q([(300+s*34-9,486),(300+s*34+9,486),(300+s*34,516)])).buffer(.001)) if 0 else None
    cut(Polygon(q([(300+s*34-10,486),(300+s*34+10,486),(300+s*32,520)])),glass('#fff6e0'),-.03,.02,.004); [ink(Point(*q([(300+s*(30+k*16),448+(k%2)*12)])[0]).buffer(.009)) for k in range(3)]
    ink(E(702+s*30,150,11,15)); cut(ell2(q([(702+s*30-3,144)])[0],4*S,5*S),emis('w','#ffffff',1.5),-.045,.01,.002); ink(stroke(q([(702+s*14,124),(702+s*32,116),(702+s*50,124)]),6*S))
ink(stroke(q([(676,180),(702,196),(730,178)]),7*S))
# the hall
ST=pbr('st','#6d6478',.75,bump=(5,.5,.05)); FL=pbr('fl','#8d8794',.30,spec=.5,bump=(3,.12,.02)); ob=[]
mesh('fl',[(-9,-9,0),(9,-9,0),(9,12,0),(-9,12,0)],[(0,1,2,3)],FL,smooth=False)
for i in range(9):
    for j in range(12): 
        if (i+j)%2: mesh('t',[(-4.5+i,-8+j,.002),(-3.5+i,-8+j,.002),(-3.5+i,-7+j,.002),(-4.5+i,-7+j,.002)],[(0,1,2,3)],pbr('fd','#4c4658',.28,spec=.5),smooth=False)
wc=(0,5.0); wr=2.55; wall=sbox(-6,0,6,12).difference(Point(*wc).buffer(wr,48)); ob+=cut(wall,ST,4.2,.6,.06)
for r_,m_ in((wr+.12,ST),(wr+.02,GOLD)): a=np.linspace(0,2*np.pi,80); ob.append(tube('rg',np.stack([wc[0]+r_*np.cos(a),np.full(80,3.85),wc[1]+r_*np.sin(a)],1),.13 if m_ is ST else .05,m_,12,cap=False))
RP=[]; cols=['#0e2c7a','#14225f','#0b4766','#2c175c','#11357c','#0f5468','#20206c','#43205c']
for ring,(r0,r1,n) in enumerate(((1.95,2.55,24),(1.3,1.95,16),(.62,1.3,12),(0,.62,8))):
    for i in range(n):
        a=np.linspace(i/n,(i+1)/n,8)*2*np.pi+ring*.13; s_=Polygon([(wc[0]+r1*math.cos(t),wc[1]+r1*math.sin(t)) for t in a]+[(wc[0]+r0*math.cos(t),wc[1]+r0*math.sin(t)) for t in a[::-1]]) if r0 else Polygon([wc]+[(wc[0]+r1*math.cos(t),wc[1]+r1*math.sin(t)) for t in a]); RP.append((s_.buffer(0),cols[(i*3+ring)%8],9))
bf=set(D.objects); figure(RP,4.0,.05,.10)
for o in set(D.objects)-bf: o.visible_shadow=False
for sd in(-1,1):
    for y in(-1.2,2.0): ob.append(lathe('pl',[(.55,0),(.55,.3),(.40,.42),(.34,.6),(.31,5.4),(.36,5.6),(.56,6.0),(.56,6.3)],ST,48,loc=(sd*3.05,y,0))); 
    a=np.linspace(0,math.pi,40); ob.append(tube('ac',np.stack([np.full(40,sd*3.05),.4+1.6*np.cos(a),6.3+1.6*np.sin(a)],1),.26,ST,10)); ob.append(box('sw',(.4,14,12),ST,.02,loc=(sd*4.6,0,6)))
box('ped',(4.1,1.1,.20),ST,.04,loc=(0,0,-.09)); bk=sphere('back',14,emis('sky','#bcd4ff',2.6),(0,24,5),40,scale=(1,.3,1)); bk.visible_shadow=False
for o in ob[1:]: o.visible_shadow=False
light('SUN',(0,0,0),8,'#ffe6c0',.006,target=(.10,-1,-.80)); light('AREA',(0,-7,5),50,'#6a7ad0',5,target=(0,0,2)); light('AREA',(-4,-2,7),90,'#ff9a60',2,target=(0,1,1)); world(color='#1a1838',strength=.35)
camera((0,-11.2,2.6),(0,0,2.12),36/2/math.tan(math.radians(18.8))); setup(W,H,spp,bounces=4,exposure=.2); bpy.context.scene.cycles.transparent_max_bounces=16; render(out)
