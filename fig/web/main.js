import * as THREE from './lib/three.module.js';
const q = new URLSearchParams(location.search);
const W = +(q.get('w') || 1080), H = Math.round(W * 16 / 9), SUB = +(q.get('sub') || window.SUB || 1), FPS = 30;
const out = document.getElementById('c'); out.width = W; out.height = H; const octx = out.getContext('2d');
const SS = +(q.get('ss') || 2); const glc = document.createElement('canvas'); glc.width = W * SS; glc.height = H * SS; octx.imageSmoothingEnabled = true; octx.imageSmoothingQuality = 'high';
const renderer = new THREE.WebGLRenderer({ canvas: glc, antialias: SS < 2, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W * SS, H * SS, false);
renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = .92;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.VSMShadowMap;
await document.fonts.load('800 40px Cairo', 'ع'); await document.fonts.load('40px Lantx', 'ع');

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, t) => a + (b - a) * t;
const eio = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2, eoc = t => 1 - Math.pow(1 - t, 3);
const eob = t => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); };
const seg = (t, a, b) => clamp((t - a) / (b - a));
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
const tex = c => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };

// ---------- environment (studio softboxes) ----------
function makeEnv() {
  const s = new THREE.Scene();
  const [c, g] = cv(16, 256); const gr = g.createLinearGradient(0, 0, 0, 256);
  gr.addColorStop(0, '#f2f0ec'); gr.addColorStop(.42, '#a9a49b'); gr.addColorStop(.56, '#6f6a63'); gr.addColorStop(1, '#2e2c2a'); g.fillStyle = gr; g.fillRect(0, 0, 16, 256);
  s.add(new THREE.Mesh(new THREE.SphereGeometry(50, 32, 16), new THREE.MeshBasicMaterial({ map: tex(c), side: THREE.BackSide })));
  const panel = (w, h, pos, k, col = 0xffffff) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(...pos); m.lookAt(0, 1.5, 0); s.add(m); };
  panel(7, 5, [-7, 7, 7], 9); panel(2.5, 8, [9, 3, 4], 5, 0xfff1dc); panel(10, 3, [0, 11, -1], 6); panel(4, 6, [-8, 2, -6], 4, 0xffdfa8); panel(3, 5, [7, 4, -7], 4, 0xffe6bd);
  const pm = new THREE.PMREMGenerator(renderer); return pm.fromScene(s, 0.03).texture;
}
const scene = new THREE.Scene(); scene.background = new THREE.Color('#bdb6aa'); scene.environment = makeEnv();
const cam = new THREE.PerspectiveCamera(30, W / H, 0.5, 80);
const phys = (color, o = {}) => new THREE.MeshPhysicalMaterial(Object.assign({ color, roughness: .3, metalness: 0, clearcoat: 1, clearcoatRoughness: .1 }, o));
const M = {
  white: phys('#f6f5f1', { roughness: .16, clearcoatRoughness: .06 }), black: phys('#0b0b0e', { roughness: .22 }),
  silver: new THREE.MeshStandardMaterial({ color: '#a9a9b3', metalness: 1, roughness: .26, envMapIntensity: .9 }), steel: new THREE.MeshStandardMaterial({ color: '#4a4a54', metalness: 1, roughness: .36, envMapIntensity: .9 }),
  gold: new THREE.MeshStandardMaterial({ color: '#f0bd62', metalness: 1, roughness: .22 }),
  glow: new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 1.7, .8) }),
};
const sh = (m, c = true, r = true) => { m.castShadow = c; m.receiveShadow = r; return m; };
function rrect(w, h, r) { const s = new THREE.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.absarc(x + w - r, y + r, r, -Math.PI / 2, 0); s.lineTo(x + w, y + h - r); s.absarc(x + w - r, y + h - r, r, 0, Math.PI / 2); s.lineTo(x + r, y + h); s.absarc(x + r, y + h - r, r, Math.PI / 2, Math.PI); s.lineTo(x, y + r); s.absarc(x + r, y + r, r, Math.PI, Math.PI * 1.5); return s; }
function slab(w, h, r, depth, bev, capMat, sideMat) { const g = new THREE.ExtrudeGeometry(rrect(w, h, r), { depth, bevelEnabled: bev > 0, bevelThickness: bev, bevelSize: bev, bevelSegments: 3, curveSegments: 16 }); return new THREE.Mesh(g, [capMat, sideMat || capMat]); }
const fit = (t, w, h) => { t.repeat.set(1 / w, 1 / h); t.offset.set(.5, .5); return t; };
function glowTex() { const [c, g] = cv(256, 256); const gr = g.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.25, 'rgba(255,255,255,.55)'); gr.addColorStop(.6, 'rgba(255,255,255,.12)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); return tex(c); }
const GT = glowTex();
const glowSprite = (col, sx, sy, pos, op = 1) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: GT, color: col, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: op })); s.scale.set(sx, sy, 1); s.position.set(...pos); scene.add(s); return s; };

