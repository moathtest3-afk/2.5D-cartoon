// خور عبد الله — نسخة كرتون 2.5D مختصرة (صوت البث + أسئلة إكس مان)
import { sm, eo, back, arm, dist, cam, mkActors, pop, nod, LIGHTS as LB, lerp, lerp3, ramp, clamp, q } from './sk.js';
import { ENV } from './env.js';
export const FPS = 30, TOTAL = 1583;
export const SHOTS = [
  { id: 'hook', a: 0, b: 88, set: 'sea', light: 'day' },
  { id: 'office', a: 89, b: 380, set: 'office', light: 'indoor' },
  { id: 'welcome', a: 381, b: 497, set: 'talks', light: 'indoor' },
  { id: 'cancel', a: 498, b: 584, set: 'talks', light: 'indoor' },
  { id: 'redline', a: 585, b: 671, set: 'talks', light: 'indoor' },
  { id: 'court', a: 672, b: 1050, set: 'court', light: 'indoor' },
  { id: 'evidence', a: 1051, b: 1242, set: 'talks', light: 'indoor' },
  { id: 'noresult', a: 1243, b: 1397, set: 'talks', light: 'indoor' },
  { id: 'intl', a: 1398, b: 1508, set: 'intl', light: 'day' },
  { id: 'pillar', a: 1509, b: 1582, set: 'sea', light: 'day' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
export const lightFor = (S, f) => ({ ...LB[S.light], ...(S.id === 'intl' ? { shadowExt: 34 } : {}), ...(S.set === 'sea' ? { shadowExt: 30 } : {}) });

const CAMS = {
  hook: [
    { f: 0, pos: [0.5, 3.3, 4.6], look: [0, 3.0, 0.6], fov: 36 }, { f: 22, pos: [0.2, 3.15, 3.9], look: [0, 3.0, 0.6], fov: 33 },
    { f: 40, pos: [0.3, 3.2, 4.2], look: [0, 3.0, 0.6], fov: 34 },
    { f: 60, pos: [-3.4, 4.6, 14.5], look: [1.6, 2.2, -4], fov: 48, ease: 'easeOut', path: [[-1.5, 4.4, 8]] }, { f: 88, pos: [-3.9, 4.3, 15.2], look: [1.9, 2.2, -4], fov: 45, roll: 1.5 },
  ],
  office: [
    { f: 89, pos: [-0.3, 2.8, 8.6], look: [-0.4, 1.6, -2], fov: 40 }, { f: 106, pos: [0.0, 2.0, 5.2], look: [-0.7, 1.6, -1.6], fov: 33, ease: 'easeOut' },
    { f: 190, pos: [0.6, 1.95, 4.7], look: [-0.7, 1.6, -1.6], fov: 31, roll: 1.5 },
    { f: 206, pos: [-0.9, 1.9, 1.6], look: [0.05, 1.65, -2.85], fov: 29, ease: 'easeOut' }, { f: 270, pos: [-1.2, 1.9, 1.3], look: [0.05, 1.65, -2.85], fov: 27, roll: -1.5 },
    { f: 290, pos: [1.0, 2.2, 3.4], look: [2.6, 2.0, -3.0], fov: 36, ease: 'easeOut' }, { f: 336, pos: [2.6, 2.4, 1.6], look: [4.2, 2.5, -4.6], fov: 34 },
    { f: 352, pos: [4.5, 2.8, 0.4], look: [5.1, 3.0, -4.8], fov: 33, ease: 'easeOut' }, { f: 380, pos: [4.7, 2.9, -0.4], look: [5.2, 3.1, -4.8], fov: 30, roll: -2 },
  ],
  welcome: [
    { f: 381, pos: [0, 4.2, 11], look: [0, 1.4, 0], fov: 46 }, { f: 398, pos: [0.3, 3.0, 8.2], look: [0, 1.5, 2.6], fov: 37, ease: 'easeOut' },
    { f: 460, pos: [-0.5, 2.9, 7.6], look: [0, 1.5, 2.8], fov: 35, roll: -1.5 }, { f: 474, pos: [0.3, 2.8, 7.9], look: [0, 1.6, 3.2], fov: 35, ease: 'easeOut' }, { f: 497, pos: [0.6, 2.8, 7.7], look: [0, 1.6, 3.2], fov: 34, roll: 1.5 },
  ],
  cancel: [
    { f: 498, pos: [0, 2.9, 4.6], look: [0, 1.3, 1.0], fov: 38 }, { f: 516, pos: [0.25, 2.1, 3.5], look: [0, 1.75, 1.1], fov: 33, ease: 'easeOut' },
    { f: 560, pos: [-0.2, 2.0, 3.2], look: [0, 1.75, 1.1], fov: 31, roll: -1.5 }, { f: 572, pos: [0.3, 2.0, 3.4], look: [0, 1.7, 1.1], fov: 32 }, { f: 584, pos: [1.2, 2.4, 5.6], look: [1.8, 1.0, 2.8], fov: 36, ease: 'easeOut' },
  ],
  redline: [
    { f: 585, pos: [0, 6.0, 7.2], look: [0, 1.0, 0], fov: 42 }, { f: 600, pos: [0.4, 4.8, 6.2], look: [0, 1.0, 0.2], fov: 40, ease: 'easeOut' },
    { f: 636, pos: [-0.3, 4.2, 6.4], look: [0, 1.2, -0.2], fov: 38, roll: -2 }, { f: 652, pos: [0.3, 3.0, 6.6], look: [0, 1.7, -0.8], fov: 36, ease: 'easeOut' }, { f: 671, pos: [0.6, 2.8, 6.2], look: [0, 1.8, -1.0], fov: 34, roll: 1.5 },
  ],
  court: [
    { f: 672, pos: [0, 6.8, 9.6], look: [0, 4.2, -5], fov: 48 }, { f: 692, pos: [0.3, 3.4, 8.2], look: [0, 3.0, -4], fov: 42, ease: 'easeOut' }, { f: 752, pos: [-0.8, 3.0, 6.6], look: [0, 3.0, -4], fov: 38, roll: -1.5 },
    { f: 768, pos: [1.6, 2.7, 4.4], look: [3.1, 2.5, -1.0], fov: 38, ease: 'easeOut' }, { f: 824, pos: [2.2, 2.7, 3.9], look: [3.2, 2.5, -1.0], fov: 35, roll: 1.5 },
    { f: 842, pos: [0, 3.4, 3.0], look: [0, 3.1, -3.9], fov: 38, ease: 'easeOut' }, { f: 896, pos: [0.5, 3.1, 1.6], look: [0, 3.0, -3.9], fov: 33, roll: -1.5 },
    { f: 908, pos: [1.6, 2.9, 0.4], look: [1.1, 2.3, -2.7], fov: 34, ease: 'easeOut' }, { f: 918, pos: [1.7, 2.8, 0.2], look: [1.1, 2.3, -2.7], fov: 33 },
    { f: 930, pos: [2.8, 2.6, 3.8], look: [3.4, 2.4, -1.0], fov: 33, ease: 'easeOut' }, { f: 972, pos: [3.2, 2.5, 3.2], look: [3.4, 2.3, -1.0], fov: 30, roll: 2 },
    { f: 990, pos: [5.4, 3.9, 1.6], look: [6.5, 5.0, -5.7], fov: 38, ease: 'easeOut' }, { f: 1050, pos: [6.0, 4.6, -0.8], look: [6.5, 5.0, -5.7], fov: 30, roll: -2 },
  ],
  evidence: [
    { f: 1051, pos: [0, 2.6, 8.4], look: [0, 1.4, 1.0], fov: 42 }, { f: 1068, pos: [-0.2, 3.0, 7.6], look: [-0.1, 1.5, 2.2], fov: 36, ease: 'easeOut' }, { f: 1160, pos: [0.5, 2.9, 7.2], look: [0, 1.5, 2.2], fov: 34, roll: 1.5 },
    { f: 1174, pos: [0.0, 2.7, 4.0], look: [-0.15, 1.5, 0.9], fov: 36, ease: 'easeOut' }, { f: 1208, pos: [0.4, 2.8, 3.7], look: [0.0, 1.5, 0.8], fov: 34, roll: -1.5 },
    { f: 1220, pos: [-0.3, 1.75, 5.4], look: [-1.1, 1.6, 2.4], fov: 28, ease: 'easeOut' }, { f: 1242, pos: [-0.1, 1.75, 5.1], look: [-1.1, 1.6, 2.4], fov: 26 },
  ],
  noresult: [
    { f: 1243, pos: [-4.2, 2.6, 6.8], look: [0, 1.6, 0], fov: 42 }, { f: 1300, pos: [-0.6, 3.2, 6.2], look: [0, 3.2, -5], fov: 36, path: [[-2.6, 2.9, 7.2]] }, { f: 1322, pos: [0.4, 3.4, 4.4], look: [0, 3.7, -5.2], fov: 30 },
    { f: 1338, pos: [0.3, 3.0, 8.0], look: [0, 1.5, 3.0], fov: 36, ease: 'easeOut' }, { f: 1397, pos: [-0.5, 2.9, 7.4], look: [0, 1.5, 3.0], fov: 33, roll: -1.5 },
  ],
  intl: [
    { f: 1398, pos: [-0.8, 1.7, 17.0], look: [-2.0, 1.7, 12.5], fov: 36 }, { f: 1416, pos: [-0.6, 1.7, 17.3], look: [-2.0, 1.75, 12], fov: 35 },
    { f: 1440, pos: [0.3, 2.0, 25], look: [0, 6.8, -8], fov: 46, ease: 'easeOut', path: [[-0.6, 1.6, 20]] }, { f: 1508, pos: [0.8, 1.9, 22], look: [0, 7.6, -10], fov: 41, roll: 1.5 },
  ],
  pillar: [
    { f: 1509, pos: [2.5, 2.6, 5.5], look: [-6.5, 4.6, -14], fov: 46 }, { f: 1544, pos: [-3.2, 5.4, -3.6], look: [-7.5, 7.0, -14], fov: 38, ease: 'easeOut', path: [[0, 3.6, 1.5]] },
    { f: 1582, pos: [-4.6, 6.6, -6.4], look: [-7.4, 7.6, -14], fov: 31, roll: -2 },
  ],
};
const KICKS = [{ f: 24, a: 0.06 }, { f: 54, a: 0.03 }, { f: 567, a: 0.07 }, { f: 637, a: 0.03 }, { f: 655, a: 0.07 }, { f: 906, a: 0.05 }, { f: 916, a: 0.04 }, { f: 931, a: 0.07 }, { f: 1560, a: 0.04 },
  ...[0, 1, 2, 3, 4, 5].map((i) => ({ f: 1174 + i * 6, a: 0.015 }))];
const FOVK = 1.5;
export const camAt = (f) => { const c = cam(CAMS[shotAt(f).id], f, KICKS); c.fov = Math.min(78, c.fov * FOVK); return c; };
export const dofAt = (f) => { const C = camAt(f), S = shotAt(f); const d = dist(C.pos, C.look); return { focus: d, cinf: S.id === 'cancel' || (S.id === 'hook' && f < 40) ? 7 : S.set === 'sea' || S.id === 'intl' ? 3 : 5, near: 0.6 }; };

// ---------- world animation ----------
const fall = (t) => clamp(t) * clamp(t);
export const animate = (f, SETS) => {
  const S = shotAt(f), st = SETS[S.set]; if (st.anim) st.anim(f);
  const H = st.H;
  if (S.set === 'sea') {
    const k = pop(f, 22, 7); H.stamp.visible = S.id === 'hook' && f >= 22; H.stamp.scale.setScalar(S.id === 'hook' ? (f < 26 ? lerp(2.6, 1, eo((f - 22) / 4)) : 1) : 1);
    H.doc.visible = S.id === 'hook'; H.redSign.scale.setScalar(S.id === 'hook' ? Math.max(0.001, pop(f, 50, 10)) : 1);
    H.doc.rotation.z = Math.sin(f * 0.11) * 0.015;
    H.pSign.scale.setScalar(S.id === 'pillar' ? 1 + 0.12 * Math.max(0, 1 - Math.abs(f - 1562) / 8) : 1);
  }
  if (S.set === 'office') { H.pin.scale.setScalar(1 + 0.5 * Math.max(0, Math.sin((f - 340) * 0.35)) * (f > 340 ? 1 : 0)); }
  if (S.set === 'talks') {
    // the old agreement: lifts up, gets stamped, drops into the bin
    const d = H.doc; d.visible = S.id === 'welcome' || S.id === 'cancel';
    if (S.id === 'welcome') { d.position.set(0, 1.07, 1.2); d.rotation.set(-Math.PI / 2, 0, 0.1); H.docStamp.visible = false; }
    if (S.id === 'cancel') {
      const up = sm(ramp(f, 500, 520)), dr = ramp(f, 572, 584);
      d.position.set(lerp(0, 2.6, sm(dr)), lerp(1.07, 1.85, up) + Math.sin(dr * Math.PI) * 0.9 - fall(dr) * 1.5, lerp(1.2, 1.1, up) + sm(dr) * 2.3);
      d.rotation.set(lerp(-Math.PI / 2, -0.12, up) - dr * 2.2, dr * 1.4, 0.1 * (1 - up) + Math.sin(f * 0.2) * 0.02 * up + dr * 1.1);
      H.docStamp.visible = f >= 565; H.docStamp.scale.setScalar(f < 569 ? lerp(2.8, 1, eo((f - 565) / 4)) : 1);
    }
    H.red.visible = S.id === 'redline'; const rk = sm(ramp(f, 590, 634)); H.red.scale.z = Math.max(0.001, rk); H.red.position.z = -3.5 + 3.5 * rk;
    H.redSign.visible = S.id === 'redline' && f >= 634; H.redSign.scale.setScalar(Math.max(0.001, pop(f, 634, 9))); H.redSign.rotation.z = Math.sin(f * 0.3) * 0.03 * Math.max(0, 1 - (f - 634) / 30);
    const ev = S.id === 'evidence';
    H.ev.forEach((e, i) => { const t0 = 1172 + i * 6, t = (f - t0) / 7; e.visible = ev && f >= t0; e.position.y = 1.08 + i * 0.075 + (1 - fall(t)) * 2.2 * (t < 1 ? 1 : 0); e.scale.y = t >= 1 && t < 1.6 ? 0.7 + 0.3 * (t - 1) / 0.6 : 1; });
    H.evSign.visible = ev && f >= 1188; H.evSign.scale.setScalar(Math.max(0.001, pop(f, 1188, 9))); H.evSign.position.y = 2.25 + Math.sin(f * 0.12) * 0.04;
    H.roll.visible = ev && f >= 1178 && f < 1196; H.mapFlat.visible = ev && f >= 1194; H.mapFlat.scale.set(1, 1, Math.max(0.001, sm(ramp(f, 1194, 1210))));
    const sp = S.id === 'noresult' ? (f - 1243) : 0; H.mh.rotation.z = -sp * 0.42; H.hh.rotation.z = -sp * 0.035 - 1;
    H.banner.position.y = 5.5;
  }
  if (S.set === 'court') {
    const hit = (t0) => { const t = (f - t0) / 9; return t < 0 || t > 1 ? 0 : t < 0.45 ? -0.9 * (t / 0.45) : t < 0.6 ? -0.9 + 1.55 * ((t - 0.45) / 0.15) : 0.65 * (1 - (t - 0.6) / 0.4); };
    H.gavel.rotation.z = -0.35 + hit(898) + hit(908) + hit(1000);
    H.stamp.visible = f >= 929; H.stamp.scale.setScalar(f < 933 ? lerp(2.8, 1, eo((f - 929) / 4)) : 1);
    H.doc.rotation.y = -0.18 + Math.sin(f * 0.05) * 0.02; H.cal.rotation.z = Math.sin(f * 0.08) * 0.02; H.cal.scale.setScalar(1 + 0.06 * Math.max(0, 1 - Math.abs(f - 1010) / 10));
  }
};

// ---------- actors ----------
const talk = (f) => { const e = ENV[f] || 0; return e > 0.55 ? 1 : e > 0.2 ? 0.4 : 0; };
export const actorsAt = (f, T) => {
  const S = shotAt(f), [out, A] = mkActors(T, f), tk = talk(f), b = (s) => 0.012 * Math.sin(f * 0.11 + s);
  switch (S.id) {
    case 'hook': {
      const p = ramp(f, 50, 60);
      A('amer', { expr: 'stern', talk: 0, R: arm('hip', 'point', p), L: 'hip', headTilt: nod(f) * 0.4 }, [-1.3, 1.01 + b(1), 3.6], { ground: 1.01 });
      A('fisher', { expr: f > 26 ? 'shock' : 'neutral', L: arm('hang', 'up', ramp(f, 26, 34)), R: arm('hang', 'up', ramp(f, 26, 34)) }, [6.6, 0.75 + Math.sin(f * 0.08) * 0.08, -1], { blob: false });
      A('worker', { expr: 'think', R: 'chin', look: -0.5 }, [1.2, 1.01 + b(2), 8.2], { ground: 1.01, flip: true });
      A('cit1', { expr: f > 26 ? 'shock' : 'neutral', look: -0.4 }, [-1.4, 1.01 + b(3), 9.6], { ground: 1.01 });
      break; }
    case 'office': {
      const wk = sm(ramp(f, 276, 326)), ax = lerp(-1.25, 3.3, wk), az = lerp(0.0, -3.0, wk), walking = f > 276 && f < 326;
      const g1 = ramp(f, 96, 108), g2 = ramp(f, 138, 150), g3 = ramp(f, 196, 206), g4 = ramp(f, 326, 338);
      A('amer', { expr: f < 196 ? 'stern' : f < 276 ? 'angry' : 'stern', talk: tk, look: f < 276 ? 0.6 : 0.8, walk: walking ? ((f - 276) / 14) % 1 : undefined,
        R: f < 138 ? arm('hang', 'point', g1) : f < 196 ? arm('point', 'up', g2) : f < 276 ? arm('up', 'point', g3) : arm('hang', 'wave', g4),
        L: f < 138 ? 'hip' : f < 196 ? arm('hip', 'up', g2) : 'hip', headTilt: nod(f) * (tk ? 1 : 0.3) }, [ax, b(1), az]);
      A('pm', { pose: 'sit', expr: f < 150 ? 'neutral' : f < 206 ? 'think' : f < 290 ? 'nervous' : 'shock', look: f < 290 ? -0.7 : 0.9, L: f > 150 && f < 290 ? 'chin' : 'hang', R: f >= 230 && f < 290 ? arm('hang', 'up', ramp(f, 230, 240)) : 'hang', headTilt: f > 206 ? Math.sin(f * 0.4) * 1.5 : nod(f) * 0.3 }, [0.05, 0.12, -2.85], { blob: false });
      A('aide1', { expr: f > 206 ? 'nervous' : 'neutral', L: 'hold', propL: 'clipboard', look: -0.6, headTilt: nod(f, 2) }, [3.3, b(2), -3.3]);
      A('aide2', { expr: f > 150 ? 'shock' : 'neutral', look: 0.5, R: f > 150 ? 'mouth' : 'hang', headTilt: nod(f, 4) * 0.6 }, [-3.9, b(3), -3.0]);
      break; }
    case 'welcome': case 'cancel': case 'redline': case 'evidence': case 'noresult': {
      const id = S.id, sy = 0.0;
      // seated delegations
      const iqE = id === 'redline' ? 'stern' : id === 'noresult' ? 'bored' : id === 'evidence' ? 'smile' : 'neutral';
      const kwE = id === 'cancel' ? (f > 566 ? 'shock' : 'neutral') : id === 'redline' ? (f > 636 ? 'shock' : 'nervous') : id === 'noresult' ? 'bored' : id === 'evidence' ? (f > 1176 ? 'shock' : 'neutral') : 'smile';
      const sh = id === 'noresult' ? sm(ramp(f, 1250, 1262)) * (0.6 + 0.4 * Math.sin(f * 0.12)) : 0;
      A('iq1', { pose: 'sit', expr: iqE, look: 0.5, headTilt: nod(f, 1), L: arm('hang', 'up', sh * 0.6), R: id === 'evidence' ? 'thumb' : arm('hang', 'up', sh * 0.6) }, [-1.45, sy, -2.2], { blob: false });
      A('iq2', { pose: 'sit', expr: iqE, look: 0.6, headTilt: nod(f, 3), L: id === 'noresult' ? 'chin' : 'hang', propR: 'folder', R: 'hold' }, [-1.45, sy, 0], { blob: false });
      A('kw2', { pose: 'sit', expr: kwE, look: -0.5, headTilt: nod(f, 5), R: arm('hang', 'up', sh * 0.6), L: arm('hang', 'up', sh * 0.6) }, [1.45, sy, -2.2], { blob: false });
      A('kw3', { pose: 'sit', expr: kwE, look: -0.6, headTilt: nod(f, 7), R: id === 'noresult' ? 'chin' : 'hang' }, [1.45, sy, 0], { blob: false });
      if (id === 'welcome') {
        const w = ramp(f, 462, 472);
        A('amer', { expr: f > 462 ? 'grin' : 'smile', talk: tk, look: 0.6, R: f < 462 ? arm('hang', 'point', ramp(f, 420, 432)) : arm('point', 'wave', w), L: arm('hip', 'wave', w), headTilt: nod(f) }, [-0.95, b(1), 3.3]);
        A('kw1', { expr: f > 468 ? 'grin' : 'smile', look: -0.6, R: 'hang', L: arm('hang', 'wave', ramp(f, 470, 482)), headTilt: nod(f, 2) }, [0.95, b(2), 3.3]);
      } else if (id === 'cancel') {
        A('amer', { expr: f > 560 ? 'angry' : 'stern', talk: tk, look: 0.7, R: arm('hang', 'point', ramp(f, 504, 516)), L: 'hip', headTilt: nod(f), squash: f >= 566 && f < 572 ? 0.04 : 0 }, [-1.25, b(1), 0.95]);
        A('kw1', { expr: f > 566 ? 'shock' : 'think', look: -0.7, R: f > 566 ? arm('hang', 'up', ramp(f, 566, 572)) : 'chin', L: f > 566 ? arm('hang', 'up', ramp(f, 566, 572)) : 'hang' }, [1.25, b(2), 0.95]);
      } else if (id === 'redline') {
        A('amer', { expr: 'angry', talk: tk, look: 0.5, R: arm('hip', 'point', ramp(f, 596, 608)), L: f > 652 ? arm('hip', 'up', ramp(f, 652, 660)) : 'hip', headTilt: nod(f), squash: f >= 654 && f < 660 ? 0.05 : 0 }, [-1.05, b(1), 3.2]);
        A('kw1', { expr: f > 636 ? 'shock' : 'nervous', look: -0.6, R: f > 636 ? 'mouth' : 'hang', headTilt: Math.sin(f * 0.5) * (f > 654 ? 2 : 0) }, [1.05, b(2), 3.2]);
      } else if (id === 'evidence') {
        const g = ramp(f, 1166, 1176);
        A('amer', { expr: f < 1166 ? 'smile' : f < 1212 ? 'smugsmile' : 'stern', talk: tk, look: 0.5, R: f < 1166 ? arm('hang', 'wave', ramp(f, 1090, 1104) * (1 - ramp(f, 1140, 1152))) : arm('hang', 'point', g), L: f < 1166 ? 'hip' : 'hold', propL: f < 1172 ? 'folder' : null, headTilt: nod(f) }, [-1.1, b(1), 2.4]);
        A('kw1', { expr: f > 1176 ? 'shock' : 'neutral', look: -0.6, R: f > 1176 ? arm('cross', 'mouth', ramp(f, 1176, 1184)) : 'cross', L: 'cross', headTilt: nod(f, 2) * 0.5 }, [1.1, b(2), 2.4]);
      } else {
        const s2 = sm(ramp(f, 1340, 1352)) * (0.75 + 0.25 * Math.sin(f * 0.14));
        A('amer', { expr: f < 1338 ? 'frown' : 'stern', talk: tk, look: f < 1338 ? 0.4 : 0, R: arm('hang', 'up', f < 1338 ? sh * 0.7 : s2 * 0.6), L: arm('hang', 'up', f < 1338 ? sh * 0.7 : s2 * 0.6), headTilt: f < 1338 ? Math.sin(f * 0.18) * 4 : nod(f) }, [-0.95, b(1), 3.0]);
        A('kw1', { expr: f < 1338 ? 'bored' : 'frown', look: f < 1338 ? -0.4 : 0, R: arm('hang', 'up', (f < 1338 ? sh : s2) * 0.7), L: arm('hang', 'up', (f < 1338 ? sh : s2) * 0.7), headTilt: Math.sin(f * 0.18 + 2) * 4 }, [0.95, b(2), 3.0]);
      }
      break; }
    case 'court': {
      const jy = 1.3, jE = f < 898 ? 'stern' : 'angry';
      A('judge1', { pose: 'sit', expr: jE, talk: f > 842 && f < 900 ? ((f >> 2) % 2 ? 0.4 : 1) : 0, R: f > 890 && f < 925 ? 'holdUp' : 'hang', headTilt: nod(f, 1) * 0.6 }, [0, jy, -3.75], { blob: false });
      A('judge2', { pose: 'sit', expr: 'stern', look: 0.5, L: f > 780 ? 'chin' : 'hang', headTilt: nod(f, 3) * 0.6 }, [-2.6, jy, -3.75], { blob: false });
      A('judge3', { pose: 'sit', expr: f > 930 ? 'stern' : 'think', look: -0.5, R: 'hold', propR: 'paper', headTilt: nod(f, 5) * 0.6 }, [2.6, jy, -3.75], { blob: false });
      A('clerk', { expr: f > 930 ? 'shock' : 'neutral', look: 0.7, R: arm('hang', 'point', ramp(f, 760, 772)), L: 'hold', propL: 'folder', headTilt: nod(f, 2) }, [1.75, b(1), -0.7]);
      A('amer', { expr: f > 930 ? 'smile' : 'stern', look: 0.4, L: 'hip', R: f > 930 ? arm('hang', 'thumb', ramp(f, 934, 944)) : 'hang', headTilt: nod(f, 4) * 0.5 }, [-2.9, b(2), 1.2]);
      A('cit1', { expr: f > 930 ? 'grin' : 'neutral', look: 0.3, R: f > 930 ? arm('hang', 'up', ramp(f, 932, 940)) : 'hang' }, [-4.9, b(3), 2.9]);
      A('cit2', { expr: f > 930 ? 'shock' : 'think', look: 0.3, L: 'chin' }, [-3.9, b(4), 3.4]);
      A('cit3', { expr: f > 930 ? 'grin' : 'neutral', look: -0.3, L: f > 930 ? arm('hang', 'up', ramp(f, 934, 942)) : 'hang' }, [4.9, b(5), 2.9]);
      A('aide1', { expr: 'neutral', look: -0.3, L: 'hold', propL: 'clipboard' }, [5.9, b(6), 3.4]);
      break; }
    case 'intl': {
      const d = (f - 1398) * 0.045, ph = ((f - 1398) / 15) % 1;
      A('amer', { expr: 'stern', talk: tk, walk: ph, R: 'hold', propR: 'briefcase', L: arm('hang', 'point', ramp(f, 1418, 1430)), headTilt: nod(f) * 0.5 }, [-1.6, 0, 13.2 - d]);
      A('iq1', { expr: 'smile', walk: (ph + 0.5) % 1, L: 'hold', propL: 'folder' }, [-3.6, 0, 12.6 - d]);
      A('iq2', { expr: 'neutral', walk: (ph + 0.3) % 1, R: 'hold', propR: 'scroll' }, [-3.2, 0, 11.6 - d]);
      A('cit1', { expr: 'grin', R: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.3)), look: -0.5 }, [3.6, b(1), 10.5]);
      A('cit3', { expr: 'smile', L: 'up', look: -0.5 }, [4.4, b(2), 12.2], { flip: true });
      A('cit2', { expr: 'neutral', look: 0.5, R: 'chin' }, [-4.6, b(3), 8.0]);
      A('judge2', { expr: 'neutral', look: 0 }, [0.9, 1.95, -9.2], { ground: 1.95 }); A('judge3', { expr: 'neutral' }, [-0.9, 1.95, -9.2], { ground: 1.95 });
      break; }
    case 'pillar': {
      A('fisher', { expr: 'grin', R: arm('hang', 'point', ramp(f, 1520, 1532)), look: -0.6 }, [6.6, 0.75 + Math.sin(f * 0.08) * 0.08, -1], { blob: false });
      A('amer', { expr: 'stern', talk: tk, R: 'point', L: 'hip', look: -0.6 }, [-1.2, 1.01, 3.4], { ground: 1.01, flip: true });
      A('worker', { expr: 'neutral', look: -0.5 }, [1.2, 1.01, 5.4], { ground: 1.01 });
      break; }
  }
  return out;
};
