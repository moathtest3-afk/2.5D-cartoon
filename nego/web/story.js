// المفاوض العراقي — كرتون 2.5D مختصر
import { sm, eo, arm, mkActors, pop, nod, put, mkStory, talkOf, lerp, ramp, clamp } from './sk.js';
import { ENV } from './env.js';
export const FPS = 30, TOTAL = 1855;
export const USE = ['office', 'talks', 'shatt', 'sea', 'intl'];
const BUB = { bg: '#ffffff', fg: '#1d1a18', frameCol: '#1d1a18', frame: 0.12, tail: true };
const LBL = (bg, fg = '#ffffff') => ({ bg, fg, frameCol: '#1d1a18', frame: 0.1 });
export const CFG = {
  office: { plate: '', signs: { dg: [['مدير عام'], 1.0, 0.24, { bg: '#1d1a18', fg: '#f0d98a', frame: 0.05, frameCol: '#c9a23a', depth: 0.05 }], neg: [['مفاوض!'], 1.7, 0.62, LBL('#e0641a')],
    pol: [['التوظيف السياسي'], 2.6, 0.64, { bg: '#1d1a18', fg: '#f0d98a', frameCol: '#c9a23a', frame: 0.14 }], slb: [['هو السلبي!'], 2.0, 0.62, LBL('#c81e2a')],
    rej1: [['مرفوض'], 1.5, 0.52, LBL('#c81e2a')], rej2: [['مرفوض'], 1.5, 0.52, LBL('#c81e2a')], acc: [['مقبول'], 1.6, 0.56, LBL('#2f9a4a')], nq: [['غير مؤهل'], 1.8, 0.52, LBL('#f0c040', '#1d1a18')] } },
  talks: { other: 'ir', banner: 'مفاوضات عراقية – إيرانية', city: 'طهران', signs: { tag: [['مفاوض عراقي'], 2.0, 0.56, LBL('#16324f', '#f6e7b0')],
    b0: [['راس البيشة..', 'مالتنا لو مالتكم؟!'], 3.3, 1.5, BUB], b1: [['راس البيشة..', 'عدنا لو عدكم؟'], 3.3, 1.5, BUB], b2: [['مالتنا لو مالتكم؟!'], 3.4, 0.9, BUB],
    rep: [['ممثل العراق'], 1.0, 0.3, { bg: '#1d1a18', fg: '#f0d98a', frame: 0.05, frameCol: '#c9a23a', depth: 0.05 }], rep2: [['يمثل العراق!'], 2.2, 0.66, { ...LBL('#c81e2a'), tail: true }],
    q1: [['؟'], 0.5, 0.58, LBL('#f0c040', '#1d1a18')], q2: [['؟'], 0.5, 0.58, LBL('#f0c040', '#1d1a18')], q3: [['؟'], 0.5, 0.58, LBL('#f0c040', '#1d1a18')], exp: [['الخبراء'], 1.7, 0.56, LBL('#16324f', '#f6e7b0')], qm: [['؟'], 0.5, 0.56, LBL('#c81e2a')] } },
  shatt: { signs: { shatt: [['شط العرب'], 4.6, 1.5, { bg: '#16324f', fg: '#f6e7b0', frameCol: '#c9a23a', frame: 0.2, pole: 4.2 }],
    ras: [['راس البيشة'], 5.4, 1.6, { bg: '#f0c040', fg: '#1d1a18', frameCol: '#1d1a18', frame: 0.22, pole: 5.4 }], faw: [['عراقية – بالفاو'], 4.6, 1.15, { bg: '#2f9a4a', fg: '#ffffff', frameCol: '#1d1a18', frame: 0.18 }] } },
  sea: { noPillar: true, signs: { bari: [['اختصاص برّي'], 2.7, 0.8, { ...LBL('#e0641a'), tail: true }], bahri: [['ترسيم بحري'], 2.9, 0.9, { bg: '#16324f', fg: '#f6e7b0', frameCol: '#c9a23a', frame: 0.14, pole: 2.6 }],
    x: [['ما إلها علاقة!'], 3.0, 0.8, LBL('#c81e2a')], khb: [['خبراء البحر'], 2.9, 0.8, { bg: '#16324f', fg: '#f6e7b0', frameCol: '#c9a23a', frame: 0.14 }], mst: [['مستحيل!'], 2.3, 0.8, LBL('#c81e2a')] } },
  intl: { title: 'كفاءات العراق', signs: { l1: [['طب'], 1.1, 0.46, LBL('#2f9a8a')], l2: [['هندسة'], 1.3, 0.46, LBL('#3f6fb0')], l3: [['ملاحة'], 1.3, 0.46, LBL('#16324f')], l4: [['قانون'], 1.3, 0.46, LBL('#7a5a3a')], l5: [['نفط'], 1.1, 0.46, LBL('#d9553a')] } },
};
export const SHOTS = [
  { id: 'hook', a: 0, b: 158, set: 'talks', light: 'indoor' }, { id: 'dg', a: 159, b: 262, set: 'office', light: 'indoor' },
  { id: 'travel', a: 263, b: 450, set: 'shatt', light: 'day' }, { id: 'rep', a: 451, b: 598, set: 'talks', light: 'indoor' },
  { id: 'ask', a: 599, b: 788, set: 'talks', light: 'indoor' }, { id: 'tip', a: 789, b: 889, set: 'shatt', light: 'day' },
  { id: 'who', a: 890, b: 1024, set: 'talks', light: 'indoor' }, { id: 'land', a: 1025, b: 1250, set: 'sea', light: 'day' },
  { id: 'experts', a: 1251, b: 1339, set: 'sea', light: 'day' }, { id: 'talent', a: 1340, b: 1572, set: 'intl', light: 'day' },
  { id: 'choice', a: 1573, b: 1854, set: 'office', light: 'indoor' },
];
const bz = (f) => lerp(14, -22, sm(ramp(f, 255, 455)) * 0.5 + ramp(f, 255, 455) * 0.5);
const CAMS = {
  hook: [{ f: 0, pos: [0, 4.2, 11], look: [0, 1.5, 1], fov: 44 }, { f: 16, pos: [-0.4, 2.6, 7.0], look: [-0.7, 1.9, 3.1], fov: 31, ease: 'easeOut' }, { f: 48, pos: [-0.2, 2.5, 6.7], look: [-0.7, 1.9, 3.1], fov: 30 },
    { f: 62, pos: [0.2, 2.7, 7.8], look: [0, 1.8, 3.1], fov: 34, ease: 'easeOut' }, { f: 92, pos: [0.4, 2.7, 7.6], look: [0, 1.85, 3.1], fov: 33 },
    { f: 104, pos: [0.1, 3.1, 9.4], look: [0, 2.75, 3.0], fov: 38, ease: 'easeOut' }, { f: 158, pos: [-0.3, 3.0, 9.0], look: [0, 2.75, 3.0], fov: 36, roll: -1.5 }],
  dg: [{ f: 159, pos: [0.4, 2.8, 5.8], look: [0, 1.7, -2.4], fov: 40 }, { f: 176, pos: [0.2, 2.2, 2.6], look: [0, 1.9, -2.7], fov: 33, ease: 'easeOut' }, { f: 202, pos: [-0.3, 2.1, 2.3], look: [0, 1.9, -2.7], fov: 32, roll: 1 },
    { f: 216, pos: [0.3, 1.7, 0.9], look: [0.05, 1.35, -1.4], fov: 28, ease: 'easeOut' }, { f: 262, pos: [0.1, 1.9, 1.5], look: [0.05, 1.6, -2.2], fov: 30, roll: -1.5 }],
  travel: [{ f: 263, pos: [3.8, 3.4, 8.0], look: [0, 2.5, 0], fov: 38 }, { f: 300, pos: [2.2, 3.1, 6.6], look: [0, 2.5, 0.2], fov: 33 },
    { f: 332, pos: [-2.4, 3.1, 6.4], look: [0, 2.5, 0.2], fov: 33, path: [[0, 3.0, 7.4]] }, { f: 366, pos: [-1.2, 3.0, 6.0], look: [0.1, 2.5, 0.2], fov: 31 },
    { f: 386, pos: [0.6, 6.8, 11.5], look: [-1.5, 3.0, -12], fov: 44, ease: 'easeOut' }, { f: 450, pos: [0.2, 6.0, 10], look: [-1.8, 3.2, -14], fov: 40, roll: 1.5 }],
  rep: [{ f: 451, pos: [0.6, 3.4, 6.8], look: [-0.6, 1.6, 0], fov: 40 }, { f: 470, pos: [0.3, 2.7, 4.4], look: [-1.1, 1.8, 0], fov: 31, ease: 'easeOut' }, { f: 540, pos: [-0.2, 2.6, 4.1], look: [-1.1, 1.9, 0], fov: 30, roll: 1.5 },
    { f: 560, pos: [-0.5, 2.8, 4.8], look: [1.1, 1.8, -0.8], fov: 34, ease: 'easeOut' }, { f: 598, pos: [-0.8, 2.8, 4.5], look: [1.1, 1.8, -0.8], fov: 33, roll: -1.5 }],
  ask: [{ f: 599, pos: [0.2, 2.9, 8.6], look: [0, 1.8, 3.1], fov: 36 }, { f: 614, pos: [-0.2, 2.6, 7.2], look: [-0.3, 1.9, 3.1], fov: 31, ease: 'easeOut' }, { f: 672, pos: [0.2, 2.6, 7.0], look: [-0.2, 1.9, 3.1], fov: 30, roll: 1 },
    { f: 686, pos: [0, 3.1, 9.4], look: [0, 2.75, 3.0], fov: 38, ease: 'easeOut' }, { f: 756, pos: [-0.3, 3.0, 9.0], look: [0, 2.75, 3.0], fov: 37, roll: -1.5 },
    { f: 768, pos: [0.5, 2.6, 6.6], look: [1.1, 1.8, 1.8], fov: 32, ease: 'easeOut' }, { f: 788, pos: [0.7, 2.6, 6.4], look: [1.1, 1.8, 1.8], fov: 31 }],
  tip: [{ f: 789, pos: [3, 4.2, -56], look: [-7, 5, -92], fov: 44 }, { f: 824, pos: [-3.2, 4.4, -74.5], look: [-7.4, 5.2, -90], fov: 38, ease: 'easeOut', path: [[1, 5.2, -66]] }, { f: 889, pos: [-4.4, 4.2, -76.5], look: [-7.3, 5.0, -90], fov: 34, roll: -1.5 }],
  who: [{ f: 890, pos: [0, 4.8, 10.8], look: [0, 1.5, 0], fov: 44 }, { f: 908, pos: [-2.9, 2.6, 7.2], look: [-3.75, 2.0, 1.2], fov: 35, ease: 'easeOut' }, { f: 952, pos: [-3.2, 2.5, 6.8], look: [-3.75, 2.0, 1.2], fov: 33, roll: 1.5 },
    { f: 984, pos: [0.4, 3.4, 7.8], look: [-1.35, 1.8, 0], fov: 38, ease: 'easeOut' }, { f: 1024, pos: [0.7, 3.3, 7.2], look: [-1.35, 1.85, 0], fov: 36, roll: -1.5 }],
  land: [{ f: 1025, pos: [2, 3.4, 9.5], look: [6.0, 2.0, -1], fov: 42 }, { f: 1044, pos: [4.4, 2.7, 5.2], look: [6.5, 2.2, -1], fov: 33, ease: 'easeOut' }, { f: 1124, pos: [5.2, 2.7, 4.8], look: [6.6, 2.2, -1], fov: 31, roll: 2 },
    { f: 1142, pos: [4.6, 3.8, 10.2], look: [5.0, 2.9, -3.4], fov: 44, ease: 'easeOut' }, { f: 1216, pos: [4.3, 3.6, 9.6], look: [5.0, 2.9, -3.4], fov: 42, roll: -1.5 }, { f: 1250, pos: [4.5, 3.6, 9.2], look: [5.0, 3.0, -3.4], fov: 41 }],
  experts: [{ f: 1251, pos: [0.4, 2.9, 10], look: [0, 2.4, 2.4], fov: 37 }, { f: 1266, pos: [0.2, 3.0, 10.4], look: [0, 2.75, 2.4], fov: 35, ease: 'easeOut' }, { f: 1304, pos: [-0.3, 3.0, 10.0], look: [0, 2.75, 2.4], fov: 34, roll: 1.5 },
    { f: 1316, pos: [3.4, 2.9, 5.4], look: [6.6, 2.3, -1], fov: 34, ease: 'easeOut' }, { f: 1339, pos: [3.8, 2.9, 5.0], look: [6.6, 2.3, -1], fov: 32, roll: -2 }],
  talent: [{ f: 1340, pos: [0, 2.6, 26], look: [0, 7.5, -8], fov: 46 }, { f: 1396, pos: [0.3, 2.4, 24], look: [0, 7.8, -8], fov: 43 },
    { f: 1414, pos: [-4.4, 2.3, 16.8], look: [-3.2, 1.9, 12], fov: 33, ease: 'easeOut' }, { f: 1556, pos: [4.4, 2.3, 16.8], look: [3.2, 1.9, 12], fov: 33 }, { f: 1572, pos: [4.6, 2.3, 17.2], look: [3.0, 1.9, 12], fov: 34 }],
  choice: [{ f: 1573, pos: [0, 3.2, 6.8], look: [0, 1.9, -2], fov: 44 }, { f: 1592, pos: [0.2, 2.8, 4.0], look: [0.05, 2.6, -2.85], fov: 36, ease: 'easeOut' }, { f: 1690, pos: [-0.3, 2.7, 3.6], look: [0.3, 2.6, -2.85], fov: 35, roll: 1.5 },
    { f: 1706, pos: [0, 2.9, 6.4], look: [0, 1.9, -1.4], fov: 46, ease: 'easeOut' }, { f: 1790, pos: [-0.2, 2.8, 6.0], look: [0, 1.9, -1.4], fov: 45, roll: -1 },
    { f: 1806, pos: [1.2, 2.7, 3.6], look: [2.0, 2.3, -0.9], fov: 36, ease: 'easeOut' }, { f: 1854, pos: [1.4, 2.6, 3.2], look: [2.0, 2.35, -0.9], fov: 34, roll: 1.5 }],
};
const KICKS = [{ f: 96, a: 0.05 }, { f: 181, a: 0.04 }, { f: 677, a: 0.04 }, { f: 741, a: 0.06 }, { f: 827, a: 0.04 }, { f: 1220, a: 0.05 }, { f: 1311, a: 0.06 }, { f: 1597, a: 0.04 }, { f: 1717, a: 0.04 }, { f: 1739, a: 0.04 }, { f: 1791, a: 0.05 }];
const ST = mkStory({ SHOTS, CAMS, KICKS, offs: { travel: (f) => [0, 0, bz(f)] } });
export const { shotAt, camAt, dofAt, lightFor } = ST;

