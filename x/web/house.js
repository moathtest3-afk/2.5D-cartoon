// الشهادة وحجم البيت: حارة بيوتها تكبر وتصغر (hara) + غرفة سگفها ينزل (inside). الموديلات من house/blender/houses.py
import { GLTFLoader } from './lib/GLTFLoader.js';
import { createKit } from './kaykit.js';
import { makeCounters } from './town.js';
export async function buildHouse(E) {
  const { THREE, add, box, tbox, M, P, toon, col, sign } = E, kit = await createKit(E), PI = Math.PI, counters = makeCounters(THREE);
  const L = '\u200E', src = (await new GLTFLoader().loadAsync('models/houses.glb')).scene, N = {};
  src.traverse((o) => { if (o.isMesh) { const m = o.material, lit = m.emissive && (m.emissive.r + m.emissive.g) > 0.1; o.material = lit ? new THREE.MeshBasicMaterial({ color: m.color, side: THREE.DoubleSide }) : toon({ color: m.color, side: THREE.DoubleSide }); o.castShadow = o.receiveShadow = true; } });
  for (const c of src.children) N[c.name] = c;
  const put = (n, parent, x, y, z, s = 1) => { const c = N[n].clone(); if (x != null) c.position.set(x, y, z); c.scale.setScalar(s); parent.add(c); return c; };
  const home = (parent, x, z, s, tint) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(s); parent.add(g); put('home', g, 0, 0, 0); g.userData.door = put('home_door', g); if (tint) g.traverse((o) => { if (o.isMesh && o.material.color && o.material.color.getHexString() === tintKey) o.material = toon({ color: tint, side: THREE.DoubleSide }); }); return g; };
  let tintKey = ''; N.home.traverse((o) => { if (o.isMesh && !tintKey) tintKey = o.material.color.getHexString(); });
  const palace = (parent, x, z, s) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(s); parent.add(g); const p = { g };
    p.p0 = put('p0', g, 0, 0, 0); p.dl = put('pdoorL', g); p.dr = put('pdoorR', g); p.p1 = put('p1', g, 0, 3.34, 0); p.p2 = put('p2', g, 0, 6.1, -0.2); p.dome = put('pdome', g, 0, 8.7, -0.4); p.tw1 = put('tw1', g, -4.3, 0, 0); p.tw2 = put('tw2', g, 4.3, 0, -0.6); return p; };

  // ---------- hara ----------
  const g = new THREE.Group(); E.scene.add(g); const rnd = P.rng(5);
  add(box(160, 0.1, 120), col('#c9b27c'), 0, -0.06, -20, g, { cast: false });
  for (let z = 6; z > -4.2; z -= 1.1) for (let i = -34; i <= 24; i++) add(box(1.04, 0.05, 1.0), col((Math.abs(i * 7 + Math.round(z * 5))) % 3 ? '#cbb08a' : '#bb9b72'), i * 1.1 + (Math.round(z) % 2) * 0.3, 0.0, z, g, { cast: false });
  add(box(66, 0.16, 0.3), col('#e9ddc4'), -5, 0.06, -4.1, g);
  const hills = [[-26, -52, 16, '#8fae6a'], [2, -60, 20, '#9ab974'], [30, -54, 17, '#85a562'], [-54, -58, 20, '#9ab974'], [56, -60, 20, '#8fae6a']];
  for (const [x, z, r, c] of hills) { const h = add(new THREE.SphereGeometry(r, 28, 14), col(c), x, -r * 0.45, z, g, { cast: false }); h.scale.z = 0.5; }
  const palm = (x, z, h) => { for (let i = 0; i < 7; i++) add(new THREE.CylinderGeometry(0.2 - i * 0.012, 0.24 - i * 0.012, h / 7 + 0.05, 8), col(i % 2 ? '#8a6038' : '#7a5230'), x + Math.sin(i * 0.4) * 0.1, (i + 0.5) * h / 7, z, g);
    for (let k = 0; k < 9; k++) { const a = k / 9 * PI * 2; for (let j = 0; j < 3; j++) { const lf = add(box(0.75, 0.06, 0.42 - j * 0.1), col(k % 2 ? '#4f8f4a' : '#3f7a40'), x + Math.cos(a) * (0.35 + j * 0.62), h + 0.15 - j * j * 0.17, z + Math.sin(a) * (0.35 + j * 0.62), g); lf.rotation.set(0, -a, -0.25 - j * 0.3, 'YXZ'); } } };
  for (const [x, z, h] of [[-5.6, -9, 4.6], [6.6, -12.5, 5.4], [-16, -11, 5], [22, -7, 5.2], [-24, -14, 6], [-40, -9, 5]]) palm(x, z, h);
  const main_ = home(g, 0, -6, 1.3), near = [home(g, -8, -6.6, 1.15, '#e0b98a'), home(g, -12.2, -7, 1.0, '#c9d0a8'), home(g, -4.5, -17, 1.2, '#d9a08a'), home(g, 4, -19, 1.15, '#d8c08a'), home(g, -10.5, -18, 1.3, '#b9c4d8')];
  const mine = palace(g, 0, -7.2, 0.92), her = palace(g, 13.5, -8, 1);
  const school = put('school', g, -30, 0, -7, 1.05); sign('مدرسة ' + L + E.at + L, 4.6, 0.85, g, -30, 4.35, -5.35, { bg: '#1f6f8a', fg: '#fff4d0' });
  const fridge = put('fridge', g, 0, 0, 0), carton = put('carton', g, 0, 0, 0);
  const clouds = [[-9, 13, -30, 2.2], [8.5, 15.5, -34, 2.6], [22, 12, -32, 2], [-26, 14, -34, 2.4], [-36, 11.5, -30, 1.8]].map(([x, y, z, s]) => { const c = put('cloud', g, x, y, z, s); c.traverse((o) => { if (o.isMesh) { o.material = new THREE.MeshBasicMaterial({ color: '#ffffff', fog: false }); o.castShadow = false; } }); return c; });
  const low = [[15.6, 10.6, -6.2, 0.9], [19.4, 11.4, -9.5, 1.1], [11.2, 11.8, -11, 0.9]].map(([x, y, z, s]) => { const c = put('cloud', g, x, y, z, s); c.traverse((o) => { if (o.isMesh) o.castShadow = false; }); return c; });
  const paper = sign(['صفر واحد بعد', 'وبيتكم يختفي!'], 0.74, 0.62, g, 0, 0, 0, { bg: '#fff3c8', fg: '#b3261e', depth: 0.02, frame: 0.03, frameCol: '#b3261e' });
  const banner = sign(L + E.at + L, 3.4, 0.8, g, 0, 5.2, -3.6, { bg: '#fff1c4', fg: '#b03a26' }); for (const s of [-1, 1]) add(new THREE.CylinderGeometry(0.06, 0.07, 6.2, 10), col('#7a5230'), s * 1.62, -2.1, -0.05, banner);
  const ct = counters(g);
  const setHome = (h, s, sy) => { h.visible = s > 0.02; h.scale.set(s, s * (sy ?? 1), s); };
  const hara = { g, H: { s: {}, ...ct, main: main_, near, mine, her, fridge, carton, paper, banner, clouds, low, setHome },
    reset() { ct.hide(); fridge.visible = carton.visible = paper.visible = banner.visible = mine.g.visible = false; setHome(main_, 1.3); main_.rotation.z = 0; main_.position.set(0, 0, -6); main_.userData.door.rotation.y = 0; near.forEach((h, i) => setHome(h, [1.15, 1, 1.2, 1.15, 1.3][i])); her.g.visible = true; her.g.scale.setScalar(1); mine.dl.rotation.y = mine.dr.rotation.y = 0; }, face: ct.face };

  // ---------- inside ----------
  const r = new THREE.Group(); E.scene.add(r); const rc = counters(r);
  for (let i = -7; i <= 7; i++) add(box(0.78, 0.1, 9), col(i % 2 ? '#b07c4a' : '#9f6d3e'), i * 0.8, -0.05, -0.5, r, { cast: false });
  add(box(30, 0.1, 30), col('#74502e'), 0, -0.14, 0, r, { cast: false });
  add(tbox(12, 7, 0.3), toon({ map: M.plaster.map, color: '#e2b98e' }), 0, 3.5, -3.6, r); add(box(12, 0.24, 0.1), col('#7a4a2c'), 0, 0.12, -3.4, r);
  for (const s of [-1, 1]) add(tbox(0.3, 7, 9), toon({ map: M.plaster.map, color: '#d3a67c' }), s * 3.5, 3.5, 0, r);
  const ceil = new THREE.Group(); r.add(ceil); add(box(7, 0.25, 7.6), col('#c98f55'), 0, 0.13, 0, ceil); for (let z = -3; z <= 3; z += 1) add(box(6.9, 0.2, 0.22), col('#8a5a38'), 0, -0.1, z, ceil); ceil.traverse((o) => (o.castShadow = false));
  add(box(1.5, 1.3, 0.08), col('#5a3a26'), -1.5, 2.3, -3.42, r); const pane = add(box(1.3, 1.1, 0.1), new THREE.MeshBasicMaterial({ color: '#23345e' }), -1.5, 2.3, -3.4, r); add(box(0.07, 1.1, 0.14), col('#5a3a26'), -1.5, 2.3, -3.38, r);
  const moon = add(new THREE.SphereGeometry(0.15, 16, 12), new THREE.MeshBasicMaterial({ color: '#fff3c0' }), -1.2, 2.5, -3.36, r);
  await kit.put('furniture', 'rug_rectangle_stripes_A', r, 0, 0.01, 0.2, 1.1, 0); const shelf = new THREE.Group(); r.add(shelf); await kit.put('furniture', 'cabinet_medium_decorated', shelf, 2.4, 0, -2.9, 0.9, 0); await kit.put('furniture', 'cactus_small_A', shelf, -2.9, 0, -2.8, 0.9, 0);
  const desk = new THREE.Group(); r.add(desk); await kit.put('furniture', 'table_medium', desk, 0, 0, 0, 0.85, 0); const books = []; for (let i = 0; i < 9; i++) { const b = add(box(0.62 - (i % 3) * 0.06, 0.13, 0.44), col(['#c8472f', '#2f9aa0', '#f0b93a', '#5a6fc0', '#4f8f6a'][i % 5]), 0, i * 0.135, 0, desk); b.rotation.y = Math.sin(i * 2.1) * 0.25; books.push(b); }
  const bunks = [0, 1, 2, 3].map((i) => { const b = new THREE.Group(); r.add(b); b.position.set(0, 0.12 + i * 0.92, -0.6); add(box(3.3, 0.2, 1.3), col(['#f4f1e8', '#e8a0a0', '#a8c8e0', '#f0d890'][i]), 0, 0, 0, b); add(box(3.4, 0.1, 1.4), col('#7a4a2c'), 0, -0.14, 0, b); if (i) for (const x of [-1.62, 1.62]) add(box(0.12, 0.92, 0.12), col('#7a4a2c'), x, -0.6, 0.6, b); return b; });
  const lantern = put('lantern', r, 0, 0, 0, 1), glow = new THREE.PointLight('#ffb84a', 0, 9, 1.4); r.add(glow);
  const dream = new THREE.Group(); r.add(dream); const dDoor = put('home_door', dream, -0.41, 0, 0); add(box(1.1, 1.72, 0.08), col('#7a4a2c'), 0, 0.84, -0.12, dream); const light = add(box(0.84, 1.46, 0.06), new THREE.MeshBasicMaterial({ color: '#ffe48a' }), 0, 0.84, -0.06, dream);
  const inside = { g: r, H: { s: {}, ...rc, ceil, desk, books, bunks, lantern, glow, dream, dDoor, pane, moon, shelf },
    reset() { rc.hide(); ceil.position.y = 3.9; desk.visible = lantern.visible = dream.visible = false; glow.intensity = 0; bunks.forEach((b) => (b.visible = false)); pane.material.color.set('#23345e'); moon.visible = true; shelf.visible = true; }, face: rc.face };
  return { hara, inside };
}
