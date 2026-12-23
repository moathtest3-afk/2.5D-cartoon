// قصر الهان وجرة الزلازل (8 تنانين و8 ضفادع). USE: ['palace']. مقابض H: balls[8] تنقلب، drop(i,t) يطيّح كرة i.
export async function buildPalace(E) {
  const { THREE, add, box, toon, texM, P, textTex } = E, PI = Math.PI;
  const g = new THREE.Group(), H = {};
  const C = {}, col = (c) => (C[c] ||= toon({ color: c }));
  const cyl = (p, r1, r2, h, c, x, y, z, n = 24) => add(new THREE.CylinderGeometry(r1, r2, h, n), col(c), x, y, z, p);
  const B = (p, w, h, d, c, x, y, z) => add(box(w, h, d), col(c), x, y, z, p);
  const S = (p, r, c, x, y, z, s = [1, 1, 1]) => { const m = add(new THREE.SphereGeometry(r, 18, 12), col(c), x, y, z, p); m.scale.set(...s); return m; };
  const G = (p, x, y, z, ry = 0) => { const o = new THREE.Group(); o.position.set(x, y, z); o.rotation.y = ry; p.add(o); return o; };
  // floor, carpet, walls
  add(box(30, 0.2, 40), texM(P.planks(31), 8, 10, '#b98a62'), 0, -0.1, -6, g);
  B(g, 2.6, 0.02, 16, '#a8262c', 0, 0.01, -3); for (const s of [-1, 1]) B(g, 0.14, 0.03, 16, '#e0ab3c', s * 1.25, 0.015, -3);
  B(g, 30, 8, 0.4, '#6e2a28', 0, 4, -12.2);
  for (let x = -9; x <= 9; x += 3) { B(g, 2.1, 3.6, 0.1, '#3a1d20', x, 2.6, -11.95); for (let k = -0.75; k <= 0.8; k += 0.375) B(g, 0.06, 3.5, 0.06, '#c8953a', x + k, 2.6, -11.86); for (let y = 1.2; y <= 4.2; y += 0.6) B(g, 2.0, 0.06, 0.06, '#c8953a', x, y, -11.85); }
  // columns, beam, lanterns
  for (const z of [1.5, -3, -7.5]) for (const s of [-1, 1]) { const x = s * 3.9; cyl(g, 0.34, 0.36, 6, '#b3302b', x, 3, z); cyl(g, 0.5, 0.56, 0.32, '#8d8478', x, 0.16, z); cyl(g, 0.44, 0.36, 0.3, '#e0ab3c', x, 5.6, z); }
  for (const z of [1.5, -3, -7.5]) { B(g, 9, 0.4, 0.4, '#7a2422', 0, 5.9, z); B(g, 9, 0.12, 0.44, '#e0ab3c', 0, 5.66, z); }
  const lan = (x, y, z) => { cyl(g, 0.02, 0.02, 0.9, '#2a1c18', x, y + 0.75, z, 6); S(g, 0.3, '#ff5a36', x, y, z, [1, 0.86, 1]); cyl(g, 0.14, 0.14, 0.09, '#e0ab3c', x, y + 0.28, z); cyl(g, 0.14, 0.14, 0.09, '#e0ab3c', x, y - 0.28, z); cyl(g, 0.03, 0.03, 0.26, '#e0ab3c', x, y - 0.45, z, 6); };
  for (const z of [-0.8, -5.4]) for (const s of [-1, 1]) lan(s * 2.9, 3.9, z);
  // throne dais
  for (let i = 0; i < 3; i++) B(g, 5 - i * 0.7, 0.22, 2.6 - i * 0.45, i % 2 ? '#b3302b' : '#8a5a34', 0, 0.11 + i * 0.22, -9.6);
  B(g, 2.2, 2.6, 0.25, '#e0ab3c', 0, 1.9, -10.45); B(g, 1.7, 2.1, 0.1, '#a8262c', 0, 1.85, -10.28); for (const s of [-1, 1]) S(g, 0.2, '#f2c552', s * 1.1, 3.3, -10.4);
  // the seismoscope
  const jar = G(g, 0, 0, -1.2); H.jar = jar;
  cyl(jar, 1.05, 1.15, 0.14, '#6b5134', 0, 0.07, 0, 40);
  const prof = [[0.02, 0.14], [0.34, 0.16], [0.56, 0.42], [0.66, 0.82], [0.6, 1.18], [0.42, 1.44], [0.24, 1.56], [0.2, 1.66], [0.02, 1.72]].map(([x, y]) => new THREE.Vector2(x, y));
  add(new THREE.LatheGeometry(prof, 48), toon({ color: '#b07b35', side: THREE.DoubleSide }), 0, 0, 0, jar);
  const ring = (r, y, t = 0.035) => { const m = add(new THREE.TorusGeometry(r, t, 10, 56), col('#e6b84a'), 0, y, 0, jar); m.rotation.x = PI / 2; };
  ring(0.665, 0.82, 0.05); ring(0.55, 0.42); ring(0.56, 1.22); ring(0.22, 1.66, 0.05); S(jar, 0.11, '#e6b84a', 0, 1.82, 0);
  H.balls = []; H.mouth = [];
  for (let i = 0; i < 8; i++) {
    const a = i * PI / 4, d = G(jar, 0, 0, 0, a); // local +z points outward
    const neck = add(new THREE.CapsuleGeometry(0.085, 0.24, 4, 12), col('#e6b84a'), 0, 1.13, 0.66, d); neck.rotation.x = 1.15;
    S(d, 0.13, '#efc14f', 0, 1.06, 0.83, [1, 0.85, 1.15]);
    B(d, 0.15, 0.06, 0.2, '#efc14f', 0, 1.085, 0.99); const jaw = B(d, 0.13, 0.045, 0.18, '#d29c33', 0, 0.955, 0.96); jaw.rotation.x = 0.35;
    for (const s of [-1, 1]) { S(d, 0.032, '#231a14', s * 0.075, 1.14, 0.93); const h = add(new THREE.ConeGeometry(0.035, 0.17, 8), col('#fff0c2'), s * 0.075, 1.19, 0.76, d); h.rotation.x = -0.9; }
    const ball = S(d, 0.066, '#f7d36a', 0, 1.02, 1.05); H.balls.push(ball); H.mouth.push(jaw);
    const fz = 1.12; S(d, 0.14, '#5f7d52', 0, 0.27, fz - 0.03, [1.1, 0.8, 1.2]); S(d, 0.1, '#6f9160', 0, 0.4, fz + 0.05, [1.15, 0.8, 1]);
    for (const s of [-1, 1]) { S(d, 0.042, '#e8d27a', s * 0.065, 0.48, fz + 0.07); S(d, 0.018, '#161210', s * 0.065, 0.49, fz + 0.105); S(d, 0.06, '#52704a', s * 0.14, 0.19, fz - 0.02, [1, 0.6, 1.4]); }
    S(d, 0.06, '#2a1a18', 0, 0.39, fz + 0.12, [1.2, 0.5, 0.5]);
  }
  /** t 0..1: ball i leaves the dragon and lands in the toad */
  H.drop = (i, t) => { const b = H.balls[i], k = Math.max(0, Math.min(1, t)); b.position.set(0, 1.02 - 0.6 * k * k, 1.05 + 0.18 * k); H.mouth[i].rotation.x = 0.35 + 0.5 * Math.min(1, k * 4); };
  for (const [x, y, z, c, I] of [[-3, 3.6, 0.5, '#ffb066', 9], [3, 3.6, -3.5, '#ff8a4a', 9], [0, 3.4, -8.8, '#ffc27a', 10]]) { const l = new THREE.PointLight(c, I, 9, 1.4); l.position.set(x, y, z); g.add(l); }
  return { palace: { g, H, anim: () => {} } };
}
