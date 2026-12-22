// storykit: لقطات كصفوف [id, from, to, light, camera, state, actors, extra] لأي مشهد بيه anim(f, state)
import { sm, eo, back, arm, mkActors, nod, put, lerp, ramp, clamp, q, cam, LIGHTS, dist, viewTo, headingOf } from './sk.js';
export { sm, eo, back, arm, nod, lerp, ramp, clamp, q, headingOf };
const INK = '#2a2420'; export const W = { bg: '#fff6e2', fg: INK, frameCol: INK, frame: 0.12 }, DK = { bg: INK, fg: '#fff3d6', frameCol: '#c9a878', frame: 0.12 }, RED = { bg: '#b8382c', fg: '#fff6e2', frameCol: INK, frame: 0.12 }, ORG = { bg: '#e8862a', fg: '#fff8ea', frameCol: INK, frame: 0.12 };
export const k = (f, pos, look, fov, e = {}) => ({ f, pos, look, fov, ...e }), SS = { ease: 'smooth' }, EO = { ease: 'easeOut' };
export const P3 = (pts, t) => { t = clamp(t) * (pts.length - 1); const i = Math.min(pts.length - 2, Math.floor(t)), u = t - i; return [0, 1, 2].map((j) => lerp(pts[i][j], pts[i + 1][j], u)); };
const D = LIGHTS.day; export const LT = {
  day: { ...D, az: 40, el: 48, shadowExt: 60, sat: 1.05, skyTop: '#4f9ae0', skyHor: '#f1e8d2', fog: '#ece2cc', fogNear: 130, fogFar: 560 },
  aut: { ...D, az: 70, el: 34, shadowExt: 60, sun: '#ffd9a0', sunI: 2.2, sky: '#f0ddc0', skyTop: '#7f98c4', skyHor: '#f8d09a', fog: '#f0d3a8', fogNear: 120, fogFar: 520, sat: 1.05 },
  win: { ...D, az: 30, el: 40, shadowExt: 60, sun: '#e4ecff', sunI: 1.7, sky: '#cfdcf2', ground: '#8f93a4', hemi: 1.35, skyTop: '#8fa3c4', skyHor: '#d5dfec', fog: '#d2dbe8', fogNear: 70, fogFar: 380, sat: 0.86 },
  night: { ...D, az: 50, el: 56, shadowExt: 60, sky: '#9aa9d8', ground: '#4a5270', hemi: 1.25, sun: '#d3dcff', sunI: 1.15, fog: '#26335c', fogNear: 60, fogFar: 330, skyTop: '#0d1736', skyHor: '#3b4f84', sat: 1.0, vig: 0.26 },
  dawn: { ...D, az: 100, el: 24, shadowExt: 60, sun: '#ffe0b0', sunI: 2.3, sky: '#f3e2d2', skyTop: '#7fb0e0', skyHor: '#ffdcb0', fog: '#f6dfc0', fogNear: 120, fogFar: 520, sat: 1.08 } };
export const br = (f, s = 0) => q(0.012 * Math.sin(f * 0.11 + s), 3), hop = (f, a, d = 10, h = 0.5) => (f > a && f < a + d ? 4 * h * ((f - a) / d) * (1 - (f - a) / d) : 0), shake = (f, a, d, m) => (f >= a && f < a + d ? m * Math.sin(f * 2.1) * (1 - (f - a) / d) : 0);
/** build the story from shots: [id, from, to, light, cam keys | fn, state fn, actors fn(f, A, V, on), extra fn(f, S, P)] */
const FOVK = 1.2;
/** tm (optional): video frame -> story time, so a new voice take can re-time finished shots without touching them */
export const make = (SH, ENV, tm = (f) => f) => { const SHOTS = SH.map((s) => ({ id: s[0], a: s[1], b: s[2], L: s[3], C: s[4], st: s[5], ac: s[6], ex: s[7], set: 'amlaq', light: 'day' })), at_ = (f) => SHOTS.find((s) => f >= s.a && f < s.b + 1) || SHOTS[SHOTS.length - 1];
  const G = {}; const raw = (f) => { const S = at_(f); return typeof S.C === 'function' ? S.C(f) : cam(S.C, f); }, tk = (f) => { const e = ENV[f] || 0; return e > 0.55 ? 1 : e > 0.2 ? 0.4 : 0; };
  return { SHOTS, shotAt: (F) => at_(tm(F)), lightFor: (S) => LT[S.L], camAt: (F) => { const f = tm(F); const c = { ...raw(f) }; c.fov *= FOVK; c.shadowAt = [c.look[0], 0, c.look[2]]; return c; }, dofAt: (F) => { const f = tm(F); const c = raw(f); return { focus: dist(c.pos, c.look), cinf: 2.4, near: 0.4 }; },
    actorsAt: (F, T) => { const f = tm(F); const [out, A0] = mkActors(T, f), S = at_(f), cp = raw(f).pos, V = (p, h = 0) => viewTo(cp, p, h), st = (S.st && S.st(f)) || {}, on = (x, z) => [x, G.set ? G.set.top(x, z) * G.set.breath(f, st.amp ?? 1) - 0.05 : 11, z];
      /** A(who, pos, heading, opts, extra): everyone breathes, turns to the camera by heading */
      const A = (who, p, h, o = {}, e = {}) => A0(who, { view: V(p, h), squash: br(f, who.length + p[0]), look: 0, ...o }, p, e); if (S.ac) S.ac(f, A, () => tk(F), on); return out; },
    animate: (F, SETS) => { const f = tm(F); const Z = (G.set = SETS.amlaq), S = at_(f); for (const id in Z.H.s) Z.H.s[id].visible = false; Z.anim(f, (S.st && S.st(f)) || {}); if (S.ex) S.ex(f, Z, (id, a, pos, o = {}) => put(Z.H.s[id], f, a, pos, { bob: true, ...o })); } }; };
