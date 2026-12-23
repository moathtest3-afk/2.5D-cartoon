// الوحش السمّاع: مجسم ببلندر (bihalmadina/blender/sammaa.py) داخل المحرّك. USE: ['street', 'sammaa'] وبعدها بـ animate(f, SETS, E): E.sammaa.pose({...})
// pose: { x, y, z, h: اتجاه بالدرجات, s: الحجم, breath, jaw 0..1, head: [فوق/تحت, يمين/يسار, ميل] بالدرجات, ear: [يسار, يمين] -1 مطوية .. 1 منتصبة, armL/armR: [قدّام, برّا], foreL/foreR: ثنية الكوع, legL/legR, lean, tail, squash }
import { GLTFLoader } from './lib/GLTFLoader.js';
export async function buildSammaa(E) {
  const { THREE, scene } = E, D = Math.PI / 180, g = new THREE.Group(), body = new THREE.Group(), N = {}, R0 = {};
  const c = document.createElement('canvas'); c.width = 512; c.height = 256; const e = c.getContext('2d'), gr = e.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, '#5a74c8'); gr.addColorStop(.5, '#2c3768'); gr.addColorStop(1, '#0c0e20'); e.fillStyle = gr; e.fillRect(0, 0, 512, 256);
  const soft = (x, y, rx, ry, col) => { e.save(); e.translate(x, y); e.scale(rx, ry); const q = e.createRadialGradient(0, 0, 0, 0, 0, 1); q.addColorStop(0, col); q.addColorStop(.5, col); q.addColorStop(1, 'rgba(0,0,0,0)'); e.fillStyle = q; e.fillRect(-1, -1, 2, 2); e.restore(); };
  soft(90, 70, 46, 44, '#eaf1ff'); soft(300, 90, 26, 60, '#ffcf96'); soft(430, 60, 60, 24, '#c9d6ff'); const env = new THREE.CanvasTexture(c); env.mapping = THREE.EquirectangularReflectionMapping; env.colorSpace = THREE.SRGBColorSpace;
  const nd = new THREE.ShaderMaterial({ side: THREE.DoubleSide, vertexShader: 'varying float vD; void main(){ vec4 mv = modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }', fragmentShader: 'varying float vD; void main(){ gl_FragColor=vec4(0.,0.,0.,vD); }' });
  const gl = await new GLTFLoader().loadAsync('./models/sammaa.glb'), all = []; gl.scene.traverse((o) => all.push(o));
  // render cost: fur is half a million small faces, so it gets a cheap material, casts no shadow of its own (the skin under it does) and is drawn after a depth-only copy so hidden locks are never shaded
  const furM = new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide, emissive: '#1a1640', emissiveIntensity: .35 }), pre = new THREE.MeshBasicMaterial({ colorWrite: false, side: THREE.DoubleSide });
  furM.depthFunc = THREE.LessEqualDepth;
  for (const o of [...all]) if (o.isMesh && o.material.name === 'fur') { o.material = furM; o.userData.fur = true; }
  for (const o of all) { if (o.isMesh) { o.castShadow = !o.userData.fur; o.receiveShadow = !o.userData.fur; if (!o.userData.fur) { o.material.envMap = env; o.material.envMapIntensity = { fur: .55, skin: .7, wet: 1.5, bone: 1.0, claw: 1.4 }[o.material.name] ?? .7; o.material.side = THREE.DoubleSide; } o.userData.nd = nd; } if (['body', 'head', 'jaw', 'tail'].includes(o.name) || /^(ear|arm|fore|leg)[LR]$/.test(o.name)) { N[o.name] = o; R0[o.name] = o.rotation.clone(); } }
  body.add(gl.scene); g.add(body); scene.add(g); g.visible = false;
  const spot = (col, I) => { const l = new THREE.SpotLight(col, I, 0, .7, .8, 0); g.add(l, l.target); return l; }, key = spot('#ffe3bd', 1.7), rim = spot('#7fa4ff', 4.2), rim2 = spot('#c98bff', 2.2);
  key.position.set(-2.4, 4.6, 5.5); rim.position.set(3.4, 5.2, -3.6); rim2.position.set(-3.8, 3.4, -2.6); for (const l of [key, rim, rim2]) l.target.position.set(0, 1.9, 0);
  const rot = (n, x, y, z) => { const o = N[n], r = R0[n]; o.rotation.set(r.x + x * D, r.y + y * D, r.z + z * D); };
  const api = { g, N, lights: { key, rim, rim2 }, hide: () => { g.visible = false; }, pose: (o = {}) => { g.visible = true; const s = o.s ?? 1.4, q = o.squash ?? 0; g.position.set(o.x ?? 0, o.y ?? 0, o.z ?? 0); g.rotation.set(0, (o.h ?? 0) * D, 0); g.scale.set(s, s, s); body.scale.set(1 + q * .6, 1 - q, 1 + q * .6); body.rotation.set((o.lean ?? 0) * D, 0, (o.roll ?? 0) * D);
    const b = o.breath ?? 0; N.body.scale.set(1 + .018 * b, 1 + .010 * b, 1 + .030 * b); const h = o.head ?? [0, 0, 0]; rot('head', h[0], h[1], h[2]); rot('jaw', 34 * (o.jaw ?? 0), 0, 0);
    const er = o.ear ?? [0, 0]; rot('earL', -10 * er[0], -16 * (1 - er[0]) * .5, 24 - 24 * er[0]); rot('earR', -10 * er[1], 16 * (1 - er[1]) * .5, -24 + 24 * er[1]);
    for (const [k, sg] of [['L', -1], ['R', 1]]) { const a = o['arm' + k] ?? [0, 0]; rot('arm' + k, -a[0], (a[2] ?? 0) * sg, sg * a[1]); const f = o['fore' + k] ?? 0; rot('fore' + k, -(Array.isArray(f) ? f[0] : f), 0, Array.isArray(f) ? sg * f[1] : 0); rot('leg' + k, -(o['leg' + k] ?? 0), 0, 0); } rot('tail', 0, 26 * (o.tail ?? 0), 0); } };
  return api;
}
