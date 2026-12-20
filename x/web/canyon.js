// وادي السكة: a red-rock canyon with two rival railway lines, a trestle bridge, a works camp, and a desert station.
// USE: ['canyon'] in story.js -> SETS.canyon and SETS.station. All handles in H (see the end of each set).
// x = right, y = up, z = toward the camera. Saif's line runs along z at x = WX on the west rim, the rival line at x = EX on the east rim.
import * as BGU from './lib/BufferGeometryUtils.js';
import { createKit } from './kaykit.js';
export const WX = 0, EX = 50, RAILY = 0.6, BRZ = -90, SEG = 12;
export const CANYON_LIGHT = { az: 128, el: 44, sky: '#e3ebf6', ground: '#b9ab98', hemi: 1.5, sun: '#fff0d8', sunI: 2.5, fog: '#cdd8e6', fogNear: 60, fogFar: 430, skyTop: '#4a97e6', skyHor: '#dcebfa', sat: 1.06, inkNear: 30, inkFar: 110, waterDeep: '#1f6fa0', waterShal: '#4fb4d4', glint: '#f2fbff', vig: 0.2, shadowExt: 24 };
export const SUMMER_LIGHT = { ...CANYON_LIGHT, az: 100, el: 68, sky: '#fff4dc', ground: '#d6bd9a', hemi: 1.65, sun: '#fff2c2', sunI: 3.1, fog: '#f1e2c6', fogNear: 40, fogFar: 330, skyTop: '#4aa3f0', skyHor: '#fbedd0', sat: 1.1, sunDisc: '#fff6c8', sunSize: 0.012 };
export const STATION_LIGHT = { ...CANYON_LIGHT, az: 60, el: 52, hemi: 1.7, sunI: 2.5, fog: '#d6e4f6', fogNear: 50, fogFar: 300, shadowExt: 22 };

