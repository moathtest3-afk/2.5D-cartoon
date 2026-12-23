// مدينة المليون خطوة: زقاق عراقي (town) + غرفة (room). عدادات: H.count(key,text,pos,scale,color)
import { GLTFLoader } from './lib/GLTFLoader.js';
import { createKit } from './kaykit.js';
/** glowing counters on a set group: count(key, text, pos, scale, color) */
export const makeCounters = (THREE) => {
  const counters = (g) => { const pool = {}, tex = {}; const t = (txt, c) => { const k = txt + c; if (tex[k]) return tex[k]; const cv = document.createElement('canvas'); const two = txt.includes('\n'); cv.width = 768; cv.height = two ? 384 : 288; const x = cv.getContext('2d');
        x.fillStyle = '#15121c'; x.beginPath(); x.roundRect(6, 6, cv.width - 12, cv.height - 12, 56); x.fill(); x.lineWidth = 16; x.strokeStyle = c; x.stroke();
        x.direction = 'rtl'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = c; x.shadowColor = c; x.shadowBlur = 26; const L = txt.split('\n');
        L.forEach((s, i) => { let fs = two ? 130 : 170; do { x.font = `900 ${fs}px Cairo`; fs -= 4; } while (x.measureText(s).width > cv.width - 90); x.fillText(s, cv.width / 2, cv.height * (two ? [0.3, 0.72][i] : 0.52)); });
        const T_ = new THREE.CanvasTexture(cv); T_.colorSpace = THREE.SRGBColorSpace; return (tex[k] = T_); };
    return { count(key, txt, pos, s = 1, c = '#4ff0d8') { let m = pool[key]; if (!m) { m = pool[key] = new THREE.Mesh(new THREE.PlaneGeometry(0.72, 0.27), new THREE.MeshBasicMaterial({ transparent: true, fog: false })); m.userData.nd = new THREE.ShaderMaterial({ uniforms: { map: { value: null } }, side: THREE.DoubleSide, vertexShader: 'varying vec2 vUv; varying float vD; void main(){ vUv=uv; vec4 mv=modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }', fragmentShader: 'uniform sampler2D map; varying vec2 vUv; varying float vD; void main(){ if(texture2D(map,vUv).a<.5) discard; gl_FragColor=vec4(0.,0.,0.,vD); }' }); m.renderOrder = 6; g.add(m); }
        const two = txt.includes('\n'); m.material.map = t(txt, c); m.material.needsUpdate = true; m.userData.nd.uniforms.map.value = m.material.map; m.visible = true; m.position.set(...pos); m.scale.set(s, s * (two ? 4 / 3 : 1), 1); },
      hide() { for (const k in pool) pool[k].visible = false; }, face(cam) { for (const k in pool) if (pool[k].visible) pool[k].quaternion.copy(cam.quaternion); } }; };
  return counters;
};
export async function buildTown(E) {
  const { THREE, add, box, tbox, M, P, toon, col, sign } = E, kit = await createKit(E), PI = Math.PI;
  const counters = makeCounters(THREE);

  // ---------- town ----------
  const g = new THREE.Group(); E.scene.add(g);
  const gnd = add(box(60, 0.1, 140), M.dirt, 0, -0.05, -40, g);
  for (let z = 10; z > -70; z -= 1.15) for (let i = -3; i <= 3; i++) add(box(1.05, 0.04, 1.02), col((Math.abs(i * 7 + Math.round(z * 3))) % 3 ? '#cbb08a' : '#bfa27c'), i * 1.12 + (Math.round(z) % 2) * 0.2, 0.01, z, g, { cast: false });
  const walls = ['#e7c99a', '#d9a878', '#e9d8b4', '#c8906a', '#b9c4a8', '#e3b98a'], doors = ['#2f7f8f', '#8a4a2a', '#3f7a52', '#a8403a', '#4a5f9a'];
  const doorList = [], rnd = P.rng(11);
  for (const s of [-1, 1]) { let z = 12, i = s < 0 ? 0 : 3; while (z > -62) { const w = 4.6 + rnd() * 1.6, h = 3.8 + rnd() * 2.2, x = s * (4.3 + 1.6), zc = z - w / 2; const c = walls[i % walls.length];
      add(tbox(3.2, h, w - 0.1), toon({ map: M.plaster.map, color: c }), x, h / 2, zc, g); add(box(3.45, 0.22, w), col('#8a6448'), x, h + 0.11, zc, g); for (let k = -w / 2 + 0.3; k < w / 2; k += 0.55) add(box(0.22, 0.34, 0.26), col(c), x - s * 1.55, h + 0.36, zc + k, g);
      const fx = x - s * 1.62, dz = zc + (rnd() - 0.5) * 1.2;
      add(box(0.06, 2.45, 1.45), col('#6a4a34'), fx, 1.22, dz, g);
      const dg = new THREE.Group(); dg.position.set(fx - s * 0.06, 0, dz - 0.6); g.add(dg); add(box(0.07, 2.3, 1.2), col(doors[i % doors.length]), 0, 1.15, 0.6, dg); add(box(0.09, 0.14, 0.14), col('#e6b73e'), -s * 0.03, 1.15, 1.0, dg); doorList.push({ g: dg, s, z: dz });
      for (const oz of [-w * 0.27, w * 0.27]) { add(box(0.08, 1.0, 0.95), col('#5a3a26'), fx, 3.15, zc + oz, g); add(box(0.1, 0.8, 0.75), col('#35405e'), fx - s * 0.02, 3.15, zc + oz, g); add(box(0.12, 0.8, 0.07), col('#7a5434'), fx - s * 0.03, 3.15, zc + oz, g); add(box(0.3, 0.1, 1.15), col('#8a6448'), fx - s * 0.1, 2.6, zc + oz, g); }
      z -= w; i++; } }
  // roof ropes + pulley baskets + washing
  for (const z of [-6, -15, -27, -40]) { add(box(9.2, 0.04, 0.04), col('#5a3a26'), 0, 4.75, z, g, { cast: false }); for (let k = 0; k < 6; k++) { const b = add(box(0.5, 0.62, 0.03), col(['#d8574a', '#f2e6c8', '#4f9ad0', '#f0b03a'][(k + Math.abs(z)) % 4]), -2.9 + k * 1.15, 4.4, z - 0.05, g, { cast: false }); b.rotation.z = (rnd() - 0.5) * 0.15; } }
  // palms at the end + mosque-less skyline dome-free blocks
  const palm = (x, z, h) => { for (let i = 0; i < 9; i++) add(new THREE.CylinderGeometry(0.2 - i * 0.008, 0.24 - i * 0.008, h / 9 + 0.05, 8), col(i % 2 ? '#8a6038' : '#7a5230'), x + Math.sin(i * 0.3) * 0.12, (i + 0.5) * h / 9, z, g); for (let k = 0; k < 9; k++) { const a = k / 9 * PI * 2, f = add(box(2.2, 0.06, 0.42), col(k % 2 ? '#4f8a3c' : '#61a046'), x + Math.cos(a) * 1.0, h - 0.15, z + Math.sin(a) * 1.0, g); f.rotation.set(0, -a, -0.42); } };
  palm(-3.3, -20, 5.6); palm(3.4, -33, 6.4); palm(-2.8, -55, 7); palm(2.2, -64, 8); palm(-6, -70, 9);
  // pharmacy at the far end
  add(box(7, 3.6, 1), col('#d7e6dc'), 0, 1.8, -60, g); add(box(2.2, 2.3, 0.1), col('#2f7f6a'), 0, 1.15, -59.45, g); sign('صيدلية', 3.6, 0.9, g, 0, 3.05, -59.4, { bg: '#1f8a5a', fg: '#ffffff' });
  // street signs with the handle, placed in a few places only
  sign('\u200E' + E.at + '\u200E', 1.5, 0.42, g, -4.18, 2.2, -9.4, { bg: '#fff1c4', fg: '#7a2a2a' }).rotation.y = PI / 2;
  sign('فرن أبو حيدر', 2.1, 0.6, g, 4.16, 2.75, -4.6, { bg: '#c9461f', fg: '#fff0c8' }).rotation.y = -PI / 2;
  sign('شربت زبيب', 2.0, 0.6, g, -4.16, 2.75, -2.2, { bg: '#14506e', fg: '#ffe08a' }).rotation.y = PI / 2;
  for (const [n, x, z, ry] of [['bench', -3.6, -7, PI / 2], ['box_A', 3.6, -7.6, 0.4], ['box_B', 3.55, -12, 0.2], ['bush', -3.7, -12.5, 0], ['bush', 3.75, -2, 0], ['trash_A', -3.6, -24, 0], ['box_A', -3.6, 1.5, 0.2]]) await kit.put('city', n, g, x, 0, z, n === 'bench' ? 4 : 3.6, ry);
  // carts (modelled in Blender)
  const src = (await new GLTFLoader().loadAsync('models/cart.glb')).scene;
  src.traverse((o) => { if (o.isMesh) { o.material = toon({ color: o.material.color, side: THREE.DoubleSide }); o.castShadow = o.receiveShadow = true; } });
  const cart = (parent) => { const c = src.clone(); parent.add(c); return c; };
  const carts = [0, 1, 2, 3, 4].map(() => cart(g));
  // stone rubble for the frozen man
  const rubble = new THREE.Group(); g.add(rubble); for (let i = 0; i < 14; i++) { const r = add(new THREE.DodecahedronGeometry(0.1 + rnd() * 0.13), col(i % 2 ? '#8d8a93' : '#a5a2ab'), (rnd() - 0.5) * 1.1, 0.08, (rnd() - 0.5) * 0.7, rubble); r.rotation.set(rnd() * 3, rnd() * 3, 0); }
  // cloth banner with the handle, hung across the alley (hidden unless a shot asks for it)
  const banner = new THREE.Group(); g.add(banner); sign('\u200E' + E.at + '\u200E', 3.0, 0.8, banner, 0, 0, 0.03, { bg: '#fff1c4', fg: '#b03a26' }); for (const s of [-1, 1]) add(box(0.05, 0.3, 0.05), col('#5a3a26'), s * 1.35, 0.52, 0, banner, { cast: false }); banner.position.set(0, 4.1, -5.8); banner.visible = false;
  // ball
  const ball = add(new THREE.SphereGeometry(0.22, 18, 12), col('#e2543c'), 0, 0.22, 0, g);
  const ct = counters(g);
  const town = { g, H: { s: {}, ...ct, carts, rubble, ball, banner, doors: doorList }, reset() { ct.hide(); carts.forEach((c) => (c.visible = false)); rubble.visible = false; ball.visible = banner.visible = false; doorList.forEach((d) => (d.g.rotation.y = 0)); }, face: ct.face };

  // ---------- room ----------
  const r = new THREE.Group(); E.scene.add(r); const rc = counters(r);
  for (let i = -8; i <= 8; i++) add(box(0.78, 0.1, 14), col(i % 2 ? '#a8743f' : '#97663a'), i * 0.8, -0.05, -3, r, { cast: false });
  add(box(30, 0.1, 30), col('#6e4a2a'), 0, -0.14, 0, r, { cast: false });
  add(tbox(14, 6, 0.3), toon({ map: M.plaster.map, color: '#9fbfb4' }), 0, 3, -5.2, r); add(box(14, 0.25, 0.1), col('#6a4a34'), 0, 0.12, -5, r);
  for (const s of [-1, 1]) add(tbox(0.3, 6, 12), toon({ map: M.plaster.map, color: '#8fb0a6' }), s * 4.6, 3, 0, r);
  add(box(1.5, 1.5, 0.08), col('#5a3a26'), -1.7, 2.7, -5.02, r); const sky_ = add(box(1.3, 1.3, 0.1), new THREE.MeshBasicMaterial({ color: '#23345e' }), -1.7, 2.7, -5.0, r); add(new THREE.SphereGeometry(0.17, 16, 12), new THREE.MeshBasicMaterial({ color: '#fff3c4' }), -1.45, 2.95, -4.95, r); add(box(0.07, 1.3, 0.14), col('#5a3a26'), -1.7, 2.7, -4.95, r); add(box(1.3, 0.07, 0.14), col('#5a3a26'), -1.7, 2.7, -4.95, r);
  sign('\u200E' + E.at + '\u200E', 1.5, 0.55, r, 1.35, 3.0, -4.95, { bg: '#f6ead0', fg: '#7a3f2a' });
  const bed = new THREE.Group(); r.add(bed); add(box(1.5, 0.45, 2.3), col('#7a5434'), 0, 0.28, 0, bed); add(box(1.4, 0.2, 2.2), col('#f2ead8'), 0, 0.6, 0, bed); add(box(1.45, 0.14, 1.45), col('#b8485a'), 0, 0.72, 0.4, bed); add(box(1.0, 0.2, 0.5), col('#ffffff'), 0, 0.78, -0.75, bed); add(box(1.55, 1.1, 0.12), col('#5a3a26'), 0, 0.75, -1.15, bed);
  await kit.put('furniture', 'rug_rectangle_stripes_A', r, 0, 0.01, -0.6, 1.3, 0); await kit.put('furniture', 'table_small', r, 2.3, 0, -3.6, 0.8, 0); await kit.put('furniture', 'lamp_table', r, 2.3, 0.8, -3.6, 0.8, 0); await kit.put('furniture', 'cabinet_medium_decorated', r, -3.2, 0, -4.4, 0.9, 0); await kit.put('furniture', 'cactus_medium_A', r, 3.6, 0, -4.2, 0.9, 0);
  // cake
  const cake = new THREE.Group(); r.add(cake); add(new THREE.CylinderGeometry(0.3, 0.34, 0.55, 14), col('#7a5434'), 0, 0.28, 0, cake); add(new THREE.CylinderGeometry(0.42, 0.42, 0.22, 24), col('#f6d9c4'), 0, 0.66, 0, cake); add(new THREE.CylinderGeometry(0.44, 0.44, 0.05, 24), col('#e86a8a'), 0, 0.79, 0, cake); const flames = []; for (let i = 0; i < 10; i++) { const a = i / 10 * PI * 2; add(box(0.035, 0.16, 0.035), col(i % 2 ? '#4f9ad0' : '#f0b03a'), Math.cos(a) * 0.3, 0.89, Math.sin(a) * 0.3, cake); flames.push(add(new THREE.SphereGeometry(0.035, 8, 8), new THREE.MeshBasicMaterial({ color: '#ffb52e' }), Math.cos(a) * 0.3, 1.0, Math.sin(a) * 0.3, cake)); }
  const rcart = cart(r);
  const room = { g: r, H: { s: {}, ...rc, bed, cake, flames, cart: rcart }, reset() { rc.hide(); bed.visible = cake.visible = rcart.visible = false; }, face: rc.face };
  return { town, room };
}
