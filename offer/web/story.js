// عرض للزيدي — كرتون 2.5D مختصر
import { sm, eo, back, arm, mkActors, pop, nod, put, mkStory, talkOf, lerp, ramp, clamp } from './sk.js';
import { ENV } from './env.js';
export const FPS = 30, TOTAL = 1699;
export const USE = ['office', 'oil', 'talks', 'press', 'intl'];
const LBL = (bg, fg = '#ffffff') => ({ bg, fg, frameCol: '#1d1a18', frame: 0.1 });
const NAVY = { bg: '#16324f', fg: '#f6e7b0', frameCol: '#c9a23a', frame: 0.14 };
const BUB = { bg: '#ffffff', fg: '#1d1a18', frameCol: '#1d1a18', frame: 0.12, tail: true };
export const CFG = {
  office: { signs: { free: [['ببلاش!'], 2.0, 0.75, LBL('#2f9a4a')], inj: [['الإنجاز إلك!'], 1.9, 0.56, { bg: '#f0c040', fg: '#1d1a18', frameCol: '#1d1a18', frame: 0.12 }],
    p1: [['مقترح 1'], 0.5, 0.2, LBL('#e0641a')], p2: [['مقترح 2'], 0.5, 0.2, LBL('#3f6fb0')], p3: [['مقترح 3'], 0.5, 0.2, LBL('#2f9a4a')], try: [['جرّب!'], 1.2, 0.5, { ...LBL('#e0641a'), tail: true }], qq: [['شنو المقابل؟'], 2.1, 0.66, BUB] } },
  oil: { signs: { mq: [['المقترح'], 1.3, 0.44, { ...NAVY, tail: true }], crude: [['نفط خام'], 2.2, 0.7, LBL('#2a2a30', '#f0c040')], low: [['سعر منخفض'], 2.6, 0.8, LBL('#c81e2a')], hi: [['بعدة أضعاف!'], 3.2, 0.95, LBL('#2f9a4a')], prod: [['مشتقات'], 1.8, 0.56, LBL('#3f6fb0')] } },
  talks: { other: 'iq', banner: 'جلسة نقاشية مغلقة', city: 'البصرة', signs: { ex1: [['خبراؤنا'], 1.7, 0.56, { ...LBL('#e0641a'), tail: true }], ex2: [['خبراء الحكومة'], 2.3, 0.56, { ...LBL('#3f6fb0'), tail: true }],
    cl: [['غرفة مغلقة'], 2.8, 0.85, NAVY], nl: [['ممنوع التسريب'], 2.8, 0.8, LBL('#c81e2a')], rs: [['برئاستك أنت'], 2.6, 0.75, { bg: '#f0c040', fg: '#1d1a18', frameCol: '#1d1a18', frame: 0.12, tail: true }] } },
  press: { signs: { ts: [['التصريح إلك'], 2.6, 0.75, { bg: '#f0c040', fg: '#1d1a18', frameCol: '#1d1a18', frame: 0.12 }], inj: [['والإنجاز إلك'], 2.6, 0.75, LBL('#2f9a4a')], nk: [['نكران ذات'], 2.2, 0.66, NAVY], no: [['بدون مقابل'], 3.0, 0.9, LBL('#2f9a4a')] } },
  intl: { title: 'رئاسة الوزراء', signs: { ard: [['العرض'], 1.5, 0.56, { ...LBL('#e0641a'), tail: true }], rsh: [['اللي رشحوك'], 2.6, 0.75, { ...LBL('#3a2a3a'), tail: true }],
    b1: [['عائق'], 2.3, 0.8, { bg: '#f0c040', fg: '#1d1a18', frameCol: '#1d1a18', frame: 0.14, pole: 1.3 }], b2: [['عرقلة'], 2.3, 0.8, { ...LBL('#c81e2a'), frame: 0.14, pole: 1.3 }], b3: [['عائق'], 2.3, 0.8, { bg: '#f0c040', fg: '#1d1a18', frameCol: '#1d1a18', frame: 0.14, pole: 1.3 }] } },
};
export const SHOTS = [
  { id: 'hook', a: 0, b: 145, set: 'office', light: 'indoor' }, { id: 'oil', a: 146, b: 490, set: 'oil', light: 'day' },
  { id: 'pick', a: 491, b: 700, set: 'office', light: 'indoor' }, { id: 'room', a: 701, b: 967, set: 'talks', light: 'indoor' },
  { id: 'q', a: 968, b: 1026, set: 'office', light: 'indoor' }, { id: 'lead', a: 1027, b: 1149, set: 'talks', light: 'indoor' },
  { id: 'press', a: 1150, b: 1254, set: 'press', light: 'indoor' }, { id: 'free', a: 1255, b: 1371, set: 'press', light: 'indoor' },
  { id: 'offer', a: 1372, b: 1442, set: 'intl', light: 'day' }, { id: 'bosses', a: 1443, b: 1535, set: 'intl', light: 'day' }, { id: 'block', a: 1536, b: 1698, set: 'intl', light: 'day' },
];
const CAMS = {
  hook: [{ f: 0, pos: [0.3, 3.2, 6.8], look: [-0.8, 1.9, -1.2], fov: 44 }, { f: 16, pos: [-1.0, 2.7, 4.6], look: [-2.3, 2.0, -0.6], fov: 34, ease: 'easeOut' }, { f: 68, pos: [-1.3, 2.6, 4.3], look: [-2.3, 2.1, -0.6], fov: 33, roll: 1.5 },
    { f: 84, pos: [0.1, 2.8, 4.8], look: [-0.5, 2.1, -1.8], fov: 38, ease: 'easeOut' }, { f: 122, pos: [0.3, 2.5, 2.6], look: [0.05, 2.1, -2.7], fov: 33, ease: 'easeOut' }, { f: 145, pos: [0.1, 2.5, 2.4], look: [0.05, 2.15, -2.7], fov: 32, roll: -1.5 }],
  oil: [{ f: 146, pos: [-8.2, 3.2, 11], look: [-9.4, 2.2, 3], fov: 42 }, { f: 162, pos: [-8.5, 2.6, 8.2], look: [-9.5, 2.2, 3], fov: 33, ease: 'easeOut' }, { f: 236, pos: [-8.2, 2.6, 7.9], look: [-9.4, 2.2, 3], fov: 32, roll: 1.5 },
    { f: 254, pos: [-6.6, 2.8, 7.6], look: [-6.4, 2.0, 0.6], fov: 36, ease: 'easeOut' }, { f: 422, pos: [-5.2, 2.8, 7.2], look: [-6.0, 2.2, 0.6], fov: 34 },
    { f: 448, pos: [6.2, 3.2, 10.5], look: [7.0, 2.6, 1.5], fov: 40, ease: 'easeOut', path: [[0.5, 4.2, 12]] }, { f: 490, pos: [6.8, 3.0, 9.8], look: [7.2, 2.8, 1.5], fov: 38, roll: -1.5 }],
  pick: [{ f: 491, pos: [0.3, 3.1, 6.6], look: [-0.4, 1.9, -1.4], fov: 42 }, { f: 506, pos: [0.1, 2.5, 4.6], look: [-0.6, 2.0, -1.2], fov: 34, ease: 'easeOut' }, { f: 578, pos: [0.6, 2.5, 4.3], look: [-0.5, 2.0, -1.4], fov: 33, roll: 1.5 },
    { f: 592, pos: [0.2, 3.1, 1.4], look: [0, 1.65, -1.9], fov: 36, ease: 'easeOut' }, { f: 660, pos: [-0.2, 3.1, 1.2], look: [0, 1.7, -1.9], fov: 35 },
    { f: 676, pos: [0.3, 2.4, 2.2], look: [0.05, 2.0, -2.85], fov: 31, ease: 'easeOut' }, { f: 700, pos: [0.2, 2.4, 2.0], look: [0.05, 2.05, -2.85], fov: 30, roll: -1.5 }],
  room: [{ f: 701, pos: [0, 4.8, 11], look: [0, 1.6, 0], fov: 44 }, { f: 718, pos: [0.2, 3.4, 8.2], look: [0, 1.9, 1.2], fov: 38, ease: 'easeOut' }, { f: 774, pos: [-0.3, 3.3, 7.8], look: [0, 1.9, 1.2], fov: 37, roll: 1 },
    { f: 790, pos: [-0.3, 3.2, 6.8], look: [0, 2.3, 0.4], fov: 38, ease: 'easeOut' }, { f: 828, pos: [0.3, 3.2, 6.6], look: [0, 2.3, 0.4], fov: 37 },
    { f: 838, pos: [0, 3.0, 9.4], look: [0, 2.9, 4.4], fov: 38, ease: 'easeOut' }, { f: 882, pos: [0.2, 3.0, 9.0], look: [0, 2.9, 4.4], fov: 36, roll: -1.5 },
    { f: 898, pos: [-2.4, 2.8, 9.2], look: [-4.5, 2.4, 3.8], fov: 36, ease: 'easeOut' }, { f: 967, pos: [-2.7, 2.8, 8.8], look: [-4.5, 2.4, 3.8], fov: 34, roll: 1.5 }],
  q: [{ f: 968, pos: [0.4, 2.7, 4.0], look: [0.2, 2.5, -2.85], fov: 36 }, { f: 1026, pos: [0.1, 2.6, 3.4], look: [0.2, 2.55, -2.85], fov: 34, roll: 1.5 }],
  lead: [{ f: 1027, pos: [0, 3.6, 8.8], look: [0, 2.0, -2], fov: 40 }, { f: 1046, pos: [0.2, 3.1, 4.4], look: [0, 2.3, -4.3], fov: 36, ease: 'easeOut' }, { f: 1149, pos: [-0.2, 3.0, 3.2], look: [0, 2.5, -4.3], fov: 33, roll: -1.5 }],
  press: [{ f: 1150, pos: [0, 2.8, 9.8], look: [0, 2.5, -2], fov: 42 }, { f: 1166, pos: [0.3, 2.7, 3.6], look: [-0.1, 2.7, -2.6], fov: 36, ease: 'easeOut' }, { f: 1218, pos: [-0.3, 2.7, 3.2], look: [-0.1, 2.75, -2.6], fov: 35, roll: 1.5 },
    { f: 1228, pos: [0.3, 2.8, 2.6], look: [0.1, 2.9, -2.4], fov: 34, ease: 'easeOut' }, { f: 1254, pos: [0.4, 2.8, 2.4], look: [0.1, 2.95, -2.4], fov: 33 }],
  free: [{ f: 1255, pos: [1.2, 2.8, 6.4], look: [3.6, 2.4, -1.6], fov: 40 }, { f: 1270, pos: [2.2, 2.7, 4.6], look: [3.8, 2.4, -1.6], fov: 35, ease: 'easeOut' }, { f: 1318, pos: [2.6, 2.7, 4.3], look: [3.8, 2.4, -1.6], fov: 34, roll: -1.5 },
    { f: 1330, pos: [2.4, 2.9, 5.4], look: [3.8, 2.9, -1.6], fov: 38, ease: 'easeOut' }, { f: 1371, pos: [2.2, 2.9, 5.2], look: [3.8, 2.9, -1.6], fov: 37, roll: 1.5 }],
  offer: [{ f: 1372, pos: [0.4, 2.6, 21], look: [0, 2.2, 13], fov: 40 }, { f: 1388, pos: [0.2, 2.6, 19.6], look: [0, 2.5, 13], fov: 35, ease: 'easeOut' }, { f: 1442, pos: [-0.4, 2.6, 19.2], look: [0, 2.55, 13], fov: 34, roll: 1.5 }],
  bosses: [{ f: 1443, pos: [-1.0, 2.6, 19], look: [-4.4, 2.6, 11.5], fov: 38 }, { f: 1458, pos: [-2.2, 2.6, 17.4], look: [-4.6, 2.7, 11.5], fov: 34, ease: 'easeOut' }, { f: 1535, pos: [-2.6, 2.6, 17.0], look: [-4.6, 2.75, 11.5], fov: 33, roll: -1.5 }],
  block: [{ f: 1536, pos: [0.6, 2.8, 22], look: [0, 2.4, 13], fov: 40 }, { f: 1552, pos: [0.5, 3.0, 20.6], look: [0, 2.4, 13], fov: 37, ease: 'easeOut' }, { f: 1616, pos: [0.3, 3.6, 20.2], look: [0, 2.6, 12], fov: 38 }, { f: 1699, pos: [-0.2, 5.4, 22], look: [0, 3.0, 10], fov: 44, roll: 1.5 }],
};
const KICKS = [{ f: 39, a: 0.04 }, { f: 121, a: 0.05 }, { f: 373, a: 0.04 }, { f: 453, a: 0.06 }, { f: 836, a: 0.08 }, { f: 1099, a: 0.04 }, { f: 1223, a: 0.05 }, { f: 1325, a: 0.05 }, { f: 1561, a: 0.06 }, { f: 1591, a: 0.06 }, { f: 1641, a: 0.07 }];
const ST = mkStory({ SHOTS, CAMS, KICKS });
export const { shotAt, camAt, dofAt, lightFor } = ST;

