// تجربة الجهات — 4 ثواني (120 فريم): الولد والطباخ يدورون حول صندوق الطماطة، والشخصية تلتفت من كل الجهات حسب اتجاه ركضها
import { M as E, clamp, lerp, ramp, arm, headingOf, viewTo, turn, blinkAt } from './sk.js';
import { STREET_LIGHT } from './street.js';
export const FPS = 30, TOTAL = 120, USE = ['street'];
export const CFG = { street: { stand: 'بركر أبو علي', signs: {} } };
const PI = Math.PI, K = 1.1 * .00225, CX = -.1, CZ = -6.6, RX = .98, RZ = 1.35;
// angle round the crate; the kid leads, the chef is a bit more than a third of a lap behind
const ang = (f) => -2.35 + f * .064, ring = (a) => [CX + RX * Math.sin(a), 0, CZ + RZ * Math.cos(a)];
const kid = (f) => ring(ang(f)), chef = (f) => ring(ang(f) - 2.15);
const along = (path, f) => { let d = 0; for (let i = 0; i < f; i++) { const a = path(i), b = path(i + 1); d += Math.hypot(b[0] - a[0], b[2] - a[2]); } return d; }; // metres run so far: feet match the ground
export const shotAt = () => ({ id: 'views', set: 'street' });
export const lightFor = () => STREET_LIGHT;
export const camAt = (f) => { const t = f / TOTAL, a = lerp(-.16, .2, E.smooth(t)); return { pos: [CX + 7.5 * Math.sin(a) + .015 * Math.sin(f * .19), lerp(2.15, 1.75, t) + .012 * Math.sin(f * .27), CZ + 7.5 * Math.cos(a)], look: [CX + .03, 1.1, CZ], fov: lerp(39.5, 37, E.smooth(t)), roll: 1.6 * Math.sin(f * .045 - 1), shadowAt: [0, 0, CZ - 3] }; };
export const dofAt = (f) => { const p = camAt(f).pos; return { focus: Math.hypot(p[0] - CX, p[1] - 1.1, p[2] - CZ), cinf: 5, near: .5 }; };
export const actorsAt = (f, T) => { const A = [], cp = camAt(f).pos, q = (v, n = 2) => +v.toFixed(n);
  const act = (who, p, o, e = {}) => { const oo = { blink: blinkAt(f, who.length * 7), ...o }; A.push({ key: who + JSON.stringify(oo), draw: (pen) => T.drawChar(pen.g, who, oo), x: p[0], y: p[1], z: p[2], ...e, s: (e.s || 1) * 1.18 }); };
  const run = (who, path, o, e, per) => { const p = path(f), ph = along(path, f) / per, v = viewTo(cp, p, headingOf(path, f)); act(who, [p[0], .07 * Math.abs(Math.sin(2 * PI * ph)), p[2]], { view: v, walk: q(ph % 1), run: 1, lean: 9, headTilt: q(3 * Math.sin(4 * PI * ph), 1), ...o }, e); };
  run('thief', kid, { L: 'up', R: 'up', expr: f % 46 < 28 ? 'laugh' : 'grin' }, {}, .98);
  run('chef', chef, { L: arm('swing', 'fwd', E.smooth(ramp(f, 30, 40))), R: arm('swing', 'fwd', E.smooth(ramp(f, 52, 62))), expr: f % 60 < 40 ? 'angry' : 'shock' }, { s: 1.04 }, 1.12);
  // the street turns to follow the chase
  const k = kid(f), face = (p) => Math.atan2(k[0] - p[0], k[2] - p[2]) * 180 / PI;
  const H = [-1.75, 0, -8.6], L = [1.75, 0, -8.9], B = [-1.5, 0, -11.4];
  act('haji', H, { view: viewTo(cp, H, turn(20, face(H), .8)), expr: 'laugh', L: 'hip', R: 'hold', propR: 'istikan', squash: q(.02 * Math.sin(f * 1.1), 3) });
  act('lady', L, { view: viewTo(cp, L, turn(-20, face(L), .8)), expr: f < 60 ? 'shock' : 'laugh', L: 'hang', R: 'holdUp', propR: 'phone', headTilt: q(3 * Math.sin(f * .2), 1) }, { s: .95 });
  const w = (g) => [-2.6 + g * .035, 0, -13.4]; run('teen', w, { L: 'swing', R: 'swing', run: 0, lean: 2, expr: 'smile' }, {}, .62);
  act('builder', B, { view: viewTo(cp, B, turn(0, face(B), .7)), expr: 'smugsmile', L: 'hip', R: 'hold', propR: 'coffee' });
  return A; };
export const animate = (f, SETS) => { const { H, anim } = SETS.street, cp = camAt(f).pos; anim(f); H.fly(f, 8);
  const p = kid(f), v = viewTo(cp, p, headingOf(kid, f)) * PI / 180, ph = along(kid, f) / .98, ln = 9 * PI / 180 * Math.sin(v), yaw = Math.atan2(cp[0] - p[0], cp[2] - p[2]), dx = 1.5 * Math.sin(ln) + .02 * Math.sin(v);
  H.burger.position.set(p[0] + dx * Math.cos(yaw), 1.43 + .07 * Math.abs(Math.sin(2 * PI * ph)) + .02 * Math.sin(4 * PI * ph), p[2] - dx * Math.sin(yaw)); H.burger.rotation.set(0, f * .03, -ln * .8 + .06 * Math.sin(4 * PI * ph));
  H.crate.rotation.z = .02 * Math.sin(f * .9);
  for (let i = 0; i < 9; i++) { const f0 = i * 13, a = kid(f0), b = chef(f0 + 6); H.puff(f, f0, a[0], a[2], .35, 2); H.puff(f, f0 + 6, b[0], b[2], .4, 2); } };