// ---------- backdrop: wall + card ----------
{ const [c, g] = cv(512, 512); const gr = g.createRadialGradient(256, 230, 30, 256, 256, 360); gr.addColorStop(0, '#e2dbcf'); gr.addColorStop(.55, '#c6beb0'); gr.addColorStop(1, '#8e867a'); g.fillStyle = gr; g.fillRect(0, 0, 512, 512);
  const wall = sh(new THREE.Mesh(new THREE.PlaneGeometry(16, 16), new THREE.MeshStandardMaterial({ map: tex(c), roughness: 1, envMapIntensity: .35 })), false); wall.position.set(0, 1.2, -1.85); scene.add(wall); }
const card = sh(slab(3.06, 5.5, .34, .07, .025, phys('#f3eee6', { roughness: .42, clearcoat: .5, clearcoatRoughness: .3, envMapIntensity: .7 })), true); card.position.set(0, 1.22, -1.5); scene.add(card);
const cardRim = slab(3.2, 5.64, .41, .02, 0, new THREE.MeshBasicMaterial({ color: new THREE.Color(3.0, 2.5, 1.7) })); cardRim.position.set(0, 1.22, -1.56); scene.add(cardRim);
const backGlow = glowSprite('#ffe2ae', 4.6, 4.6, [0, 1.7, -1.38], .0);

// ---------- pedestal ----------
const ped = new THREE.Group(); scene.add(ped);
{ const lp = (pts, mat) => { const m = sh(new THREE.Mesh(new THREE.LatheGeometry(pts.map(p => new THREE.Vector2(p[0], p[1])), 96), mat)); ped.add(m); return m; };
  lp([[0, 0], [.86, 0], [.9, -.012], [.925, -.04], [.925, -.14], [.9, -.168], [0, -.17]], M.silver);
  lp([[0, -.235], [.99, -.235], [1.03, -.26], [1.045, -.3], [1.05, -.5], [0, -.5]], M.steel);
  const band = new THREE.Mesh(new THREE.CylinderGeometry(.875, .875, .075, 96, 1, true), M.glow); band.position.y = -.2; ped.add(band);
  const r1 = sh(new THREE.Mesh(new THREE.TorusGeometry(.8, .012, 10, 96), M.gold)); r1.rotation.x = Math.PI / 2; r1.position.y = .004; ped.add(r1);
  const r2 = sh(new THREE.Mesh(new THREE.TorusGeometry(1.0, .022, 10, 96), M.gold)); r2.rotation.x = Math.PI / 2; r2.position.y = -.238; ped.add(r2); }
const pedGlow = glowSprite('#ffb84f', 3.9, 1.0, [0, -.2, .2], 0), pedGlow2 = glowSprite('#ffd08a', 3.4, 3.0, [0, -.35, -1.0], 0);