export const animate = (f, SETS) => {
  const S = shotAt(f), st = SETS[S.set], H = st.H, s = H.s; if (st.anim) st.anim(f);
  switch (S.id) {
    case 'hook': { put(s.free, f, 38, [-2.4, 3.6, -0.5], { wob: 1, bob: 1, b: 84 }); const k = ramp(f, 84, 118); H.trophy.visible = f >= 70;
      H.trophy.position.set(lerp(-2.2, 1.2, sm(k)), lerp(1.9, 1.1, k) + Math.sin(k * Math.PI) * 1.6, lerp(-0.4, -1.9, k)); H.trophy.rotation.y = f * 0.12; H.trophy.scale.setScalar(1.3 * Math.max(0.001, pop(f, 70, 8)));
      put(s.inj, f, 122, [0.05, 3.45, -2.7], { wob: 1 }); break; }
    case 'oil': { put(s.mq, f, 170, [-9.5, 3.6, 3.0], { bob: 1, b: 250 }); put(s.crude, f, 262, [-6.3, 3.4, 0.6], { wob: 1 }); put(s.low, f, 372, [-6.3, 4.3, 0.6], { wob: 1 });
      H.barrels.forEach((b, i) => { b.rotation.z = f > 372 ? Math.sin(f * 0.2 + i) * 0.015 : 0; });
      H.coins.forEach((c, i) => { const k = eo(ramp(f, 446 + i * 5, 470 + i * 5)); c.visible = k > 0; c.scale.y = Math.max(0.001, k); }); H.arrowUp.visible = f >= 462; H.arrowUp.scale.y = Math.max(0.001, back(ramp(f, 462, 476)));
      put(s.prod, f, 444, [6.8, 3.1, 0.5], { bob: 1 }); put(s.hi, f, 452, [7.2, 4.6, 2.0], { wob: 1, pulse: 1 }); break; }
    case 'pick': { put(s.try, f, 520, [-1.0, 3.5, 0.0], { bob: 1, b: 578 });
      H.props.forEach((e, i) => { const t0 = 596 + i * 14, k = sm(ramp(f, t0, t0 + 10)) * (1 - sm(ramp(f, 662, 672))); e.visible = true; e.position.y = 1.1 + k * 0.2; e.rotation.x = k * 0.85; const pk = i === 1 && f > 676 ? 1 + 0.12 * Math.sin(f * 0.4) : 1; e.scale.setScalar(pk); });
      [s.p1, s.p2, s.p3].forEach((l, i) => put(l, f, 602 + i * 14, [-0.56 + i * 0.56, 1.62 - 0.3 * sm(ramp(f, 662, 672)), -1.5], { bob: 1, b: i === 1 ? 1e9 : 666 })); break; }
    case 'room': { put(s.ex1, f, 778, [-1.45, 2.9, -0.8], { bob: 1, b: 834 }); put(s.ex2, f, 810, [1.45, 2.9, -0.8], { bob: 1, b: 834 });
      const d = ramp(f, 832, 838); H.lock.visible = f >= 832; H.lock.position.set(0, lerp(6.5, 2.9, d * d) + (f > 838 && f < 850 ? Math.sin((f - 838) * 0.9) * 0.1 * (1 - (f - 838) / 12) : 0), 4.4);
      put(s.cl, f, 846, [0, 4.15, 4.4], { wob: 1 }); put(s.nl, f, 902, [-4.5, 3.9, 3.8], { wob: 1, pulse: 1 }); break; }
    case 'q': put(s.qq, f, 992, [0.35, 3.5, -2.6], { wob: 1, bob: 1 }); break;
    case 'lead': put(s.rs, f, 1096, [0, 3.75, -4.2], { wob: 1, bob: 1 }); break;
    case 'press': { put(s.ts, f, 1186, [-0.1, 3.95, -2.4], { wob: 1, b: 1224, s: 0.8 }); H.trophy.visible = f >= 1222; H.trophy.scale.setScalar(1.25 * Math.max(0.001, pop(f, 1222, 8))); H.trophy.rotation.y = f * 0.1; put(s.inj, f, 1226, [0.0, 4.0, -2.4], { wob: 1, s: 0.8 }); break; }
    case 'free': H.flashes.forEach((fl) => { fl.visible = false; }); put(s.nk, f, 1290, [3.8, 3.75, -1.6], { bob: 1, b: 1322 }); put(s.no, f, 1324, [3.8, 3.9, -1.6], { wob: 1, pulse: 1 }); break;
    case 'offer': put(s.ard, f, 1390, [-0.95, 3.5, 13], { bob: 1 }); break;
    case 'bosses': put(s.rsh, f, 1466, [-4.6, 3.75, 11.5], { wob: 1, bob: 1 }); break;
    case 'block': put(s.b1, f, 1560, [0, 1.9, 14.2], { wob: 1, d: 6 }); put(s.b2, f, 1590, [0, 1.9, 12.6], { wob: 1, d: 6 }); put(s.b3, f, 1640, [0, 1.9, 11.0], { wob: 1, d: 6 }); break;
  }
};

