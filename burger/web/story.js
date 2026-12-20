// سرقة البركر — مشهد تجريبي 3 ثواني (90 فريم) على مشهد الشارع street. مثال جاهز: new_project.sh <اسم> burger
import { M as E, clamp, lerp, ramp } from './motion.js';
import { STREET_LIGHT } from './street.js';
export const FPS = 30, TOTAL = 90, USE = ['street'];
export const CFG = { street: { stand: 'بركر أبو علي', taxi: 'تكسي', shops: ['شاي أبو حسين', 'تصليح موبايلات', 'مخبز النخلة', 'مكتبة بغداد'], blades: ['عصير', 'حلويات', 'صيدلية', 'كباب'], signs: {} } };
const PI = Math.PI, rx = (a) => a * PI / 180, CS = 1.1818; // card scale: the cast draws at 1.1, this scene was framed for 1.3
// smooth path through keys [frame, ...values]: never stops at a key, so the camera and the runners glide
const herm = (K, f) => { const n = K.length; let i = 0; while (i < n - 2 && f > K[i + 1][0]) i++; const a = K[i], b = K[i + 1], h = b[0] - a[0], t = clamp((f - a[0]) / h); const tan = (j, k) => { const p = K[Math.max(0, j - 1)], q = K[Math.min(n - 1, j + 1)]; return (q[k] - p[k]) / (q[0] - p[0]); };
  return a.slice(1).map((_, k) => { k++; const t2 = t * t, t3 = t2 * t; return (2 * t3 - 3 * t2 + 1) * a[k] + (t3 - 2 * t2 + t) * h * tan(i, k) + (-2 * t3 + 3 * t2) * b[k] + (t3 - t2) * h * tan(i + 1, k); }); };
const CAM = [ // f, pos, look, fov, roll
  [-12, 2.1, 1.9, -5.8, 1.45, 1.5, -11.2, 40, 5], [0, 1.7, 1.75, -6.5, 1.42, 1.45, -11.2, 43, 3], [13, .95, 1.5, -6.9, 1.45, 1.4, -11.1, 45, -1], [24, .15, 1.25, -4.6, .95, 1.55, -11, 50, -3],
  [38, -.45, .85, -1.6, .35, 1.5, -8, 54, -1.5], [52, -.55, .95, 1.9, .15, 1.45, -4, 54, 2], [66, -.1, 1.15, 5.1, .05, 1.35, -1, 52, 2], [78, .55, 1.3, 6.0, .18, 1.38, -.6, 49, -1], [92, .85, 1.35, 5.55, .22, 1.4, -.5, 46, -2.5]];
