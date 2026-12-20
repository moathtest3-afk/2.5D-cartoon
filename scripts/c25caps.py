# -*- coding: utf-8 -*-
import json, os
def build(name, out, end_q, hot=(), edits=None, drop_outro_after=3, speaker='عامر عبد الجبار', title=None, spk_from=0, notes=None):
    """edits: {seg_index: {word_index: 'new text' | None}}  (None deletes the word)"""
    D = os.environ.get('C25D', os.path.expanduser('~/c25d')) + f'/{name}'; segs = json.load(open(f'{D}/segs.json')); caps = []; edits = edits or {}
    for i, s in enumerate(segs):
        ws = [list(w) for w in s['words']]
        for j, new in (edits.get(i) or {}).items():
            ws[j][1] = new
        ws = [w for w in ws if w[1]]
        if i == len(segs) - 1 and s['kind'] == 'vo': ws = ws[:drop_outro_after]      # only «أني إكس مان» as caption; the question is on the end card
        for k, w in enumerate(ws):
            nxt = ws[k + 1][0] if k + 1 < len(ws) else s['t1']
            e = [w[0], w[1], w[1].strip('؟!،.…') in hot]
            if nxt - w[0] > 0.85 or k == len(ws) - 1: e.append(True)
            caps.append(e)
    last = segs[-1]; n3d = round(last['t0'] * 30) if last['kind'] == 'vo' else round(last['t1'] * 30)
    cfg = dict(dir=D, out=out, n3d=n3d, t_end=last['t0'], end_q=end_q, end_q_t=last['t0'] + 1.45, speaker=speaker, caps=caps, title=title, spk_from=spk_from, notes=notes or [],
               segs=[{k: v for k, v in s.items() if k != 'words'} for s in segs])
    json.dump(cfg, open(f'{D}/comp.json', 'w'), ensure_ascii=False); print('comp.json', name, 'n3d', n3d, 'caps', len(caps)); return cfg
