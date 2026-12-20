// مثال المطار والطيارة (x/web/air.js): المقصورة الفارغة والطيار يطل من باب القمرة، صالة المغادرة وأبو علي يمشي ويّا جنطته، والطيارة العراقية بالسما — 5 ثواني بلا صوت.
// مشروع جديد منه: bash x/new_project.sh <اسم> airport
import { sm, arm, mkActors, put, mkStory, lerp, ramp, clamp, headingOf, viewTo, turn, nod } from './sk.js';
export const FPS = 30, TOTAL = 150;
export const USE = ['cabin', 'terminal', 'flight'];
const YEL = { bg: '#f0c040', fg: '#1d1a18', frameCol: '#1d1a18', frame: 0.12 };
export const CFG = {
  cabin: { signs: { q: [['؟'], 0.75, 0.75, { ...YEL, tail: true }] } },
  terminal: { home: 'الخطوط الجوية العراقية', away: 'شركة أجنبية', price: '350,000', signs: { why: [['ليش؟'], 1.5, 0.7, { ...YEL, tail: true }] } },
  flight: { name: 'الخطوط الجوية العراقية', signs: {} },
};
export const SHOTS = [{ id: 'cabin', a: 0, b: 44, set: 'cabin', light: 'indoor' }, { id: 'hall', a: 45, b: 104, set: 'terminal', light: 'indoor' }, { id: 'sky', a: 105, b: 149, set: 'flight', light: 'day' }];
const CAMS = {
  cabin: [{ f: 0, pos: [0.3, 2.4, -6.5], look: [0.05, 1.9, -13.5], fov: 38 }, { f: 44, pos: [0.2, 2.25, -9.4], look: [0.05, 2.0, -13.5], fov: 33, ease: 'easeOut' }],
  hall: [{ f: 45, pos: [0.8, 4.6, 12.5], look: [-1.0, 3.2, -6], fov: 42 }, { f: 104, pos: [-0.4, 3.2, 4.0], look: [-3.0, 2.3, -6.2], fov: 38, ease: 'easeOut' }],
  sky: [{ f: 105, pos: [-4, 1.6, 20], look: [0, 1.0, 0], fov: 40 }, { f: 149, pos: [16, 4.2, 13], look: [14, 3.0, 0], fov: 36, ease: 'easeOut' }],
};
const ST = mkStory({ SHOTS, CAMS });
export const { shotAt, camAt, dofAt, lightFor } = ST;
// path through [frame, x, z] keys (smooth, still at both ends) + metres walked, so the feet do not slide
const D2R = Math.PI / 180;
const herm = (K, f) => { const n = K.length; let i = 0; while (i < n - 2 && f > K[i + 1][0]) i++; const a = K[i], b = K[i + 1], h = b[0] - a[0], t = clamp((f - a[0]) / h);
  const tan = (j, k) => { const p = K[Math.max(0, j - 1)], q = K[Math.min(n - 1, j + 1)]; return (q[k] - p[k]) / (q[0] - p[0]); };
  return [1, 2].map((k) => { const t2 = t * t, t3 = t2 * t; return (2 * t3 - 3 * t2 + 1) * a[k] + (t3 - 2 * t2 + t) * h * tan(i, k) * (i === 0 ? 0 : 1) + (-2 * t3 + 3 * t2) * b[k] + (t3 - t2) * h * tan(i + 1, k) * (i + 1 === n - 1 ? 0 : 1); }); };
const HJ = (f) => { const [x, z] = herm([[45, 0.6, 3.6], [70, -1.4, -0.8], [92, -2.6, -4.9]], f); return [x, 0, z]; };
const spd = (pf, f) => { const a = pf(f - 2), b = pf(f + 2); return Math.hypot(b[0] - a[0], b[2] - a[2]) / 4; };
const along = (pf, f0, f) => { let d = 0; for (let i = f0; i < f; i++) { const a = pf(i), b = pf(i + 1); d += Math.hypot(b[0] - a[0], b[2] - a[2]); } return d; };
// rolling suitcase (H.suit): beside him when he stands, trailing and tilted when he walks
const suitAt = (H, pf, f, hStill) => { const p = pf(f), k = clamp(spd(pf, f) / 0.05), h = turn(hStill, k > 0.02 ? headingOf(pf, f) : hStill, k) * D2R, fx = Math.sin(h), fz = Math.cos(h), rx = -Math.cos(h), rz = Math.sin(h);
  H.suit.visible = true; H.suit.position.set(lerp(p[0] + 0.62 * rx + 0.12 * fx, p[0] - 0.66 * fx + 0.34 * rx, k), 0, lerp(p[2] + 0.62 * rz + 0.12 * fz, p[2] - 0.66 * fz + 0.34 * rz, k)); H.suit.rotation.set(0.38 * k, h, 0, 'YXZ'); H.suit.scale.setScalar(1.12); };
export const animate = (f, SETS) => { const S = shotAt(f), st = SETS[S.set], H = st.H, s = H.s; if (st.anim) st.anim(f);
  if (S.set === 'cabin') { H.door.rotation.y = -1.25 * sm(ramp(f, 14, 24)); H.cart.position.x = 1.35; put(s.q, f, 30, [0.2, 2.9, -13.0], { bob: 1, wob: 1, s: 0.85 }); }
  if (S.set === 'terminal') { H.tk.visible = false; H.boardHL.visible = f > 60; suitAt(H, HJ, f, -120); put(s.why, f, 94, [-1.9, 3.5, -4.6], { bob: 1, wob: 1 }); }
  if (S.set === 'flight') H.far.visible = false; };
export const actorsAt = (f, T) => { const S = shotAt(f), [out, A] = mkActors(T, f), cp = camAt(f).pos;
  if (S.set === 'cabin') { const k = sm(ramp(f, 18, 28)); A('captain', { expr: f < 30 ? 'neutral' : 'shock', L: f > 30 ? arm('hang', 'wave', ramp(f, 30, 36)) : 'hang', R: f > 30 ? arm('hang', 'wave', ramp(f, 31, 37)) : 'hang' }, [lerp(-0.25, 0.1, k), 0, -13.45], { s: 1.3 * Math.max(0.001, k) }); }
  if (S.set === 'terminal') { const p = HJ(f), k = clamp(spd(HJ, f) / 0.05), h = k > 0.02 ? turn(-120, headingOf(HJ, f), k) : -120, ph = along(HJ, 45, f) / 0.62;
    A('haji', { view: viewTo(cp, p, h), walk: k > 0.15 ? ph % 1 : undefined, lean: 3 * k, L: k > 0.15 ? 'swing' : 'hip', R: 'hang', expr: k > 0.15 ? 'beam' : 'think', headTilt: nod(f) * 0.6 }, [p[0], k > 0.15 ? 0.04 * Math.abs(Math.sin(Math.PI * ph)) : 0, p[2]]);
    A('clerk', { view: 25, expr: 'smile', L: 'hip', R: arm('hang', 'wave', 0.5 + 0.5 * Math.sin(f * 0.1)) }, [-6.2, 0, -7.2]); }
  return out; };
