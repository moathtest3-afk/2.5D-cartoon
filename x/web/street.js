// شارع عراقي: a full Iraqi street for the 2.5D engine (USE: ['street'] in story.js).
// Buildings, cars, food and furniture are KayKit (CC0); the burger stand, signs, palms, AC units, bunting, dome, pigeons and FX are built here in code.
// Layout: the road runs along z (camera looks toward -z). Junction at z = 0, stand at (2.1, 0, -11.2), tomato crate at (-.15, 0, -6.6). Units: metres.
// CFG.street = { stand, taxi, shops: [4 names], blades: [4 short names], signs }. Handles in H, see the end of the file.
import { createKit } from './kaykit.js';
import { mergeGeometries } from './lib/BufferGeometryUtils.js';
export async function buildStreet(E) {
  const { THREE, add, box, P } = E, kit = await createKit(E), toon = kit.toon, grad = kit.grad, g0 = new THREE.Group(); E.scene.add(g0);
  const cfg = (E.cfg && E.cfg.street) || {}, shop = cfg.shops || ['شاي أبو حسين', 'تصليح موبايلات', 'مخبز النخلة', 'مكتبة بغداد'], blade = cfg.blades || ['عصير', 'حلويات', 'صيدلية', 'كباب'];
  const S = 4.4, GY = 0.44, T8 = 2 * S, PI = Math.PI, C_ = {}, col = (c, o = {}) => (C_[c + JSON.stringify(o)] ||= toon({ color: c, ...o }));
  await document.fonts.load('900 60px Cairo', 'بركر');
  // roads
  for (let k = 1; k <= 8; k++) await kit.put('city', k === 1 ? 'road_straight_crossing' : 'road_straight', g0, 0, -GY, -T8 * k, S, 0);
  await kit.put('city', 'road_junction', g0, 0, -GY, 0, S, 0);
  for (const s of [-1, 1]) for (let k = 1; k <= 3; k++) await kit.put('city', 'road_straight', g0, s * T8 * k, -GY, 0, S, PI / 2);
  await kit.put('city', 'road_straight', g0, 0, -GY, T8, S, 0);
  // buildings both sides (front faces the street)
  const L = ['building_D', 'building_A', 'building_H', 'building_C', 'building_G', 'building_E', 'building_B', 'building_F'], R = ['building_B', 'building_G', 'building_C', 'building_F', 'building_D', 'building_H', 'building_A', 'building_E'];
  for (let k = 1; k <= 8; k++) { await kit.put('city', L[k - 1], g0, -T8, -GY, -T8 * k, S, PI / 2); await kit.put('city', R[k - 1], g0, T8, -GY, -T8 * k, S, -PI / 2); if (k < 4) for (const s of [-1, 1]) await kit.put('city', (s < 0 ? R : L)[k + 2], g0, s * T8 * 2, -GY, -T8 * k, S * 1.0, -s * PI / 2); }
  for (const s of [-1, 0, 1]) await kit.put('city', ['building_E', 'building_H', 'building_G'][s + 1], g0, s * T8, -GY, -T8 * 9, S * 1.05, 0);

  const CG = (r, h, n = 16, r2 = r) => new THREE.CylinderGeometry(r2, r, h, n), SG = (r, a = 18, b = 12) => new THREE.SphereGeometry(r, a, b);
  // signs
  const sign = (text, w, h, bg, fg, x, y, z, ry, o = {}) => { const c = document.createElement('canvas'); c.width = 1024; c.height = Math.round(1024 * h / w); const g = c.getContext('2d'), H_ = c.height; g.fillStyle = bg; g.fillRect(0, 0, 1024, H_);
    const r = P.rng(text.length * 7 + 3); for (let i = 0; i < 60; i++) { g.fillStyle = `rgba(${r() < .5 ? '255,255,255' : '40,10,30'},${.03 + r() * .06})`; g.fillRect(r() * 1024, r() * H_, 30 + r() * 260, 2 + r() * 8); }
    g.strokeStyle = fg; g.lineWidth = H_ * .035; g.strokeRect(H_ * .07, H_ * .07, 1024 - H_ * .14, H_ * .86); g.direction = 'rtl'; g.textAlign = 'center'; g.textBaseline = 'middle'; let fs_ = H_ * .62; do { g.font = `900 ${fs_}px Cairo`; fs_ *= .95; } while (g.measureText(text).width > 1024 - H_ * .5);
    g.fillStyle = 'rgba(30,10,20,.55)'; g.fillText(text, 512 + H_ * .03, H_ * .53); g.fillStyle = fg; g.fillText(text, 512, H_ * .5);
    const G = new THREE.Group(); G.position.set(x, y, z); G.rotation.y = ry; (o.parent || g0).add(G); const f = toon({ map: P.tex(c) }), b = col(o.frame || '#5a3524'); add(box(w + .12, h + .12, .14), b, 0, 0, 0, G); add(new THREE.PlaneGeometry(w, h), f, 0, 0, .075, G); return G; };
  // ---- burger stand
  const stand = new THREE.Group(); stand.position.set(2.1, 0, -11.2); g0.add(stand);
  { add(box(2.2, .95, .75), col('#d9523b'), 0, .475, 0, stand); for (let i = 0; i < 9; i++) add(box(.12, .8, .04), col(i % 2 ? '#fff0d2' : '#b93a2c'), -1 + i * .25, .46, .39, stand); add(box(2.4, .09, .95), col('#e8b56a'), 0, .99, 0, stand);
    for (const x of [-1.1, 1.1]) for (const z of [-.95, .42]) add(CG(.035, 3.45, 8), col('#f4ead2'), x, 1.72, z, stand);
    const n = 8; for (let i = 0; i < n; i++) { const a = add(box(2.6 / n, .06, 1.75), col(i % 2 ? '#fff3dc' : '#1fa39a'), -1.3 + (i + .5) * 2.6 / n, 3.42, -.18, stand); a.rotation.x = .2; const sc = add(CG(2.6 / n / 2, .06, 14), col(i % 2 ? '#fff3dc' : '#1fa39a'), -1.3 + (i + .5) * 2.6 / n, 3.23, .69, stand); sc.rotation.x = PI / 2; }
    sign(cfg.stand || 'بركر أبو علي', 2.3, .62, '#ffcf3a', '#b3202a', 0, 3.92, .35, 0, { parent: stand, frame: '#8c2a22' });
    // grill
    add(box(.62, .12, .5), col('#4a4650'), .72, 1.09, -.05, stand); for (let i = 0; i < 6; i++) add(box(.03, .03, .46), col('#8e8a96'), .48 + i * .1, 1.17, -.05, stand);
    await kit.put('restaurant', 'food_ingredient_burger_cooked', stand, .6, 1.18, 0, .24, 0); await kit.put('restaurant', 'food_ingredient_burger_cooked', stand, .85, 1.18, -.12, .24, 1);
    await kit.put('restaurant', 'ketchup', stand, .2, 1.03, .2, .42, 0); await kit.put('restaurant', 'mustard', stand, .36, 1.03, .28, .42, 0); await kit.put('restaurant', 'plate', stand, -.62, 1.035, .1, .42, 0); await kit.put('restaurant', 'jar_A_medium', stand, 1.0, 1.03, .3, .4, 0);
    await kit.put('restaurant', 'crate_lettuce', stand, 1.5, 0, .5, .34, .3); await kit.put('restaurant', 'crate_buns', stand, 1.45, .30, .45, .3, .1); }
  const burger = await kit.put('restaurant', 'food_burger', g0, 0, 0, 0, .6, 0);
  // crate the chef smashes + its loose tomatoes
  const crate = await kit.put('restaurant', 'crate', g0, -.15, 0, -6.6, .36, .25); const TOM = [];
  for (let i = 0; i < 20; i++) { const t = await kit.put('restaurant', 'food_ingredient_tomato', g0, 0, 0, 0, .32, i); TOM.push(t); }
  // produce + café + clutter along the pavement
  const CL = [['restaurant', 'crate_tomatoes', 4.2, 0, -8.2, .4, .2], ['restaurant', 'crate_carrots', 4.3, 0, -7.2, .4, -.1], ['restaurant', 'crate_onions', 4.25, .36, -7.7, .36, .4], ['restaurant', 'crate_cheese', 3.6, 0, -12.9, .4, .4], ['restaurant', 'crate_potatoes', -4.3, 0, -9.4, .42, .2], ['restaurant', 'crate_carrots', -4.3, .4, -9.4, .38, .5],
    ['restaurant', 'table_round_A_small_decorated', -2.85, 0, -7.6, .85, 0], ['restaurant', 'chair_A', -2.2, 0, -8.35, .75, PI * .85], ['restaurant', 'table_round_A_small', -3.5, 0, -12, .85, 0], ['restaurant', 'chair_B', -2.8, 0, -12.5, .75, 2.4], ['restaurant', 'food_dinner', -2.85, .86, -7.6, .3, 0], ['restaurant', 'menu', 3.3, 0, -9.3, 1.15, -.35],
    ['city', 'firehydrant', -3.7, 0, -5.0, 3.4, .4], ['city', 'streetlight', -3.9, 0, -4.75, 4.6, 0], ['city', 'streetlight', 3.9, 0, -13.6, 4.6, PI], ['city', 'streetlight', -3.9, 0, -20, 4.6, 0], ['city', 'trafficlight_A', 3.5, 0, -4.6, 4.6, PI], ['city', 'bench', 4.2, 0, -5.9, 4.4, -PI / 2], ['city', 'dumpster', -4.3, 0, -15.5, 3.4, PI / 2], ['city', 'trash_A', -3.4, 0, -14.2, 4, 0], ['city', 'trash_B', -3.1, 0, -6.1, 4, 0], ['city', 'box_A', -4.1, 0, -13.8, 3.6, .3], ['city', 'box_B', -4.2, .62, -13.8, 3.4, .8], ['city', 'bush', 4.3, 0, -10, 4, 0], ['city', 'bush', -4.3, 0, -6.6, 4, 0], ['city', 'bush', 4.3, 0, -15.6, 4, 0], ['city', 'bush', -4.3, 0, -18, 4, 0],
    ['city', 'car_hatchback', -3.0, .3, -21, 4.3, 0], ['city', 'car_police', 2.9, .3, -24, 4.3, PI], ['city', 'car_stationwagon', 3.0, .3, -18.2, 4.3, PI], ['city', 'watertower', -8, 9.6, -17, 4.6, 0], ['city', 'watertower', 8.5, 9.6, -34, 4.6, 0]];
  for (const [p, n, x, y, z, s, r] of CL) await kit.put(p, n, g0, x, y, z, s, r);
  const taxi = new THREE.Group(); g0.add(taxi); await kit.put('city', 'car_taxi', taxi, 0, .3, 0, 4.4, PI / 2);
  sign(cfg.taxi || 'تكسي', .58, .27, '#fff3c4', '#b3202a', .1, .86, .88, 0, { parent: taxi, frame: '#2b2430' }); const wheels = []; taxi.traverse((o) => { if (/wheel/i.test(o.name)) wheels.push(o); });
  const farCar = await kit.put('city', 'car_sedan', g0, -1.7, .3, -40, 4.3, 0);
  // signs on shops
  sign(shop[0], 3.0, .75, '#14506e', '#ffe08a', -5.75, 3.15, -8.3, PI / 2); sign(shop[1], 3.2, .7, '#6b2d8c', '#ffffff', -5.75, 3.2, -17.4, PI / 2); sign(shop[2], 3.0, .75, '#c9461f', '#fff0c8', 5.75, 3.3, -17.6, -PI / 2); sign(shop[3], 2.8, .7, '#1f7a4c', '#ffffff', 5.75, 3.2, -8.6, -PI / 2);
  for (const [t, x, z, c, f] of [[blade[0], -4.7, -11.4, '#f08a1f', '#fff'], [blade[1], 4.7, -14.2, '#d8346c', '#fff'], [blade[2], -4.7, -21.5, '#1c9a5b', '#fff'], [blade[3], 4.7, -22.5, '#b3202a', '#ffe08a']]) { sign(t, 1.35, .7, c, f, x, 4.5, z, 0); sign(t, 1.35, .7, c, f, x, 4.5, z - .15, PI); }
  // AC units + satellite dishes + roof tanks (this is what makes it ours)
  { const r = P.rng(5); for (let k = 1; k <= 5; k++) for (const s of [-1, 1]) for (let j = 0; j < 3; j++) { const x = s * 5.55, y = 4.3 + j * 2.1, z = -T8 * k + (r() - .5) * 5.5; const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = -s * PI / 2; if (y > 6.5) continue; g0.add(g); add(box(.95, .62, .42), col('#e9e4d6'), 0, 0, 0, g); const f = add(CG(.23, .05, 18), col('#8f9aa3'), -.15, 0, .22, g); f.rotation.x = PI / 2; for (let i = 0; i < 4; i++) add(box(.16, .025, .04), col('#8f9aa3'), .32, -.16 + i * .1, .22, g); } }
  // palms
  const frondG = (() => { const p = [], n = 13, L_ = 2.5; const pt = (t) => [0, .55 * Math.sin(t * 1.5) * 1 - 1.75 * t * t, L_ * t * (1 - .18 * t)]; for (let i = 0; i < n; i++) { const a = pt(i / n), b = pt((i + 1) / n), w = .52 * Math.sin(PI * Math.min(1, (i + 1.2) / n * .92)) + .05; for (const s of [-1, 1]) p.push(...a, ...b, a[0] + s * w, (a[1] + b[1]) / 2 - w * .55, b[2] + .22); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.computeVertexNormals(); return g; })();
  const palms = []; const palm = (x, z, h, seed) => { const g = new THREE.Group(); g.position.set(x, 0, z); g0.add(g); const r = P.rng(seed), n = Math.round(h / .34); let bx = 0; for (let i = 0; i < n; i++) { const t = i / n; bx = Math.sin(t * 1.4) * .5; add(CG(.17 + .03 * (1 - t), .36, 9, .24 - .06 * t), col(i % 2 ? '#9a6b43' : '#84583a'), bx, .17 + i * .34, 0, g); } const top = new THREE.Group(); top.position.set(bx, h, 0); g.add(top);
    for (let i = 0; i < 15; i++) { const f = add(frondG, col(['#4f9a3c', '#3c8435', '#6bb046'][i % 3], { side: THREE.DoubleSide }), 0, 0, 0, top); f.rotation.order = 'YXZ'; f.rotation.y = i * 2.4; f.rotation.x = -.75 + (i / 15) * 1.0; f.scale.setScalar(.85 + r() * .3); } for (let i = 0; i < 10; i++) { const a = i * 1.3; add(SG(.12, 8, 6), col('#b8561f'), Math.cos(a) * .26, -.3 - (i % 3) * .14, Math.sin(a) * .26, top); }
    for (let i = 0; i < 1; i++) add(CG(.62, .3, 18, .7), col('#d8c7a6'), 0, .15, 0, g); palms.push(top); };
  palm(-4.1, -16.9, 6.2, 3); palm(4.15, -20.6, 6.8, 5); palm(-4.1, -27, 7, 8); palm(4.2, -30, 6.2, 9); palm(4.2, -3.1, 5.6, 12); palm(-4.2, -36, 7, 14);
  // blue dome and minaret in the haze
  { const g = new THREE.Group(); g.position.set(1.5, 0, -104); g0.add(g); const b = col('#d8b98a'), q = toon({ color: '#12b3c6', emissive: '#0a6f86', emissiveIntensity: .5 }); add(CG(8, 16, 28), b, 0, 10, 0, g); const d = add(SG(8.8, 32, 20), q, 0, 21, 0, g); d.scale.y = 1.15; add(new THREE.ConeGeometry(.5, 4, 10), col('#f0c04a'), 0, 32.5, 0, g); for (const s of [-1, 1]) { const x = s * 14 - 1; add(CG(1.7, 34, 16, 1.4), b, x, 17, 0, g); add(CG(2.5, 1.5, 16), q, x, 29, 0, g); const t = add(SG(1.8), q, x, 35, 0, g); t.scale.y = 1.5; } }
  // wires with bunting and bulbs across the street
  const flags = []; { const cs = ['#ef4e3a', '#ffd23f', '#29a8c4', '#4caf50', '#e0457b', '#ffffff']; let m = 0; for (const [z, y] of [[-6.6, 5.3], [-10.4, 5.0], [-15, 5.4], [-21, 5.6]]) { const pt = (t) => new THREE.Vector3(-5.6 + 11.2 * t, y + .5 - 1.15 * Math.sin(PI * t), z + .7 * (t - .5)); add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([0, .25, .5, .75, 1].map(pt)), 30, .022, 5), col('#33262c'), 0, 0, 0, g0); for (let i = 1; i < 18; i++) { const p = pt(i / 18); const f = add(new THREE.ConeGeometry(.2, .42, 3), col(cs[m++ % 6]), p.x, p.y - .2, p.z, g0); f.scale.z = .18; f.rotation.x = PI; flags.push(f); } } }
  // laundry
  { const cs = ['#fff', '#5aa7e0', '#f2b134', '#e86a8a']; [[-4.9, 6.1, -8.4], [4.9, 6.4, -13]].forEach(([x, y, z], q) => { const w = add(box(.02, .02, 3.4), col('#33262c'), x, y + .42, z, g0); for (let i = 0; i < 5; i++) { const s = add(box(.05, .75, .5), col(cs[(i + q) % 4]), x, y, z - 1.3 + i * .65, g0); flags.push(s); } }); }
  // pavement edges, manholes, puddles, litter
  for (const s of [-1, 1]) for (let i = 0; i < 24; i++) { const z = -5 - i * 1.6; add(box(.26, .16, 1.54), col(i % 2 ? '#f1ead9' : '#efb73a'), s * 4.6, .05, z, g0); }
  for (const [x, z] of [[1.0, -5.5], [-1.2, -14.5], [1.6, 1.2]]) { add(CG(.42, .03, 22), col('#59545f'), x, .012, z, g0); const t = add(new THREE.TorusGeometry(.32, .02, 6, 22), col('#8a8592'), x, .03, z, g0); t.rotation.x = PI / 2; for (let i = -1; i <= 1; i++) add(box(.5, .03, .05), col('#8a8592'), x, .03, z + i * .13, g0); }
  { const r = P.rng(21); for (let i = 0; i < 46; i++) { const s = r() < .5 ? -1 : 1, x = s * (2 + r() * 2.3), z = -3 - r() * 22; const m = add(box(.1 + r() * .12, .015, .08 + r() * .1), col(['#f4efe0', '#8bbf5a', '#e6b24a', '#7b7482'][i % 4]), x, .014, z, g0); m.rotation.y = r() * 6; } }
  // pigeons
  const pigeons = []; { const r = P.rng(77); for (let i = 0; i < 7; i++) { const g = new THREE.Group(); g0.add(g); g.scale.setScalar(.85); const b = add(SG(.13, 12, 8), col(i % 3 ? '#8d97ac' : '#e9e6e0'), 0, .15, 0, g); b.scale.set(.8, .85, 1.35); add(SG(.07, 10, 8), col('#5b7f8c'), 0, .29, .13, g); add(new THREE.ConeGeometry(.02, .07, 6), col('#f0a030'), 0, .28, .22, g).rotation.x = PI / 2; const w = [-1, 1].map((s) => { const p = new THREE.Group(); p.position.set(s * .07, .2, 0); g.add(p); const q = add(box(.3, .025, .17), col('#6d7890'), s * .15, 0, 0, p); return p; }); pigeons.push({ g, w, x: (i % 2 ? 1.0 : -1.15) * (1 + r() * .55), z: -6.6 + r() * 1.3, a: (i % 2 ? 1 : -1) * (.7 + r() * 1.2), v: .7 + r() * .7, d: r() * 5 }); } }
  // smoke, dust, sweat, sparks: real 3D pieces
  const pool = (n, geo, m) => Array.from({ length: n }, () => { const o = new THREE.Mesh(geo, m); o.castShadow = false; o.visible = false; if (geo === puffG) o.userData.ndSkip = true; g0.add(o); return o; });
  const puffG = mergeGeometries([[0, 0, 0, 1], [.85, -.1, .1, .68], [-.8, -.15, .15, .72], [.3, .65, 0, .66], [-.42, .55, .1, .6], [.1, -.2, .75, .6]].map(([x, y, z, s]) => SG(s, 14, 10).translate(x, y, z)));
  const smoke = pool(12, puffG, col('#f2eef6')), dust = pool(40, puffG, toon({ color: '#f3e3c6', emissive: '#b79f7c', emissiveIntensity: .45 })), bang = pool(14, new THREE.ConeGeometry(.5, 2, 5), col('#ffd23f')), crumbs = pool(8, SG(1, 8, 6), col('#8bcf52'));
  // clouds
  const clouds = [], cloudMats = []; { const r = P.rng(4); for (let i = 0; i < 9; i++) { const g = new THREE.Group(); g.position.set(-80 + i * 20 + r() * 8, 46 + r() * 46, -190 - r() * 30); g0.add(g); const m = new THREE.MeshToonMaterial({ gradientMap: grad, color: '#fff', fog: false, emissive: '#cfd6ee', emissiveIntensity: .75 }); cloudMats.push(m); for (let j = 0; j < 6; j++) { const b = add(SG(5 + r() * 4), m, (j - 2.5) * 5.5, Math.sin(j / 5 * PI) * 4, 0, g); b.castShadow = b.receiveShadow = false; b.userData.ndSkip = true; b.scale.y = .75; } clouds.push(g); } }

  // ---------- handles + ambient life ----------
  const H = { burger, crate, toms: TOM, taxi, wheels, farCar, stand, palms, flags, pigeons, smoke, dust, bang, crumbs, cloudMats, s: {} };
  const set = (o, x, y, z, s) => { if (s <= .004) return; o.visible = true; o.position.set(x, y, z); o.scale.setScalar(s); };
  const hsh = (i) => { const x = Math.sin(i * 91.7) * 4375.85; return x - Math.floor(x); };
  let dn = 0; H.set = set; H.rand = hsh;
  /** ground dust burst starting at frame f0: call it on every frame */
  H.puff = (f, f0, x, z, s, m) => { const t = (f - f0) / 15; for (let j = 0; j < m; j++, dn++) { if (t < 0 || t > 1 || dn >= dust.length) continue; const a = hsh(dn + 1) * 6.28, d = s * (1 - Math.pow(1 - t, 2)); set(dust[dn], x + Math.cos(a) * d, .06 + t * .3 * s * (1 + hsh(dn)), z + Math.sin(a) * d * .5, s * .13 * Math.sin(Math.min(1, t * 1.15 + .12) * PI)); } };
  /** pigeons: pecking, or scattering from frame f0 */
  H.fly = (f, f0 = 1e9) => pigeons.forEach((p, i) => { const t = Math.max(0, f - f0 - p.d) / 30; p.g.position.set(p.x + Math.sin(p.a) * t * 2.4 * p.v, t * 4.2 * p.v, p.z + t * 1.2 + Math.cos(p.a) * t); p.g.rotation.set(t > 0 ? -.4 : .25 * Math.max(0, Math.sin(f * .5 + i * 2)), p.a, 0); p.w.forEach((w, j) => { w.rotation.z = (j ? 1 : -1) * (t > 0 ? .9 * Math.sin(f * 1.5 + i) : -1.35); }); });
  burger.position.set(1.48, 1.08, -11.1); taxi.position.set(-30, 0, -1.35);
  TOM.forEach((t, i) => { const r = P.rng(100 + i * 13); for (let k = 0; k < 4; k++) r(); t.position.set(-.15 + ((i % 4) - 1.5) * .15 + (r() - .5) * .03, .2 + Math.floor(i / 12) * .13 + r() * .02, -6.6 + (Math.floor(i / 4) % 3 - 1) * .18); });
  const movers = [burger, crate, taxi, farCar, ...TOM].map((o) => [o, o.position.clone(), o.rotation.clone(), o.scale.clone()]);
  /** everything back in place; the engine calls it before animate() on every frame */
  const reset = () => { dn = 0; for (const p of [smoke, dust, bang, crumbs]) p.forEach((o) => (o.visible = false)); for (const [o, p, r, s] of movers) { o.position.copy(p); o.rotation.copy(r); o.scale.copy(s); o.visible = true; } };
  /** always-on life: palms, bunting, grill smoke, far car, pigeons. Call it first in animate() */
  const anim = (f) => { palms.forEach((p, i) => { p.rotation.z = .05 * Math.sin(f * .11 + i); p.rotation.x = .04 * Math.sin(f * .09 + i * 2); }); flags.forEach((p, i) => { p.rotation.z = .22 * Math.sin(f * .24 + i * .9); });
    smoke.forEach((o, i) => { const t = ((f + 40) / 46 + i / 12) % 1; set(o, 2.85 + Math.sin(t * 7 + i) * .1 + t * .25, 1.3 + t * 1.15, -11.35 - t * .3, (.035 + .10 * t) * Math.min(1, (1 - t) * 3.2)); }); farCar.position.z = -46 + (f * .12) % 24; H.fly(f); };
  // story signs, same contract as sets.js: CFG.street.signs = { id: [lines, w, h, opts] } -> H.s[id]
  for (const id in cfg.signs || {}) { const [lines, w, h, o = {}] = cfg.signs[id]; const sn = E.sign(lines, w, h, g0, 0, 0, 0, o); sn.visible = false; H.s[id] = sn; }
  return { g: g0, H, kit, reset, anim };
}
/** light for this street: lightFor = () => STREET_LIGHT */
export const STREET_LIGHT = { az: 118, el: 47, sky: '#bcd3ff', ground: '#c48a70', hemi: 1.75, sun: '#ffe2ae', sunI: 3.0, fog: '#f6cfa6', fogNear: 22, fogFar: 175, skyTop: '#1f93f0', skyHor: '#d6ecff', sat: 1.12, waterDeep: '#1f6fa0', waterShal: '#4fb4d4', glint: '#f2fbff', vig: 0.2, shadowExt: 17 };
