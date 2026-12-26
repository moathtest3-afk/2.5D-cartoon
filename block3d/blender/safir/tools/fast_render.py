"""Fast Cycles for hair, creatures and layered shots.  import fast_render as fr
  fr.fast(scene, spp=4)            settings that measured faster
  fr.hair(k=1.5)                   thicker strands, so you can build about half as many
  fr.frames(72)                    [0,2,4..72]: render only these, tools/rife_fill.py makes the rest
  fr.render_seq(scene, 'out/b', fr.frames(72), pose)   skips frames already on disk, prints time and what is left
  fr.bench(scene, {'name': function, ...}, pose=lambda: pose(44))   times each tip on YOUR scene before you trust it
"""
import bpy, os, time, numpy as np

def fast(scene=None, spp=4, bounces=2, transparent=True, gi=False, gpu=False):
    s = scene or bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; r = s.render
    c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.adaptive_min_samples = min(8, spp)
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    c.denoising_prefilter = 'FAST'; c.denoising_quality = 'FAST'
    c.use_light_tree = False                                        # few lamps: 21.5 s -> 18.6 s
    c.max_bounces = bounces; c.diffuse_bounces = min(2, bounces); c.glossy_bounces = min(2, bounces)
    c.transmission_bounces = 6; c.transparent_max_bounces = 24; c.volume_bounces = 0
    c.caustics_reflective = c.caustics_refractive = False; c.blur_glossy = 1.0; c.sample_clamp_indirect = 6
    c.use_fast_gi = gi                                              # changes the light a little: for the still background only
    if gi: c.fast_gi_method = 'REPLACE'; c.ao_bounces_render = 1
    r.film_transparent = transparent; r.use_persistent_data = False
    if gpu:
        p = bpy.context.preferences.addons['cycles'].preferences
        for k in ('OPTIX', 'CUDA'):
            try: p.compute_device_type = k
            except TypeError: continue
            p.get_devices(); d = [x for x in p.devices if x.type == k]
            if d:
                for x in p.devices: x.use = x in d
                c.device = 'GPU'; c.denoising_use_gpu = True; break
        else: print('no GPU found, staying on the processor')
    return s

def hair(k=1.5, objects=None):
    n = 0
    for o in objects or bpy.data.objects:
        if o.type != 'CURVES' or 'radius' not in o.data.attributes: continue
        a = o.data.attributes['radius'].data; v = np.empty(len(a), np.float32); a.foreach_get('value', v); a.foreach_set('value', v*k); o.data.update_tag(); n += 1
    return n

def frames(n, step=2):
    """every other frame, plus the one after the last, so the last gap has two ends"""
    return list(range(0, n + step - 1, step)) if step > 1 else list(range(n))

def render_exr(scene, path):
    f = scene.render.image_settings
    try: f.media_type = 'MULTI_LAYER_IMAGE'
    except Exception: pass
    f.file_format = 'OPEN_EXR_MULTILAYER'; f.color_depth = '16'; scene.render.filepath = os.path.abspath(path)
    t = time.time(); bpy.ops.render.render(write_still=True); return time.time() - t

def render_seq(scene, prefix, todo, pose):
    os.makedirs(os.path.dirname(os.path.abspath(prefix)), exist_ok=True); T = []
    left = [i for i in todo if not os.path.exists(f'{prefix}_{i:03d}.exr')]
    for k, i in enumerate(left):
        pose(i); T.append(render_exr(scene, f'{prefix}_{i:03d}.exr')); print(f'frame {i}  {T[-1]:.1f}s  left ~{np.mean(T)*(len(left)-k-1)/60:.1f} min', flush=True)
    return T

def bench(scene, tips, pose=None, out='/tmp/bench'):
    """each tip is added on top of the ones before it; look at the pictures too, not only the numbers"""
    os.makedirs(out, exist_ok=True); f = scene.render.image_settings; f.file_format = 'PNG'; last = None
    pose and pose(); scene.render.filepath = f'{out}/warmup.png'; bpy.ops.render.render(write_still=True)      # the first render is always slower
    for name, tip in [('base', lambda: None), *tips.items()]:
        tip(); pose and pose(); scene.render.filepath = f'{out}/{name}.png'; t = time.time(); bpy.ops.render.render(write_still=True); d = time.time() - t
        print(f'BENCH {name:16s} {d:6.1f}s' + (f'  {(1-d/last)*100:+.0f}% saved' if last else ''), flush=True); last = d
