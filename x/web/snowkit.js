// عدّة قصة «المدينة الثلجية»: cues, bell hits, tints and actor helpers shared by the parts of one story
import { clamp, lerp, lerp3, ramp, arm, sm, eo, back, mkActors, mkStory, viewTo, turn, q, talkOf } from './sk.js';
import { SNOW_LIGHTS } from './snowtown.js';
export { clamp, lerp, lerp3, ramp, arm, sm, eo, back, viewTo, turn, q, talkOf, SNOW_LIGHTS };
export const PI = Math.PI, deg = (x) => x * 180 / PI, face = (p, t) => deg(Math.atan2(t[0] - p[0], t[2] - p[2]));
export const cues = (C) => (n, d = 0) => { if (!(n in C)) throw new Error('no cue ' + n); return Math.round((C[n] + d) * 30); };
/** bell from a list of hits [frame, strength]: [amplitude, phase]. Each hit dies out by itself */
export const ringAt = (hits, f, w = 0.55, dec = 26) => { let a = 0, ph = 0; for (const [h, s] of hits) if (f >= h) { a = s * Math.exp(-(f - h) / dec); ph = (f - h) * w + 0.5; } return [a, ph]; };
export const hitsBetween = (a, b, step, s) => { const o = []; for (let f = a; f < b; f += step) o.push([Math.round(f), s]); return o; };
const hx = (a, b, t) => { const p = (h) => parseInt(h.slice(1), 16), x = p(a), y = p(b); return '#' + [16, 8, 0].map((s) => Math.round(lerp((x >> s) & 255, (y >> s) & 255, clamp(t))).toString(16).padStart(2, '0')).join(''); };
export const mixCol = hx;
export const mixLight = (A, B, t) => { const o = {}; for (const k in B) { const a = A[k] ?? B[k], b = B[k]; o[k] = typeof b === 'number' ? lerp(a, b, clamp(t)) : typeof b === 'string' && b[0] === '#' ? hx(a, b, t) : b; } return o; };
export const TINT = { night: '#c6cfff', room: '#bcc6ff', warm: '#ffe9d2', attic: '#ffe2c4', sunset: '#ffe2cc', dawn: '#fff0ea', day: '#ffffff', roomDay: '#fff6ea', cut: '#ffffff', dusk: '#ffe0d6', storm: '#ffe4da', garage: '#fff4e4' };
export const bob = (f, k = 0) => 0.012 * Math.sin(f * 0.11 + k);
/** actor helpers for one frame: P(who, pos, opts, extra) raw card, S(who, pos, heading, opts, extra) turned by heading, W walking from a to b */
export const crew = (T, f, cp, tint, s = 1.15) => { const [out, A] = mkActors(T, f); const P = (who, pos, o = {}, e = {}) => A(who, o, pos, { s, tint, ...e }), S = (who, pos, h, o = {}, e = {}) => P(who, pos, { view: viewTo(cp, pos, h), ...o }, e), toCam = (p) => face(p, cp);
  const W = (who, a, b, f0, f1, o = {}, e = {}, end = {}) => { const L = Math.hypot(b[0] - a[0], b[2] - a[2]), t = o.lin ? ramp(f, f0, f1) : sm(ramp(f, f0, f1)), p = lerp3(a, b, t), d = L * t, mv = f > f0 && f < f1, st = o.step || 0.62, h = face(a, b); const { lin, step, ...oo } = o; if (mv) P(who, [p[0], p[1] + 0.03 * Math.abs(Math.sin(d / st * PI)), p[2]], { view: viewTo(cp, p, h), walk: q((d / st) % 1, 2), L: 'swing', R: 'swing', lean: 3, ...oo }, e); else S(who, p, f >= f1 && end.h != null ? turn(h, end.h, (f - f1) / 9) : h, end.o || {}, e); return p; };
  return { out, P, S, W, toCam }; };
export const story = ({ SHOTS, CAMS, KICKS = [], light, dof = {} }) => { const ST = mkStory({ SHOTS, CAMS, KICKS, FOVK: 1, dof: {} }); const SH = {}; for (const s of SHOTS) { const k = CAMS[s.id], l = s.shadow || k[k.length - 1].look; SH[s.id] = [Math.round(l[0]), 0, Math.round(l[2])]; }
  return { shotAt: ST.shotAt, camAt: (f) => { const c = ST.camAt(f); c.shadowAt = SH[ST.shotAt(f).id]; return c; }, dofAt: (f) => { const c = ST.camAt(f), S = ST.shotAt(f); return { focus: Math.hypot(...c.pos.map((v, i) => v - c.look[i])), cinf: dof[S.id] ?? 3, near: 0.6 }; }, lightFor: light || ((S) => SNOW_LIGHTS[S.light]) }; };