const KID = [[0, .95, -10.25], [9, 1.12, -10.3], [17, 1.0, -10.2], [24, .55, -9.2], [36, -.05, -6.6], [48, -.1, -3.9], [60, -.2, -.6], [69, -.28, 1.25], [76, -.3, 1.6], [92, -.3, 1.65]];
const CHF = [[0, 2.15, -12.0], [20, 2.15, -12.0], [27, 1.9, -10.9], [36, 1.15, -9.6], [44, .4, -8.1], [51, .05, -6.75], [58, .45, -5.2], [67, 1.0, -3.35], [72, 1.05, -2.95], [92, 1.05, -3.0]];
const arc = (f, a, b, h) => f > a && f < b ? 4 * h * ((f - a) / (b - a)) * (1 - (f - a) / (b - a)) : 0;
const kidP = (f) => { const [x, z] = herm(KID, f); const run = f > 18 && f < 71; return { x, z, y: arc(f, 31, 42, .85) + (run ? Math.abs(Math.sin((f - 18) * .62)) * .07 : 0) + arc(f, 77, 86, .22) }; };
const chefP = (f) => { const [x, z] = herm(CHF, f); return { x, z, y: arc(f, 21, 35, .95) + (f > 36 && f < 67 ? Math.abs(Math.sin((f - 36) * .6)) * .08 : 0) + arc(f, 70, 78, .35) }; };
// tomatoes: real ballistic pieces, kicked by the chef at frame 51
const KICK = 51; const kickOf = (P) => (t, i) => { const r = P.rng(100 + i * 13); for (let k = 0; k < 4; k++) r(); t.userData = { rest: [-.15 + ((i % 4) - 1.5) * .15 + (r() - .5) * .03, .2 + Math.floor(i / 12) * .13 + r() * .02, -6.6 + (Math.floor(i / 4) % 3 - 1) * .18], v: [(r() - .5) * 2.8, 3.2 + r() * 3.2, 3.2 + r() * 4.6], w: 6 + r() * 10 }; };
const tomAt = (u, f) => { let [x, y, z] = u.rest; const t = (f - KICK) / 30; if (t <= 0) return [x, y, z, 0]; let vy = u.v[1]; const dt = 1 / 120; let vx = u.v[0], vz = u.v[2]; for (let s = 0; s < t; s += dt) { vy -= 13 * dt; y += vy * dt; x += vx * dt; z += vz * dt; if (y < .0) { y = 0; vy = Math.abs(vy) > 1 ? -vy * .5 : 0; vx *= .8; vz *= .84; } } return [x, y, z, t * u.w]; };
const TAXI = (f) => { const t = clamp((f - 56) / 15); return -15.5 + 15.1 * (1 - Math.pow(1 - t, 2.1)); };
export const shotAt = () => ({ id: 'burger', set: 'street' });
export const lightFor = () => STREET_LIGHT;
const shake = (f) => [[35, .03], [51, .035], [69, .05]].reduce((a, [f0, k]) => { const d = f - f0; return a + (d >= 0 && d < 9 ? k * Math.sin(d * 2.4) * (1 - d / 9) : 0); }, 0);
export const camAt = (f) => { const C = herm(CAM, f), sh = shake(f); return { pos: [C[0] + .015 * Math.sin(f * .19), C[1] + .012 * Math.sin(f * .27 + 1) + sh, C[2]], look: [C[3], C[4] - sh, C[5]], fov: C[6], roll: C[7] + sh * 12, shadowAt: [0, 0, C[2] - 9] }; };
export const dofAt = (f) => { const p = camAt(f).pos, k = kidP(f); return { focus: Math.hypot(p[0] - k.x, p[1] - 1.3, p[2] - k.z) + lerp(.6, 1.2, ramp(f, 60, 75)), cinf: 7, near: .8 }; };
export const actorsAt = (f, T) => { const A = []; const k = kidP(f), c = chefP(f), q = (v, n = 2) => +v.toFixed(n);
  const act = (who, p, o, e = {}) => A.push({ key: who + JSON.stringify(o), draw: (pen) => T.drawChar(pen.g, who, o), ...p, ...e, s: (e.s || 1) * CS });
  // kid
  { const run = f > 18 && f < 71, air = f > 31 && f < 42, ph = ((f - 18) * .62 / PI / 1) % 1; let L, R; if (f < 8) { const t = q(E.smooth(f / 8)); L = { a: 'hang', b: 'hip', t: .5 }; R = { a: 'chin', b: 'wave', t }; } else if (f < 17) { const t = q(E.back(ramp(f, 11, 16))); L = { a: 'hang', b: 'up', t }; R = { a: 'wave', b: 'up', t }; } else { L = R = 'up'; }
    const land = f >= 42 && f < 47 ? .14 * (1 - (f - 42) / 5) : 0, st = f >= 70 && f < 77 ? .16 * Math.sin((f - 70) / 7 * PI) : 0, pre = f > 27 && f <= 31 ? .13 * (f - 27) / 4 : 0;
    act('thief', k, { expr: f < 9 ? 'sly' : f < 17 ? 'beam' : f < 30 ? 'nervous' : f < 46 ? 'laugh' : f < 60 ? 'nervous' : f < 70 ? 'shock' : f < 80 ? 'beam' : 'wink', look: q(f < 10 ? .9 : f < 30 ? .3 : f > 48 && f < 66 ? -.8 : Math.sin(f * .2) * .4), L, R, walk: run ? (air ? .22 : q(ph)) : null, squash: q(land + st + pre - (air ? .06 : 0)), headTilt: q(run ? Math.sin(f * .62) * 4 : f > 70 ? Math.sin(f * .35) * 5 : -5, 1), blink: f > 72 && f < 75 },
      { roll: rx(run ? Math.sin((f - 18) * .62) * 5 : f < 12 ? -7 : 0), s: 1 }); }
  // chef
  { const run = f > 36 && f < 67, air = f > 21 && f < 35, trip = f > 50 && f < 60; let L = 'hang', R = 'holdUp', ex, o = {}; if (f < 14) { L = 'hip'; R = 'mouth'; o.propR = 'phone'; ex = f < 7 ? 'smugsmile' : 'grin'; o.talk = f % 7 < 4 ? .7 : .3; } else if (f < 22) { const t = q(E.back(ramp(f, 14, 18))); L = { a: 'hip', b: 'wave', t }; R = { a: 'mouth', b: 'wave', t }; ex = 'shock'; } else if (f < 67) { L = { a: 'up', b: 'wave', t: q(.5 + .5 * Math.sin(f * .5)) }; R = { a: 'wave', b: 'point', t: q(.5 + .5 * Math.sin(f * .5 + 2)) }; ex = trip ? 'shock' : 'angry'; } else if (f < 79) { L = R = 'up'; ex = 'shock'; } else { L = { a: 'up', b: 'hip', t: q(E.smooth(ramp(f, 79, 84))) }; R = { a: 'up', b: 'wave', t: q(.6 + .4 * Math.sin(f * .8)) }; ex = 'angry'; }
    const pre = f > 17 && f <= 21 ? .15 * (f - 17) / 4 : 0, land = f >= 35 && f < 40 ? .15 * (1 - (f - 35) / 5) : 0;
    act('chef', c, { expr: ex, look: q(f < 14 ? .9 : f < 22 ? -.9 : -.35), L, R, ...o, walk: run ? q((f * .6 / PI) % 1) : air ? .2 : null, squash: q(pre + land - (air ? .07 : 0)), headTilt: q(run ? Math.sin(f * .6) * 5 : f > 78 ? Math.sin(f * .9) * 4 : 0, 1) }, { roll: rx(air ? -10 * Math.sin((f - 22) / 13 * PI) : trip ? 13 * Math.sin((f - 50) / 10 * PI) : run ? Math.sin(f * .6) * 5 : 0), s: 1.05 }); }
  // street life, everyone reacts
  const R1 = f > 30;
  act('haji', { x: -1.95, y: 0, z: -7.15 }, { expr: f < 22 ? 'smugsmile' : f < 44 ? 'shock' : 'laugh', look: q(f < 22 ? -.2 : .8 - ramp(f, 36, 50) * .9), L: f > 40 ? { a: 'hang', b: 'point', t: q(E.back(ramp(f, 40, 46))) } : 'hip', R: 'hold', propR: 'istikan', headTilt: q(Math.sin(f * .3) * 3, 1), squash: q(f > 44 ? .025 * Math.sin(f * 1.1) : .01 * Math.sin(f * .2)) }, { s: .98 });
  act('lady', { x: 1.75, y: 0, z: -4.6 }, { expr: f < 36 ? 'smile' : f < 56 ? 'shock' : 'laugh', look: q(-.7 + ramp(f, 40, 60) * .4), L: f > 36 ? { a: 'hang', b: 'mouth', t: q(E.smooth(ramp(f, 36, 42))) } : 'hang', R: f > 56 ? { a: 'holdUp', b: 'point', t: 0 } : 'holdUp', propR: 'phone', headTilt: q(Math.sin(f * .25 + 1) * 4, 1), squash: q(.015 * Math.sin(f * .4)) }, { s: .95 });
  act('builder', { x: -2.2, y: .0, z: -3.6 }, { expr: f < 46 ? 'bored' : f < 64 ? 'shock' : 'laugh', look: q(.8), L: 'hip', R: f > 50 ? { a: 'hold', b: 'up', t: q(E.back(ramp(f, 50, 56))) } : 'hold', propR: 'coffee', headTilt: q(Math.sin(f * .22 + 2) * 3, 1), squash: q(f > 60 ? .025 * Math.sin(f) : 0) }, { s: 1 });
  act('teen', { x: 3.0 - f * .012, y: 0, z: -14.6 + f * .02 }, { expr: f < 24 ? 'smile' : 'shock', look: -.4, L: 'hang', R: f > 24 ? 'wave' : 'hang', walk: q((f * .05) % 1), headTilt: q(Math.sin(f * .2) * 4, 1) });
  act('lady', { x: -1.6, y: 0, z: -19 + f * .02 }, { expr: 'smile', look: .2, L: 'hang', R: 'hip', walk: q((f * .05) % 1) }, { s: .95 });
  return A; };
