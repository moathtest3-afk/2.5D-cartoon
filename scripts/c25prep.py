# -*- coding: utf-8 -*-
# prep a 2.5D short: audio mix, envelope, live frames, merged face track, auto caption words
# usage: c25prep.py <name> ; reads ~/c25d/<name>/spec.json  {"segs":[["vo","i2",0,5.3],["live",2,143.4,167.8],...], "tracks":[...]}
import sys, json, os, subprocess, numpy as np, wave
name = sys.argv[1]; D = os.environ.get('C25D', os.path.expanduser('~/c25d')) + f'/{name}'; W = os.environ.get('C25W', '/home/claude/w'); spec = json.load(open(f'{D}/spec.json'))
os.makedirs(f'{D}/work', exist_ok=True); os.makedirs(f'{D}/web', exist_ok=True)
VO = json.load(open(f'{W}/vo/vo.json')); FIX = json.load(open(f'{W}/fixes.json'))['all']
N = "loudnorm=I=-16:TP=-2:LRA=9,aresample=48000"
segs = []; t = 0.0; words = []; lst = []
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
for i, s in enumerate(spec['segs']):
    kind, key, a, b = s; out = f'{D}/work/s{i}.wav'; L = b - a
    if kind == 'vo':
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(L), '-i', f'{W}/vo/{key}.mp3', '-af', f'{N},afade=t=out:st={L-0.08:.2f}:d=0.08', '-ac', '1', out], check=True)
    else:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(L), '-i', f'{W}/v{key}.mp4', '-vn', '-af', f'{N},afade=t=in:d=0.06,afade=t=out:st={L-0.09:.2f}:d=0.09', '-ac', '1', out], check=True)
    d = dur(out); seg = dict(t0=round(t, 3), t1=round(t + d, 3), kind=kind, key=key, a=a, b=b)
    if kind == 'vo':
        ws = [[w[0] - a + t, w[2]] for w in VO[key] if a - 0.05 <= w[0] < b]
    else:
        fr = f'{D}/seg{i}'; os.makedirs(fr, exist_ok=True)
        if not os.path.exists(f'{fr}/00001.jpg'): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(L + 0.1), '-i', f'{W}/v{key}.mp4', '-r', '30', '-q:v', '4', f'{fr}/%05d.jpg'], check=True)
        seg.update(frames=fr, src0=a, track=f'{D}/work/track.json')
        raw = [[w[0], w[2].strip()] for sg in json.load(open(f'{W}/a{key}.json')) for w in sg['w'] if a - 0.12 <= w[0] < b - 0.15]
        toks = [w[1] for w in raw]
        for frm, to in FIX:           # sequence replacements
            n = len(frm); j = 0
            while j <= len(toks) - n:
                if toks[j:j + n] == frm:
                    for k in range(n): toks[j + k] = to[k] if k < len(to) else ''
                    j += n
                else: j += 1
        ws = [[raw[j][0] - a + t, toks[j]] for j in range(len(raw)) if toks[j]]
    seg['words'] = [[round(x, 2), y] for x, y in ws]; segs.append(seg); lst.append(f"file s{i}.wav"); t += d
open(f'{D}/work/l.txt', 'w').write('\n'.join(lst))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', f'{D}/work/l.txt', '-af', 'apad=pad_dur=0.25', '-ar', '48000', '-ac', '1', f'{D}/work/mix.wav'], check=True)
w = wave.open(f'{D}/work/mix.wav'); sr = w.getframerate(); a_ = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
n = int(len(a_) / sr * 30); env = [float(np.sqrt((a_[int(i * sr / 30):int((i + 1) * sr / 30)] ** 2).mean())) for i in range(n)]; m = np.percentile(env, 95); env = [round(min(1, e / m), 2) for e in env]
open(f'{D}/web/env.js', 'w').write('export const ENV=' + json.dumps(env) + ';')
tr = []
for f in spec.get('tracks', []): tr += [r[:5] for r in json.load(open(f'{W}/tr/{f}.json')) if len(r) >= 5 and r[1] is not None]
json.dump(sorted(tr), open(f'{D}/work/track.json', 'w'))
json.dump(segs, open(f'{D}/segs.json', 'w'), ensure_ascii=False, indent=0)
print('TOTAL', round(t, 3), 'frames', n)
for i, s in enumerate(segs):
    print(f"--- seg{i} {s['kind']} {s['key']} t {s['t0']}–{s['t1']}  f {round(s['t0']*30)}–{round(s['t1']*30)}")
    print(' '.join(f"{w[1]}@{w[0]}" for w in s['words']))
