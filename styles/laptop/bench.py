# -*- coding: utf-8 -*-
"""Times the figures style on this computer. Run by RUN.bat; needs nothing but Blender itself.
   blender -b --factory-startup files/scene.blend --python files/bench.py -- <result folder>"""
import bpy, sys, os, time, json, html, traceback
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = os.path.abspath(ARGS[0]) if ARGS else os.path.join(os.path.dirname(HERE), 'result')
QUICK = 'quick' in ARGS                      # a tiny run, only to check that everything works
FORCE_CPU = 'cpu' in ARGS
CLOUD = json.load(open(os.path.join(HERE, 'cloud.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'cloud.json')) else None
os.makedirs(OUT, exist_ok=True)
HERO = sorted(s.name for s in bpy.data.scenes if s.name.startswith('hero_'))
def say(*a): print('   ', *a, flush=True)

def cpu_name():
    try:
        import winreg
        k = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r'HARDWARE\DESCRIPTION\System\CentralProcessor\0')
        return winreg.QueryValueEx(k, 'ProcessorNameString')[0].strip()
    except Exception:
        try: return [l.split(':', 1)[1].strip() for l in open('/proc/cpuinfo') if l.startswith('model name')][0]
        except Exception: return 'CPU'

def use(kind):
    """point Cycles at one kind of device; returns the names of the devices in use"""
    if kind == 'CPU':
        for s in bpy.data.scenes: s.cycles.device = 'CPU'
        return [cpu_name()]
    p = bpy.context.preferences.addons['cycles'].preferences
    try: p.compute_device_type = kind
    except TypeError: return []
    try: p.refresh_devices()
    except Exception: p.get_devices()
    names = []
    for d in p.devices:
        d.use = d.type == kind
        if d.use: names.append(d.name)
    if names:
        for s in bpy.data.scenes: s.cycles.device = 'GPU'; s.cycles.denoising_use_gpu = True
    return names

def shot(scene, path, scale=100, spp=None):
    """render one scene to an EXR and give back the seconds"""
    s = bpy.data.scenes[scene]; r = s.render; r.threads_mode = 'AUTO'; r.use_persistent_data = False
    f = r.image_settings
    try: f.media_type = 'IMAGE'
    except Exception: pass
    f.file_format = 'OPEN_EXR'; f.color_mode = 'RGBA'; f.color_depth = '16'
    old = (r.resolution_percentage, s.cycles.samples); r.resolution_percentage = scale
    if spp: s.cycles.samples = spp
    r.filepath = path; r.use_file_extension = False
    if os.path.exists(path): os.remove(path)
    t = time.perf_counter(); bpy.ops.render.render(write_still=True, scene=scene); dt = time.perf_counter() - t
    r.resolution_percentage, s.cycles.samples = old
    if not os.path.exists(path) or os.path.getsize(path) < 500: raise RuntimeError('no picture came out')
    return dt

def load(path):
    im = bpy.data.images.load(path, check_existing=False); im.colorspace_settings.name = 'Linear Rec.709'
    w, h = im.size; a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im)
    return a.reshape(h, w, 4)[::-1]

# ---------------------------------------------------------------- finishing: sky, moon rays, glow, colour
def blur(a, sg):
    h, w = a.shape[:2]; p = int(sg * 3) + 1; b = np.pad(a, ((p, p), (p, p), (0, 0)), 'edge'); H, W = b.shape[:2]
    fy = np.fft.fftfreq(H)[:, None]; fx = np.fft.rfftfreq(W)[None]; g = np.exp(-2 * (np.pi * sg) ** 2 * (fx * fx + fy * fy))[..., None]
    return np.fft.irfft2(np.fft.rfft2(b, axes=(0, 1)) * g, s=(H, W), axes=(0, 1))[p:p + h, p:p + w].astype(np.float32)
def sample(a, x, y):
    h, w = a.shape[:2]; x = np.clip(x, 0, w - 1.001); y = np.clip(y, 0, h - 1.001); x0 = x.astype(int); y0 = y.astype(int); fx = (x - x0)[..., None]; fy = (y - y0)[..., None]
    return (a[y0, x0] * (1 - fx) + a[y0, x0 + 1] * fx) * (1 - fy) + (a[y0 + 1, x0] * (1 - fx) + a[y0 + 1, x0 + 1] * fx) * fy
def resize(a, w, h):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); return sample(a, (x + 0.5) * a.shape[1] / w - 0.5, (y + 0.5) * a.shape[0] / h - 0.5).astype(np.float32)
def small(a, k): h, w = a.shape[0] // k * k, a.shape[1] // k * k; return a[:h, :w].reshape(h // k, k, w // k, k, -1).mean((1, 3))
def agx(v, punch, sat):
    A = np.array([[0.842479062253094, 0.0784335999999992, 0.0792237451477643], [0.0423282422610123, 0.878468636469772, 0.0791661274605434], [0.0423756549057051, 0.0784336, 0.879142973793104]], np.float32)
    B = np.array([[1.19687900512017, -0.0980208811401368, -0.0990297440797205], [-0.0528968517574562, 1.15190312990417, -0.0989611768448433], [-0.0529716355144438, -0.0980434501171241, 1.15107367264116]], np.float32)
    x = np.clip(np.log2(np.maximum(np.maximum(v, 0) @ A.T, 1e-10)), -12.47393, 4.026069); x = (x + 12.47393) / 16.5; x2 = x * x; x4 = x2 * x2
    x = 15.5 * x4 * x2 - 40.14 * x4 * x + 31.96 * x4 - 6.868 * x2 * x + 0.4298 * x2 + 0.1191 * x - 0.00232
    x = np.clip(x, 0, 1) ** punch; l = (x @ np.array([0.2126, 0.7152, 0.0722], np.float32))[..., None]
    return np.clip((l + sat * (x - l)) @ B.T, 0, 1)