export const animate = (f, SETS, G) => { const { H, anim } = SETS.street, { set, rand, puff } = H, cp = camAt(f).pos; anim(f); H.fly(f, 30);
  // dust on every take-off, landing and the taxi's brakes
  puff(f, 19, 1, -10.3, .7, 5); puff(f, 31, .1, -7.7, .6, 4); puff(f, 35, 1.1, -9.8, 1, 7); puff(f, 42, -.1, -5.1, .9, 6); puff(f, 54, .2, -6, .7, 4); puff(f, 64, -2.3, -1.3, 1, 5); puff(f, 69, 1.0, -.9, 1.1, 6); puff(f, 70, -.3, 1.4, .6, 3);
  const k = kidP(f); { const t = (f - 12) / 9; if (t > 0 && t < 1) for (let i = 0; i < 7; i++) { const a = i / 7 * PI * 2 + .3, d = .42 + .45 * E.easeOut(t), o = H.bang[i]; set(o, k.x + Math.cos(a) * d, 1.5 + Math.sin(a) * d, k.z - .25, .11 * (1 - t)); o.rotation.set(0, 0, a - PI / 2); } }
  { const t = (f - 71) / 10; if (t > 0 && t < 1) for (let i = 0; i < 7; i++) { const a = PI * (.05 + i / 6 * .9), d = .55 + .5 * E.easeOut(t), o = H.bang[7 + i]; set(o, 1.05 + Math.cos(a) * d * .9, 1.75 + Math.sin(a) * d, -3.4, .13 * (1 - t)); o.rotation.set(0, 0, a - PI / 2); } }
  H.crumbs.forEach((o, i) => { const f0 = 20 + i * 6, t = (f - f0) / 14; if (t < 0 || t > 1) return; const p = kidP(f0); set(o, p.x + (rand(i + 50) - .5) * .5, 1.6 + t * 1.2 - 2.9 * t * t, p.z, .035 + .02 * rand(i)); o.scale.y *= .4; });
  // props
  const gr = E.back(ramp(f, 11, 16)); { const yaw = Math.atan2(cp[0] - k.x, cp[2] - k.z); const rl = rx(f > 18 && f < 71 ? Math.sin((f - 18) * .62) * 5 : 0), hx = k.x - Math.sin(rl) * 1.45 * Math.cos(yaw), tgt = [hx, k.y + 1.47 + (f > 18 && f < 71 ? .03 * Math.sin(f * 1.24 + .8) : 0), k.z - .02], src = [1.48, 1.08, -11.1]; H.burger.position.set(...src.map((v, i) => lerp(v, tgt[i], gr))); if (gr > 0 && gr < 1) H.burger.position.y += .25 * Math.sin(clamp(gr) * PI); H.burger.rotation.set(0, f * .02, rx(f > 18 && f < 71 ? Math.sin((f - 18) * .62) * 5 : f > 70 ? Math.sin(f * .35) * 5 : 0)); const q = f > 76 && f < 88 ? .1 * Math.sin((f - 76) / 2.6) * (1 - (f - 76) / 12) : 0; H.burger.scale.set(.6 * (1 + q), .6 * (1 - q), .6 * (1 + q)); }
  if (!H.toms[0].userData.v) H.toms.forEach(kickOf(G.P));
  H.toms.forEach((t) => { const [x, y, z, w] = tomAt(t.userData, f); t.position.set(x, y, z); t.rotation.set(w, w * .6, 0); });
  { const t = clamp((f - KICK) / 12); H.crate.position.set(-.15 - t * .5, .35 * Math.sin(t * PI), -6.6 + t * .9); H.crate.rotation.set(t * 1.2 * (1 - t) * 3, .25 + t * 1.1, 0); }
  { const x = TAXI(f), br = ramp(f, 60, 69), st = f > 70 ? Math.sin((f - 70) * .75) * Math.exp(-(f - 70) * .16) : 0; H.taxi.position.set(x, 0, -1.35); H.taxi.rotation.z = -.07 * br * (f < 70 ? 1 : 0) + .06 * st; H.taxi.visible = f > 54; H.wheels.forEach((w) => (w.rotation.x = x * 2.2)); }
};
