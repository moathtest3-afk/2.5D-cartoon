"""export_set.py PLATE.blend SHOT.json WEB_DIR : removes the things named in shot.json "remove", then writes the meshes the camera can see (v.bin, i.bin) and the camera of every frame (cams.json)."""
import bpy, sys, json, math, numpy as np
blend, sj, out = sys.argv[1:4]; J = json.load(open(sj)); bpy.ops.wm.open_mainfile(filepath=blend); rm = tuple(J.get('remove', []))
for o in list(bpy.data.objects):
    if rm and (o.name.startswith(rm) or any(c.name.startswith(rm) for c in o.users_collection)): bpy.data.objects.remove(o)
bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=blend)
s = bpy.context.scene; cams = []
for f in range(1, J['frames']+1): s.frame_set(f); cams.append(np.array(s.camera.matrix_world).tolist())
json.dump(cams, open(out+'/cams.json', 'w'))
E = [np.array(cams[i]) for i in sorted({0, len(cams)//4, len(cams)//2, 3*len(cams)//4, len(cams)-1})]; Ci = [np.linalg.inv(c) for c in E]
half = 18/(J['lens']*J.get('plate_wider', .885))*1.03; hx, hy = half*min(1, J['aspect']), half/max(1, J['aspect']); eps = J.get('min_angle', .0012); cache = {}; V = []; I = []; n = 0
# moving things (shot "movers": a collection): every root object that really moves and is in view when time is frozen leaves the set and becomes its own mesh with one matrix per frame
F0 = J.get('freeze', 1); s.frame_set(F0); dg = bpy.context.evaluated_depsgraph_get(); MV = {}; box = {}
if J.get('movers'):
    root = lambda o: root(o.parent) if o.parent else o
    obs = list(bpy.data.collections[J['movers']].all_objects); roots = {root(o).name: root(o) for o in obs if o.type in ('MESH', 'EMPTY')}; tr = {k: [] for k in roots}
    for f in range(1, J['frames']+1): s.frame_set(f); [tr[k].append(np.array(o.matrix_world)) for k, o in roots.items()]
    for k, T in tr.items():
        p = T[F0-1][:3, 3]; q = [np.linalg.inv(np.array(cams[i])) @ np.append(p, 1) for i in (0, -1)]
        if np.linalg.norm(T[-1][:3, 3]-T[0][:3, 3]) > .5 and any(2 < -v[2] < J.get('movers_far', 110) and abs(v[0]) < -hx*v[2]+1.5 for v in q): MV[k] = T
    s.frame_set(F0); dg = bpy.context.evaluated_depsgraph_get(); pv = {k: np.linalg.inv(T[F0-1]) for k, T in MV.items()}; MG = {k: ([], []) for k in MV}; mn = dict.fromkeys(MV, 0); names = []
for inst in dg.object_instances:
    o = inst.object
    if o.type != 'MESH': continue
    k = o.data.as_pointer()
    if k not in cache:
        m = o.data; m.calc_loop_triangles(); v = np.empty(len(m.vertices)*3, np.float32); m.vertices.foreach_get('co', v); t = np.empty(len(m.loop_triangles)*3, np.int32); m.loop_triangles.foreach_get('vertices', t); cache[k] = (v.reshape(-1, 3), t.reshape(-1, 3))
    v, t = cache[k]
    if not len(t): continue
    M = np.array(inst.matrix_world); w = v @ M[:3, :3].T + M[:3, 3]; k = root(inst.parent if inst.is_instance else o.original).name if MV else None
    if MV and k in MV: MG[k][0].append(w.astype(np.float32)); MG[k][1].append(t.astype(np.uint32)+mn[k]); mn[k] += len(w); names.append(o.name); continue
    keep = np.zeros(len(t), bool)
    for c in Ci:
        q = w @ c[:3, :3].T + c[:3, 3]; z = -q[:, 2]; x, y = q[:, 0], q[:, 1]; A = lambda b: b[t].all(1)
        keep |= ~(A(z < .1) | A(x > hx*z+.5) | A(x < -hx*z-.5) | A(y > hy*z+.5) | A(y < -hy*z-.5))
    if not keep.any(): continue
    t = t[keep]; a = w[t]; d = np.min([np.linalg.norm(a.mean(1)-c[:3, 3], axis=1) for c in E], 0); t = t[np.linalg.norm(a.max(1)-a.min(1), axis=1)/np.maximum(d, 1) > eps]      # drop what is smaller than a pixel
    if not len(t): continue
    u, r = np.unique(t, return_inverse=True); V.append(w[u].astype(np.float32)); I.append(r.reshape(-1, 3).astype(np.uint32)+n); n += len(u)
np.concatenate(V).tofile(out+'/v.bin'); I = np.concatenate(I); I.tofile(out+'/i.bin'); print(f'MESHES {len(I):,} triangles in view')
if MV:
    vs, js, meta, nv, ni = [], [], [], 0, 0
    for k, (a, b) in MG.items():
        if not a: continue
        a = np.concatenate(a); b = np.concatenate(b); vs.append(a); js.append(b.ravel()); meta.append(dict(name=k, v=[nv, len(a)], i=[ni, b.size], m=[(T @ pv[k]).round(5).tolist() for T in MV[k]])); nv += len(a); ni += b.size
    np.concatenate(vs).tofile(out+'/mv.bin'); np.concatenate(js).tofile(out+'/mi.bin'); json.dump(meta, open(out+'/movers.json', 'w')); A = np.concatenate(vs)
    for p in J.get('plates', [0, .5, 1]):
        i = round(p*(J['frames']-1)); c = np.linalg.inv(np.array(cams[i])); q = A @ c[:3, :3].T + c[:3, 3]; q = q[-q[:, 2] > .3]; h2 = 18/(J['lens']*J.get('plate_wider', .885)); x = q[:, 0]/-q[:, 2]/(h2*min(1, J['aspect']))/2+.5; y = q[:, 1]/-q[:, 2]/(h2/max(1, J['aspect']))/2+.5
        box[str(i+1)] = [float(np.clip(e, 0, 1)) for e in (x.min()-.02, y.min()-.02, x.max()+.02, y.max()+.02)]
    json.dump(dict(names=sorted(set(names)), box=box), open('movers.json', 'w')); print('MOVERS', len(meta), [m['name'] for m in meta], 'triangles', ni//3, box)
