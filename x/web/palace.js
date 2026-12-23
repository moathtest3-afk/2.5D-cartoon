// قصر الهان وجرة الزلازل (8 تنانين و8 ضفادع). USE: ['palace']. مقابض H: balls[8] تنقلب، drop(i,t) يطيّح كرة i.
import { GLTFLoader } from './lib/GLTFLoader.js';
export async function buildPalace(E) {
  const { THREE, add, box, toon, texM, P, textTex, sign } = E, PI = Math.PI;
  const g = new THREE.Group(), H = {};
  const C = {}, col = (c) => (C[c] ||= toon({ color: c }));
  const cyl = (p, r1, r2, h, c, x, y, z, n = 24) => add(new THREE.CylinderGeometry(r1, r2, h, n), col(c), x, y, z, p);
  const B = (p, w, h, d, c, x, y, z) => add(box(w, h, d), col(c), x, y, z, p);
  const S = (p, r, c, x, y, z, s = [1, 1, 1]) => { const m = add(new THREE.SphereGeometry(r, 18, 12), col(c), x, y, z, p); m.scale.set(...s); return m; };
  const G = (p, x, y, z, ry = 0) => { const o = new THREE.Group(); o.position.set(x, y, z); o.rotation.y = ry; p.add(o); return o; };
  // floor, carpet, walls
  add(box(30, 0.2, 40), texM(P.planks(31), 8, 10, '#b98a62'), 0, -0.1, -6, g);
  B(g, 2.6, 0.02, 16, '#a8262c', 0, 0.01, -3); for (const s of [-1, 1]) B(g, 0.14, 0.03, 16, '#e0ab3c', s * 1.25, 0.015, -3);
  B(g, 30, 8, 0.4, '#5a1f22', 0, 4, -12.2);
  const BL = []; // sculpted architecture (jar/blender/palace.py), placed below once the env map exists
  // the seismoscope: sculpted in Blender (jar/blender/jar.py), lit as real metal
  const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
  const [ec, e] = cv(1024, 512); const gr = e.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, '#6a4a3a'); gr.addColorStop(.45, '#8a4a30'); gr.addColorStop(.55, '#4a1e18'); gr.addColorStop(1, '#160a0a'); e.fillStyle = gr; e.fillRect(0, 0, 1024, 512);
  const soft = (x, y, rx, ry, c) => { e.save(); e.translate(x, y); e.scale(rx, ry); const q = e.createRadialGradient(0, 0, 0, 0, 0, 1); q.addColorStop(0, c); q.addColorStop(.55, c); q.addColorStop(1, 'rgba(0,0,0,0)'); e.fillStyle = q; e.fillRect(-1, -1, 2, 2); e.restore(); };
  soft(170, 150, 90, 120, '#fff3d8'); soft(470, 90, 200, 50, '#ffd9a0'); soft(830, 190, 60, 160, '#bcd6ff'); soft(640, 250, 26, 90, '#ffffff'); soft(330, 300, 30, 50, '#ff8a4a'); soft(980, 280, 40, 60, '#ffb060');
  const env = new THREE.CanvasTexture(ec); env.mapping = THREE.EquirectangularReflectionMapping; env.colorSpace = THREE.SRGBColorSpace;
  const noInk = new THREE.ShaderMaterial({ side: THREE.DoubleSide, vertexShader: `varying float vD; void main(){ vec4 mv = modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }`, fragmentShader: `varying float vD; void main(){ gl_FragColor=vec4(0.,0.,0.,vD); }` });
  const gltf = await new GLTFLoader().loadAsync('./models/jar.glb'), K = {};
  gltf.scene.traverse((o) => { if (!o.isMesh) return; o.castShadow = o.receiveShadow = true; o.material.envMap = env; o.material.envMapIntensity = o.material.name === 'ball' ? 1.9 : 1.35; });
  for (const n of ['body', 'head', 'jaw', 'toad', 'ball']) K[n] = gltf.scene.getObjectByName(n);
  const jar = G(g, 0, 0, -1.2); H.jar = jar; jar.add(K.body.clone());
  H.balls = []; H.mouth = [];
  for (let i = 0; i < 8; i++) {
    const d = G(jar, 0, 0, 0, i * PI / 4), S_ = 0.84, hd = G(d, 0, 1.18 * (1 - S_), 0.8 * (1 - S_)); hd.scale.setScalar(S_); hd.add(K.head.clone());
    const jaw = K.jaw.clone(); hd.add(jaw); H.mouth.push(jaw);
    const toad = K.toad.clone(); toad.position.set(0, 0.12, 0.93); d.add(toad);
    const ball = K.ball.clone(); d.add(ball); H.balls.push(ball);
  }
  jar.traverse((o) => { if (o.isMesh) o.userData.nd = noInk; }); // after cloning: clone() would turn the material into plain JSON
  H.drop = (i, t) => { const b = H.balls[i], k = Math.max(0, Math.min(1, t)); b.position.set(0, 1.12 - 0.63 * k * k, 1.02 + 0.15 * k); H.mouth[i].rotation.x = 0.04 + 0.45 * Math.min(1, k * 4); };
  for (let i = 0; i < 8; i++) H.drop(i, 0);
  // architecture from Blender
  const pg = await new GLTFLoader().loadAsync('./models/palace.glb');
  pg.scene.traverse((o) => { if (!o.isMesh) return; const m = o.material; m.envMap = env; m.envMapIntensity = m.name === 'lacquer' || m.name === 'lacquer2' ? 0.55 : 1.0; o.receiveShadow = true; o.castShadow = m.name !== 'glow'; });
  const put = (n, x, y, z, sc = 1) => { const o = pg.scene.getObjectByName(n).clone(); o.position.set(x, y, z); o.scale.setScalar(sc); g.add(o); o.traverse((m) => { if (m.isMesh) m.userData.nd = noInk; }); return o; };
  for (const z of [1.5, -3, -7.5]) { for (const s of [-1, 1]) put('column', s * 3.9, 0, z); put('beam', 0, 6.05, z); }
  for (let x = -9; x <= 9; x += 3) if (x) put('window', x, 2.6, -11.9);
  put('window', 0, 2.6, -11.95);
  put('throne', 0, 0, 0);
  H.lanterns = []; for (const z of [-0.8, -5.4]) for (const s of [-1, 1]) H.lanterns.push(put('lantern', s * 2.9, 3.9, z));
  for (const s of [-1, 1]) { put('ding', s * 2.75, 0, -7.6, 1.15); put('ding', s * 3.0, 0, -1.9, 0.95); }
  for (const s of [-1, 1]) { const hd = G(g, s * 1.2, 1.72, -10.0); const h = K.head.clone(); h.position.set(0, -1.18 * 0.95, -0.8 * 0.95); hd.add(h); hd.scale.setScalar(0.95); hd.traverse((m) => { if (m.isMesh) m.userData.nd = noInk; }); }
  // drama: key and rim spots, a shaft of light, lantern halos, floating dust
  const spot = (c, I, x, y, z, ang, shadow) => { const l = new THREE.SpotLight(c, I, 16, ang, 0.65, 1.2); l.position.set(x, y, z); l.target.position.set(0, 0.8, -1.2); l.castShadow = shadow; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -0.0005; g.add(l, l.target); return l; };
  spot('#ffe2b0', 38, 1.6, 4.6, 1.2, 0.5, true); spot('#7fa8ff', 30, -2.6, 2.6, -3.6, 0.55, false);
  const glow = (() => { const [c, q] = cv(128, 128), r = q.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.3, 'rgba(255,255,255,.4)'); r.addColorStop(1, 'rgba(255,255,255,0)'); q.fillStyle = r; q.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
  const fx = (m, x, y, z) => { m.position.set(x, y, z); m.userData.ndSkip = true; m.renderOrder = 6; g.add(m); return m; };
  const add_ = (o) => new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, side: THREE.DoubleSide, ...o });
  for (const z of [-0.8, -5.4]) for (const s of [-1, 1]) fx(new THREE.Mesh(new THREE.PlaneGeometry(1.7, 1.7), add_({ map: glow, color: '#ff7a3a', opacity: 0.55 })), s * 2.9, 3.9, z + 0.33);
  const [bc, bq] = cv(8, 256), bg = bq.createLinearGradient(0, 0, 0, 256); bg.addColorStop(0, 'rgba(255,255,255,.9)'); bg.addColorStop(1, 'rgba(255,255,255,0)'); bq.fillStyle = bg; bq.fillRect(0, 0, 8, 256);
  fx(new THREE.Mesh(new THREE.CylinderGeometry(0.05, 1.9, 7.5, 40, 1, true), add_({ map: new THREE.CanvasTexture(bc), color: '#ffcf8a', opacity: 0.055 })), 0, 4.15, -1.2);
  const r = P.rng(41); H.dust = [];
  for (let i = 0; i < 70; i++) H.dust.push(fx(new THREE.Mesh(new THREE.PlaneGeometry(0.03, 0.03), add_({ map: glow, color: '#ffe1a8', opacity: 0.8 })), (r() - 0.5) * 3, 0.4 + r() * 3, -1.2 + (r() - 0.5) * 2.6));
  for (const [x, y, z, c, I] of [[-3, 3.6, 0.5, '#ffb066', 5], [3, 3.6, -3.5, '#ff8a4a', 5], [0, 3.4, -8.8, '#ffc27a', 10]]) { const l = new THREE.PointLight(c, I, 9, 1.4); l.position.set(x, y, z); g.add(l); }
  // ---------- extra props (jar/blender/scenes.py) ----------
  const sg = await new GLTFLoader().loadAsync('./models/scenes.glb');
  sg.scene.traverse((o) => { if (!o.isMesh) return; const m = o.material; m.envMap = env; m.envMapIntensity = ['brick', 'horse', 'mane'].includes(m.name) ? 0.35 : 1.1; o.receiveShadow = o.castShadow = true; });
  const take = (p, n, x, y, z, sc = 1) => { const o = sg.scene.getObjectByName(n).clone(); o.position.set(x, y, z); o.scale.setScalar(sc); p.add(o); o.traverse((m) => { if (m.isMesh) m.userData.nd = noInk; }); return o; };
  H.cup = take(g, 'cup', 2.05, 0, -0.55, 0.95);
  // city gate, outdoors
  const gate = new THREE.Group(), K2 = {};
  add(box(40, 0.2, 60), texM(P.planks(7), 3, 3, '#d9a768'), 0, -0.14, -12, gate).material = col('#c99a62');
  add(box(3.2, 0.03, 40), col('#a98560'), 0, -0.02, -8, gate);
  take(gate, 'gate', 0, 0, -5);
  const rr = P.rng(9);
  for (let i = 0; i < 16; i++) { const h = 5 + rr() * 9, x = (i - 8) * 4.2 + rr() * 2; add(new THREE.ConeGeometry(h * 0.75, h, 7), col(i % 2 ? '#8d5a63' : '#a8686a'), x, h / 2 - 0.6, -34 - rr() * 8, gate); }
  for (let i = 0; i < 60; i++) { const x = (rr() < 0.5 ? -1 : 1) * (1.8 + rr() * 6), z = -4 + rr() * 9; const m = add(new THREE.DodecahedronGeometry(0.05 + rr() * 0.13), col(i % 3 ? '#9b8268' : '#7d6a55'), x, 0.02, z, gate); m.rotation.set(rr() * 3, rr() * 3, 0); }
  K2.horse = take(gate, 'horse', 0, 0, -3);
  const puffs = [];
  for (let i = 0; i < 26; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: glow, color: '#f0cfa0', transparent: true, opacity: 0.3, depthWrite: false })); m.userData.ndSkip = true; m.renderOrder = 5; gate.add(m); puffs.push({ m, a: rr(), x: (rr() - 0.5) * 0.9, s: 0.4 + rr() * 0.6 }); }
  const gH = { horse: K2.horse, ride: (z, t, moving) => { K2.horse.position.set(0, moving ? Math.abs(Math.sin(t * 11)) * 0.09 : 0, z); K2.horse.rotation.x = moving ? Math.sin(t * 11) * 0.045 : 0; puffs.forEach((p) => { const k = (p.a + t * 1.3) % 1; p.m.visible = moving; p.m.position.set(p.x * (1 + k), 0.12 + k * 0.5, z - 0.7 - k * 2.2); p.m.scale.setScalar(p.s * (0.4 + k)); p.m.material.opacity = 0.34 * (1 - k); }); } };
  // inside the jar
  const inside = new THREE.Group();
  add(new THREE.PlaneGeometry(30, 30), new THREE.MeshBasicMaterial({ color: '#160c0a' }), 0, 1.5, -5, inside);
  fx(new THREE.Mesh(new THREE.PlaneGeometry(9, 9), add_({ map: glow, color: '#8a3a1c', opacity: 0.55 })), 0, 1.5, -4.9); inside.add(g.children[g.children.length - 1]);
  take(inside, 'inside', 0, 0, 0);
  const pend = take(inside, 'pendulum', 0, 2.55, 0);
  const iballs = [];
  for (let i = 0; i < 8; i++) { const a = i * PI / 4, b = K.ball.clone(); b.scale.setScalar(1.35); b.position.set(Math.sin(a) * 1.33, 1.72, Math.cos(a) * 1.33); inside.add(b); b.traverse((m) => { if (m.isMesh) m.userData.nd = noInk; }); iballs.push(b); }
  for (const [x, y, z, c, I] of [[1.5, 2.6, 2.4, '#ffd29a', 14], [-2.2, 1.0, 1.6, '#ff8a4a', 8], [0, 2.2, -0.7, '#7fa8ff', 3]]) { const l = new THREE.PointLight(c, I, 9, 1.4); l.position.set(x, y, z); inside.add(l); }
  const iH = { swing: (ang, drop) => { pend.rotation.z = ang; const k = Math.max(0, Math.min(1, drop)), b = iballs[2]; b.position.set(1.33 + 0.35 * k, 1.72 - 1.5 * k * k, 0); } };
  // flat story map (west -> capital), redrawn per frame
  const map = new THREE.Group(); const [mc, q] = cv(900, 1600); const mt = new THREE.CanvasTexture(mc); mt.colorSpace = THREE.SRGBColorSpace;
  const mm = new THREE.Mesh(new THREE.PlaneGeometry(4.2, 7.47), new THREE.MeshBasicMaterial({ map: mt, fog: false })); mm.position.set(0, 4, 0); mm.userData.nd = noInk; map.add(mm);
  const mr = P.rng(5), mts = []; for (let i = 0; i < 70; i++) mts.push([40 + mr() * 820, 180 + mr() * 1250, 18 + mr() * 30]);
  const drawMap = (k) => {
    q.fillStyle = '#e9cf98'; q.fillRect(0, 0, 900, 1600);
    q.strokeStyle = '#7a4a2a'; q.lineWidth = 22; q.strokeRect(24, 24, 852, 1552); q.lineWidth = 5; q.strokeRect(52, 52, 796, 1496);
    for (const [x, y, r] of mts) { if (Math.hypot(x - 690, y - 700) < 150 || Math.hypot(x - 190, y - 900) < 150) continue; if ((y > 980 && y < 1310) || (x > 540 && x < 850 && y > 550 && y < 850)) continue; q.beginPath(); q.moveTo(x - r, y); q.lineTo(x, y - r * 1.2); q.lineTo(x + r, y); q.closePath(); q.fillStyle = '#b98d5c'; q.fill(); q.lineWidth = 4; q.strokeStyle = '#4a2c1c'; q.stroke(); }
    q.beginPath(); q.moveTo(60, 420); q.bezierCurveTo(300, 320, 420, 640, 860, 520); q.strokeStyle = '#4f9ab5'; q.lineWidth = 18; q.stroke();
    for (let i = 0; i < 4; i++) { const u = (k * 1.6 + i / 4) % 1; q.beginPath(); q.arc(190, 900, 40 + u * 330, 0, 7); q.strokeStyle = `rgba(184,38,43,${(1 - u) * 0.85})`; q.lineWidth = 12; q.stroke(); }
    q.fillStyle = '#b8262b'; q.beginPath(); for (let i = 0; i < 16; i++) { const a = i * Math.PI / 8, r = i % 2 ? 26 : 62; q.lineTo(190 + Math.cos(a) * r, 900 + Math.sin(a) * r); } q.fill();
    const u = Math.max(0, Math.min(1, k * 1.5)); q.setLineDash([26, 20]); q.strokeStyle = '#3a2418'; q.lineWidth = 11; q.beginPath(); q.moveTo(190, 900); q.lineTo(190 + 500 * u, 900 - 200 * u); q.stroke(); q.setLineDash([]);
    q.fillStyle = '#a8262c'; q.fillRect(620, 660, 140, 80); q.strokeStyle = '#2a1810'; q.lineWidth = 6; q.strokeRect(620, 660, 140, 80); q.beginPath(); q.moveTo(590, 662); q.lineTo(690, 590); q.lineTo(790, 662); q.closePath(); q.fillStyle = '#e0ab3c'; q.fill(); q.stroke();
    q.direction = 'rtl'; q.textAlign = 'center'; q.fillStyle = '#2a1810'; q.font = '900 62px Cairo';
    q.fillText('العاصمة', 690, 815); q.fillText('الزلزال (الغرب)', 235, 1075);
    q.font = '900 74px Cairo'; q.fillStyle = '#8a1c20'; q.fillText('مئات الكيلومترات', 450, 1250);
    q.direction = 'ltr'; q.font = '900 34px Cairo'; q.fillStyle = 'rgba(60,35,20,.75)'; q.fillText('@muathtest', 730, 1520);
    mt.needsUpdate = true; };
  // small name plaques inside the world
  H.plaque = sign('\u200e@muathtest', 0.62, 0.16, g, 0.38, 0.12, 0.6, { bg: '#c9963f', fg: '#2a1408', frameCol: '#4a2410', frame: 0.05 });
  const gatePlaque = sign('\u200e@muathtest', 0.9, 0.26, gate, -1.55, 0.75, -3.6, { bg: '#d9b56a', fg: '#2a1408', frameCol: '#4a2410' });
  gH.plaque = gatePlaque;
  return { map: { g: map, H: { draw: drawMap }, anim: () => {} }, palace: { g, H, anim: () => {} }, gate: { g: gate, H: gH, anim: () => {} }, inside: { g: inside, H: iH, anim: () => {} } };
}