// ---------- name plates ----------
const plates = new THREE.Group(); plates.position.set(0, 0, 1.05); scene.add(plates);
function plateTex(w, h, text, font, fill, bg, border) { const [c, g] = cv(w, h), [e, ge] = cv(w, h);
  g.fillStyle = bg; g.fillRect(0, 0, w, h); ge.fillStyle = '#000'; ge.fillRect(0, 0, w, h);
  let size = Math.round(h * .5); const setF = k => { k.font = font.replace('SZ', size + 'px'); k.textAlign = 'center'; k.textBaseline = 'middle'; k.direction = 'rtl'; };
  setF(g); while (g.measureText(text).width > w * .84) { size -= 2; setF(g); } setF(ge);
  if (border) { g.strokeStyle = border; g.lineWidth = h * .028; const r = h * .5 - h * .07; g.beginPath(); g.roundRect(h * .07, h * .07, w - h * .14, h - h * .14, r); g.stroke(); }
  let fs = fill; if (fill === 'gold') { fs = g.createLinearGradient(0, h * .25, 0, h * .78); fs.addColorStop(0, '#fff3c4'); fs.addColorStop(.5, '#efc15a'); fs.addColorStop(1, '#c08a2c'); }
  g.fillStyle = fs; g.fillText(text, w / 2, h * .53); ge.fillStyle = fill === 'gold' ? '#ffcf7a' : '#888'; ge.fillText(text, w / 2, h * .53); return [tex(c), tex(e)]; }
const mkPlate = (w, h, text, font, fill, bg, border, y) => { const [t, e] = plateTex(Math.round(w * 500), Math.round(h * 500), text, font, fill, bg, border);
  const m = sh(slab(w, h, h / 2 - .001, .09, .022, phys('#ffffff', { map: fit(t, w, h), emissive: '#ffffff', emissiveMap: fit(e, w, h), emissiveIntensity: .35, roughness: .2 }), M.black), true, false); m.position.set(0, y, 0); m.rotation.x = -.1; plates.add(m); return m; };
const plate1 = mkPlate(2.28, .5, 'النائب عامر عبد الجبار', 'SZ Lantx', '#ffffff', '#0b0b0e', '#e0ac48', -.6);
const plate2 = mkPlate(1.5, .33, 'صاحب المقترح', '800 SZ Cairo', '#f4f1ea', '#1b1b20', null, -1.03);

// ---------- figure (matches the reference sheet: glossy toy with black outline) ----------
const fig = new THREE.Group(); scene.add(fig);
const OUT = new THREE.MeshBasicMaterial({ color: '#07070a', side: THREE.BackSide });
const shoeMat = phys('#24150f', { roughness: .18 });
for (const sx of [-1, 1]) { const l = sh(new THREE.Mesh(new THREE.CylinderGeometry(.055, .055, .96, 18), M.black)); l.position.set(sx * .135, .56, 0); fig.add(l);
  const s = sh(new THREE.Mesh(new THREE.SphereGeometry(1, 32, 20), shoeMat)); s.scale.set(.125, .08, .2); s.position.set(sx * .145, .078, .075); fig.add(s); }
