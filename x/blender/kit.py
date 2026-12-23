# عدّة مشتركة لسكربتات الأغراض: exec(open('.../x/blender/kit.py').read()) وبعدها o=[...]; OUT.append(join(o,'اسم')) وبالنهاية bake()
import bpy, os, sys, math, random
_K = os.path.join(os.environ.get('C25D') or os.path.abspath('.'), 'jar', 'blender')
_s = open(os.path.join(_K, 'palace.py')).read().replace("os.path.dirname(os.path.abspath(__file__))", "_K")
exec(_s.split('OUT = []')[0])
from mathutils import Euler, noise
_B = _s.split('# ---------- bake occlusion ----------')[1]
def bake(skip=('lamp',)): exec(_B.replace("('glow', 'paper')", repr(tuple(skip))), globals())
STEEL = mat('steel', (188, 194, 206), .95, .24); IRON = mat('iron2', (62, 66, 80), .7, .4); CHR = mat('chr', (226, 230, 238), 1, .1); OAK = mat('oak', (176, 112, 64), 0, .5); OAK2 = mat('oak2', (108, 66, 42), 0, .55); WALN = mat('walnut', (92, 50, 32), .05, .38); BRS = mat('bronze', (206, 146, 62), .9, .3); WHT = mat('wht', (240, 238, 232), 0, .35); BLK = mat('blk', (26, 24, 30), 0, .35); REDP = mat('redp', (206, 44, 46), .1, .3); LAMP = mat('lamp', (255, 230, 170), 0, .8, 1.0); ROCK = mat('rock', (128, 116, 112), 0, .85); ROCK2 = mat('rock2', (96, 86, 88), 0, .9)
OUT = []
def bar(a, b, r, m, n=12): return tube([a, b], [r, r], m, n)
def cyl(c, r, h, m, n=36, b=.012): return lathe([(.001,0),(r-b,0),(r,b),(r,h-b),(r-b,h),(.001,h)], m, c, n)
def mapv(o, f):
    for v in o.data.vertices: v.co = f(v.co)
    return o
def rot(o, e, c=(0,0,0)):
    q = Euler(e); k = V(*c)
    for v in o.data.vertices: d = v.co-k; d.rotate(q); v.co = k+d
    return o
def zl(p, m, n=48, c=(0,0,0)):   # خراطة وجهها لقدّام (+z)
    q = lathe(p, m, n=n)
    for v in q.data.vertices: x, y, z = v.co; v.co = Vector((x, -z, y))+V(*c)
    return q
def xl(p, m, n=48, c=(0,0,0)):   # خراطة محورها x
    q = lathe(p, m, n=n)
    for v in q.data.vertices: x, y, z = v.co; v.co = Vector((z, y, -x))+V(*c)
    return q
def pill(c, s, m, k=.45):   # وسادة منفوخة
    return box(c, s, m, min(s)*k)
def rockb(c, s, m, seed=0, amp=.22, sub=3):
    o = ell(c, s, m, sub=sub); k = V(*c)
    for v in o.data.vertices: d = v.co-k; q = Vector((d.x/s[0], d.y/max(s[2], .01), d.z/s[1])); v.co = k + d*(1+amp*noise.noise(q*1.7+Vector((seed*3.1, seed*1.7, seed)))+amp*.5*round(noise.noise(q*3.3+Vector((seed, 0, 0)))*3)/3)
    return o