export const animate = (f, SETS) => {
  const S = shotAt(f), st = SETS[S.set], H = st.H, s = H.s; if (st.anim) st.anim(f);
  switch (S.id) {
    case 'hook': put(s.tag, f, 6, [-0.95, 3.25, 3.1], { b: 92, bob: 1 }); put(s.b0, f, 95, [-0.1, 3.75, 3.0], { wob: 1, bob: 1 }); break;
    case 'dg': put(s.dg, f, 159, [0, 1.2, -1.38], { d: 1, rx: -0.25 }); put(s.neg, f, 180, [0.05, 3.55, -2.7], { wob: 1, bob: 1 }); break;
    case 'travel': H.boat.position.z = bz(f); put(s.shatt, f, 420, [-5.2, 5.0, -33], { ry: 0.2, wob: 1 }); break;
    case 'rep': put(s.rep, f, 451, [-0.62, 1.22, 0.45], { d: 1 }); put(s.rep2, f, 526, [-1.3, 3.35, 0.1], { wob: 1, bob: 1, b: 596 }); break;
    case 'ask': H.mapFlat.visible = true; H.mapFlat.scale.set(1, 1, 1); H.mapFlat.position.set(0, 1.066, 1.9);
      put(s.qm, f, 660, [0.05, 1.75, 1.9], { bob: 1, pulse: 1 }); put(s.b1, f, 676, [-0.1, 3.75, 3.0], { wob: 1, bob: 1, b: 738 }); put(s.b2, f, 740, [-0.1, 3.6, 3.0], { wob: 1, bob: 1 }); break;
    case 'tip': H.boat.position.z = -40; put(s.ras, f, 824, [-7.3, 6.6, -90], { wob: 1 }); put(s.faw, f, 852, [-7.3, 4.75, -89.9], { wob: 1 }); break;
    case 'who': put(s.exp, f, 955, [-3.75, 3.3, 1.2], { bob: 1 }); put(s.q1, f, 986, [-1.42, 2.1, -2.2], { bob: 1, pulse: 1 }); put(s.q2, f, 992, [-1.42, 2.1, 0], { bob: 1, pulse: 1 }); put(s.q3, f, 998, [-1.42, 2.1, 2.2], { bob: 1, pulse: 1 }); break;
    case 'land': H.boat.rotation.z = Math.sin(f * 0.16) * 0.16; H.boat.position.y = Math.sin(f * 0.13) * 0.14;
      put(s.bari, f, 1058, [6.6, 3.75, -1], { wob: 1, bob: 1 }); put(s.bahri, f, 1180, [3.5, 3.3, -5.0], { wob: 1 }); put(s.x, f, 1219, [5.0, 5.0, -3.0], { wob: 1 }); break;
    case 'experts': H.boat.rotation.z = Math.sin(f * 0.2) * 0.2; put(s.khb, f, 1284, [0, 3.9, 2.3], { wob: 1, bob: 1, b: 1312 }); put(s.bari, f, 1305, [6.6, 3.75, -1], { d: 1 }); put(s.mst, f, 1310, [6.4, 4.75, -1], { wob: 1 }); break;
    case 'talent': [s.l1, s.l2, s.l3, s.l4, s.l5].forEach((l, i) => put(l, f, 1420 + i * 28, [-3.2 + i * 1.6, 2.95, 12], { bob: 1 })); break;
    case 'choice': put(s.pol, f, 1596, [0.05, 3.85, -2.9], { wob: 1 }); put(s.slb, f, 1664, [0.6, 3.12, -2.7], { wob: 1, b: 1700 });
      put(s.rej1, f, 1716, [-2.6, 3.0, -1.4], { wob: 1 }); put(s.rej2, f, 1738, [-1.6, 3.0, -0.5], { wob: 1 }); put(s.acc, f, 1790, [2.0, 3.0, -0.9], { wob: 1, pulse: 1 }); put(s.nq, f, 1822, [2.0, 3.65, -0.9], { wob: 1 }); break;
  }
};