const torso = new THREE.Group(); fig.add(torso);
const SZ = .8, Y0 = 1.185, Y1 = 2.05, V2 = (x, y) => new THREE.Vector2(x, y), spl = pts => new THREE.SplineCurve(pts.map(p => V2(p[0], p[1])));
const JP = spl([[.405, 1.185], [.445, 1.2], [.458, 1.27], [.462, 1.45], [.455, 1.68], [.432, 1.84], [.375, 1.95], [.26, 2.02], [.12, 2.045], [.001, 2.05]]).getPoints(80);
const HP = spl([[.001, .93], [.2, .938], [.32, .99], [.375, 1.08], [.39, 1.2], [.37, 1.3]]).getPoints(40);
const profR = y => { if (y <= 1.19) return .405; let r = 0; for (let i = 0; i < JP.length - 1; i++) { const a = JP[i], b = JP[i + 1]; if ((y >= a.y && y <= b.y) || (y <= a.y && y >= b.y)) { const k = Math.abs(b.y - a.y) < 1e-6 ? 0 : (y - a.y) / (b.y - a.y); r = Math.max(r, lerp(a.x, b.x, k)); } } return r; };
const surfZ = (x, y) => { const R = profR(y); return SZ * Math.sqrt(Math.max(0, R * R - x * x)); };
const densify = (pts, step = .02) => { const o = []; for (let i = 0; i < pts.length; i++) { const a = pts[i], b = pts[(i + 1) % pts.length], n = Math.max(1, Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / step)); for (let k = 0; k < n; k++) o.push([lerp(a[0], b[0], k / n), lerp(a[1], b[1], k / n)]); } return o; };
{ // hips + jacket + outline hulls
  const hips = sh(new THREE.Mesh(new THREE.LatheGeometry(HP, 64), phys('#16224f', { roughness: .38, clearcoat: .7 }))); hips.scale.z = SZ; torso.add(hips);
  const TW = 2048, TH = 1024, [c, g] = cv(TW, TH);
  const P = (x, y) => { const R = Math.max(.02, profR(y)); return [(0.5 + Math.asin(clamp(x / R, -1, 1)) / (2 * Math.PI)) * TW, (1 - (y - Y0) / (Y1 - Y0)) * TH]; };
  const path = pts => { g.beginPath(); densify(pts).forEach((p, i) => { const [a, b] = P(p[0], p[1]); i ? g.lineTo(a, b) : g.moveTo(a, b); }); g.closePath(); };
  const poly = (pts, fill, stroke, lw = 5) => { path(pts); if (fill) { g.fillStyle = fill; g.fill(); } if (stroke) { g.strokeStyle = stroke; g.lineWidth = lw; g.stroke(); } };
  const gr = g.createLinearGradient(0, 0, 0, TH); gr.addColorStop(0, '#1b3489'); gr.addColorStop(1, '#122462'); g.fillStyle = gr; g.fillRect(0, 0, TW, TH);
  g.fillStyle = '#f4f3ef'; g.fillRect(TW * .36, 0, TW * .28, P(0, 2.0)[1] + 2); poly([[-.125, 2.0], [.125, 2.0], [0, 1.6]], '#f4f3ef');
  g.lineCap = 'round'; g.strokeStyle = '#0f1c52'; g.lineWidth = 9; g.beginPath(); g.moveTo(...P(0, 1.6)); g.lineTo(...P(.03, 1.19)); g.stroke(); g.strokeStyle = 'rgba(120,150,235,.55)'; g.lineWidth = 4; g.beginPath(); g.moveTo(...P(-.012, 1.59)); g.lineTo(...P(.016, 1.19)); g.stroke();
  for (const sgn of [-1, 1]) { const x0 = sgn * .25; poly([[x0 - .1, 1.425], [x0 + .1, 1.425], [x0 + .1, 1.375], [x0 - .1, 1.375]], '#27439f', '#0d1848', 6); poly([[x0 - .095, 1.375], [x0 + .095, 1.375], [x0 + .085, 1.24], [x0 - .085, 1.24]], null, 'rgba(16,29,85,.8)', 5); }
  poly([[.155, 1.725], [.285, 1.725], [.285, 1.675], [.155, 1.675]], '#f1f1ee', '#101d55', 5); g.fillStyle = '#9aa3bb'; { const [a, b] = P(.17, 1.705), [a2] = P(.27, 1.705); g.fillRect(a, b, a2 - a, 7); }
  const lg = new THREE.LatheGeometry(JP, 96, Math.PI, Math.PI * 2), uv = lg.attributes.uv, ps = lg.attributes.position; for (let i = 0; i < uv.count; i++) uv.setY(i, (ps.getY(i) - Y0) / (Y1 - Y0));
  const jacket = sh(new THREE.Mesh(lg, phys('#ffffff', { map: tex(c), roughness: .34, clearcoat: .75, clearcoatRoughness: .18, side: THREE.DoubleSide }))); jacket.scale.z = SZ; torso.add(jacket);
  const h1 = new THREE.Mesh(new THREE.LatheGeometry([V2(.001, 1.15), V2(.44, 1.152), ...JP.map(q => V2(q.x + .034, q.y + .014))], 64), OUT); h1.scale.z = SZ * 1.03; torso.add(h1);
  const h2 = new THREE.Mesh(new THREE.LatheGeometry(HP.map(q => V2(q.x + .03, q.y - .024)), 48), OUT); h2.scale.z = SZ * 1.03; torso.add(h2); }
function decal(pts, depth, mat, off) { const g = new THREE.ExtrudeGeometry(new THREE.Shape(densify(pts, .018).map(p => V2(p[0], p[1]))), { depth, bevelEnabled: true, bevelThickness: depth * .45, bevelSize: depth * .45, bevelSegments: 2, curveSegments: 1 });
  const p = g.attributes.position, n = g.attributes.normal, v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), R = profR(y), dR = (profR(y + .004) - profR(y - .004)) / .008, zz = Math.sqrt(Math.max(1e-4, R * R - x * x)); p.setZ(i, p.getZ(i) + SZ * zz + off);
    if (n.getZ(i) > .9) { v.set(SZ * x / zz, -SZ * R * dR / zz, 1).normalize(); n.setXYZ(i, v.x, v.y, v.z); } }
  const m = sh(new THREE.Mesh(g, mat)); torso.add(m); return m; }
