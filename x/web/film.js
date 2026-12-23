// عدّة القصة: كل لقطة [بداية, مشهد, كاميرا من, إلى, نظرة من, إلى, fov, ممثلين(A,T,cp,t), حركة(H,u,t)]
import { viewTo } from './sk.js';
export const lerp = (a, b, k) => a + (b - a) * k, cl = (x) => Math.max(0, Math.min(1, x)), ez = (x) => { x = cl(x); return x * x * (3 - 2 * x); }, bk = (x) => { x = cl(x); const c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; };
export const say = (t) => (Math.floor(t * 8) % 2 ? 0.8 : 0.3), walk = (d) => (((d / 0.62) % 1) + 1) % 1, hop = (t, o = 0) => Math.abs(Math.sin((t + o) * 7)) * .13;
const blinkAt = (t, n) => ((t + n.length * 0.37) % 2.9 < 0.1 ? 1 : 0); let SET = '', TN = {};
export const who = (A, T, cp, n, p, h, o = {}, s = 1, x = {}) => { const oo = { look: 0, expr: 'neutral', L: 'hang', R: 'hang', blink: x.t == null || ['shock', 'laugh', 'beam', 'nervous'].includes(o.expr) ? 0 : blinkAt(x.t, n), ...o, view: viewTo(cp, p, h) }; A.push({ key: n + JSON.stringify(oo), draw: (pen) => T.drawChar(pen.g, n, oo), x: p[0], y: p[1], z: p[2], s, tint: TN[SET], blob: o.pose !== 'sit', ...x.a }); };
export function film({ S, DUR, LT, tint = {}, shakes = [], pre = {}, follow = {}, shadowAt = {}, cinf = 4, cinfOf = {} }) { TN = tint; const FPS = 24;
  const at = (f) => { const t = f / FPS; let i = S.length - 1; while (S[i][0] > t + 1e-6) i--; const end = i + 1 < S.length ? S[i + 1][0] : DUR; return { i, t, u: cl((t - S[i][0]) / (end - S[i][0])), s: S[i] }; };
  const camAt = (f) => { const { s, u, t } = at(f), k = 1 - (1 - u) ** 1.7, mix = (a, b) => a.map((v, j) => lerp(v, b[j], k)); const pos = mix(s[2], s[3]), look = mix(s[4], s[5]); if (follow[s[0]]) follow[s[0]](pos, look, t, u);
    for (const [t0, a] of shakes) { const d = t - t0; if (d > 0 && d < .45) { const q = a * (1 - d / .45); pos[0] += Math.sin(d * 90) * q; pos[1] += Math.cos(d * 77) * q; } } return { pos, look, fov: s[6], roll: 0, shadowAt: shadowAt[s[1]] || look }; };
  return { STARTS: S.map((s) => s[0]), shotAt: (f) => { const { i, s } = at(f); return { id: 's' + i, set: s[1], i, a: Math.ceil(s[0] * 24), b: Math.floor((S[i + 1] ? S[i + 1][0] : DUR) * 24) - 1 }; }, lightFor: (sh) => LT[S[sh.i][9]?.L || sh.set], camAt,
    dofAt: (f) => { const c = camAt(f), s = at(f).s; return { focus: Math.hypot(...c.pos.map((v, i) => v - c.look[i])), cinf: s[9]?.cinf ?? cinfOf[s[1]] ?? cinf, near: .35 }; },
    actorsAt: (f, T) => { const { s, t } = at(f), A = []; SET = s[1]; if (s[7]) s[7](A, T, camAt(f).pos, t); return A; },
    animate: (f, SETS) => { const { s, t, u } = at(f), h = SETS[s[1]].H; if (pre[s[1]]) pre[s[1]](h, t, u, s[9] || {}); if (s[8]) s[8](h, u, t); } }; }
