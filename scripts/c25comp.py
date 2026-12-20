# -*- coding: utf-8 -*-
# 2.5D cartoon compositor: 3D frames + corner speaker circle (live clip / presenter) + waveform + captions + end card
import sys, json, os, math, subprocess, numpy as np, cv2, wave
from PIL import Image, ImageDraw, ImageFont
CFG = json.load(open(sys.argv[1])); D = CFG['dir']; FPS = 30; W, H = 1080, 1920
FD = os.environ.get('C25F', '/home/claude/fonts'); _f = {}
def F(n, s):
    if (n, s) not in _f: _f[(n, s)] = ImageFont.truetype(f'{FD}/' + {'c8': 'cairo800.ttf', 'c6': 'cairo600.ttf', 'lx': 'LANTX.ttf'}[n], s)
    return _f[(n, s)]
OR = (255, 122, 26)
def text_im(t, font, fill=(255, 255, 255), stroke=0, sfill=(0, 0, 0), rtl=True, pad=14):
    kw = dict(direction='rtl', language='ar') if rtl else {}
    l, tp, r, b = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), t, font=font, stroke_width=stroke, **kw)
    im = Image.new('RGBA', (r - l + 2 * pad, b - tp + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - l, pad - tp), t, font=font, fill=fill, stroke_width=stroke, stroke_fill=sfill, **kw); return np.array(im)
def blit(c, s, x, y, a=1.0, sc=1.0):
    if a <= 0.003: return
    if abs(sc - 1) > 1e-3: s = cv2.resize(s, (max(1, int(s.shape[1] * sc)), max(1, int(s.shape[0] * sc))), interpolation=cv2.INTER_AREA if sc < 1 else cv2.INTER_LINEAR)
    x, y = int(round(x)), int(round(y)); h, w = s.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    p = s[y0 - y:y1 - y, x0 - x:x1 - x]; al = (p[..., 3:4].astype(np.float32) / 255) * a
    c[y0:y1, x0:x1] = (c[y0:y1, x0:x1] * (1 - al) + p[..., :3] * al).astype(np.uint8)
ease = lambda t: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, t)))
back = lambda t: (lambda t: 1 + 2.7 * (t - 1) ** 3 + 1.7 * (t - 1) ** 2)(min(1, max(0, t)))
# ---------- audio envelope ----------
w = wave.open(f'{D}/work/mix.wav'); SR = w.getframerate(); AU = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
DUR = len(AU) / SR; NF = int(DUR * FPS)
def band_env(n=9):
    out = np.zeros((NF, n), np.float32); hop = SR // FPS
    for i in range(NF):
        seg = AU[i * hop:i * hop + 2048]
        if len(seg) < 2048: seg = np.pad(seg, (0, 2048 - len(seg)))
        sp = np.abs(np.fft.rfft(seg * np.hanning(2048))); ed = np.geomspace(4, 220, n + 1).astype(int)
        out[i] = [sp[ed[k]:ed[k + 1]].mean() for k in range(n)]
    out = out / (np.percentile(out, 97, axis=0) + 1e-6); out = np.clip(out, 0, 1) ** 0.7
    for i in range(1, NF): out[i] = np.maximum(out[i], out[i - 1] * 0.72)
    return out
BE = band_env()
# ---------- speaker circle ----------
R = 150; CX, CY = 200, 330
def circ_mask(r):
    m = np.zeros((2 * r, 2 * r), np.uint8); cv2.circle(m, (r, r), r - 1, 255, -1, cv2.LINE_AA); return m
MASK = circ_mask(R)
def ring_sprite(r, col=OR):
    s = 2 * r + 60; im = np.zeros((s, s, 4), np.uint8); c = s // 2
    sh = np.zeros((s, s), np.uint8); cv2.circle(sh, (c, c + 8), r + 10, 150, -1, cv2.LINE_AA); sh = cv2.GaussianBlur(sh, (0, 0), 10); im[..., 3] = sh
    ov = np.zeros((s, s, 4), np.uint8); cv2.circle(ov, (c, c), r + 12, (20, 18, 16, 255), -1, cv2.LINE_AA); cv2.circle(ov, (c, c), r + 8, (*col, 255), -1, cv2.LINE_AA); cv2.circle(ov, (c, c), r + 1, (255, 255, 255, 255), -1, cv2.LINE_AA); cv2.circle(ov, (c, c), r - 1, (0, 0, 0, 0), -1, cv2.LINE_AA)
    a = ov[..., 3:4] / 255.; im[..., :3] = (ov[..., :3] * a).astype(np.uint8); im[..., 3] = np.maximum(im[..., 3], ov[..., 3]); 
    hole = np.zeros((s, s), np.uint8); cv2.circle(hole, (c, c), r - 1, 255, -1, cv2.LINE_AA); im[..., 3] = np.where(hole > 0, np.minimum(im[..., 3], 255 - hole), im[..., 3]); return im