const lapelMat = phys('#2745a6', { roughness: .3, clearcoat: .85 }), tieMat = phys('#d4121e', { roughness: .25 }), shirtMat = phys('#f5f4f0', { roughness: .4, clearcoat: .5 });
for (const s of [-1, 1]) { decal([[.105, 1.99], [.2, 1.955], [.265, 1.80], [.2, 1.83], [.17, 1.74], [.012, 1.6]].map(p => [s * p[0], p[1]]), .022, lapelMat, .008);
  decal([[.014, 1.995], [.1, 1.992], [.072, 1.905]].map(p => [s * p[0], p[1]]), .012, shirtMat, .004); }
decal([[-.04, 1.975], [.04, 1.975], [.028, 1.9], [-.028, 1.9]], .02, tieMat, .008);
decal([[-.026, 1.9], [.026, 1.9], [.05, 1.69], [0, 1.625], [-.05, 1.69]], .012, tieMat, .003);
for (const y of [1.5, 1.335]) { const b = sh(new THREE.Mesh(new THREE.SphereGeometry(.025, 18, 14), M.gold)); b.scale.z = .6; b.position.set(.03, y, surfZ(.03, y) + .006); torso.add(b); }
{ const pin = new THREE.Group(), cyl = (r, h) => new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, 10), M.gold);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(.011, .0045, 8, 20), M.gold); ring.position.y = .034; pin.add(ring); pin.add(cyl(.0048, .058));
  const bar = cyl(.0045, .034); bar.rotation.z = Math.PI / 2; bar.position.y = .014; pin.add(bar);
  const arc = new THREE.Mesh(new THREE.TorusGeometry(.022, .0052, 8, 24, Math.PI), M.gold); arc.rotation.z = Math.PI; arc.position.y = -.008; pin.add(arc);
  const px = -.25, py = 1.745; pin.position.set(px, py, surfZ(px, py) + .016); pin.rotation.y = -.55; pin.scale.setScalar(2.3); pin.traverse(o => o.castShadow = true); torso.add(pin); }
// arms + hands + tablet
const tube = (pts, r = .06) => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p))), 32, r, 14, false);
const hand = () => { const g = new THREE.Group(), a = sh(new THREE.Mesh(new THREE.SphereGeometry(1, 28, 18), M.black)); a.scale.set(.1, .112, .086); g.add(a); const th = sh(new THREE.Mesh(new THREE.SphereGeometry(.042, 16, 12), M.black)); th.position.set(-.068, .06, .04); g.add(th); return g; };
const armR = sh(new THREE.Mesh(tube([[-.4, 1.86, 0], [-.7, 1.68, -.03], [-.81, 1.44, -.01], [-.66, 1.28, .1], [-.48, 1.3, .2]]), M.black)); torso.add(armR);
const handR = hand(); handR.position.set(-.47, 1.3, .22); handR.scale.x = -1; torso.add(handR);
const armL = sh(new THREE.Mesh(new THREE.BufferGeometry(), M.black)); torso.add(armL); const handL = hand(); torso.add(handL);
const paper = new THREE.Group(); torso.add(paper);
{ const pw = .44, ph = .58, [c, g] = cv(440, 580); g.fillStyle = '#fbfaf6'; g.fillRect(0, 0, 440, 580);
  g.fillStyle = '#1f3a8a'; g.fillRect(36, 40, 368, 34); g.fillStyle = '#c3c7d2'; for (let i = 0; i < 4; i++) g.fillRect(36, 104 + i * 32, i == 3 ? 210 : 368, 14);
  g.fillStyle = '#1d2740'; g.beginPath(); g.arc(250, 300, 52, 0, 7); g.fill(); g.strokeStyle = '#2f7de0'; g.lineWidth = 13; g.beginPath(); g.arc(120, 420, 58, 0, 7); g.stroke(); g.fillStyle = '#2f7de0'; g.beginPath(); g.arc(120, 420, 30, 0, 7); g.fill();
  g.fillStyle = '#c3c7d2'; for (let i = 0; i < 3; i++) g.fillRect(220, 390 + i * 32, 184, 14); g.fillStyle = '#e0a93a'; g.fillRect(36, 520, 368, 12);
  const board = sh(slab(.5, .64, .05, .022, .006, M.black)); board.position.z = -.03; paper.add(board);
  const m = sh(slab(pw, ph, .03, .008, .002, phys('#ffffff', { map: fit(tex(c), pw, ph), roughness: .45, clearcoat: .4 }), phys('#dcdad2', { roughness: .6, clearcoat: 0 }))); m.position.z = .001; paper.add(m); }
