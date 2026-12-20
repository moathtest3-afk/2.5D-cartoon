// المطار والطيارة: three sets for the 2.5D engine, loaded when a story's USE has 'cabin', 'terminal' or 'flight'.
//   cabin    — inside the plane: aisle along z (camera looks toward -z), 15 rows of empty seats, cockpit door at z = -13.6
//   terminal — check-in hall: national counter (x = -5), foreign counter (x = +5.5), departure board, a ticket + two punch gloves (centre)
//   flight   — a plane in the sky flying toward -x, clouds streaming past, a far foreign plane, coins
// CFG.<set>.signs = { id: [lines, w, h, opts] } -> H.s[id], same contract as sets.js. CFG.terminal = { home, away, price } names.
// Everything except the characters is real 3D geometry with the ink outline. Units: metres; characters are ~2.5 m cards.
import { createKit } from './kaykit.js';
import { mergeGeometries } from './lib/BufferGeometryUtils.js';
export async function buildAir(E) {
  const { THREE, add, box, toon, col, textTex, sign, grad, P } = E, use = E.use || [], OUT = {}, cf = (k) => (E.cfg && E.cfg[k]) || {};
  const G = (parent, x = 0, y = 0, z = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); parent.add(g); return g; };
  const B = (g, w, h, d, c, x, y, z, o) => add(box(w, h, d), typeof c === 'string' ? col(c) : c, x, y, z, g, o);
  const C = (g, r1, r2, h, c, x, y, z, seg = 16) => add(new THREE.CylinderGeometry(r1, r2, h, seg), typeof c === 'string' ? col(c) : c, x, y, z, g);
  const S = (g, r, c, x, y, z, sx = 1, sy = 1, sz = 1) => { const m = add(new THREE.SphereGeometry(r, 16, 12), typeof c === 'string' ? col(c) : c, x, y, z, g); m.scale.set(sx, sy, sz); return m; };
  const TXM = (tex, o = {}) => new THREE.MeshToonMaterial({ gradientMap: grad, map: tex, ...o });
  const plane = (g, w, h, mat, x, y, z, ry = 0) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mat); m.position.set(x, y, z); m.rotation.y = ry; m.receiveShadow = true; g.add(m); return m; };
  const basic = (c, o = {}) => new THREE.MeshBasicMaterial({ color: c, ...o });
  const rr = (w, h, r) => { const s = new THREE.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h); s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y); return s; };
  const ribbon = (x0, x1, y0, y1, Rr, side = 1, nx = 24, ny = 4) => { const pos = [], uv = [], idx = [];
    for (let j = 0; j <= ny; j++) { const y = y0 + (y1 - y0) * j / ny, z = side * Math.sqrt(Math.max(0, Rr * Rr - y * y)); for (let i = 0; i <= nx; i++) { pos.push(x0 + (x1 - x0) * i / nx, y, z); uv.push(side > 0 ? i / nx : 1 - i / nx, j / ny); } }
    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const a = j * (nx + 1) + i, b = a + 1, c = a + nx + 1, d = c + 1; if (side > 0) idx.push(a, b, d, a, d, c); else idx.push(a, d, b, a, c, d); }
    const gm = new THREE.BufferGeometry(); gm.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); gm.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); gm.setIndex(idx); gm.computeVertexNormals(); return gm; };
  // merge many boxes per material into one mesh (cheap to draw)
  const mergeSet = () => { const parts = {}; return { box(c, w, h, d, x, y, z, rx = 0, ry = 0, rz = 0) { const gm = box(w, h, d); const m = new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), new THREE.Vector3(1, 1, 1)); gm.applyMatrix4(m); (parts[c] ||= []).push(gm); },
    cyl(c, r1, r2, h, x, y, z, rx = 0, rz = 0, seg = 12) { const gm = new THREE.CylinderGeometry(r1, r2, h, seg); const m = new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, 0, rz)), new THREE.Vector3(1, 1, 1)); gm.applyMatrix4(m); delete gm.attributes.uv; gm.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(gm.attributes.position.count * 2), 2)); (parts[c] ||= []).push(gm); },
    build(parent) { for (const c in parts) { const m = add(mergeGeometries(parts[c].map((gm) => gm.toNonIndexed())), col(c), 0, 0, 0, parent); m.castShadow = true; } } }; };
  const flagTex = () => textTex([], { w: 600, h: 400, bg: null, draw: (g, w, h) => { g.fillStyle = '#ce1126'; g.fillRect(0, 0, w, h / 3); g.fillStyle = '#fff'; g.fillRect(0, h / 3, w, h / 3); g.fillStyle = '#111'; g.fillRect(0, 2 * h / 3, w, h / 3);
    g.fillStyle = '#007a3d'; g.font = '900 78px Cairo'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.direction = 'rtl'; g.fillText('الله أكبر', w / 2, h / 2 + 4); } });
  const cloudM = toon({ color: '#ffffff', emissive: '#ffffff', emissiveIntensity: 0.45 });
  const cloud = (g, x, y, z, s = 1) => { const p = G(g, x, y, z); for (const [dx, dy, r_] of [[0, 0, 5], [5, 1, 4], [-5, 0.5, 3.6], [2, 2.6, 3.4], [9, -0.4, 2.8], [-8, -0.6, 2.6]]) { const m = new THREE.Mesh(new THREE.SphereGeometry(r_ * s, 14, 9), cloudM); m.position.set(dx * s, dy * s, 0); m.scale.y = 0.62; m.userData.ndSkip = true; p.add(m); } return p; };
  const plant = (g, x, z, s = 1) => { const p = G(g, x, 0, z); C(p, 0.32 * s, 0.24 * s, 0.6 * s, '#c96f3f', 0, 0.3 * s, 0); C(p, 0.34 * s, 0.34 * s, 0.06 * s, '#a8573a', 0, 0.62 * s, 0); for (let i = 0; i < 7; i++) { const a = i * 0.9; S(p, 0.32 * s, i % 2 ? '#3f8a45' : '#58a652', Math.cos(a) * 0.24 * s, (0.95 + (i % 3) * 0.32) * s, Math.sin(a) * 0.24 * s, 1, 1.5, 1); } return p; };
  const suitcase = (g, c, x, y, z, s = 1, ry = 0) => { const p = G(g, x, y, z); p.rotation.y = ry; p.scale.setScalar(s); B(p, 0.62, 0.86, 0.32, c, 0, 0.5, 0); for (const dy of [0.2, 0.5, 0.8]) B(p, 0.64, 0.04, 0.34, '#1d1a18', 0, dy, 0); B(p, 0.66, 0.06, 0.06, '#55595f', 0, 0.96, -0.12);
    for (const dx of [-0.2, 0.2]) { C(p, 0.025, 0.025, 0.42, '#8a8f96', dx, 1.12, -0.12, 6); } B(p, 0.46, 0.05, 0.06, '#2a2a30', 0, 1.33, -0.12); for (const dx of [-0.24, 0.24]) { const w = C(p, 0.06, 0.06, 0.05, '#1d1a18', dx, 0.06, -0.1, 10); w.rotation.z = Math.PI / 2; } return p; };
  const storySigns = (k, st) => { st.H.s = {}; const sg = cf(k).signs || {};
    for (const id in sg) { const [lines, w, h, o = {}] = sg[id]; const sn = sign(lines, w, h, st.g, 0, 0, 0, o);
      if (o.tail) { const tl = B(sn, 0.34, 0.34, 0.06, o.bg || '#f6f1e4', (o.tailX ?? 0.25) * w, -h / 2 - 0.02, 0.0); tl.rotation.z = Math.PI / 4; const tl2 = B(sn, 0.44, 0.44, 0.05, o.frameCol || '#3a2a20', (o.tailX ?? 0.25) * w, -h / 2 - 0.05, -0.02); tl2.rotation.z = Math.PI / 4; }
      if (o.pole) { C(sn, 0.07, 0.07, o.pole, '#55595f', 0, -h / 2 - o.pole / 2, -0.06, 8); }
      sn.visible = false; st.H.s[id] = sn; } };
  await document.fonts.load('900 60px Cairo', 'العراقية');

  // ---------- a plane model (flies toward -x). livery: 'iq' (white, green, flag tail) | 'fx' (white, blue) ----------
  const mkPlane = (parent, o = {}) => { const p = G(parent, o.x || 0, o.y || 0, o.z || 0); p.scale.setScalar(o.s || 1); const H = {}; const iq = (o.livery || 'iq') === 'iq';
    const body = toon({ color: '#f6f7f9' }), belly = col('#c9ced6'), acc = col(iq ? '#1e7a5a' : '#2f5fa8'), dark = col('#1d2733');
    const fu = add(new THREE.CylinderGeometry(1.6, 1.6, 20, 32), body, 0, 0, 0, p); fu.rotation.z = Math.PI / 2;
    const nose = add(new THREE.SphereGeometry(1.6, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), body, -10, 0, 0, p); nose.rotation.z = Math.PI / 2; nose.scale.y = 1.9;
    const tail = add(new THREE.CylinderGeometry(1.6, 0.35, 6.5, 32), body, 13.2, 0.55, 0, p); tail.rotation.z = Math.PI / 2 + 0.17;
    // cockpit glass + belly + stripes + windows (both sides)
    for (const s of [-1, 1]) { const ck = B(p, 1.3, 0.34, 0.1, dark, -11.6, 0.62, s * 1.12); ck.rotation.y = s * 0.55; ck.rotation.z = -0.25;
      B(p, 20.5, 0.18, 0.06, acc, 0.4, -0.18, s * 1.61); B(p, 20.5, 0.06, 0.06, col('#c9a23a'), 0.4, -0.32, s * 1.61);
      for (let x = -8.2; x <= 8.6; x += 0.62) { const w = add(new THREE.ShapeGeometry(rr(0.22, 0.32, 0.09)), col('#2a3e57'), x, 0.42, s * 1.557, p); w.rotation.y = s > 0 ? 0 : Math.PI; }
      for (const x of [-9.2, 7.9]) { const d = add(new THREE.ShapeGeometry(rr(0.62, 1.4, 0.16)), col('#dfe3e9'), x, 0.1, s * 1.615, p); d.rotation.y = s > 0 ? 0 : Math.PI; } }
    const bl = add(new THREE.CylinderGeometry(1.62, 1.62, 19.6, 32, 1, true, Math.PI * 0.62, Math.PI * 0.76), belly, 0.2, 0, 0, p); bl.rotation.z = Math.PI / 2;
    // name on the side facing +z
    if (o.name) { const t = textTex([o.name], { w: 2048, h: 220, bg: null, fg: iq ? '#1e7a5a' : '#2f5fa8', pad: 0.03 }); const nm = new THREE.MeshBasicMaterial({ map: t, transparent: true, alphaTest: 0.4, side: THREE.DoubleSide });
      for (const s of [-1, 1]) { const m = new THREE.Mesh(ribbon(-6.0, 6.6, 0.68, 1.3, 1.625, s), nm); m.userData.ndSkip = true; p.add(m); } }
    // wings, engines, tailplanes, fin
    for (const s of [-1, 1]) { const wg = G(p, 0.6, -0.75, s * 1.2); const w = B(wg, 3.2, 0.24, 11, body, 1.2, 0, s * 5.6); w.rotation.y = s * 0.42; w.rotation.x = -s * 0.05; const tip = B(wg, 1.0, 1.3, 0.14, acc, 3.6, 0.55, s * 10.6); tip.rotation.z = -0.3;
      const en = G(wg, -1.2, -0.9, s * 3.7); C(en, 0.62, 0.56, 2.6, '#e9ecf0', 0, 0, 0, 20).rotation.z = Math.PI / 2; C(en, 0.5, 0.5, 0.06, '#2a2a30', -1.31, 0, 0, 20).rotation.z = Math.PI / 2; C(en, 0.64, 0.64, 0.32, iq ? '#1e7a5a' : '#2f5fa8', -1.1, 0, 0, 20).rotation.z = Math.PI / 2; B(en, 0.8, 0.5, 0.12, '#dfe3e9', 0.4, 0.6, 0);
      const hs = B(p, 1.8, 0.16, 4.6, body, 14.6, 1.25, s * 2.4); hs.rotation.y = s * 0.38; }
    const finShape = new THREE.Shape(); finShape.moveTo(0, 0); finShape.lineTo(3.6, 0); finShape.lineTo(4.4, 4.6); finShape.lineTo(2.9, 4.6); finShape.lineTo(0, 0);
    const fin = add(new THREE.ExtrudeGeometry(finShape, { depth: 0.24, bevelEnabled: false }), iq ? toon({ color: '#ffffff' }) : acc, 12.2, 1.3, -0.12, p); H.fin = fin;
    if (iq) { const ft = flagTex(); for (const s of [-1, 1]) { const fm = new THREE.Mesh(new THREE.PlaneGeometry(2.0, 1.33), TXM(ft)); fm.position.set(14.9, 3.15, s * 0.13); fm.rotation.y = s > 0 ? 0 : Math.PI; fm.rotation.z = 0.0; p.add(fm); } }
    else { for (const s of [-1, 1]) { const st = B(p, 2.2, 0.5, 0.04, '#f6f7f9', 14.4, 3.0, s * 0.14); st.rotation.z = 1.1; } }
    p.userData.H = H; return p; };

  // =====================================================================================================
  if (use.includes('cabin')) { const g = new THREE.Group(), H = {}; OUT.cabin = { g, H }; E.scene.add(g);
    const R = 3.4, CYc = 1.4, Z0 = 6, Z1 = -13.6, LEN = Z0 - Z1 + 4;
    // shell, floor, ceiling, bins
    const shell = add(new THREE.CylinderGeometry(R, R, LEN, 48, 1, true), toon({ color: '#eee7da', side: THREE.DoubleSide }), 0, CYc, (Z0 + Z1) / 2, g); shell.rotation.x = Math.PI / 2;
    B(g, 7.2, 0.1, LEN, '#5a6270', 0, -0.05, (Z0 + Z1) / 2, { cast: false });
    const carpet = textTex([], { w: 256, h: 1024, bg: '#1f3a63', draw: (c, w, h) => { c.fillStyle = '#c9a23a'; for (let y = 16; y < h; y += 46) for (let x = 22; x < w; x += 54) { c.save(); c.translate(x + ((y / 46) % 2) * 27, y); c.rotate(Math.PI / 4); c.fillRect(-5, -5, 10, 10); c.restore(); } c.fillStyle = '#a8323a'; c.fillRect(0, 0, 18, h); c.fillRect(w - 18, 0, 18, h); } });
    carpet.wrapS = carpet.wrapT = THREE.RepeatWrapping; carpet.repeat.set(1, 7); const cp = plane(g, 1.7, LEN, TXM(carpet), 0, 0.012, (Z0 + Z1) / 2); cp.rotation.x = -Math.PI / 2;
    for (const s of [-1, 1]) { B(g, 0.08, 0.03, LEN, '#ffe9a8', s * 0.9, 0.02, (Z0 + Z1) / 2, { cast: false }); }
    plane(g, 4.0, LEN, basic('#f7f3ea'), 0, 3.78, (Z0 + Z1) / 2).rotation.x = Math.PI / 2;
    for (let z = Z0; z > Z1; z -= 1.6) { const l = plane(g, 1.2, 0.5, basic('#fff6dc'), 0, 3.77, z); l.rotation.x = Math.PI / 2; }
    for (const s of [-1, 1]) { const bin = B(g, 1.05, 0.78, LEN - 4, '#f4efe4', s * 2.45, 3.32, (Z0 + Z1) / 2 + 1.0); for (let z = Z0 - 1; z > Z1 + 1; z -= 2.1) { B(g, 0.04, 0.7, 0.04, '#b9b2a4', s * 1.93, 3.32, z); B(g, 0.06, 0.08, 0.5, '#8a8f96', s * 1.93, 3.05, z + 1.05); }
      B(g, 0.3, 0.12, LEN - 4, '#d9d2c4', s * 2.0, 2.87, (Z0 + Z1) / 2 + 1.0); }
    H.belts = basic('#f0c040'); for (let z = Z0 - 1.5; z > Z1 + 1; z -= 2.1) for (const s of [-1, 1]) { const b = new THREE.Mesh(box(0.18, 0.06, 0.18), H.belts); b.position.set(s * 1.98, 2.8, z); g.add(b); }
    // windows: shaped frames + sky inside that slides
    const skyT = textTex([], { w: 1024, h: 256, bg: '#79b8ee', draw: (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#4f98e0'); gr.addColorStop(1, '#d6ebfb'); c.fillStyle = gr; c.fillRect(0, 0, w, h); c.fillStyle = '#ffffff'; for (const [x, y, r_] of [[90, 160, 40], [130, 150, 50], [175, 165, 36], [420, 120, 30], [455, 112, 42], [495, 125, 30], [760, 170, 46], [810, 160, 56], [860, 172, 40]]) { c.beginPath(); c.arc(x, y, r_, 0, 7); c.fill(); } } });
    skyT.wrapS = THREE.RepeatWrapping; skyT.repeat.set(0.25, 1); H.skyT = skyT; const skyM = basic('#ffffff', { map: skyT });
    const frameGeo = (() => { const s = rr(0.62, 0.86, 0.22); s.holes.push(rr(0.42, 0.64, 0.17)); return new THREE.ShapeGeometry(s); })(), paneGeo = new THREE.ShapeGeometry(rr(0.44, 0.66, 0.18));
    const shadeM = col('#f7f4ee');
    let wi = 0; for (let z = 3.0; z > -12.5; z -= 1.05) for (const s of [-1, 1]) { const x = s * 3.28, wg = G(g, x, 1.95, z - 0.2); wg.rotation.y = -s * Math.PI / 2; add(frameGeo, col('#cfd3da'), 0, 0, 0.02, wg); add(paneGeo, skyM, 0, 0, 0, wg).castShadow = false;
      if ((wi * 7) % 5 === 1) { const sh = add(new THREE.ShapeGeometry(rr(0.43, 0.34, 0.12)), shadeM, 0, 0.15, 0.01, wg); } wi++; }
    // seats (merged)
    const ms = mergeSet(), FAB = '#1e7a5a', FAB2 = '#17614a', COVER = '#f7f4ee', MET = '#5c6370', PANEL = '#c9ced6';
    H.rows = []; for (let z = 3.0, row = 1; z > -12.5; z -= 1.05, row++) { H.rows.push(z); for (const x of [-2.45, -1.78, -1.11, 1.11, 1.78, 2.45]) {
      ms.box(FAB, 0.6, 0.18, 0.62, x, 0.58, z); ms.box(FAB2, 0.62, 0.06, 0.64, x, 0.47, z); ms.box(FAB, 0.6, 1.08, 0.16, x, 1.18, z + 0.33, 0.12); ms.box(COVER, 0.48, 0.28, 0.03, x, 1.52, z + 0.285, 0.12); ms.box('#c81e2a', 0.48, 0.04, 0.035, x, 1.38, z + 0.27, 0.12);
      ms.box(PANEL, 0.5, 0.36, 0.03, x, 1.12, z + 0.42, 0.12); ms.box('#2a3e57', 0.3, 0.2, 0.02, x, 1.22, z + 0.43, 0.12);
      for (const lx of [-0.2, 0.2]) ms.box(MET, 0.05, 0.47, 0.05, x + lx, 0.24, z - 0.05); }
      for (const side of [-1, 1]) for (const ax of [2.78, 2.11, 1.44, 0.78]) ms.box(PANEL, 0.07, 0.08, 0.56, side * ax, 0.86, z + 0.02);
      if (row % 4 === 1) for (const s of [-1, 1]) ms.box('#a8323a', 0.5, 0.05, 0.02, s * 3.0, 3.0, z + 0.2); }
    ms.build(g);
    // rear bulkhead (lavatory doors + exit sign)
    const rz = 6.4; B(g, 7.0, 4.8, 0.2, '#e3dccf', 0, 2.4, rz); for (const s of [-1, 1]) { B(g, 1.0, 2.6, 0.08, '#c9ced6', s * 1.4, 1.3, rz - 0.12); B(g, 0.34, 0.2, 0.02, '#2a3e57', s * 1.4, 2.2, rz - 0.17); sign(['حمّام'], 0.8, 0.28, g, s * 1.4, 2.82, rz - 0.18, { bg: '#16324f', fg: '#ffffff', frameCol: '#1d1a18', frame: 0.04 }).rotation.y = Math.PI; }
    sign(['مخرج'], 1.0, 0.36, g, 0, 3.3, rz - 0.15, { bg: '#1f8a4c', fg: '#ffffff', frameCol: '#1d1a18', frame: 0.06 }).rotation.y = Math.PI;
    // front bulkhead + cockpit door + galley
    const bz = Z1; B(g, 2.6, 4.8, 0.2, '#e3dccf', -1.8, 2.4, bz); B(g, 2.6, 4.8, 0.2, '#e3dccf', 1.8, 2.4, bz); B(g, 1.0, 2.2, 0.2, '#e3dccf', 0, 3.7, bz);
    H.door = G(g, -0.5, 0, bz + 0.05); B(H.door, 1.0, 2.6, 0.08, '#8a96a8', 0.5, 1.3, 0); B(H.door, 0.3, 0.3, 0.02, '#2a3e57', 0.5, 2.0, 0.05); C(H.door, 0.04, 0.04, 0.16, '#c9a23a', 0.85, 1.3, 0.08, 8).rotation.x = Math.PI / 2;
    B(g, 0.08, 2.65, 0.26, '#55595f', -0.54, 1.32, bz + 0.02); B(g, 0.08, 2.65, 0.26, '#55595f', 0.54, 1.32, bz + 0.02); B(g, 1.16, 0.08, 0.26, '#55595f', 0, 2.64, bz + 0.02);
    // dark cockpit beyond the door + instrument glow
    B(g, 1.6, 2.6, 1.2, '#16202c', 0, 1.3, bz - 0.7, { cast: false }); const glow = plane(g, 1.0, 0.4, basic('#5fd0ff'), 0, 1.25, bz - 0.3); glow.userData.ndSkip = true;
    H.screenC = document.createElement('canvas'); H.screenC.width = 640; H.screenC.height = 380; H.screenT = new THREE.CanvasTexture(H.screenC); H.screenT.colorSpace = THREE.SRGBColorSpace;
    const scr = G(g, -1.95, 3.1, bz + 0.12); B(scr, 1.7, 1.02, 0.08, '#1d1a18', 0, 0, 0); plane(scr, 1.58, 0.92, basic('#ffffff', { map: H.screenT }), 0, 0, 0.045);
    const ex = sign(['مخرج'], 1.0, 0.36, g, 1.95, 3.2, bz + 0.14, { bg: '#1f8a4c', fg: '#ffffff', frameCol: '#1d1a18', frame: 0.06 });
    for (const s of [-1, 1]) { const cu = G(g, s * 2.35, 0, bz + 0.9); H['cur' + s] = cu; for (let i = 0; i < 5; i++) B(cu, 0.22, 2.7, 0.06, i % 2 ? '#8a2a2e' : '#a8323a', (i - 2) * 0.2, 1.45, (i % 2) * 0.05); }
    // galley trolley
    H.cart = G(g, 0, 0, -11.6); B(H.cart, 0.5, 1.0, 0.86, '#c9ced6', 0, 0.58, 0); B(H.cart, 0.52, 0.1, 0.88, '#a8323a', 0, 0.75, 0); B(H.cart, 0.46, 0.04, 0.82, '#8a8f96', 0, 1.09, 0);
    for (const [dx, dz, c] of [[-0.12, -0.25, '#3f8fc8'], [0.12, -0.25, '#f2c230'], [-0.1, 0.05, '#ffffff'], [0.12, 0.2, '#c81e2a']]) C(H.cart, 0.06, 0.05, 0.22, c, dx, 1.22, dz, 10);
    for (const dx of [-0.18, 0.18]) for (const dz of [-0.36, 0.36]) C(H.cart, 0.05, 0.05, 0.04, '#1d1a18', dx, 0.06, dz, 8).rotation.z = Math.PI / 2;
    // a fly — the only passenger
    H.fly = G(g, 0, 2, 0); S(H.fly, 0.05, '#1d1a18', 0, 0, 0, 1.3, 1, 1); H.flyW = [B(H.fly, 0.09, 0.01, 0.05, '#f7f4ee', -0.06, 0.04, 0), B(H.fly, 0.09, 0.01, 0.05, '#f7f4ee', 0.06, 0.04, 0)];
    storySigns('cabin', OUT.cabin);
    OUT.cabin.reset = () => { H.door.rotation.y = 0; };
    OUT.cabin.anim = (f) => { skyT.offset.x = (f * 0.004) % 1; H.belts.color.set((f >> 4) % 2 ? '#f0c040' : '#7a6a30');
      for (const s of [-1, 1]) H['cur' + s].children.forEach((m, i) => { m.rotation.z = Math.sin(f * 0.07 + i + s) * 0.02; });
      const a = f * 0.045; H.fly.position.set(Math.sin(a * 1.3) * 1.2, 2.2 + Math.sin(a * 2.1) * 0.5, -2 + Math.cos(a) * 4); H.flyW.forEach((w, i) => { w.rotation.z = (i ? -1 : 1) * (0.3 + 0.5 * Math.sin(f * 2.4)); });
      const g2 = H.screenC.getContext('2d'), W2 = 640, H2 = 380; g2.fillStyle = '#0f2340'; g2.fillRect(0, 0, W2, H2); g2.fillStyle = '#1e5f9a'; g2.beginPath(); g2.ellipse(470, 250, 210, 120, 0.2, 0, 7); g2.fill(); g2.fillStyle = '#c9a46a'; g2.beginPath(); g2.moveTo(0, 0); g2.lineTo(330, 0); g2.lineTo(360, 140); g2.lineTo(250, 260); g2.lineTo(0, 300); g2.fill();
      g2.strokeStyle = '#ffffff'; g2.lineWidth = 5; g2.setLineDash([16, 12]); g2.beginPath(); g2.moveTo(150, 110); g2.quadraticCurveTo(360, 120, 520, 300); g2.stroke(); g2.setLineDash([]);
      const t = ((f % 240) / 240), px = (1 - t) * (1 - t) * 150 + 2 * (1 - t) * t * 360 + t * t * 520, py = (1 - t) * (1 - t) * 110 + 2 * (1 - t) * t * 120 + t * t * 300; g2.fillStyle = '#f0c040'; g2.beginPath(); g2.arc(px, py, 13, 0, 7); g2.fill();
      g2.direction = 'rtl'; g2.textAlign = 'center'; g2.font = '900 36px Cairo'; g2.fillStyle = '#ffffff'; g2.fillText('بغداد', 120, 70); g2.fillText('دبي', 545, 350);
      g2.fillStyle = 'rgba(0,0,0,.55)'; g2.fillRect(0, H2 - 70, W2, 70); g2.fillStyle = '#f0c040'; g2.font = '900 42px Cairo'; g2.fillText('عدد الركاب: 0', W2 / 2, H2 - 24); H.screenT.needsUpdate = true; };
  }

  // =====================================================================================================
  if (use.includes('terminal')) { const g = new THREE.Group(), H = {}; OUT.terminal = { g, H }; E.scene.add(g);
    const kit = await createKit(E), C2 = cf('terminal'), home = C2.home || 'الخطوط الجوية العراقية', away = C2.away || 'شركة أجنبية';
    const floor = E.texM(P.marble(61), 9, 8, '#f2eee6'); add(E.tbox(40, 0.2, 34, 2), floor, 0, -0.1, -2, g, { cast: false });
    for (let x = -18; x <= 18; x += 3) B(g, 0.05, 0.012, 34, '#d9d2c4', x, 0.004, -2, { cast: false });
    plane(g, 1.9, 22, col('#a8323a'), 0.3, 0.01, 1, 0).rotation.x = -Math.PI / 2;
    // back wall with big windows onto the apron
    const WZ = -12, wallM = E.texM(P.plaster(62, 36), 3, 1, '#eef0f3');
    add(E.tbox(40, 1.3, 0.4, 2), wallM, 0, 0.65, WZ, g); add(E.tbox(40, 2.2, 0.4, 2), wallM, 0, 7.1, WZ, g);
    for (let x = -18; x <= 18; x += 2.6) B(g, 0.22, 4.8, 0.3, '#8a96a8', x, 3.7, WZ); B(g, 40, 0.18, 0.3, '#8a96a8', 0, 3.7, WZ);
    for (const s of [-1, 1]) add(E.tbox(0.4, 8.2, 34, 2), wallM, s * 20, 4.1, -2, g);
    plane(g, 40, 34, basic('#f4f1ea'), 0, 8.2, -2).rotation.x = Math.PI / 2; for (let z = -10; z < 12; z += 3.4) { const l = plane(g, 34, 0.7, basic('#fffdf5'), 0, 8.18, z); l.rotation.x = Math.PI / 2; }
    // outside: apron, parked plane, fuel truck
    const ap = plane(g, 200, 120, col('#8f949c'), 0, -0.02, -72); ap.rotation.x = -Math.PI / 2; for (let x = -60; x < 60; x += 10) { const ln = plane(g, 4, 0.3, col('#f0c040'), x, 0.0, -30); ln.rotation.x = -Math.PI / 2; }
    const pk = mkPlane(g, { x: 6, y: 3.0, z: -40, s: 0.9 }); pk.rotation.y = 0.35;
    const tr = G(g, -9, 0, -22); B(tr, 2.2, 1.6, 2.0, '#f2ead8', -2.6, 1.1, 0); C(tr, 0.95, 0.95, 4.2, '#d9553a', 0.8, 1.35, 0, 18).rotation.z = Math.PI / 2; for (const x of [-2.6, 0, 2.2]) for (const s of [-1, 1]) { const w = C(tr, 0.42, 0.42, 0.3, '#1d1a18', x, 0.42, s * 0.95, 12); w.rotation.x = Math.PI / 2; }
    sign(['وقود'], 1.6, 0.6, tr, 0.8, 1.35, 1.0, { bg: '#f0c040', fg: '#1d1a18', frameCol: '#1d1a18', frame: 0.08 });
    // columns
    for (const x of [-10.5, 10.5]) for (const z of [-4, 5]) { C(g, 0.55, 0.55, 8.2, '#f4f1ea', x, 4.1, z, 20); C(g, 0.75, 0.75, 0.3, '#c9ced6', x, 0.15, z, 20); }
    // counters
    const counter = (x, z, front, signTxt, signBg, nums) => { const c = G(g, x, 0, z); B(c, 5.4, 1.15, 0.9, front, 0, 0.575, 0); B(c, 5.6, 0.1, 1.1, '#f6f7f9', 0, 1.2, 0.05); B(c, 5.4, 0.12, 0.02, '#ffffff', 0, 0.8, 0.46);
      for (const dx of [-1.6, 0.4]) { B(c, 0.5, 0.36, 0.06, '#1d1a18', dx, 1.5, -0.25); B(c, 0.08, 0.2, 0.08, '#55595f', dx, 1.3, -0.25); }
      const sc = G(c, 2.1, 0, 0.2); B(sc, 1.2, 0.36, 1.0, '#8a8f96', 0, 0.18, 0); H.belt = H.belt || []; const bt = textTex([], { w: 256, h: 256, bg: '#2a2a30', draw: (q, w, h) => { q.fillStyle = '#3a3a42'; for (let y = 0; y < h; y += 32) q.fillRect(0, y, w, 12); } }); bt.wrapS = bt.wrapT = THREE.RepeatWrapping; H.belt.push(bt); plane(sc, 1.0, 0.9, TXM(bt), 0, 0.37, 0).rotation.x = -Math.PI / 2;
      B(c, 7.2, 4.6, 0.3, '#f4f1ea', 0, 2.3, -1.4); B(c, 7.2, 0.3, 0.36, signBg, 0, 4.75, -1.4);
      const sg = sign([signTxt], 6.0, 1.15, c, 0, 3.75, -1.2, { bg: signBg, fg: '#ffffff', frameCol: '#1d1a18', frame: 0.1 });
      nums.forEach((n, i) => sign([n], 0.9, 0.6, c, -1.6 + i * 2.0, 2.55, -1.2, { bg: '#1d1a18', fg: '#f0c040', frameCol: '#55595f', frame: 0.06 }));
      return c; };
    H.home = counter(-5.2, -6.4, '#1e7a5a', home, '#1e7a5a', ['12', '13']); H.away = counter(6.0, -6.4, '#2f5fa8', away, '#2f5fa8', ['20', '21']);
    // queue posts: an empty lane (home), a full lane (away)
    const posts = (x0, z0, rows, wd, c) => { for (let r_ = 0; r_ <= rows; r_++) for (let k = 0; k < 3; k++) { const px = x0 + (k - 1) * wd / 2, pz = z0 + r_ * 1.5; C(g, 0.05, 0.05, 1.0, '#c9ced6', px, 0.5, pz, 8); C(g, 0.2, 0.22, 0.05, '#8a8f96', px, 0.03, pz, 12); S(g, 0.07, '#c9ced6', px, 1.02, pz); }
      for (let r_ = 0; r_ <= rows; r_++) B(g, wd, 0.08, 0.02, c, x0, 0.92, z0 + r_ * 1.5); };
    posts(-5.2, -4.6, 3, 3.4, '#c81e2a'); posts(6.0, -4.6, 3, 3.4, '#c81e2a');
    // departure board
    H.board = G(g, 0.4, 5.9, -9.2); B(H.board, 4.8, 2.7, 0.2, '#1d1a18', 0, 0, 0); for (const dx of [-1.8, 1.8]) C(H.board, 0.03, 0.03, 2.2, '#55595f', dx, 2.45, 0, 6);
    const bdT = textTex([], { w: 1024, h: 576, bg: '#101c30', draw: (q, w, h) => { q.fillStyle = '#f0c040'; q.fillRect(0, 0, w, 96); q.fillStyle = '#101c30'; q.font = '900 64px Cairo'; q.direction = 'rtl'; q.textAlign = 'center'; q.textBaseline = 'middle'; q.fillText('المغادرة', w / 2, 50);
      const rows = [['دبي', '10:30', '3'], ['إسطنبول', '11:15', '5'], ['بيروت', '12:00', '2'], ['عمّان', '13:40', '4'], ['القاهرة', '14:20', '1']];
      rows.forEach(([d, t, gt], i) => { const y = 140 + i * 92; q.fillStyle = i % 2 ? '#14243d' : '#182b47'; q.fillRect(0, y - 44, w, 88); q.font = '900 52px Cairo'; q.fillStyle = '#ffffff'; q.textAlign = 'right'; q.fillText(d, w - 40, y); q.textAlign = 'center'; q.fillStyle = '#f0c040'; q.fillText(t, w * 0.5, y); q.fillStyle = '#9fd0ff'; q.fillText('بوابة ' + gt, w * 0.17, y); }); } });
    plane(H.board, 4.5, 2.5, basic('#ffffff', { map: bdT }), 0, 0, 0.11);
    H.boardHL = plane(H.board, 4.54, 0.4, basic('#f0c040', { transparent: true, opacity: 0.38 }), 0, 0.642, 0.12); H.boardHL.userData.ndSkip = true; H.boardHL.visible = false;
    // hanging signs
    for (const [x, t] of [[-5.2, 'الكاونترات 12–13'], [6.0, 'الكاونترات 20–21']]) { const hs = sign([t], 3.0, 0.5, g, x, 7.0, -3, { bg: '#16324f', fg: '#f6e7b0', frameCol: '#c9a23a', frame: 0.06 }); for (const dx of [-1.2, 1.2]) C(hs, 0.02, 0.02, 1.0, '#55595f', dx, 0.75, 0, 6); }
    // big ticket + two punch gloves (story: «ضربتين»)
    H.tk = G(g, 0.4, 0, -1.6); C(H.tk, 0.06, 0.06, 1.6, '#55595f', 0, 0.8, 0, 8); C(H.tk, 0.4, 0.45, 0.08, '#55595f', 0, 0.04, 0, 14);
    const tkT = textTex([], { w: 1024, h: 512, bg: '#fbf8ee', draw: (q, w, h) => { q.fillStyle = '#1e7a5a'; q.fillRect(0, 0, w, 110); q.fillStyle = '#ffffff'; q.font = '900 66px Cairo'; q.direction = 'rtl'; q.textAlign = 'center'; q.textBaseline = 'middle'; q.fillText('تذكرة سفر', w / 2, 58);
      q.fillStyle = '#1d1a18'; q.font = '900 80px Cairo'; q.fillText('بغداد ← دبي', w / 2, 200); q.strokeStyle = '#b79a5a'; q.setLineDash([18, 12]); q.lineWidth = 6; q.beginPath(); q.moveTo(40, 290); q.lineTo(w - 40, 290); q.stroke(); q.setLineDash([]);
      q.fillStyle = '#c81e2a'; q.font = '900 104px Cairo'; q.direction = 'ltr'; q.fillText((C2.price || '350,000') + ' IQD', w / 2, 400); } });
    H.ticket = G(H.tk, 0, 2.3, 0); B(H.ticket, 2.5, 1.28, 0.06, '#e9e2d0', 0, 0, 0); plane(H.ticket, 2.42, 1.2, TXM(tkT), 0, 0, 0.035);
    const glove = (sx) => { const gl = G(g, 0.4 + sx * 4.2, 2.3, -1.6); const arm_ = G(gl, 0, 0, 0); C(arm_, 0.07, 0.07, 2.6, '#8a8f96', sx * 1.9, 0, 0, 8).rotation.z = Math.PI / 2; for (let i = 0; i < 6; i++) { const t_ = add(new THREE.TorusGeometry(0.16, 0.035, 6, 14), col('#55595f'), sx * (0.75 + i * 0.36), 0, 0, arm_); t_.rotation.y = Math.PI / 2; }
      const fist = G(gl, 0, 0, 0); S(fist, 0.42, '#c81e2a', 0, 0, 0, 1.15, 1, 1); S(fist, 0.18, '#c81e2a', sx * -0.05, 0.28, 0.3, 1.1, 1, 1); C(fist, 0.3, 0.3, 0.3, '#f7f4ee', sx * 0.48, 0, 0, 14).rotation.z = Math.PI / 2; B(fist, 0.05, 0.36, 0.3, '#f7f4ee', -sx * 0.05, 0, 0.38);
      gl.userData = { fist, arm: arm_, sx }; gl.visible = false; return gl; };
    H.gloves = [glove(-1), glove(1)];
    // the traveller's rolling suitcase
    H.suit = suitcase(g, '#3f6fb0', 0, 0, 0, 1.0); H.suit.visible = false;
    // props: benches, plants, suitcases, trash, kiosk
    for (const [x, z, ry] of [[-14, 1, Math.PI / 2], [-14, 5.5, Math.PI / 2], [14, 1, -Math.PI / 2], [14, 5.5, -Math.PI / 2]]) await kit.put('city', 'bench', g, x, 0, z, 4.4, ry);
    for (const [x, z] of [[-12.5, -8.5], [12.5, -8.5], [-8.8, 2.4], [9.2, 3.0]]) plant(g, x, z, 1.25);
    for (const [x, z] of [[-11.4, -1.2], [11.4, -1.2]]) await kit.put('city', 'trash_A', g, x, 0, z, 4.4, 0);
    for (const [c, x, z, ry] of [['#d9553a', 8.4, -3.6, 0.3], ['#f0c040', 8.9, -2.7, -0.4], ['#7a5aa8', 3.9, -2.2, 0.2], ['#3f8f6f', 4.2, 1.4, -0.3], ['#e0457b', 7.6, 2.6, 0.5]]) suitcase(g, c, x, 0, z, 0.95, ry);
    const ks = G(g, -14.6, 0, -6.5); B(ks, 2.6, 1.2, 1.4, '#7a4a2a', 0, 0.6, 0); B(ks, 2.9, 0.1, 1.6, '#f2ead8', 0, 1.25, 0); for (const dx of [-1.2, 1.2]) C(ks, 0.05, 0.05, 1.6, '#55595f', dx, 2.0, 0.6, 6); B(ks, 3.0, 0.2, 1.8, '#c81e2a', 0, 2.85, 0.1); sign(['قهوة'], 1.6, 0.5, ks, 0, 3.3, 0.9, { bg: '#f0c040', fg: '#1d1a18', frameCol: '#1d1a18', frame: 0.06 });
    for (let i = 0; i < 3; i++) C(ks, 0.07, 0.06, 0.18, ['#ffffff', '#c81e2a', '#3f8fc8'][i], -0.6 + i * 0.5, 1.4, 0.3, 10);
    storySigns('terminal', OUT.terminal);
    OUT.terminal.reset = () => { H.gloves.forEach((gl) => { gl.visible = false; }); H.boardHL.visible = false; H.ticket.rotation.set(0, 0, 0); H.ticket.position.set(0, 2.3, 0); };
    OUT.terminal.anim = (f) => { H.belt.forEach((t) => { t.offset.y = -(f * 0.01) % 1; }); };
  }

  // =====================================================================================================
  if (use.includes('flight')) { const g = new THREE.Group(), H = {}; OUT.flight = { g, H }; E.scene.add(g);
    H.plane = mkPlane(g, { name: cf('flight').name || 'الخطوط الجوية العراقية' });
    H.far = mkPlane(g, { livery: 'fx', x: -70, y: 6, z: -70, s: 0.75 }); H.far.rotation.y = 0.15;
    H.clouds = []; const rnd = P.rng(91); for (let i = 0; i < 26; i++) { const c = cloud(g, -160 + rnd() * 320, -18 - rnd() * 10, -140 + rnd() * 200, 1.4 + rnd() * 1.8); c.userData.v = 0.35 + rnd() * 0.25; H.clouds.push(c); }
    for (let i = 0; i < 10; i++) { const c = cloud(g, -150 + rnd() * 300, 4 + rnd() * 26, -120 - rnd() * 60, 1.2 + rnd() * 1.5); c.userData.v = 0.12 + rnd() * 0.1; H.clouds.push(c); }
    for (let i = 0; i < 6; i++) { const c = cloud(g, -80 + i * 32, -2 + (i % 3) * 3, 24 + (i % 2) * 10, 0.7 + (i % 3) * 0.3); c.userData.v = 0.9; H.clouds.push(c); }
    H.coins = []; for (let i = 0; i < 30; i++) { const cn = G(g, 0, 0, 0); C(cn, 0.32, 0.32, 0.08, i % 3 ? '#f2c230' : '#e6b422', 0, 0, 0, 16).rotation.x = Math.PI / 2; cn.visible = false; H.coins.push(cn); }
    storySigns('flight', OUT.flight);
    OUT.flight.reset = () => { H.coins.forEach((c) => { c.visible = false; }); };
    OUT.flight.anim = (f) => { H.clouds.forEach((c) => { const x0 = c.userData.x0 ?? (c.userData.x0 = c.position.x); c.position.x = ((x0 + f * c.userData.v + 160) % 320 + 320) % 320 - 160; });
      H.plane.position.y = Math.sin(f * 0.05) * 0.25; H.plane.rotation.x = Math.sin(f * 0.035) * 0.03; H.plane.rotation.z = Math.sin(f * 0.04) * 0.012;
      H.far.position.x = -70 + ((f * 0.05) % 30); H.far.position.y = 6 + Math.sin(f * 0.04) * 0.4; };
  }
  return OUT;
}
