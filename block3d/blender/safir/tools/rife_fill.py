"""Fill the frames between with RIFE 4.25 lite (MIT, hzwer).  python rife_fill.py FOLDER/PREFIX [--ext exr|png] [--step 2]
Give it the moving layer alone (creature on transparent), never rain, sparks or a finished shot. Keeps files that exist."""
import argparse, glob, hashlib, os, re, time, urllib.request
import numpy as np, onnxruntime as ort
f32 = np.float32; SHA = '702802d0862ab78f2d72133c6bc3768e7e89b81756f7cd51d1055a2fe3d06577'
URL = 'https://huggingface.co/t9749/rife-4.25-lite-onnx/resolve/main/rife_v425lite.onnx'
def model():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rife.onnx')
    if not os.path.exists(p): print('downloading RIFE, 23 MB'); urllib.request.urlretrieve(URL, p + '.part'); os.replace(p + '.part', p)
    if hashlib.sha256(open(p, 'rb').read()).hexdigest() != SHA: os.remove(p); raise SystemExit('the downloaded model is not the expected file')
    o = ort.SessionOptions(); o.intra_op_num_threads = os.cpu_count(); return ort.InferenceSession(p, o)
def load(p):
    if p.endswith('.png'): import cv2; a = cv2.imread(p, -1); return (cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA if a.shape[2] == 4 else cv2.COLOR_BGR2RGB)/(65535 if a.dtype == np.uint16 else 255)).astype(f32)
    import OpenImageIO as oiio
    P = {}                                                          # pass name -> (image, channel places); 'Noisy Image' and others are left alone
    for i in range(oiio.ImageBuf(p).nsubimages):
        for k, c in enumerate(oiio.ImageBuf(p, i, 0).spec().channelnames):
            *n, x = c.split('.'); x in 'RGBA' and P.setdefault((n[-1] if n else 'Combined', i), {}).__setitem__(x, k)
    good = [k for k in P if k[0] == 'Combined'] or [k for k in P if 'oisy' not in k[0] and len(P[k]) >= 3]
    if good: d = P[good[0]]; return oiio.ImageBuf(p, good[0][1], 0).get_pixels(oiio.FLOAT)[..., [d[x] for x in 'RGBA' if x in d]].astype(f32)
    raise SystemExit('no RGB in ' + p)
def save(p, a):
    if p.endswith('.png'): import cv2; a = (np.clip(a, 0, 1)*255 + .5).astype(np.uint8); cv2.imwrite(p, cv2.cvtColor(a, cv2.COLOR_RGBA2BGRA if a.shape[2] == 4 else cv2.COLOR_RGB2BGR)); return
    import OpenImageIO as oiio
    a = np.ascontiguousarray(a, f32); h, w, c = a.shape; s = oiio.ImageSpec(w, h, c, oiio.HALF); s.channelnames = [f'ViewLayer.Combined.{x}' for x in 'RGBA'[:c]]; o = oiio.ImageOutput.create(p)
    if not (o.open(p, s) and o.write_image(a) and o.close()): raise SystemExit(f'could not write {p}: {o.geterror()}')
def main():
    q = argparse.ArgumentParser(); q.add_argument('prefix'); q.add_argument('--ext', default='exr'); q.add_argument('--step', type=int, default=2); A = q.parse_args(); S = model(); t0 = time.time()
    def go(a, b, t):
        h, w = a.shape[:2]; H, W = -(-h//64)*64, -(-w//64)*64; p = lambda x: np.pad(x, ((0, H-h), (0, W-w), (0, 0)), mode='edge').transpose(2, 0, 1)[None].astype(f32)
        return S.run(None, {'img0': p(a), 'img1': p(b), 'timestep': np.full((1, 1, 1, 1), t, f32)})[0][0].transpose(1, 2, 0)[:h, :w]
    hdr = A.ext == 'exr'; enc = (lambda c: np.sqrt(np.maximum(c, 0)/(1 + np.maximum(c, 0)))) if hdr else (lambda c: c); dec = (lambda e: (lambda q: q/(1-q))(np.minimum(e*e, .985))) if hdr else (lambda e: e)
    have = sorted(int(re.search(r'_(\d+)\.\w+$', p)[1]) for p in glob.glob(f'{A.prefix}_*.{A.ext}')); name = lambda i: f'{A.prefix}_{i:03d}.{A.ext}'; n = 0; keep = {}
    keys = [i for i in have if i % A.step == 0]
    for a, b in zip(keys, keys[1:]):
        if b - a != A.step: raise SystemExit(f'frames {a}..{b}: a rendered frame is missing')
        gap = [i for i in range(a+1, b) if not os.path.exists(name(i))]
        if not gap: continue
        X = keep.get(a) if a in keep else load(name(a)); Y = load(name(b)); keep = {b: Y}
        for i in gap:
            t = (i-a)/(b-a); c = dec(go(enc(X[..., :3]), enc(Y[..., :3]), t))
            if X.shape[2] == 4: c = np.dstack([c, go(np.repeat(X[..., 3:], 3, 2), np.repeat(Y[..., 3:], 3, 2), t)[..., :1]])
            save(name(i), c); n += 1
    print(f'filled {n} frames in {time.time()-t0:.0f}s')
main()
