// الربط السككي — كرتون 2.5D مختصر
import { sm, eo, back, arm, mkActors, pop, nod, put, mkStory, talkOf, lerp, ramp, clamp } from './sk.js';
import { ENV } from './env.js';
export const FPS = 30, TOTAL = 1793;
export const USE = ['faw', 'rail', 'talks'];
const LBL = (bg, fg = '#ffffff') => ({ bg, fg, frameCol: '#1d1a18', frame: 0.1 });
const NAVY = { bg: '#16324f', fg: '#f6e7b0', frameCol: '#c9a23a', frame: 0.18 };
export const CFG = {
  faw: { signs: { n91: [['91 رصيف'], 5.2, 1.7, { ...NAVY, pole: 3.4 }], n10: [['10 – 15 بس!'], 5.2, 1.7, { ...LBL('#c81e2a'), frame: 0.18, pole: 3.4 }], n10h: [['10 بس!'], 5.2, 1.7, { ...LBL('#c81e2a'), frame: 0.18, pole: 3.4 }], why: [['والسبب؟'], 3.0, 1.1, LBL('#f0c040', '#1d1a18')],
    exc: [['حق الحصرية', 'ميناء الفاو'], 5.4, 2.2, NAVY], end: [['انتهى!'], 2.8, 1.05, LBL('#c81e2a')], dar: [['الضرر لبلدك..', 'بنفسك!'], 4.6, 1.9, LBL('#c81e2a')],
    ct: [['عقد'], 0.85, 1.05, { bg: '#fbf8ee', fg: '#1d1a18', frameCol: '#b79a5a', frame: 0.1 }], cnc: [['الشركة الصينية'], 2.0, 0.5, { ...LBL('#de2910'), tail: true, tailX: -0.2 }], kwc: [['الكويت'], 1.2, 0.5, { ...LBL('#2f9a4a'), tail: true }], res: [['استئناف العمل'], 3.6, 1.0, LBL('#2f9a4a')] } },
  rail: { flag: 'kw', signs: { rb: [['ربط سككي'], 4.2, 1.3, LBL('#e0641a')], kha: [['خط أحمر'], 3.4, 1.15, LBL('#e01e2a')],
    kw: [['← الكويت'], 2.9, 0.8, LBL('#2f9a4a')], ir: [['← إيران'], 2.9, 0.8, LBL('#3f6fb0')], gulf: [['← أي دولة على الخليج'], 3.9, 0.8, LBL('#7a5aa8')],
    g1: [['الحكومة السابقة'], 2.1, 0.5, { ...LBL('#3a3d45'), tail: true }], g2: [['والأسبق منها'], 1.9, 0.5, { ...LBL('#5a4636'), tail: true }], saf: [['حوّلوه لصفوان!'], 3.4, 0.95, LBL('#c81e2a')] } },
  talks: { signs: { q: [['شلون نفاوض', 'بدون تصعيد؟'], 3.3, 1.5, { bg: '#ffffff', fg: '#1d1a18', frameCol: '#1d1a18', frame: 0.12, tail: true }], mlf: [['ملفات عديدة'], 1.5, 0.42, LBL('#16324f', '#f6e7b0')],
    f1: [['ملف'], 0.5, 0.26, LBL('#e0641a')], f2: [['ملف'], 0.5, 0.26, LBL('#2f9a4a')], vs: [['ملف مقابل ملف'], 2.1, 0.56, LBL('#f0c040', '#1d1a18')], hq: [['حقوقنا'], 2.8, 1.1, { bg: '#2f9a4a', fg: '#ffffff', frameCol: '#f0c040', frame: 0.18 }] } },
};
export const SHOTS = [
  { id: 'hookA', a: 0, b: 148, set: 'faw', light: 'day' }, { id: 'hookB', a: 149, b: 189, set: 'rail', light: 'day' },
  { id: 'red', a: 190, b: 342, set: 'rail', light: 'day' }, { id: 'give', a: 343, b: 541, set: 'rail', light: 'day' },
  { id: 'excl', a: 542, b: 620, set: 'faw', light: 'day' }, { id: 'berths', a: 621, b: 797, set: 'faw', light: 'day' },
  { id: 'turn', a: 798, b: 1025, set: 'rail', light: 'day' }, { id: 'safwan', a: 1026, b: 1145, set: 'rail', light: 'day' },
  { id: 'mubarak', a: 1146, b: 1290, set: 'faw', light: 'day' }, { id: 'harm', a: 1291, b: 1384, set: 'faw', light: 'day' },
  { id: 'how', a: 1385, b: 1472, set: 'talks', light: 'indoor' }, { id: 'files', a: 1473, b: 1792, set: 'talks', light: 'indoor' },
];
const CAMS = {
  hookA: [{ f: 0, pos: [-18, 5.5, 26], look: [0, 5.4, -3], fov: 46 }, { f: 58, pos: [-6, 5.0, 15], look: [0, 5.6, -3], fov: 38, ease: 'easeOut' }, { f: 82, pos: [-5, 5.0, 14.4], look: [0, 5.6, -3], fov: 37 },
    { f: 90, pos: [-3, 5.2, 16.5], look: [0, 5.2, -3], fov: 40, ease: 'easeOut' }, { f: 148, pos: [-1, 5.0, 15.5], look: [0, 4.8, -3], fov: 38, roll: 1.5 }],
  hookB: [{ f: 149, pos: [3.2, 1.5, 4], look: [0.5, 2.6, -14], fov: 44 }, { f: 189, pos: [3.6, 1.7, 2.5], look: [0.2, 3.0, -16], fov: 42, roll: -1.5 }],
  red: [{ f: 190, pos: [6.5, 2.6, -10], look: [1.5, 1.9, -26], fov: 42 }, { f: 206, pos: [5.6, 2.3, -17.5], look: [3.0, 2.0, -24.5], fov: 33, ease: 'easeOut' }, { f: 300, pos: [5.0, 2.4, -17], look: [2.8, 2.0, -24.5], fov: 32, roll: 1.5 },
    { f: 318, pos: [1.6, 2.8, -17.5], look: [0.4, 2.8, -30], fov: 40, ease: 'easeOut' }, { f: 342, pos: [1.2, 2.7, -18.5], look: [0.4, 2.9, -30], fov: 38, roll: -1.5 }],
  give: [{ f: 343, pos: [4.2, 2.7, -17.5], look: [2.4, 2.8, -32], fov: 42 }, { f: 372, pos: [3.3, 2.8, -23.5], look: [4.3, 4.2, -36], fov: 38, ease: 'easeOut' }, { f: 541, pos: [2.9, 2.9, -25], look: [4.4, 4.4, -36], fov: 35, roll: 1.5 }],
  excl: [{ f: 542, pos: [-2.5, 5.6, 17], look: [0, 6.2, -2], fov: 42 }, { f: 556, pos: [-1, 5.4, 12.5], look: [0, 6.3, -2], fov: 36, ease: 'easeOut' }, { f: 576, pos: [-0.6, 5.3, 12], look: [0, 6.3, -2], fov: 35 },
    { f: 606, pos: [0.6, 4.2, 13.5], look: [0, 4.0, -2], fov: 40 }, { f: 620, pos: [0.8, 4.1, 13.2], look: [0, 3.9, -2], fov: 39 }],
  berths: [{ f: 621, pos: [-56, 4.8, 2.5], look: [-34, 3.4, -5], fov: 42 }, { f: 706, pos: [-4, 5.0, 7], look: [8, 5.4, -3], fov: 40 }, { f: 716, pos: [-3.2, 5.0, 7.2], look: [8, 5.4, -3], fov: 40 },
    { f: 744, pos: [0.5, 6.6, 11.5], look: [7.6, 5.8, -3], fov: 41, ease: 'easeOut' }, { f: 797, pos: [-0.2, 6.5, 11], look: [7.6, 5.8, -3], fov: 40, roll: -1.5 }],
  turn: [{ f: 798, pos: [70, 3.0, 4], look: [70, 2.8, -8], fov: 44 }, { f: 814, pos: [69.8, 2.9, 3.4], look: [70.0, 2.9, -6.4], fov: 38, ease: 'easeOut' }, { f: 858, pos: [70.3, 2.9, 3.0], look: [70.0, 2.9, -6.4], fov: 37, roll: 1 },
    { f: 874, pos: [70.4, 3.0, 2.2], look: [70, 5.6, -8], fov: 40, ease: 'easeOut' }, { f: 915, pos: [70.2, 3.0, 1.8], look: [70, 5.7, -8], fov: 39 },
    { f: 990, pos: [71.2, 3.2, 2.6], look: [71.0, 5.0, -8.4], fov: 41 }, { f: 1006, pos: [72, 2.8, 0], look: [73.4, 3.1, -9.2], fov: 33, ease: 'easeOut' }, { f: 1025, pos: [72.2, 2.8, -0.4], look: [73.4, 3.1, -9.2], fov: 32, roll: -1.5 }],
  safwan: [{ f: 1026, pos: [68.0, 7.5, 0], look: [88, 2.0, -30], fov: 46 }, { f: 1145, pos: [85, 7.0, -26], look: [109, 4.4, -56], fov: 40 }],
  mubarak: [{ f: 1146, pos: [300, 3.6, 19], look: [300, 2.9, 8], fov: 42 }, { f: 1162, pos: [300.2, 3.4, 15.6], look: [300, 3.4, 8.3], fov: 35, ease: 'easeOut' }, { f: 1220, pos: [299.7, 3.4, 15.2], look: [300, 3.5, 8.3], fov: 34, roll: 1.5 },
    { f: 1238, pos: [298.6, 3.6, 24], look: [300, 8.6, 1], fov: 46, ease: 'easeOut' }, { f: 1290, pos: [298.2, 3.4, 22.5], look: [300, 8.8, 1], fov: 44, roll: -1.5 }],
  harm: [{ f: 1291, pos: [0.5, 3.8, 15], look: [0, 3.0, 4], fov: 42 }, { f: 1306, pos: [0, 3.3, 11.6], look: [0, 3.1, 5], fov: 34, ease: 'easeOut' }, { f: 1320, pos: [0.2, 3.3, 11.4], look: [0, 3.1, 5], fov: 34 },
    { f: 1334, pos: [0, 3.8, 14.5], look: [0, 4.3, 3], fov: 42, ease: 'easeOut' }, { f: 1384, pos: [-0.5, 3.7, 14], look: [0, 4.3, 3], fov: 40, roll: 1.5 }],
  how: [{ f: 1385, pos: [0, 4.4, 10.5], look: [0, 1.6, 1], fov: 44 }, { f: 1402, pos: [0.2, 3.1, 9.4], look: [0, 2.75, 3.0], fov: 38, ease: 'easeOut' }, { f: 1472, pos: [-0.3, 3.0, 9.0], look: [0, 2.75, 3.0], fov: 36, roll: -1.5 }],
  files: [{ f: 1473, pos: [0, 3.8, 8.8], look: [0, 1.5, 2], fov: 40 }, { f: 1490, pos: [-0.2, 3.2, 5.6], look: [-0.1, 1.4, 1.7], fov: 36, ease: 'easeOut' }, { f: 1596, pos: [0.3, 3.2, 5.4], look: [0, 1.4, 1.7], fov: 35, roll: 1.5 }, { f: 1640, pos: [0.2, 3.2, 5.5], look: [0, 1.4, 1.7], fov: 35 },
    { f: 1656, pos: [0, 3.0, 8.8], look: [0, 1.9, 3.0], fov: 37, ease: 'easeOut' }, { f: 1690, pos: [-0.3, 2.9, 8.5], look: [0, 1.9, 3.0], fov: 36 },
    { f: 1702, pos: [0, 2.9, 6.2], look: [0, 1.9, 1.7], fov: 36, ease: 'easeOut' }, { f: 1740, pos: [0.3, 2.9, 6.0], look: [0, 1.9, 1.7], fov: 35, roll: -1.5 },
    { f: 1756, pos: [0, 3.1, 9.2], look: [0, 2.5, 2.6], fov: 39, ease: 'easeOut' }, { f: 1792, pos: [-0.3, 3.0, 8.8], look: [0, 2.5, 2.6], fov: 37, roll: 1.5 }],
};
const KICKS = [{ f: 85, a: 0.07 }, { f: 152, a: 0.04 }, { f: 313, a: 0.07 }, { f: 409, a: 0.03 }, { f: 447, a: 0.03 }, { f: 493, a: 0.03 }, { f: 546, a: 0.07 }, { f: 608, a: 0.05 }, { f: 751, a: 0.06 }, { f: 992, a: 0.05 }, { f: 1326, a: 0.06 }, { f: 1712, a: 0.05 }, { f: 1736, a: 0.05 }, { f: 1765, a: 0.04 }];
const ST = mkStory({ SHOTS, CAMS, KICKS, dof: { safwan: 1.2 } });
export const { shotAt, camAt, dofAt, lightFor } = ST;

