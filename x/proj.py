# فحص سريع لمواقع اللافتات بالكادر 9:16 قبل الرندر: وين تطلع النقطة/اللافتة (0..1) من مفتاح كاميرا
# python3 x/proj.py '{"pos":[x,y,z],"look":[x,y,z],"fov":40}' '[["اسم",[x,y,z]],["لافتة",[x,y,z],عرض,ارتفاع]]'
# quick layout check: where do 3D points / signs land on the 9:16 frame (0..1), given a camera key
import sys, json, math
def proj(cam, P):
    C, L, fov = cam['pos'], cam['look'], cam['fov'] * 1.5
    f = [L[i] - C[i] for i in range(3)]; n = math.sqrt(sum(x * x for x in f)); f = [x / n for x in f]
    up = [0, 1, 0]; r = [f[1] * up[2] - f[2] * up[1], f[2] * up[0] - f[0] * up[2], f[0] * up[1] - f[1] * up[0]]; n = math.sqrt(sum(x * x for x in r)); r = [x / n for x in r]
    u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]]
    d = [P[i] - C[i] for i in range(3)]; x = sum(d[i] * r[i] for i in range(3)); y = sum(d[i] * u[i] for i in range(3)); z = sum(d[i] * f[i] for i in range(3))
    t = math.tan(math.radians(fov / 2)); a = 9 / 16
    return 0.5 + x / (z * t * a) / 2, 0.5 - y / (z * t) / 2, z, t, a
def sign(cam, P, w, h, name=''):
    sx, sy, z, t, a = proj(cam, P); W = w / (z * t * a) / 2; Hh = h / (z * t) / 2
    print(f'{name:8s} x {sx - W / 2:5.2f}..{sx + W / 2:5.2f}  y {sy - Hh / 2:5.2f}..{sy + Hh / 2:5.2f}  (z {z:4.1f})')
if __name__ == '__main__':
    cam = json.loads(sys.argv[1])
    for it in json.loads(sys.argv[2]):
        if len(it) == 2: sx, sy, z, *_ = proj(cam, it[1]); print(f'{it[0]:8s} at {sx:5.2f},{sy:5.2f} (z {z:4.1f})')
        else: sign(cam, it[1], it[2], it[3], it[0])
