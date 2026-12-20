// سكّة الوادي — المهندس اللي يخلّي فتحة بين كل سكّتين (71 ثانية، صوت البزاز)
import { M as EM, clamp, lerp, lerp3, ramp, arm, sm, eo, back, pop, mkActors, mkStory, viewTo, turn, q, talkOf } from './sk.js';
import { ENV } from './env.js';
import { CANYON_LIGHT, SUMMER_LIGHT, STATION_LIGHT, WX, EX, RAILY, BRZ } from './canyon.js';
export const FPS = 30, TOTAL = 2140, USE = ['canyon'];
export const CFG = { canyon: { theme: 'mountain' } };
const PI = Math.PI, SC = 1.15, PY = 0.9, JZ = 6, RW = WX - 0.76; // JZ: the joint the story lives at, RW: the west rail
export const SHOTS = [
  { id: 'hook', a: 0, b: 129, set: 'canyon' }, { id: 'race', a: 130, b: 292, set: 'canyon' }, { id: 'prize', a: 293, b: 392, set: 'canyon' }, { id: 'young', a: 393, b: 455, set: 'canyon' },
  { id: 'sees', a: 456, b: 581, set: 'canyon' }, { id: 'purple', a: 582, b: 637, set: 'canyon' }, { id: 'shout', a: 638, b: 679, set: 'canyon' }, { id: 'wont', a: 680, b: 758, set: 'canyon' },
  { id: 'rival', a: 759, b: 855, set: 'canyon' }, { id: 'mirror', a: 856, b: 899, set: 'canyon' }, { id: 'first', a: 900, b: 927, set: 'canyon' }, { id: 'bridge', a: 928, b: 1011, set: 'canyon' },
  { id: 'tik', a: 1012, b: 1095, set: 'canyon' }, { id: 'ride', a: 1096, b: 1139, set: 'canyon' }, { id: 'paper', a: 1140, b: 1206, set: 'station' }, { id: 'leave', a: 1207, b: 1272, set: 'station' },
  { id: 'summer', a: 1273, b: 1366, set: 'canyon' }, { id: 'heat', a: 1367, b: 1449, set: 'canyon' }, { id: 'press', a: 1450, b: 1536, set: 'canyon' }, { id: 'snake', a: 1537, b: 1588, set: 'canyon' },
  { id: 'stop', a: 1589, b: 1678, set: 'canyon' }, { id: 'saif', a: 1679, b: 1704, set: 'canyon' }, { id: 'close', a: 1705, b: 1783, set: 'canyon' }, { id: 'straight', a: 1784, b: 1824, set: 'canyon' },
  { id: 'door', a: 1825, b: 1948, set: 'canyon' }, { id: 'all', a: 1949, b: 2025, set: 'station' }, { id: 'end', a: 2026, b: 2140, set: 'canyon' },
];
const K = (f, pos, look, fov, roll = 0, ease) => ({ f, pos, look, fov, roll, ...(ease ? { ease } : {}) });
const CAMS = {
  hook: [K(0, [1.5, 0.95, 7.3], [-1.0, 0.85, 6.0], 30, -2), K(34, [3.1, 1.6, 9.2], [-1.15, 1.3, 5.7], 37, 1.5, 'easeOut'), K(58, [2.8, 1.55, 8.9], [-1.15, 1.25, 5.7], 36, 2), K(72, [0.3, 1.15, 7.7], [RW, 0.58, JZ], 27, -1, 'easeOut'), K(96, [0.2, 1.1, 7.5], [RW, 0.58, JZ], 26, 0), K(112, [4.6, 7.5, 17], [0.2, 0.4, -14], 40, 2, 'easeOut'), K(129, [4.9, 8.6, 18], [0.2, 0.4, -15], 39, 3)],
  race: [K(130, [-6, 8, 22], [1, 0.5, -16], 44, -2), K(188, [15, 16, 14], [27, -8, -42], 46, 2), K(240, [25, 13, 2], [25, -22, -30], 47, -1), K(292, [25, 5, -16], [25, -60, -24], 52, 3)],
  prize: [K(293, [-3.5, 2.4, -19], [-10.5, 3.0, -34], 44, 2), K(314, [-9.9, 2.5, -22.6], [-10.5, 2.75, -34.6], 37, -1, 'easeOut'), K(392, [-10.9, 2.3, -23.6], [-10.5, 2.7, -34.6], 35, 1.5)],
  young: [K(393, [2.4, 1.7, -12.6], [-5.2, 1.3, -10.6], 34, 2), K(428, [2.0, 1.6, -6.9], [-4.5, 1.35, -7.9], 31, -1), K(455, [1.2, 1.55, -6.6], [-4.3, 1.4, -7.7], 27, 1)],
  sees: [K(456, [1.9, 1.75, 10.8], [-1.9, 1.5, 16], 38, -2), K(500, [2.6, 1.5, 11.6], [-1.7, 1.3, 7.6], 36, 1), K(524, [0.0, 0.98, 7.5], [RW, 0.58, JZ], 25, -1, 'easeOut'), K(548, [-0.1, 0.95, 7.3], [RW, 0.58, JZ], 24, 1), K(562, [0.7, 2.9, 12.5], [-0.5, 0.4, -6], 35, -2, 'easeOut'), K(581, [0.8, 3.2, 13], [-0.5, 0.4, -7], 34, -3)],
  purple: [K(582, [-0.7, 1.95, 10.7], [-1.9, 1.86, 7.0], 27, 1), K(637, [-1.0, 1.95, 9.9], [-1.9, 1.9, 7.0], 22, -2)],
  shout: [K(638, [4.4, 1.9, 6.6], [-2.0, 1.75, 6.2], 36, -2), K(650, [3.7, 1.75, 6.4], [-2.0, 1.9, 6.2], 33, 2, 'easeOut'), K(679, [3.5, 1.75, 6.3], [-2.0, 1.9, 6.2], 32, -1)],
  wont: [K(680, [0.9, 1.8, 9.2], [-2.2, 1.8, 5.5], 29, 2), K(716, [0.6, 1.8, 8.6], [-2.2, 1.82, 5.5], 26, -1), K(730, [1.9, 1.35, 9.4], [-1.3, 0.95, 5.8], 33, 1, 'easeOut'), K(758, [1.7, 1.3, 9.2], [-1.3, 0.95, 5.8], 32, 2)],
  rival: [K(759, [EX - 5.5, 2.4, 33], [EX + 1.2, 3.0, 22], 42, 2), K(796, [EX - 3.6, 1.5, 28.6], [EX + 1.2, 1.2, 22.5], 36, -1), K(806, [EX - 3.4, 1.4, 28.2], [EX + 1.2, 1.1, 22.5], 35, 0), K(855, [EX - 4.4, 1.9, 29.5], [EX + 1.4, 1.6, 22.5], 37, 2)],
  mirror: [K(856, [EX + 0.2, 1.7, 19], [EX + 0.2, 0.3, 4], 34, 3), K(899, [EX - 0.2, 1.4, -2], [EX, 0.5, -18], 32, -3)],
  first: [K(900, [EX + 1.2, 2.2, -30], [EX, 3.1, -46], 42, -2), K(927, [EX + 0.6, 2.3, -33.6], [EX, 3.3, -46], 38, 1.5)],
  bridge: [K(928, [31, -15, -66], [23, 1, BRZ], 46, 4), K(968, [27, 3.4, -80.5], [23.6, 3.7, BRZ], 37, -1), K(1011, [22.2, 3.7, -82.0], [19.0, 3.8, BRZ], 33, 1.5)],
  tik: [K(1012, [-5.2, 1.5, -1.6], [RW, 1.3, -6.6], 38, 2), K(1042, [-4.4, 0.95, -3.2], [RW, 0.95, -6.2], 34, -1, 'easeOut'), K(1095, [-4.2, 0.9, -3.4], [RW, 0.95, -6.2], 32, 1)],
  ride: [K(1096, [-5.2, 3.75, 4.6], [0, 3.6, 1.1], 35, -2), K(1139, [-5.2, 3.75, -9.8], [0, 3.6, -13.3], 34, 2)],
  paper: [K(1140, [0.3, PY + 2.2, 9.2], [0, PY + 2.1, 4.6], 30, -2), K(1172, [0.2, PY + 2.2, 8.9], [0, PY + 2.1, 4.6], 29, 1), K(1186, [1.4, PY + 1.85, 12.2], [0.1, PY + 1.75, 4.4], 35, 2, 'easeOut'), K(1206, [1.6, PY + 1.85, 12.6], [0.1, PY + 1.75, 4.4], 34, 3)],
  leave: [K(1207, [0.9, PY + 1.9, 14.6], [0.2, PY + 2.05, 2], 40, 2), K(1272, [-0.8, PY + 1.85, 13.6], [-0.9, PY + 2.0, 2], 38, -2)],
  summer: [K(1273, [-10.9, 2.5, 13.2], [-12.35, 2.5, 8.2], 31, 2), K(1335, [-11.4, 2.45, 12.4], [-12.35, 2.45, 8.2], 28, -1), K(1346, [-9.6, 2.0, 14.6], [-13.2, 1.9, 8.3], 36, 1, 'easeOut'), K(1366, [-9.4, 2.0, 14.8], [-13.2, 1.9, 8.3], 35, 2)],
  heat: [K(1367, [EX - 4.6, 1.7, -14.6], [EX + 0.7, 1.05, -19.6], 37, 2), K(1449, [EX - 4.0, 1.5, -15.4], [EX + 0.7, 1.0, -19.6], 33, -2)],
  press: [K(1450, [EX - 5.8, 1.7, -17.4], [EX + 0.2, 1.15, -19.6], 37, -2), K(1536, [EX - 5.2, 1.6, -17.8], [EX + 0.2, 1.1, -19.6], 34, 2)],
  snake: [K(1537, [EX - 3.2, 1.5, -11.5], [EX, 0.7, -19], 36, 2), K(1558, [EX + 3.4, 9.5, -0.5], [EX, 0.3, -20], 45, -3, 'easeOut'), K(1588, [EX + 2.6, 11.5, 1.5], [EX, 0.3, -20], 44, -5)],
  stop: [K(1589, [EX - 3.6, 1.5, -10], [EX, 2.3, 8], 42, -2), K(1632, [EX - 3.9, 1.6, -9.4], [EX, 2.4, 6], 40, 1), K(1646, [EX - 5.2, 2.3, -9.5], [EX + 0.2, 1.9, 1.5], 41, 2, 'easeOut'), K(1678, [EX - 5.5, 2.3, -9.9], [EX + 0.2, 1.9, 1.5], 40, 3)],
  saif: [K(1679, [2.6, 1.75, 10.8], [-1.0, 1.5, 6.3], 35, 2), K(1704, [2.2, 1.7, 10.2], [-1.0, 1.5, 6.3], 33, -1)],
  close: [K(1705, [0.0, 0.98, 7.4], [RW, 0.58, JZ], 24, -2), K(1783, [-0.15, 0.92, 7.05], [RW, 0.58, JZ], 21, 2)],
  straight: [K(1784, [2.0, 3.3, 15], [0, 0.6, -10], 37, 2), K(1824, [2.4, 3.9, 16], [0, 0.6, -12], 36, -2)],
  door: [K(1825, [-9.4, 1.75, 14.6], [-13.0, 1.5, 8.4], 38, 2), K(1890, [-10.1, 1.7, 13.6], [-13.4, 1.45, 8.4], 35, -1), K(1948, [-10.4, 1.65, 13.2], [-13.5, 1.4, 8.4], 33, 2)],
  all: [K(1949, [-0.9, PY + 1.9, 14.6], [0, PY + 2.05, 2], 40, -2), K(2025, [0.7, PY + 1.85, 13.2], [1.1, PY + 2.1, 2], 37, 2)],
  end: [K(2026, [2.2, 1.7, 10.2], [-1.3, 1.2, 6.3], 33, 2), K(2070, [1.1, 1.15, 8.6], [-0.95, 0.95, 6.25], 30, -1), K(2100, [1.0, 1.1, 8.4], [-0.95, 0.95, 6.25], 29, 1), K(2114, [1.5, 1.3, 9.0], [-1.0, 1.1, 6.3], 31, -2, 'easeOut'), K(2140, [1.7, 1.3, 9.3], [-1.0, 1.1, 6.3], 30, -3)],
};
const TIKS = [1048, 1064, 1079, 1088];
const KICKS = [{ f: 60, a: 0.02 }, { f: 641, a: 0.05 }, { f: 650, a: 0.04 }, { f: 800, a: 0.04 }, ...TIKS.map((f) => ({ f, a: 0.035 })), { f: 1104, a: 0.03 }, { f: 1118, a: 0.03 }, { f: 1130, a: 0.03 }, { f: 1540, a: 0.06 }, { f: 1548, a: 0.05 }, { f: 1630, a: 0.05 }, { f: 1936, a: 0.04 }, { f: 2120, a: 0.03 }];
const ST = mkStory({ SHOTS, CAMS, KICKS, FOVK: 1.5, dof: { hook: 4, race: 1.5, prize: 2, purple: 6, bridge: 3, tik: 4, close: 5, heat: 5, paper: 3, leave: 2.5, all: 2.5, snake: 1.5, straight: 2, mirror: 4 } });
export const { shotAt } = ST;
// the shadow frustum stays put for the whole shot (a frustum that follows the handheld camera makes every shadow edge crawl)
const SHADOW = {}; for (const S of SHOTS) { const K0 = CAMS[S.id], l = K0[K0.length - 1].look; SHADOW[S.id] = [Math.round(l[0]), 0, Math.round(l[2])]; }
const ORB = { hook: 10, race: 22, prize: 16, young: 14, sees: 12, purple: 9, shout: 0, wont: 12, rival: 16, mirror: 0, first: 18, bridge: 20, tik: 6, ride: 0, paper: 9, leave: 16, summer: 12, heat: 0, press: 4, snake: 16, stop: 12, saif: 10, close: 8, straight: 16, door: 11, all: 16, end: 12 };
const PUSH = { ride: 0, mirror: 0, race: 0.04, bridge: 0.05, heat: 0.04, press: 0.04, shout: 0.05 };
export const camAt = (f) => { const c = ST.camAt(f), S = shotAt(f), k = SHOTS.indexOf(S), t = clamp((f - S.a) / Math.max(1, S.b - S.a)), u = sm(t) - 0.5;
  const a = (ORB[S.id] ?? 12) * u * (k % 2 ? 1 : -1) * PI / 180, pu = 1 - (PUSH[S.id] ?? 0.1) * u, L = c.look, dx = c.pos[0] - L[0], dz = c.pos[2] - L[2];
  c.pos = [L[0] + (dx * Math.cos(a) - dz * Math.sin(a)) * pu, L[1] + (c.pos[1] - L[1]) * pu, L[2] + (dx * Math.sin(a) + dz * Math.cos(a)) * pu]; c.shadowAt = SHADOW[S.id]; return c; };
