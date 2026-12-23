// قصر الهان وجرة الزلازل (8 تنانين و8 ضفادع). USE: ['palace']. مقابض H: balls[8] تنقلب، drop(i,t) يطيّح كرة i.
import { GLTFLoader } from './lib/GLTFLoader.js';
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
  // drama: key and rim spots, a shaft of light, lantern halos, floating dust
  const spot = (c, I, x, y, z, ang, shadow) => { const l = new THREE.SpotLight(c, I, 16, ang, 0.65, 1.2); l.position.set(x, y, z); l.target.position.set(0, 0.8, -1.2); l.castShadow = shadow; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -0.0005; g.add(l, l.target); return l; };
  spot('#ffe2b0', 38, 1.6, 4.6, 1.2, 0.5, true); spot('#7fa8ff', 30, -2.6, 2.6, -3.6, 0.55, false);
  const glow = (() => { const [c, q] = cv(128, 128), r = q.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.3, 'rgba(255,255,255,.4)'); r.addColorStop(1, 'rgba(255,255,255,0)'); q.fillStyle = r; q.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
  const fx = (m, x, y, z) => { m.position.set(x, y, z); m.userData.ndSkip = true; m.renderOrder = 6; g.add(m); return m; };
  const add_ = (o) => new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, side: THREE.DoubleSide, ...o });
  for (const z of [-0.8, -5.4]) for (const s of [-1, 1]) fx(new THREE.Mesh(new THREE.PlaneGeometry(1.7, 1.7), add_({ map: glow, color: '#ff7a3a', opacity: 0.55 })), s * 2.9, 3.9, z + 0.33);
  const [bc, bq] = cv(8, 256), bg = bq.createLinearGradient(0, 0, 0, 256); bg.addColorStop(0, 'rgba(255,255,255,.9)'); bg.addColorStop(1, 'rgba(255,255,255,0)'); bq.fillStyle = bg; bq.fillRect(0, 0, 8, 256);
  fx(new THREE.Mesh(new THREE.CylinderGeometry(0.35, 1.5, 5, 40, 1, true), add_({ map: new THREE.CanvasTexture(bc), color: '#ffcf8a', opacity: 0.07 })), 0, 2.9, -1.2);
  const r = P.rng(41); H.dust = [];
  for (let i = 0; i < 70; i++) H.dust.push(fx(new THREE.Mesh(new THREE.PlaneGeometry(0.03, 0.03), add_({ map: glow, color: '#ffe1a8', opacity: 0.8 })), (r() - 0.5) * 3, 0.4 + r() * 3, -1.2 + (r() - 0.5) * 2.6));
  for (const [x, y, z, c, I] of [[-3, 3.6, 0.5, '#ffb066', 5], [3, 3.6, -3.5, '#ff8a4a', 5], [0, 3.4, -8.8, '#ffc27a', 10]]) { const l = new THREE.PointLight(c, I, 9, 1.4); l.position.set(x, y, z); g.add(l); }
  return { palace: { g, H, anim: () => {} } };
}