export async function buildCanyon(E) {
  const { THREE, add, box, tbox, texM, P, col, sign } = E, PI = Math.PI, cfg = (E.cfg && E.cfg.canyon) || {};
  const merge = BGU.mergeGeometries || BGU.mergeBufferGeometries;
  const G = (parent, x = 0, y = 0, z = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); parent.add(g); return g; };
  const B = (g, w, h, d, c, x, y, z, o) => add(box(w, h, d), typeof c === 'string' ? col(c) : c, x, y, z, g, o);
  const C = (g, r1, r2, h, c, x, y, z, seg = 14) => add(new THREE.CylinderGeometry(r1, r2, h, seg), typeof c === 'string' ? col(c) : c, x, y, z, g);
  const S = (g, rad, c, x, y, z, sx = 1, sy = 1, sz = 1) => { const m = add(new THREE.SphereGeometry(rad, 14, 10), typeof c === 'string' ? col(c) : c, x, y, z, g); m.scale.set(sx, sy, sz); return m; };
  const basic = (c, o = {}) => new THREE.MeshBasicMaterial({ color: c, ...o });
  const glow = (g, geo, c, x, y, z) => { const m = new THREE.Mesh(geo, basic(c)); m.position.set(x, y, z); g.add(m); return m; };
  const r = P.rng(4242), rr = (a, b) => a + (b - a) * r();
  /** many boxes as one mesh: [w,h,d,x,y,z,ry,rx,rz] */
  const MB = (g, list, mat, o = {}) => { if (!list.length) return null; const gs = list.map(([w, h, d, x, y, z, ry = 0, rx = 0, rz = 0]) => { const b = o.t ? tbox(w, h, d, o.t) : box(w, h, d); if (rx || ry || rz) b.applyMatrix4(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(rx, ry, rz))); b.translate(x, y, z); return b; });
    const m = new THREE.Mesh(merge(gs), typeof mat === 'string' ? col(mat) : mat); m.castShadow = o.cast ?? true; m.receiveShadow = true; g.add(m); return m; };
  /** big soft blotches only: nothing fine enough to crawl when the camera drifts */
  const soft = (seed, amp = 0.07, n = 22) => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'), q = P.rng(seed); g.fillStyle = '#ffffff'; g.fillRect(0, 0, 256, 256);
    for (let i = 0; i < n; i++) { const x = q() * 256, y = q() * 256, rad = 40 + q() * 80, dk = q() < 0.6; for (const [ox, oy] of [[0, 0], [256, 0], [-256, 0], [0, 256], [0, -256]]) { const gr = g.createRadialGradient(x + ox, y + oy, 0, x + ox, y + oy, rad); gr.addColorStop(0, dk ? `rgba(120,105,90,${amp * 2})` : `rgba(255,255,255,${amp * 3})`); gr.addColorStop(1, 'rgba(160,150,140,0)'); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); } } return c; };
  const SM = (seed, color, rx = 1, ry = 1, amp) => texM(soft(seed, amp), rx, ry, color);
  const MT = cfg.theme === 'mountain', TH = (a, b) => (MT ? b : a);
  const mat = { gnd: SM(31, TH('#cbc2b3', '#a9b28f'), 3, 3), gnd2: SM(32, TH('#c5bcad', '#a2ab89'), 3, 3), ballast: SM(35, '#9d978d', 1, 6), sleeper: col('#5f4b3c'), plank: SM(37, '#d8c3a2', 2, 2, 0.05),
    mud: SM(38, TH('#e8d2aa', '#cfc8b8'), 1, 1, 0.05), cream: SM(39, '#efe6d3', 2, 1, 0.04), floor: SM(40, '#ddd5c6', 2, 6, 0.05), rail: col('#6d7178'), shine: col('#aab0b9') };
  // sandstone in four close tones, cooling and darkening with depth: the same band at the same height everywhere
  const mixc = (a, b, t) => '#' + new THREE.Color(a).lerp(new THREE.Color(b), t).getHexString();
  const TONES = MT ? ['#9d9d93', '#8c8e86', '#a7a79c', '#878a83'] : ['#bdab95', '#ad9a85', '#c6b5a0', '#a3907c'], DEEP = MT ? '#55606b' : '#66707f', STRATA = TONES;
  const rockAt = (k, n = 8) => mixc(TONES[k % 4], DEEP, Math.pow(k / (n - 1), 1.3) * 0.72);
  const rockM = Array.from({ length: 8 }, (_, k) => SM(50 + k, rockAt(k), 3, 1, 0.05));

  // ---------- shared pieces ----------
  const cloud = (g, x, y, z, s) => { const c = G(g, x, y, z); for (const [dx, dy, dz, q] of [[0, 0, 0, 1], [1.3, -0.1, 0.2, 0.75], [-1.3, -0.15, 0.1, 0.8], [0.5, 0.45, -0.2, 0.7], [-0.5, 0.35, 0.1, 0.6]]) { const m = new THREE.Mesh(new THREE.SphereGeometry(4 * q * s, 12, 8), basic('#ffffff', { fog: false })); m.position.set(dx * 4 * s, dy * 4 * s, dz * 4 * s); m.scale.y = 0.55; m.userData.ndSkip = true; c.add(m); } return c; };
  const tree = (g, x, z, h = 6) => { const p = G(g, x, 0, z), k = h / 6; C(p, 0.18 * k, 0.26 * k, 1.6 * k, '#6a4a32', 0, 0.8 * k, 0, 8); if ((Math.abs(x * 7 + z * 3) | 0) % 3) { for (let i = 0; i < 3; i++) add(new THREE.ConeGeometry((1.7 - i * 0.42) * k, 2.0 * k, 9), col(i % 2 ? '#4d7a46' : '#43703f'), 0, (1.9 + i * 1.15) * k, 0, p); } else { S(p, 1.5 * k, '#5a8a4a', 0, 2.9 * k, 0, 1, 0.9, 1); S(p, 1.0 * k, '#4f7f42', 0.8 * k, 2.4 * k, 0.4 * k); } return p; };
  const palm = (g, x, z, h = 6, lean = 0.5) => { if (MT) return tree(g, x, z, h); const p = G(g, x, 0, z); const n = 7; for (let i = 0; i < n; i++) { const t = i / (n - 1); C(p, 0.26 - t * 0.08, 0.3 - t * 0.08, h / n + 0.06, i % 2 ? '#8a6038' : '#7a5230', lean * t * t, h * (t + 0.5 / n) * (n - 1) / n, 0, 9); }
    const top = G(p, lean, h * 0.93, 0); for (let i = 0; i < 9; i++) { const a = i / 9 * PI * 2 + 0.3, f = S(top, 1, i % 2 ? '#4f9a3e' : '#3f8a36', Math.cos(a) * 1.25, -0.25, Math.sin(a) * 1.25, 1.5, 0.09, 0.36); f.rotation.set(0, -a, -0.42); }
    for (let i = 0; i < 5; i++) S(top, 0.18, '#d98a2a', Math.cos(i * 1.3) * 0.3, -0.35, Math.sin(i * 1.3) * 0.3); return p; };
  const bush = (g, x, z, s = 1) => { S(g, 0.5 * s, TH('#9a9a52', '#6f8f4e'), x, 0.25 * s, z, 1.3, 0.7, 1.1); S(g, 0.36 * s, TH('#b0a85a', '#7f9c58'), x + 0.4 * s, 0.2 * s, z + 0.2 * s, 1.1, 0.7, 1); };
  const ROCKC = MT ? ['#8f9088', '#7e8079', '#a0a096', '#88897f', '#979990'] : ['#a39480', '#8f816f', '#b5a691', '#99897a', '#ada08c']; const rock = (g, x, y, z, s) => { const m = add(new THREE.DodecahedronGeometry(s, 0), col(ROCKC[Math.floor(r() * 5)]), x, y + s * 0.25, z, g); m.scale.set(rr(0.9, 1.5), rr(0.55, 1.0), rr(0.8, 1.3)); m.rotation.y = r() * 3; return m; };
  const peak = (g, x, z, w, h) => { const m = add(new THREE.ConeGeometry(w * 0.55, h * 1.7, 7), rockM[2], x, h * 0.85, z, g, { cast: false }); m.rotation.y = r() * 3; const sn = add(new THREE.ConeGeometry(w * 0.55 * 0.3, h * 1.7 * 0.3, 7), col('#f4f6f8'), x, h * 1.7 - h * 0.255 + 0.05, z, g, { cast: false }); sn.rotation.y = m.rotation.y; const gr = add(new THREE.ConeGeometry(w * 0.62, h * 0.5, 7), col('#7d9466'), x, h * 0.25, z, g, { cast: false }); gr.rotation.y = m.rotation.y; };
  const mesa = (g, x, z, w, h, d) => { if (MT) return peak(g, x, z, Math.max(w, d), h * 1.4); const L = []; for (let i = 0; i < 5; i++) { const k = 1 - i * 0.11; rockLayer(g, w * k, h / 5, d * k, x + rr(-1, 1), h / 5 * (i + 0.5), z + rr(-1, 1), 4 - i); } return L; };
  const rockLayer = (g, w, h, d, x, y, z, ci) => add(tbox(w, h, d, 30), rockM[Math.max(0, Math.min(3, ci))], x, y, z, g, { cast: false });
  const barrel = (g, x, z, c = '#8a5a34') => { C(g, 0.34, 0.3, 0.86, c, x, 0.43, z, 12); for (const y of [0.18, 0.68]) C(g, 0.35, 0.35, 0.06, '#3a3d45', x, y, z, 12); };
  const crate = (g, x, y, z, s = 0.8, c = '#b88a54') => { const m = B(g, s, s, s, c, x, y + s / 2, z); B(g, s + 0.03, 0.08, s + 0.03, '#7a5434', x, y + s * 0.2, z); B(g, s + 0.03, 0.08, s + 0.03, '#7a5434', x, y + s * 0.8, z); m.rotation.y = r() * 0.4; return m; };
  const pole = (g, x, z) => { C(g, 0.09, 0.12, 6.2, '#6a4a32', x, 3.1, z, 8); B(g, 1.6, 0.12, 0.12, '#6a4a32', x, 5.6, z); for (const dx of [-0.6, 0.6]) C(g, 0.05, 0.07, 0.16, '#cfe8e0', x + dx, 5.74, z, 8); };
  const bunting = (g, x0, y0, z0, x1, y1, z1, n = 9) => { const cs = ['#e0412f', '#f0c040', '#2f9a8f', '#f7f4ee', '#7a4ab0']; const fl = []; for (let i = 0; i < n; i++) { const t = (i + 0.5) / n, sag = Math.sin(t * PI) * 0.45; const m = add(new THREE.ConeGeometry(0.2, 0.42, 3), col(cs[i % 5]), x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - sag - 0.2, z0 + (z1 - z0) * t, g, { cast: false }); m.rotation.x = PI; m.scale.z = 0.25; fl.push(m); } return fl; };
  /** straight track bed along z (ballast + sleepers), rails are added by the caller */
  const bed = (g, x, z0, z1, skip) => { add(tbox(4.4, 0.3, z0 - z1, 3), mat.ballast, x, 0.13, (z0 + z1) / 2, g, { cast: false }); const sl = []; for (let z = z0 - 0.4; z > z1; z -= 0.78) if (!skip || !skip(z)) sl.push([3.0, 0.15, 0.3, x + (r() - 0.5) * 0.05, 0.33, z, (r() - 0.5) * 0.04]); MB(g, sl, mat.sleeper, { cast: false }); };
  const railBox = (g, x, z0, z1, m = mat.rail) => { const a = add(box(0.14, 0.2, z0 - z1), m, x, 0.5, (z0 + z1) / 2, g); B(a, 0.07, 0.02, z0 - z1, mat.shine, 0, 0.105, 0, { cast: false }); return a; };
  /** steam train facing -z; local y = 0 is the rail top */
  const mkTrain = (par, pal, n = 2) => { const tr = G(par), W = [], loco = G(tr), dk = '#26262c';
    const wheel = (p, x, z, rad) => { const w = G(p, x, rad, z); w.userData.rad = rad; const c = C(w, rad, rad, 0.22, dk, 0, 0, 0, 18); c.rotation.z = PI / 2; const rim = C(w, rad * 0.7, rad * 0.7, 0.25, pal.wheel, 0, 0, 0, 14); rim.rotation.z = PI / 2; B(w, 0.27, rad * 1.7, 0.15, dk, 0, 0, 0); B(w, 0.27, 0.15, rad * 1.7, dk, 0, 0, 0); W.push(w); };
    B(loco, 2.2, 0.36, 7.4, dk, 0, 1.0, -0.5); const bo = C(loco, 1.02, 1.02, 4.6, pal.body, 0, 2.16, -1.5, 20); bo.rotation.x = PI / 2;
    for (const z of [-3.4, -2.1, -0.8, 0.5]) { const b = C(loco, 1.06, 1.06, 0.12, pal.trim, 0, 2.16, z, 20); b.rotation.x = PI / 2; }
    const sb = C(loco, 1.05, 1.05, 0.6, dk, 0, 2.16, -4.0, 20); sb.rotation.x = PI / 2; const fc = C(loco, 0.78, 0.78, 0.08, pal.trim, 0, 2.16, -4.32, 20); fc.rotation.x = PI / 2;
    B(loco, 0.5, 0.5, 0.5, dk, 0, 3.46, -3.85); glow(loco, new THREE.SphereGeometry(0.27, 12, 8), '#fff3a0', 0, 3.46, -4.12);
    C(loco, 0.3, 0.4, 1.1, dk, 0, 3.65, -3.0, 12); C(loco, 0.52, 0.32, 0.3, pal.trim, 0, 4.3, -3.0, 12); S(loco, 0.5, pal.trim, 0, 3.18, -1.4); S(loco, 0.34, pal.body2, 0, 3.14, -0.1, 1, 1.25, 1);
    B(loco, 2.5, 2.5, 2.4, pal.body2, 0, 2.45, 2.0); B(loco, 2.9, 0.16, 2.9, pal.roof, 0, 3.78, 2.0); B(loco, 2.56, 0.14, 2.46, pal.trim, 0, 1.5, 2.0);
    for (const sx of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 0.9), basic('#bfe3f7')); w.position.set(sx * 1.262, 2.95, 2.0); w.rotation.y = sx * PI / 2; loco.add(w); B(loco, 0.1, 0.5, 5.6, dk, sx * 1.02, 0.95, -1.4); }
    const cw = B(loco, 2.3, 0.9, 0.14, pal.trim, 0, 0.6, -4.55); cw.rotation.x = -0.62; for (const dx of [-0.8, -0.4, 0, 0.4, 0.8]) { const b = B(loco, 0.07, 0.95, 0.18, dk, dx, 0.6, -4.6); b.rotation.x = -0.62; }
    for (const z of [-2.3, -0.7, 0.9]) for (const sx of [-1, 1]) wheel(loco, sx * 0.95, z, 0.75); for (const sx of [-1, 1]) wheel(loco, sx * 0.95, -3.6, 0.45);
    B(loco, 2.3, 1.5, 3.0, pal.body2, 0, 1.95, 5.0); S(loco, 1, '#1d1b1f', 0, 2.72, 5.0, 1.0, 0.35, 1.3); B(loco, 2.36, 0.12, 3.06, pal.trim, 0, 2.6, 5.0); for (const z of [4.1, 5.9]) for (const sx of [-1, 1]) wheel(loco, sx * 0.95, z, 0.48);
    const cars = []; for (let i = 0; i < n; i++) { const c = G(tr, 0, 0, 10.7 + i * 7.7); cars.push(c);
      B(c, 2.5, 0.3, 7.0, dk, 0, 0.95, 0); B(c, 2.6, 1.05, 7.0, pal.car, 0, 1.62, 0); B(c, 2.66, 0.12, 7.06, pal.trim, 0, 2.16, 0); B(c, 2.66, 0.1, 7.06, pal.trim, 0, 1.2, 0);
      for (const sx of [-1, 1]) for (const z of [-3.4, -1.7, 0, 1.7, 3.4]) B(c, 0.12, 1.3, 0.16, pal.car, sx * 1.24, 2.8, z);
      B(c, 2.6, 0.3, 7.0, pal.car, 0, 3.56, 0); B(c, 3.0, 0.18, 7.4, pal.roof, 0, 3.8, 0); B(c, 2.1, 0.2, 6.8, pal.roof, 0, 3.97, 0); B(c, 0.3, 0.3, 0.8, dk, 0, 0.95, -3.85);
      if (pal.curtain) for (const sx of [-1, 1]) for (const z of [-2.55, -0.85, 0.85, 2.55]) B(c, 0.05, 0.34, 1.5, pal.curtain, sx * 1.2, 3.24, z, { cast: false });
      for (const z of [-2.5, 2.5]) for (const sx of [-1, 1]) wheel(c, sx * 0.95, z, 0.48); }
    const puffs = []; for (let i = 0; i < 8; i++) { const p = S(tr, 0.5, '#fbfbfb', 0, 5, -3, 1, 0.85, 1); p.userData.ndSkip = true; p.castShadow = false; puffs.push(p); }
    /** d = metres travelled (spins the wheels); f drives the smoke; k = smoke strength 0..1 */
    const run = (d, f, k = 1) => { W.forEach((w) => { w.rotation.x = -d / w.userData.rad; }); puffs.forEach((p, i) => { const t = ((f * 0.03 + i / 8) % 1); p.visible = k > 0.02; p.position.set(Math.sin(i * 2.1 + f * 0.03) * 0.3, 4.5 + t * 3.2, -3.0 + t * (2.5 + 7 * k)); p.scale.setScalar((0.5 + t * 1.5) * (0.4 + 0.6 * k)); p.scale.y *= 0.85; }); };
    return { g: tr, loco, cars, W, puffs, run }; };
  const PAL_S = { body: '#1f8a8f', body2: '#17696e', trim: '#f0c040', roof: '#2a2a30', car: '#e9d9b0', wheel: '#c8323a' };
  const PAL_R = { body: '#5c2a63', body2: '#472050', trim: '#e6c04e', roof: '#2e1a36', car: '#7a3a84', wheel: '#e6c04e', curtain: '#c8323a' };
  const kit = await createKit(E);
  const SETS = {};

  // ================= CANYON =================
  { const g = new THREE.Group(), H = { s: {} }; SETS.canyon = { g, H };
    // plateaus
    add(tbox(170, 1, 440, 30), mat.gnd, -79, -0.5, -70, g, { cast: false }); add(tbox(170, 1, 440, 30), mat.gnd2, 129, -0.5, -70, g, { cast: false });
    // canyon walls: stacked strata, stepping in as they go down
    for (const side of [-1, 1]) { const lists = rockM.map(() => []), LH = 8.3; let z = 150; while (z > -290) { const len = rr(26, 58), butt = r() < 0.3 ? rr(1.5, 3.2) : 0; for (let k = 0; k < 8; k++) { const inset = k * 1.35 + rr(0, 0.9) + butt * (k > 1 ? 1 : 0.3); const x = side < 0 ? 6 + inset - 15 : 44 - inset + 15; lists[k].push([30, LH + 0.02, len + 0.2, x, -0.06 - LH / 2 - k * LH, z - len / 2]); } z -= len; }
      lists.forEach((L, k) => MB(g, L, rockM[k], { t: 30, cast: false })); }
    // rim lips and loose rocks along both edges
    for (let z = 60; z > -240; z -= rr(7, 15)) { rock(g, 5.0 + rr(-0.5, 0.4), 0.05, z, rr(0.5, 1.1)); rock(g, 45.0 + rr(-0.4, 0.5), 0.05, z + rr(-3, 3), rr(0.5, 1.1)); }
    // the abyss: blue floor, a thin river and haze sheets so the bottom is never seen
    B(g, 60, 0.4, 460, TH('#44586c', '#3f5f5a'), 25, -66.6, -70, { cast: false }); const riv = new THREE.Mesh(box(MT ? 9 : 5, 0.1, 460), basic(TH('#86b4d2', '#8fd0d6'))); riv.position.set(25, -65.7, -70); g.add(riv);
    for (const [y, o] of [[-22, 0.22], [-34, 0.3], [-46, 0.38], [-57, 0.5]]) { const hz = new THREE.Mesh(new THREE.PlaneGeometry(50, 460), basic(TH('#8fa2b6', '#9fb8b4'), { transparent: true, opacity: o, depthWrite: false })); hz.rotation.x = -PI / 2; hz.position.set(25, y, -70); hz.userData.ndSkip = true; g.add(hz); }
    // far mesas and buttes
    for (const [x, z, w, h, d] of [[-70, -150, 60, 34, 50], [-120, -40, 50, 26, 70], [-60, -260, 90, 44, 40], [120, -170, 70, 38, 60], [150, -30, 50, 28, 80], [110, -280, 100, 48, 40], [25, -330, 140, 30, 30], [-34, -70, 16, 15, 20], [-40, 22, 20, 12, 26], [86, -80, 18, 17, 22], [92, 10, 24, 13, 30], [-30, -120, 12, 20, 12], [78, -140, 12, 23, 12]]) mesa(g, x, z, w, h, d);
    H.clouds = []; for (let i = 0; i < 9; i++) H.clouds.push(cloud(g, -160 + i * 42, 62 + (i % 3) * 12, -210 - (i % 2) * 50, 1.3 + (i % 3) * 0.5));
    // ---- Saif's line (west rim): rails in 12 m lengths with a real gap at every joint
    bed(g, WX, 54, -210); H.srails = []; const plates = [], bolts = [];
    for (let zc = 48; zc > -208; zc -= SEG) for (const sx of [-1, 1]) { const m = railBox(g, WX + sx * 0.76, zc + SEG / 2, zc - SEG / 2); H.srails.push(m); const zj = zc - SEG / 2; plates.push([0.05, 0.13, 0.8, WX + sx * 0.865, 0.47, zj]); for (const dz of [-0.28, -0.12, 0.12, 0.28]) bolts.push([0.05, 0.05, 0.05, WX + sx * 0.9, 0.47, zj + dz]); }
    MB(g, plates, '#3f4248'); MB(g, bolts, '#c9ced6', { cast: false });
    H.setGap = (gp) => H.srails.forEach((m) => { m.scale.z = (SEG - gp) / SEG; });
    H.marks = []; for (let zj = 30; zj > -70; zj -= SEG) { const p = G(g, WX + 2.5, 0, zj); C(p, 0.05, 0.06, 1.3, '#f7f4ee', 0, 0.65, 0, 8); sign(['١٢ م'], 0.86, 0.5, p, 0, 1.5, 0, { bg: '#f0c040', fg: '#22201c', frameCol: '#22201c', frame: 0.08, depth: 0.05 }); H.marks.push(p); }
    for (let z = 46; z > -200; z -= 18) if (z > 24 || z < -20) pole(g, WX - 3.6, z); for (const dx of [-0.6, 0.6]) B(g, 0.025, 0.025, 246, '#3a3d45', WX - 3.6 + dx, 5.7, -77, { cast: false });
    // works camp on the west rim
    const pile = G(g, -5.2, 0, -9.5); H.pile = pile; for (let i = 0; i < 3; i++) for (let k = 0; k < 5 - i; k++) { const s = B(pile, 0.3, 0.16, 3.0, mat.sleeper, -0.75 + k * 0.36 + i * 0.18, 0.08 + i * 0.16, 0); s.rotation.y = (r() - 0.5) * 0.06; }
    const rst = G(g, -3.4, 0, 9); for (let i = 0; i < 3; i++) for (let k = 0; k < 4 - i; k++) railBox(rst, -0.4 + k * 0.26 + i * 0.13, 5, -5).position.y = 0.1 + i * 0.2;
    for (const [x, z] of [[-6.4, -4], [-7.1, -4.6], [-6.6, -5.4], [-8.2, 3]]) barrel(g, x, z); crate(g, -7.6, 0, -1.2, 0.9); crate(g, -7.4, 0.9, -1.25, 0.6, '#c99a5e'); crate(g, -8.6, 0, -0.6, 0.7);
    await kit.put('city', 'watertower', g, -17, 0, -26, 4.2, 0.4);
    // a wheelbarrow and a lantern
    { const wb = G(g, -3.6, 0, -2.6); B(wb, 0.7, 0.3, 1.0, '#5a7a8a', 0, 0.55, 0); const w = C(wb, 0.25, 0.25, 0.1, '#26262c', 0, 0.25, -0.65, 12); w.rotation.z = PI / 2; for (const sx of [-1, 1]) { const b = B(wb, 0.05, 0.05, 1.3, '#7a5434', sx * 0.3, 0.5, 0.55); b.rotation.x = 0.2; } wb.rotation.y = 0.5; }
    for (const [x, z, c] of [[-11, -14, '#f7f0dc'], [-15, -8, '#e9d9b0'], [-13.5, -19, '#f7f0dc']]) { const t = add(new THREE.ConeGeometry(2.1, 2.5, 4), col(c), x, 1.25, z, g); t.rotation.y = PI / 4 + r() * 0.3; B(g, 0.5, 1.1, 0.06, '#5a3a24', x, 0.55, z + 1.52); C(g, 0.04, 0.04, 0.5, '#7a5434', x, 2.7, z, 6); }
    for (const [x, z, h] of [[-9, 16, 6.5], [-16.5, 3, 7.5], [-20, -14, 6], [-11, -44, 7], [-22, 26, 6.5], [-7.5, -62, 6], [-18, -70, 7.5]]) palm(g, x, z, h, x % 2 ? 0.6 : -0.5);
    if (MT) { for (let i = 0; i < 34; i++) tree(g, rr(-70, -24), rr(-170, 30), rr(5, 9)); for (let i = 0; i < 30; i++) tree(g, rr(EX + 24, EX + 70), rr(-170, 30), rr(5, 9)); }
    for (let i = 0; i < 26; i++) bush(g, rr(-40, -3.5), rr(-120, 40), rr(0.7, 1.5)); for (let i = 0; i < 16; i++) rock(g, rr(-36, -4), 0.05, rr(-110, 40), rr(0.25, 0.6));
    sign(['شركة سكك الرافدين'], 4.4, 0.95, g, -4.6, 3.3, -20, { bg: '#1f8a8f', fg: '#fff6d8', frameCol: '#f0c040', frame: 0.16 }); for (const dx of [-1.8, 1.8]) C(g, 0.08, 0.1, 2.9, '#6a4a32', -4.6 + dx, 1.45, -20.06, 8);
    // the contract stage: first line home takes it all
    { const st = G(g, -10.5, 0, -33); H.stage = st; B(st, 7.0, 0.6, 4.2, mat.plank, 0, 0.3, 0); for (const sx of [-1, 1]) { B(st, 0.22, 6.3, 0.22, '#7a2a2a', sx * 3.3, 3.15, -1.9); S(st, 0.24, '#f0c040', sx * 3.3, 6.4, -1.9); } B(st, 1.4, 0.2, 0.7, mat.plank, 0, -0.2, 2.4); B(st, 1.4, 0.2, 0.7, mat.plank, 0, 0.05, 2.25);
      sign(['أول خط يوصل', 'ياخذ شغل البلد كله!'], 6.0, 2.1, st, 0, 4.2, -1.9, { bg: '#fbf3dc', fg: '#22201c', accent: ['#c8323a', '#16324f'], frameCol: '#7a2a2a', frame: 0.2 }); bunting(st, -3.3, 6.25, -1.7, 3.3, 6.25, -1.7, 11);
      H.bags = []; for (const [x, y, z, s] of [[-2.2, 0.6, 0.6, 1], [-1.5, 0.6, 0.9, 0.9], [-2.6, 0.6, 1.3, 0.8], [-1.9, 1.25, 0.75, 0.8], [2.1, 0.6, 0.7, 1], [2.7, 0.6, 1.2, 0.85], [2.3, 1.25, 0.9, 0.75]]) { const bg = G(st, x, y, z); S(bg, 0.45 * s, '#c9a66a', 0, 0.36 * s, 0, 1, 0.85, 1); C(bg, 0.1 * s, 0.2 * s, 0.22 * s, '#c9a66a', 0, 0.78 * s, 0, 8); C(bg, 0.14 * s, 0.14 * s, 0.05, '#7a2a2a', 0, 0.7 * s, 0, 8); const d = glow(bg, new THREE.CircleGeometry(0.17 * s, 12), '#2f8a4a', 0, 0.36 * s, 0.4 * s); d.userData.ndSkip = true; H.bags.push(bg); }
      H.coins = []; for (let i = 0; i < 14; i++) { const c = C(st, 0.13, 0.13, 0.04, '#f2c230', 0, 0, 0, 10); c.castShadow = false; H.coins.push(c); }
      const pd = G(st, 0, 0.6, 0.9); B(pd, 1.0, 1.05, 0.6, '#7a2a2a', 0, 0.52, 0); B(pd, 1.15, 0.08, 0.72, '#5a1f1f', 0, 1.08, 0); H.contract = sign(['عقد', 'الدولة'], 0.62, 0.8, st, 0, 2.2, 1.25, { bg: '#fbf8ee', fg: '#16324f', frameCol: '#c9a23a', frame: 0.07, depth: 0.03 }); }
    // a mud-brick house with the door that swells in summer, a thermometer and a calendar on its wall
    { const h = G(g, -12.5, 0, 6); H.house = h; add(tbox(6.2, 3.4, 4.4, 2), mat.mud, 0, 1.7, 0, h); B(h, 6.6, 0.3, 4.8, '#c99a66', 0, 3.5, 0); for (let i = 0; i < 7; i++) { const b = C(h, 0.09, 0.09, 0.9, '#7a5434', -2.7 + i * 0.9, 3.15, 2.45, 8); b.rotation.x = PI / 2; }
      B(h, 1.5, 2.5, 0.16, '#5a3a24', -1.2, 1.25, 2.18); H.doorG = G(h, -1.2, 1.25, 2.3); H.door = B(H.doorG, 1.22, 2.3, 0.1, '#2f8a8f', 0, 0, 0); for (const y of [-0.6, 0.55]) B(H.doorG, 1.0, 0.8, 0.03, '#267378', 0, y, 0.06, { cast: false }); H.knob = S(H.doorG, 0.07, '#f0c040', 0.42, -0.05, 0.1);
      B(h, 1.3, 1.1, 0.12, '#5a3a24', 1.5, 2.0, 2.2); glow(h, new THREE.PlaneGeometry(1.06, 0.86), '#3a5a8a', 1.5, 2.0, 2.27); for (const sx of [-1, 1]) B(h, 0.5, 1.0, 0.06, '#2f8a8f', 1.5 + sx * 0.92, 2.0, 2.26); B(h, 1.5, 0.12, 0.3, '#c99a66', 1.5, 1.38, 2.3);
      B(h, 1.6, 0.14, 0.5, '#7a5434', 2.4, 0.45, 2.75); for (const dx of [-0.7, 0.7]) B(h, 0.1, 0.45, 0.4, '#5a3a24', 2.4 + dx, 0.22, 2.75); S(h, 0.36, '#c8703a', -2.6, 0.42, 2.7, 1, 1.25, 1); C(h, 0.16, 0.2, 0.2, '#c8703a', -2.6, 0.92, 2.7, 10);
      const th = G(h, 0.15, 2.05, 2.23); H.thermo = th; B(th, 0.46, 1.6, 0.06, '#fbf8ee', 0, 0, 0); B(th, 0.5, 0.1, 0.08, '#5a3a24', 0, 0.82, 0); B(th, 0.5, 0.1, 0.08, '#5a3a24', 0, -0.82, 0); glow(th, new THREE.PlaneGeometry(0.1, 1.16), '#dfe6ee', 0, 0.06, 0.035);
      H.mercury = glow(th, new THREE.PlaneGeometry(0.075, 1), '#e0282f', 0, -0.5, 0.04); H.mercury.geometry.translate(0, 0.5, 0); glow(th, new THREE.CircleGeometry(0.11, 14), '#e0282f', 0, -0.6, 0.042); for (let i = 0; i < 7; i++) glow(th, new THREE.PlaneGeometry(0.1, 0.018), '#22201c', 0.15, -0.42 + i * 0.16, 0.036);
      H.cal = G(h, 0.15, 3.0, 2.24); H.calA = sign(['أيار'], 0.9, 0.62, H.cal, 0, 0, 0, { bg: '#fbf8ee', fg: '#16324f', frameCol: '#c8323a', frame: 0.1, depth: 0.04 }); H.calB = sign(['تموز'], 0.9, 0.62, H.cal, 0, 0, 0, { bg: '#fbf8ee', fg: '#c8323a', frameCol: '#c8323a', frame: 0.1, depth: 0.04 }); }
    // ---- rival line (east rim): welded smooth, with a zone that buckles in the heat
    const ZA = -4, ZB = -34; bed(g, EX, 54, -210, (z) => z < ZA && z > ZB); H.rmat = new THREE.MeshToonMaterial({ gradientMap: E.grad, color: '#7d8188' });
    for (const sx of [-1, 1]) { railBox(g, EX + sx * 0.76, 54, ZA, H.rmat); railBox(g, EX + sx * 0.76, ZB, -210, H.rmat); }
    H.rseg = []; for (let z = ZA - 0.5; z > ZB; z -= 1) for (const sx of [-1, 1]) { const m = add(box(0.14, 0.2, 1.1), H.rmat, EX + sx * 0.76, 0.5, z, g); B(m, 0.07, 0.02, 1.1, mat.shine, 0, 0.105, 0, { cast: false }); H.rseg.push({ m, z, sx }); }
    H.rsl = []; for (let z = ZA - 0.4; z > ZB; z -= 0.78) H.rsl.push({ m: B(g, 3.0, 0.15, 0.3, mat.sleeper, EX, 0.33, z), z });
    const off = (z, b) => { const u = (ZA - z) / (ZA - ZB); return u < 0 || u > 1 ? 0 : b * 1.55 * Math.sin(PI * u) * Math.sin(u * PI * 5.0); };
    H.buckle = (b) => { H.rseg.forEach((s) => { const o = off(s.z, b), th = Math.atan(off(s.z - 0.5, b) - off(s.z + 0.5, b)); s.m.position.x = EX + s.sx * 0.76 * Math.cos(th) + o; s.m.position.y = 0.5 + Math.abs(o) * 0.1; s.m.rotation.y = -th; }); H.rsl.forEach((s) => { const o = off(s.z, b), th = Math.atan(off(s.z - 0.5, b) - off(s.z + 0.5, b)); s.m.position.x = EX + o * 0.92; s.m.rotation.y = -th + Math.sin(s.z * 7) * 0.25 * b; }); };
    H.heat = (k) => { H.rmat.color.set('#7d8188').lerp(new THREE.Color('#ff6a1e'), k); };
    for (let z = 46; z > -200; z -= 18) pole(g, EX + 3.6, z); for (const dx of [-0.6, 0.6]) B(g, 0.025, 0.025, 246, '#3a3d45', EX + 3.6 + dx, 5.7, -77, { cast: false });
    // pressure arrows and popping bolts for "nowhere to expand"
    H.arrows = []; for (const s of [-1, 1]) { const a = G(g, EX - 0.76, 1.35, -19 + s * 1.5); const sh = B(a, 0.16, 0.16, 1.0, '#e8202c', 0, 0, 0); const hd = add(new THREE.ConeGeometry(0.26, 0.5, 4), col('#e8202c'), 0, 0, -s * 0.72, a); hd.rotation.x = -s * PI / 2; a.userData.s = s; a.visible = false; H.arrows.push(a); }
    H.pops = []; for (let i = 0; i < 10; i++) { const b = S(g, 0.07, '#c9ced6', 0, 0, 0); b.visible = false; b.castShadow = false; H.pops.push(b); }
    // rival works: crane with a hanging rail, the finish arch, their sign, a fancy tent
    { const cr = G(g, EX + 4.6, 0, 22); H.crane = cr; B(cr, 2.4, 0.5, 2.4, '#3a3d45', 0, 0.25, 0); const L = []; for (const sx of [-1, 1]) for (const sz of [-1, 1]) L.push([0.14, 8, 0.14, sx * 0.6, 4.5, sz * 0.6]); for (let y = 1.2; y < 8.4; y += 1.2) { for (const s of [-1, 1]) { L.push([1.34, 0.08, 0.08, 0, y, s * 0.6]); L.push([0.08, 0.08, 1.34, s * 0.6, y, 0]); L.push([1.75, 0.07, 0.07, 0, y + 0.6, s * 0.6, 0, 0, 0.74 * (Math.round(y / 1.2) % 2 ? 1 : -1)]); } } MB(cr, L, '#f0c040');
      B(cr, 1.5, 1.2, 1.5, '#e0a020', 0, 8.9, 0); const jib = G(cr, 0, 9.2, 0); H.jib = jib; MB(jib, [[7.4, 0.2, 0.2, -3.2, 0.5, 0.3], [7.4, 0.2, 0.2, -3.2, 0.5, -0.3], [7.4, 0.16, 0.16, -3.2, 1.2, 0], [3.0, 0.3, 0.6, 1.9, 0.5, 0], [1.2, 0.9, 0.9, 3.0, 0.3, 0]].concat(Array.from({ length: 9 }, (_, i) => [0.1, 0.75, 0.1, -6.4 + i * 0.8, 0.85, 0, 0, 0, i % 2 ? 0.5 : -0.5])), '#f0c040');
      H.cable = B(jib, 0.04, 1, 0.04, '#26262c', -4.6, 0, 0); H.cable.geometry.translate(0, -0.5, 0); H.hang = G(jib, -4.6, -6, 0); const hr = railBox(H.hang, 0, 3, -3, H.rmat); hr.position.y = 0; for (const z of [-1.6, 1.6]) { const t = add(new THREE.TorusGeometry(0.2, 0.035, 6, 12), col('#26262c'), 0, 0.2, z, H.hang); t.rotation.y = PI / 2; } }
    { const ar = G(g, EX, 0, -46); H.arch = ar; for (const sx of [-1, 1]) { B(ar, 0.4, 6.4, 0.4, '#5c2a63', sx * 3.2, 3.2, 0); S(ar, 0.34, '#e6c04e', sx * 3.2, 6.6, 0); } sign(['خط الحاج غني', 'الأول!'], 6.0, 1.7, ar, 0, 5.6, 0, { bg: '#5c2a63', fg: '#f6e7b0', accent: ['#f6e7b0', '#ffd23f'], frameCol: '#e6c04e', frame: 0.18 }); bunting(ar, -3.1, 4.6, 0.25, 3.1, 4.6, 0.25, 9);
      H.ribbon = B(ar, 6.2, 0.22, 0.03, '#e8202c', 0, 1.5, 0.3, { cast: false }); H.spike = G(g, EX + 0.76, 0.62, -40.5); C(H.spike, 0.11, 0.03, 0.5, '#f2c230', 0, 0.25, 0, 8); C(H.spike, 0.2, 0.2, 0.08, '#f2c230', 0, 0.52, 0, 10); }
    sign(['شركة الحاج غني للسكك'], 4.8, 0.95, g, EX + 5.0, 3.4, -12, { bg: '#5c2a63', fg: '#f6e7b0', frameCol: '#e6c04e', frame: 0.16 }); for (const dx of [-2, 2]) C(g, 0.08, 0.1, 3.0, '#6a4a32', EX + 5.0 + dx, 1.5, -12.06, 8);
    { const t = add(new THREE.ConeGeometry(2.6, 3.0, 6), col('#7a3a84'), EX + 9, 1.5, -22, g); for (let i = 0; i < 6; i++) { const b = B(g, 0.12, 3.1, 0.06, '#e6c04e', EX + 9 + Math.cos(i * PI / 3) * 1.3, 1.55, -22 + Math.sin(i * PI / 3) * 1.3); b.lookAt(EX + 9, 9, -22); } S(g, 0.2, '#e6c04e', EX + 9, 3.1, -22); }
    { const rs = G(g, EX + 3.4, 0, -4); for (let i = 0; i < 2; i++) for (let k = 0; k < 3 - i; k++) railBox(rs, -0.3 + k * 0.26 + i * 0.13, 5, -5, H.rmat).position.y = 0.1 + i * 0.2; }
    for (const [x, z] of [[EX + 6.6, 2], [EX + 7.3, 1.2], [EX + 6.2, -28]]) barrel(g, x, z, '#6a3a74'); crate(g, EX + 7.4, 0, -5, 0.9, '#a86ab0'); crate(g, EX + 6.3, 0, 12, 0.8);
    for (const [x, z, h] of [[EX + 9, 12, 6.5], [EX + 15, -8, 7.5], [EX + 11, -52, 6.5], [EX + 20, 22, 7], [EX + 8, -70, 6]]) palm(g, x, z, h, 0.5);
    for (let i = 0; i < 22; i++) bush(g, EX + rr(3.6, 40), rr(-120, 40), rr(0.7, 1.5)); for (let i = 0; i < 12; i++) rock(g, EX + rr(4, 36), 0.05, rr(-110, 40), rr(0.25, 0.6));
    H.block = G(g, EX, 0, -2.2); for (const sx of [-1, 1]) B(H.block, 0.14, 1.4, 0.14, '#f7f4ee', sx * 1.9, 0.7, 0); for (let i = 0; i < 7; i++) B(H.block, 0.58, 0.3, 0.1, i % 2 ? '#f7f4ee' : '#e8202c', -1.74 + i * 0.58, 1.15, 0); sign(['الخط مسدود!'], 2.6, 0.8, H.block, 0, 2.1, 0, { bg: '#e8202c', fg: '#ffffff', frameCol: '#7a0e16', frame: 0.14 }); H.block.visible = false;
    // ---- trestle bridge across the canyon (track runs along x)
    { const br = G(g, 25, 0, BRZ); H.bridge = br; B(br, 40, 0.5, 4.6, mat.plank, 0, 0.05, 0); const sl = []; for (let x = -19.6; x < 19.8; x += 0.78) sl.push([0.3, 0.15, 3.0, x, 0.38, 0]); MB(br, sl, mat.sleeper, { cast: false });
      for (const sz of [-1, 1]) { const a = add(box(40, 0.2, 0.14), H.rmat, 0, 0.5, sz * 0.76, br); B(a, 40, 0.02, 0.07, mat.shine, 0, 0.105, 0, { cast: false }); B(br, 40, 0.14, 0.14, '#7a2a2a', 0, 1.5, sz * 2.25); for (let x = -19.5; x <= 19.5; x += 1.5) B(br, 0.1, 1.2, 0.1, '#7a2a2a', x, 0.9, sz * 2.25); }
      const L = []; for (const tx of [-13.5, -4.5, 4.5, 13.5]) { for (const sx of [-1, 1]) for (const sz of [-1, 1]) L.push([0.42, 66, 0.42, tx + sx * 1.7, -33, sz * 1.9, 0, 0, sx * -0.018]); for (let y = -5; y > -64; y -= 8) { for (const s of [-1, 1]) { L.push([4.2, 0.3, 0.3, tx, y, s * 1.9]); L.push([0.3, 0.3, 4.0, tx + s * (1.7 + (-y) * 0.018), y, 0]); L.push([5.6, 0.22, 0.22, tx, y + 4, s * 1.9, 0, 0, s * 0.95]); L.push([5.6, 0.22, 0.22, tx, y + 4, s * 1.9, 0, 0, -s * 0.95]); } } }
      for (const sz of [-1, 1]) { for (let x = -18; x <= 18; x += 4.5) L.push([4.9, 0.2, 0.2, x + 2.25 > 18 ? 18 : x, -2.4, sz * 2.0, 0, 0, (Math.round(x / 4.5) % 2 ? 0.6 : -0.6)]); L.push([40, 0.3, 0.3, 0, -4.6, sz * 2.0]); } MB(br, L, '#8a3a2c', { cast: false }); }
    // trains
    H.st = mkTrain(g, PAL_S, 2); H.st.g.position.set(WX, RAILY, -160); H.rt = mkTrain(g, PAL_R, 2); H.rt.g.position.set(EX, RAILY, 60); H.bt = mkTrain(g, PAL_R, 2); H.bt.g.position.set(60, RAILY, BRZ); H.bt.g.rotation.y = PI / 2;
    // hook props: a hacksaw and sparks; tik-tak words; steam, sweat and dust
    { const sw = G(g, 0.76, 0.75, 6); H.saw = sw; B(sw, 0.03, 0.09, 1.1, '#dfe4ea', 0, 0, 0); B(sw, 0.05, 0.05, 1.2, '#c8323a', 0, 0.36, 0); for (const s of [-1, 1]) B(sw, 0.05, 0.4, 0.05, '#c8323a', 0, 0.18, s * 0.58); const hd = B(sw, 0.07, 0.34, 0.14, '#7a5434', 0, 0.06, 0.74); hd.rotation.x = 0.3; sw.visible = false; }
    H.sparks = []; for (let i = 0; i < 12; i++) { const s = glow(g, box(0.05, 0.05, 0.16), i % 3 ? '#ffb020' : '#fff2a0', 0, 0, 0); s.visible = false; s.userData.ndSkip = true; H.sparks.push(s); }
    H.tik = ['تِك', 'تَك', 'تِك', 'تَك'].map((t, i) => { const s = sign([t], 1.25, 0.8, g, 0, 0, 0, { bg: i % 2 ? '#ffd23f' : '#ff7a3a', fg: '#22201c', frameCol: '#22201c', frame: 0.12, depth: 0.06 }); s.visible = false; return s; });
    H.shout = sign(['خرّبت سكّتي!'], 2.5, 0.85, g, 0, 0, 0, { bg: '#fff6d8', fg: '#c8202c', frameCol: '#22201c', frame: 0.12, depth: 0.06 }); H.shout.visible = false;
    H.steam = []; for (let i = 0; i < 6; i++) { const s = S(g, 0.16, '#ffffff', 0, 0, 0); s.userData.ndSkip = true; s.castShadow = false; s.visible = false; H.steam.push(s); }
    H.drops = []; for (let i = 0; i < 5; i++) { const s = S(g, 0.06, '#8fd0f5', 0, 0, 0, 0.8, 1.3, 0.8); s.castShadow = false; s.visible = false; H.drops.push(s); }
    H.dust = []; for (let i = 0; i < 10; i++) { const s = S(g, 0.3, '#f0d2a8', 0, 0, 0, 1, 0.7, 1); s.userData.ndSkip = true; s.castShadow = false; s.visible = false; H.dust.push(s); }
    H.feeler = G(g, 0, 0, 0); B(H.feeler, 0.5, 0.012, 0.11, '#f0c040', 0.2, 0, 0); B(H.feeler, 0.16, 0.05, 0.14, '#c8323a', 0.5, 0, 0); H.feeler.visible = false;
    H.stone = rock(g, 0, 0, 0, 0.3); H.stone.visible = false;
    H.birds = []; for (let i = 0; i < 6; i++) { const b = G(g); for (const s of [-1, 1]) { const w = B(b, 0.55, 0.03, 0.2, '#2a2a30', s * 0.27, 0, 0, { cast: false }); w.userData.s = s; } H.birds.push(b); }
    H.weeds = []; for (let i = 0; i < 3; i++) { const w = add(new THREE.IcosahedronGeometry(0.34, 0), col('#b89a5a'), 0, 0.34, 0, g); H.weeds.push(w); }
    SETS.canyon.reset = () => { H.setGap(0.16); H.buckle(0); H.heat(0); for (const k of ['saw', 'shout', 'feeler', 'stone', 'block']) H[k].visible = false; H.arrows.forEach((a) => (a.visible = false)); for (const k of ['sparks', 'tik', 'steam', 'drops', 'dust', 'pops', 'coins']) H[k].forEach((o) => (o.visible = false)); H.marks.forEach((m) => (m.visible = true)); H.calA.visible = true; H.calB.visible = false; H.mercury.scale.y = 0.45; H.doorG.scale.set(1, 1, 1); H.doorG.rotation.set(0, 0, 0); H.ribbon.visible = true; H.hang.position.y = -6; };
    SETS.canyon.anim = (f) => { H.clouds.forEach((c, i) => { c.position.x = -160 + ((i * 42 + f * 0.05) % 380); }); H.birds.forEach((b, i) => { const a = f * 0.018 + i * 1.05, rad = 16 + i * 3; b.position.set(25 + Math.cos(a) * rad, 13 + i * 1.4 + Math.sin(f * 0.05 + i) * 0.8, -40 + Math.sin(a) * rad * 1.6); b.rotation.y = -a; b.children.forEach((w) => { w.rotation.z = w.userData.s * Math.sin(f * 0.5 + i) * 0.6; }); });
      H.weeds.forEach((w, i) => { const t = (f * 0.03 + i * 0.37) % 1; w.position.set(-3 - i * 2.2 - t * 9, 0.34 + Math.abs(Math.sin(t * 18)) * 0.25, 20 - i * 16 - t * 4); w.rotation.set(f * 0.2, 0, f * 0.15); });
      H.bags.forEach((b, i) => { b.rotation.z = Math.sin(f * 0.07 + i) * 0.04; }); };
  }

  // ================= STATION =================
  { const g = new THREE.Group(), H = { s: {} }; SETS.station = { g, H }; const PY = 0.9;
    add(tbox(260, 1, 260, 30), mat.gnd, 0, -0.5, -30, g, { cast: false });
    add(tbox(13, PY, 50, 30), mat.floor, 0, PY / 2, -8, g); B(g, 13.3, 0.14, 50.3, '#7a5434', 0, PY - 0.14, -8, { cast: false }); for (const sx of [-1, 1]) B(g, 0.3, 0.05, 50, '#f0c040', sx * 6.2, PY + 0.03, -8, { cast: false });
    for (const sx of [-1, 1]) { bed(g, sx * 9.3, 40, -80); for (const s2 of [-1, 1]) railBox(g, sx * 9.3 + s2 * 0.76, 40, -80); }
    // canopy
    const L = [], RF = []; for (let z = 12; z >= -28; z -= 8) { for (const sx of [-1, 1]) { L.push([0.26, 4.6, 0.26, sx * 4.6, PY + 2.3, z]); L.push([0.5, 0.2, 0.5, sx * 4.6, PY + 0.1, z]); L.push([1.6, 0.14, 0.14, sx * 5.2, PY + 4.2, z, 0, 0, sx * -0.6]); } L.push([11.6, 0.2, 0.2, 0, PY + 4.6, z]); L.push([0.16, 1.2, 0.16, 0, PY + 5.2, z]); }
    MB(g, L, '#2f6f6a'); for (const sx of [-1, 1]) RF.push([6.6, 0.14, 46, sx * 3.1, PY + 5.3, -8, 0, 0, sx * -0.2]); MB(g, RF, '#f7e8c6', { cast: false }); B(g, 0.4, 0.3, 46.2, '#8a3a2c', 0, PY + 5.98, -8);
    H.lamps = []; for (let z = 8; z >= -24; z -= 8) { const l = G(g, 0, PY + 4.5, z + 4); B(l, 0.03, 0.9, 0.03, '#26262c', 0, -0.45, 0, { cast: false }); glow(l, new THREE.SphereGeometry(0.22, 10, 8), '#fff0b8', 0, -1.0, 0); C(l, 0.34, 0.1, 0.2, '#2f6f6a', 0, -0.8, 0, 10); H.lamps.push(l); }
    H.bunt = bunting(g, -4.6, PY + 4.3, 12.2, 4.6, PY + 4.3, 12.2, 13);
    // hanging platform signs (face +z): the quiet train to the left, the tik-tak line to the right
    H.sgnQ = G(g, -1.75, PY + 3.5, 1.0); sign(['القطار الهادي'], 2.7, 0.8, H.sgnQ, 0, 0, 0, { bg: '#5c2a63', fg: '#f6e7b0', frameCol: '#e6c04e', frame: 0.12 }); for (const dx of [-1, 1]) B(H.sgnQ, 0.03, 0.8, 0.03, '#26262c', dx, 0.8, 0);
    H.sgnT = G(g, 1.75, PY + 3.5, 1.0); sign(['خط التِك تَك'], 2.7, 0.8, H.sgnT, 0, 0, 0, { bg: '#1f8a8f', fg: '#fff6d8', frameCol: '#f0c040', frame: 0.12 }); for (const dx of [-1, 1]) B(H.sgnT, 0.03, 0.8, 0.03, '#26262c', dx, 0.8, 0);
    // station building at the back
    { const b = G(g, 0, 0, -40); add(tbox(30, 10, 7, 3), mat.cream, 0, 5, 0, b); B(b, 31, 0.5, 7.6, '#c8573a', 0, 10.2, 0); B(b, 12, 3.2, 7.2, mat.cream, 0, 11.8, 0); B(b, 12.8, 0.5, 7.8, '#c8573a', 0, 13.6, 0);
      const ck = G(b, 0, 11.9, 3.62); C(ck, 1.25, 1.25, 0.14, '#2f6f6a', 0, 0, 0, 24).rotation.x = PI / 2; glow(ck, new THREE.CircleGeometry(1.08, 24), '#fbf8ee', 0, 0, 0.08); H.hands = [G(ck, 0, 0, 0.1), G(ck, 0, 0, 0.11)]; glow(H.hands[0], new THREE.PlaneGeometry(0.1, 0.9), '#22201c', 0, 0.4, 0); glow(H.hands[1], new THREE.PlaneGeometry(0.07, 0.6), '#c8323a', 0, 0.26, 0);
      sign(['محطة الوادي'], 9.0, 1.3, b, 0, 9.1, 3.56, { bg: '#2f6f6a', fg: '#fff6d8', frameCol: '#f0c040', frame: 0.16 });
      for (let i = 0; i < 6; i++) { const x = -12.5 + i * 5; if (i === 2 || i === 3) continue; B(b, 2.2, 3.6, 0.12, '#7a5434', x, 4.6, 3.52); glow(b, new THREE.PlaneGeometry(1.9, 3.3), '#2f4f7a', x, 4.6, 3.59); B(b, 0.08, 3.3, 0.06, '#7a5434', x, 4.6, 3.6); B(b, 1.9, 0.08, 0.06, '#7a5434', x, 5.2, 3.6); const ar = C(b, 1.1, 1.1, 0.12, '#7a5434', x, 6.4, 3.52, 16); ar.rotation.x = PI / 2; ar.scale.y = 1; }
      B(b, 3.6, 5.4, 0.14, '#5a3a24', 0, 2.7 + PY, 3.52); glow(b, new THREE.PlaneGeometry(3.2, 5.0), '#3a2a20', 0, 2.7 + PY, 3.6); }
    // ticket booths
    H.booth = []; for (const [sx, c, t] of [[-1, '#5c2a63', 'تذاكر الهادي'], [1, '#1f8a8f', 'تذاكر التِك تَك']]) { const b = G(g, sx * 3.6, PY, -13); H.booth.push(b); B(b, 2.2, 1.15, 1.5, c, 0, 0.57, 0); B(b, 2.4, 0.1, 1.7, '#fbf3dc', 0, 1.2, 0); for (const dx of [-1, 1]) B(b, 0.12, 1.5, 0.12, c, dx * 1.04, 1.95, 0.6); B(b, 2.5, 0.5, 1.8, c, 0, 2.9, 0); sign([t], 2.2, 0.5, b, 0, 2.9, 0.92, { bg: '#fbf3dc', fg: '#22201c', frame: 0, depth: 0.03 }); B(b, 2.2, 1.6, 0.1, '#3a2a20', 0, 1.95, -0.7); }
    await kit.put('city', 'bench', g, -5.4, PY, 0, 4.2, PI / 2); await kit.put('city', 'bench', g, 5.4, PY, -6, 4.2, -PI / 2); await kit.put('city', 'streetlight', g, -7.2, 0, 14, 4.6, 0); await kit.put('city', 'streetlight', g, 7.2, 0, 14, 4.6, PI);
    for (const [x, z, s] of [[-5.2, -9.5, 0.7], [-5.0, -10.4, 0.55], [5.1, 3.0, 0.7], [4.9, 2.1, 0.5], [5.3, -18, 0.8]]) crate(g, x, PY, z, s, '#a8743f'); barrel(G(g, 0, PY, 0), -5.4, 8.5); barrel(G(g, 0, PY, 0), 5.5, -21, '#2f6f6a');
    for (const [x, z] of [[-5.6, 13.2], [5.6, 13.2], [-5.6, -27], [5.6, -27]]) { C(g, 0.5, 0.4, 0.7, '#c8703a', x, PY + 0.35, z, 12); const p = palm(g, x, z, 2.6, 0.2); p.position.y = PY + 0.5; p.scale.setScalar(0.6); }
    // newspaper stand and the paper itself
    { const ns = G(g, -1.2, PY, 2.6); B(ns, 1.1, 0.7, 0.7, '#a8743f', 0, 0.35, 0); for (let i = 0; i < 6; i++) B(ns, 0.8, 0.03, 0.55, i % 2 ? '#f4efe2' : '#e9e2d0', (r() - 0.5) * 0.06, 0.72 + i * 0.03, 0, { cast: false }); }
    H.paper = sign(['جريدة الوادي', 'خط', 'التِك تَك!', 'القطار اللي يطگطگ على كل فتحة'], 1.45, 1.9, g, 0, 3, 3, { w: 1024, h: 1344, bg: '#f7f0dc', fg: '#22201c', accent: ['#5a4a3a', '#22201c', '#c8202c', '#5a4a3a'], sizes: [86, 250, 250, 60], frameCol: '#d9cfb4', frame: 0.03, depth: 0.02, pad: 0.07, textH: 0.86, textY: 0.45,
      draw: (c, w, h) => { c.fillStyle = '#22201c'; c.fillRect(w * 0.07, h * 0.215, w * 0.86, 7); c.fillRect(w * 0.07, h * 0.225, w * 0.86, 3); c.fillStyle = '#8a8170'; for (let i = 0; i < 5; i++) { c.fillRect(w * 0.08, h * (0.885 + i * 0.02), w * 0.38, 6); c.fillRect(w * 0.54, h * (0.885 + i * 0.02), w * 0.38, 6); } } });
    H.pigeons = []; for (let i = 0; i < 6; i++) { const p = G(g, -2 + i * 0.9, PY, 9 + (i % 2) * 0.7); S(p, 0.13, '#8a8f9a', 0, 0.14, 0, 1, 0.9, 1.4); S(p, 0.08, '#6a6f7a', 0, 0.27, -0.12); H.pigeons.push(p); }
    // luggage trolley
    { const t = G(g, 2.2, PY, 9.2); H.trolley = t; B(t, 1.3, 0.1, 0.8, '#7a5434', 0, 0.3, 0); for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const w = C(t, 0.13, 0.13, 0.08, '#26262c', sx * 0.5, 0.13, sz * 0.3, 10); w.rotation.x = PI / 2; } B(t, 0.7, 0.45, 0.5, '#c8323a', -0.2, 0.58, 0); B(t, 0.5, 0.35, 0.4, '#2f6fb0', 0.35, 0.53, 0.05); B(t, 0.55, 0.3, 0.42, '#e0a530', -0.15, 0.96, 0); }
    for (const [x, z, w, h, d] of [[-90, -120, 70, 32, 50], [80, -140, 80, 40, 50], [0, -190, 120, 26, 30], [-70, 10, 20, 14, 30], [70, -20, 22, 16, 30]]) mesa(g, x, z, w, h, d);
    H.clouds = []; for (let i = 0; i < 7; i++) H.clouds.push(cloud(g, -120 + i * 42, 52 + (i % 3) * 10, -170 - (i % 2) * 40, 1.3 + (i % 3) * 0.5));
    for (const [x, z, h] of [[-15, -6, 7], [15.5, -16, 7.5], [-17, 18, 6], [16, 12, 6.5], [-22, -30, 8], [23, -36, 7]]) palm(g, x, z, h, x > 0 ? 0.5 : -0.5); for (let i = 0; i < 18; i++) bush(g, (r() < 0.5 ? -1 : 1) * rr(13, 40), rr(-60, 30), rr(0.7, 1.4));
    H.rt = mkTrain(g, PAL_R, 3); H.rt.g.position.set(-9.3, RAILY, -30); H.st = mkTrain(g, PAL_S, 3); H.st.g.position.set(9.3, RAILY, -30);
    H.hearts = []; for (let i = 0; i < 8; i++) { const s = glow(g, new THREE.SphereGeometry(0.1, 8, 6), ['#ffd23f', '#ff7a3a', '#fff6d8'][i % 3], 0, 0, 0); s.userData.ndSkip = true; s.visible = false; H.hearts.push(s); }
    SETS.station.reset = () => { H.paper.visible = false; H.hearts.forEach((o) => (o.visible = false)); };
    SETS.station.anim = (f) => { H.clouds.forEach((c, i) => { c.position.x = -120 + ((i * 42 + f * 0.05) % 300); }); H.lamps.forEach((l, i) => { l.rotation.z = Math.sin(f * 0.04 + i) * 0.05; }); H.bunt.forEach((b, i) => { b.rotation.z = Math.sin(f * 0.12 + i * 0.8) * 0.25; });
      H.hands[0].rotation.z = -f * 0.01; H.hands[1].rotation.z = -f * 0.0009 - 1; H.pigeons.forEach((p, i) => { const ph = (f + i * 13) % 50; p.position.y = PY + (ph < 6 ? Math.sin(ph / 6 * PI) * 0.12 : 0); p.rotation.y = Math.sin(f * 0.03 + i * 2) * 1.2; }); };
  }
  return SETS;
}