const DIR = [0.64, -0.77];
const redLights = (Z, n) => Z.lights.forEach((l, i) => l.material.color.set(i >= Z.lights.length - n ? '#e8202c' : '#39d353'));
export const animate = (f, SETS) => {
  const S = shotAt(f), st = SETS[S.set], H = st.H, s = H.s; if (st.anim) st.anim(f);
  switch (S.id) {
    case 'hookA': { const n = f < 70 ? 0 : Math.min(11, Math.floor((f - 70) / 3)); redLights(H.P, n); H.stopP = f >= 84;
      put(s.n91, f, 4, [0, 6.6, -2], { b: 83, wob: 1 }); put(s.n10h, f, 84, [0, 6.6, -2], { wob: 1, d: 6 }); put(s.why, f, 121, [0, 3.3, 5.5], { wob: 1, bob: 1, pulse: 1 }); break; }
    case 'hookB': H.train.position.z = lerp(26, -52, ramp(f, 149, 189)); H.wheels.forEach((w) => { w.rotation.x = -f * 0.5; }); put(s.rb, f, 152, [-3.4, 5.4, -10], { wob: 1 }); break;
    case 'red': { const k = eo(ramp(f, 190, 300)); H.train.position.z = lerp(34, -7, k); H.wheels.forEach((w) => { w.rotation.x = -k * 30; });
      const d = ramp(f, 306, 314); H.boom.rotation.z = lerp(1.25, 0, d * d) + (f > 314 && f < 326 ? Math.sin((f - 314) * 0.9) * 0.06 * (1 - (f - 314) / 12) : 0);
      H.red.visible = f >= 300; H.red.scale.x = Math.max(0.001, sm(ramp(f, 300, 326))); put(s.kha, f, 312, [0, 4.6, -30], { wob: 1 }); break; }
    case 'give': { H.boom.rotation.z = lerp(0, 1.25, sm(ramp(f, 346, 362))); const k = ramp(f, 356, 541); H.train.position.z = lerp(-7, -112, k * k * 0.6 + k * 0.4); H.wheels.forEach((w) => { w.rotation.x = -f * 0.35; });
      put(s.kw, f, 408, [4.6, 5.5, -35.8], { wob: 1 }); put(s.ir, f, 446, [4.6, 4.5, -35.8], { wob: 1 }); put(s.gulf, f, 492, [4.6, 3.5, -35.8], { wob: 1 }); break; }
    case 'excl': { const tl = ramp(f, 574, 590), dr = ramp(f, 590, 606); put(s.exc, f, 542, [0, 6.4 - dr * dr * 4.6 + (f > 606 && f < 614 ? Math.sin((f - 606) * 0.8) * 0.12 : 0), -2], { d: 1, rz: tl * 0.5 + dr * 0.9 });
      put(s.end, f, 545, [1.5, 5.3, -1.4], { d: 5, rz: 0.16 }); break; }
    case 'berths': { const n = f < 716 ? 0 : Math.min(10, Math.floor((f - 716) / 5)); redLights(H.P, n); H.stopP = f >= 730;
      put(s.n91, f, 668, [8, 6.8, -3], { b: 749, wob: 1 }); put(s.n10, f, 750, [8, 6.8, -3], { wob: 1, d: 6 }); break; }
    case 'turn': { const k = ramp(f, 917, 985); H.arrow.rotation.y = lerp(2.34, 0.8, sm(k)) + (f > 985 && f < 1005 ? Math.sin((f - 985) * 0.7) * 0.12 * (1 - (f - 985) / 20) : 0) + (f < 917 ? Math.sin(f * 0.1) * 0.02 : 0);
      put(s.g1, f, 812, [68.85, 3.3, -6.4], { bob: 1, b: 905 }); put(s.g2, f, 830, [71.15, 3.95, -6.4], { bob: 1, b: 905 }); put(s.saf, f, 991, [73.6, 4.1, -9.0], { wob: 1 }); break; }
    case 'safwan': { H.arrow.rotation.y = 0.8; H.trucks.forEach((t, i) => { const d = (f - 1026) * 0.42 + 16 - i * 13; t.visible = d > 3; t.position.set(DIR[0] * d + 1.6, 0, DIR[1] * d); t.rotation.y = -0.69; }); put(s.saf, f, 1026, [3.6, 4.1, -1.0], { d: 1, b: 1 }); break; }
    case 'mubarak': { H.stopM = f < 1224; if (f >= 1224) redLights(H.M, 0); else H.M.lights.forEach((l) => l.material.color.set('#e8202c'));
      put(s.kwc, f, 1150, [299.0, 4.3, 8.6], { bob: 1, b: 1222 }); put(s.cnc, f, 1192, [300.75, 4.95, 8.6], { bob: 1, b: 1222 }); put(s.ct, f, 1166, [300, 2.75, 9.0], { wob: 1, b: 1224 }); put(s.res, f, 1232, [300, 6.6, 3.0], { wob: 1, pulse: 1 }); break; }
    case 'harm': { redLights(H.P, 10); H.stopP = true; H.P.ships.forEach((sp, i) => { sp.position.z = -12.5 - (f - 1291) * 0.25 * (i + 1); }); put(s.dar, f, 1325, [0, 6.2, 2.5], { wob: 1 }); break; }
    case 'how': put(s.q, f, 1420, [0, 3.75, 3.0], { wob: 1, bob: 1 }); break;
    case 'files': { const ev = H.ev, T = 1.1;
      const P0 = [[-0.45, 2.5], [-0.45, 1.75], [-0.45, 1.0], [0.45, 2.5], [0.45, 1.75], [0.45, 1.0]];
      ev.forEach((e, i) => { const drop = i < 3 ? 1484 + i * 8 : 1604 + (i - 3) * 8, t = (f - drop) / 7; e.visible = f >= drop; e.rotation.set(0, i < 3 ? 0.15 : -0.15, 0); e.scale.set(1, 1, 1);
        let x = P0[i][0], y = T + (t < 1 ? (1 - t * t) * 2 : 0), z = P0[i][1];
        const pair = i % 3, c0 = pair === 0 ? 1694 : pair === 1 ? 1718 : 9999;                       // two pairs cancel out; the third stays
        if (i === 0) x = lerp(-0.45, -0.16, sm(ramp(f, 1540, 1562))); if (i === 3) x = lerp(0.45, 0.16, sm(ramp(f, 1612, 1634)));
        if (f >= c0) { const k = ramp(f, c0, c0 + 12), g2 = ramp(f, c0 + 12, c0 + 22); x = lerp(x, (i < 3 ? -0.2 : 0.2) * (1 - k), k) ; y = T + Math.sin(k * Math.PI * 0.5) * 0.9 - g2 * 0.4; z = lerp(z, 1.75, k); e.rotation.z = (i < 3 ? -1 : 1) * k * 1.2 + g2 * 3; e.scale.setScalar(Math.max(0.001, 1 - g2)); if (g2 >= 1) e.visible = false; }
        e.position.set(x, y, z); });
      put(s.f1, f, 1564, [-0.16, 1.55, 2.5], { bob: 1, b: 1692 }); put(s.f2, f, 1632, [0.2, 1.55, 2.5], { bob: 1, b: 1692 });
      put(s.vs, f, 1706, [0, 2.75, 1.75], { wob: 1, b: 1748 }); put(s.hq, f, 1764, [0, 3.2, 2.4], { wob: 1, pulse: 1 }); break; }
  }
};