RING = ring_sprite(R)
hat = cv2.cvtColor(cv2.imread(os.environ.get('C25W', '/home/claude/w') + '/photos/hat_raw.jpg'), cv2.COLOR_BGR2RGB)[393:1383, 45:1035]
HAT = cv2.resize(hat, (2 * R, 2 * R), interpolation=cv2.INTER_AREA); HATB = cv2.resize(hat, (640, 640), interpolation=cv2.INTER_AREA)
def pill(w_, h_, col, a=235):
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0)); ImageDraw.Draw(im).rounded_rectangle((0, 0, w_ - 1, h_ - 1), h_ // 2, fill=(*col, a)); return np.array(im)
LIVE_T = text_im('بث مباشر', F('c8', 30), (255, 255, 255)); LIVE_P = pill(LIVE_T.shape[1] + 48, 54, (22, 20, 18))
XM1 = text_im('X_man', F('c8', 36), (255, 255, 255), rtl=False); XM2 = text_im('@marbakh0', F('c6', 26), (255, 200, 150), rtl=False); XP = pill(250, 104, (22, 20, 18), 225)
NAME = text_im(CFG.get('speaker', 'عامر عبد الجبار'), F('c8', 28), (255, 255, 255)); NAMEP = pill(NAME.shape[1] + 30, 52, (22, 20, 18), 225)
WVP = pill(2 * R + 10, 84, (22, 20, 18), 215)
def draw_wave(c, fi, cx, y, wd, hmax, col=(255, 255, 255), n=9):
    e = BE[min(fi, NF - 1)]; order = [8, 6, 4, 2, 0, 1, 3, 5, 7][:n]; bw = wd / n
    for k in range(n):
        v = e[order[k] if n == 9 else k % 9]; hh = int(6 + v * hmax); x = int(cx - wd / 2 + bw * (k + 0.5))
        cv2.line(c, (x, int(y - hh / 2)), (x, int(y + hh / 2)), col if k % 2 else OR, max(4, int(bw * 0.45)), cv2.LINE_AA)
# live clip crop track
SEGS = CFG['segs']   # [{t0,t1,kind:'live'|'vo', frames:dir, src0, track:file}]
def load_track(fn):
    tr = np.array([r[:5] for r in json.load(open(fn)) if len(r) >= 5 and r[1] is not None], np.float32); return tr
for s in SEGS:
    if s['kind'] == 'live': s['tr'] = load_track(s['track'])
_still = {}
def live_crop(s, t):
    if s.get('still'):
        if s['still'] not in _still: _still[s['still']] = cv2.cvtColor(cv2.imread(s['still']), cv2.COLOR_BGR2RGB)
        im = _still[s['still']]; k = 1.0 + 0.08 * min(1, (t - s['t0']) / max(1e-3, s['t1'] - s['t0'])); n = im.shape[0]; c = int(n / k); o = (n - c) // 2
        return cv2.resize(im[o:o + c, o:o + c], (2 * R, 2 * R), interpolation=cv2.INTER_AREA)
    tr = s['tr']; ts = s['src0'] + (t - s['t0']); k = max(1.6, 0)   # smooth over ±1.6 s
    wgt = np.exp(-((tr[:, 0] - ts) / 0.9) ** 2); wgt /= wgt.sum() + 1e-9
    x, y, w_, h_ = (tr[:, 1:] * wgt[:, None]).sum(0); cxf, cyf = x + w_ / 2, y + h_ * 0.62; half = max(150, w_ * 0.98)
    fi = int(round((t - s['t0']) * FPS)) + 1; fn = f"{s['frames']}/{fi:05d}.jpg"
    if not os.path.exists(fn): return None
    im = cv2.cvtColor(cv2.imread(fn), cv2.COLOR_BGR2RGB); hh, ww = im.shape[:2]
    x0 = int(min(max(0, cxf - half), ww - 2 * half)); y0 = int(min(max(0, cyf - half), hh - 2 * half)); cr = im[y0:int(y0 + 2 * half), max(0, x0):int(max(0, x0) + 2 * half)]
    return cv2.resize(cr, (2 * R, 2 * R), interpolation=cv2.INTER_AREA)
def seg_at(t):
    for s in SEGS:
        if s['t0'] <= t < s['t1']: return s
    return SEGS[-1]
def draw_speaker(c, t, fi):
    if t < SPK_FROM: return
    s = seg_at(t); lt = t - max(s['t0'], SPK_FROM); sc = 0.6 + 0.4 * back(lt / 0.3); a = ease(lt / 0.15)
    img = (live_crop(s, t) if s['kind'] == 'live' else HAT)
    if img is None: img = HAT
    lvl = BE[min(fi, NF - 1)].mean(); sc *= 1 + 0.035 * lvl
    spr = np.dstack([img, MASK])
    blit(c, RING, CX - RING.shape[1] * sc / 2, CY - RING.shape[0] * sc / 2, a, sc); blit(c, spr, CX - R * sc, CY - R * sc, a, sc)
    y = CY + R + 26
    blit(c, WVP, CX - WVP.shape[1] / 2, y, a * 0.95); draw_wave(c, fi, CX, y + 42, 2 * R - 40, 56)
    if s['kind'] == 'live':
        px, py = CX - LIVE_P.shape[1] / 2, CY - R - 44
        blit(c, LIVE_P, px, py, a); blit(c, LIVE_T, px + 40 - 14 + 6, py + (54 - LIVE_T.shape[0]) / 2 - 1, a)
        ph = (t * 1.25) % 1; cv2.circle(c, (int(px + 24), int(py + 27)), int(8 + 12 * ph), (255, 60, 60), 2, cv2.LINE_AA) if ph < 0.75 else None; cv2.circle(c, (int(px + 24), int(py + 27)), 8, (240, 40, 40), -1, cv2.LINE_AA)
        blit(c, NAMEP, CX - NAMEP.shape[1] / 2, y + 96, a); blit(c, NAME, CX - NAME.shape[1] / 2, y + 96 + (52 - NAME.shape[0]) / 2 - 1, a)
    else:
        blit(c, XP, CX - 125, y + 96, a); blit(c, XM1, CX - XM1.shape[1] / 2, y + 92, a); blit(c, XM2, CX - XM2.shape[1] / 2, y + 142, a)
# ---------- opening headline (optional) ----------
# CFG.title = {"text": "...", "kicker": "...", "t0": 0.2, "t1": 5.0}: news headline over the first shot, wipes in from the right
# CFG.spk_from = seconds: the speaker circle waits until then (the opening is the news itself, not the presenter)
TT = CFG.get('title'); SPK_FROM = CFG.get('spk_from', 0)
if TT:
    _ts = 108; _tf = F('lx', _ts)
    while _ts > 64 and ImageDraw.Draw(Image.new('L', (1, 1))).textlength(TT['text'], font=_tf, direction='rtl') > 920: _ts -= 6; _tf = F('lx', _ts)
    TTI = text_im(TT['text'], _tf, (255, 255, 255), stroke=5, sfill=(12, 10, 10), pad=16)
    TKI = text_im(TT['kicker'], F('c8', 40), (255, 255, 255), pad=8) if TT.get('kicker') else None
def draw_title(c, t):
    if not TT or t < TT['t0'] or t > TT['t1'] + 0.45: return
    lt = t - TT['t0']; out = ease((t - TT['t1']) / 0.45); a = 1 - out
    bh = TTI.shape[0] + 36; y0 = int(236 - 50 * out); bw = int(W * ease(lt / 0.32))
    if bw > 2:
        reg = c[y0:y0 + bh, W - bw:W].astype(np.float32); c[y0:y0 + bh, W - bw:W] = (reg * (1 - 0.74 * a) + np.array([16, 13, 12], np.float32) * 0.74 * a).astype(np.uint8)
        st = c[y0 + bh - 9:y0 + bh, W - bw:W].astype(np.float32); c[y0 + bh - 9:y0 + bh, W - bw:W] = (st * (1 - a) + np.array(OR, np.float32) * a).astype(np.uint8)
    if TKI is not None:
        ka = a * ease((lt - 0.18) / 0.2); kp = pill(TKI.shape[1] + 36, 66, OR); kx = W - 56 - kp.shape[1]
        blit(c, kp, kx, y0 - 40, ka); blit(c, TKI, kx + 18, y0 - 40 + (66 - TKI.shape[0]) / 2, ka)
    tw = TTI.shape[1]; vis = int(tw * ease((lt - 0.22) / 0.55))
    if vis > 2: blit(c, np.ascontiguousarray(TTI[:, tw - vis:]), W / 2 + tw / 2 - vis, y0 + 18 + (bh - 18 - TTI.shape[0]) / 2, a)
# ---------- source notes (optional): CFG.notes = [[t0, t1, "المصدر: ..."], ...] small pill under the captions ----------
NOTES = []
for _a, _b, _tx in CFG.get('notes', []):
    _im = text_im(_tx, F('c6', 30), (255, 238, 220), pad=8); NOTES.append((_a, _b, _im, pill(_im.shape[1] + 34, _im.shape[0] + 8, (18, 16, 15), 205)))
def draw_notes(c, t):
    for a_, b_, im, pp in NOTES:
        if a_ <= t <= b_:
            al = ease((t - a_) / 0.3) * (1 - ease((t - b_ + 0.3) / 0.3)); x = W / 2 - pp.shape[1] / 2; y = 1448
            blit(c, pp, x, y, al); blit(c, im, x + 17, y + 4, al)
# ---------- captions ----------
CAPS = CFG['caps']   # [[t, text, hot?], ...] one entry per word
GR = []; i = 0
while i < len(CAPS):
    g = [CAPS[i]]
    if i + 1 < len(CAPS) and CAPS[i + 1][0] - CAPS[i][0] < 0.9 and not CAPS[i][1].rstrip().endswith(('؟', '!', '،', '.', ':', '…')) and len(CAPS[i][1]) + len(CAPS[i + 1][1]) < 17 and not (len(CAPS[i]) > 3 and CAPS[i][3]): g.append(CAPS[i + 1]); i += 1
    GR.append(g); i += 1
_cc = {}
def cap_sprite(k):
    if k in _cc: return _cc[k]
    g = GR[k]; hot = any(len(x) > 2 and x[2] for x in g); txt = ' '.join(x[1] for x in g)
    fs = 104; f = F('c8', fs)
    while fs > 60 and ImageDraw.Draw(Image.new('L', (1, 1))).textlength(txt, font=f, direction='rtl') > 900: fs -= 6; f = F('c8', fs)
    _cc[k] = text_im(txt, f, (255, 200, 60) if hot else (255, 255, 255), stroke=10, sfill=(12, 10, 10), pad=24); return _cc[k]
def draw_caption(c, t, y=1345):
    k = -1
    for j, g in enumerate(GR):
        if g[0][0] <= t: k = j
    if k < 0: return
    t0 = GR[k][0][0]; t1 = GR[k + 1][0][0] if k + 1 < len(GR) else t0 + 1.4
    if t > min(t1, t0 + 1.9): return
    s = cap_sprite(k); sc = 0.82 + 0.18 * back((t - t0) / 0.14)
    blit(c, s, W / 2 - s.shape[1] * sc / 2, y - s.shape[0] * sc / 2, 1, sc)
# ---------- end card ----------
T_END = CFG['t_end']; EQ = [text_im(x, F('c8', 76), (255, 255, 255), stroke=8, sfill=(120, 40, 0), pad=20) for x in CFG.get('end_q', [])]; EQ_T = CFG.get('end_q_t', T_END + 2.6)
EX1 = text_im('X_man', F('c8', 92), (255, 255, 255), rtl=False); EX2 = text_im('@marbakh0', F('c6', 44), (60, 24, 0), rtl=False)
BG = np.zeros((H, W, 3), np.float32); yy = np.linspace(0, 1, H)[:, None]; BG[:] = np.array([255, 132, 34]) * (1 - yy)[..., None] + np.array([226, 84, 6]) * yy[..., None]
xx, y2 = np.meshgrid(np.arange(W), np.arange(H)); BG *= (1 - 0.25 * (((xx - 540) / 900) ** 2 + ((y2 - 800) / 1500) ** 2))[..., None]; BG = np.clip(BG, 0, 255).astype(np.uint8)
MB = circ_mask(320); RB = ring_sprite(320, (255, 255, 255))
def end_card(c, t, fi):
    lt = t - T_END; k = ease(lt / 0.35)
    m = np.zeros((H, W), np.uint8); cv2.circle(m, (CX, CY), int(k * 2300), 255, -1, cv2.LINE_AA); m3 = (m[..., None] / 255.)
    card = BG.copy(); sc = 0.7 + 0.3 * back((lt - 0.1) / 0.35); sc *= 1 + 0.02 * BE[min(fi, NF - 1)].mean(); cy = 720
    blit(card, RB, 540 - RB.shape[1] * sc / 2, cy - RB.shape[0] * sc / 2, 1, sc); blit(card, np.dstack([HATB, MB]), 540 - 320 * sc, cy - 320 * sc, 1, sc)
    draw_wave(card, fi, 540, 1150, 520, 110, (255, 255, 255))
    a = ease((lt - 0.3) / 0.25); blit(card, EX1, 540 - EX1.shape[1] / 2, 1235, a); blit(card, EX2, 540 - EX2.shape[1] / 2, 1345, a)
    for i, q in enumerate(EQ):
        a = ease((t - EQ_T - i * 0.5) / 0.25); blit(card, q, 540 - q.shape[1] / 2, 1470 + i * 120 + 20 * (1 - a), a)
    c[:] = (c * (1 - m3) + card * m3).astype(np.uint8)
# ---------- main ----------
STILLS = [float(x) for x in os.environ.get('STILLS', '').split(',') if x]
N3D = CFG['n3d']
def frame(fi):
    t = fi / FPS; fn = f"{D}/fr/f{min(fi, N3D - 1):05d}.jpg"
    c = cv2.cvtColor(cv2.imread(fn), cv2.COLOR_BGR2RGB) if os.path.exists(fn) else np.full((H, W, 3), 60, np.uint8)
    if c.shape[0] != H: c = cv2.resize(c, (W, H), interpolation=cv2.INTER_CUBIC)
    # soft bloom
    sm_ = cv2.GaussianBlur(cv2.resize(c, (270, 480)), (0, 0), 6); gl = cv2.resize(np.clip((sm_.astype(np.float32) - 150) * 2.2, 0, 255).astype(np.uint8), (W, H)); c = cv2.add(c, (gl * 0.22).astype(np.uint8))
    draw_title(c, t)
    if t < T_END: draw_notes(c, t)
    if t < T_END + 0.4: draw_speaker(c, t, fi)
    if t >= T_END: end_card(c, t, fi)
    if t < T_END or not EQ or t < EQ_T: draw_caption(c, t, 1345 if t < T_END else 1560)
    return c
if STILLS:
    for t in STILLS: Image.fromarray(frame(int(t * FPS))).save(f"{D}/cs_{t:.2f}.jpg", quality=88)
    sys.exit()
out = f"{D}/video.mp4"
# loudness: the voice alone has a high crest factor, so loudnorm alone stopped ~1 LU short (true-peak bound).
# gentle compression + peak limiter first, then loudnorm → about -14 LUFS, -1 dBTP
LN = 'acompressor=threshold=0.08:ratio=3:attack=6:release=100:makeup=2,alimiter=limit=0.6:attack=3:release=40:level=0,loudnorm=I=-14:TP=-1.0:LRA=11'
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{D}/work/mix.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-maxrate', '9M', '-bufsize', '18M', '-pix_fmt', 'yuv420p',
                      '-af', LN, '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', CFG['out']], stdin=subprocess.PIPE)
for fi in range(NF): p.stdin.write(frame(fi).tobytes())
p.stdin.close(); p.wait(); print('OUT', CFG['out'], DUR)
