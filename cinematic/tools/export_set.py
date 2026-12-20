"""export_set.py PLATE.blend SHOT.json WEB_DIR : removes the things named in shot.json "remove", then writes the meshes the camera can see (v.bin, i.bin) and the camera of every frame (cams.json)."""
import bpy, sys, json, math, numpy as np
blend, sj, out = sys.argv[1:4]; J = json.load(open(sj)); bpy.ops.wm.open_mainfile(filepath=blend); rm = tuple(J.get('remove', []))
for o in list(bpy.data.objects):
    if rm and (o.name.startswith(rm) or any(c.name.startswith(rm) for c in o.users_collection)): bpy.data.objects.remove(o)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=blend)
s = bpy.context.scene; cams = []
for f in range(1, J['frames']+1): s.frame_set(f); cams.append(np.array(s.camera.matrix_world).tolist())
json.dump(cams, open(out+'/cams.json', 'w')); s.frame_set(1); dg = bpy.context.evaluated_depsgraph_get()
E = [np.array(cams[i]) for i in sorted({0, len(cams)//4, len(cams)//2, 3*len(cams)//4, len(cams)-1})]; Ci = [np.linalg.inv(c) for c in E]
half = 18/(J['lens']*J.get('plate_wider', .885))*1.03; hx, hy = half*min(1, J['aspect']), half/max(1, J['aspect']); eps = J.get('min_angle', .0012); cache = {}; V = []; I = []; n = 0
for inst in dg.object_instances:
    o = inst.object
    if o.type != 'MESH': continue
    k = o.data.as_pointer()
    if k not in cache:
        m = o.data; m.calc_loop_triangles(); v = np.empty(len(m.vertices)*3, np.float32); m.vertices.foreach_get('co', v); t = np.empty(len(m.loop_triangles)*3, np.int32); m.loop_triangles.foreach_get('vertices', t); cache[k] = (v.reshape(-1, 3), t.reshape(-1, 3))
    v, t = cache[k]
    if not len(t): continue
    M = np.array(inst.matrix_world); w = v @ M[:3, :3].T + M[:3, 3]; keep = np.zeros(len(t), bool)
    for c in Ci:
        q = w @ c[:3, :3].T + c[:3, 3]; z = -q[:, 2]; x, y = q[:, 0], q[:, 1]; A = lambda b: b[t].all(1)
        keep |= ~(A(z < .1) | A(x > hx*z+.5) | A(x < -hx*z-.5) | A(y > hy*z+.5) | A(y < -hy*z-.5))
    if not keep.any(): continue
    t = t[keep]; a = w[t]; d = np.min([np.linalg.norm(a.mean(1)-c[:3, 3], axis=1) for c in E], 0); t = t[np.linalg.norm(a.max(1)-a.min(1), axis=1)/np.maximum(d, 1) > eps]      # drop what is smaller than a pixel
    if not len(t): continue
    u, r = np.unique(t, return_inverse=True); V.append(w[u].astype(np.float32)); I.append(r.reshape(-1, 3).astype(np.uint32)+n); n += len(u)
np.concatenate(V).tofile(out+'/v.bin'); I = np.concatenate(I); I.tofile(out+'/i.bin'); print(f'MESHES {len(I):,} triangles in view')
