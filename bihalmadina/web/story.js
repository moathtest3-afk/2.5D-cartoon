// تجربة شكل: زورو بالشارع. فريم 0 ليل ويا السمّاع، فريم 1 نهار والرگبة طويلة
import { viewTo } from './sk.js';
import { STREET_LIGHT } from './street.js';
export const FPS = 30, TOTAL = 8, USE = ['street', 'sammaa'];
export const CFG = { street: { stand: 'فلافل أبو علي', taxi: 'تكسي', shops: ['شاي أبو حسين', 'مخبز النخلة', 'حلويات بغداد', 'مكتبة الحي'], blades: ['عصير', 'حلويات', 'صيدلية', 'كباب'], signs: {} } };
const NIGHT = { ...STREET_LIGHT, az: 60, el: 52, sky: '#93a6e0', ground: '#3f4672', hemi: 1.25, sun: '#cdd9ff', sunI: 1.35, fog: '#2a3768', fogNear: 14, fogFar: 90, skyTop: '#0d1738', skyHor: '#40558f', sat: 1.02, vig: 0.34 };
export const shotAt = (f) => ({ id: 's' + f, set: 'street' });
export const lightFor = (S) => (S.id !== 's1' ? NIGHT : STREET_LIGHT);
const CAMS = [{ pos: [-0.75, 1.75, 2.5], look: [0.2, 2.5, -5], fov: 61, roll: -2 }, { pos: [0.5, 0.8, 1.9], look: [-0.05, 2.75, -4], fov: 60, roll: 1.5 }, { pos: [-0.35, 1.5, -0.1], look: [0.35, 3.75, -6.2], fov: 58, roll: 3 }, { pos: [5.2, 2.2, -2.2], look: [0.6, 2.3, -5], fov: 56, roll: 0 }];
export const camAt = (f) => ({ ...CAMS[f % 4], shadowAt: [0, 0, -4] });
export const dofAt = () => ({ focus: 4.6, cinf: 2.2, near: .5 });
export const actorsAt = (f, T) => { const A = [], cp = camAt(f).pos; const act = (who, p, h, o, s = 1.3, k = 1) => A.push({ key: who + JSON.stringify(o), draw: (pen) => { const g = pen.g; g.save(); g.translate(300, 975); g.scale(k, k); g.translate(-300, -975); T.drawChar(g, who, { view: viewTo(cp, p, h), ...o }); g.restore(); }, x: p[0], y: p[1], z: p[2], s: s / k });
  if (f % 4 !== 1) { act('zero', [-0.55, 0, -1.6], 22, { expr: 'nervous', L: 'mouth', R: 'mouth', look: .6 }, 1.35); act('hammoudi', [-1.5, 0, -3.4], 60, { expr: 'shock', L: 'mouth', R: 'wave' }, 1.3); }
  else { act('zero', [0, 0, -2.3], 0, { expr: 'shock', L: 'wave', R: 'wave', neck: 640, neckBend: 40, neckWave: 16 }, 1.35, 0.55); act('mukhtar', [1.25, 0, -3.3], -60, { expr: 'shock', L: 'up', R: 'hold', propR: 'paper', headTilt: -10 }, 1.35); act('zainab', [-1.15, 0, -3.5], 40, { expr: 'beam', L: 'wave', R: 'up', headTilt: 8 }, 1.3); act('hammoudi', [-1.8, 0, -5.2], 40, { expr: 'shock', L: 'hang', R: 'wave', neck: 150 }, 1.3); }
  return A; };
export const animate = (f, SETS, E) => { SETS.street.anim(f); SETS.street.H.taxi.visible = false; if (f === 1) E.sammaa.hide(); else E.sammaa.pose({ x: 0.45, z: -6.6, h: -8, s: 1.6, jaw: .6, head: [15, -6, 9], ear: [.75, 1], armL: [62, 4], foreL: [62, 0], armR: [70, 2], foreR: [84, 0], breath: .5, tail: .6, lean: 9 }); };