export const dofAt = (f) => { const d = ST.dofAt(f); d.cinf = Math.min(d.cinf, 6); return d; };
// summer arrives during the thermometer shot and stays
const hx = (a, b, t) => { const pa = parseInt(a.slice(1), 16), pb = parseInt(b.slice(1), 16); return '#' + [16, 8, 0].map((s) => Math.round(lerp((pa >> s) & 255, (pb >> s) & 255, t)).toString(16).padStart(2, '0')).join(''); };
const mixL = (A, B, t) => { const o = {}; for (const k in B) { const a = A[k] ?? B[k], b = B[k]; o[k] = typeof b === 'number' ? lerp(a, b, t) : (typeof b === 'string' && b[0] === '#' && typeof a === 'string' && a[0] === '#') ? hx(a, b, t) : b; } return o; };
const COOL = { ...CANYON_LIGHT, sunDisc: '#000000', sunSize: 0.012 };
const hot = (f) => (f < 1273 ? 0 : sm(ramp(f, 1292, 1338)));
const STATION_HOT = { ...STATION_LIGHT, sun: '#fff0b0', sunI: 2.9, skyHor: '#ffe9b8', fog: '#f0dcb0' };
const MTN = { ground: '#93a07f', fog: '#d4dfe4', skyHor: '#dbeaf4', skyTop: '#3f8fe0' }, MTN_HOT = { ground: '#b7aa86', fog: '#efe3c8', skyHor: '#f8ecd2' };
export const lightFor = (S, f) => { if (S.set === 'station') return { ...(f > 1900 ? STATION_HOT : STATION_LIGHT), ...(f > 1900 ? MTN_HOT : MTN) }; const L = mixL({ ...COOL, ...MTN }, { ...SUMMER_LIGHT, ...MTN_HOT }, hot(f)); if (S.id === 'race' || S.id === 'bridge') { L.fogFar = 520; L.shadowExt = 40; } if (S.id === 'snake' || S.id === 'straight') L.shadowExt = 34; return L; };

