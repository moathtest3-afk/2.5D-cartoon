// شركة يابانية. USE: ['nihon']. مشاهد: office (مكاتب وشباك)، room (الغرفة الفارغة)، law (كتاب ومطرقة)، void (بقعة ضوء)، exitst (باب الشركة والساكورا)، clockcu (ساعة قريبة)
import { GLTFLoader } from './lib/GLTFLoader.js';
export async function buildNihon(E) {
  const { THREE, add, box, toon, texM, P, textTex, sign } = E, PI = Math.PI;
  const C = {}, col = (c) => (C[c] ||= toon({ color: c }));
  const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
  const B = (p, w, h, d, c, x, y, z) => add(box(w, h, d), typeof c === 'string' ? col(c) : c, x, y, z, p);
  const [ec, e] = cv(512, 256); const gr = e.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, '#ffffff'); gr.addColorStop(.45, '#c8d4e0'); gr.addColorStop(.55, '#8a7a6a'); gr.addColorStop(1, '#4a3c34'); e.fillStyle = gr; e.fillRect(0, 0, 512, 256); e.fillStyle = '#fff'; for (const x of [60, 200, 330, 450]) e.fillRect(x, 30, 46, 60);
  const env = new THREE.CanvasTexture(ec); env.mapping = THREE.EquirectangularReflectionMapping; env.colorSpace = THREE.SRGBColorSpace;
  const noInk = new THREE.ShaderMaterial({ side: THREE.DoubleSide, vertexShader: `varying float vD; void main(){ vec4 mv = modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }`, fragmentShader: `varying float vD; void main(){ gl_FragColor=vec4(0.,0.,0.,vD); }` });
  const gl = await new GLTFLoader().loadAsync('./models/nihon.glb');
  gl.scene.traverse((o) => { if (!o.isMesh) return; const m = o.material; m.envMap = env; if (['oak', 'white'].includes(m.name)) m.roughness = 0.6; m.envMapIntensity = ['fabric', 'card', 'trouser'].includes(m.name) ? 0.35 : 0.75; o.receiveShadow = true; o.castShadow = m.name !== 'glow'; });
  const put = (p, n, x, y, z, ry = 0, s = 1) => { const o = gl.scene.getObjectByName(n).clone(); o.position.set(x, y, z); o.rotation.y = ry; o.scale.setScalar(s); p.add(o); o.traverse((m) => { if (m.isMesh) m.userData.nd = noInk; }); return o; };
  const grp = (p, x = 0, y = 0, z = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); p.add(g); return g; };
  const plane = (p, w, h, tex, x, y, z, o = {}) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, transparent: true, ...o })); m.position.set(x, y, z); m.userData.nd = noInk; p.add(m); return m; };
  const pl = (p, c, I, x, y, z, d = 9) => { const l = new THREE.PointLight(c, I, d, 1.4); l.position.set(x, y, z); p.add(l); return l; };
  const gt = (() => { const [c, q] = cv(128, 128), r = q.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.35, 'rgba(255,255,255,.35)'); r.addColorStop(1, 'rgba(255,255,255,0)'); q.fillStyle = r; q.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
  const fx = (p, w, h, c, op, x, y, z) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: gt, color: c, opacity: op, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })); m.position.set(x, y, z); m.userData.ndSkip = true; m.renderOrder = 6; p.add(m); return m; };
  const clock = (p, x, y, z, s) => { const g = grp(p, x, y, z); g.scale.setScalar(s); put(g, 'clock', 0, 0, 0); const h = put(g, 'hhand', 0, 0, 0), m = put(g, 'mhand', 0, 0, 0), sc = put(g, 'shand', 0, 0, 0); return { g, set: (H, M, S) => { h.rotation.z = -(H + M / 60) / 12 * 2 * PI; m.rotation.z = -M / 60 * 2 * PI; sc.rotation.z = -S / 60 * 2 * PI; } }; };
  const r = P.rng(12);
  // family picture
  const fam = (() => { const [c, q] = cv(420, 300); const s = q.createLinearGradient(0, 0, 0, 300); s.addColorStop(0, '#8fd0f0'); s.addColorStop(.62, '#d8f0f8'); s.addColorStop(.63, '#8cc26a'); s.addColorStop(1, '#6aa650'); q.fillStyle = s; q.fillRect(0, 0, 420, 300);
    for (const [x, y, k, body, hair] of [[110, 120, 1, '#c8553a', '#2a1c1a'], [220, 105, 1.1, '#3f7f6f', '#3a2a22'], [310, 175, .68, '#e0a92e', '#2a1c1a']]) { q.lineWidth = 9; q.strokeStyle = '#17131a'; q.fillStyle = body; q.beginPath(); q.ellipse(x, y + 95 * k, 34 * k, 62 * k, 0, 0, 7); q.fill(); q.stroke(); q.fillStyle = '#fff'; q.beginPath(); q.arc(x, y, 46 * k, 0, 7); q.fill(); q.stroke(); q.fillStyle = hair; q.beginPath(); q.arc(x, y, 46 * k, PI * 1.08, PI * 1.92); q.fill(); q.fillStyle = '#17131a'; for (const d of [-14, 14]) { q.beginPath(); q.ellipse(x + d * k, y + 2, 5 * k, 8 * k, 0, 0, 7); q.fill(); } q.lineWidth = 5; q.beginPath(); q.arc(x, y + 12 * k, 15 * k, .3, PI - .3); q.stroke(); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const photo = (p, x, y, z, ry, s = 1) => { const g = grp(p, x, y, z); g.rotation.y = ry; g.scale.setScalar(s); put(g, 'photo', 0, 0, 0); plane(g, .4, .285, fam, 0, .19, .024); return g; };
  // skyline seen through the window
  const sky = (() => { const [c, q] = cv(2048, 700); const s = q.createLinearGradient(0, 0, 0, 700); s.addColorStop(0, '#6fb4e8'); s.addColorStop(1, '#fbe6c4'); q.fillStyle = s; q.fillRect(0, 0, 2048, 700); const rr = P.rng(3);
    q.fillStyle = '#9fb4cf'; q.beginPath(); q.moveTo(900, 560); q.lineTo(1290, 210); q.lineTo(1400, 210); q.lineTo(1800, 560); q.fill(); q.fillStyle = '#fff'; q.beginPath(); q.moveTo(1190, 300); q.lineTo(1290, 210); q.lineTo(1400, 210); q.lineTo(1500, 300); q.lineTo(1430, 280); q.lineTo(1390, 320); q.lineTo(1330, 280); q.lineTo(1270, 325); q.fill();
    for (const [cc, base, h0] of [['#a9b8cc', 420, 180], ['#7f93b0', 480, 240]]) for (let x = -20; x < 2060;) { const w = 60 + rr() * 90, h = h0 * (.4 + rr()); q.fillStyle = cc; q.fillRect(x, 700 - h - (base - 420), w - 8, 700); q.fillStyle = 'rgba(255,240,190,.55)'; for (let yy = 700 - h - (base - 420) + 14; yy < 700; yy += 26) for (let xx = x + 10; xx < x + w - 24; xx += 20) if (rr() < .6) q.fillRect(xx, yy, 9, 13); x += w; }
    q.strokeStyle = '#d8452e'; q.lineWidth = 10; q.beginPath(); q.moveTo(560, 700); q.quadraticCurveTo(620, 420, 630, 170); q.quadraticCurveTo(640, 420, 700, 700); q.moveTo(590, 560); q.lineTo(672, 560); q.moveTo(604, 460); q.lineTo(656, 460); q.stroke();
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  // ===== office =====
  const office = new THREE.Group(), O = {};
  B(office, 18, .2, 16, '#8fa3b0', 0, -.1, -1.5); for (let i = -8; i <= 8; i++) B(office, .025, .012, 16, '#7a8d9a', i * 1.05, .004, -1.5); for (let i = -9; i <= 6; i++) B(office, 18, .012, .025, '#7a8d9a', 0, .004, i * 1.05);
  B(office, 18, 1.0, .25, '#e6dfd0', 0, .5, -7.2); B(office, 18, .8, .25, '#e6dfd0', 0, 4.1, -7.2); B(office, 18, .1, .5, '#c98f56', 0, 1.03, -7.05);
  plane(office, 18, 3.4, sky, 0, 2.4, -7.6, { transparent: false }); for (let i = -4; i <= 4; i++) B(office, .12, 2.8, .16, '#5a6672', i * 2.2, 2.35, -7.15); B(office, 18, .08, .14, '#5a6672', 0, 2.9, -7.15);
  for (const s of [-1, 1]) B(office, .25, 4.5, 16, '#d8d0be', s * 7.4, 2.25, -1.5);
  B(office, 18, .2, 16, '#f0ece2', 0, 4.55, -1.5);
  for (const z of [-5, -2, 1]) for (const x of [-3.4, 0, 3.4]) put(office, 'lamp', x, 4.38, z, 0, 1.15);
  O.desks = []; for (const [x, z] of [[-2.7, -1.2], [0, -1.2], [2.7, -1.2], [-2.7, -4.2], [0, -4.2], [2.7, -4.2]]) { const g = grp(office, x, 0, z); put(g, 'desk', 0, 0, 0); const pc = put(g, 'pc', -.42, 0, .05); put(g, 'chair', .12, 0, -.75); put(g, 'mug', .55, .975, .1, 1); for (let k = 0; k < 4; k++) B(g, .3, .018, .22, k % 2 ? '#fbf8ee' : '#e4ddcc', .62, .985 + k * .02, -.2).rotation.y = (r() - .5) * .3; O.desks.push({ g, pc, ch: g.children[2] }); }
  O.newPhotos = grp(O.desks[1].g); photo(O.newPhotos, .28, .975, .22, .1, 1.05); photo(O.newPhotos, .7, .975, .28, -.25, .8); O.newPhotos.visible = false;
  put(office, 'cabinet', -5.6, 0, -6.2); put(office, 'cabinet', -4.4, 0, -6.2); put(office, 'cabinet', 5.2, 0, -6.2); put(office, 'plant', 4.1, 0, -6.1, 1, 1.15); put(office, 'plant', -4.4, 0, .4, 2, 1.1); put(office, 'cooler', 4.6, 0, -.9, -.5, 1.05);
  sign('\u200e@muathtest', 1.5, .4, office, 0, 3.72, -7.0, { bg: '#1f3a5f', fg: '#f6f1e4', frameCol: '#c9a24a' });
  for (const [x, z] of [[-3, .5], [3, .5], [0, -3], [-4, -5], [4, -5]]) pl(office, '#fff2dc', 6, x, 3.7, z);
  // email screen close up (part of office, used by camera behind desk 1)
  const mail = (() => { const [c, q] = cv(860, 540), t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const draw = (n) => { q.direction = 'rtl'; q.textAlign = 'right'; q.fillStyle = '#f4f7fb'; q.fillRect(0, 0, 860, 540); q.fillStyle = '#2c5fa8'; q.fillRect(0, 0, 860, 84); q.fillStyle = '#fff'; q.font = '900 46px Cairo'; q.fillText('الوارد', 830, 58);
      if (n <= 0) { q.textAlign = 'center'; q.fillStyle = '#9aa6b5'; q.font = '900 66px Cairo'; q.fillText('ماكو رسائل', 430, 330); } for (let i = 0; i < n; i++) { q.fillStyle = i % 2 ? '#fff' : '#e8eef6'; q.fillRect(16, 100 + i * 86, 828, 78); q.fillStyle = '#e0a92e'; q.beginPath(); q.arc(800, 139 + i * 86, 24, 0, 7); q.fill(); q.fillStyle = '#33405a'; q.fillRect(420, 120 + i * 86, 330, 14); q.fillStyle = '#a9b4c4'; q.fillRect(260, 146 + i * 86, 490, 11); } t.needsUpdate = true; }; draw(5); return { t, draw }; })();
  O.mail = mail; plane(O.desks[1].g, .79, .46, mail.t, -.42, 1.36, .022, { transparent: false }).rotation.y = PI;
  // ===== the empty room =====
  const room = new THREE.Group(), R = {};
  B(room, 5.4, .2, 7, '#9a8a76', 0, -.1, 0); for (let i = -4; i <= 4; i++) B(room, .02, .012, 7, '#85765f', i * .62, .004, 0);
  const W = '#b9b7a0', WD = '#8d8c78'; B(room, 3.25, 3.4, .2, W, -1.0, 1.7, -2.9); B(room, .66, 3.4, .2, W, 2.3, 1.7, -2.9); B(room, 1.4, .72, .2, W, 1.32, 3.05, -2.9); for (const s of [-1, 1]) { B(room, .2, 3.4, 7, W, s * 2.65, 1.7, 0); B(room, .22, .16, 7, WD, s * 2.55, .08, 0); }
  B(room, 3.2, .16, .06, WD, -1.0, .08, -2.78); B(room, 5.4, .16, 7, '#d6d3c4', 0, 3.45, 0);
  const pipe = (x, y, z, h, rz) => { const m = add(new THREE.CylinderGeometry(.06, .06, h, 14), col('#7a7f86'), x, y, z, room); m.rotation.set(rz ? 0 : PI / 2, 0, rz ? PI / 2 : 0); }; pipe(-2.4, 3.15, -1, 4, 0); pipe(0, 3.2, -2.72, 5.2, 1);
  R.frame = put(room, 'frame', .72, 0, -2.9); R.door = put(room, 'door', .72, 0, -2.84);
  const beyond = grp(room, 1.32, 0, -4.6); B(beyond, 3, .2, 3.4, '#8fa3b0', 0, -.12, 0); B(beyond, 5, 4.4, .1, '#efe6d2', 0, 2, -1.5); B(beyond, 5, .9, .12, '#c98f56', 0, .4, -1.46); B(beyond, 1.06, .8, .06, '#5a4030', .1, 2.1, -1.42); plane(beyond, .96, .7, sky, .1, 2.1, -1.38, { transparent: false }); put(beyond, 'cooler', .75, 0, -1.1, -.2); pl(beyond, '#fff2dc', 9, 0, 2.4, .4, 6);
  R.sign = sign('قسم اللاشي', 1.05, .27, room, 1.32, 2.92, -2.77, { bg: '#1d2a3a', fg: '#f4d98a', frameCol: '#8a8f96', frame: .05 });
  R.clock = clock(room, -.55, 2.45, -2.76, .72);
  const cal = (() => { const [c, q] = cv(300, 360), t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; let last = ''; const draw = (s) => { if (s === last) return; last = s; q.fillStyle = '#fbf8ee'; q.fillRect(0, 0, 300, 360); q.fillStyle = '#b3262e'; q.fillRect(0, 0, 300, 90); q.fillStyle = '#d8d2c0'; for (let i = 0; i < 4; i++) q.beginPath(), q.arc(48 + i * 68, 30, 9, 0, 7), q.fill(); q.direction = 'rtl'; q.textAlign = 'center'; q.fillStyle = '#1d1a18'; let z = 96; q.font = `900 ${z}px Cairo`; while (q.measureText(s).width > 260) q.font = `900 ${--z}px Cairo`; q.fillText(s, 150, 255); t.needsUpdate = true; }; draw('السبت'); return { t, draw }; })();
  R.cal = cal; B(room, .56, .67, .03, '#6a4a32', -1.75, 2.0, -2.78); plane(room, .5, .6, cal.t, -1.75, 2.0, -2.755);
  const seat = (x, z, ry) => { const g = grp(room, x, 0, z); g.rotation.y = ry; const d = put(g, 'desk', 0, 0, 0), ch = put(g, 'chair', 0, 0, -.75); const lg = put(g, 'legs', 0, 0, 0); lg.visible = false; return { g, d, ch, lg }; };
  R.old = seat(-1.35, -.7, .12); R.me = seat(.95, -.5, -.12); R.mug = put(R.old.g, 'mug', .55, .975, .05, 1); R.lamp = put(room, 'lamp', -.2, 3.32, -.6);
  put(room, 'cbox', -2.1, 0, -2.3, .4, 1.1); B(room, .5, .4, .45, '#b98a5a', 2.25, .2, 1.4).rotation.y = .3; R.dead = put(room, 'plant', 2.2, 0, -2.2, 1, .8);
  sign('\u200e@muathtest', .62, .17, R.me.g, 0, .62, .37, { bg: '#e8dcc0', fg: '#3a2c20', frameCol: '#8a8f96', frame: .03, depth: .02 });
  R.key = pl(room, '#e8f4e0', 11, -.2, 2.9, -.2, 9); R.fill = pl(room, '#ffe6c0', 5, .4, 2.2, 3.0, 9);
  // ===== wall clock close up =====
  const ccu = new THREE.Group(), CC = {}; B(ccu, 12, 14, .2, W, 0, 0, -.2); CC.clock = clock(ccu, 0, 0, 0, 1.6); pl(ccu, '#fff2dc', 9, 1.4, 2.2, 3); pl(ccu, '#ffb060', 3, -2, -1.5, 2);
  // ===== law book =====
  const law = new THREE.Group(), LW = {}; B(law, 14, .2, 12, '#8a5a3c', 0, -.1, 0); add(new THREE.PlaneGeometry(40, 24), new THREE.MeshBasicMaterial({ color: '#2a1a1c' }), 0, 4, -6, law); fx(law, 11, 11, '#b8602e', .5, 0, 1.4, -5.8);
  LW.book = grp(law, 0, 0, 0); LW.book.position.set(0, .78, -.35); LW.book.rotation.set(1.32, 0, 0); put(LW.book, 'lawbook', 0, 0, 0, 0, 1.3); const lt = plane(LW.book, 1.25, .62, textTex('قانون العمل', { w: 1024, h: 512, bg: null, fg: '#f4cf6a' }), 0, .452, 0); lt.rotation.x = -PI / 2;
  B(law, .62, .1, .5, '#8a5232', -.1, .05, 1.1); LW.gavel = grp(law, .95, .33, 1.1); put(LW.gavel, 'gavel', -1.05, 0, 0, 0, 1.1);
  pl(law, '#ffe0b0', 16, 1.6, 3, 2.4); pl(law, '#7fa8ff', 5, -2.6, 1.6, -1.6);
  // ===== void: a pool of light =====
  const vd = new THREE.Group(), VD = {}; B(vd, 30, .2, 30, '#2b3040', 0, -.1, 0); add(new THREE.PlaneGeometry(60, 40), new THREE.MeshBasicMaterial({ color: '#12141e' }), 0, 8, -9, vd); fx(vd, 9, 9, '#4a6a9a', .4, 0, 2.2, -8.8);
  const pool = fx(vd, 6.4, 6.4, '#ffe2a8', .5, 0, .02, -.2); pool.rotation.x = -PI / 2; const beam = new THREE.Mesh(new THREE.CylinderGeometry(.3, 2.5, 7, 40, 1, true), new THREE.MeshBasicMaterial({ color: '#ffe6b8', transparent: true, opacity: .06, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending })); beam.position.set(0, 3.5, -.2); beam.userData.ndSkip = true; vd.add(beam);
  VD.chair = put(vd, 'chair', 0, 0, -.55); VD.desk = grp(vd, 0, 0, .2); put(VD.desk, 'desk', 0, 0, 0); put(VD.desk, 'pc', -.45, 0, .05); put(VD.desk, 'mug', .55, .975, 0); pl(vd, '#ffe6c0', 14, 0, 4, 1.6, 10); pl(vd, '#8fb0ff', 4, -3, 2, -2);
  // ===== company door and cherry tree =====
  const ex = new THREE.Group(), XH = {}; B(ex, 40, .2, 14, '#b7b0a6', 0, -.1, 3); B(ex, 40, .22, 8, '#4a4d56', 0, -.12, 12); for (let i = -12; i <= 12; i++) B(ex, .03, .012, 9, '#9a938a', i * 1.4, .005, 1.4);
  const wt = (() => { const [c, q] = cv(512, 1024), rr = P.rng(5); q.fillStyle = '#4b5f7d'; q.fillRect(0, 0, 512, 1024); for (let y = 12; y < 1024; y += 64) for (let x = 10; x < 512; x += 63) { q.fillStyle = rr() < .35 ? '#ffd98a' : rr() < .5 ? '#7fa3c8' : '#93b8da'; q.fillRect(x, y, 50, 48); } return c; })();
  for (const s of [-1, 1]) B(ex, 6, 14, 3, texM(wt, 1, 2), s * 4.4, 7, -3); B(ex, 3, 10, 3, texM(wt, .5, 1.3), 0, 8.6, -3); B(ex, 3.4, .3, 2.2, '#2f3a4c', 0, 3.35, -.9); for (const s of [-1, 1]) B(ex, .16, 3.3, .16, '#c9a24a', s * 1.5, 1.65, .05);
  B(ex, 2.8, 3.3, .1, '#ffe9b8', 0, 1.6, -2.2); XH.dl = B(ex, 1.35, 3.1, .08, '#9cc4dc', -.7, 1.55, -1.5); XH.dr = B(ex, 1.35, 3.1, .08, '#9cc4dc', .7, 1.55, -1.5); sign('\u200e@muathtest', 2.3, .5, ex, 0, 3.75, .1, { bg: '#1f3a5f', fg: '#f6f1e4', frameCol: '#c9a24a' });
  const trunk = (x, z) => { const t = add(new THREE.CylinderGeometry(.13, .24, 2.6, 10), col('#5a3b34'), x, 1.3, z, ex); t.rotation.z = .06; for (const s of [-1, 1]) { const b = add(new THREE.CylinderGeometry(.06, .11, 1.5, 8), col('#5a3b34'), x + s * .45, 2.8, z, ex); b.rotation.z = -s * .7; } for (let i = 0; i < 15; i++) { const a = i * 2.4, q = .35 + .85 * Math.sqrt(i / 15); add(new THREE.IcosahedronGeometry(.48 + r() * .28, 2), col(i % 3 ? '#f6b6cb' : '#fbd3df'), x + Math.cos(a) * q * 1.15, 3.35 + r() * .9, z + Math.sin(a) * q * .8, ex); } }; trunk(-2.7, 1.3); trunk(3.0, .7);
  XH.pet = []; for (let i = 0; i < 46; i++) { const m = new THREE.Mesh(new THREE.CircleGeometry(.045, 6), new THREE.MeshBasicMaterial({ color: '#ffc4d6', side: THREE.DoubleSide })); m.userData.ndSkip = true; ex.add(m); XH.pet.push({ m, x: (r() - .5) * 7, z: (r() - .2) * 5, a: r() }); }
  XH.petals = (t) => XH.pet.forEach((p, i) => { const k = (p.a + t * .16) % 1; p.m.position.set(p.x + Math.sin(t * 1.5 + i) * .3 + k, 4.2 * (1 - k), p.z); p.m.rotation.set(t * 2 + i, t * 1.4 + i, 0); });
  XH.box = put(ex, 'cbox', 0, 0, 0, 0, 1.05); pl(ex, '#ffe0a0', 10, 0, 2.6, -.9, 7);
  O.box = put(office, 'cbox', 0, 0, 0, 0, 1); O.box.visible = false;
  const S = { nroom: { g: room, H: R }, noffice: { g: office, H: O }, nclock: { g: ccu, H: CC }, nlaw: { g: law, H: LW }, nvoid: { g: vd, H: VD }, nexit: { g: ex, H: XH } }; for (const k in S) S[k].anim = () => {}; return S;
}
