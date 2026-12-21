// Reusable sets for Muath's 2.5D shorts. All sets are built at the origin; only the active one is visible.
// x = right, y = up, z = toward the camera. Units: metres (characters ~1.7 m).
export function buildSets(E) {
  const { THREE, add, box, tbox, toon, texM, M, P, col, textTex, sign, grad } = E;
  const G = (parent, x = 0, y = 0, z = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); parent.add(g); return g; };
  const B = (g, w, h, d, c, x, y, z, o) => add(box(w, h, d), typeof c === 'string' ? col(c) : c, x, y, z, g, o);
  const C = (g, r1, r2, h, c, x, y, z, seg = 16) => add(new THREE.CylinderGeometry(r1, r2, h, seg), typeof c === 'string' ? col(c) : c, x, y, z, g);
  const S = (g, r, c, x, y, z, sx = 1, sy = 1, sz = 1) => { const m = add(new THREE.SphereGeometry(r, 16, 12), typeof c === 'string' ? col(c) : c, x, y, z, g); m.scale.set(sx, sy, sz); return m; };
  const TXM = (tex) => new THREE.MeshToonMaterial({ gradientMap: grad, map: tex });
  const plane = (g, w, h, tex, x, y, z, ry = 0) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), TXM(tex)); m.position.set(x, y, z); m.rotation.y = ry; m.receiveShadow = true; g.add(m); return m; };
  const r = P.rng(77);
  const mats = {
    wood: texM(P.planks(21), 3, 3, '#c9a57a'), woodDark: texM(P.beam(22, [24, 42, 26]), 1, 1), parquet: texM(P.planks(23), 5, 5, '#e2c092'),
    marble: texM(P.marble(24), 4, 4), stone: texM(P.stone(25, 40, 10, 74), 3, 2), plaster: texM(P.plaster(26, 44), 2, 2), plasterBlue: texM(P.plaster(27, 205), 2, 2),
    plasterGreen: texM(P.plaster(28, 150), 2, 2), grass: texM(P.grass(29), 30, 30), dirt: texM(P.dirt(30), 6, 6),
  };

  // ---------- generic pieces ----------
  const flagTex = (kind) => textTex([], { w: 600, h: 400, bg: null, draw: (g, w, h) => {
    if (kind === 'iq') { g.fillStyle = '#ce1126'; g.fillRect(0, 0, w, h / 3); g.fillStyle = '#fff'; g.fillRect(0, h / 3, w, h / 3); g.fillStyle = '#111'; g.fillRect(0, 2 * h / 3, w, h / 3);
      g.fillStyle = '#007a3d'; g.font = '900 78px Cairo'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.direction = 'rtl'; g.fillText('الله أكبر', w / 2, h / 2 + 4); }
    else if (kind === 'kw') { g.fillStyle = '#007a3d'; g.fillRect(0, 0, w, h / 3); g.fillStyle = '#fff'; g.fillRect(0, h / 3, w, h / 3); g.fillStyle = '#ce1126'; g.fillRect(0, 2 * h / 3, w, h / 3);
      g.fillStyle = '#111'; g.beginPath(); g.moveTo(0, 0); g.lineTo(w * 0.25, h / 3); g.lineTo(w * 0.25, 2 * h / 3); g.lineTo(0, h); g.fill(); }
    else if (kind === 'ir') { g.fillStyle = '#239f40'; g.fillRect(0, 0, w, h / 3); g.fillStyle = '#fff'; g.fillRect(0, h / 3, w, h / 3); g.fillStyle = '#da0000'; g.fillRect(0, 2 * h / 3, w, h / 3); g.beginPath(); g.arc(w / 2, h / 2, 34, 0, 7); g.fill(); }
    else if (kind === 'cn') { g.fillStyle = '#de2910'; g.fillRect(0, 0, w, h); g.fillStyle = '#ffde00'; g.beginPath(); g.arc(w * 0.2, h * 0.28, 56, 0, 7); g.fill(); for (const [x, y] of [[0.36, 0.12], [0.43, 0.24], [0.43, 0.4], [0.36, 0.52]]) { g.beginPath(); g.arc(w * x, h * y, 18, 0, 7); g.fill(); } }
    else if (kind === 'tr') { g.fillStyle = '#e30a17'; g.fillRect(0, 0, w, h); g.fillStyle = '#fff'; g.beginPath(); g.arc(w * 0.4, h / 2, 100, 0, 7); g.fill(); g.fillStyle = '#e30a17'; g.beginPath(); g.arc(w * 0.45, h / 2, 80, 0, 7); g.fill(); }
    else { g.fillStyle = kind; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(255,255,255,.85)'; g.beginPath(); g.arc(w / 2, h / 2, 90, 0, 7); g.fill(); }
  } });
  const flags = [];
  const flag = (g, kind, x, z, h = 3.4, y = 0) => { const f = G(g, x, y, z); C(f, 0.18, 0.24, 0.12, '#c9a23a', 0, 0.06, 0); C(f, 0.035, 0.035, h, '#c9a23a', 0, h / 2, 0, 8); S(f, 0.09, '#e6c04e', 0, h + 0.05, 0);
    const geo = new THREE.PlaneGeometry(1.5, 1.0, 12, 4); geo.translate(0.75, 0, 0); const m = new THREE.Mesh(geo, new THREE.MeshToonMaterial({ gradientMap: grad, map: flagTex(kind), side: THREE.DoubleSide }));
    m.position.set(0.03, h - 0.62, 0); m.castShadow = true; f.add(m); m.userData.base = Float32Array.from(geo.attributes.position.array); m.userData.seed = flags.length * 1.7; flags.push(m); return f; };
  const waveFlags = (f) => { for (const m of flags) { const pa = m.geometry.attributes.position, b = m.userData.base; for (let i = 0; i < pa.count; i++) { const x = b[i * 3]; pa.setZ(i, Math.sin(f * 0.16 + x * 3.4 + m.userData.seed) * 0.09 * x); pa.setY(i, b[i * 3 + 1] - 0.05 * x * x + Math.sin(f * 0.1 + x * 2 + m.userData.seed) * 0.02 * x); } pa.needsUpdate = true; } };
  const plant = (g, x, z, s = 1) => { const p = G(g, x, 0, z); C(p, 0.3 * s, 0.22 * s, 0.5 * s, '#c96f3f', 0, 0.25 * s, 0); for (let i = 0; i < 6; i++) { const a = i * 1.05; S(p, 0.3 * s, i % 2 ? '#3f8a45' : '#58a652', Math.cos(a) * 0.22 * s, (0.8 + (i % 3) * 0.3) * s, Math.sin(a) * 0.22 * s, 1, 1.5, 1); } return p; };
  const chair = (g, x, z, c = '#7a3b2e', ry = 0, high = false) => { const p = G(g, x, 0, z); p.rotation.y = ry; B(p, 0.62, 0.1, 0.6, c, 0, 0.5, 0); B(p, 0.62, high ? 1.3 : 0.75, 0.1, c, 0, 0.5 + (high ? 0.65 : 0.38), -0.28); for (const sx of [-0.26, 0.26]) for (const sz of [-0.24, 0.24]) B(p, 0.07, 0.5, 0.07, '#3a2a20', sx, 0.25, sz); if (high) { S(p, 0.07, '#e6c04e', -0.26, 1.85, -0.28); S(p, 0.07, '#e6c04e', 0.26, 1.85, -0.28); } return p; };
  const windowW = (g, x, y, z, w = 1.8, h = 2.6, curtain = '#a8323a', ry = 0) => { const p = G(g, x, y, z); p.rotation.y = ry; B(p, w + 0.24, h + 0.24, 0.1, '#f2ead8', 0, 0, 0);
    const pane = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: '#bfe6ff' })); pane.position.z = 0.056; p.add(pane);
    B(p, 0.07, h, 0.06, '#f2ead8', 0, 0, 0.07); B(p, w, 0.07, 0.06, '#f2ead8', 0, 0.2, 0.07);
    for (const s of [-1, 1]) { const cu = B(p, 0.42, h + 0.5, 0.14, curtain, s * (w / 2 + 0.12), -0.1, 0.14); cu.scale.x = 1; } B(p, w + 1.0, 0.16, 0.2, '#c9a23a', 0, h / 2 + 0.28, 0.14); return p; };
  const room = (g, W, D, H, wallM, floorM, o = {}) => {
    const fl = add(tbox(W, 0.2, D + 6, 2), floorM, 0, -0.1, 3, g, { cast: false });
    add(tbox(W, H, 0.3, 3), wallM, 0, H / 2, -D / 2, g); add(tbox(0.3, H, D + 6, 3), wallM, -W / 2, H / 2, 3, g); add(tbox(0.3, H, D + 6, 3), wallM, W / 2, H / 2, 3, g);
    const ce = new THREE.Mesh(new THREE.PlaneGeometry(W, D + 6), new THREE.MeshBasicMaterial({ color: o.ceil || '#f3ecdf' })); ce.rotation.x = Math.PI / 2; ce.position.set(0, H, 3); g.add(ce);
    const wc = o.wains || '#6a4630';
    B(g, W, 1.15, 0.12, wc, 0, 0.575, -D / 2 + 0.2); B(g, W, 0.1, 0.2, o.trim || '#e9dcc0', 0, 1.2, -D / 2 + 0.22); B(g, W, 0.3, 0.26, o.trim || '#e9dcc0', 0, H - 0.15, -D / 2 + 0.2);
    for (const s of [-1, 1]) { B(g, 0.12, 1.15, D + 6, wc, s * (W / 2 - 0.2), 0.575, 3); B(g, 0.2, 0.1, D + 6, o.trim || '#e9dcc0', s * (W / 2 - 0.22), 1.2, 3); B(g, 0.26, 0.3, D + 6, o.trim || '#e9dcc0', s * (W / 2 - 0.2), H - 0.15, 3); }
    for (let x = -W / 2 + 1.2; x < W / 2; x += 2.4) B(g, 0.06, 1.0, 0.04, o.trim || '#e9dcc0', x, 0.6, -D / 2 + 0.27);
    return fl;
  };
  const carpet = (g, w, d, c, c2, x = 0, z = 0) => { B(g, w, 0.03, d, c2, x, 0.015, z, { cast: false }); B(g, w - 0.5, 0.035, d - 0.5, c, x, 0.02, z, { cast: false }); B(g, w - 1.3, 0.04, d - 1.3, c2, x, 0.022, z, { cast: false }); B(g, w - 1.5, 0.045, d - 1.5, c, x, 0.024, z, { cast: false }); };
  const chandelier = (g, x, y, z) => { const p = G(g, x, y, z); C(p, 0.03, 0.03, 1.6, '#c9a23a', 0, 0.8, 0, 6); const t = add(new THREE.TorusGeometry(0.8, 0.05, 8, 24), col('#c9a23a'), 0, 0, 0, p); t.rotation.x = Math.PI / 2; p.traverse((m) => { m.castShadow = false; });
    for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; const b = new THREE.Mesh(new THREE.SphereGeometry(0.11, 10, 8), new THREE.MeshBasicMaterial({ color: '#fff3c4' })); b.position.set(Math.cos(a) * 0.8, 0.16, Math.sin(a) * 0.8); p.add(b); } return p; };
  const shelf = (g, x, z, w = 2.6, h = 3.4) => { const p = G(g, x, 0, z); B(p, w, h, 0.5, '#5a3a26', 0, h / 2, 0); const cs = ['#b8332b', '#2f6fb0', '#e0c14e', '#3f8f6f', '#7a5aa8', '#d9703a', '#f2ead8'];
    for (let row = 0; row < 4; row++) { B(p, w - 0.2, 0.06, 0.5, '#7a5434', 0, 0.5 + row * 0.78, 0.04); let xx = -w / 2 + 0.25; while (xx < w / 2 - 0.3) { const bw = 0.09 + r() * 0.1, bh = 0.42 + r() * 0.22; B(p, bw, bh, 0.3, cs[(r() * cs.length) | 0], xx, 0.53 + row * 0.78 + bh / 2, 0.16); xx += bw + 0.02 + (r() < 0.15 ? 0.25 : 0); } } return p; };
  const frame = (g, tex, w, h, x, y, z, fc = '#c9a23a') => { const p = G(g, x, y, z); B(p, w + 0.22, h + 0.22, 0.08, fc, 0, 0, 0); plane(p, w, h, tex, 0, 0, 0.046); return p; };
  const mic = (g, x, y, z) => { C(g, 0.07, 0.09, 0.03, '#2a2a2e', x, y + 0.015, z, 10); const s = C(g, 0.012, 0.012, 0.34, '#2a2a2e', x, y + 0.17, z + 0.03, 6); s.rotation.x = 0.35; S(g, 0.035, '#55595f', x, y + 0.33, z + 0.09); };
  const tree = (g, x, z, h = 5, c = '#4f9a4a') => { const p = G(g, x, 0, z); C(p, 0.16, 0.22, h * 0.45, '#6a4a32', 0, h * 0.22, 0, 8); S(p, h * 0.28, c, 0, h * 0.62, 0, 1, 1.25, 1); S(p, h * 0.2, '#63ad55', 0.4, h * 0.82, 0.2); return p; };
  const cloudM = new THREE.MeshBasicMaterial({ color: '#ffffff', fog: false });
  const cloud = (g, x, y, z, s = 1) => { const p = G(g, x, y, z); for (const [dx, dy, rr] of [[0, 0, 5], [5, 1, 4], [-5, 0.5, 3.6], [2, 2.6, 3.4], [9, -0.4, 2.8]]) { const m = new THREE.Mesh(new THREE.SphereGeometry(rr * s, 12, 8), cloudM); m.position.set(dx * s, dy * s, 0); m.scale.y = 0.6; m.userData.ndSkip = true; p.add(m); } return p; };
  const birds = (g, n, cx, cy, cz) => { const out = []; for (let i = 0; i < n; i++) { const b = G(g, cx, cy, cz); const w1 = B(b, 0.5, 0.03, 0.14, '#2a2a30', -0.24, 0, 0), w2 = B(b, 0.5, 0.03, 0.14, '#2a2a30', 0.24, 0, 0); b.userData = { w1, w2, i }; out.push(b); } return out; };
  const flyBirds = (bs, f, cx, cy, cz, R = 12) => bs.forEach((b) => { const i = b.userData.i, a = f * 0.02 + i * 1.9; b.position.set(cx + Math.cos(a) * (R + i * 2), cy + Math.sin(f * 0.05 + i) * 0.8 + i * 0.7, cz + Math.sin(a) * (R * 0.5)); b.rotation.y = -a; const fl = Math.sin(f * 0.6 + i) * 0.6; b.userData.w1.rotation.z = fl; b.userData.w2.rotation.z = -fl; });
  const paperDoc = (g, lines, w, h, o = {}) => { const p = G(g, 0, 0, 0); B(p, w, h, 0.03, '#fbf8ee', 0, 0, 0); plane(p, w * 0.96, h * 0.96, textTex(lines, { w: 768, h: Math.round(768 * h / w), bg: '#fbf8ee', fg: '#22201c', border: o.border || '#b79a5a', bw: 14, pad: 0.12, ...o }), 0, 0, 0.017); return p; };
  const stampMesh = (g, text, w, h, colr = '#c81e2a') => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: textTex(text, { w: 768, h: Math.round(768 * h / w), bg: null, fg: colr, border: colr, bw: 26, pad: 0.14 }), transparent: true, alphaTest: 0.3 })); m.userData.ndSkip = true; g.add(m); return m; };


  const palm = (g, x, z, h = 6, y = 0) => { const p = G(g, x, y, z); const lean = (r() - 0.5) * 0.3; for (let i = 0; i < 5; i++) { const c = C(p, 0.2 - i * 0.015, 0.23 - i * 0.015, h / 5 + 0.05, i % 2 ? '#8a6a45' : '#7a5a3a', lean * i * 0.5, h / 10 + i * h / 5, 0, 8); }
    const top = G(p, lean * 2.2, h, 0); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4 + r(), fr = G(top, 0, 0, 0); fr.rotation.y = a; const lf = S(fr, 1, i % 2 ? '#3f8a45' : '#4f9a4a', 1.25, -0.25, 0, 1.5, 0.1, 0.36); lf.rotation.z = -0.42; } S(top, 0.28, '#c98a3a', 0.15, -0.25, 0.1); return p; };
  const ship = (g, x, z, s, hull, ry) => { const sp = G(g, x, 0, z); sp.scale.setScalar(s); sp.rotation.y = ry; B(sp, 16, 2.2, 3.6, hull, 0, 0.9, 0); B(sp, 16.2, 0.3, 3.7, '#f4efe2', 0, 2.05, 0); B(sp, 3, 3.2, 3.0, '#f7f4ee', -5.5, 3.7, 0); B(sp, 3.2, 0.3, 3.2, '#3f8fc8', -5.5, 4.6, 0); C(sp, 0.5, 0.6, 1.8, '#e8202c', -5.9, 6.0, 0, 12);
    const cs = ['#d9553a', '#3f8fc8', '#5aa85a', '#e0c14e', '#7a5aa8', '#e8a23a']; for (let i = 0; i < 5; i++) for (let k = 0; k < 2 + (i % 2); k++) B(sp, 2.0, 0.95, 3.0, cs[(i * 2 + k) % 6], -2.4 + i * 2.15, 2.7 + k * 0.97, 0); return sp; };
  const house = (g, x, z, w = 4, h = 3, d = 4, c = '#e2c79a') => { const p = G(g, x, 0, z); B(p, w, h, d, c, 0, h / 2, 0); B(p, w + 0.3, 0.25, d + 0.3, '#c9a878', 0, h + 0.1, 0); B(p, 0.9, 1.7, 0.1, '#6a4a32', 0, 0.85, d / 2 + 0.03); for (const sx of [-1, 1]) { const wn = new THREE.Mesh(new THREE.PlaneGeometry(0.7, 0.7), new THREE.MeshBasicMaterial({ color: '#8fd0f5' })); wn.position.set(sx * w * 0.3, h * 0.62, d / 2 + 0.03); p.add(wn); } return p; };
  const crane = (g, x, z, c = '#e8a23a', s = 1) => { const cr = G(g, x, 0, z); cr.scale.setScalar(s); for (const sx of [-1, 1]) B(cr, 0.7, 14, 0.7, c, sx * 2.2, 7, 0); B(cr, 6, 0.8, 1.0, c, 0, 14, 0); const arm = B(cr, 0.8, 0.8, 18, c, 0, 14.6, 6); B(cr, 2, 1.6, 2, '#f7f4ee', 0, 13, 2); const hook = G(cr, 0, 14, 10); C(hook, 0.05, 0.05, 6, '#22201c', 0, -3, 0, 5); const box = B(hook, 3.2, 1.5, 1.8, '#d9553a', 0, -6.6, 0); cr.userData = { hook, box }; return cr; };
  const contStack = (g, x, z, n = 6, rows = 2, y0 = 1) => { const cs = ['#d9553a', '#3f8fc8', '#5aa85a', '#e0c14e', '#7a5aa8', '#e8a23a']; for (let i = 0; i < n; i++) for (let k = 0; k < rows - (i % 3 === 2 ? 1 : 0); k++) B(g, 3.6, 1.6, 1.8, cs[(i * 5 + k * 2) % 6], x + i * 3.8, y0 + 0.8 + k * 1.62, z); };

  const trophy = (g, x, y, z, sc = 1) => { const t = G(g, x, y, z); t.scale.setScalar(sc); C(t, 0.26, 0.3, 0.12, '#5a3a26', 0, 0.06, 0, 14); C(t, 0.06, 0.1, 0.3, '#e6b422', 0, 0.27, 0, 10); const cup = add(new THREE.CylinderGeometry(0.3, 0.12, 0.46, 16), col('#f2c230'), 0, 0.64, 0, t); C(t, 0.32, 0.32, 0.05, '#ffd84a', 0, 0.88, 0, 16);
    for (const sx of [-1, 1]) { const h = add(new THREE.TorusGeometry(0.13, 0.035, 6, 12), col('#e6b422'), sx * 0.33, 0.66, 0, t); } const st = S(t, 0.09, '#fff3a0', 0, 1.0, 0); st.material = new THREE.MeshBasicMaterial({ color: '#fff3a0' }); return t; };
  const mulDark = (c) => '#' + new THREE.Color(c).multiplyScalar(0.82).getHexString();
  const SETS = {}; const CFG = E.cfg || {}; const want = (k) => !E.use || E.use.includes(k); const cf = (k) => CFG[k] || {};

  // ================= OFFICE (prime minister) =================
  if (want('office')) { const g = new THREE.Group(), H = {}; SETS.office = { g, H };
    room(g, 15, 10, 6.6, mats.plasterBlue, mats.parquet, { wains: '#6a4630' });
    carpet(g, 8, 5.4, '#a8323a', '#e0c14e', 0, 0.6);
    // desk
    const d = G(g, 0, 0, -2.0); B(d, 3.8, 0.12, 1.6, '#7a4a2a', 0, 1.0, 0); B(d, 3.5, 0.9, 0.1, mats.woodDark, 0, 0.5, 0.68); for (const s of [-1, 1]) B(d, 0.9, 0.94, 1.4, '#6a4028', s * 1.35, 0.47, 0);
    B(d, 3.3, 0.06, 0.02, '#e0c14e', 0, 0.78, 0.74); B(d, 3.3, 0.06, 0.02, '#e0c14e', 0, 0.2, 0.74);
    // desk clutter
    C(d, 0.14, 0.18, 0.05, '#c9a23a', -1.45, 1.085, 0.2); C(d, 0.02, 0.02, 0.5, '#c9a23a', -1.45, 1.33, 0.2, 6); const sh = C(d, 0.12, 0.26, 0.2, '#2f8f5a', -1.45, 1.62, 0.2); H.lamp = sh;
    for (let i = 0; i < 5; i++) B(d, 0.5, 0.025, 0.36, i % 2 ? '#fbf8ee' : '#e9e2cf', 1.2 + (r() - 0.5) * 0.06, 1.075 + i * 0.026, 0.2 + (r() - 0.5) * 0.06).rotation.y = (r() - 0.5) * 0.3;
    B(d, 0.34, 0.1, 0.24, '#22232b', 0.55, 1.11, 0.42); B(d, 0.3, 0.05, 0.1, '#3a3d45', 0.55, 1.18, 0.42);
    const globe = G(d, -0.75, 1.06, 0.1); C(globe, 0.12, 0.15, 0.05, '#5a3a26', 0, 0.025, 0); C(globe, 0.015, 0.015, 0.2, '#c9a23a', 0, 0.14, 0, 6); H.globe = S(globe, 0.2, '#3f8fc8', 0, 0.42, 0); S(H.globe, 0.09, '#6fb35a', 0.13, 0.06, 0.1); S(H.globe, 0.08, '#6fb35a', -0.1, -0.04, 0.14); S(H.globe, 0.07, '#6fb35a', 0.0, 0.1, -0.16);
    H.plate = sign([cf('office').plate || 'رئيس الوزراء'], 1.0, 0.24, d, 0, 1.2, 0.62, { bg: '#1d1a18', fg: '#f0d98a', frame: 0.05, frameCol: '#c9a23a', depth: 0.05 }); H.plate.rotation.x = -0.25; if (cf('office').plate === '') H.plate.visible = false;
    H.pen = B(d, 0.03, 0.03, 0.3, '#22232b', 0.2, 1.08, 0.3); B(d, 0.5, 0.02, 0.66, '#3a5a8a', 0.0, 1.07, 0.1);
    chair(g, 0, -3.0, '#5a2a2a', 0, true); chair(g, -1.7, 0.2, '#7a3b2e', 2.6); chair(g, 1.9, 0.1, '#7a3b2e', -2.5);
    // back wall
    flag(g, 'iq', -2.9, -4.4, 3.8); flag(g, 'iq', 2.9, -4.4, 3.8);
    frame(g, textTex(['جمهورية العراق'], { w: 512, h: 512, bg: '#f3ead2', fg: '#7a5a1a', textY: 0.82, textH: 0.3, draw: (c, w, h) => { c.fillStyle = '#c9a23a'; c.beginPath(); c.arc(w / 2, h * 0.4, 120, 0, 7); c.fill(); c.fillStyle = '#f3ead2'; c.beginPath(); c.arc(w / 2, h * 0.4, 96, 0, 7); c.fill(); c.fillStyle = '#7a5a1a'; c.beginPath(); c.moveTo(w / 2, h * 0.24); c.lineTo(w / 2 + 70, h * 0.5); c.lineTo(w / 2 - 70, h * 0.5); c.fill(); } }), 1.5, 1.5, 0, 4.4, -4.8);
    shelf(g, -5.4, -4.5, 2.8, 3.6);
    // sea-borders wall map (right of the desk)
    const mapTex = textTex(['حدودنا البحرية'], { w: 1024, h: 720, bg: '#7cc0e6', fg: '#12324f', textY: 0.12, textH: 0.2, draw: (c, w, h) => {
      c.fillStyle = '#e9d6a4'; c.beginPath(); c.moveTo(0, h * 0.25); c.lineTo(w * 0.42, h * 0.22); c.lineTo(w * 0.5, h * 0.45); c.lineTo(w * 0.36, h * 0.62); c.lineTo(w * 0.18, h); c.lineTo(0, h); c.fill();
      c.fillStyle = '#d8c08a'; c.beginPath(); c.moveTo(w, h * 0.55); c.lineTo(w * 0.72, h * 0.6); c.lineTo(w * 0.6, h * 0.82); c.lineTo(w * 0.62, h); c.lineTo(w, h); c.fill();
      c.strokeStyle = '#c81e2a'; c.lineWidth = 12; c.setLineDash([34, 22]); c.beginPath(); c.moveTo(w * 0.5, h * 0.45); c.lineTo(w * 0.62, h * 0.58); c.lineTo(w * 0.78, h * 0.5); c.lineTo(w, h * 0.42); c.stroke(); c.setLineDash([]);
      c.fillStyle = '#12324f'; c.font = '900 44px Cairo'; c.direction = 'rtl'; c.textAlign = 'center'; c.fillText('العراق', w * 0.2, h * 0.5); c.fillText('الكويت', w * 0.84, h * 0.84); c.fillText('خور عبد الله', w * 0.66, h * 0.36); } });
    H.map = frame(g, mapTex, 3.6, 2.5, 5.0, 3.2, -4.8, '#5a3a26'); H.pin = S(g, 0.1, '#c81e2a', 5.3, 3.3, -4.66); H.pin.userData.ndSkip = false;
    B(g, 3.0, 0.08, 0.24, '#c9a23a', 5.0, 4.75, -4.62);
    windowW(g, -7.3, 3.4, -0.5, 2.0, 2.8, '#a8323a', Math.PI / 2); windowW(g, 7.3, 3.4, 1.2, 2.0, 2.8, '#a8323a', -Math.PI / 2);
    plant(g, -6.6, -4.2, 1.3); plant(g, 6.7, -4.2, 1.2); plant(g, -6.7, 2.6, 1.1);
    chandelier(g, 0, 5.0, -0.5);
    // side table with tea
    const st = G(g, -3.6, 0, 1.2); C(st, 0.5, 0.5, 0.06, '#7a4a2a', 0, 0.62, 0); C(st, 0.06, 0.2, 0.6, '#5a3a26', 0, 0.3, 0, 8); C(st, 0.07, 0.05, 0.12, '#f7f4ee', 0.1, 0.71, 0.05, 10); C(st, 0.07, 0.05, 0.12, '#f7f4ee', -0.16, 0.71, -0.06, 10);
    // the letter (3D envelope that flies to the desk)
    H.letter = G(g, 0, 0, 0); B(H.letter, 0.7, 0.03, 0.46, '#fbf3d6', 0, 0, 0); B(H.letter, 0.16, 0.035, 0.16, '#c81e2a', 0, 0.004, 0); H.letter.visible = false;
    H.trophy = trophy(g, 0, 1.1, -1.9, 1.3); H.trophy.visible = false;
    H.props = [['#e8a23a', -0.56], ['#3f8fc8', 0], ['#5aa85a', 0.56]].map(([c, x]) => { const e = G(g, x, 1.1, -1.62); B(e, 0.46, 0.06, 0.36, c, 0, 0, 0); B(e, 0.24, 0.02, 0.1, '#fbf8ee', 0.05, 0.035, 0.05); e.visible = false; return e; });
    SETS.office.reset = () => { H.trophy.visible = false; H.props.forEach((e) => { e.visible = false; }); };
    SETS.office.anim = (f) => { waveFlags(f * 0.35); H.globe.rotation.y = f * 0.05; };
  }

  // ================= TALKS (negotiation hall) =================
  if (want('talks')) { const g = new THREE.Group(), H = {}; SETS.talks = { g, H };
    room(g, 17, 11, 7.2, mats.plaster, mats.marble, { wains: '#2f4f6a', trim: '#f2ead8' });
    carpet(g, 7.5, 9.5, '#2f5f8a', '#e0c14e', 0, 0.2);
    // long table running toward the camera
    const t = G(g, 0, 0, 0); H.table = t; t.scale.x = 0.75; B(t, 2.2, 0.12, 7.2, '#7a4a2a', 0, 0.98, 0); B(t, 1.9, 0.86, 6.8, mats.woodDark, 0, 0.46, 0); B(t, 2.0, 0.02, 7.0, '#2f6f5a', 0, 1.045, 0, { cast: false });
    for (const s of [-1, 1]) for (const z of [-2.2, 0, 2.2]) { chair(g, s * 1.42, z, s < 0 ? '#7a3b2e' : '#2f5a4a', s < 0 ? Math.PI / 2 : -Math.PI / 2); mic(t, s * 0.62, 1.05, z); C(t, 0.04, 0.045, 0.2, '#bfe6ff', s * 0.8, 1.15, z + 0.4, 8); B(t, 0.34, 0.02, 0.44, '#fbf8ee', s * 0.72, 1.06, z - 0.35).rotation.y = s * 0.2; }
    // small desk flags
    for (const [s, k] of [[-1, 'iq'], [1, cf('talks').other || 'kw']]) { const p = G(t, s * 0.3, 1.05, -2.9); C(p, 0.06, 0.08, 0.03, '#c9a23a', 0, 0.015, 0, 8); C(p, 0.01, 0.01, 0.4, '#c9a23a', 0, 0.2, 0, 6); plane(p, 0.3, 0.2, flagTex(k), s * 0.16, 0.3, 0); }
    flag(g, 'iq', -3.6, -4.9, 4.2); flag(g, cf('talks').other || 'kw', 3.6, -4.9, 4.2);
    H.banner = sign([cf('talks').banner || 'مفاوضات عراقية – كويتية'], 6.4, 0.9, g, 0, 5.5, -5.25, { bg: '#16324f', fg: '#f6e7b0', frameCol: '#c9a23a', frame: 0.16 });
    // wall clock
    const ck = G(g, 0, 3.9, -5.28); H.clock = ck; C(ck, 0.62, 0.62, 0.1, '#3a2a20', 0, 0, 0, 28).rotation.x = Math.PI / 2; C(ck, 0.54, 0.54, 0.11, '#fbf8ee', 0, 0, 0.005, 28).rotation.x = Math.PI / 2;
    for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; B(ck, 0.03, 0.09, 0.02, '#22201c', Math.sin(a) * 0.45, Math.cos(a) * 0.45, 0.07).rotation.z = -a; }
    H.hh = G(ck, 0, 0, 0.08); B(H.hh, 0.05, 0.3, 0.02, '#22201c', 0, 0.15, 0); H.mh = G(ck, 0, 0, 0.1); B(H.mh, 0.035, 0.44, 0.02, '#c81e2a', 0, 0.22, 0);
    windowW(g, -5.8, 3.6, -5.3, 1.9, 3.0, '#2f5f8a'); windowW(g, 5.8, 3.6, -5.3, 1.9, 3.0, '#2f5f8a');
    plant(g, -7.6, -4.6, 1.4); plant(g, 7.6, -4.6, 1.4); plant(g, -7.7, 2.0, 1.1); plant(g, 7.7, 2.0, 1.1);
    chandelier(g, 0, 5.6, 0.5); chandelier(g, 0, 5.6, -3);
    for (const s of [-1, 1]) { frame(g, textTex([s < 0 ? 'بغداد' : (cf('talks').city || 'الكويت')], { w: 512, h: 384, bg: s < 0 ? '#e9d6a4' : '#bfe0ea', fg: '#3a2a20', textY: 0.8, textH: 0.3, draw: (c, w, h) => { c.fillStyle = s < 0 ? '#c98a4a' : '#5a8fb0'; for (let i = 0; i < 6; i++) c.fillRect(40 + i * 75, h * 0.62 - (60 + ((i * 37) % 90)), 56, 60 + ((i * 37) % 90)); } }), 1.6, 1.2, s * 8.3, 3.4, -1.5).rotation.y = -s * Math.PI / 2; }
    // the old agreement (3D paper) + bin
    H.doc = paperDoc(g, ['اتفاقية', 'خور عبد الله', '2013'], 0.9, 1.2, { accent: ['#22201c', '#16324f', '#8a6a1a'] }); H.doc.position.set(0, 1.07, 1.2); H.doc.rotation.x = -Math.PI / 2;
    H.docStamp = stampMesh(H.doc, 'ملغاة', 0.74, 0.34); H.docStamp.position.set(0, -0.05, 0.03); H.docStamp.rotation.z = 0.3; H.docStamp.visible = false;
    const bin = G(g, 2.6, 0, 3.4); H.bin = bin; add(new THREE.CylinderGeometry(0.42, 0.32, 0.8, 16, 1, true), new THREE.MeshToonMaterial({ gradientMap: grad, color: '#5a6a78', side: THREE.DoubleSide }), 0, 0.4, 0, bin); C(bin, 0.32, 0.32, 0.04, '#4a5560', 0, 0.02, 0);
    // red line + sign
    H.red = B(g, 0.16, 0.03, 7.0, '#e01e2a', 0, 1.062, 0); H.red.material = new THREE.MeshBasicMaterial({ color: '#e8202c' });
    H.redSign = sign(['خط أحمر'], 1.7, 0.7, g, 0, 2.0, -2.4, { bg: '#e01e2a', fg: '#ffffff', frameCol: '#7a0e16', frame: 0.14 }); C(H.redSign, 0.04, 0.04, 0.8, '#3a2a20', 0, -0.7, -0.02, 6);
    // evidence: folders, rolled maps, label
    H.ev = []; const fc = ['#e8a23a', '#3f8fc8', '#5aa85a', '#d9553a', '#7a5aa8', '#e0c14e'];
    for (let i = 0; i < 6; i++) { const e = G(g, -0.45 + (i % 2) * 0.12, 1.08 + i * 0.075, 1.0 + (i % 3) * 0.05); B(e, 0.62, 0.07, 0.46, fc[i], 0, 0, 0); B(e, 0.3, 0.02, 0.14, '#fbf8ee', 0.08, 0.04, 0.06); e.rotation.y = (i % 2 ? 0.25 : -0.18); H.ev.push(e); }
    H.roll = G(g, 0.5, 1.12, 1.25); const rl = C(H.roll, 0.07, 0.07, 1.0, '#f2e2b8', 0, 0, 0, 12); rl.rotation.z = Math.PI / 2; C(H.roll, 0.075, 0.075, 0.08, '#c81e2a', 0, 0, 0, 12).rotation.z = Math.PI / 2;
    H.mapFlat = G(g, 0.52, 1.066, 0.25); plane(H.mapFlat, 0.95, 1.3, textTex(['خارطة المجالات البحرية'], { w: 512, h: 700, bg: '#9fd0ea', fg: '#12324f', textY: 0.1, textH: 0.14, draw: (c, w, h) => { c.fillStyle = '#e9d6a4'; c.beginPath(); c.moveTo(0, h * 0.2); c.lineTo(w * 0.6, h * 0.3); c.lineTo(w * 0.4, h); c.lineTo(0, h); c.fill(); c.strokeStyle = '#c81e2a'; c.lineWidth = 9; c.setLineDash([22, 14]); c.beginPath(); c.moveTo(w * 0.55, h * 0.32); c.lineTo(w, h * 0.7); c.stroke(); } }), 0, 0, 0).rotation.x = -Math.PI / 2;
    H.evSign = sign(['الأدلة'], 0.9, 0.42, g, -0.45, 2.25, 0.9, { bg: '#f0c040', fg: '#22201c', frameCol: '#22201c', frame: 0.08 });
    H.lock = G(g, 0, 2.6, 4.4); B(H.lock, 1.3, 1.05, 0.34, '#f0c040', 0, 0, 0); B(H.lock, 1.34, 0.16, 0.36, '#c99a20', 0, -0.3, 0); const shk = add(new THREE.TorusGeometry(0.42, 0.1, 8, 18, Math.PI), col('#8a8f96'), 0, 0.52, 0, H.lock); C(H.lock, 0.13, 0.13, 0.36, '#22201c', 0, 0.08, 0.0, 12).rotation.x = Math.PI / 2; B(H.lock, 0.1, 0.3, 0.36, '#22201c', 0, -0.1, 0);
    for (let i = -9; i <= 9; i++) { if (Math.abs(i) < 2) continue; const lk = add(new THREE.TorusGeometry(0.16, 0.05, 6, 10), col('#8a8f96'), i * 0.42, 0.1 - Math.abs(i) * 0.012, 0, H.lock); lk.rotation.y = i % 2 ? Math.PI / 2 : 0; } H.lock.visible = false;
    SETS.talks.anim = (f) => { waveFlags(f * 0.3); };
    SETS.talks.reset = () => { for (const k of ['doc', 'red', 'redSign', 'roll', 'mapFlat', 'evSign', 'lock']) H[k].visible = false; H.ev.forEach((e) => { e.visible = false; }); };
  }

  // ================= COURT =================
  if (want('court')) { const g = new THREE.Group(), H = {}; SETS.court = { g, H };
    room(g, 16, 12, 8, mats.plaster, mats.parquet, { wains: '#5a3420', trim: '#e9dcc0' });
    B(g, 16, 2.4, 0.14, mats.woodDark, 0, 2.4, -5.72); carpet(g, 5, 8, '#7a2a34', '#e0c14e', 0, 1.2);
    // bench on a platform
    B(g, 10, 0.5, 3.4, '#6a4028', 0, 0.25, -4.0); B(g, 10.2, 0.06, 3.5, '#e0c14e', 0, 0.52, -4.0, { cast: false });
    B(g, 8.4, 1.5, 0.5, mats.woodDark, 0, 1.25, -2.75); B(g, 8.7, 0.12, 0.9, '#7a4a2a', 0, 2.05, -2.85); for (const x of [-2.8, 0, 2.8]) { B(g, 1.6, 0.9, 0.04, '#7a4a2a', x, 1.2, -2.48); B(g, 1.3, 0.6, 0.02, '#5a3420', x, 1.2, -2.455); }
    for (const x of [-2.6, 0, 2.6]) { const c = chair(g, x, -3.9, '#5a1f28', 0, true); c.position.y = 0.5; c.scale.set(1.25, 1.35, 1.2); mic(g, x + 0.5, 2.11, -2.7); B(g, 0.4, 0.03, 0.3, '#fbf8ee', x - 0.45, 2.125, -2.75); }
    // gavel
    C(g, 0.2, 0.2, 0.05, '#5a3420', 0.95, 2.135, -2.62); H.gavel = G(g, 1.3, 2.2, -2.62); const gh = C(H.gavel, 0.03, 0.03, 0.6, '#a8743f', -0.3, 0, 0, 8); gh.rotation.z = Math.PI / 2; const gk = C(H.gavel, 0.11, 0.11, 0.3, '#7a4a2a', -0.62, 0, 0, 12); gk.rotation.x = Math.PI / 2;
    // title + scales emblem
    sign(['المحكمة الاتحادية العليا'], 6.6, 1.0, g, 0, 6.6, -5.74, { bg: '#1d1a18', fg: '#f0d98a', frameCol: '#c9a23a', frame: 0.18 });
    const sc = G(g, 0, 4.7, -5.6); C(sc, 0.05, 0.05, 1.5, '#c9a23a', 0, 0, 0, 8); B(sc, 2.2, 0.07, 0.07, '#c9a23a', 0, 0.7, 0); S(sc, 0.12, '#e6c04e', 0, 0.82, 0); C(sc, 0.3, 0.4, 0.12, '#c9a23a', 0, -0.78, 0);
    H.pans = []; for (const s of [-1, 1]) { const p = G(sc, s * 1.05, 0.7, 0); C(p, 0.012, 0.012, 0.7, '#c9a23a', 0, -0.35, 0, 5); const pan = add(new THREE.SphereGeometry(0.34, 16, 8, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), new THREE.MeshToonMaterial({ gradientMap: grad, color: '#e6c04e', side: THREE.DoubleSide }), 0, -0.55, 0, p); pan.scale.y = 0.45; H.pans.push(p); } H.scale = sc;
    flag(g, 'iq', -6.9, -5.0, 4.6); flag(g, 'iq', 3.7, -5.0, 4.6);
    // railing
    B(g, 13, 0.1, 0.12, '#7a4a2a', 0, 1.0, 0.4); for (let x = -6.2; x <= 6.2; x += 0.62) if (Math.abs(x) > 1.2) C(g, 0.045, 0.045, 1.0, '#a8743f', x, 0.5, 0.4, 8); for (const s of [-1, 1]) B(g, 0.2, 1.15, 0.2, '#5a3420', s * 1.25, 0.57, 0.4);
    // public benches
    for (const s of [-1, 1]) for (const z of [2.2, 3.8]) { B(g, 4.4, 0.1, 0.6, '#7a4a2a', s * 4.4, 0.5, z); B(g, 4.4, 0.7, 0.1, '#6a4028', s * 4.4, 0.9, z + 0.3); for (const dx of [-2, 0, 2]) B(g, 0.1, 0.5, 0.5, '#5a3420', s * 4.4 + dx, 0.25, z); }
    // lectern with the agreement
    const le = G(g, -2.9, 0.5, -1.2); H.lectern = le; B(le, 0.9, 1.0, 0.6, '#6a4028', 0, 0.5, 0); const top = B(le, 1.0, 0.06, 0.74, '#7a4a2a', 0, 1.06, 0.03); top.rotation.x = 0.35;
    H.doc = paperDoc(g, ['اتفاقية', 'خور عبد الله'], 2.2, 2.9, { accent: ['#22201c', '#16324f'], textY: 0.34, textH: 0.5, draw: (c, w, h) => { c.fillStyle = '#8a8a9a'; for (let i = 0; i < 6; i++) c.fillRect(w * 0.16, h * (0.62 + i * 0.05), w * (0.68 - (i % 3) * 0.1), 10); } }); H.doc.position.set(3.4, 2.6, -1.0);
    const stand = G(g, 3.4, 0.5, -1.05); B(stand, 0.1, 2.2, 0.1, '#5a3420', 0, 0.6, -0.06); B(stand, 1.4, 0.1, 0.7, '#5a3420', 0, 0.05, 0);
    H.stamp = stampMesh(H.doc, 'غير دستوري', 1.9, 0.72); H.stamp.position.set(0, -0.55, 0.05); H.stamp.rotation.z = 0.22; H.stamp.visible = false;
    // wall calendar
    H.cal = G(g, 6.5, 5.1, -5.7); B(H.cal, 2.0, 2.3, 0.08, '#fbf8ee', 0, 0, 0); B(H.cal, 2.0, 0.6, 0.1, '#c81e2a', 0, 0.85, 0); plane(H.cal, 1.9, 0.5, textTex('أيلول 2023', { w: 512, h: 140, bg: '#c81e2a', fg: '#fff' }), 0, 0.85, 0.052); plane(H.cal, 1.8, 1.5, textTex('4', { w: 512, h: 420, bg: '#fbf8ee', fg: '#1d1a18', pad: 0.02 }), 0, -0.25, 0.042);
    for (const x of [-0.6, 0.6]) add(new THREE.TorusGeometry(0.1, 0.025, 6, 12), col('#55595f'), x, 1.15, 0.02, H.cal);
    windowW(g, -7.8, 4.3, -1.0, 2.0, 3.4, '#5a1f28', Math.PI / 2); windowW(g, 7.8, 4.3, 1.5, 2.0, 3.4, '#5a1f28', -Math.PI / 2);
    chandelier(g, -3, 6.2, 0); chandelier(g, 3, 6.2, 0); plant(g, -7.2, -5.0, 1.3); plant(g, 7.2, 2.6, 1.2);
    SETS.court.reset = () => { H.stamp.visible = false; H.doc.visible = !cf('court').noDoc; };
    SETS.court.anim = (f) => { waveFlags(f * 0.3); H.scale.rotation.z = Math.sin(f * 0.05) * 0.05; H.pans.forEach((p) => { p.rotation.z = -H.scale.rotation.z; }); };
  }

  // ================= INTERNATIONAL COURT (exterior) =================
  if (want('intl')) { const g = new THREE.Group(), H = {}; SETS.intl = { g, H };
    add(tbox(160, 0.4, 160, 4), mats.grass, 0, -0.2, -20, g, { cast: false }); B(g, 11, 0.42, 60, '#e6dfcf', 0, -0.19, 8, { cast: false }); B(g, 40, 0.41, 9, '#ded6c4', 0, -0.195, -3.2, { cast: false }); for (let z = -6; z < 36; z += 3) B(g, 11, 0.43, 0.08, '#cfc6b2', 0, -0.19, z, { cast: false });
    const b = G(g, 0, 0, -12);
    for (let i = 0; i < 6; i++) B(b, 22 - i * 0.9, 0.32, 9 - i * 0.7, i % 2 ? '#e9e2d0' : '#f4efe2', 0, 0.16 + i * 0.32, 3.2 - i * 0.05);
    B(b, 24, 11, 9, mats.plaster, 0, 5.5 + 1.9, -3.6); B(b, 3.0, 5.2, 0.3, '#5a3420', 0, 4.5, 0.95); B(b, 3.4, 5.6, 0.2, '#e9dcc0', 0, 4.6, 0.9); for (const s of [-1, 1]) S(b, 0.12, '#e6c04e', s * 0.3, 4.2, 1.13);
    for (let i = 0; i < 6; i++) { const x = -8.5 + i * 3.4; C(b, 0.55, 0.62, 8.2, '#f7f3ea', x, 6.0, 2.6, 18); B(b, 1.5, 0.35, 1.5, '#e9e2d0', x, 2.05, 2.6); B(b, 1.5, 0.4, 1.5, '#e9e2d0', x, 10.3, 2.6); for (let k = 0; k < 6; k++) B(b, 0.05, 7.8, 0.05, '#d9d2c0', x + Math.cos(k * 1.05) * 0.57, 6.0, 2.6 + Math.sin(k * 1.05) * 0.57); }
    B(b, 21, 1.5, 2.2, '#f4efe2', 0, 11.25, 2.4); H.sign = sign([cf('intl').title || 'المحكمة الدولية'], 9.5, 1.05, b, 0, 11.25, 3.56, { bg: '#f4efe2', fg: '#22324f', frame: 0.0, depth: 0.04 });
    const ped = new THREE.Shape(); ped.moveTo(-10.8, 0); ped.lineTo(10.8, 0); ped.lineTo(0, 3.6); ped.closePath(); const pm = add(new THREE.ExtrudeGeometry(ped, { depth: 2.0, bevelEnabled: false }), col('#efe8d8'), 0, 12.0, 1.4, b);
    const em = G(b, 0, 13.3, 3.45); C(em, 0.8, 0.8, 0.1, '#c9a23a', 0, 0, 0, 24).rotation.x = Math.PI / 2; B(em, 1.0, 0.06, 0.06, '#22324f', 0, 0.15, 0.08); B(em, 0.06, 0.8, 0.06, '#22324f', 0, -0.05, 0.08);
    for (const x of [-7, -3.5, 3.5, 7]) { const w = windowW(b, x, 6.2, 0.92, 1.4, 2.6, '#2f5f8a'); }
    // flag row + lamps + hedges + trees
    const pc = ['#3f8fc8', '#f2f2f2', '#5aa85a', '#e0c14e', '#d9703a', '#7a5aa8'];
    for (let i = 0; i < 6; i++) { const s = i % 2 ? 1 : -1, z = 1.5 + Math.floor(i / 2) * 4.6; flag(g, pc[i], s * 6.2, z, 5.2); }
    for (const s of [-1, 1]) for (const z of [0, 6, 12]) { const l = G(g, s * 4.9, 0, z + 2.2); C(l, 0.07, 0.1, 3.2, '#2a2a30', 0, 1.6, 0, 8); const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.24, 12, 8), new THREE.MeshBasicMaterial({ color: '#fff3c4' })); bulb.position.y = 3.3; l.add(bulb); B(g, 3.2, 0.7, 0.9, '#3f8a45', s * 8.4, 0.35, z + 2); }
    for (const [x, z, h] of [[-13, -4, 7], [13, -3, 7.5], [-16, 6, 6], [15, 8, 6.5], [-11, 12, 5.5], [11.5, 14, 5.5], [-20, -8, 8], [21, -9, 8], [-24, 3, 7], [24, 2, 7]]) tree(g, x, z, h, (x * z) % 2 ? '#4f9a4a' : '#3f8a55');
    for (let i = 0; i < 7; i++) cloud(g, -70 + i * 24, 34 + (i % 3) * 7, -70 - (i % 2) * 20, 1.2 + (i % 3) * 0.4);
    H.birds = birds(g, 5, 0, 16, -4);
    // fountain
    const fo = G(g, 0, 0, 7.5); H.fountain = fo; C(fo, 1.7, 1.8, 0.5, '#e9e2d0', 0, 0.25, 0, 24); C(fo, 1.5, 1.5, 0.06, '#5fb4dc', 0, 0.5, 0, 24); C(fo, 0.18, 0.26, 1.3, '#e9e2d0', 0, 0.9, 0, 10); H.jets = []; for (let i = 0; i < 8; i++) H.jets.push(S(fo, 0.09, '#bfe6ff', 0, 1.6, 0));
    SETS.intl.anim = (f) => { waveFlags(f * 0.45); flyBirds(H.birds, f, 0, 16, -4, 14); H.jets.forEach((j, i) => { const t = ((f * 0.045 + i / 8) % 1), a = i * Math.PI / 4; j.position.set(Math.cos(a) * t * 1.1, 1.6 + 1.5 * t - 2.6 * t * t, Math.sin(a) * t * 1.1); }); };
  }

  // ================= SEA (Khor Abdullah) =================
  if (want('sea')) { const g = new THREE.Group(), H = {}; SETS.sea = { g, H, water: true };
    // near shore + pier
    add(tbox(60, 1.2, 14, 4), mats.dirt, -22, 0.0, 12, g); add(tbox(40, 1.2, 10, 4), mats.grass, -32, 0.25, 15, g);
    const pier = G(g, 0, 0, 6); B(pier, 4.2, 0.22, 12, mats.wood, 0, 0.9, 0); for (const z of [-5.5, -2.5, 0.5, 3.5]) for (const s of [-1, 1]) C(pier, 0.2, 0.22, 2.4, '#6a4a32', s * 1.9, 0.1, z, 10);
    for (const s of [-1, 1]) { B(pier, 0.1, 0.1, 11.6, '#7a5434', s * 2.0, 1.9, 0); for (let z = -5.6; z <= 5.6; z += 1.4) B(pier, 0.1, 0.95, 0.1, '#7a5434', s * 2.0, 1.45, z); }
    for (const [x, z] of [[1.3, -4.6], [-1.4, 3.0]]) { C(pier, 0.26, 0.26, 0.7, '#3f8fc8', x, 1.36, z, 12); C(pier, 0.28, 0.28, 0.06, '#e0c14e', x, 1.55, z, 12); }
    B(pier, 0.9, 0.5, 0.6, '#c98a4a', -1.2, 1.26, -3.6); const rope = add(new THREE.TorusGeometry(0.28, 0.07, 8, 16), col('#d9b36a'), 1.2, 1.08, 2.2, pier); rope.rotation.x = Math.PI / 2;
    // the agreement board standing on the pier head
    H.doc = paperDoc(g, ['اتفاقية', 'خور عبد الله', '2013'], 2.3, 3.0, { accent: ['#22201c', '#16324f', '#8a6a1a'] }); H.doc.position.set(0, 3.0, 0.6); B(g, 0.14, 2.2, 0.14, '#5a3420', 0, 1.6, 0.5);
    H.stamp = stampMesh(H.doc, 'ملغاة', 2.0, 0.85); H.stamp.position.set(0, -0.1, 0.06); H.stamp.rotation.z = 0.24; H.stamp.visible = false;
    // red line of floats across the channel
    H.redG = G(g, 0, 0, -5); const rr = C(H.redG, 0.09, 0.09, 80, '#e01e2a', 0, 0.22, 0, 8); rr.rotation.z = Math.PI / 2; rr.material = new THREE.MeshBasicMaterial({ color: '#e8202c' });
    H.floats = []; for (let x = -38; x <= 38; x += 2.4) H.floats.push(S(H.redG, 0.34, x % 4.8 ? '#e8202c' : '#ffffff', x, 0.22, 0));
    H.redSign = sign(['خط أحمر'], 3.4, 1.3, g, 5.6, 2.6, -5, { bg: '#e01e2a', fg: '#ffffff', frameCol: '#7a0e16', frame: 0.2 }); C(H.redSign, 0.12, 0.12, 3.2, '#55595f', 0, -2.0, -0.05, 8); C(H.redSign, 0.9, 0.9, 0.5, '#f0c040', 0, -2.5, -0.05, 14);
    // marker pillar 162
    const pl = G(g, -7.5, 0, -14); H.pillar = pl; for (let i = 0; i < 6; i++) C(pl, 0.85, 0.85, 1.0, i % 2 ? '#f0c040' : '#22201c', 0, 0.3 + i, 0, 18); C(pl, 1.3, 1.3, 0.3, '#8a8f96', 0, -0.05, 0, 18); C(pl, 1.05, 1.05, 0.25, '#55595f', 0, 6.0, 0, 18);
    H.pSign = sign(['162'], 2.6, 1.5, pl, 0, 7.4, 0, { bg: '#fbf8ee', fg: '#c81e2a', frameCol: '#22201c', frame: 0.18, font: 'Cairo' }); H.pLabel = sign(['الدعامة'], 2.6, 0.7, pl, 0, 8.7, 0, { bg: '#22201c', fg: '#f0c040', frame: 0.1 });
    H.beacon = new THREE.Mesh(new THREE.SphereGeometry(0.3, 12, 8), new THREE.MeshBasicMaterial({ color: '#ff5a3a' })); H.beacon.position.set(0, 9.4, 0); pl.add(H.beacon);
    // buoys leading out to sea
    H.buoys = []; for (let i = 0; i < 9; i++) { const bu = G(g, -7.5 + i * 3.2 + 6, 0, -22 - i * 11); C(bu, 0.5, 0.7, 0.8, '#e8202c', 0, 0.3, 0, 12); C(bu, 0.06, 0.06, 1.6, '#55595f', 0, 1.3, 0, 6); S(bu, 0.16, '#f0c040', 0, 2.15, 0); H.buoys.push(bu); }
    // ships
    H.ship1 = ship(g, 16, -46, 1.25, '#22324f', 0.25); H.ship2 = ship(g, -30, -78, 1.5, '#7a2a2a', -0.2);
    const boat = G(g, 7, 0, -1); H.boat = boat; B(boat, 3.4, 0.7, 1.4, '#3f8fc8', 0, 0.3, 0); B(boat, 3.6, 0.12, 1.5, '#f7f4ee', 0, 0.68, 0); B(boat, 0.9, 0.9, 0.9, '#f7f4ee', -0.9, 1.15, 0); C(boat, 0.03, 0.03, 2.2, '#5a3420', 0.6, 1.8, 0, 6);
    // far shores: Faw port (left) and the Kuwaiti side (right)
    add(tbox(120, 1.6, 24, 6), mats.dirt, -70, 0.2, -70, g); const pc = G(g, -42, 1, -62);
    for (let i = 0; i < 4; i++) { const cr = G(pc, i * 9, 0, 0); for (const s of [-1, 1]) B(cr, 0.7, 14, 0.7, '#e8a23a', s * 2.2, 7, 0); B(cr, 6, 0.8, 1.0, '#e8a23a', 0, 14, 0); B(cr, 0.8, 0.8, 18, '#e8a23a', 0, 14.6, 6); B(cr, 2, 1.6, 2, '#f7f4ee', 0, 13, 2); }
    for (let i = 0; i < 14; i++) B(pc, 3.6, 1.6, 1.8, ['#d9553a', '#3f8fc8', '#5aa85a', '#e0c14e'][i % 4], -6 + (i % 7) * 5, 0.8 + Math.floor(i / 7) * 1.62, -5);
    sign(['ميناء الفاو الكبير'], 14, 2.6, pc, 14, 20, -6, { bg: '#16324f', fg: '#f6e7b0', frameCol: '#c9a23a', frame: 0.4 });
    add(tbox(120, 1.4, 30, 6), mats.dirt, 86, 0.1, -80, g); for (let i = 0; i < 7; i++) B(g, 5, 8 + (i * 5) % 12, 5, ['#bfd6e6', '#e9e2d0', '#9fc0d6'][i % 3], 44 + i * 9, 5, -84 - (i % 2) * 6);
    for (let i = 0; i < 8; i++) cloud(g, -100 + i * 30, 36 + (i % 3) * 9, -140 - (i % 2) * 30, 1.6 + (i % 3) * 0.5);
    H.birds = birds(g, 6, 0, 9, -8);
    SETS.sea.reset = () => { for (const k of ['doc', 'redG', 'redSign']) H[k].visible = false; H.pillar.visible = !cf('sea').noPillar; };
    SETS.sea.anim = (f) => { flyBirds(H.birds, f, 2, 9, -10, 13); H.floats.forEach((m, i) => { m.position.y = 0.22 + Math.sin(f * 0.12 + i * 0.8) * 0.09; }); H.buoys.forEach((b, i) => { b.rotation.z = Math.sin(f * 0.07 + i) * 0.12; b.position.y = Math.sin(f * 0.09 + i * 1.3) * 0.1; });
      H.boat.position.y = Math.sin(f * 0.08) * 0.08; H.boat.rotation.z = Math.sin(f * 0.06) * 0.05; H.ship1.position.x = 16 - f * 0.012; H.ship2.position.x = -30 + f * 0.01; H.beacon.visible = (f % 24) < 14; };
  }

  // ================= SHATT AL-ARAB (river -> Ras al-Bisha tip) =================
  if (want('shatt')) { const g = new THREE.Group(), H = {}; SETS.shatt = { g, H, water: true };
    add(tbox(56, 1.4, 124, 6), mats.dirt, -36, 0.0, -30, g); add(tbox(56, 1.4, 124, 6), mats.dirt, 36, 0.0, -30, g);
    for (const s of [-1, 1]) { add(tbox(40, 1.42, 124, 8), mats.grass, s * 46, 0.02, -30, g, { cast: false }); for (let z = 26; z > -90; z -= 3.2) { const m = B(g, 0.5, 0.5, 2.6, '#b9a07a', s * 8.1, 0.55, z); m.rotation.y = (r() - 0.5) * 0.2; } }
    for (let i = 0; i < 17; i++) { palm(g, -10.5 - r() * 16, 24 - i * 6.6 + r() * 2, 5 + r() * 3, 0.7); palm(g, 10.5 + r() * 16, 22 - i * 6.6 + r() * 2, 5 + r() * 3, 0.7); }
    for (let i = 0; i < 6; i++) { house(g, -18 - r() * 12, 14 - i * 17, 4 + r() * 2, 2.6 + r(), 4, i % 2 ? '#e2c79a' : '#d9b98a').position.y = 0.7; house(g, 18 + r() * 12, 8 - i * 17, 4 + r() * 2, 2.6 + r(), 4, i % 2 ? '#dcc8a8' : '#cfb38a').position.y = 0.7; }
    for (const z of [6, -30, -62]) { flag(g, 'iq', -9.6, z, 5.2, 0.7); flag(g, 'ir', 9.0, z - 8, 5.2, 0.7); }
    sign(['العراق'], 3.2, 1.2, g, -11.2, 3.3, 14, { bg: '#16324f', fg: '#f6e7b0', frameCol: '#c9a23a', frame: 0.2 }); C(g, 0.1, 0.1, 2.6, '#55595f', -11.2, 1.6, 13.95, 8);
    sign(['إيران'], 3.2, 1.2, g, 11.2, 3.3, 14, { bg: '#1f5a3a', fg: '#f6e7b0', frameCol: '#c9a23a', frame: 0.2 }); C(g, 0.1, 0.1, 2.6, '#55595f', 11.2, 1.6, 13.95, 8);
    // moored boats + jetty
    for (const [x, z, c] of [[-6.6, 18, '#3f8fc8'], [6.4, 2, '#5aa85a'], [-6.4, -40, '#d9553a'], [6.6, -52, '#e0c14e']]) { const bt = G(g, x, 0, z); B(bt, 1.3, 0.6, 3.4, c, 0, 0.25, 0); B(bt, 1.4, 0.1, 3.5, '#f7f4ee', 0, 0.58, 0); (H.moored = H.moored || []).push(bt); }
    // the delegation boat
    const bo = G(g, 0, 0, 10); H.boat = bo; B(bo, 3.0, 1.0, 7.4, '#f7f4ee', 0, 0.4, 0); B(bo, 3.2, 0.2, 7.6, '#2f5f8a', 0, 0.95, 0); B(bo, 2.4, 0.12, 6.4, mats.wood, 0, 1.06, 0, { cast: false });
    for (const sx of [-1, 1]) { B(bo, 0.06, 0.06, 6.6, '#c9a23a', sx * 1.4, 1.75, 0); for (let z = -3.2; z <= 3.2; z += 0.8) C(bo, 0.03, 0.03, 0.7, '#c9a23a', sx * 1.4, 1.42, z, 6); } B(bo, 1.2, 0.9, 1.0, '#2f5f8a', 0, 1.5, -3.0); B(bo, 1.3, 0.08, 1.1, '#f7f4ee', 0, 1.98, -3.0);
    { const p = G(bo, -1.1, 1.1, -3.5); C(p, 0.02, 0.02, 1.5, '#c9a23a', 0, 0.75, 0, 6); plane(p, 0.75, 0.5, flagTex('iq'), 0.4, 1.2, 0); const q2 = G(bo, 1.1, 1.1, -3.5); C(q2, 0.02, 0.02, 1.5, '#c9a23a', 0, 0.75, 0, 6); plane(q2, 0.75, 0.5, flagTex(cf('shatt').other || 'ir'), 0.4, 1.2, 0); }
    H.wake = []; for (let i = 0; i < 6; i++) { const w = new THREE.Mesh(new THREE.SphereGeometry(0.5, 8, 6), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.7 })); w.scale.y = 0.2; w.userData.ndSkip = true; g.add(w); H.wake.push(w); }
    // Ras al-Bisha tip
    const tip = G(g, -9, 0, -96); const tb = add(tbox(20, 1.4, 20, 4), mats.dirt, 0, 0, 0, tip); tb.rotation.y = Math.PI / 4; add(tbox(13, 1.42, 13, 4), mats.grass, -1, 0.02, 1, tip, { cast: false }).rotation.y = Math.PI / 4;
    const lh = G(tip, -3.5, 0.7, -2); for (let i = 0; i < 6; i++) C(lh, 1.25 - i * 0.09, 1.34 - i * 0.09, 1.7, i % 2 ? '#f7f4ee' : '#d9343a', 0, 0.85 + i * 1.7, 0, 18); C(lh, 1.2, 1.2, 0.2, '#22201c', 0, 10.3, 0, 18); H.lamp = new THREE.Mesh(new THREE.SphereGeometry(0.6, 12, 8), new THREE.MeshBasicMaterial({ color: '#fff3a0' })); H.lamp.position.y = 11.0; lh.add(H.lamp); add(new THREE.ConeGeometry(1.0, 1.0, 14), col('#d9343a'), 0, 12.0, 0, lh);
    flag(tip, 'iq', 3.2, 2.4, 8.5, 0.7); for (let i = 0; i < 5; i++) palm(tip, -7 + i * 2.6 + r(), -8 + r() * 3, 4.5 + r() * 2, 0.7);
    ship(g, 26, -150, 1.4, '#22324f', 0.3); ship(g, -34, -170, 1.6, '#7a2a2a', -0.2); H.ships = g.children.slice(-2);
    for (let i = 0; i < 7; i++) { const bu = G(g, 2 + i * 2.2, 0, -108 - i * 9); C(bu, 0.5, 0.7, 0.8, '#e8202c', 0, 0.3, 0, 12); C(bu, 0.06, 0.06, 1.6, '#55595f', 0, 1.3, 0, 6); S(bu, 0.16, '#f0c040', 0, 2.15, 0); }
    for (let i = 0; i < 9; i++) cloud(g, -120 + i * 30, 40 + (i % 3) * 9, -190 - (i % 2) * 30, 1.6 + (i % 3) * 0.5);
    H.birds = birds(g, 6, 0, 9, -20);
    SETS.shatt.anim = (f) => { waveFlags(f * 0.4); flyBirds(H.birds, f, 0, 10, H.boat.position.z - 14, 9); H.moored.forEach((b, i) => { b.position.y = Math.sin(f * 0.08 + i * 2) * 0.07; b.rotation.z = Math.sin(f * 0.06 + i) * 0.05; });
      H.boat.position.y = Math.sin(f * 0.09) * 0.07; H.boat.rotation.z = Math.sin(f * 0.07) * 0.025; H.lamp.visible = (f % 30) < 18;
      H.wake.forEach((w, i) => { const t = ((f * 0.05 + i / 6) % 1); w.position.set((i % 2 ? 1 : -1) * (1.2 + t * 1.6), 0.08, H.boat.position.z + 3.8 + t * 5); w.scale.set(0.6 + t * 1.6, 0.16, 0.6 + t * 1.6); w.material.opacity = 0.75 * (1 - t); }); };
  }


  // ================= PORTS (Faw at x=0, Mubarak at x=300) =================
  const portZone = (g, ox, o) => { const p = G(g, ox, 0, 0), H = { g: p }; const L = o.len || 120;
    B(p, L, 2.0, 46, '#cfc9bb', 0, 0.0, 17, { cast: false }); B(p, L, 0.06, 0.7, '#f0c040', 0, 1.03, -5.4, { cast: false }); B(p, L, 0.5, 0.5, '#8a8f96', 0, 0.9, -6.1);
    for (let z = 0; z < 38; z += 4.5) B(p, L, 0.05, 0.12, '#b9b3a4', 0, 1.02, z, { cast: false });
    H.lights = []; const nb = o.berths || 12;
    for (let i = 0; i < nb; i++) { const x = -L / 2 + 6 + i * (L - 12) / (nb - 1); C(p, 0.3, 0.36, 0.6, '#22201c', x - 1.2, 1.3, -4.9, 10); C(p, 0.07, 0.09, 3.4, '#55595f', x, 2.7, -4.4, 8);
      sign([String(i + 1)], 1.3, 0.9, p, x, 3.6, -4.38, { bg: '#f0c040', fg: '#1d1a18', frameCol: '#1d1a18', frame: 0.1 });
      const l = new THREE.Mesh(new THREE.SphereGeometry(0.32, 12, 8), new THREE.MeshBasicMaterial({ color: '#39d353' })); l.position.set(x, 4.55, -4.4); p.add(l); H.lights.push(l); }
    H.cranes = (o.cranes || []).map((x, i) => { const c = crane(p, x, -1.2, i % 2 ? '#e8a23a' : '#d9553a'); c.position.y = 1; c.rotation.y = Math.PI; return c; });
    H.ships = (o.ships || []).map(([x, hull], i) => ship(p, x, -12.5, 1.25, hull, i % 2 ? Math.PI : 0));
    for (const [x, z] of (o.stacks || [])) contStack(p, x, z, 5, 3);
    for (const x of (o.sheds || [])) { B(p, 16, 6, 9, '#dfe5ea', x, 4, 31); B(p, 16.6, 0.5, 9.6, '#3f6fb0', x, 7.2, 31); for (let k = -2; k <= 2; k++) B(p, 2.2, 3.4, 0.1, '#55595f', x + k * 3, 2.8, 26.46); }
    const az = o.archZ ?? 24; for (const sx of [-1, 1]) B(p, 1.2, 9, 1.2, '#e9e2d0', sx * 8.5, 5.5, az); B(p, 19, 1.9, 1.3, '#16324f', 0, 10.6, az);
    sign([o.name], 16, 1.5, p, 0, 10.6, az + 0.68, { bg: '#16324f', fg: '#f6e7b0', frame: 0.0, depth: 0.04 });
    (o.flags || []).forEach(([k, x, z]) => flag(p, k, x, z, 6.5, 1.0));
    for (let x = -L / 2 + 10; x < L / 2; x += 22) { C(p, 0.1, 0.14, 7, '#3a3d45', x, 4.5, 20, 8); const b = new THREE.Mesh(new THREE.SphereGeometry(0.34, 10, 8), new THREE.MeshBasicMaterial({ color: '#fff3c4' })); b.position.set(x, 8.1, 20); p.add(b); }
    return H; };
  if (want('faw')) { const g = new THREE.Group(), H = {}; SETS.faw = { g, H, water: true };
    H.P = portZone(g, 0, { len: 140, berths: 13, cranes: [-56, -34, -13, 13, 34, 56], ships: [[-34, '#22324f'], [36, '#7a2a2a'], [3, '#2f5a4a']], stacks: [[-66, 10], [-44, 15], [22, 10], [44, 15]], sheds: [-40, 0, 40], name: 'ميناء الفاو الكبير', flags: [['iq', -12, 3], ['iq', 12, 3]], archZ: 24 });
    H.M = portZone(g, 300, { len: 70, berths: 6, cranes: [-24, 24], ships: [[-16, '#2f5a4a']], stacks: [[-33, 9], [13, 9]], sheds: [-20, 20], name: 'ميناء مبارك', flags: [[cf('faw').flagM || 'kw', -5, 1.5], [cf('faw').flagM2 || 'cn', 5, 1.5]], archZ: 1.0 });
    // signing table in the Mubarak zone
    const tb = G(H.M.g, 0, 1, 8); B(tb, 2.6, 0.1, 1.1, '#7a4a2a', 0, 1.0, 0); B(tb, 2.4, 0.95, 0.9, mats.woodDark, 0, 0.5, 0); B(tb, 2.5, 0.02, 1.0, '#2f6f5a', 0, 1.06, 0, { cast: false }); B(tb, 0.5, 0.02, 0.66, '#fbf8ee', 0, 1.08, 0.05); H.pen = B(tb, 0.03, 0.03, 0.26, '#22232b', 0.3, 1.1, 0.1);
    for (let i = 0; i < 10; i++) cloud(g, -160 + i * 60, 44 + (i % 3) * 9, -200 - (i % 2) * 30, 1.8 + (i % 3) * 0.5);
    H.birds = birds(g, 6, 0, 12, -8); H.stopP = false; H.stopM = true;
    SETS.faw.reset = () => { H.stopP = false; H.stopM = true; H.P.lights.forEach((l) => l.material.color.set('#39d353')); H.M.lights.forEach((l) => l.material.color.set('#e8202c')); H.P.ships.forEach((sp, i) => { sp.position.z = -12.5; }); };
    SETS.faw.anim = (f) => { waveFlags(f * 0.4); flyBirds(H.birds, f, 0, 13, -10, 16);
      for (const [Z, stop] of [[H.P, H.stopP], [H.M, H.stopM]]) { Z.cranes.forEach((c, i) => { const t = stop ? 0.5 : 0.5 + 0.5 * Math.sin(f * 0.07 + i * 1.7); c.userData.hook.position.y = 14 + t * 4.5; c.userData.hook.position.z = 10 - (stop ? 0 : 3 * Math.sin(f * 0.045 + i)); }); Z.ships.forEach((sp, i) => { sp.position.y = Math.sin(f * 0.05 + i * 2) * 0.1; }); } };
  }

  // ================= RAIL (desert track + border gate; junction zone at x=70) =================
  if (want('rail')) { const g = new THREE.Group(), H = {}; SETS.rail = { g, H };
    add(tbox(520, 0.4, 420, 30), mats.dirt, 40, -0.2, -40, g, { cast: false });
    for (let i = 0; i < 16; i++) { const d = S(g, 1, i % 2 ? '#e2c48a' : '#d9b97c', -60 + r() * 220, -0.4, -150 + r() * 200, 14 + r() * 16, 2 + r() * 2.5, 9 + r() * 12); d.castShadow = false; }
    B(g, 4.4, 0.26, 200, '#8a8478', 0, 0.13, -40, { cast: false }); for (let z = 58; z > -138; z -= 1.15) B(g, 3.1, 0.12, 0.32, '#5a4636', 0, 0.3, z, { cast: false }); for (const sx of [-1, 1]) B(g, 0.13, 0.17, 200, '#55595f', sx * 0.76, 0.42, -40);
    for (let z = 50; z > -130; z -= 15) { C(g, 0.1, 0.13, 6, '#6a4a32', -4.4, 3, z, 8); B(g, 1.7, 0.12, 0.12, '#6a4a32', -4.4, 5.5, z); }
    for (const [x, z] of [[-9, 6], [-12, -20], [9, 12], [12, -52], [-10, -70], [10, -84], [-14, -100]]) palm(g, x, z, 5 + r() * 2.5);
    // train (faces -z)
    const tr = G(g, 0, 0.5, 0); H.train = tr; const loco = G(tr, 0, 0, 0); B(loco, 2.7, 2.5, 7.4, '#c8323a', 0, 1.75, 0); B(loco, 2.72, 0.5, 7.42, '#f0c040', 0, 1.2, 0); B(loco, 2.6, 1.3, 2.6, '#f7f4ee', 0, 3.6, 1.8); B(loco, 2.3, 1.2, 1.2, '#a82a30', 0, 2.2, -4.1);
    { const w = new THREE.Mesh(new THREE.PlaneGeometry(2.0, 0.8), new THREE.MeshBasicMaterial({ color: '#8fd0f5' })); w.position.set(0, 3.7, 0.49); loco.add(w); const hl = new THREE.Mesh(new THREE.SphereGeometry(0.28, 10, 8), new THREE.MeshBasicMaterial({ color: '#fff3a0' })); hl.position.set(0, 2.5, -4.75); loco.add(hl); C(loco, 0.26, 0.34, 0.9, '#22201c', 0, 3.5, -2.2, 10); }
    H.wheels = []; const wheel = (par, x, z) => { const w = C(par, 0.52, 0.52, 0.3, '#22201c', x, 0.42, z, 14); w.rotation.z = Math.PI / 2; const hub = C(par, 0.2, 0.2, 0.34, '#c9c9cf', x, 0.42, z, 8); hub.rotation.z = Math.PI / 2; H.wheels.push(w); };
    for (const z of [-2.6, -0.9, 0.9, 2.6]) for (const sx of [-1, 1]) wheel(loco, sx * 1.1, z);
    const cs = ['#3f8fc8', '#5aa85a', '#e0c14e', '#7a5aa8']; for (let i = 0; i < 4; i++) { const wg = G(tr, 0, 0, 8.4 + i * 7.8); B(wg, 2.5, 0.4, 7.2, '#3a3d45', 0, 0.75, 0); B(wg, 2.4, 2.3, 6.6, cs[i], 0, 2.1, 0); for (let k = -3; k <= 3; k++) B(wg, 2.44, 2.3, 0.08, mulDark(cs[i]), 0, 2.1, k * 0.95); for (const z of [-2.4, 2.4]) for (const sx of [-1, 1]) wheel(wg, sx * 1.1, z); B(tr, 0.3, 0.3, 1.2, '#22201c', 0, 0.9, 4.3 + i * 7.8); }
    // barrier + red line at z=-30
    for (const sx of [-1, 1]) { B(g, 0.5, 1.6, 0.5, '#f7f4ee', sx * 3.4, 0.8, -30); B(g, 0.52, 0.3, 0.52, '#e8202c', sx * 3.4, 1.3, -30); }
    H.boom = G(g, -3.4, 1.5, -30); for (let i = 0; i < 9; i++) B(H.boom, 0.76, 0.26, 0.2, i % 2 ? '#f7f4ee' : '#e8202c', 0.5 + i * 0.76, 0, 0); B(H.boom, 0.6, 0.6, 0.4, '#3a3d45', -0.3, 0, 0);
    H.red = new THREE.Mesh(box(9.4, 0.06, 0.7), new THREE.MeshBasicMaterial({ color: '#e8202c' })); H.red.position.set(0, 0.5, -28.6); g.add(H.red);
    C(g, 0.13, 0.16, 6.4, '#55595f', 4.6, 3.2, -36, 10); C(g, 0.5, 0.6, 0.3, '#8a8f96', 4.6, 0.15, -36, 12);
    // border gate
    const bg = G(g, 0, 0, -120); for (const sx of [-1, 1]) B(bg, 1.6, 9, 1.6, '#e9e2d0', sx * 6, 4.5, 0); B(bg, 14.5, 2.0, 1.8, '#16324f', 0, 10, 0); sign([cf('rail').gate || 'المنفذ الحدودي'], 12, 1.5, bg, 0, 10, 0.93, { bg: '#16324f', fg: '#f6e7b0', frame: 0, depth: 0.04 }); flag(bg, cf('rail').flag || 'kw', 9, 2, 8); flag(bg, cf('rail').flag || 'kw', -9, 2, 8);
    for (let i = 0; i < 4; i++) B(bg, 5 + r() * 3, 4 + r() * 5, 5, ['#bfd6e6', '#e9e2d0', '#9fc0d6'][i % 3], -20 + i * 13, 3, -14);
    // ---- junction zone (x = 70)
    const J = G(g, 70, 0, -8); H.J = J; const road = (len, a, cx, cz) => { const rd = G(J, cx, 0.02, cz); rd.rotation.y = a; B(rd, 7.4, 0.06, len, '#3a3d45', 0, 0, 0, { cast: false }); for (let z = -len / 2 + 2; z < len / 2; z += 5) B(rd, 0.22, 0.07, 2.2, '#f7f4ee', 0, 0.02, z, { cast: false }); for (const sx of [-1, 1]) B(rd, 0.16, 0.07, len, '#f0c040', sx * 3.4, 0.02, 0, { cast: false }); return rd; };
    road(44, 0, 0, 24); road(70, 0.69, -0.64 * 35, -0.77 * 35); road(70, -0.69, 0.64 * 35, -0.77 * 35);
    C(J, 0.18, 0.22, 7.6, '#55595f', 0, 3.8, 0, 10); C(J, 0.7, 0.8, 0.4, '#8a8f96', 0, 0.2, 0, 14);
    sign(['طريق التنمية'], 4.2, 1.1, J, 0, 6.9, 0.2, { bg: '#16324f', fg: '#f6e7b0', frameCol: '#c9a23a', frame: 0.16 });
    H.arrow = G(J, 0, 5.4, 0); B(H.arrow, 3.0, 0.5, 0.3, '#e0641a', 1.7, 0, 0); const ah = add(new THREE.ConeGeometry(0.7, 1.4, 4), col('#e0641a'), 3.8, 0, 0, H.arrow); ah.rotation.z = -Math.PI / 2; ah.scale.z = 0.4; C(H.arrow, 0.4, 0.4, 0.5, '#22201c', 0, 0, 0, 12);
    const dest = (txt, x, bgc) => { sign([txt], 2.6, 0.9, J, x, 2.5, -1.2, { bg: bgc, fg: '#ffffff', frameCol: '#1d1a18', frame: 0.12 }); C(J, 0.08, 0.1, 2.1, '#55595f', x, 1.05, -1.26, 8); };
    dest('الفاو', -3.6, '#2f9a4a'); dest('صفوان', 3.6, '#3f6fb0');
    // Safwan gate on the right branch, small Faw port on the left branch
    const sg = G(J, 0.64 * 62, 0, -0.77 * 62); sg.rotation.y = -0.69; for (const sx of [-1, 1]) B(sg, 1.4, 8, 1.4, '#e9e2d0', sx * 5.4, 4, 0); B(sg, 13, 1.8, 1.6, '#3f6fb0', 0, 8.8, 0); sign(['منفذ صفوان'], 10.5, 1.4, sg, 0, 8.8, 0.83, { bg: '#3f6fb0', fg: '#ffffff', frame: 0, depth: 0.04 }); flag(sg, 'kw', 8, -6, 8); flag(sg, 'iq', -8, 2, 8);
    const fp = G(J, -0.64 * 58, 0, -0.77 * 58); crane(fp, 0, 0, '#e8a23a', 0.8); contStack(fp, -8, 6, 4, 2, 0); sign(['ميناء الفاو'], 8, 1.6, fp, 0, 13.5, 2, { bg: '#2f9a4a', fg: '#ffffff', frameCol: '#1d1a18', frame: 0.2 });
    H.trucks = []; for (let i = 0; i < 3; i++) { const t = G(J, 0, 0, 0); B(t, 2.3, 2.1, 1.9, ['#3f8fc8', '#d9553a', '#5aa85a'][i], 0, 1.65, -3.4); B(t, 2.4, 2.5, 5.8, ['#e0c14e', '#3f8fc8', '#e8a23a'][i], 0, 1.95, 0.6); B(t, 2.3, 0.3, 8, '#22201c', 0, 0.75, -0.4);
      const ws = new THREE.Mesh(new THREE.PlaneGeometry(1.9, 0.8), new THREE.MeshBasicMaterial({ color: '#8fd0f5' })); ws.rotation.y = Math.PI; ws.position.set(0, 2.1, -4.36); t.add(ws); for (const z of [-3.2, 1.4, 3.0]) for (const sx of [-1, 1]) { const w = C(t, 0.5, 0.5, 0.36, '#22201c', sx * 1.15, 0.5, z, 12); w.rotation.z = Math.PI / 2; } t.visible = false; H.trucks.push(t); }
    for (const [x, z] of [[-10, 4], [9, 8], [-14, -30], [16, -34], [-30, -22], [30, -20]]) palm(J, x, z, 5 + r() * 2.5);
    for (let i = 0; i < 10; i++) cloud(g, -160 + i * 50, 46 + (i % 3) * 9, -230 - (i % 2) * 30, 1.8 + (i % 3) * 0.5);
    H.birds = birds(g, 4, 0, 12, -30);
    SETS.rail.reset = () => { H.boom.rotation.z = 1.25; H.red.visible = false; H.arrow.rotation.y = 2.34; H.trucks.forEach((t) => { t.visible = false; }); H.train.position.z = 200; };
    SETS.rail.anim = (f) => { waveFlags(f * 0.4); flyBirds(H.birds, f, 20, 13, -30, 20); };
  }


  // ================= OIL (crude -> refinery -> products) =================
  if (want('oil')) { const g = new THREE.Group(), H = {}; SETS.oil = { g, H };
    B(g, 200, 0.4, 160, '#cfc9bb', 0, -0.2, -30, { cast: false }); for (let z = 14; z > -20; z -= 5) B(g, 60, 0.02, 0.14, '#b9b3a4', 0, 0.01, z, { cast: false }); B(g, 60, 0.03, 0.5, '#f0c040', 0, 0.012, 5.2, { cast: false });
    // crude barrels (left)
    H.barrels = []; for (let i = 0; i < 9; i++) { const row = i < 5 ? 0 : 1, k = row ? i - 5 : i; const bx = -8.6 + k * 1.15 + row * 0.57, by = 0.62 + row * 1.2; const b = G(g, bx, by, 0.6 - row * 0.0); C(b, 0.52, 0.52, 1.2, '#2a2a30', 0, 0, 0, 16); for (const dy of [-0.34, 0.34]) C(b, 0.545, 0.545, 0.07, '#55595f', 0, dy, 0, 16); const lab = new THREE.Mesh(new THREE.PlaneGeometry(0.5, 0.36), new THREE.MeshBasicMaterial({ color: '#f0c040' })); lab.position.set(0, 0, 0.53); b.add(lab); H.barrels.push(b); }
    
    // pipe from crude to the refinery and out to the products
    const pipe = (x0, x1, y, z, c = '#8a8f96') => { const p = C(g, 0.16, 0.16, Math.abs(x1 - x0), c, (x0 + x1) / 2, y, z, 10); p.rotation.z = Math.PI / 2; for (let x = Math.min(x0, x1) + 0.6; x < Math.max(x0, x1); x += 1.6) { const fl = C(g, 0.22, 0.22, 0.1, '#55595f', x, y, z, 10); fl.rotation.z = Math.PI / 2; } };
    pipe(-4.2, -2.2, 0.9, 0.4); pipe(2.2, 4.4, 0.9, 0.4, '#c9a23a');
    // refinery (centre)
    const rf = G(g, 0, 0, -1.5); H.rf = rf; B(rf, 6.4, 0.4, 5, '#8a8f96', 0, 0.2, 0);
    for (const [x, h, rr, c] of [[-1.7, 9, 0.75, '#c9d2d8'], [0.4, 12, 0.9, '#dfe5ea'], [2.2, 7, 0.6, '#c9d2d8']]) { C(rf, rr, rr, h, c, x, h / 2 + 0.4, 0, 18); for (let y = 2; y < h; y += 2.2) { const pl = C(rf, rr + 0.36, rr + 0.36, 0.1, '#55595f', x, y + 0.4, 0, 18); add(new THREE.TorusGeometry(rr + 0.36, 0.035, 6, 20), col('#f0c040'), x, y + 1.0, 0, rf).rotation.x = Math.PI / 2; } add(new THREE.SphereGeometry(rr, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), col(c), x, h + 0.4, 0, rf); B(rf, 0.08, h, 0.08, '#55595f', x + rr + 0.3, h / 2 + 0.4, 0.3); for (let y = 0.8; y < h; y += 0.5) B(rf, 0.3, 0.04, 0.04, '#55595f', x + rr + 0.2, y + 0.4, 0.3); }
    for (const [x0, x1, y] of [[-1.7, 0.4, 5], [0.4, 2.2, 4], [-1.7, 2.2, 2.4]]) { const p = C(rf, 0.12, 0.12, Math.abs(x1 - x0), '#c9a23a', (x0 + x1) / 2, y, 0.7, 8); p.rotation.z = Math.PI / 2; }
    C(rf, 0.12, 0.16, 15, '#8a8f96', -3.6, 7.9, -1.4, 8); H.flame = new THREE.Mesh(new THREE.ConeGeometry(0.42, 1.4, 10), new THREE.MeshBasicMaterial({ color: '#ff9a2a' })); H.flame.position.set(-3.6, 16.1, -1.4); rf.add(H.flame); H.flame.userData.ndSkip = true;
    for (const x of [-12, -8.5, 9, 12.5, 16]) { const tk = G(g, x, 0, -9); for (const [dx, dz] of [[-0.9, -0.9], [0.9, -0.9], [-0.9, 0.9], [0.9, 0.9]]) C(tk, 0.1, 0.1, 1.4, '#55595f', dx, 0.7, dz, 6); S(tk, 1.7, '#f4f6f8', 0, 2.6, 0); add(new THREE.TorusGeometry(1.72, 0.05, 6, 24), col('#3f8fc8'), 0, 2.6, 0, tk).rotation.x = Math.PI / 2; }
    for (const [x, z] of [[-18, -16], [-6, -18], [6, -18], [20, -16]]) { C(g, 3.4, 3.4, 4.2, '#e9edf1', x, 2.1, z, 22); C(g, 3.5, 3.5, 0.2, '#c8323a', x, 4.3, z, 22); }
    // products (right): coloured drums, fuel pump, coin stacks
    for (let i = 0; i < 8; i++) { const row = i < 4 ? 0 : 1, k = row ? i - 4 : i; const d = G(g, 5.0 + k * 1.1 + row * 0.55, 0.55 + row * 1.08, 0.5); C(d, 0.48, 0.48, 1.08, ['#3f8fc8', '#5aa85a', '#e8a23a', '#d9553a'][i % 4], 0, 0, 0, 16); for (const dy of [-0.3, 0.3]) C(d, 0.5, 0.5, 0.06, '#f4f6f8', 0, dy, 0, 16); }
    H.coins = [0.5, 0.9, 1.4, 2.0, 2.8].map((h, i) => { const cg = G(g, 5.6 + i * 0.78, 0, 3.0); const n = Math.round(h / 0.11); for (let k = 0; k < n; k++) C(cg, 0.3, 0.3, 0.09, k % 2 ? '#f2c230' : '#e6b422', (k % 3 - 1) * 0.015, 0.05 + k * 0.11, 0, 14); cg.userData.h = h; return cg; });
    H.arrowUp = G(g, 9.9, 0, 3.0); B(H.arrowUp, 0.4, 2.4, 0.2, '#2f9a4a', 0, 1.6, 0); const au = add(new THREE.ConeGeometry(0.65, 1.0, 4), col('#2f9a4a'), 0, 3.3, 0, H.arrowUp); au.scale.z = 0.35;
    for (const [x, z] of [[-14, 6], [15, 7], [-20, -4], [22, -6]]) palm(g, x, z, 5.5 + r() * 2);
    for (let x = -30; x <= 30; x += 3) { C(g, 0.05, 0.05, 2.2, '#8a8f96', x, 1.1, -24, 6); } B(g, 62, 0.06, 0.06, '#8a8f96', 0, 2.1, -24); B(g, 62, 0.06, 0.06, '#8a8f96', 0, 1.2, -24);
    for (let i = 0; i < 8; i++) cloud(g, -120 + i * 36, 40 + (i % 3) * 9, -150 - (i % 2) * 30, 1.6 + (i % 3) * 0.5);
    H.birds = birds(g, 4, 0, 14, -10);
    SETS.oil.reset = () => { H.coins.forEach((c) => { c.scale.y = 0.001; c.visible = false; }); H.arrowUp.visible = false; };
    SETS.oil.anim = (f) => { flyBirds(H.birds, f, 0, 15, -8, 14); H.flame.scale.set(1 + 0.15 * Math.sin(f * 0.9), 1 + 0.25 * Math.sin(f * 0.7 + 1), 1); };
  }

  // ================= PRESS CONFERENCE =================
  if (want('press')) { const g = new THREE.Group(), H = {}; SETS.press = { g, H };
    room(g, 16, 11, 7.4, mats.plasterBlue, mats.parquet, { wains: '#16324f', trim: '#f2ead8' });
    B(g, 10, 0.4, 4.4, '#5a3a26', 0, 0.2, -3.2); B(g, 10.2, 0.06, 4.5, '#c9a23a', 0, 0.42, -3.2, { cast: false }); carpet(g, 5, 6, '#a8323a', '#e0c14e', 0, 2.2);
    // backdrop with repeating logo tiles + title
    const bd = textTex([cf('press').title || 'مؤتمر صحفي'], { w: 1024, h: 640, bg: '#16324f', fg: '#f6e7b0', textY: 0.5, textH: 0.3, draw: (c, w, h) => { for (let y = 0; y < 5; y++) for (let x = 0; x < 6; x++) { c.fillStyle = (x + y) % 2 ? '#1d3f63' : '#1a3858'; c.fillRect(x * w / 6, y * h / 5, w / 6 - 6, h / 5 - 6); c.fillStyle = '#c9a23a'; c.beginPath(); c.arc(x * w / 6 + w / 12, y * h / 5 + h / 10, 16, 0, 7); c.fill(); } c.fillStyle = '#16324f'; c.fillRect(w * 0.12, h * 0.33, w * 0.76, h * 0.34); } });
    frame(g, bd, 5.4, 3.4, 0, 3.7, -5.3, '#c9a23a'); flag(g, 'iq', -5.4, -4.8, 4.6); flag(g, 'iq', 5.4, -4.8, 4.6);
    // podium
    const pd = G(g, 0, 0.42, -2.2); H.podium = pd; B(pd, 1.5, 1.25, 0.7, '#6a4028', 0, 0.62, 0); B(pd, 1.7, 0.1, 0.9, '#7a4a2a', 0, 1.3, 0); B(pd, 1.1, 0.7, 0.03, '#c9a23a', 0, 0.7, 0.36); for (const dx of [-0.45, -0.15, 0.15, 0.45]) mic(pd, dx, 1.35, 0.1);
    H.trophy = trophy(g, 0.52, 1.78, -2.1, 1.25); H.trophy.visible = false;
    // press cameras on tripods + flashes
    H.flashes = []; for (const [x, z, ry] of [[-2.4, 3.6, 0.3], [2.2, 3.9, -0.25], [-0.4, 4.6, 0]]) { const cm = G(g, x, 0, z); cm.rotation.y = ry; for (const a of [0, 2.1, 4.2]) { const l = C(cm, 0.03, 0.03, 1.55, '#22201c', Math.cos(a) * 0.28, 0.75, Math.sin(a) * 0.28, 5); l.rotation.z = Math.cos(a) * 0.36; l.rotation.x = -Math.sin(a) * 0.36; } B(cm, 0.5, 0.36, 0.34, '#2a2a30', 0, 1.66, 0); C(cm, 0.12, 0.14, 0.26, '#16130f', 0, 1.66, -0.3, 12).rotation.x = Math.PI / 2;
      const fl = new THREE.Mesh(new THREE.SphereGeometry(0.2, 10, 8), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.95 })); fl.position.set(x, 2.0, z - 0.25); fl.userData.ndSkip = true; g.add(fl); fl.visible = false; H.flashes.push(fl); }
    for (let i = 0; i < 2; i++) for (let k = 0; k < 4; k++) chair(g, -3.6 + k * 2.4, 5.6 + i * 1.3, '#3a3d45', Math.PI);
    windowW(g, -7.8, 3.8, -1, 2.0, 3.0, '#16324f', Math.PI / 2); windowW(g, 7.8, 3.8, 1, 2.0, 3.0, '#16324f', -Math.PI / 2); plant(g, -7.2, -4.6, 1.3); plant(g, 7.2, -4.6, 1.3); chandelier(g, 0, 5.8, 1);
    SETS.press.reset = () => { H.trophy.visible = false; };
    SETS.press.anim = (f) => { waveFlags(f * 0.3); H.flashes.forEach((fl, i) => { const ph = (f + i * 11) % 31; fl.visible = ph < 2; }); };
  }

  // ---------- old riverside village (جرف النهر القديم): calm sand / palm / teal palette, mud-brick houses with shanasheel, reeds, lanterns, balam boats ----------
  // Same bank layout as shatt (banks at |x| > 8, ground top y = 0.7). CFG.jurf.brand = text on the wooden boards; CFG.jurf.boards = z of the lantern posts that carry one.
  if (want('jurf')) { const g = new THREE.Group(), H = {}; SETS.jurf = { g, H, water: true }; const cj = cf('jurf'), WD = '#5e4230', WD2 = '#7a5236', MUD = ['#dcc39a', '#d2b488', '#e3cda6'], TRIM = '#b99a70', GLOW = '#f6d48a';
    for (const s of [-1, 1]) { add(tbox(56, 1.4, 190, 6), mats.dirt, s * 36, 0.0, -50, g); add(tbox(40, 1.42, 190, 8), mats.grass, s * 48, 0.02, -50, g, { cast: false }); B(g, 0.7, 0.36, 190, '#cbb48c', s * 8.25, 0.86, -50); B(g, 0.9, 0.08, 190, '#b99a70', s * 8.25, 1.07, -50); }
    B(g, 5.6, 0.03, 190, '#e6d3ad', -11.6, 0.705, -50, { cast: false }); for (const x of [-14.5, -8.75]) B(g, 0.16, 0.05, 190, '#c4a97c', x, 0.72, -50, { cast: false });
    const glow = (p, w, h, x, y, z, ry = 0) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: GLOW })); m.position.set(x, y, z); m.rotation.y = ry; p.add(m); return m; };
    const beit = (x, z, w, h, d, c, two) => { const p = G(g, x, 0.7, z); B(p, w, h, d, c, 0, h / 2, 0); B(p, w + 0.26, 0.3, d + 0.26, TRIM, 0, h + 0.15, 0); for (let i = -2; i <= 2; i++) B(p, 0.42, 0.26, 0.2, TRIM, i * w * 0.2, h + 0.42, d / 2);
      B(p, 1.05, 1.75, 0.12, WD, -w * 0.24, 0.875, d / 2 + 0.04); const ar = C(p, 0.525, 0.525, 0.12, WD, -w * 0.24, 1.75, d / 2 + 0.04, 16); ar.rotation.x = Math.PI / 2; S(p, 0.06, '#c9a23a', -w * 0.24 + 0.3, 0.95, d / 2 + 0.12);
      const win = (wx, wy, ww = 0.8, wh = 1.05) => { B(p, ww + 0.22, wh + 0.22, 0.08, WD2, wx, wy, d / 2 + 0.03); glow(p, ww, wh, wx, wy, d / 2 + 0.075); B(p, 0.05, wh, 0.03, WD2, wx, wy, d / 2 + 0.09); B(p, ww, 0.05, 0.03, WD2, wx, wy, d / 2 + 0.09); };
      if (two) { const sy = h - 1.3, sw = w * 0.5, sx = w * 0.2; B(p, sw, 1.7, 0.8, WD2, sx, sy, d / 2 + 0.4); B(p, sw + 0.24, 0.12, 1.0, WD, sx, sy + 0.9, d / 2 + 0.45); B(p, sw + 0.1, 0.12, 0.9, WD, sx, sy - 0.9, d / 2 + 0.42); for (const k of [-1, 1]) { B(p, 0.12, 0.5, 0.6, WD, sx + k * (sw / 2 - 0.15), sy - 1.2, d / 2 + 0.3).rotation.x = 0.5; glow(p, sw * 0.34, 1.05, sx + k * sw * 0.24, sy + 0.05, d / 2 + 0.81); } B(p, 0.06, 1.2, 0.03, WD, sx, sy + 0.05, d / 2 + 0.82); win(-w * 0.24, h - 1.3, 0.7, 0.9); win(w * 0.2, 1.5); }
      else win(w * 0.22, h * 0.58);
      B(p, 0.08, 1.1, 0.9, WD2, w / 2 + 0.03, h - 1.3, 0); glow(p, 0.7, 0.9, w / 2 + 0.08, h - 1.3, 0, Math.PI / 2); return p; };
    [[-19.5, 11, 5.2, 5.6, 5, 0, 1], [-20.5, 1, 4.6, 3.3, 4.6, 1, 0], [-19.2, -20, 5.4, 5.8, 5, 2, 1], [-21, -30, 4.6, 3.4, 4.6, 0, 0], [-19.4, -36.5, 5.2, 5.6, 5, 1, 1], [-20.6, -48, 4.8, 3.3, 4.6, 2, 0], [-19.6, -60, 5.4, 5.8, 5, 0, 1], [-20.8, -74, 4.6, 3.4, 4.6, 1, 0],
      [18.5, 14, 5, 3.4, 4.6, 1, 0], [19.5, 0, 5.4, 5.6, 5, 0, 1], [18.4, -16, 4.8, 3.3, 4.6, 2, 0], [19.6, -32, 5.2, 5.8, 5, 1, 1], [18.6, -48, 4.8, 3.4, 4.6, 0, 0]].forEach(([x, z, w, h, d, ci, two]) => beit(x, z, w, h, d, MUD[ci], two));
    for (let i = 0; i < 16; i++) { palm(g, -27 - (i % 2) * 3.5, 22 - i * 6.6, 6.5 + (i % 3), 0.7); palm(g, 12.2 + (i % 2) * 1.6, 24 - i * 6.2, 5.5 + (i % 3) * 0.8, 0.7); palm(g, 26 + (i % 2) * 4, 20 - i * 6.6, 6.5 + (i % 3), 0.7); }
    for (const z of [14.5, -4, -16.5, -31.5, -43, -55, -68]) palm(g, -16.4, z, 6.2 + (r() * 1.5), 0.7);
    // the mosque across the river: the one turquoise accent of the set
    { const mq = G(g, 17.5, 0.7, -70); B(mq, 9, 5, 8, '#eadbbd', 0, 2.5, 0); B(mq, 9.4, 0.4, 8.4, '#cdb891', 0, 5.2, 0); S(mq, 3.3, '#3d9c98', 0, 5.3, 0, 1, 1.08, 1); C(mq, 0.07, 0.07, 1.3, '#c9a23a', 0, 9.3, 0, 6); S(mq, 0.2, '#c9a23a', 0, 10.0, 0);
      B(mq, 1.4, 2.4, 0.12, WD, -4.52, 1.2, 0).rotation.y = Math.PI / 2; C(mq, 0.72, 0.88, 11, '#eadbbd', -3.4, 5.5, 5.4, 14); C(mq, 1.08, 1.08, 0.36, '#cdb891', -3.4, 8.9, 5.4, 14); C(mq, 0.56, 0.62, 2.2, '#eadbbd', -3.4, 12.0, 5.4, 14); add(new THREE.ConeGeometry(0.72, 1.5, 14), col('#3d9c98'), -3.4, 13.85, 5.4, mq); for (const z of [-2, 0, 2]) glow(mq, 0.9, 1.6, -4.53, 3.2, z, -Math.PI / 2); }
    // reeds along both edges (kept away from the three stages on the left bank, where the camera sits low over the water)
    const reed = (x, z) => { const p = G(g, x, 0, z); for (let i = 0; i < 5; i++) { const h = 1.25 + r() * 1.0, rx = (r() - 0.5) * 0.7, rz = (r() - 0.5) * 0.8; const m = add(new THREE.ConeGeometry(0.075, h, 5), col(i % 2 ? '#7f9a52' : '#6a8744'), rx, h / 2 - 0.05, rz, p); m.rotation.z = (r() - 0.5) * 0.22; if (i % 2 === 0) C(p, 0.055, 0.055, 0.34, '#8a6a45', rx, h - 0.2, rz, 6); } };
    const stages = cj.stages || [19, -12, -27], nearStage = (z) => stages.some((s) => z > s - 7 && z < s + 13);
    for (let z = 34; z > -110; z -= 1.9 + r() * 1.6) { if (!nearStage(z) && r() < 0.8) reed(-7.55 + r() * 0.25, z); if (r() < 0.72) reed(7.55 - r() * 0.25, z); }
    // lantern posts on the left edge; the ones in CFG.boards carry a hanging wooden board
    const boards = cj.boards || [];
    H.posts = (cj.posts || [16, 5, -15, -30, -45, -60, -76]).map((z) => { const p = G(g, -8.95, 0.7, z); C(p, 0.09, 0.115, 3.5, WD, 0, 1.75, 0, 8); B(p, 2.0, 0.09, 0.09, WD, -0.05, 3.32, 0); B(p, 0.02, 0.28, 0.02, '#2a2420', 0.82, 3.15, 0); B(p, 0.32, 0.06, 0.32, '#2a2420', 0.82, 3.0, 0);
      const gl = new THREE.Mesh(new THREE.SphereGeometry(0.17, 10, 8), new THREE.MeshBasicMaterial({ color: '#ffdf9a' })); gl.position.set(0.82, 2.8, 0); p.add(gl); B(p, 0.32, 0.05, 0.32, '#2a2420', 0.82, 2.6, 0);
      if (boards.includes(z) && cj.brand) { for (const k of [-1, 1]) B(p, 0.02, 0.3, 0.02, '#2a2420', -0.85 + k * 0.6, 3.13, 0); sign([cj.brand], 1.7, 0.56, p, -0.85, 2.72, 0, { bg: WD, fg: '#fff3d6', frameCol: '#2a2420', frame: 0.1 }); } return p; });
    // jetty + balam boats
    { const j = G(g, -5.9, 0, cj.jetty ?? 6); B(j, 4.6, 0.14, 1.7, mats.wood, 0, 0.72, 0); for (const x of [-1.8, 0, 1.8]) for (const z of [-0.75, 0.75]) C(j, 0.09, 0.09, 1.6, WD, x, 0.1, z, 8); }
    H.moored = []; const balam = (x, z, ry, c = '#6a4a32') => { const b = G(g, x, 0, z); b.rotation.y = ry; B(b, 1.2, 0.5, 5.0, c, 0, 0.2, 0); B(b, 1.3, 0.08, 5.1, '#8a6a45', 0, 0.47, 0); for (const s of [-1, 1]) B(b, 0.85, 0.42, 1.3, c, 0, 0.44, s * 2.8).rotation.x = -s * 0.5; B(b, 1.0, 0.06, 0.3, '#c9a878', 0, 0.5, 0.9); B(b, 1.0, 0.06, 0.3, '#c9a878', 0, 0.5, -0.9); const pl = C(b, 0.035, 0.035, 4.2, '#8a6a45', 0.25, 1.2, 0.3, 6); pl.rotation.x = 1.3; H.moored.push(b); return b; };
    balam(-4.7, (cj.jetty ?? 6) - 2.4, 0.08); balam(6.6, -8, -0.1, '#5e4230'); balam(-6.6, -44, 0.05); balam(6.7, -40, 0.1, '#7a5236');
    for (let i = 0; i < 5; i++) cloud(g, -110 + i * 52, 46 + (i % 2) * 12, -215 - (i % 2) * 25, 1.5 + (i % 3) * 0.4);
    H.stars = G(g, 0, 0, 0); { const sm_ = new THREE.MeshBasicMaterial({ color: '#fff6d8', fog: false }); for (let i = 0; i < 110; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.28 + r() * 0.42, 6, 4), sm_); m.position.set(-270 + r() * 540, 26 + r() * 170, -250 - r() * 30); m.userData.ndSkip = true; H.stars.add(m); } } H.stars.visible = false;
    H.birds = birds(g, 4, 0, 11, -30);
    // a moon to crane to, and water effects the story places itself: H.rip (flat rings) and H.drops (splash drops)
    H.moon = new THREE.Mesh(new THREE.SphereGeometry(9, 24, 16), new THREE.MeshBasicMaterial({ color: '#f6f0d2', fog: false })); H.moon.position.set(...(cj.moon || [-34, 74, -235])); H.moon.userData.ndSkip = true; g.add(H.moon); H.moon.visible = false;
    { const c1 = new THREE.Mesh(new THREE.SphereGeometry(2.2, 12, 8), new THREE.MeshBasicMaterial({ color: '#e2d9b4', fog: false })); c1.position.set(-2.5, 2, 8); c1.scale.z = 0.2; H.moon.add(c1); const c2 = c1.clone(); c2.position.set(3, -3, 8); c2.scale.setScalar(0.6); c2.scale.z = 0.12; H.moon.add(c2); H.moon.children.forEach((m) => (m.userData.ndSkip = true)); }
    H.rip = []; for (let i = 0; i < 10; i++) { const m = new THREE.Mesh(new THREE.RingGeometry(0.82, 1, 28), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.7, side: THREE.DoubleSide, depthWrite: false })); m.rotation.x = -Math.PI / 2; m.userData.ndSkip = true; m.visible = false; g.add(m); H.rip.push(m); }
    H.drops = []; for (let i = 0; i < 18; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.12, 8, 6), new THREE.MeshBasicMaterial({ color: '#f4fbff', transparent: true, opacity: 0.9 })); m.userData.ndSkip = true; m.visible = false; g.add(m); H.drops.push(m); }
    SETS.jurf.anim = (f, night) => { H.stars.visible = H.moon.visible = !!night; flyBirds(H.birds, f, 0, 12, -34, 10); H.moored.forEach((b, i) => { b.position.y = Math.sin(f * 0.08 + i * 2) * 0.06; b.rotation.z = Math.sin(f * 0.06 + i) * 0.04; }); };
  }

  // generic story signs: CFG[set].signs = { id: [lines, w, h, opts] }  -> H.s[id] (hidden until the story places it)
  for (const k in SETS) { const st = SETS[k]; st.H.s = {}; const sg = cf(k).signs || {};
    for (const id in sg) { const [lines, w, h, o = {}] = sg[id]; const sn = sign(lines, w, h, st.g, 0, 0, 0, o);
      if (o.tail) { const tl = B(sn, 0.34, 0.34, 0.06, o.bg || '#f6f1e4', (o.tailX ?? 0.25) * w, -h / 2 - 0.02, 0.0); tl.rotation.z = Math.PI / 4; const tl2 = B(sn, 0.44, 0.44, 0.05, o.frameCol || '#3a2a20', (o.tailX ?? 0.25) * w, -h / 2 - 0.05, -0.02); tl2.rotation.z = Math.PI / 4; }
      if (o.pole) { C(sn, 0.07, 0.07, o.pole, '#55595f', 0, -h / 2 - o.pole / 2, -0.06, 8); }
      sn.visible = false; st.H.s[id] = sn; } }
  return SETS;
}
