"""toon.py PROJECT SHOT.json WEB_DIR : graded plates -> cartoon plates (plate0.jpg ...) and clean skies with nothing in front (sky0.jpg ...)"""
import sys, json, numpy as np, cv2
P, sj, out = sys.argv[1:4]; sys.path.insert(0, P+'/pipeline'); from common import read_exr
J = json.load(open(sj)); N = J['frames']; T = {'smooth': 3, 'gamma': 1.22, 'contrast': .10, 'saturation': 1.38, **J.get('toon', {})}; far = J.get('sky_distance', 5000)
def toon(a):
    for _ in range(T['smooth']): a = cv2.bilateralFilter(a, 9, 22, 7)
    x = np.power(a.astype(np.float32)/255, T['gamma']); x = np.clip(x + (x-.5)*T['contrast'], 0, 1); h = cv2.cvtColor(x, cv2.COLOR_BGR2HSV); h[..., 1] = np.clip(h[..., 1]*T['saturation'], 0, 1); return cv2.cvtColor(h, cv2.COLOR_HSV2BGR)*255
for i, p in enumerate(J.get('plates', [0, .5, 1])):
    f = 1 + round(p*(N-1)); x = toon(cv2.imread(f'{P}/plate/c/comp_{f:04d}.png'))
    if J.get('movers'): cv2.imwrite(f'{out}/full{i}.jpg', toon(cv2.imread(f'{P}/plate/cf/comp_{f:04d}.png')), [cv2.IMWRITE_JPEG_QUALITY, 95])
    cv2.imwrite(f'{out}/plate{i}.jpg', x, [cv2.IMWRITE_JPEG_QUALITY, 95])
    H, W = x.shape[:2]; z = np.asarray(next(v for k, v in read_exr(f'{P}/plate/clean/beauty_{f:04d}.exr', ['.Depth.']).items() if '.Depth.' in k)); m = cv2.erode((z > far).astype(np.uint8), np.ones((9, 9))).astype(np.float32); s = (W//4, H//4)
    a = cv2.resize(x*m[..., None], s, interpolation=cv2.INTER_AREA); m = cv2.resize(m, s, interpolation=cv2.INTER_AREA); r = np.zeros_like(a); w = np.zeros_like(m)
    for k in (3, 8, 20, 50, 120): A = cv2.GaussianBlur(a, (0, 0), k); M = cv2.GaussianBlur(m, (0, 0), k); c = np.clip(M*4, 0, 1)*(1-w); r += A/np.maximum(M, 1e-4)[..., None]*c[..., None]; w += c
    r = r/np.maximum(w, 1e-4)[..., None] if w.max() > .01 else cv2.GaussianBlur(cv2.resize(x, s), (0, 0), 40)
    cv2.imwrite(f'{out}/sky{i}.jpg', np.clip(cv2.resize(r, (W, H), interpolation=cv2.INTER_CUBIC)+np.random.default_rng(1).normal(0, .8, (H, W, 1)), 0, 255), [cv2.IMWRITE_JPEG_QUALITY, 95])
print('TOON PLATES', out)
