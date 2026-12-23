# أي لقطة من story.js تنرندر ببلندر (Cycles) بنفس الكاميرا والشخصيات والأغراض.
# python3 x/blender/bridge.py <مشروع> "a-b,c-d"  -> <مشروع>/br/%05d.png    RES=540 SMP=10 OUT= SUN= SKYI= STEP=
import sys, os, json, base64, subprocess, math, shutil
import numpy as np
A='/root/c25d'; K=sys.argv[1]; spec=sys.argv[2]; P=f'{A}/{K}'; W=f'{P}/work/br_'+str(os.getpid()); OUT=os.environ.get('OUT',f'{P}/br/'); os.makedirs(OUT,exist_ok=True); os.makedirs(W,exist_ok=True)
fr=[]; 
ST=int(os.environ.get('STEP','2'))
if spec=='all' or not spec[0].isdigit():      # all أو أسماء لقطات: hook,eye
    SL=json.loads(subprocess.run(['node',A+'/x/shotlist.mjs',P],capture_output=True,text=True,check=True).stdout); want=None if spec=='all' else spec.split(','); spec=','.join(f'{a}-{b}' for i,a,b in SL if not want or i in want)
skip=[tuple(map(int,q.split('-'))) for q in os.environ.get('SKIP','').split(',') if q]
for p in spec.split(','): a=[int(x) for x in p.split('-')]; fr+=sorted({*range(a[0],a[-1]+1,ST),a[-1]})
fr=[f for f in fr if not any(a<=f<=b for a,b in skip)]
fr=[f for f in fr if not os.path.exists(OUT+'%05d.png'%f)]
if not fr: sys.exit(0)
LIM=int(os.environ.get('LIMIT','160')); MORE=len(fr)>LIM; fr=fr[:LIM]                 # كل تشغيلة عدد محدود حتى ما تمتلي الذاكرة
subprocess.run(['node',A+'/x/export.mjs',W,','.join(map(str,fr))],check=True,env={**os.environ,'WEB':P+'/web'})
import bpy; from mathutils import Matrix, Vector
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; C=Matrix.Rotation(math.pi/2,4,'X'); J=lambda n: json.load(open(f'{W}/{n}.json')); mt4=lambda e: Matrix([[e[c*4+r] for c in range(4)] for r in range(4)])
G={}; IM={}; MT={}; OB={}; FOG=[]; HZC=(.7,.8,.9); HZ=[float(x) for x in os.environ.get('HAZE','12,90,.55').split(',')]
def geo(k,dr):
    kk=(k,dr)
    if kk in G: return G[kk]
    d=J(k); a=lambda x,t,n: np.frombuffer(base64.b64decode(d[x]),t).reshape(-1,n); p=a('p','<f4',3); ix=a('i','<u4',3) if d['i'] else np.arange(len(p)//3*3).reshape(-1,3)
    if dr>=0: ix=ix[:dr//3]
    me=bpy.data.meshes.new(k); me.vertices.add(len(p)); me.vertices.foreach_set('co',p.ravel()); n=len(ix); me.loops.add(n*3); me.loops.foreach_set('vertex_index',ix.ravel().astype('i4')); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(0,n*3,3,'i4')); me.polygons.foreach_set('loop_total',np.full(n,3,'i4')); me.polygons.foreach_set('use_smooth',np.ones(n,bool)); 
    if d['uv']: me.uv_layers.new(name='uv').data.foreach_set('uv',a('uv','<f4',2)[ix.ravel()].ravel())
    me.update(); 
    if d['n']: me.normals_split_custom_set_from_vertices(a('n','<f4',3).tolist())
    G[kk]=me; return me
def img(h):
    if h not in IM: IM[h]=bpy.data.images.load(f'{W}/{h}.png')
    return IM[h]
def new(): m=bpy.data.materials.new('m'); m.use_nodes=True; m.node_tree.nodes.clear(); return m,m.node_tree
def mat(o):
    c=tuple(o['c']); t=o.get('tex'); mp=o['map']; k=(c,t,o['basic'],o['a'],o['card'],tuple(mp[1:]) if mp else None)
    if k in MT: return MT[k]
    m,nt=new(); N=nt.nodes; L=nt.links; ou=N.new('ShaderNodeOutputMaterial'); src=None
    if t or o['card']:
        i=N.new('ShaderNodeTexImage'); i.image=img(o['card'] or t); i.extension='CLIP' if o['card'] else 'REPEAT'
        if mp and tuple(mp[1:])!=(1,1,0,0): uv=N.new('ShaderNodeTexCoord'); q=N.new('ShaderNodeMapping'); q.inputs['Scale'].default_value=(mp[1],mp[2],1); q.inputs['Location'].default_value=(mp[3],mp[4],0); L.new(uv.outputs['UV'],q.inputs[0]); L.new(q.outputs[0],i.inputs[0])
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L.new(i.outputs[0],x.inputs[6]); x.inputs[7].default_value=(*c,1); src=x.outputs[2]
    if o['basic'] and not t and not o['card'] and min(c)>.9:                 # غيوم: تتضوّى مثل الأجسام
        b=N.new('ShaderNodeBsdfPrincipled'); b.inputs['Base Color'].default_value=(.95,.95,.96,1); b.inputs['Roughness'].default_value=.9; b.inputs['Emission Color'].default_value=(.8,.88,1,1); b.inputs['Emission Strength'].default_value=.22; sh=b.outputs[0]
    elif o['basic']:
        e=N.new('ShaderNodeEmission'); e.inputs[1].default_value=.96 if o['card'] else 1.15; e.inputs[0].default_value=(*c,1); 
        if src: L.new(src,e.inputs[0])
        sh=e.outputs[0]
    else:
        b=N.new('ShaderNodeBsdfPrincipled'); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.62; b.inputs['Specular IOR Level'].default_value=.35
        if src: L.new(src,b.inputs['Base Color'])
        sh=b.outputs[0]
    if o['card'] or (t and o['a']<1) or (o['basic'] and t) or o['a']<1:
        tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); L.new(tr.outputs[0],mx.inputs[1]); L.new(sh,mx.inputs[2])
        if src: q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=o['a']; L.new(i.outputs[1],q.inputs[0]); L.new(q.outputs[0],mx.inputs[0])
        else: mx.inputs[0].default_value=o['a']
        sh=mx.outputs[0]
    if HZ[2]>0 and not o['card'] and not (o['basic'] and t):                       # ضباب عمق خفيف يفصل الخلفية
        cd=N.new('ShaderNodeCameraData'); a=N.new('ShaderNodeMath'); a.operation='SUBTRACT'; a.inputs[1].default_value=HZ[0]; L.new(cd.outputs[2],a.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='DIVIDE'; q.inputs[1].default_value=HZ[1]; q.use_clamp=True; L.new(a.outputs[0],q.inputs[0]); r=N.new('ShaderNodeMath'); r.operation='MULTIPLY'; r.inputs[1].default_value=HZ[2]; L.new(q.outputs[0],r.inputs[0]); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*HZC,1); FOG.append(e); mx=N.new('ShaderNodeMixShader'); L.new(r.outputs[0],mx.inputs[0]); L.new(sh,mx.inputs[1]); L.new(e.outputs[0],mx.inputs[2]); sh=mx.outputs[0]
    try: m.cycles.emission_sampling='NONE'       # الضباب مو ضوه، حتى ما يبطّئ
    except Exception as e: print('emission_sampling',e)
    L.new(sh,ou.inputs[0]); MT[k]=m; return m
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs['Z'],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0]); rp.color_ramp.elements[1].position=.75
def lin(h): h=h.lstrip('#'); return Vector([((int(h[i:i+2],16)/255)**2.2) for i in (0,2,4)])
S=bpy.data.lights.new('s','SUN'); S.angle=.035; so=bpy.data.objects.new('s',S); sc.collection.objects.link(so); cam=bpy.data.cameras.new('c'); cam.clip_start=.05; cam.clip_end=2500; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.sensor_fit='VERTICAL'
sea=None; PL=[]; LH=None
RES=int(os.environ.get('RES','540')); sc.render.engine='CYCLES'; cy=sc.cycles; TH=int(os.environ.get('TH','0')); sc.render.threads_mode='FIXED' if TH else 'AUTO'; sc.render.threads=TH or 2; cy.samples=int(os.environ.get('SMP','10')); cy.use_denoising=True; cy.max_bounces=int(os.environ.get('MB','3')); cy.diffuse_bounces=int(os.environ.get('DB','2')); cy.glossy_bounces=1; cy.transparent_max_bounces=16; cy.caustics_reflective=cy.caustics_refractive=False; sc.render.use_persistent_data=True; sc.view_settings.view_transform='Standard'; sc.render.resolution_x,sc.render.resolution_y=RES,RES*16//9
for f in fr:
    d=J('f%05d'%f); L=d['L']; vis=set(); HZC=tuple(lin(L['fog'])*.92)
    for o in d['objs']:
        if o['id'] not in OB: ob=bpy.data.objects.new(o['id'],geo(o['g'],o['dr'])); sc.collection.objects.link(ob); OB[o['id']]=ob
        ob=OB[o['id']]; ob.data=geo(o['g'],o['dr']) if o['dr']>=0 else ob.data; M=mt4(o['m'])
        if abs(M.determinant())<1e-9: continue
        vis.add(o['id']); key=tuple(round(v,6) for v in o['m'])
        if ob.get('mk')!=str(key): ob.matrix_world=C@M; ob['mk']=str(key)
        if not ob.material_slots: ob.data.materials.append(None)
        sl=ob.material_slots[0]; mm=mat(o)
        if sl.link!='OBJECT': sl.link='OBJECT'
        if sl.material!=mm: sl.material=mm
        vs,vc=bool(o['cast']),not (o['card'] or (o['basic'] and o.get('tex')))
        if ob.visible_shadow!=vs: ob.visible_shadow=vs
        if ob.visible_camera!=vc: ob.visible_camera=vc
    for k,ob in OB.items():
        if ob.hide_render!=(k not in vis): ob.hide_render=k not in vis
    co.matrix_world=C@mt4(d['cam']); cam.angle_y=math.radians(d['fov']); az,el=math.radians(L['az']),math.radians(L['el']); D=C.to_3x3()@Vector((math.cos(el)*math.cos(az),math.sin(el),math.cos(el)*math.sin(az))); so.rotation_euler=D.to_track_quat('Z','Y').to_euler()
    S.energy=L['sunI']*float(os.environ.get('SUN','1.55'))*L.get('bsun',1); S.color=lin(L['sun']); top,hor=lin(L['skyTop']),lin(L['skyHor']); amb=lin(L['sky']); rp.color_ramp.elements[0].color=(*hor,1); rp.color_ramp.elements[1].color=(*top,1); bg.inputs[1].default_value=float(os.environ.get('SKYI','.95'))*(L['hemi']/1.2)*L.get('bsky',1)
    HZC=tuple(lin(L['fog'])*.92)
    if HZC!=LH:
        LH=HZC
        for e in FOG: e.inputs[0].default_value=(*HZC,1)
    for q in PL: bpy.data.objects.remove(q)
    PL=[]
    for p,c,i in d['lights']: l=bpy.data.lights.new('p','POINT'); l.energy=i*float(os.environ.get('PTI','28')); l.color=c; l.shadow_soft_size=.15; q=bpy.data.objects.new('p',l); q.location=C@Vector(p); sc.collection.objects.link(q); PL.append(q)
    if d['water'] and not sea:
        bpy.ops.mesh.primitive_plane_add(size=1600); sea=bpy.context.object; m=bpy.data.materials.new('sea'); m.use_nodes=True; n2=m.node_tree; b=n2.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*lin(L['waterDeep']),1); b.inputs['Roughness'].default_value=.15; no=n2.nodes.new('ShaderNodeTexNoise'); no.noise_dimensions='4D'; no.inputs['Scale'].default_value=1; no.inputs['Detail'].default_value=5; t2=n2.nodes.new('ShaderNodeTexCoord'); mp=n2.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.14,.3,1); bp=n2.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=1; n2.links.new(t2.outputs['Object'],mp.inputs[0]); n2.links.new(mp.outputs[0],no.inputs['Vector']); n2.links.new(no.outputs['Fac'],bp.inputs['Height']); n2.links.new(bp.outputs[0],b.inputs['Normal']); sea.data.materials.append(m); sea['n']=1; SEAN=no
    if sea: sea.hide_render=not d['water']; SEAN.inputs['W'].default_value=f/24*.35
    sc.render.filepath=OUT+'%05d.png'%f; bpy.ops.render.render(write_still=True)
shutil.rmtree(W,ignore_errors=True)
if MORE: sys.exit(7)
