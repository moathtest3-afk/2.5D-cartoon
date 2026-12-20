"""plate_pass.py (through $BLENDER, FILE.blend first) -- FRAME clean|full OUT_DIR WIDTH SAMPLES
One plate with time frozen at shot "freeze", seen by the camera of FRAME. clean = without the moving things of shot "movers"."""
import bpy, sys, os, json
R = os.getcwd(); sys.path.insert(0, R); a = sys.argv[sys.argv.index('--')+1:]; k = int(a[0]); J = json.load(open(R+'/shot.json')); s = bpy.context.scene; F0 = J.get('freeze', 1); c = s.camera
s.frame_set(k); M = c.matrix_world.copy(); c.animation_data_clear(); s.frame_set(F0); c.matrix_world = M
mv = json.load(open(R+'/movers.json')) if os.path.exists(R+'/movers.json') else {}
if a[1] == 'clean':
    n = set(mv.get('names', [])); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name in n]
if a[1] == 'full' and mv.get('box', {}).get(str(k)): x0, y0, x1, y1 = mv['box'][str(k)]; s.render.use_border = True; s.render.use_crop_to_border = False; s.render.border_min_x, s.render.border_min_y, s.render.border_max_x, s.render.border_max_y = x0, y0, x1, y1      # only the part with moving things
out = os.path.abspath(a[2]); tmp = out+f'/_{a[1]}{k}'; os.makedirs(tmp, exist_ok=True); sys.argv = ['x', '--', 'beauty', '--w', a[3], '--spp', a[4], '--min', '8', '--frames', str(F0), '--out', tmp]
src = open(R+'/render_pass.py').read().replace('use_motion_blur = True', 'use_motion_blur = False'); assert 'use_motion_blur = False' in src      # time is frozen
exec(compile(src, R+'/render_pass.py', 'exec'), {'__name__': '__main__', '__file__': R+'/render_pass.py'}); os.replace(f'{tmp}/beauty_{F0:04d}.exr', f'{out}/beauty_{k:04d}.exr'); os.rmdir(tmp)
