"""One .blend that any computer with Blender can time: the whole picture of the figures style + five drawings of the hero.
   python laptop_build.py out=laptop/scene.blend"""
from iraq import *; import act, beast, cat, film; import figures_scene as a_scene
from film import cam_at, setcam, hand_pose, dry, fit_border, LENS, FPS
out=arg('out','laptop/scene.blend'); t0=time.time(); reset(); S0=C.scene; S0.name='full'
MM=a_scene.build(1.0,'set wires'); boy=act.Boy(); dry(boy.M); a_scene.lights()
glob=[o for o in D.objects if o.type=='LIGHT' and o.parent is None]            # moon, fills, street glow: the same for every scene
HERO=(0,16,32,48,66); fm=boy.M['faceimg']
def settings(s,w,h,spp,bounces):
    r=s.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=w,h; r.film_transparent=True; f=r.image_settings
    c=s.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=0.03; c.adaptive_min_samples=min(8,spp); c.max_bounces=c.diffuse_bounces=c.glossy_bounces=bounces; c.transmission_bounces=6; c.transparent_max_bounces=24
    c.caustics_reflective=c.caustics_refractive=False; c.blur_glossy=1.0; c.sample_clamp_indirect=6; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='FAST'; c.denoising_quality='FAST'
for n,i in enumerate(HERO):
    t=i/FPS; boy.pose(t,i//2,facedir='lap'); boy_im=[nd.image for m in D.materials if m.use_nodes for nd in m.node_tree.nodes if nd.type=='TEX_IMAGE' and nd.image and 'face_lap' in nd.image.filepath]
    for im in set(boy_im): im.pack()
    C.view_layer.update(); s=D.scenes.new(f'hero_{n}'); s.world=S0.world; own={}
    for o in glob: s.collection.objects.link(o)
    for o in boy.root.children_recursive:
        if o.type=='EMPTY': continue
        k=o.copy(); mw=o.matrix_world.copy()
        if o in boy.dyn or o==boy.lamp: k.data=o.data.copy()
        k.parent=None; k.matrix_world=mw; s.collection.objects.link(k)
        for sl in k.material_slots:                                   # each drawing keeps its own face
            m=sl.material
            if m and m.use_nodes and any(nd.type=='TEX_IMAGE' and nd.image and 'face_lap' in nd.image.filepath for nd in m.node_tree.nodes):
                if m not in own: own[m]=m.copy()
                sl.link='OBJECT'; sl.material=own[m]
    x,y,z,sh=cam_at(t)
    c=D.cameras.new(f'cam_{n}'); c.lens=LENS; c.sensor_fit='VERTICAL'; c.sensor_height=c.sensor_width=36; c.shift_y=sh; c.clip_start=0.005; c.clip_end=500; q=D.objects.new(f'cam_{n}',c); q.location=(x,y,z); q.rotation_euler=(math.pi/2,0,0); s.collection.objects.link(q); s.camera=q
    settings(s,1080,1920,4,2); fit_border(s,q,[o for o in s.collection.objects if o.type=='MESH'])
    print('hero',n,len(s.collection.objects),[round(v,3) for v in (s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y)],flush=True)
# the whole picture: everything in one frame, as the approved still was made
t=72/FPS; boy.pose(t,36,facedir='lap')
for im in D.images:
    if 'face_lap' in im.filepath and not im.packed_file: im.pack()
cat.build((0.56,0.42,0.0),math.radians(-14),1.12); beast.build((0.08,11.7,6.15),n=1.0,open_=1.0,grin=1.0); B,H_=beast.materials(); hand_pose(B,H_,[1,1,1,1],1.0); a_scene.haze()
x,y,z,sh=cam_at(t); cm=camera((x,y,z),(x,y+1,z),LENS,shifty=sh,fstop=1.75,focus=(0,-0.2,0.9)); settings(S0,1080,1920,12,4)
assert C.scene==S0 and S0.camera and all(q.camera for q in D.scenes); D.orphans_purge(do_recursive=True); bpy.ops.file.pack_all(); p=os.path.abspath(out); bpy.ops.wm.save_as_mainfile(filepath=p,compress=True,relative_remap=False); print('SAVED',round(os.path.getsize(p)/1e6,1),'MB',round(time.time()-t0,1),'s')