const talk = talkOf(ENV);
export const actorsAt = (f, T) => {
  const S = shotAt(f), [out, A] = mkActors(T, f), tk = talk(f), b = (k) => 0.012 * Math.sin(f * 0.11 + k), wv = (k = 0) => 0.5 + 0.5 * Math.sin(f * 0.25 + k);
  switch (S.id) {
    case 'hook': {
      ['prof', 'eng', 'doctor'].forEach((w, i) => A(w, { expr: f > 100 ? 'smile' : 'neutral', look: 0.5, walk: f < 70 ? ((f / 14 + i * 0.33) % 1) : undefined, R: 'hold', propR: ['book', 'wrench', 'flask'][i], L: i === 1 ? 'hold' : 'hang', propL: i === 1 ? 'folder' : null, headTilt: nod(f, i), squash: f < 70 ? 0.015 * Math.sin(f * 0.45 + i) : 0 }, [-3.2 + i * 0.85, b(i), -0.2 - i * 0.45]));
      A('pm', { pose: 'sit', expr: f < 84 ? 'neutral' : f < 118 ? 'shock' : 'beam', look: f < 118 ? -0.7 : 0, R: f > 118 ? arm('hang', 'up', ramp(f, 118, 126)) : 'hang', L: f > 118 ? arm('hang', 'up', ramp(f, 120, 128)) : 'hang', headTilt: nod(f) * 0.5 }, [0.05, 0.12, -2.85], { blob: false });
      A('aide1', { expr: 'smile', look: -0.6, L: 'hold', propL: 'clipboard' }, [3.2, b(5), -3.2]); break; }
    case 'oil': {
      const wk = f > 240 && f < 268;
      A('amer', { expr: f < 372 ? 'smile' : f < 448 ? 'stern' : 'grin', talk: tk, look: 0.6, L: 'hold', propL: 'folder', R: f < 240 ? arm('hang', 'wave', ramp(f, 176, 188) * (1 - ramp(f, 226, 238))) : f < 440 ? arm('hang', 'point', ramp(f, 268, 280)) : arm('hang', 'thumb', ramp(f, 456, 466)), walk: wk ? ((f - 240) / 14) % 1 : undefined, headTilt: nod(f) },
        f < 440 ? [lerp(-9.5, -8.9, sm(ramp(f, 240, 268))), b(1), lerp(3.0, 2.6, sm(ramp(f, 240, 268)))] : [5.0, b(1), 3.4], f < 440 ? {} : { flip: false });
      A('oilman', { expr: f > 372 ? 'bored' : 'neutral', look: -0.5, R: 'hold', propR: 'wrench' }, [-4.4, b(2), 1.8]);
      if (f >= 440) { A('eng', { expr: 'grin', look: -0.4, R: arm('hang', 'thumb', ramp(f, 460, 470)), L: 'hold', propL: 'clipboard' }, [9.0, b(3), 1.6]); A('worker', { expr: 'beam', look: -0.5, L: 'up', R: 'up' }, [10.6, b(4), 2.6]); }
      break; }
    case 'pick': {
      A('amer', { expr: f < 580 ? 'smile' : 'smugsmile', talk: tk, look: 0.6, R: f < 580 ? arm('hang', 'point', ramp(f, 500, 512)) : arm('point', 'wave', ramp(f, 584, 596) * (1 - ramp(f, 640, 652))), L: 'hip', headTilt: nod(f) }, [-1.3, b(1), 0.0]);
      A('pm', { pose: 'sit', expr: f < 592 ? 'neutral' : f < 668 ? 'think' : 'smile', look: f < 592 ? -0.7 : 0, L: f > 592 && f < 668 ? 'chin' : 'hang', R: f > 668 ? arm('hang', 'point', ramp(f, 668, 678)) : 'hang', headTilt: nod(f) * 0.5 }, [0.05, 0.12, -2.85], { blob: false });
      A('aide1', { expr: 'neutral', look: -0.6, L: 'hold', propL: 'clipboard' }, [3.2, b(5), -3.2]); break; }
    case 'room': case 'lead': {
      const ld = S.id === 'lead', lk = ld ? 0 : 0.5, sh = f > 836 && f < 882;
      A('prof', { pose: 'sit', expr: sh ? 'shock' : 'smile', look: ld ? 0.2 : 0.5, R: 'hold', propR: 'book', headTilt: nod(f, 1) }, [-1.45, 0, -2.2], { blob: false });
      A('eng', { pose: 'sit', expr: 'neutral', look: ld ? 0.2 : 0.6, L: 'hold', propL: 'folder', headTilt: nod(f, 3) }, [-1.45, 0, 0], { blob: false });
      A('doctor', { pose: 'sit', expr: 'smile', look: ld ? 0.3 : 0.6, headTilt: nod(f, 5) }, [-1.45, 0, 2.2], { blob: false });
      A('gov1', { pose: 'sit', expr: sh ? 'shock' : 'neutral', look: ld ? -0.2 : -0.5, R: 'chin', headTilt: nod(f, 2) }, [1.45, 0, -2.2], { blob: false });
      A('gov2', { pose: 'sit', expr: 'think', look: ld ? -0.2 : -0.6, L: 'hold', propL: 'clipboard', headTilt: nod(f, 4) }, [1.45, 0, 0], { blob: false });
      A('aide1', { pose: 'sit', expr: 'neutral', look: ld ? -0.3 : -0.6, headTilt: nod(f, 6) }, [1.45, 0, 2.2], { blob: false });
      if (ld) { A('pm', { expr: f > 1096 ? 'beam' : 'smile', look: 0, R: f > 1096 ? arm('hang', 'wave', ramp(f, 1096, 1106)) : 'hang', L: 'hip', headTilt: nod(f) }, [0, b(1), -4.4]); A('amer', { expr: 'smile', talk: tk, look: 0.6, R: arm('hang', 'point', ramp(f, 1050, 1062)), L: 'hip', headTilt: nod(f) }, [-2.7, b(2), -3.6]); }
      else { A('press1', { expr: f > 902 ? 'shock' : 'neutral', look: 0.6, R: 'hold', propR: 'phone', headTilt: nod(f, 7) }, [-5.2, b(3), 3.4]); A('press2', { expr: f > 902 ? 'nervous' : 'smile', look: 0.6, L: 'hold', propL: 'clipboard' }, [-6.0, b(4), 4.3]);
        A('aide2', { expr: 'stern', look: -0.6, L: arm('hang', 'up', ramp(f, 896, 906)), R: 'hip' }, [-3.6, b(5), 3.2], { flip: true }); A('amer', { expr: 'smile', talk: tk, look: 0.5, R: arm('hang', 'wave', ramp(f, 730, 742) * (1 - ramp(f, 770, 780))), L: 'hip', headTilt: nod(f) }, [-0.2, b(6), -4.4]); }
      break; }
    case 'q': A('pm', { pose: 'sit', expr: 'think', look: 0.3, L: 'chin', headTilt: Math.sin(f * 0.12) * 3 }, [0.05, 0.12, -2.85], { blob: false }); A('aide1', { expr: 'neutral', look: -0.6, L: 'hold', propL: 'clipboard' }, [3.2, b(5), -3.2]); break;
    case 'press': case 'free': {
      A('pm', { expr: f > 1222 ? 'beam' : 'grin', look: 0, talk: f < 1222 ? ((f >> 2) % 2 ? 1 : 0.4) : 0, R: f > 1222 ? arm('hang', 'up', ramp(f, 1222, 1230)) : arm('hang', 'wave', ramp(f, 1170, 1180) * 0.6), L: 'hip', headTilt: nod(f) }, [-0.25, 0.42 + b(1), -2.9], { ground: 0.42 });
      A('amer', { expr: f > 1324 ? 'grin' : 'smile', talk: tk, look: S.id === 'free' ? -0.2 : -0.6, R: S.id === 'free' ? (f < 1324 ? 'hip' : arm('hip', 'up', ramp(f, 1324, 1332))) : 'hang', L: f > 1300 ? arm('hang', 'up', ramp(f, 1300, 1310)) : 'hang', headTilt: nod(f) }, [3.6, 0.42 + b(2), -1.8], { ground: 0.42 });
      A('prof', { expr: 'smile', look: -0.5, R: 'hold', propR: 'book' }, [4.6, 0.42 + b(3), -2.6], { ground: 0.42 }); A('doctor', { expr: 'grin', look: -0.5 }, [5.4, 0.42 + b(4), -1.6], { ground: 0.42 });
      if (S.id === 'free') A('aide1', { expr: f > 1324 ? 'shock' : 'smile', look: 0.6, R: 'hold', propR: 'cash', L: 'hang' }, [2.3, 0.42 + b(6), -1.3], { ground: 0.42 });
      A('press1', { expr: 'neutral', look: 0.2, R: 'holdUp', propR: 'phone' }, [-1.5, b(7), 4.0]); A('press2', { expr: 'smile', look: 0.1, L: 'hold', propL: 'clipboard' }, [1.2, b(8), 4.5]); A('press3', { expr: 'neutral', look: -0.2, R: 'holdUp', propR: 'phone' }, [3.0, b(9), 4.2]);
      break; }
    case 'offer': A('amer', { expr: 'smile', talk: tk, look: 0.6, L: 'hold', propL: 'folder', R: arm('hang', 'point', ramp(f, 1380, 1392)), headTilt: nod(f) }, [-0.95, b(1), 13]); A('pm', { expr: 'think', look: -0.6, R: 'chin', headTilt: nod(f, 2) * 0.6 }, [0.95, b(2), 13]); break;
    case 'bosses': ['boss', 'boss2', 'boss3'].forEach((w, i) => A(w, { expr: ['smirk', 'smugsmile', 'sly'][i], look: 0.5, L: 'cross', R: 'cross', propR: i === 0 ? 'cigar' : null, headTilt: nod(f, i) }, [-5.6 + i * 1.0, b(i), 11.2 + (i % 2) * 0.7]));
      A('pm', { expr: 'nervous', look: -0.7 }, [-1.4, b(5), 13.2], { flip: true }); break;
    case 'block': { const z = lerp(17.5, 15.4, sm(ramp(f, 1536, 1562))), hit = f > 1560;
      A('pm', { expr: f < 1560 ? 'smile' : f < 1640 ? 'shock' : 'nervous', look: 0, walk: f < 1560 ? ((f - 1536) / 14) % 1 : undefined, R: hit ? arm('hang', 'up', ramp(f, 1560, 1568)) : 'hang', L: f > 1640 ? 'mouth' : 'hang', headTilt: hit ? Math.sin(f * 0.3) * 3 : 0, squash: f >= 1560 && f < 1566 ? 0.05 : 0 }, [0.9, b(1), z]);
      A('amer', { expr: 'stern', talk: tk, look: 0.5, R: arm('hang', 'point', ramp(f, 1566, 1578)), L: 'hip', headTilt: nod(f) }, [-1.5, b(2), 17.2]);
      [[1560, -1.75, 14.2], [1590, 1.75, 12.6], [1640, -1.75, 11.0]].forEach(([t0, x, zz], i) => { if (f < t0) return; A(['boss', 'boss2', 'boss3'][i], { expr: ['smirk', 'smugsmile', 'sly'][i], look: x < 0 ? 0.6 : -0.6, L: 'cross', R: 'cross', headTilt: nod(f, i) }, [x, b(i + 3), zz], { s: 1.3 * Math.max(0.2, pop(f, t0, 8)) }); });
      break; }
  }
  return out;
};
