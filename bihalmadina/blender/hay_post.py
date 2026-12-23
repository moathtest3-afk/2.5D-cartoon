# خام الإضاءة -> بلا حبيبات (Intel OIDN، فلتر lightmap) -> JPG + scale.json.  python3 hay_post.py /tmp/hay models/hay
import numpy as np, cv2, sys, json, os, pyoidn as o
D, O = sys.argv[1:3]; J = {}; rng = np.random.default_rng(1); os.makedirs(O, exist_ok=True)
def denoise(a):
    a = np.ascontiguousarray(a.astype(np.float32)); r = np.zeros_like(a); d = o.Device(o.OIDN_DEVICE_TYPE_CPU); d.commit(); f = o.Filter(d, o.OIDN_FILTER_TYPE_RT_LIGHTMAP); f.set_image(o.OIDN_IMAGE_COLOR, a, o.OIDN_FORMAT_FLOAT3, a.shape[1], a.shape[0]); f.set_image(o.OIDN_IMAGE_OUTPUT, r, o.OIDN_FORMAT_FLOAT3, a.shape[1], a.shape[0]); f.set_int('maxMemoryMB', 1200); f.commit(); f.execute(); e = d.get_error() if hasattr(d, 'get_error') else None; print('oidn', e, a.std(), r.std()); return r
def save(a, f):
    a = a.astype(np.float32); s = min(1.7, float(np.percentile(a, 99.97))); x = np.clip(a / s, 0, 1); x = np.where(x <= .0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - .055) * 255 + rng.random(x.shape, dtype=np.float32) - .5; cv2.imwrite(f, np.clip(np.round(x), 0, 255).astype(np.uint8)[::-1, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 95]); return s
for m in ('day', 'dusk', 'night'):
    if os.path.exists(f'{D}/{m}_amb.npy'): J[m] = {k: save(denoise(np.load(f'{D}/{m}_{k}.npy')), f'{O}/{m}_{k}.jpg') for k in ('sun', 'amb')}; print(m, J[m])
json.dump(J, open(f'{O}/scale.json', 'w'))