// ---------- actors ----------
const talk = talkOf(ENV), deg = (x) => x * 180 / PI;
const face = (p, t) => deg(Math.atan2(t[0] - p[0], t[2] - p[2]));
const seg = (a, b, f0, f1) => { const L = Math.hypot(b[0] - a[0], b[2] - a[2]); return { at: (f) => lerp3(a, b, sm(ramp(f, f0, f1))), d: (f) => L * sm(ramp(f, f0, f1)), h: face(a, b), f0, f1 }; };
const bob = (f, k) => 0.012 * Math.sin(f * 0.11 + k);
// where things are
const SAIF = [-1.6, 0, 6.05], BOSS = [-1.9, 0, 7.0], SAIF2 = [-2.2, 0, 5.4];
const bossIn = seg([-1.9, 0, 16.5], BOSS, 456, 500), bossOut = seg(BOSS, [-7.5, 0, 13.5], 716, 758);
const stZ = (f) => { const P = [[1012, 1.0], [1048, -2.4], [1064, -3.7], [1079, -5.3], [1088, -6.9], [1139, -24]]; for (let i = 0; i < P.length - 1; i++) if (f <= P[i + 1][0]) return lerp(P[i][1], P[i + 1][1], clamp((f - P[i][0]) / (P[i + 1][0] - P[i][0]))); return -24; };
const btX = (f) => (f < 968 ? lerp(50, 13.5, eo(ramp(f, 928, 968))) : lerp(13.5, 8.2, ramp(f, 968, 1011)));
const rtZ = (f) => lerp(58, 5.0, eo(ramp(f, 1589, 1630)));
const crowdL = [['rakba', 3.6, 6.4, 0], ['usta', 4.6, 5.2, 9], ['hammal', 3.0, 4.0, 17], ['pass2', 4.8, 3.0, 4], ['pass3', 3.4, 2.0, 13], ['pass1', 4.2, 1.0, 22], ['pass4', 2.6, 7.4, 26]];
export const actorsAt = (f, T) => {
  const S = shotAt(f), [out, A] = mkActors(T, f), cp = camAt(f).pos, tk = talk(f);
  const P_ = (who, pos, o = {}, e = {}) => A(who, o, pos, { s: SC, ...e });
  const st = (who, pos, h, o = {}, e = {}) => P_(who, pos, { view: viewTo(cp, pos, h), ...o }, e);
  const toCam = (p) => face(p, cp);
  const walkOn = (who, sg, o = {}, e = {}, hEnd = null) => { const p = sg.at(f), mv = f > sg.f0 && f < sg.f1, h = mv || hEnd == null ? sg.h : turn(sg.h, hEnd, (f - sg.f1) / 9), d = sg.d(f);
    if (mv) P_(who, [p[0], p[1] + 0.03 * Math.abs(Math.sin(d / 0.62 * PI)), p[2]], { view: viewTo(cp, p, h), walk: q((d / 0.62) % 1), L: 'swing', R: 'swing', lean: 3, ...(o.mv || {}) }, e); else P_(who, p, { view: viewTo(cp, p, h), ...(o.st || {}) }, e); };
  switch (S.id) {
    case 'hook': { const sw = Math.sin(f * 0.9), cut = f < 60; st('saif', [SAIF[0], bob(f, 1), SAIF[2]], turn(80, toCam(SAIF), ramp(f, 60, 72)), { expr: f < 60 ? 'stern' : f < 100 ? 'smugsmile' : 'grin', L: cut ? 'fwd' : arm('fwd', 'hip', ramp(f, 60, 70)), R: cut ? 'fwd' : arm('fwd', 'thumb', ramp(f, 62, 72)), lean: cut ? 12 + 2 * sw : 2, squash: cut ? q(0.012 * sw, 3) : 0, headTilt: cut ? 4 : -3 });
      if (f > 96) { st('usta', [-3.4, bob(f, 2), -3.5], 20, { expr: 'shock', L: 'hip', R: arm('hang', 'point', ramp(f, 100, 110)) }); st('hammal', [-2.9, bob(f, 3), -15], 10, { expr: 'think', R: 'chin' }); } break; }
    case 'race': { // two crews, one on each rim
      const w1 = seg([-2.6, 0, 6], [-2.4, 0, -18], 130, 292), w2 = seg([-3.4, 0, -22], [-2.2, 0, -6], 130, 292), e1 = seg([EX + 2.4, 0, 14], [EX + 2.2, 0, -16], 130, 292), e2 = seg([EX + 3.2, 0, -26], [EX + 2.4, 0, -4], 130, 292);
      walkOn('usta', w1, { mv: { expr: 'stern', R: 'hold', propR: 'wrench' } }); walkOn('hammal', w2, { mv: { expr: 'grin' } }); st('saif', [-1.9, bob(f, 1), -10], 150, { expr: 'smile', L: 'hold', propL: 'clipboard', R: arm('hang', 'point', 0.5 + 0.5 * Math.sin(f * 0.1)) }); st('abujasim', [-3.6, bob(f, 4), 0], 170, { expr: 'stern', L: 'hip', R: arm('hip', 'wave', 0.5 + 0.5 * Math.sin(f * 0.16)) });
      walkOn('nazim', e1, { mv: { expr: 'stern' } }); walkOn('rcrew1', e2, { mv: { expr: 'smile' } }); st('ghani', [EX + 3.4, bob(f, 5), 4], -150, { expr: 'smugsmile', L: 'hip', R: 'hold', propR: 'cigar' }); st('rcrew2', [EX + 2.6, bob(f, 6), -30], -30, { expr: 'grin', R: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.2)) }); break; }
    case 'prize': { const g1 = [-11.9, 0, -30.6], g2 = [-9.0, 0, -30.4], w = [-9.2, 0.6, -32.5], gl = sm(ramp(f, 346, 358));
      st('wazir', [w[0], w[1] + bob(f, 1), w[2]], toCam(w), { expr: f < 330 ? 'smile' : 'grin', L: arm('hang', 'point', ramp(f, 300, 312)), R: 'hold', propR: 'scroll', headTilt: 2 * Math.sin(f * 0.12) }, { ground: 0.6 });
      st('ghani', [g1[0], bob(f, 2), g1[2]], turn(face(g1, [-10.5, 0, -34]) + 40, face(g1, g2), gl), { expr: gl > 0.5 ? 'sly' : 'beam', L: 'hip', R: arm('hang', 'wave', ramp(f, 320, 330) * (1 - gl)) });
      st('abujasim', [g2[0], bob(f, 3), g2[2]], turn(face(g2, [-10.5, 0, -34]) - 40, face(g2, g1), gl), { expr: gl > 0.5 ? 'stern' : 'grin', R: 'hip', L: arm('hang', 'wave', ramp(f, 326, 336) * (1 - gl)) });
      st('nazim', [-12.9, bob(f, 4), -28.6], 150, { expr: 'smile' }, { s: 1.05 }); st('saif', [-8.0, bob(f, 5), -28.4], -150, { expr: 'smile', L: 'hold', propL: 'clipboard' }, { s: 1.05 }); break; }
    case 'young': { const sx = -4.25; [['usta', -9.0, 'laugh'], ['hammal', -10.1, 'smirk'], ['crew3', -11.2, 'laugh']].forEach(([w, z, e], i) => P_(w, [sx, 0.02, z], { pose: 'sit', expr: f > 428 ? e : 'bored', look: -0.5, L: i === 0 ? 'hold' : 'hang', propL: i === 0 ? 'istikan' : undefined, R: i === 2 && f > 430 ? arm('hang', 'point', ramp(f, 430, 438)) : 'hang', headTilt: q(2 * Math.sin(f * 0.15 + i), 1) }));
      const p = [-3.9, 0, -7.5]; st('saif', [p[0], bob(f, 1), p[2]], toCam(p) - 12, { expr: f > 432 ? 'beam' : 'smile', L: 'hold', propL: 'clipboard', R: arm('hang', 'wave', sm(ramp(f, 432, 442))), headTilt: 3 * Math.sin(f * 0.2) }, { s: 0.98 }); break; }
    case 'sees': { walkOn('abujasim', bossIn, { mv: { expr: 'smile' }, st: { expr: f < 512 ? 'think' : f < 548 ? 'shock' : 'angry', L: arm('hang', 'fwd', sm(ramp(f, 502, 514))), R: 'hip', lean: 10 * sm(ramp(f, 502, 516)), headTilt: 5 } }, {}, 78);
      st('saif', [SAIF2[0], bob(f, 2), SAIF2[2]], 15, { expr: 'smile', L: 'hold', propL: 'wrench', R: 'hip' }); if (f > 556) st('usta', [-3.2, bob(f, 3), -5.5], 20, { expr: 'nervous', R: 'mouth' }); break; }
    case 'purple': { const k = sm(ramp(f, 588, 614)); st('abujasim', [BOSS[0] + 0.012 * Math.sin(f * 2.1) * k, 0, BOSS[2]], toCam(BOSS), { expr: 'angry', L: arm('hang', 'hip', k), R: arm('hang', 'hip', k), headTilt: q(1.5 * Math.sin(f * 1.7) * k, 1), squash: q(0.01 * Math.sin(f * 1.3) * k, 3) }, { tint: hx('#ffffff', '#b06be6', k) });
      st('saif', [-3.1, bob(f, 2), 4.4], 20, { expr: f > 606 ? 'nervous' : 'smile', L: 'hold', propL: 'wrench' }); break; }
    case 'shout': { const j = Math.abs(Math.sin(f * 0.8)) * 0.06; st('abujasim', [BOSS[0], j, BOSS[2]], toCam(BOSS) + 35, { expr: 'angry', talk: tk || 0.4, L: arm('hip', 'wave', 0.5 + 0.5 * Math.sin(f * 0.9)), R: arm('wave', 'point', 0.5 + 0.5 * Math.sin(f * 0.9 + 1)), lean: 6, headTilt: 3 * Math.sin(f * 0.9) }, { tint: '#b06be6' });
      st('saif', [SAIF2[0], bob(f, 2), SAIF2[2]], face(SAIF2, BOSS) - 20, { expr: f < 656 ? 'shock' : 'bored', L: arm('hang', 'cross', ramp(f, 656, 666)), R: arm('hang', 'cross', ramp(f, 656, 666)), lean: -3 }); st('usta', [-4.4, bob(f, 3), 2.2], 25, { expr: 'shock', R: 'mouth' }); break; }
    case 'wont': { const sh = f < 716 ? 5 * Math.sin(f * 0.55) : 0; st('saif', [SAIF2[0], bob(f, 2), SAIF2[2]], toCam(SAIF2) + sh * 2, { expr: f < 716 ? 'stern' : 'smugsmile', L: f < 722 ? 'cross' : arm('cross', 'hip', ramp(f, 722, 730)), R: f < 722 ? 'cross' : arm('cross', 'thumb', ramp(f, 724, 734)), headTilt: q(sh, 1) });
      walkOn('abujasim', bossOut, { mv: { expr: 'angry', run: 0.3, lean: 8 }, st: { expr: 'angry', L: 'hip', R: 'hip' } }, { tint: hx('#b06be6', '#e9c4ff', ramp(f, 700, 758)) }, f < 716 ? face(BOSS, SAIF2) + 40 : null); break; }
    case 'rival': { const n = [EX + 2.4, 0, 23.0], g = [EX + 3.9, 0, 24.6]; st('nazim', [n[0], bob(f, 1), n[2]], toCam(n) + 20, { expr: f > 800 ? 'grin' : 'stern', L: arm('wave', 'point', 0.5 + 0.5 * Math.sin(f * 0.25)), R: f > 802 ? arm('hang', 'thumb', ramp(f, 802, 812)) : 'hip' });
      st('ghani', [g[0], bob(f, 2), g[2]], toCam(g) + 15, { expr: 'smugsmile', L: 'hip', R: 'hold', propR: 'cigar', headTilt: 2 }); st('rcrew1', [EX - 1.6, bob(f, 3), 19.6], 60, { expr: 'stern', L: 'fwd', R: 'fwd', lean: 6 }); st('rcrew2', [EX + 2.2, bob(f, 4), 19.4], -70, { expr: f > 800 ? 'grin' : 'think', L: 'fwd', R: 'fwd', lean: -6 }); break; }
    case 'mirror': { st('nazim', [EX + 2.6, bob(f, 1), 6], -90, { expr: 'grin', L: 'hip', R: 'thumb' }); st('rcrew1', [EX + 2.8, bob(f, 2), -6], -80, { expr: 'smile', R: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.3)) }); st('ghani', [EX + 3.0, bob(f, 3), -15], -70, { expr: 'beam', L: 'hip', R: 'hold', propR: 'cigar' }); break; }
    case 'first': { const g = [EX - 1.3, 0, -43.4], n = [EX + 1.6, 0, -43.8], j = Math.abs(Math.sin(f * 0.5)) * 0.1; st('ghani', [g[0], j, g[2]], toCam(g), { expr: 'beam', L: 'wave', R: arm('wave', 'thumb', 0.5 + 0.5 * Math.sin(f * 0.5)) }); st('nazim', [n[0], bob(f, 2), n[2]], toCam(n) - 10, { expr: 'grin', L: 'thumb', R: 'hip' });
      st('rcrew1', [EX - 3.4, bob(f, 3), -42], 30, { expr: 'laugh', R: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.6)) }, { s: 1.05 }); st('rcrew2', [EX + 3.5, bob(f, 4), -42.3], -30, { expr: 'beam', L: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.6 + 1)) }, { s: 1.05 }); break; }
    case 'bridge': { const x = btX(f) + 10.7, y = RAILY + 1.45, e = { blob: false, shadow: false }; P_('ghani', [x - 0.85, y, BRZ + 0.3], { expr: f % 70 < 50 ? 'smugsmile' : 'smile', R: 'hold', propR: 'istikan', L: 'hang', look: 0.3 }, { s: 1.0, ...e }); P_('rakba', [x + 1.0, y, BRZ + 0.3], { expr: 'sleepy', headTilt: q(4 + 1.5 * Math.sin(f * 0.06), 1) }, { s: 0.98, ...e });
      P_('pass1', [x + 7.7 - 0.6, y, BRZ + 0.3], { expr: 'smile', L: 'hold', propL: 'book' }, { s: 1.0, ...e }); P_('pass2', [x + 7.7 + 1.1, y, BRZ + 0.3], { expr: 'sleepy' }, { s: 0.98, ...e }); break; }
    case 'tik': { st('saif', [-3.3, bob(f, 1), -9.6], 40, { expr: 'smile', L: 'hip', R: arm('hang', 'wave', ramp(f, 1014, 1026)) }, { s: 1.05 }); break; }
    case 'ride': { const z = stZ(f) + 10.7, y = RAILY + 1.45, hop = (k) => Math.max(0, Math.sin((f + k) * 0.75)) * 0.09; [['usta', -1.9, 'shock', 0], ['rakba', -0.2, 'nervous', 3], ['hammal', 1.6, 'shock', 5]].forEach(([w, dz, e, k]) => P_(w, [WX - 0.35, y + hop(k), z + dz], { expr: f % 12 < 6 ? e : 'nervous', L: w === 'usta' ? 'hold' : 'hang', propL: w === 'usta' ? 'istikan' : undefined, R: w === 'hammal' ? 'mouth' : 'hang', headTilt: q(5 * Math.sin((f + k) * 0.75), 1), squash: q(0.02 * Math.sin((f + k) * 0.75), 3) }, { s: 1.0, blob: false, shadow: false })); break; }
    case 'paper': { const k = [0, PY, 4.0]; P_('jaridi', [k[0], PY + Math.abs(Math.sin(f * 0.35)) * 0.05, k[2]], { expr: f % 30 < 18 ? 'laugh' : 'beam', L: 'holdUp', R: 'holdUp', talk: f % 10 < 5 ? 0.6 : 0 }, { ground: PY, s: 1.25 });
      if (f > 1176) { st('hammal', [-2.5, PY + bob(f, 1), 3.4], 35, { expr: 'laugh', R: arm('hang', 'point', ramp(f, 1180, 1190)) }, { ground: PY }); st('rakba', [-3.7, PY + bob(f, 2), 4.6], 40, { expr: 'laugh', R: 'mouth' }, { ground: PY }); st('abujasim', [2.6, PY + bob(f, 3), 3.6], -30, { expr: 'angry', R: 'mouth', L: 'hip' }, { ground: PY }); st('saif', [3.9, PY + bob(f, 4), 4.8], -40, { expr: 'nervous', L: 'chin' }, { ground: PY }); } break; }
    case 'leave': { crowdL.forEach(([w, x, z, d], i) => { const sg = seg([x, PY, z], [-5.4 - (i % 3) * 0.35, PY, z - 1.5], 1207 + d - 40, 1207 + d + 90); walkOn(w, sg, { mv: { expr: i % 2 ? 'smile' : 'grin' }, st: { expr: 'smile' } }, { ground: PY, s: 1.08 }); });
      st('saif', [3.3, PY + bob(f, 1), 8.2], -40, { expr: 'nervous', L: 'chin' }, { ground: PY }); st('abujasim', [4.4, PY + bob(f, 2), 7.0], -50, { expr: f > 1240 ? 'angry' : 'shock', L: 'hip', R: arm('hang', 'wave', ramp(f, 1240, 1250)) }, { ground: PY }); st('ghani', [-3.9, PY + bob(f, 3), 8.2], 40, { expr: 'beam', L: 'wave', R: 'hip' }, { ground: PY }); P_('jaridi', [0.4, PY, 8.8], { expr: 'grin', R: 'holdUp', propR: 'paper' }, { ground: PY }); break; }
    case 'summer': { const h = [-13.9, 0, 10.0]; if (f > 1318) st('hammal', [h[0], bob(f, 1), h[2]], 30, { expr: f > 1344 ? 'shock' : 'nervous', R: arm('hang', 'mouth', ramp(f, 1322, 1332)), headTilt: 3 }); if (f > 1340) st('saif', [-12.0, bob(f, 2), 10.6], -35, { expr: 'think', R: 'chin', L: 'hip' }); break; }
    case 'heat': { const n = [EX + 1.9, 0, -19.0]; st('nazim', [n[0], bob(f, 1), n[2]], toCam(n) + 15, { expr: f > 1410 ? 'nervous' : 'bored', R: arm('hang', 'mouth', ramp(f, 1400, 1412)), L: 'hip', headTilt: 3 }); break; }
    case 'press': { const n = [EX + 2.0, 0, -20.8], g = [EX + 2.5, 0, -18.3], gi = seg([EX + 9, 0, -14], g, 1450, 1490); st('nazim', [n[0], bob(f, 1) + (f > 1490 ? Math.abs(Math.sin(f * 0.6)) * 0.05 : 0), n[2]], toCam(n) + 20, { expr: f > 1486 ? 'shock' : 'nervous', L: f > 1486 ? 'wave' : 'hip', R: f > 1486 ? 'wave' : 'mouth' });
      walkOn('ghani', gi, { mv: { expr: 'stern', run: 0.4, lean: 6 }, st: { expr: f > 1500 ? 'shock' : 'nervous', L: 'hip', R: arm('hang', 'point', ramp(f, 1494, 1504)) } }, {}, face(g, [EX, 0, -19]) + 15); break; }
    case 'snake': { const j = (k) => Math.abs(Math.sin((f + k) * 0.5)) * 0.14; st('nazim', [EX - 3.6, j(0), -22.4], 60, { expr: 'shock', L: 'wave', R: 'wave' }); st('ghani', [EX - 4.9, j(4), -17.2], 70, { expr: 'shock', L: 'wave', R: 'mouth' }); st('rcrew1', [EX + 3.4, j(7), -12], -80, { expr: 'shock', R: 'mouth' }); st('rcrew2', [EX + 3.7, j(2), -27], -70, { expr: 'shock', L: 'wave', R: 'wave' }); break; }
    case 'stop': { const z = rtZ(f), y = RAILY + 1.45, sh = f > 1600 && f < 1640 ? 0.03 * Math.sin(f * 2) : 0, e = { blob: false, shadow: false }; P_('pass1', [EX - 0.35, y, z + 10.7 - 1.0 + sh], { expr: f < 1634 ? 'shock' : 'angry', L: 'wave', R: 'wave' }, { s: 1.0, ...e }); P_('pass2', [EX - 0.35, y, z + 10.7 + 0.9 + sh], { expr: f < 1634 ? 'shock' : 'angry', R: 'mouth' }, { s: 0.98, ...e });
      st('nazim', [EX + 2.9, bob(f, 1), -3.0], 10, { expr: 'nervous', L: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.5)), R: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.5 + 2)) });
      if (f > 1640) { const g = [EX - 2.6, 0, 0.6]; st('ghani', [g[0], bob(f, 2), g[2]], toCam(g) + 10, { expr: 'nervous', L: 'mouth', R: 'hip', headTilt: 4 }); st('pass3', [EX - 3.9, bob(f, 3), 3.4], -140, { expr: 'angry', L: arm('hip', 'wave', 0.5 + 0.5 * Math.sin(f * 0.7)), R: 'point' }, { s: 1.05 }); } break; }
    case 'saif': case 'close': { st('saif', [SAIF[0], bob(f, 1), SAIF[2]], toCam(SAIF) + 10, { expr: f < 1740 ? 'smile' : 'smugsmile', R: 'hold', propR: 'istikan', L: 'hip', headTilt: 2 * Math.sin(f * 0.08) }); st('usta', [-3.4, bob(f, 2), 3.2], 30, { expr: 'think', R: 'chin' }); break; }
    case 'straight': { st('saif', [-2.3, bob(f, 1), 9.2], 150, { expr: 'beam', L: 'hip', R: arm('hang', 'thumb', ramp(f, 1790, 1800)) }); st('usta', [-3.5, bob(f, 2), 4.5], 120, { expr: 'grin', R: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.4)) }); st('hammal', [-3.0, bob(f, 3), -4], 110, { expr: 'laugh', L: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.4 + 1)) }); break; }
    case 'door': { const d = [-13.7, 0, 8.3], m = [-12.7, 0, 9.45], pull = f > 1900, fall = sm(ramp(f, 1934, 1944)); const s = [-14.7, 0, 9.3];
      st('hammal', [m[0] + fall * 0.9, pull ? Math.abs(Math.sin(f * 0.7)) * 0.03 * (1 - fall) : bob(f, 1), m[2] + fall * 0.6], face(m, d) + 25, { expr: fall > 0.5 ? 'shock' : pull ? 'angry' : f > 1870 ? 'think' : 'smile', L: f > 1862 ? 'fwd' : 'hang', R: f > 1862 ? 'fwd' : 'hang', lean: pull ? -8 - 4 * Math.sin(f * 0.7) - fall * 30 : 3, squash: pull ? q(0.015 * Math.sin(f * 0.7), 3) : 0 });
      st('saif', [s[0], bob(f, 2), s[2]], turn(toCam(s), face(s, d) + 30, ramp(f, 1846, 1860)), { expr: f > 1934 ? 'laugh' : 'smile', L: arm('hang', 'point', sm(ramp(f, 1838, 1852))), R: 'hip' }); break; }
    case 'all': { crowdL.forEach(([w, x, z, d], i) => { const sg = seg([-x, PY, z], [5.3 + (i % 3) * 0.3, PY, z - 1.5], 1949 + d - 40, 1949 + d + 88); walkOn(w, sg, { mv: { expr: i % 2 ? 'beam' : 'grin' }, st: { expr: 'beam' } }, { ground: PY, s: 1.08 }); });
      const p = [2.9, PY, 8.6]; st('saif', [p[0], PY + Math.abs(Math.sin(f * 0.3)) * 0.05, p[2]], toCam(p) - 10, { expr: 'beam', L: 'wave', R: 'thumb' }, { ground: PY }); st('ghani', [-3.6, PY + bob(f, 2), 8.4], 40, { expr: 'nervous', R: 'mouth', L: 'hip' }, { ground: PY }); P_('jaridi', [0.2, PY + Math.abs(Math.sin(f * 0.4)) * 0.06, 9.4], { expr: 'laugh', L: 'wave', R: 'wave' }, { ground: PY });
      [-19.3, -11.6, -3.9].forEach((cz, i) => P_(['pass2', 'pass3', 'pass5'][i], [9.3 - 0.35, RAILY + 1.45, cz + (i - 1) * 0.6], { expr: 'beam', R: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.5 + i)) }, { s: 1.0, blob: false, shadow: false })); break; }
    case 'end': { const w = f > 2104, b = [-1.3, -0.36, 6.2]; P_('abujasim', [b[0], b[1] + bob(f, 1), b[2]], { pose: 'sit', expr: w ? (f % 40 < 30 ? 'wink' : 'grin') : f > 2076 ? 'smile' : 'think', look: w ? 0 : 0.6, L: w ? arm('point', 'thumb', ramp(f, 2104, 2112)) : arm('hang', 'point', sm(ramp(f, 2040, 2056))), R: 'hang', headTilt: w ? -3 : q(5 + 2 * Math.sin(f * 0.25), 1) });
      const s = [-3.7, 0, 5.2]; st('saif', [s[0], bob(f, 2), s[2]], toCam(s) + 15, { expr: f > 2080 ? 'smugsmile' : 'smile', L: 'cross', R: 'cross', headTilt: 2 * Math.sin(f * 0.07) }); if (f > 2040) st('usta', [-5.2, bob(f, 3), 3.0], 30, { expr: 'laugh', R: 'mouth' }, { s: 1.05 }); break; }
  }
  return out;
};

