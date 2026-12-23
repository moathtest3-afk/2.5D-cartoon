// الجرة القديمة — لقطات تجريبية (ستيلات): 0 الهوك، 1 البلاط يضحك، 2 قريب على الكرة
import { M as E, arm, viewTo, turn } from './sk.js';
export const FPS = 30, TOTAL = 90, USE = ['palace'], CFG = {};
const SH = [ { pos: [0.1, 2.0, 5.3], look: [-0.2, 1.15, -1.2], fov: 45 }, { pos: [0.0, 2.5, 1.9], look: [0, 1.3, -6], fov: 46 }, { pos: [1.55, 1.05, 1.75], look: [0, 0.68, -0.12], fov: 41 } ];
const si = (f) => Math.min(2, Math.floor(f / 30));
export const shotAt = (f) => ({ id: 's' + si(f), set: 'palace' });
const L = { az: 40, el: 55, sky: '#ffe9d0', ground: '#8a5a44', hemi: 0.72, sun: '#ffdcae', sunI: 0.9, fog: '#4a2224', fogNear: 30, fogFar: 120, skyTop: '#2a1418', skyHor: '#5a2a28', sat: 1.12, vig: 0.3, shadowExt: 14, waterDeep: '#1f6fa0', waterShal: '#4fb4d4', glint: '#f2fbff' };
export const lightFor = () => L;
export const camAt = (f) => ({ ...SH[si(f)], roll: 0, shadowAt: [0, 0, -3] });
export const dofAt = (f) => { const c = SH[si(f)]; return { focus: Math.hypot(...c.pos.map((v, i) => v - c.look[i])) , cinf: 4, near: 0.5 }; };
export const actorsAt = (f, T) => { const A = [], cp = camAt(f).pos, s = si(f);
  const act = (who, p, o, sc = 1) => { const oo = { blink: 0, ...o }; A.push({ key: who + JSON.stringify(oo), draw: (pen) => T.drawChar(pen.g, who, oo), x: p[0], y: p[1], z: p[2], s: sc }); };
  if (s === 0) { const z = [-1.08, 0, 0.35]; act('zhang', z, { view: viewTo(cp, z, 45), expr: 'stern', L: 'hang', R: 'point' }, 1.05);
    const e = [0, 0.66, -9.4]; act('emperor', e, { view: viewTo(cp, e, 0), expr: 'bored', L: 'hip', R: 'chin' }, 1.4); }
  if (s === 1) { const e = [0, 0.66, -9.4]; act('emperor', e, { view: viewTo(cp, e, 0), expr: 'bored', L: 'hip', R: 'chin' }, 1.5);
    const z = [-1.15, 0, -2.9]; act('zhang', z, { view: viewTo(cp, z, 165), expr: 'nervous', L: 'hang', R: 'hang' });
    for (const [w, x, zz, h, ex] of [['court1', -1.75, -6.6, 40, 'laugh'], ['court2', -2.0, -5.2, 60, 'grin'], ['court2', 1.75, -6.6, -40, 'laugh'], ['court1', 2.0, -5.0, -60, 'laugh']]) { const p = [x, 0, zz]; act(w, p, { view: viewTo(cp, p, h), expr: ex, L: 'hip', R: ex === 'laugh' ? 'mouth' : 'hang' }); } }
  return A; };
export const animate = (f, SETS) => { const { H } = SETS.palace; for (let i = 0; i < 8; i++) H.drop(i, i === 0 && si(f) === 2 ? 0.55 : 0); H.jar.rotation.y = si(f) === 2 ? 0 : 0.2; H.dust.forEach((d, i) => { d.position.y += 0.001 * Math.sin(f * 0.05 + i); }); };
