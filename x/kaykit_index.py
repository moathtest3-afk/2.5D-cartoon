"""يبني models/kaykit/index.json: كل موديل واسم ملفه وحجمه [عرض، ارتفاع، عمق] بوحداته الأصلية. شغّله بعد إضافة حزمة."""
import json, os, struct, glob
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'web/models/kaykit')
def doc(p):
    b = open(p, 'rb').read()
    if p.endswith('.gltf'): return json.loads(b)
    n = struct.unpack('<I', b[12:16])[0]; return json.loads(b[20:20 + n])
out = {}
for pack in sorted(d for d in os.listdir(R) if os.path.isdir(os.path.join(R, d))):
    o = out[pack] = {}
    for p in sorted(glob.glob(f'{R}/{pack}/**/*.gl*', recursive=True)):
        if not p.endswith(('.gltf', '.glb')): continue
        j = doc(p); mn, mx = [1e9] * 3, [-1e9] * 3
        for m in j.get('meshes', []):
            for q in m['primitives']:
                a = j['accessors'][q['attributes']['POSITION']]
                mn = [min(x, y) for x, y in zip(mn, a['min'])]; mx = [max(x, y) for x, y in zip(mx, a['max'])]
        f = os.path.relpath(p, os.path.join(R, pack)); o[f.replace('.gltf', '').replace('.glb', '')] = {'f': f, 'size': [round(b - a, 2) for a, b in zip(mn, mx)]}
    print(pack, len(o))
json.dump(out, open(R + '/index.json', 'w'), separators=(',', ':'))