const talk = talkOf(ENV);
export const actorsAt = (f, T) => {
  const S = shotAt(f), [out, A] = mkActors(T, f), tk = talk(f), b = (k) => 0.012 * Math.sin(f * 0.11 + k), Q = 1.0;
  switch (S.id) {
    case 'hookA': A('worker', { expr: f > 84 ? 'shock' : 'smile', look: 0.3, R: f > 84 ? 'mouth' : arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.2)) }, [-3.4, Q, 4.5], { ground: Q }); A('eng', { expr: f > 84 ? 'nervous' : 'smile', look: -0.3, L: 'hold', propL: 'clipboard' }, [3.4, Q, 5.2], { ground: Q });
      A('captain', { expr: f > 84 ? 'shock' : 'grin', look: 0 }, [0.6, Q, 2.4], { ground: Q }); break;
    case 'hookB': A('cit1', { expr: 'shock', look: -0.7 }, [5.2, b(1), -8]); break;
    case 'red': A('amer', { expr: f < 300 ? 'stern' : 'angry', talk: tk, look: -0.5, R: 'hip', L: arm('hang', 'up', ramp(f, 300, 310)), headTilt: nod(f) }, [3.3, b(1), -24.5], { flip: false });
      A('worker', { expr: f > 312 ? 'shock' : 'neutral', look: -0.6 }, [6.6, b(2), -29]); break;
    case 'give': A('amer', { expr: 'stern', talk: tk, look: -0.4, L: arm('hang', 'point', ramp(f, 396, 408)), R: 'hip', headTilt: nod(f) }, [6.6, b(1), -32.5]);
      A('kw1', { expr: f > 408 ? 'grin' : 'smile', look: 0.5, R: arm('hang', 'wave', ramp(f, 410, 420)) }, [-3.6, b(2), -40]); A('ir1', { expr: f > 446 ? 'smirk' : 'neutral', look: 0.5 }, [-5.0, b(3), -43]); break;
    case 'excl': A('worker', { expr: f > 546 ? 'shock' : 'neutral', look: 0.3, R: f > 590 ? 'mouth' : 'hang' }, [-3.6, Q, 4.5], { ground: Q }); A('captain', { expr: f > 546 ? 'shock' : 'neutral', look: -0.3, L: f > 590 ? arm('hang', 'up', ramp(f, 590, 598)) : 'hang' }, [3.6, Q, 5.0], { ground: Q }); break;
    case 'berths': [-40, -22, -6].forEach((x, i) => A(['worker', 'eng', 'oilman'][i], { expr: f > 730 ? (i === 1 ? 'shock' : 'nervous') : 'smile', look: 0.5, walk: f < 716 ? ((f / 16 + i * 0.3) % 1) : undefined, R: i === 0 ? 'hold' : 'hang', propR: i === 0 ? 'wrench' : null }, [x + (f < 716 ? (f - 621) * 0.02 : 1.9), Q, 1.5 + i * 0.6], { ground: Q }));
      A('captain', { expr: f > 750 ? 'shock' : 'grin', look: -0.4, R: f > 750 ? 'mouth' : arm('hang', 'thumb', ramp(f, 690, 700)) }, [4.6, Q, 2.6], { ground: Q }); A('amer', { expr: f > 716 ? 'angry' : 'smile', talk: tk, look: 0.5, R: arm('hang', 'point', ramp(f, 668, 680)), L: 'hip', headTilt: nod(f) }, [1.6, Q, 4.2], { ground: Q }); break;
    case 'turn': { const pu = f > 917 && f < 990 ? 1 : 0;
      A('gov1', { expr: f < 917 ? 'smugsmile' : f < 990 ? 'sly' : 'grin', look: 0.6, R: arm('hang', 'up', pu ? 1 : ramp(f, 905, 917)), L: arm('hang', 'up', pu ? 1 : ramp(f, 905, 917)), headTilt: nod(f, 1), squash: pu ? 0.02 * Math.sin(f * 0.5) : 0 }, [68.95 + (pu ? 0.5 * sm(ramp(f, 917, 985)) : 0), b(1), -6.4]);
      A('gov2', { expr: f < 917 ? 'smirk' : f < 990 ? 'sly' : 'beam', look: f < 990 ? -0.6 : 0.6, R: arm('hang', 'up', pu ? 1 : ramp(f, 908, 917)), L: f > 990 ? arm('hang', 'point', ramp(f, 990, 998)) : arm('hang', 'up', pu ? 1 : ramp(f, 908, 917)), headTilt: nod(f, 2), squash: pu ? 0.02 * Math.sin(f * 0.5 + 1) : 0 }, [71.1 + (pu ? 0.5 * sm(ramp(f, 917, 985)) : 0), b(2), -6.4]);
      A('cit2', { expr: f > 940 ? 'shock' : 'neutral', look: 0.5 }, [65.6, b(3), -3.5]); break; }
    case 'safwan': A('gov1', { expr: 'grin', look: 0.7, R: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.25)) }, [75.5, b(1), -9.5]); A('gov2', { expr: 'beam', look: 0.7, L: 'up' }, [77, b(2), -11.5]);
      A('kw2', { expr: 'grin', look: -0.6, R: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.22 + 1)) }, [70 + 0.64 * 52 - 4.5, b(3), -8 - 0.77 * 52], { flip: true }); break;
    case 'mubarak': { const sh = f > 1166 ? 0.5 + 0.5 * Math.sin(f * 0.5) : 0;
      A('kw1', { expr: f > 1166 ? 'grin' : 'smile', look: 0.7, R: arm('hang', 'point', ramp(f, 1152, 1162) * (0.85 + 0.15 * sh)), L: f > 1224 ? arm('hang', 'up', ramp(f, 1224, 1232)) : 'hip', headTilt: nod(f, 1) }, [299.2, Q + b(1), 8.6], { ground: Q });
      A('cn1', { expr: f > 1166 ? 'grin' : 'smile', look: -0.7, L: arm('hang', 'point', ramp(f, 1156, 1166) * (0.85 + 0.15 * sh)), R: f > 1224 ? arm('hang', 'thumb', ramp(f, 1226, 1234)) : 'hold', propR: f > 1224 ? null : 'briefcase', headTilt: nod(f, 2) }, [300.8, Q + b(2), 8.6], { ground: Q });
      A('cn2', { expr: 'smile', look: -0.5, L: 'hold', propL: 'clipboard' }, [303.4, Q + b(3), 6.6], { ground: Q }); A('kw3', { expr: 'smile', look: 0.5 }, [296.6, Q + b(4), 6.6], { ground: Q }); break; }
    case 'harm': A('amer', { expr: 'angry', talk: tk, look: 0.6, R: arm('hang', 'point', ramp(f, 1296, 1306)), L: 'hip', headTilt: nod(f) }, [-1.5, Q + b(1), 5.0], { ground: Q });
      A('gov1', { expr: f > 1325 ? 'shock' : 'nervous', look: -0.6, R: f > 1325 ? 'mouth' : 'chin', headTilt: Math.sin(f * 0.3) * 2 }, [1.5, Q + b(2), 5.3], { ground: Q }); A('worker', { expr: 'bored', look: -0.4 }, [4.4, Q, 3.4], { ground: Q }); break;
    case 'how': case 'files': { const id = S.id;
      A('iq1', { pose: 'sit', expr: f > 1764 ? 'grin' : 'neutral', look: 0.5, headTilt: nod(f, 1) }, [-1.45, 0, -2.2], { blob: false }); A('iq2', { pose: 'sit', expr: f > 1764 ? 'smile' : 'neutral', look: 0.6, R: 'hold', propR: 'folder', headTilt: nod(f, 3) }, [-1.45, 0, 0], { blob: false });
      A('kw2', { pose: 'sit', expr: f > 1700 && f < 1750 ? 'shock' : 'neutral', look: -0.5, headTilt: nod(f, 5) }, [1.45, 0, -2.2], { blob: false }); A('kw3', { pose: 'sit', expr: 'think', look: -0.6, R: 'chin', headTilt: nod(f, 7) }, [1.45, 0, 0], { blob: false });
      if (id === 'how') { A('amer', { expr: 'smile', look: 0.5, L: 'hip', R: arm('hang', 'wave', ramp(f, 1440, 1452)), headTilt: nod(f) }, [-0.95, b(1), 3.1]); A('kw1', { expr: f > 1420 ? 'think' : 'neutral', look: -0.5, R: f > 1420 ? 'chin' : 'hang', headTilt: nod(f, 2) }, [0.95, b(2), 3.1]); }
      else { A('amer', { expr: f > 1760 ? 'grin' : f > 1694 ? 'stern' : 'smile', talk: tk, look: 0.5, R: f > 1760 ? arm('hang', 'thumb', ramp(f, 1764, 1774)) : arm('hang', 'point', ramp(f, 1536, 1548) * (1 - ramp(f, 1600, 1612))), L: 'hip', headTilt: nod(f) }, [-1.0, b(1), 3.0]);
        A('kw1', { expr: f > 1760 ? 'smile' : f > 1694 ? 'nervous' : 'neutral', look: -0.5, L: arm('hang', 'point', ramp(f, 1606, 1618) * (1 - ramp(f, 1650, 1660))), R: f > 1770 ? arm('hang', 'wave', ramp(f, 1770, 1780)) : 'hang', headTilt: nod(f, 2) }, [1.0, b(2), 3.0]); }
      break; }
  }
  return out;
};