def finish(exr, png):
    R = load(exr); h, w = R.shape[:2]; c, a = R[..., :3], np.clip(R[..., 3:], 0, 1); z = np.load(os.path.join(HERE, 'sky.npz')); mx, my = [float(q) for q in z['moon']]
    sky = resize(z['sky'].astype(np.float32), w, h); y, x = np.mgrid[0:h, 0:w].astype(np.float32); u = (x + 0.5) / w; v = (y + 0.5) / h; mr = np.hypot(u - mx, (v - my) * h / w)
    f = c + sky * (1 - a); k = max(1, w // 270); sm = small(np.minimum(sky, 2.2) * (1 - a) * np.exp(-(mr / 0.42) ** 2)[..., None], k); hh, ww = sm.shape[:2]; yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
    acc = np.zeros_like(sm); wt = 1.0; tt = 0.0; X0, Y0 = mx * ww, my * hh
    for j in range(40): q = 1 + 0.036 * j; acc += sample(sm, X0 + (xx - X0) / q, Y0 + (yy - Y0) / q) * wt; tt += wt; wt *= 0.945
    f += resize(blur(acc / tt, 1.6), w, h) * np.array([0.66, 0.86, 1.0], np.float32) * (0.18 + 0.55 * np.clip((0.62 - v) / 0.35, 0, 1)[..., None]) * (1 - 0.55 * a)
    b = small(np.clip(f - 0.80, 0, 5), k); q = w / 1080 * 4 / k; f += resize(blur(b, 1.2 * q) * 0.26 + blur(b, 4 * q) * 0.18 + blur(b, 14.5 * q) * 0.17, w, h)
    f *= (1 - 0.62 * np.clip(np.hypot(u - 0.5, (v - 0.55) * 0.95) - 0.36, 0, 1) ** 1.25 * 2.0).clip(0.2, 1)[..., None]
    o = np.clip(agx(f * 1.30, 1.20, 1.24) + np.random.default_rng(1).normal(0, 0.0055, (h, w, 1)).astype(np.float32), 0, 1)
    save(o, np.ones((h, w, 1), np.float32), png, 'JPEG')
def save(rgb, al, path, fmt):
    h, w = rgb.shape[:2]; im = bpy.data.images.new('o', w, h, alpha=True); im.colorspace_settings.name = 'sRGB'
    im.pixels.foreach_set(np.concatenate([rgb, al], -1)[::-1].astype(np.float32).ravel()); im.filepath_raw = path; im.file_format = fmt; im.save(quality=93) if fmt == 'JPEG' else im.save(); bpy.data.images.remove(im)
def strip(exrs, png):
    """the five drawings of the hero side by side"""
    L = []
    for p in exrs: R = load(p); h, w = R.shape[:2]; R = R[int(h * 0.49):, int(w * 0.20):int(w * 0.96)]; k = 2 if w > 800 else 1; L.append(small(R, k))
    R = np.concatenate(L, 1); bg = np.array([0.020, 0.030, 0.052], np.float32); save(agx((R[..., :3] + bg * (1 - np.clip(R[..., 3:], 0, 1))) * 1.30, 1.20, 1.24), np.ones(R.shape[:2] + (1,), np.float32), png, 'JPEG')

# ---------------------------------------------------------------- the run
def run():
    print('\n  ============================================\n   Style 1 - speed test\n  ============================================\n', flush=True)
    pc = 12 if QUICK else 100; tmp = lambda n: os.path.join(OUT, n + '.exr'); kind = names = None; prep = 0
    for k in (['CPU'] if FORCE_CPU else ['OPTIX', 'CUDA', 'HIP', 'ONEAPI', 'CPU']):
        try:
            names = use(k)
            if not names: continue
            say('1/3  Getting ready on:', ' + '.join(names), '(' + k + ')', '- the first time can take a few minutes'); t = time.perf_counter()
            shot(HERO[0], tmp('warm'), 12, 1); shot('full', tmp('warm'), 8, 1); prep = time.perf_counter() - t; kind = k; break
        except Exception as e: say('   ', k, 'did not work, trying the next one:', str(e).strip().splitlines()[-1][:160] if str(e).strip() else type(e).__name__)
    if not kind: raise RuntimeError('no device could render')
    say('2/3  The whole picture, 1080 x 1920 ...'); full = shot('full', tmp('full'), pc); say('     %.1f seconds' % full)
    say('3/3  Five drawings of the hero ...'); hero = []
    for n in HERO: hero.append(shot(n, tmp(n), pc)); say('     drawing %d: %.1f seconds' % (len(hero), hero[-1]))
    say('Finishing the picture ...'); finish(tmp('full'), os.path.join(OUT, 'picture.jpg')); strip([tmp(n) for n in HERO], os.path.join(OUT, 'hero.jpg'))
    for n in ['warm', 'full'] + HERO:
        try: os.remove(tmp(n))
        except OSError: pass
    R = dict(device=' + '.join(names), kind=kind, cpu=cpu_name(), blender=bpy.app.version_string, prepare=round(prep, 1), full=round(full, 2), hero=round(sum(hero) / len(hero), 2), hero_all=[round(x, 2) for x in hero], quick=QUICK)
    json.dump(R, open(os.path.join(OUT, 'result.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); page(R); return R

def dur(s):
    """seconds -> Arabic words"""
    def n(v, one, few):                       # 2.5 / 7 / 48, with the right word after it
        t = ('%.1f' % v).rstrip('0').rstrip('.') if v < 10 else '%d' % round(v)
        return t + ' ' + (few if '.' not in t and 3 <= int(t) <= 10 else one)
    if s < 180: return ('%.1f' % s if s < 20 else '%d' % round(s)) + ' ثانية'
    if s < 5400: return n(s / 60, 'دقيقة', 'دقايق')
    return n(s / 3600, 'ساعة', 'ساعات')
def page(R):
    C_ = CLOUD or R; gpu = R['kind'] != 'CPU'; ratio = C_['full'] / R['full']; N = 480
    head = ('لابتوبك أسرع من السحابة <b>%s</b> مرة' % (('%.1f' % ratio) if ratio < 10 else round(ratio))) if ratio >= 1.15 else ('السحابة أسرع من لابتوبك <b>%.1f</b> مرة' % (1 / ratio)) if ratio <= 0.87 else 'نفس السرعة تقريباً'
    row = lambda a, b, c: '<tr><th>%s</th><td class="me">%s</td><td>%s</td></tr>' % (a, b, c)
    t = ''.join([row('الصورة الكاملة', dur(R['full']), dur(C_['full'])), row('رسمة وحدة للبطل', dur(R['hero']), dur(C_['hero'])), row('فيديو 40 ثانية إذا كل صورة تنرندر كاملة <small>(480 صورة، حساب)</small>', dur(R['full'] * N), dur(C_['full'] * N)), row('480 رسمة للبطل وحده <small>(حساب)</small>', dur(R['hero'] * N), dur(C_['hero'] * N))])
    note = 'اشتغل على كارت الشاشة.' if gpu else 'اشتغل على المعالج، لأن بلندر ما لگه كارت شاشة يدعمه بهذا الجهاز.'
    P = '''<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>نتيجة تجربة اللابتوب</title>
<style>*{box-sizing:border-box}body{margin:0;background:#0b1220;color:#eef2fa;font:17px/1.7 "Segoe UI",Tahoma,"Noto Sans Arabic",sans-serif}main{max-width:1080px;margin:0 auto;padding:36px 20px;display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:32px;align-items:start}
h1{font-size:34px;line-height:1.35;margin:0 0 6px}h1 b{color:#ffb54a}p{margin:0 0 18px;color:#a9b6cc}img{width:100%;display:block;border-radius:14px}table{width:100%;border-collapse:collapse;margin:22px 0;font-size:18px}th,td{padding:14px 10px;border-bottom:1px solid #22304a;text-align:right}th{font-weight:500;color:#c9d4e6}thead th{color:#8fa0bd;font-size:15px}td{white-space:nowrap}td.me{color:#ffb54a;font-weight:700}small{display:block;color:#8fa0bd;font-size:14px}.dev{background:#131d31;border-radius:12px;padding:14px 16px;color:#c9d4e6}.dev bdi{color:#fff;font-weight:600}@media(max-width:820px){main{grid-template-columns:1fr}h1{font-size:27px}}</style>
<main><section><h1>@HEAD@</h1><p>@NOTE@</p><table><thead><tr><th>شنو انرندر</th><th>لابتوبك</th><th>السحابة</th></tr></thead><tbody>@ROWS@</tbody></table><div class="dev">الجهاز: <bdi>@DEV@</bdi><br>المعالج: <bdi>@CPU@</bdi><br>التحضير أول مرة: @PREP@</div><p style="margin-top:18px">صوّر هاي الصفحة ودزها لكلود بالمحادثة.</p><img src="hero.jpg" alt="خمس رسمات للبطل انرندرن على هذا الجهاز"></section><img src="picture.jpg" alt="الصورة الكاملة اللي انرندرت على هذا الجهاز"></main></html>'''
    for k, v in dict(HEAD=head, NOTE=note, ROWS=t, DEV=html.escape(R['device']), CPU=html.escape(R['cpu']), PREP=dur(R['prepare'])).items(): P = P.replace('@' + k + '@', v)
    open(os.path.join(OUT, 'result.html'), 'w', encoding='utf-8').write(P)

if __name__ == '__main__':
    try: R = run(); print('\n  DONE.  Whole picture: %.1f s   |   one hero drawing: %.1f s   |   %s\n' % (R['full'], R['hero'], R['device']), flush=True)
    except Exception:
        traceback.print_exc(); open(os.path.join(OUT, 'error.txt'), 'w', encoding='utf-8').write(traceback.format_exc()); print('\n  Something went wrong. Please send the file  result\\error.txt  to Claude.\n', flush=True); sys.exit(3)