// head
const head = new THREE.Group(); head.position.set(0, 2.03, 0); torso.add(head); const hc = new THREE.Group(); hc.position.y = .585; head.add(hc);
const HR = [.66, .6, .55], faceZ = (x, y) => HR[2] * Math.sqrt(Math.max(0, 1 - (x / HR[0]) ** 2 - (y / HR[1]) ** 2));
{ const face = sh(new THREE.Mesh(new THREE.SphereGeometry(1, 96, 64), M.white)); face.scale.set(...HR); hc.add(face);
  const hull = new THREE.Mesh(new THREE.SphereGeometry(1, 72, 48), OUT); hull.scale.set(HR[0] + .078, HR[1] + .112, HR[2] + .075); hull.position.y = .035; hc.add(hull); }
const eyes = [-1, 1].map(s => { const g = new THREE.Group(); g.position.set(s * .21, .07, faceZ(.21, .07) - .004); g.rotation.y = s * .33; hc.add(g);
  const e = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 18), M.black); e.scale.set(.062, .104, .028); g.add(e);
  const hl = new THREE.Mesh(new THREE.SphereGeometry(.018, 12, 10), new THREE.MeshBasicMaterial({ color: '#ffffff' })); hl.position.set(-.016, .04, .022); g.add(hl); return g; });
{ const bm = phys('#33343a', { roughness: .35 }); for (const s of [-1, 1]) { const pts = []; for (let i = 0; i <= 12; i++) { const t = i / 6 - 1, x = s * .215 + .125 * t, y = .245 + .04 * (1 - t * t) + s * .012 * t; pts.push(new THREE.Vector3(x, y, faceZ(x, y) + .003)); }
    hc.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, .027, 10), bm)); for (const q of [pts[0], pts[12]]) { const e = new THREE.Mesh(new THREE.SphereGeometry(.027, 12, 10), bm); e.position.copy(q); hc.add(e); } } }
const mouth = new THREE.Mesh(new THREE.BufferGeometry(), M.black); hc.add(mouth); let mouthKey = -1;
const mcaps = [0, 1].map(() => { const s = new THREE.Mesh(new THREE.SphereGeometry(.027, 12, 10), M.black); hc.add(s); return s; });
function setMouth(wf) { const k = Math.round(wf * 100); if (k === mouthKey) return; mouthKey = k; const pts = []; for (let i = 0; i <= 28; i++) { const t = i / 14 - 1, x = .28 * wf * t, y = -.15 - (.05 + .07 * wf) * (1 - t * t); pts.push(new THREE.Vector3(x, y, faceZ(x, y) + .002)); }
  mouth.geometry.dispose(); mouth.geometry = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 40, .027, 10); mcaps[0].position.copy(pts[0]); mcaps[1].position.copy(pts[28]); }
