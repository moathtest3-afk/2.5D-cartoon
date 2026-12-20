// story kit: shared helpers for Muath's 2.5D shorts
import { M, lerp, lerp3, ramp, clamp, camFromKeys, blinkAt, q } from './motion.js';
export { M, lerp, lerp3, ramp, clamp, blinkAt, q };
export const sm = M.smooth, eo = M.easeOut, back = M.back;
export const arm = (a, b, t) => (t <= 0 ? a : t >= 1 ? b : { a, b, t: q(t, 2) });
export const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
/** camera with handheld drift */
export const cam = (K, f, kicks = []) => { const c = camFromKeys(K, f, { kicks, creep: 0.0008 });
  const n = (s) => Math.sin(f * 0.043 + s) * 0.5 + Math.sin(f * 0.097 + s * 2.3) * 0.3 + Math.sin(f * 0.19 + s * 4.1) * 0.2;
  c.pos = [c.pos[0] + n(1) * 0.035, c.pos[1] + n(2) * 0.028, c.pos[2] + n(3) * 0.02]; c.look = [c.look[0] + n(4) * 0.03, c.look[1] + n(5) * 0.025, c.look[2]]; c.roll = (c.roll || 0) + n(6) * 0.5; return c; };
/** push an actor card */
export const mkActors = (T, f) => { const out = [];
  const A = (who, o, pos, extra = {}) => { const oo = { blink: blinkAt(f, who.length * 3 + who.charCodeAt(0) + (extra.seed || 0)), ...o }; if (oo.headTilt != null) oo.headTilt = q(oo.headTilt, 1); if (oo.walk != null) oo.walk = q(oo.walk, 2); if (oo.squash != null) oo.squash = q(oo.squash, 3);
    out.push({ key: who + JSON.stringify(oo), draw: (p) => T.drawChar(p.g, who, oo), x: pos[0], y: pos[1], z: pos[2], s: 1.3, ...extra }); };
  return [out, A]; };
/** pop scale (0 before a, overshoot, 1 after) */
export const pop = (f, a, d = 10) => (f < a ? 0 : back(clamp((f - a) / d)));
export const nod = (f, s = 1) => 2.5 * Math.sin(f * 0.21 + s);
export const LIGHTS = {
  indoor: { az: 72, el: 68, sky: '#fff6e8', ground: '#c2a98c', hemi: 1.3, sun: '#fff0d8', sunI: 1.5, fog: '#efe8dc', fogNear: 80, fogFar: 500, skyTop: '#6fb0ee', skyHor: '#d8ecfb', sat: 1.14, waterDeep: '#2c6c8c', waterShal: '#5aaec4', glint: '#effaff', vig: 0.18, shadowExt: 13 },
  day: { az: 118, el: 46, sky: '#d0e2f8', ground: '#9a9270', hemi: 1.2, sun: '#fff1dc', sunI: 2.3, fog: '#d2e4f4', fogNear: 90, fogFar: 700, skyTop: '#3f86dc', skyHor: '#c9e0f6', sat: 1.14, waterDeep: '#1f6fa0', waterShal: '#4fb4d4', glint: '#f2fbff', vig: 0.18, shadowExt: 26 },
};

/** place a generic story sign: pops in at a, (optionally) out at b; bob = gentle float */
export const put = (sn, f, a, pos, o = {}) => { if (!sn) return; const b = o.b ?? 1e9; if (f < a || f > b) { sn.visible = false; return; } sn.visible = true;
  const k = Math.max(0.001, pop(f, a, o.d ?? 9)) * (f > b - 5 ? Math.max(0.001, (b - f) / 5) : 1) * (o.s ?? 1); sn.scale.setScalar(k * (1 + (o.pulse ? 0.05 * Math.sin(f * 0.3) : 0)));
  sn.position.set(pos[0], pos[1] + (o.bob ? Math.sin(f * 0.11 + pos[0]) * 0.06 : 0), pos[2]); sn.rotation.set(o.rx ?? 0, o.ry ?? 0, (o.rz ?? 0) + (o.wob ? Math.sin(f * 0.25) * 0.04 * Math.max(0, 1 - (f - a) / 30) : 0)); };
/** shared story scaffold: shots + cameras (+ optional per-shot camera offset fn) */
export const mkStory = ({ SHOTS, CAMS, KICKS = [], FOVK = 1.5, offs = {}, dof = {}, light = {} }) => {
  const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
  const camAt = (f) => { const S = shotAt(f), c = cam(CAMS[S.id], f, KICKS); c.fov = Math.min(80, c.fov * FOVK);
    if (offs[S.id]) { const o = offs[S.id](f); c.pos = [c.pos[0] + o[0], c.pos[1] + o[1], c.pos[2] + o[2]]; c.look = [c.look[0] + o[0], c.look[1] + o[1], c.look[2] + o[2]]; } return c; };
  const dofAt = (f) => { const C = camAt(f), S = shotAt(f); return { focus: dist(C.pos, C.look), cinf: dof[S.id] ?? (S.light === 'day' ? 3 : 5), near: 0.6 }; };
  const lightFor = (S) => ({ ...LIGHTS[S.light], ...(S.light === 'day' ? { shadowExt: 30 } : {}), ...(light[S.id] || {}) });
  return { shotAt, camAt, dofAt, lightFor };
};
export const talkOf = (ENV) => (f) => { const e = ENV[f] || 0; return e > 0.55 ? 1 : e > 0.2 ? 0.4 : 0; };

// ---------- direction: which side of the character the camera sees ----------
/** heading (degrees) of a path fn f -> [x, y, z]: 0 = walking toward +z, 90 = toward +x */
export const headingOf = (path, f, d = 1.5) => { const a = path(f - d), b = path(f + d); return Math.atan2(b[0] - a[0], b[2] - a[2]) * 180 / Math.PI; };
/** opts.view for a character at pos heading h, seen from camera position cp. Stepped by 3 degrees so the card redraws only when it matters */
export const viewTo = (cp, pos, h) => { let v = h - Math.atan2(cp[0] - pos[0], cp[2] - pos[2]) * 180 / Math.PI; v = ((v + 180) % 360 + 360) % 360 - 180; return Math.round(v / 3) * 3 || 0.01; }; // never exactly 0: the turning rig stays on, so nothing pops
/** turn smoothly between headings (shortest way) */
export const turn = (h0, h1, t) => { const d = ((h1 - h0 + 540) % 360) - 180; return h0 + d * sm(clamp(t)); };