// ---------- world ----------
const spray = (list, f, f0, o, n, sp, life = 12, grav = 0.012) => list.forEach((s, i) => { if (i >= n) return; const t = ((f - f0 + i * (life / n)) % life), a = i * 2.4 + Math.floor((f - f0 + i * (life / n)) / life) * 1.7; s.visible = f >= f0; s.scale.set(1, 1, 1); s.position.set(o[0] + Math.cos(a) * sp * t * 0.06, o[1] + t * 0.05 * (0.6 + (i % 3) * 0.4) - grav * t * t, o[2] + Math.sin(a) * sp * t * 0.06); s.rotation.set(a, a * 2, 0); });
const rise = (list, f, f0, o, n, sp = 0.5, life = 26, k = 1) => list.forEach((s, i) => { if (i >= n) return; const t = ((f - f0 + i * (life / n)) % life) / life; s.visible = f >= f0; s.position.set(o[0] + Math.sin(i * 2.3) * sp * (0.4 + t), o[1] + t * 1.1, o[2] + Math.cos(i * 1.7) * 0.2); s.scale.setScalar((0.5 + t * 1.3) * k); });
const puff = (list, f, f0, o, n = 5, sp = 1) => list.forEach((s, i) => { if (i >= n) return; const t = (f - f0) / 16; s.visible = t > 0 && t < 1; if (!s.visible) return; const a = i / n * PI * 2; s.position.set(o[0] + Math.cos(a) * sp * eo(t), o[1] + 0.2 + t * 0.4, o[2] + Math.sin(a) * sp * 0.6 * eo(t)); s.scale.setScalar((0.6 + t) * (1 - t * 0.5)); });
export const animate = (f, SETS) => {
  const S = shotAt(f);
  if (S.set === 'station') { const { H, anim } = SETS.station; anim(f); H.rt.run(0, f, 0.25); H.st.run(0, f, 0.25);
    if (S.id === 'paper') { H.paper.visible = true; H.paper.position.set(0.02 * Math.sin(f * 0.3), PY + 2.78 + Math.abs(Math.sin(f * 0.35)) * 0.05, 4.45); H.paper.rotation.set(-0.06, 0, 0.03 * Math.sin(f * 0.25)); }
    if (S.id === 'all') { H.hearts.forEach((s, i) => { const t = ((f * 0.02 + i / 8) % 1); s.visible = true; s.position.set(3.0 + Math.sin(i * 2.2 + f * 0.05) * 1.6, PY + 4.2 + t * 1.6, 5.1 + Math.cos(i) * 0.2); s.scale.setScalar(0.6 + Math.sin(t * PI) * 0.9); }); H.sgnT.rotation.z = Math.sin(f * 0.2) * 0.03; H.sgnT.scale.setScalar(1 + 0.05 * Math.sin(f * 0.3)); } else { H.sgnT.rotation.z = 0; H.sgnT.scale.setScalar(1); }
    H.sgnQ.scale.setScalar(S.id === 'leave' ? 1 + 0.05 * Math.sin(f * 0.3) : 1);
    return; }
  const { H, anim } = SETS.canyon; anim(f);
  // parked defaults
  H.st.g.position.set(WX, RAILY, -150); H.st.run(0, f, 0.3); H.rt.g.position.set(EX, RAILY, 64); H.rt.run(0, f, 0.3); H.bt.g.position.set(70, RAILY, BRZ); H.bt.run(0, f, 0);
  H.jib.rotation.y = 0; H.hang.position.set(-3.84, -5 + 0.15 * Math.sin(f * 0.05), 0); H.hang.rotation.y = 0; H.cable.position.x = -3.84; H.cable.scale.y = -H.hang.position.y - 0.2; H.block.rotation.y = PI;
  H.arrows.forEach((a) => { a.scale.set(1, 1, 1); a.rotation.y = 0; });
  if (hot(f) > 0.5) { H.calA.visible = false; H.calB.visible = true; H.mercury.scale.y = 1.12; H.heat(0.25); }
  if (f >= 1537) { H.buckle(1); H.heat(0.75); } H.ribbon.visible = f < 912;
  if (f >= 1705) H.setGap(0.025);
  switch (S.id) {
    case 'hook': { const cut = f < 60; H.setGap(lerp(0.02, 0.16, sm(ramp(f, 14, 58)))); H.saw.visible = f < 78; H.saw.rotation.set(0, PI / 2, cut ? 0 : -0.5 * ramp(f, 60, 70)); H.saw.position.set(RW + (cut ? 0.2 * Math.sin(f * 0.9) : -0.3 * ramp(f, 60, 76)), 0.74 - (cut ? 0.1 * ramp(f, 0, 58) : -0.9 * eo(ramp(f, 60, 76))), JZ);
      if (cut) spray(H.sparks, f, 0, [RW, 0.66, JZ], 10, 1.2); H.st.g.position.z = lerp(-190, -70, ramp(f, 0, 129)); H.st.run(f * 0.9, f, 1); if (f >= 60 && f < 78) puff(H.dust, f, 60, [RW, 0.5, JZ], 5, 0.5); break; }
    case 'race': { H.rt.g.position.z = lerp(120, 44, ramp(f, 130, 292)); H.rt.run(f * 0.5, f, 0.8); H.st.g.position.z = lerp(140, 52, ramp(f, 130, 292)); H.st.run(f * 0.5, f, 0.8); H.jib.rotation.y = 0.3 * Math.sin(f * 0.02); H.hang.position.y = -5 + 2 * Math.sin(f * 0.04); H.cable.scale.y = -H.hang.position.y - 0.2;
      const t = ramp(f, 246, 292); H.stone.visible = f > 246; H.stone.position.set(7.4 + t * 6, 1.2 * Math.sin(t * 2) - 62 * t * t, -24 - t * 3); H.stone.rotation.set(f * 0.3, f * 0.2, 0); break; }
    case 'prize': { H.coins.forEach((c, i) => { const t = ((f * 0.035 + i / 14) % 1), a = i * 2.4, sd = i % 2 ? 1 : -1; c.visible = true; c.position.set(sd * 2.2 + Math.cos(a) * 0.7 * t, 1.2 + 2.4 * t - 2.6 * t * t, 0.9 + Math.sin(a) * 0.4 * t); c.rotation.set(f * 0.4 + i, 0, f * 0.3); }); H.contract.rotation.z = 0.05 * Math.sin(f * 0.12); H.contract.position.y = 2.25 + 0.05 * Math.sin(f * 0.1); break; }
    case 'sees': case 'purple': case 'shout': case 'wont': { H.feeler.visible = f > 518; H.feeler.position.set(RW + 0.02, 0.62 + 0.3 * (1 - back(ramp(f, 518, 528))), JZ); H.feeler.rotation.set(0, 0, 0.08);
      if (S.id === 'purple') rise(H.steam, f, 596, [BOSS[0], 2.3, BOSS[2] - 0.1], 6, 0.75, 26, 0.5); if (S.id === 'shout') { H.marks[2].visible = false; rise(H.steam, f, 0, [BOSS[0], 2.4, BOSS[2]], 6, 0.6, 26, 0.6); H.shout.visible = f >= 641; const k = pop(f, 641, 8); H.shout.scale.setScalar(Math.max(0.001, k) * (1 + 0.04 * Math.sin(f * 0.9))); H.shout.position.set(-1.9, 3.55, 6.2); H.shout.rotation.set(0, PI / 2, 0.06 * Math.sin(f * 0.8)); }
      if (S.id === 'wont') { const p = bossOut.at(f); rise(H.steam, f, 0, [p[0], 2.4, p[2]], 4, 0.4); } break; }
    case 'rival': { const y = lerp(-3.6, -8.62, sm(ramp(f, 766, 800))); H.hang.position.set(-3.84, y + (f < 800 ? 0.05 * Math.sin(f * 0.3) : 0), 0); H.hang.rotation.y = f < 800 ? 0.12 * Math.sin(f * 0.11) * (1 - ramp(f, 780, 800)) : 0; H.cable.scale.y = -y - 0.2; puff(H.dust, f, 800, [EX + 0.76, 0.4, 22], 7, 1.6); if (f >= 800 && f < 812) spray(H.sparks, f, 800, [EX + 0.76, 0.7, 25], 8, 1.4); H.rt.g.position.z = 70; break; }
    case 'mirror': { const z = lerp(16, -18, ramp(f, 856, 899)); [[0.76, 0, 14], [-0.76, 3, 10]].forEach(([dx, dz, len], i) => { const g = H.sparks[i]; g.visible = true; g.position.set(EX + dx, 0.62, z + dz); g.rotation.set(0, 0, 0); g.scale.set(1.6, 0.4, len); }); break; }
    case 'first': { if (f >= 912) spray(H.sparks, f, 912, [EX, 3.2, -45.4], 12, 3, 22, 0.006); H.spike.rotation.y = f * 0.1; break; }
    case 'bridge': { const x = btX(f); H.bt.g.position.set(x, RAILY, BRZ); H.bt.run(50 - x, f, 0.6); break; }
    case 'tik': case 'ride': { const z = stZ(f); let bump = 0; const hits = S.id === 'tik' ? TIKS : [1104, 1111, 1118, 1124, 1130, 1136]; hits.forEach((t) => { const d = f - t; if (d >= 0 && d < 5) bump = 0.05 * (1 - d / 5); }); H.st.g.position.set(WX, RAILY + bump, z); H.st.run(1 - z, f, 0.9); H.setGap(0.2);
      if (S.id === 'tik') { TIKS.forEach((t, i) => { const s = H.tik[i], d = f - t; s.visible = d >= 0 && d < 16; if (!s.visible) return; s.scale.setScalar(Math.max(0.001, back(clamp(d / 5))) * (d > 12 ? (16 - d) / 4 : 1) * 0.62); s.position.set(RW - 0.25 + (i % 2 ? 0.75 : -0.55), 1.55 + (i % 2) * 0.28 + d * 0.012, -6.0 + (i % 2 ? 0.2 : -0.1)); s.rotation.set(0, -PI / 2 + 0.5, (i % 2 ? -1 : 1) * 0.14); }); TIKS.forEach((t) => { if (f >= t && f < t + 8) spray(H.sparks, f, t, [RW, 0.68, -6], 6, 1.0, 8); }); } break; }
    case 'summer': { const fl = ramp(f, 1296, 1312); H.calA.visible = fl < 0.5; H.calB.visible = fl >= 0.5; H.cal.rotation.x = Math.sin(fl * PI) * -1.2; H.cal.scale.setScalar(1 + 0.25 * Math.sin(fl * PI)); H.mercury.scale.y = lerp(0.45, 1.12, sm(ramp(f, 1300, 1342))) + (f > 1342 ? 0.02 * Math.sin(f * 0.8) : 0); H.thermo.rotation.z = f > 1338 ? 0.03 * Math.sin(f * 1.2) : 0;
      if (f > 1322) H.drops.forEach((d, i) => { const t = ((f * 0.04 + i / 5) % 1); d.visible = i < 3; d.position.set(-13.9 + (i - 1) * 0.28, 2.15 - t * 0.7, 10.15); }); H.heat(0.25 * hot(f)); break; }
    case 'heat': { const k = sm(ramp(f, 1367, 1440)); H.heat(0.25 + 0.6 * k); rise(H.steam, f, 1380, [EX - 0.76, 0.75, -19.5], 6, 0.5, 34, 0.28); H.arrows.forEach((a) => { a.visible = f > 1412; const s = a.userData.s, o = 0.14 + 0.2 * sm(ramp(f, 1412, 1440)); a.position.set(EX - 0.76, 0.86, -19.5 + s * o); a.rotation.y = PI; a.scale.setScalar(0.3); });
      H.drops.forEach((d, i) => { const t = ((f * 0.04 + i / 5) % 1); d.visible = f > 1400 && i < 3; d.position.set(EX + 1.75, 2.15 - t * 0.7, -19.0 + (i - 1) * 0.26); }); break; }
    case 'press': { H.heat(0.9); const sq = sm(ramp(f, 1450, 1480)), jit = f > 1486 ? 0.035 * Math.abs(Math.sin(f * 1.3)) * ramp(f, 1486, 1530) : 0; H.buckle(jit); H.arrows.forEach((a) => { a.visible = true; const s = a.userData.s; a.position.set(EX - 0.76, 0.9, -19.5 + s * (1.3 - 0.7 * sq + 0.05 * Math.sin(f * 1.5))); a.scale.setScalar(0.7); });
      H.pops.forEach((b, i) => { const t0 = 1488 + i * 4, t = (f - t0) / 14; b.visible = t > 0 && t < 1; if (!b.visible) return; b.position.set(EX - 0.76 + Math.cos(i * 2.1) * t * 1.2, 0.6 + 2.6 * t - 3.2 * t * t, -19.5 + (i - 5) * 0.5 + Math.sin(i * 1.3) * t); }); rise(H.steam, f, 0, [EX - 0.76, 0.75, -19.5], 6, 0.6, 30, 0.3); break; }
    case 'snake': { const b = EM.spring((f - 1537) / 30, 2.2, 5); H.buckle(Math.min(1.25, b)); H.heat(0.95); [-8, -14, -19, -24, -30].forEach((z, i) => puff(H.dust.slice(i * 2, i * 2 + 2), f, 1538 + i * 2, [EX + (i % 2 ? 1.2 : -1.2), 0.3, z], 2, 1.4)); break; }
    case 'stop': { const z = rtZ(f); H.rt.g.position.set(EX, RAILY, z); H.rt.run(58 - z, f, f < 1630 ? 0.9 : 0.35); if (f < 1632) { spray(H.sparks.slice(0, 6), f, 1596, [EX - 0.76, 0.7, z - 2.3], 6, 1.4, 8); spray(H.sparks.slice(6), f, 1596, [EX - 0.76, 0.7, z + 0.9], 6, 1.4, 8); } else puff(H.dust, f, 1632, [EX, 0.4, z - 5], 8, 2.2);
      H.block.visible = f >= 1644; H.block.scale.setScalar(Math.max(0.001, pop(f, 1644, 9))); H.block.position.set(EX, 0, -2.6); break; }
    case 'saif': { H.setGap(0.16); break; }
    case 'close': { const c = sm(ramp(f, 1714, 1774)); H.setGap(lerp(0.16, 0.025, c)); H.arrows.forEach((a) => { const s = a.userData.s; a.visible = false; a.position.set(RW, 0.8, JZ + s * (0.5 - 0.22 * c)); a.scale.setScalar(0.22); }); break; }
    case 'straight': { H.st.g.position.set(WX, RAILY, lerp(34, -40, ramp(f, 1786, 1824))); H.st.run((f - 1786) * 2, f, 1); break; }
    case 'door': { const gr = sm(ramp(f, 1898, 1926)), pull = f > 1900; H.doorG.scale.set(1 + 0.17 * gr, 1 + 0.07 * gr, 1 + gr); H.doorG.rotation.z = pull && f < 1936 ? 0.025 * Math.sin(f * 1.4) : 0; H.doorG.rotation.y = f > 1866 && f < 1896 ? -0.32 * Math.sin(ramp(f, 1866, 1896) * PI) : 0; H.mercury.scale.y = 1.12 + 0.02 * Math.sin(f * 0.8);
      if (f >= 1936) puff(H.dust, f, 1936, [-11.8, 0.2, 10.1], 6, 1.2); rise(H.steam, f, 1905, [-13.7, 2.7, 8.5], 4, 0.6, 30, 0.5); break; }
    case 'end': { H.st.g.position.set(WX, RAILY, lerp(-150, -38, ramp(f, 2026, 2140))); H.st.run(f * 0.98, f, 1); [[2118, -2.5, 2.5, 6.6, -0.12], [2126, 0.15, 2.75, 6.2, 0.14]].forEach(([t0, x, y, z, rz], i) => { const s = H.tik[i], d = f - t0; s.visible = d >= 0; if (s.visible) { s.scale.setScalar(Math.max(0.001, back(clamp(d / 5))) * 0.6); s.position.set(x, y + d * 0.01, z); s.rotation.set(0, 0.35, rz); } }); break; }
  }
};