// hair: a smooth swept cap, cut by an alpha mask painted in the sphere's own UV space
{ const HW = 2048, HH = 1024, [c, g] = cv(HW, HH), [ac, ag] = cv(HW, HH), id = g.createImageData(HW, HH), ad = ag.createImageData(HW, HH);
  const pl = (pts, x) => { if (x <= pts[0][0]) return pts[0][1]; for (let i = 0; i < pts.length - 1; i++) if (x <= pts[i + 1][0]) { const k = (x - pts[i][0]) / (pts[i + 1][0] - pts[i][0]), e = k * k * (3 - 2 * k); return lerp(pts[i][1], pts[i + 1][1], lerp(k, e, .5)); } return pts[pts.length - 1][1]; };
  const HL = [[-1, -.26], [-.9, -.24], [-.8, -.04], [-.66, .32], [-.5, .66], [-.2, .64], [.1, .6], [.4, .52], [.65, .35], [.82, .08], [.92, -.22], [1, -.26]];
  for (let j = 0; j < HH; j++) for (let i = 0; i < HW; i++) { const ph = i / HW * 2 * Math.PI, th = (j + .5) / HH * Math.PI, x = -Math.cos(ph) * Math.sin(th), y = Math.cos(th), z = Math.sin(ph) * Math.sin(th);
    const d = z >= 0 ? y - pl(HL, x) : y + .34, a = clamp(.5 + d / .006), o = (j * HW + i) * 4;
    let br = 1 + .07 * Math.sin((y * .9 + x * .5) * 30) + .05 * Math.sin((y * .7 - x * .3) * 53 + 1); if (y < .12) br *= .9; br *= .25 + .75 * clamp((d - .012) / .022);
    id.data[o] = 84 * br; id.data[o + 1] = 86 * br; id.data[o + 2] = 92 * br; id.data[o + 3] = 255; ad.data[o] = ad.data[o + 1] = ad.data[o + 2] = 255 * a; ad.data[o + 3] = 255; }
  g.putImageData(id, 0, 0); ag.putImageData(ad, 0, 0); const at = new THREE.CanvasTexture(ac);
  const hair = sh(new THREE.Mesh(new THREE.SphereGeometry(1, 128, 96), phys('#ffffff', { map: tex(c), alphaMap: at, alphaTest: .5, roughness: .4, clearcoat: .6, clearcoatRoughness: .25, envMapIntensity: .55, side: THREE.DoubleSide }))); hair.scale.set(HR[0] + .034, HR[1] + .068, HR[2] + .036); hair.position.y = .035; hair.castShadow = false; hc.add(hair); }

// ---------- lights ----------
const key = new THREE.DirectionalLight(0xffffff, 1.0); key.position.set(-3, 6.5, 10); key.target.position.set(0, 1.2, 0); key.castShadow = true; key.shadow.mapSize.set(2048, 2048);
Object.assign(key.shadow.camera, { left: -3.6, right: 3.6, top: 4.6, bottom: -3.4, near: 2, far: 26 }); key.shadow.bias = -.0002; key.shadow.radius = 12; key.shadow.blurSamples = 20; scene.add(key, key.target);
const key2 = new THREE.DirectionalLight(0xffffff, 1.5); key2.position.copy(key.position); scene.add(key2);
const sweep = new THREE.PointLight(0xfff0d0, 0, 0, 2); scene.add(sweep);
const fill = new THREE.DirectionalLight(0xfff0dd, .55); fill.position.set(6, 2.5, 6); scene.add(fill);
const rim = new THREE.DirectionalLight(0xffd7a0, 1.6); rim.position.set(3.5, 5, -6); scene.add(rim);
const sparks = []; for (let i = 0; i < 9; i++) { const s = glowSprite('#ffe6b0', .1, .1, [(rnd() - .5) * 2.9, -.4 + rnd() * 4.2, -1.2 + rnd() * 2], 0); sparks.push([s, .035 + rnd() * .05, 2 + rnd() * 3, rnd() * 6.28, s.position.y]); }