const talk = talkOf(ENV);
export const actorsAt = (f, T) => {
  const S = shotAt(f), [out, A] = mkActors(T, f), tk = talk(f), b = (k) => 0.012 * Math.sin(f * 0.11 + k), lf = (a) => (f > a ? Math.sin(f * 0.9) * 3 : 0);
  switch (S.id) {
    case 'hook': {
      A('ng', { expr: f < 95 ? 'smugsmile' : 'beam', look: 0.6, talk: f > 95 && f < 150 ? ((f >> 2) % 2 ? 1 : 0.4) : 0, R: arm('hang', 'point', ramp(f, 50, 60)), L: f > 95 ? arm('hang', 'up', ramp(f, 95, 104)) : 'hip', headTilt: nod(f) }, [-0.95, b(1), 3.1]);
      A('ir1', { expr: f < 104 ? 'neutral' : f < 132 ? 'shock' : 'laugh', look: -0.6, R: f > 132 ? 'mouth' : 'hang', headTilt: nod(f, 2) + lf(132) }, [0.95, b(2), 3.1]);
      A('iq1', { pose: 'sit', expr: f > 100 ? 'shock' : 'neutral', look: 0.5, R: f > 104 ? 'mouth' : 'hang' }, [-1.45, 0, -2.2], { blob: false });
      A('iq2', { pose: 'sit', expr: f > 104 ? 'nervous' : 'neutral', look: 0.6, L: f > 108 ? 'mouth' : 'hang' }, [-1.45, 0, 0], { blob: false });
      A('ir2', { pose: 'sit', expr: f > 132 ? 'laugh' : 'neutral', look: -0.5, headTilt: lf(136) }, [1.45, 0, -2.2], { blob: false });
      A('ir3', { pose: 'sit', expr: f > 138 ? 'laugh' : 'think', look: -0.6, headTilt: lf(140) }, [1.45, 0, 0], { blob: false });
      break; }
    case 'dg': {
      const st = Math.abs(Math.sin((f - 159) * 0.26));
      A('ng', { pose: 'sit', expr: f < 180 ? 'sleepy' : 'beam', R: arm('hold', 'holdUp', st), L: 'hold', headTilt: nod(f) * 0.6 }, [0.05, 0.12, -2.85], { blob: false });
      A('aide1', { expr: 'smile', L: 'hold', propL: 'briefcase', look: -0.7, R: arm('hang', 'point', ramp(f, 176, 186)) }, [2.0, b(1), -2.3]);
      A('aide2', { expr: 'neutral', look: 0.6, L: 'hold', propL: 'clipboard' }, [-2.2, b(2), -2.6]);
      break; }
    case 'travel': { const z = bz(f), y = 1.12 + Math.sin(f * 0.09) * 0.07;
      A('ng', { expr: 'beam', look: 0.3, R: 'hold', propR: 'briefcase', L: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.2)), headTilt: nod(f) }, [-0.7, y, z + 0.2], { ground: y });
      A('ir1', { expr: 'neutral', look: -0.3, L: 'hip', headTilt: nod(f, 2) * 0.5 }, [0.75, y, z + 0.5], { ground: y });
      A('captain', { expr: 'smile', look: 0, R: 'hold' }, [0, y, z - 2.3], { ground: y });
      A('fisher', { expr: 'grin', R: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.25)), look: 0.6 }, [-8.9, 0.72, -12]); A('cit3', { expr: 'neutral', look: -0.6 }, [8.9, 0.72, -24], { flip: true });
      break; }
    case 'rep': {
      A('ng', { pose: 'sit', expr: f < 526 ? 'smugsmile' : 'grin', look: 0.3, R: f > 520 ? 'chin' : 'cross', L: 'cross', headTilt: nod(f) }, [-1.45, 0, 0], { blob: false });
      A('iq1', { pose: 'sit', expr: 'nervous', look: 0.5, headTilt: nod(f, 3) * 0.5 }, [-1.45, 0, -2.2], { blob: false });
      A('ir1', { pose: 'sit', expr: f > 560 ? 'smirk' : 'neutral', look: -0.6, R: 'chin', headTilt: nod(f, 2) * 0.5 }, [1.45, 0, 0], { blob: false });
      A('ir2', { pose: 'sit', expr: 'stern', look: -0.5, L: 'hold', propL: 'folder' }, [1.45, 0, -2.2], { blob: false });
      A('ir3', { expr: 'neutral', look: -0.5, L: 'hip' }, [2.6, b(1), -3.4]);
      break; }
    case 'ask': {
      const up = ramp(f, 604, 614);
      A('ng', { expr: f < 676 ? 'think' : 'beam', look: 0.6, talk: f > 676 && f < 786 ? ((f >> 2) % 2 ? 1 : 0.4) : 0, R: f < 650 ? arm('hang', 'up', up) : arm('up', 'point', ramp(f, 650, 660)), L: f > 740 ? arm('hip', 'up', ramp(f, 740, 748)) : 'hip', headTilt: nod(f) }, [-0.95, b(1), 3.1]);
      A('ir1', { expr: f < 690 ? 'neutral' : f < 745 ? 'shock' : 'laugh', look: -0.6, R: f > 745 ? 'mouth' : 'hang', headTilt: nod(f, 2) + lf(745) }, [0.95, b(2), 3.1]);
      A('iq1', { pose: 'sit', expr: f > 684 ? 'shock' : 'neutral', look: 0.5, R: f > 690 ? 'mouth' : 'hang' }, [-1.45, 0, -2.2], { blob: false });
      A('iq2', { pose: 'sit', expr: f > 684 ? 'nervous' : 'neutral', look: 0.6, L: f > 700 ? 'mouth' : 'hang', headTilt: f > 700 ? Math.sin(f * 0.3) * 3 : 0 }, [-1.45, 0, 0], { blob: false });
      A('ir2', { pose: 'sit', expr: f > 750 ? 'laugh' : f > 690 ? 'shock' : 'neutral', look: -0.5, headTilt: lf(752) }, [1.45, 0, -2.2], { blob: false });
      A('ir3', { pose: 'sit', expr: f > 756 ? 'laugh' : 'think', look: -0.6, L: f > 756 ? 'up' : 'chin', headTilt: lf(758) }, [1.45, 0, 0], { blob: false });
      break; }
    case 'tip': {
      A('amer', { expr: 'angry', talk: tk, look: -0.4, R: arm('hip', 'up', ramp(f, 822, 832)), L: 'hip', headTilt: nod(f) }, [-4.9, 0.72, -86.6], { ground: 0.72, flip: true });
      A('ng', { expr: 'nervous', look: 0.5, R: 'chin', headTilt: Math.sin(f * 0.2) * 3 }, [-9.6, 0.72, -86.2], { ground: 0.72 });
      break; }
    case 'who': {
      A('captain', { expr: 'bored', look: 0.6, L: 'hip', headTilt: nod(f, 1) * 0.5 }, [-3.2, b(1), 0.9]); A('eng', { expr: 'nervous', look: 0.6, R: 'hold', propR: 'scroll', headTilt: nod(f, 3) * 0.5 }, [-4.3, b(2), 1.5]);
      A('ir1', { pose: 'sit', expr: 'bored', look: -0.6, R: 'chin', headTilt: nod(f, 2) * 0.5 }, [1.45, 0, 0], { blob: false });
      A('ir2', { pose: 'sit', expr: 'think', look: -0.5, L: 'chin' }, [1.45, 0, -2.2], { blob: false }); A('ir3', { pose: 'sit', expr: 'sleepy', look: -0.6 }, [1.45, 0, 2.2], { blob: false });
      break; }
    case 'land': case 'experts': {
      const by = 0.75 + Math.sin(f * 0.13) * 0.14, sh = S.id === 'land' && f > 1219 ? 0.6 : 0, dz = S.id === 'experts' && f > 1307;
      A('surveyor', { expr: dz ? 'shock' : f > 1180 ? 'nervous' : 'think', look: -0.4, R: 'hold', propR: 'scroll', L: dz ? 'up' : arm('chin', 'up', sh), headTilt: Math.sin(f * 0.16) * (dz ? 9 : 5) }, [6.6, by, -1], { blob: false, roll: Math.sin(f * 0.16) * (dz ? 0.22 : 0.12) });
      if (S.id === 'land') { A('amer', { expr: 'stern', talk: tk, look: 0.7, R: arm('hang', 'point', ramp(f, 1030, 1042)), L: 'hip', headTilt: nod(f) }, [1.3, 1.01 + b(1), 4.0], { ground: 1.01 }); A('fisher', { expr: f > 1219 ? 'laugh' : 'neutral', look: 0.7, R: f > 1219 ? 'mouth' : 'hang' }, [-1.3, 1.01, 6.2], { ground: 1.01 }); }
      else { A('captain', { expr: 'grin', R: arm('hang', 'thumb', ramp(f, 1270, 1280)), look: 0.2, headTilt: nod(f, 1) }, [-0.9, 1.01 + b(1), 2.2], { ground: 1.01 }); A('eng', { expr: 'smile', L: arm('hang', 'thumb', ramp(f, 1276, 1286)), R: 'hold', propR: 'scroll', look: -0.2, headTilt: nod(f, 2) }, [0.9, 1.01 + b(2), 2.5], { ground: 1.01 });
        A('amer', { expr: f > 1307 ? 'angry' : 'smile', talk: tk, look: 0.5, R: arm('hang', 'point', ramp(f, 1256, 1266)), L: f > 1307 ? arm('hip', 'up', ramp(f, 1307, 1314)) : 'hip', headTilt: nod(f) }, [-2.0, 1.01 + b(3), 4.8], { ground: 1.01 }); }
      break; }
    case 'talent': {
      const who = ['doctor', 'eng', 'captain', 'prof', 'oilman'], pr = ['flask', 'wrench', null, 'book', null];
      who.forEach((w, i) => { const t0 = 1400 + i * 7, k = pop(f, t0, 8); if (f < t0) return;
        A(w, { expr: f > 1420 + i * 28 ? 'grin' : 'smile', look: 0, R: pr[i] ? 'hold' : arm('hang', 'thumb', ramp(f, 1424 + i * 28, 1434 + i * 28)), propR: pr[i], L: i % 2 ? 'hip' : 'hang', headTilt: nod(f, i), squash: f < t0 + 8 ? 0.06 * (1 - k) : 0 }, [-3.2 + i * 1.6, b(i), 12], { s: 1.3 * Math.max(0.2, k) }); });
      A('amer', { expr: 'smile', talk: tk, look: 0.5, R: arm('hang', 'wave', ramp(f, 1344, 1356) * (1 - ramp(f, 1392, 1400))), L: 'hip', headTilt: nod(f) }, [-5.4, b(7), 14.2]);
      A('cit1', { expr: 'grin', look: -0.5, R: 'up' }, [5.6, b(8), 14.6], { flip: true });
      break; }
    case 'choice': {
      const pt = f < 1700 ? 0 : 1;
      A('boss', { pose: 'sit', expr: f < 1700 ? 'smirk' : f < 1786 ? 'stern' : 'grin', look: f < 1700 ? 0 : f < 1786 ? -0.8 : 0.8, R: f > 1786 ? arm('hang', 'thumb', ramp(f, 1786, 1794)) : 'hang', L: f > 1708 && f < 1786 ? arm('hang', 'point', ramp(f, 1708, 1716)) : 'hang', propR: f < 1700 ? 'cigar' : null, headTilt: nod(f) * 0.6 }, [0.05, 0.12, -2.85], { blob: false });
      A('captain', { expr: f < 1716 ? 'smile' : f < 1760 ? 'shock' : 'bored', look: 0.6, R: f < 1716 ? 'hold' : 'hang', propR: f < 1716 ? 'scroll' : null, headTilt: f > 1760 ? -4 : nod(f, 1) * 0.5 }, [-2.6, b(1), -1.4]);
      A('eng', { expr: f < 1738 ? 'smile' : f < 1776 ? 'shock' : 'bored', look: 0.6, L: 'hold', propL: 'clipboard', headTilt: f > 1776 ? -4 : nod(f, 2) * 0.5 }, [-1.6, b(2), -0.5]);
      A('ng', { expr: f < 1790 ? 'sleepy' : 'beam', look: -0.5, R: f > 1790 ? arm('hang', 'wave', ramp(f, 1790, 1800)) : 'hang', L: f > 1796 ? arm('hang', 'wave', ramp(f, 1796, 1806)) : 'hang', headTilt: nod(f, 4), squash: f >= 1790 && f < 1797 ? 0.05 : 0 }, [2.0, b(3), -0.9]);
      break; }
  }
  return out;
};