// ---------- animation ----------
const A0 = { el: [.68, 1.44, .12], ha: [.74, 1.52, .36] }, A1 = { el: [.74, 1.53, .14], ha: [.69, 1.74, .42] }, l3 = (a, b, k) => a.map((v, i) => lerp(v, b[i], k));
function update(t) {
  // camera
  const ck = eio(seg(t, 0, 3)), az = lerp(-.25, .21, ck), d = lerp(11.4, 10.6, eoc(seg(t, 0, 3))), cy = lerp(1.7, 1.15, ck);
  cam.position.set(Math.sin(az) * d, cy, Math.cos(az) * d); cam.lookAt(0, 1.28, 0);
  const sk = seg(t, 1.55, 2.75); sweep.position.set(lerp(-3.4, 3.4, sk), 3.4 - 1.2 * sk, 3.6); sweep.intensity = 95 * Math.sin(Math.PI * sk) ** 2;
  // figure pop + drop
  const p = seg(t, 0, .42), s = 1.13 * lerp(.62, 1, eob(p)); fig.scale.setScalar(s); fig.position.y = .55 * (1 - eoc(seg(t, 0, .3))) * (1 - seg(t, 0, .3));
  fig.rotation.y = lerp(-.6, .1, eoc(seg(t, 0, 1.15))) + .07 * Math.sin((t - 1.15) * 2.3) * seg(t, 1.0, 1.6);
  const tau = t - .3, sq = tau > 0 ? -.085 * Math.exp(-6 * tau) * Math.cos(17 * tau) : 0, sy = 1 + sq + .006 * Math.sin(t * 5.2), sxz = 1 / Math.sqrt(sy);
  torso.scale.set(sxz, sy, sxz); torso.position.y = Y0 * (1 - sy);
  head.rotation.z = .055 * Math.sin(t * 3.6 + .5); head.rotation.x = (tau > 0 ? .16 * Math.exp(-5 * tau) * Math.sin(13 * tau) : 0) + .2 * Math.sin(Math.PI * seg(t, 2.05, 2.55)) ** 2; head.rotation.y = .1 * Math.sin(t * 1.9 + 1);
  // presenting arm
  const k = eio(seg(t, .85, 1.45)), wob = t > 1.45 ? .07 * Math.exp(-3.2 * (t - 1.45)) * Math.sin(11 * (t - 1.45)) : 0, el = l3(A0.el, A1.el, k), ha = l3(A0.ha, A1.ha, k);
  armL.geometry.dispose(); armL.geometry = tube([[.4, 1.86, 0], l3([.4, 1.86, 0], el, .6).map((v, i) => v + [.07, .03, 0][i]), el, l3(el, ha, .6), ha]);
  handL.position.set(...ha); paper.position.set(ha[0] + .05, ha[1] + .27, ha[2] - .05); paper.rotation.set(-.08, -.22 + .1 * (1 - k), -.06 + wob + .12 * (1 - k));
  // face
  const bl = (c) => { const x = Math.abs(t - c) / .07; return x < 1 ? .12 + .88 * x * x : 1; }, by = Math.min(bl(1.72), bl(2.78));
  eyes.forEach(e => e.scale.y = by); setMouth(lerp(.72, 1, eio(seg(t, 1.1, 1.5))) + .05 * Math.sin(Math.PI * seg(t, 2.05, 2.55)));
  // pedestal + plates + glows
  const gk = eoc(seg(t, .22, .7)), pulse = .88 + .12 * Math.sin(t * 6); M.glow.color.setRGB(2.6 * gk * pulse + .2, 1.5 * gk * pulse + .12, .42 * gk * pulse + .05);
  pedGlow.material.opacity = .42 * gk * pulse; pedGlow2.material.opacity = .3 * gk; backGlow.material.opacity = .1 * gk;
  const p1 = seg(t, .32, .74), p2 = seg(t, .52, .94); plate1.scale.setScalar(Math.max(.001, eob(p1))); plate2.scale.setScalar(Math.max(.001, eob(p2))); plate1.visible = p1 > 0; plate2.visible = p2 > 0;
  plate1.material[0].emissiveIntensity = .3 + .5 * Math.sin(Math.PI * seg(t, 1.5, 2.2)) ** 2;
  sparks.forEach(([sp, sz, w, ph, y0]) => { const o = Math.max(0, Math.sin(t * w + ph)) ** 4; sp.material.opacity = .85 * o * gk; sp.scale.setScalar(sz * (.6 + .6 * o)); sp.position.y = y0 + .12 * t; });
}
window.renderFrame = f => { const n = SUB > 1 ? SUB : (f < 18 ? 2 : 1); for (let i = 0; i < n; i++) { update((f + (n > 1 ? (i + .5) / n * .6 : 0)) / FPS); renderer.render(scene, cam); octx.globalAlpha = 1 / (i + 1); octx.drawImage(glc, 0, 0, W, H); } octx.globalAlpha = 1; };
window.renderFrame(0); window.ready = true;
