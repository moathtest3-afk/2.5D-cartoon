import * as THREE from './lib/three.module.js';
import * as T from './toon.js';
import * as P from './paint.js';
import * as STORY from './story.js';
import { buildSets } from './sets.js';
await Promise.all([document.fonts.load('900 80px Cairo'), document.fonts.load('80px Lantx')]);

const QP = new URLSearchParams(location.search), W = +(QP.get('w') || 1080), H = +(QP.get('h') || Math.round(W * 16 / 9)); // ?w&h&k: أغلفة بأي قياس (x/cover.mjs)
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true, alpha: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.NoToneMapping;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, W / H, 0.08, 1500);
const rx = (a) => a * Math.PI / 180;

// ---------- materials ----------
const PRO = !!(STORY.CFG && STORY.CFG.pro);
const gradPro = !PRO ? null : (() => { const n = 256, d = new Uint8Array(n * 4); for (let i = 0; i < n; i++) { const x = i / (n - 1), s = Math.min(1, Math.max(0, (x - 0.47) / 0.4)), k = 0.2 + 0.12 * x + 0.68 * s * s * (3 - 2 * s); d.set([k * 255, k * 255, k * 255, 255], i * 4); } const t = new THREE.DataTexture(d, n, 1); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return t; })();
/** smooth ramp instead of hard cel steps (SOFT_INK stories) */
function softGrad(lo) { const n = 64, d = new Uint8Array(n * 4); for (let i = 0; i < n; i++) { const t = i / (n - 1), v = Math.round(lo + (255 - lo) * t * t * (3 - 2 * t)); d.set([v, v, v, 255], i * 4); } const t = new THREE.DataTexture(d, n, 1); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return t; }
const grad = gradPro ? gradPro : STORY.SOFT_INK ? softGrad(118) : (() => { const d = new Uint8Array([90, 90, 90, 255, 255, 255, 255, 255]); const t = new THREE.DataTexture(d, 2, 1); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t; })();
const toon = (opts) => new THREE.MeshToonMaterial({ gradientMap: grad, ...opts });
const texM = (c, rx_ = 1, ry_ = 1, color = '#ffffff') => toon({ map: P.tex(c, rx_, ry_), color });
const M = {
  plank: texM(P.planks(1), 1, 6), beam: texM(P.beam(2), 1, 2), beamDark: texM(P.beam(3, [28, 36, 30]), 1, 2),
  rot: texM(P.rotten(4), 1, 1), rotB: texM(P.rotten(14), 1, 1),
  stone: texM(P.stone(4), 1, 1), stoneMoss: texM(P.mossy(P.stone(4), 5, 1.2), 1, 1),
  grass: texM(P.grass(6), 40, 40), dirt: texM(P.dirt(7), 6, 30), plaster: texM(P.plaster(8), 1, 1), plaster2: texM(P.plaster(18, 28), 1, 1),
  roof: texM(P.roof(9), 2, 2), marble: texM(P.marble(10), 1, 1), marbleTop: toon({ color: '#ece2cf' }),
  trunk: toon({ color: '#6a4a32' }), cypress: toon({ color: '#3f6b36' }), pine: toon({ color: '#5c8a3c' }), bush: toon({ color: '#6c9a42' }),
  hill: toon({ color: '#7aa64c' }), hillFar: toon({ color: '#86ad60' }), mount: toon({ color: '#8fa7b8' }), snow: toon({ color: '#f4f6fa' }),
  iron: toon({ color: '#5c5a57' }), bronze: toon({ color: '#b08a4a' }), wood: toon({ color: '#7a5434' }), door: toon({ color: '#5a3a24' }),
  window: toon({ color: '#2b2430' }), red: toon({ color: '#b8282b' }),
};

// ---------- ink / normal-depth contract ----------
const NOINK = 'noink'; // userData flag: never outlined (cards, fx, water handled specially)
const ndMat = new THREE.ShaderMaterial({
  vertexShader: `varying vec3 vN; varying float vD; void main(){ vN = normalize(normalMatrix*normal); vec4 mv = modelViewMatrix*vec4(position,1.); vD = -mv.z; gl_Position = projectionMatrix*mv; }`,
  fragmentShader: `varying vec3 vN; varying float vD; void main(){ vec3 n = normalize(vN); if(!gl_FrontFacing) n = -n; gl_FragColor = vec4(n*.5+.5, vD); }`,
  side: THREE.DoubleSide,
});
const cardNd = (map) => new THREE.ShaderMaterial({
  uniforms: { map: { value: map } },
  vertexShader: `varying vec2 vUv; varying float vD; void main(){ vUv=uv; vec4 mv = modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }`,
  fragmentShader: `uniform sampler2D map; varying vec2 vUv; varying float vD; void main(){ if(texture2D(map,vUv).a<.5) discard; gl_FragColor=vec4(0.,0.,0.,vD); }`,
  side: THREE.DoubleSide,
});
const waterNd = new THREE.ShaderMaterial({
  vertexShader: `varying float vD; void main(){ vec4 mv = modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }`,
  fragmentShader: `varying float vD; void main(){ gl_FragColor=vec4(.5,1.,.5,vD); }`,
});

// ---------- helpers ----------
const add = (geo, mat, x = 0, y = 0, z = 0, parent = scene, opts = {}) => {
  const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = opts.cast ?? true; m.receiveShadow = true; parent.add(m); return m;
};
const box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
const uvScale = (geo, su, sv) => { const uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * su, uv.getY(i) * sv); return geo; };
/** box with world-scaled UVs per face (texel density 1 tile per `t` metres) */
const tbox = (w, h, d, t = 2) => {
  const g = box(w, h, d), uv = g.attributes.uv;
  const dims = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]];
  for (let f = 0; f < 6; f++) for (let k = 0; k < 4; k++) { const i = f * 4 + k; uv.setXY(i, uv.getX(i) * dims[f][0] / t, uv.getY(i) * dims[f][1] / t); }
  return g;
};

// ---------- sky ----------
const skyU = { top: { value: new THREE.Color() }, hor: { value: new THREE.Color() }, sunDir: { value: new THREE.Vector3() }, sunCol: { value: new THREE.Color() }, sunSize: { value: 0 } };
const sky = new THREE.Mesh(new THREE.SphereGeometry(1200, 32, 16), new THREE.ShaderMaterial({
  uniforms: skyU, side: THREE.BackSide, depthWrite: false, fog: false,
  vertexShader: `varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `uniform vec3 top, hor, sunDir, sunCol; uniform float sunSize; varying vec3 vP;
    void main(){ float h = clamp(vP.y,0.,1.); vec3 c = mix(hor, top, pow(h, .55)); if(vP.y<0.) c = hor;
      float s = dot(normalize(vP), normalize(sunDir)); c += sunCol * (smoothstep(1.-sunSize, 1.-sunSize*.6, s) + .35*pow(max(s,0.), 24.)*step(.001,sunSize));
      gl_FragColor = vec4(c,1.); }`,
}));
sky.userData.sky = true; scene.add(sky);

// ---------- lights ----------
const hemi = new THREE.HemisphereLight('#ffffff', '#ffffff', 1); scene.add(hemi);
const sun = new THREE.DirectionalLight('#ffffff', 2); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.03; sun.shadow.radius = 2;
scene.add(sun); scene.add(sun.target);
scene.fog = new THREE.Fog('#ffffff', 40, 600);

// ---------- world (stage engine) ----------
const world = new THREE.Group(); scene.add(world);
// river
const waterU = { t: { value: 0 }, deep: { value: new THREE.Color('#2f6f8f') }, shal: { value: new THREE.Color('#5fa8bf') }, glint: { value: new THREE.Color('#e9f6ff') } };
const waterMat = new THREE.ShaderMaterial({
  uniforms: { ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog), ...waterU }, fog: true,
  vertexShader: `#include <fog_pars_vertex>
    varying vec3 vW; void main(){ vec4 w = modelMatrix*vec4(position,1.); vW = w.xyz; vec4 mvPosition = viewMatrix*w; gl_Position = projectionMatrix*mvPosition;
    #include <fog_vertex>
    }`,
  fragmentShader: `#include <fog_pars_fragment>
    uniform float t; uniform vec3 deep, shal, glint; varying vec3 vW;
    float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5453); }
    float noise(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hash(i),hash(i+vec2(1,0)),f.x), mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x), f.y); }
    void main(){ vec2 p = vW.xz*vec2(.35,.12) + vec2(0., -t*.25);
      float n = noise(p) * .6 + noise(p*2.3 + 7.) * .4; float edge = smoothstep(10., 17., abs(vW.x));
      vec3 c = mix(deep, shal, .35 + .4*n + .4*edge);
      float streak = smoothstep(.72, .78, noise(vW.xz*vec2(.8,.09) + vec2(0., -t*.6))) * (1.-edge*.5);
      c = mix(c, glint, streak*.75);
      gl_FragColor = vec4(c,1.);
      #include <fog_fragment>
    }`,
});
const water = new THREE.Mesh(new THREE.PlaneGeometry(1600, 1600), waterMat); water.rotation.x = -Math.PI / 2; water.position.y = 0;
water.userData.nd = waterNd; water.receiveShadow = false; scene.add(water); water.visible = false;
const _cols = {}; const col = (c) => _cols[c] || (_cols[c] = toon({ color: c }));
/** Arabic text texture, auto-fitted. lines: string | string[] */
const textTex = (lines, o = {}) => {
  const { w = 1024, h = 512, bg = '#f6f1e4', fg = '#1d1a18', font = 'Cairo', pad = 0.1, border = null, bw = 18, accent = null, radius = 0, draw = null, sizes = null } = o;
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d');
  if (bg) { g.fillStyle = bg; g.fillRect(0, 0, w, h); }
  if (border) { g.strokeStyle = border; g.lineWidth = bw; g.strokeRect(bw / 2, bw / 2, w - bw, h - bw); }
  if (draw) draw(g, w, h);
  const ls = Array.isArray(lines) ? lines : [lines]; g.direction = 'rtl'; g.textAlign = 'center'; g.textBaseline = 'middle';
  const aw = w * (1 - 2 * pad), ah = h * (1 - 2 * pad) * (o.textH ?? 1), lh = ah / ls.length, y0 = (o.textY ?? 0.5) * h - ah / 2;
  ls.forEach((t, i) => { let s = Math.min(lh * 0.8, (sizes && sizes[i]) || 999); g.font = `900 ${s}px ${font}`; const m = g.measureText(t).width; if (m > aw) { s *= aw / m; g.font = `900 ${s}px ${font}`; }
    g.fillStyle = (accent && accent[i]) || fg; g.fillText(t, w / 2, y0 + lh * (i + 0.5)); });
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
};
/** a board with text on its +z face */
const sign = (lines, w, h, parent, x, y, z, o = {}) => {
  const g = new THREE.Group(); g.position.set(x, y, z); parent.add(g);
  const tw = 1024, th = Math.max(128, Math.round(1024 * h / w));
  add(box(w + (o.frame ?? 0.12), h + (o.frame ?? 0.12), o.depth ?? 0.08), col(o.frameCol || '#3a2a20'), 0, 0, 0, g);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshToonMaterial({ gradientMap: grad, map: textTex(lines, { w: tw, h: th, ...o }) }));
  m.position.z = (o.depth ?? 0.08) / 2 + 0.006; m.receiveShadow = true; g.add(m); g.userData.face = m; return g;
};
// اليوزر داخل المشهد: يظهر بس بالأوقات اللي تحددها القصة بـ export const AT = [[من, إلى]] (ثواني). لافتة بيها نص ثاني تبقى بلا يوزر
const ATS = [], isAt = (l) => /muathtest|marbakh0|zero_oxz/.test(l); const atReg = (o) => { ATS.push(o); return o; };
const sign1 = (lines, ...a) => { const L = [].concat(lines), at = L.some(isAt); if (!STORY.AT || !at) return sign(lines, ...a); const rest = L.filter((l) => !isAt(l)); return rest.length ? Object.assign(sign(rest, ...a), { mixAt: 1 }) : atReg(sign(lines, ...a)); };
const E = { atReg, soft: !!STORY.SOFT_INK, THREE, scene, world, add, box, tbox, toon, texM, M, P, col, textTex, sign: sign1, grad, T, cfg: STORY.CFG || {}, at: (STORY.CFG && STORY.CFG.at) || '@muathtest', use: STORY.USE || null };
const rtRefl = new THREE.WebGLRenderTarget(W >> 1, H >> 1, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter });
const reflU = { tRefl: { value: rtRefl.texture }, reflM: { value: new THREE.Matrix4() } }, reflCam = new THREE.PerspectiveCamera();
/** standard material that mirrors the scene. k: strength, blur: mip level, rough: ripple */
E.mirror = (o = {}, k = 0.5, blur = 1.5, rough = 0.01) => { const m = new THREE.MeshStandardMaterial({ roughness: 0.5, metalness: 0, ...o }); m.onBeforeCompile = (sh) => { Object.assign(sh.uniforms, reflU);
  sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nuniform mat4 reflM; varying vec4 vRf; varying vec3 vRw;').replace('#include <project_vertex>', '#include <project_vertex>\nvec4 rw_ = modelMatrix*vec4(transformed,1.); vRw = rw_.xyz; vRf = reflM*rw_;');
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D tRefl; varying vec4 vRf; varying vec3 vRw;').replace('#include <opaque_fragment>', `vec2 ru = vRf.xy/vRf.w; ru += ${rough.toFixed(4)}*vec2(sin(vRw.x*9.+vRw.z*5.), cos(vRw.z*7.-vRw.x*4.)); vec3 rc = vec3(0.); for (int i=0;i<6;i++){ float q = float(i)-2.5; rc += texture2D(tRefl, ru+vec2(0., q*.006*${(1 + blur).toFixed(2)}), ${blur.toFixed(2)}).rgb/6.; }
    vec3 vd = normalize(cameraPosition - vRw); float fr = mix(.35, 1., pow(1.-clamp(vd.y,0.,1.), 2.5)); outgoingLight += min(rc, vec3(2.5))*fr*${k.toFixed(3)};\n#include <opaque_fragment>`); };
  m.customProgramCacheKey = () => 'mir' + k + '_' + blur + '_' + rough; return m; };
const SETS = buildSets(E);
if (E.use && E.use.includes('palace')) Object.assign(SETS, await (await import('./palace.js')).buildPalace(E)); // قصر الهان
if (E.use && E.use.includes('nihon')) Object.assign(SETS, await (await import('./nihon.js')).buildNihon(E)); // الشركة اليابانية
if (E.use && E.use.includes('mil')) Object.assign(SETS, await (await import('./mil.js')).buildMil(E)); // أبو المحل والمليون
for (const n of ['fil', 'qitar', 'wardi', 'shatranj', 'athath', 'dhahab', 'nobel', 'quffaz', 'saqi']) if (E.use && E.use.includes(n)) Object.assign(SETS, await (await import('./' + n + '.js')).build(E)); // الفيل، القطار، الزنزانة، الشطرنج
if (E.use && E.use.includes('sammaa')) E.sammaa = await (await import('./sammaa.js')).buildSammaa(E); // الوحش السمّاع (بلندر)
if (E.use && E.use.includes('street')) SETS.street = await (await import('./street.js')).buildStreet(E); // loaded only when a story asks for it
if (E.use && E.use.includes('hay')) SETS.street = await (await import('./hay.js')).buildHay(E); // حي بغدادي مرتب بنفس مقاسات الشارع، بلا زحمة
if (E.use && E.use.includes('bihal')) await (await import('./bihal.js')).buildBihal(E, SETS); // أغراض ومشهد وادي «بهالمدينة» (بلندر)
if (E.use && E.use.includes('canyon')) Object.assign(SETS, await (await import('./canyon.js')).buildCanyon(E)); // وادي السكة والمحطة
if (E.use && E.use.some((u) => ['cabin', 'terminal', 'flight'].includes(u))) Object.assign(SETS, await (await import('./air.js')).buildAir(E)); // المطار والطيارة
if (E.use && E.use.includes('snowtown')) Object.assign(SETS, await (await import('./snowtown.js')).buildSnowtown(E)); // المدينة الثلجية القديمة
if (E.use && E.use.includes('treeroad')) Object.assign(SETS, await (await import('./treeroad.js')).buildTreeroad(E)); // شارع الشجرة
if (E.use && E.use.includes('amlaq')) SETS.amlaq = await (await import('./amlaq.js')).buildAmlaq(E); // قرية العملاق النايم
if (E.use && E.use.includes('ship')) Object.assign(SETS, await (await import('./ship.js')).buildShip(E)); // سفينة وبحر متحرك
if (E.use && E.use.includes('color')) E.C = await (await import('./color.js')).buildColor(E); // مدينة الألوان ووحش الغيمة
for (const n of ['qaa', 'door', 'crayon']) if (E.use && E.use.includes(n)) Object.assign(SETS, await (await import('./' + n + '.js')).build(E, SETS)); // البحر اللي ينسحب
if (E.use && E.use.includes('ground')) Object.assign(SETS, await (await import('./ground.js')).buildGround(E));
if (E.use && E.use.includes('robo')) Object.assign(SETS, await (await import('./robo.js')).buildRobo(E));
if (E.use && E.use.includes('food')) Object.assign(SETS, await (await import('./food.js')).buildFood(E));
if (E.use && E.use.includes('house')) Object.assign(SETS, await (await import('./house.js')).buildHouse(E));
if (E.use && E.use.includes('town')) Object.assign(SETS, await (await import('./town.js')).buildTown(E));
for (const k in SETS) world.add(SETS[k].g);
// ---------- cards ----------
const KQ = +(QP.get('k') || 1), CW = 1200 * KQ, CH = 2000 * KQ, CM = 2.25; // canvas px, card height in metres (design 600x1000 -> 2.25 m)
const cardGeo = new THREE.PlaneGeometry(CM * 0.6, CM); cardGeo.translate(0, CM / 2 - CM * 0.025, 0);
const blobTex = P.tex(P.radial('20,14,30', 0.6));
class Card {
  constructor(scale = 1) {
    [this.c, this.g] = (() => { const c = document.createElement('canvas'); c.width = CW; c.height = CH; return [c, c.getContext('2d')]; })();
    this.t = new THREE.CanvasTexture(this.c); this.t.colorSpace = THREE.SRGBColorSpace; this.t.anisotropy = 4;
    this.mat = new THREE.MeshBasicMaterial({ map: this.t, transparent: true, alphaTest: 0.02, side: THREE.DoubleSide, fog: true });
    this.mesh = new THREE.Mesh(cardGeo, this.mat); this.mesh.userData.nd = cardNd(this.t); this.mesh.castShadow = true;
    this.mesh.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: this.t, alphaTest: 0.5 });
    this.blob = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false, fog: true }));
    this.blob.rotation.x = -Math.PI / 2; this.blob.userData.ndSkip = true; this.blob.renderOrder = 1;
    scene.add(this.mesh); scene.add(this.blob); this.key = ''; this.mesh.visible = this.blob.visible = false;
  }
  draw(key, fn) {
    if (key === this.key) return; this.key = key;
    const g = this.g; g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, CW, CH); g.setTransform(CW / 600, 0, 0, CH / 1000, 0, 0);
    const p = new T.Pen(g); fn(p); this.t.needsUpdate = true;
  }
}
const cards = []; const getCard = (i) => cards[i] || (cards[i] = new Card());

// ---------- render targets & post ----------
const rtColor = new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType });
const rtNd = new THREE.WebGLRenderTarget(W, H, { type: STORY.FINE_INK ? THREE.FloatType : THREE.HalfFloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter });
const rtInk = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType });
const fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), fsGeo = new THREE.PlaneGeometry(2, 2);
const fs = (mat) => { const s = new THREE.Scene(); s.add(new THREE.Mesh(fsGeo, mat)); return s; };
const inkU = { col: { value: rtColor.texture }, nd: { value: rtNd.texture }, res: { value: new THREE.Vector2(W, H) }, px: { value: 1.6 }, fogCol: { value: new THREE.Color() },
  sat: { value: 1.08 }, lift: { value: new THREE.Color(0, 0, 0) }, gain: { value: new THREE.Color(1, 1, 1) }, vig: { value: 0.22 }, flash: { value: 0 }, inkA: { value: 140 }, inkB: { value: 520 }, soft: { value: STORY.SOFT_INK ? 1 : 0 } };
const inkScene = fs(new THREE.ShaderMaterial({ uniforms: inkU, vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
  fragmentShader: `uniform sampler2D col, nd; uniform vec2 res; uniform float px, sat, vig, flash, inkA, inkB, soft; uniform vec3 fogCol, lift, gain; varying vec2 vUv;
  float edgeAt(vec2 uv, float r){
    vec4 c = texture2D(nd, uv); if (dot(c.rgb,c.rgb) < .01) return 0.; float d = c.a; vec3 n = c.rgb*2.-1.;
    float e = 0.; float rr = r * clamp(7./d, .62, 1.25);
    for (int i=0;i<8;i++){ float a = float(i)*.392699; float k = mod(float(i), 2.) > .5 ? .5 : 1.;
      vec2 o = vec2(cos(a), sin(a))*rr*k/res; vec4 s1 = texture2D(nd, uv+o), s2 = texture2D(nd, uv-o);
      bool c1 = dot(s1.rgb,s1.rgb) < .01, c2 = dot(s2.rgb,s2.rgb) < .01; float d1 = s1.a, d2 = s2.a;
      bool k1 = c1 && d1 > 0., k2 = c2 && d2 > 0.;                       // character cards: never outlined by the world ink
      if (c1 && !k1) d1 = 1e4; if (c2 && !k2) d2 = 1e4;                  // sky
      bool planar = !c1 && !c2 && abs(1./d1 + 1./d2 - 2./d) * d < .004;  // same flat surface seen at a grazing angle: not an edge
      if (!planar) { if (!k1) e = max(e, smoothstep(.006, .02, (d1 - d)/d)); if (!k2) e = max(e, smoothstep(.006, .02, (d2 - d)/d)); }
      if (!c1 && abs(d1-d)/d < .06) e = max(e, smoothstep(.88, .72, dot(n, s1.rgb*2.-1.)) * .9);
      if (!c2 && abs(d2-d)/d < .06) e = max(e, smoothstep(.88, .72, dot(n, s2.rgb*2.-1.)) * .9);
    }
    return e * (1. - smoothstep(inkA, inkB, d)*.8);
  }
  void main(){
    vec3 c = texture2D(col, vUv).rgb;
    float e = edgeAt(vUv, px);
    c = mix(c, mix(vec3(.012,.01,.014), c*c*vec3(.42,.30,.26), soft), e*(1.-.22*soft));
    if (flash < -0.5) c = vec3(e);
    float l = dot(c, vec3(.299,.587,.114)); c = mix(vec3(l), c, sat);
    c = c*gain + lift;
    vec2 q = vUv-.5; c *= 1. - vig*dot(q*vec2(1.,.75), q*vec2(1.,.75))*2.2;
    c = mix(c, vec3(1.), flash);
    gl_FragColor = vec4(c,1.); }` }));
// ---------- bloom (L.bloom) and planar reflections (SETS[k].refl = [meshes]) ----------
const rtS = [0, 1, 2, 3].map((i) => new THREE.WebGLRenderTarget(W >> (i < 2 ? 2 : 4), H >> (i < 2 ? 2 : 4), { type: THREE.HalfFloatType }));
const brU = { src: { value: rtColor.texture }, th: { value: 1.02 } };
const brScene = fs(new THREE.ShaderMaterial({ uniforms: brU, vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
  fragmentShader: `uniform sampler2D src; uniform float th; varying vec2 vUv; void main(){ vec3 c = min(texture2D(src, vUv).rgb, vec3(6.)); float l = max(c.r, max(c.g, c.b)); gl_FragColor = vec4(c*smoothstep(th, th+.35, l), 1.); }` }));
const blU = { src: { value: null }, dir: { value: new THREE.Vector2() } };
const blScene = fs(new THREE.ShaderMaterial({ uniforms: blU, vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
  fragmentShader: `uniform sampler2D src; uniform vec2 dir; varying vec2 vUv; void main(){ vec3 a = vec3(0.); float w = 0.; for (int i=-6;i<=6;i++){ float k = exp(-float(i*i)/14.); a += texture2D(src, vUv+dir*float(i)).rgb*k; w += k; } gl_FragColor = vec4(a/w, 1.); }` }));
const bloomPass = () => { const go = (sc, t) => { renderer.setRenderTarget(t); renderer.render(sc, fsCam); }, bl = (a, b, k) => { for (let i = 0; i < k; i++) { blU.src.value = a.texture; blU.dir.value.set(1.2 / a.width, 0); go(blScene, b); blU.src.value = b.texture; blU.dir.value.set(0, 1.2 / a.height); go(blScene, a); } };
  go(brScene, rtS[0]); bl(rtS[0], rtS[1], 1); blU.src.value = rtS[0].texture; blU.dir.value.set(0, 0); go(blScene, rtS[2]); bl(rtS[2], rtS[3], 2); };
const reflPass = (list, look) => { reflCam.copy(camera, false); const p = camera.position; reflCam.position.set(p.x, -p.y, p.z); reflCam.up.set(camera.up.x, -camera.up.y, camera.up.z); reflCam.lookAt(look[0], -look[1], look[2]); reflCam.updateMatrixWorld(); reflCam.projectionMatrix.copy(camera.projectionMatrix);
  reflU.reflM.value.set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1).multiply(reflCam.projectionMatrix).multiply(reflCam.matrixWorldInverse);
  list.forEach((m) => { m.visible = false; }); renderer.clippingPlanes = [new THREE.Plane(new THREE.Vector3(0, 1, 0), -0.01)]; renderer.setRenderTarget(rtRefl); renderer.setClearColor(0x000000, 1); renderer.clear(); renderer.render(scene, reflCam); renderer.clippingPlanes = []; list.forEach((m) => { m.visible = true; }); };
const dofU = { blm: { value: rtS[0].texture }, blm2: { value: rtS[2].texture }, bk: { value: 0 }, src: { value: rtInk.texture }, nd: { value: rtNd.texture }, res: { value: new THREE.Vector2(W, H) }, focus: { value: 5 }, cinf: { value: 0 }, near: { value: 1 } };
const dofScene = fs(new THREE.ShaderMaterial({ uniforms: dofU, vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
  fragmentShader: `uniform sampler2D src, nd, blm, blm2; uniform vec2 res; uniform float focus, cinf, near, bk; varying vec2 vUv;
  vec3 fin(vec3 c){ if (bk <= 0.) return c; c += (texture2D(blm, vUv).rgb*.55 + texture2D(blm2, vUv).rgb*.9)*bk; vec3 k = max(c-.8, 0.); return min(c, .8) + .2*(1.-exp(-k/.2)); }
  float coc(vec2 uv){ float d = texture2D(nd, uv).a; if (d <= 0.) d = 2000.; float k = 1. - focus/d; return k > 0. ? cinf*k : min(-k*cinf*near, cinf*1.4); }
  void main(){
    float c0 = coc(vUv);
    if (cinf < .5 || c0 < .6) { gl_FragColor = linearToOutputTexel(vec4(fin(texture2D(src, vUv).rgb), 1.)); return; }
    vec3 acc = vec3(0.); float wsum = 0.;
    for (int i=0;i<16;i++){ float fi = float(i); float r = sqrt((fi+.5)/16.); float a = fi*2.39996;
      vec2 o = vec2(cos(a), sin(a))*r*c0/res; float cs = coc(vUv+o);
      float w = smoothstep(r*c0-1.5, r*c0+.5, cs + .5);
      acc += texture2D(src, vUv+o).rgb*w; wsum += w; }
    gl_FragColor = linearToOutputTexel(vec4(fin(acc/max(wsum,1e-3)), 1.)); }` }));
// final copy with sRGB handled by the renderer output (we render to screen with linear->sRGB in the shader chunk)
dofScene.children[0].material.toneMapped = false;

const pro = PRO ? (await import('./pro.js')).makePro({ THREE, renderer, W, H, rtColor, rtNd, fs, fsCam }) : null;
const tmpV = new THREE.Vector3();
function applyLight(L, f) {
  hemi.color.set(L.sky); hemi.groundColor.set(L.ground); hemi.intensity = L.hemi * (PRO ? 0.82 : 1);
  sun.color.set(L.sun); sun.intensity = L.sunI * (PRO ? 1.06 : 1);
  scene.fog.color.set(L.fog); scene.fog.near = L.fogNear; scene.fog.far = L.fogFar;
  skyU.top.value.set(L.skyTop); skyU.hor.value.set(L.skyHor); skyU.sunCol.value.set(L.sunDisc || '#000'); skyU.sunSize.value = L.sunSize || 0;
  inkU.sat.value = L.sat; inkU.inkA.value = L.inkNear ?? 140; inkU.inkB.value = L.inkFar ?? 520; inkU.gain.value.set(L.gain || '#ffffff'); inkU.lift.value.set(L.lift || '#000000');
  waterU.deep.value.set(L.waterDeep); waterU.shal.value.set(L.waterShal); waterU.glint.value.set(L.glint);
}
function placeSun(L, focus) {
  // sun direction from azimuth/elevation in world space
  const az = rx(L.az), el = rx(L.el); tmpV.set(Math.cos(el) * Math.cos(az), Math.sin(el), Math.cos(el) * Math.sin(az));
  skyU.sunDir.value.copy(tmpV);
  sun.position.copy(focus).addScaledVector(tmpV, 80); sun.target.position.copy(focus);
  const ext = L.shadowExt || 30, sc = sun.shadow.camera; sc.left = -ext; sc.right = ext; sc.top = ext; sc.bottom = -ext; sc.near = 1; sc.far = 200; sc.updateProjectionMatrix();
}

let LNOW = {};
function drawActors(list, cam) {
  cards.forEach((c) => { c.mesh.visible = c.blob.visible = false; });
  list.forEach((a, i) => {
    const c = getCard(i);
    c.draw(a.key, a.draw);
    c.mesh.visible = true; c.mesh.position.set(a.x, a.y, a.z);
    const s = a.s || 1; c.mesh.scale.set(s * (a.flip ? -1 : 1), s, s);
    c.mesh.rotation.set(0, Math.atan2(cam.position.x - a.x, cam.position.z - a.z) + (a.yaw || 0), a.roll || 0);
    if (a.rot) c.mesh.rotation.set(...a.rot); // lying flat, or any fixed direction
    c.mat.color.set(a.tint || (PRO && LNOW.cardTint) || '#ffffff'); c.mat.opacity = a.alpha ?? 1;
    c.mesh.castShadow = a.shadow !== false; c.mesh.renderOrder = a.order || 2;
    if (a.blob !== false) { c.blob.visible = true; c.blob.position.set(a.x, (a.ground ?? 0) + 0.02, a.z); c.blob.scale.set(0.95 * s, 0.6 * s, 1); }
  });
}
const swapForNd = (on) => {
  scene.traverse((o) => {
    if (!o.isMesh && !o.isLine) return;
    if (on) {
      o.userData.mat0 = o.material;
      if (o.userData.ndSkip) { o.userData.vis0 = o.visible; o.visible = false; return; }
      if (o === sky || o.userData.sky) { o.userData.vis0 = o.visible; o.visible = false; return; }
      o.material = o.userData.nd || ndMat;
    } else { o.material = o.userData.mat0; if (o.userData.vis0 !== undefined) { o.visible = o.userData.vis0; delete o.userData.vis0; } }
  });
};
window.bitsIn = (f) => { window._bits = false; window._sceneOnly = true; window.renderFrame(f); window._sceneOnly = false; return window._bits ? 1 : 0; };
window.signIn = (f) => { window._sceneOnly = window._atAll = true; window.renderFrame(f); window._sceneOnly = window._atAll = false; scene.updateMatrixWorld(true); const v = new THREE.Vector3(); let r = 0; scene.traverseVisible((o) => { if (!ATS.includes(o) && !o.mixAt) return; v.setFromMatrixPosition(o.matrixWorld).project(camera); if (v.z < 1 && Math.abs(v.x) < 1.9 && Math.abs(v.y) < 1.35) r = o.mixAt ? 2 : Math.max(r, 1); }); return r; };
// طبقة وحش مرندرة ببلندر: CFG.mon = { dir, off } صورة شفافة لكل فريم بنفس الكاميرا، على لوح بعمق الوحش. المجسم القديم يبقى للظل بس
const LAY = { f: -1, dead: new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false }), m: null, miss: new Set() };
window.prep = async (f) => { const c = STORY.CFG && STORY.CFG.mon; if (!c) return; LAY.f = -1; if (LAY.m) LAY.m.visible = false; if (!c.has.some(([a, b]) => f >= a && f <= b)) return; const im = new Image(); im.src = `${c.dir}/f${String(f).padStart(5, '0')}.png`; try { await im.decode(); } catch { return; }
  if (!LAY.m) { const t = LAY.t = new THREE.Texture(im); t.colorSpace = THREE.SRGBColorSpace; t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; LAY.m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, alphaTest: .01 })); LAY.m.frustumCulled = false; LAY.m.renderOrder = c.order || 0; if (c.fade) LAY.m.material.onBeforeCompile = (h) => { h.vertexShader = h.vertexShader.replace('void main() {', 'varying float wY; void main() { wY = (modelMatrix * vec4(position, 1.)).y;'); h.fragmentShader = h.fragmentShader.replace('void main() {', 'varying float wY; void main() {').replace('#include <alphatest_fragment>', `diffuseColor.a *= smoothstep(0., ${c.fade.toFixed(2)}, wY);\n#include <alphatest_fragment>`); }; LAY.m.userData.nd = new THREE.ShaderMaterial({ uniforms: { t: { value: t } }, vertexShader: `varying float vD; varying vec2 u; void main(){ u=uv; vec4 mv=modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }`, fragmentShader: `uniform sampler2D t; varying float vD; varying vec2 u; void main(){ if(texture2D(t,u).a<.5) discard; gl_FragColor=vec4(0.,0.,0.,vD); }` }); scene.add(LAY.m); }
  LAY.t.dispose(); LAY.t.image = im; LAY.t.needsUpdate = true; LAY.f = f; };
const layer = (f) => { if (!LAY.m) return; LAY.m.visible = false; if (LAY.f !== f || !window._mon) return; const G = window._monG; const keep = new Set(); if (window._monKeep) window._monKeep.traverse((o) => keep.add(o)); LAY.old = []; G.traverse((o) => { if ((o.isMesh || o.isSprite) && !keep.has(o)) { LAY.old.push([o, o.material, o.userData.nd, o.userData.ndSkip]); o.material = LAY.dead; o.userData.nd = LAY.dead; o.userData.ndSkip = true; } });
  G.updateWorldMatrix(true, false); const p = new THREE.Vector3().setFromMatrixPosition(G.matrixWorld), d0 = new THREE.Vector3(); camera.getWorldDirection(d0); const o = window._mon, d = Math.max(.3, p.sub(camera.position).dot(d0) - (STORY.CFG.mon.off || 0) * (o.s || 1)), h = 2 * d * Math.tan(camera.fov * Math.PI / 360); LAY.m.visible = true; LAY.m.position.copy(camera.position).addScaledVector(d0, d); LAY.m.quaternion.copy(camera.quaternion); LAY.m.scale.set(h * camera.aspect, h, 1); };
window.monIn = (f) => { window._mon = null; window._sceneOnly = true; window.renderFrame(f); window._sceneOnly = false; if (!window._mon) return null; camera.updateMatrixWorld(); return { o: window._mon, m: Array.from(camera.matrixWorld.elements), fov: camera.fov, a: STORY.shotAt(f).a }; };
window.renderFrame = (f) => {
  window._mon = null; for (const [o, m, nd, sk] of LAY.old || []) { o.material = m; o.userData.nd = nd; o.userData.ndSkip = sk; } LAY.old = null;
  const S = STORY.shotAt(f), L = STORY.lightFor(S, f), C = STORY.camAt(f);
  LNOW = L; applyLight(L, f);
  for (const k in SETS) SETS[k].g.visible = k === S.set;
  water.visible = !!SETS[S.set].water; waterU.t.value = f / 30;
  camera.position.set(...C.pos); camera.up.set(0, 1, 0); camera.lookAt(...C.look); camera.rotateZ(rx(C.roll || 0));
  camera.fov = C.fov; camera.updateProjectionMatrix(); camera.updateMatrixWorld();
  if (STORY.CFG && SETS[S.set].reset) SETS[S.set].reset();
  if (STORY.CFG) for (const id in SETS[S.set].H.s) SETS[S.set].H.s[id].visible = false;
  for (const o of ATS) if (o.userData.atV !== undefined) o.visible = o.userData.atV;
  STORY.animate(f, SETS, E);
  if (STORY.AT && !window._atAll) { const on = STORY.AT.some(([a, b]) => f / 24 >= a - 1e-6 && f / 24 < b - 1e-6); for (const o of ATS) { o.userData.atV = o.visible; if (!on) o.visible = false; } }
  { const Cs = PRO ? STORY.camAt((S.a + S.b) >> 1) : C; placeSun(L, new THREE.Vector3(...(Cs.shadowAt || Cs.look))); } // برو: الظل ثابت طول اللقطة حتى ما يرجف
  drawActors(STORY.actorsAt(f, T), camera);
  layer(f);
  if (SETS[S.set].face) SETS[S.set].face(camera); // halos turn to the camera
  sky.position.copy(camera.position);
  if (window._sceneOnly) return true;
  const D = STORY.dofAt(f);
  if (SETS[S.set].refl) reflPass(SETS[S.set].refl, C.look);
  // pass A: colour
  renderer.setRenderTarget(rtColor); renderer.setClearColor(0x000000, 1); renderer.clear(); renderer.render(scene, camera);
  // pass B: normal + depth
  const fog = scene.fog; scene.fog = null; const sm = renderer.shadowMap.enabled; renderer.shadowMap.enabled = false; renderer.shadowMap.autoUpdate = false;
  swapForNd(true); renderer.setRenderTarget(rtNd); renderer.setClearColor(0x000000, 0); renderer.clear(); renderer.render(scene, camera); swapForNd(false);
  scene.fog = fog; renderer.shadowMap.enabled = sm; renderer.shadowMap.autoUpdate = true;
  if (window.DEBUG_ND) { const dm = new THREE.MeshBasicMaterial({ map: rtNd.texture }); const ds = fs(dm); renderer.setRenderTarget(null); renderer.render(ds, fsCam); return true; }
  if (PRO) { pro.render(L, camera, sun, f, C.flash || 0); dofU.src.value = pro.out.texture; }
  else {
  // ink + grade
  inkU.px.value = (STORY.SOFT_INK ? 1.7 : 2.5) * (QP.get('h') ? Math.min(W, H) / 1080 : 1); inkU.flash.value = window.DEBUG_E ? -1 : (C.flash || 0); inkU.vig.value = L.vig ?? 0.22;
  renderer.setRenderTarget(rtInk); renderer.render(inkScene, fsCam);
  }
  dofU.bk.value = PRO ? 0 : L.bloom || 0; if (L.bloom && !PRO) { brU.th.value = L.bloomTh ?? 1.02; bloomPass(); }
  // lens
  dofU.focus.value = D.focus; dofU.cinf.value = D.cinf * (QP.get('h') ? Math.min(W, H) / 1080 : 1); dofU.near.value = D.near ?? 1;
  renderer.setRenderTarget(null); renderer.render(dofScene, fsCam);
  return true;
};
// ---------- جسر بلندر: حالة الفريم كاملة (x/export.mjs + x/blender/bridge.py) ----------
const _ids = new WeakMap(); let _n = 0; const idOf = (o, k) => { if (!_ids.has(o)) _ids.set(o, k + _n++); return _ids.get(o); };
const _reg = {}; const b64 = (a) => { const u = new Uint8Array(a.buffer, a.byteOffset, a.byteLength); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); };
window.exportFrame = (f) => {
  window._sceneOnly = true; window.renderFrame(f); window._sceneOnly = false; scene.updateMatrixWorld(true); const S = STORY.shotAt(f), L = STORY.lightFor(S, f), D = STORY.dofAt(f), objs = [], lights = [];
  const tx = (t) => { if (!t || !t.image) return null; const k = idOf(t, 't'); _reg[k] = t; return [k, t.repeat.x, t.repeat.y, t.offset.x, t.offset.y]; };
  scene.traverseVisible((o) => {
    if (o.isPointLight) { const p = new THREE.Vector3().setFromMatrixPosition(o.matrixWorld); lights.push([p.toArray(), o.color.toArray(), o.intensity]); return; }
    if (!o.isMesh || o === sky || o === water || o.userData.sky) return; const m = o.material; if (o.userData.ndSkip && m.map === blobTex) return; if (m.isShaderMaterial) return;
    const g = o.geometry, gk = idOf(g, 'g'); _reg[gk] = g; const card = cards.findIndex((c) => c.mesh === o);
    objs.push({ id: idOf(o, 'o'), g: gk, m: Array.from(o.matrixWorld.elements), mat: card >= 0 ? null : idOf(m, 'm'), c: m.color.toArray(), basic: !!m.isMeshBasicMaterial, a: m.transparent ? m.opacity : 1, map: card >= 0 ? null : tx(m.map), card: card >= 0 ? cards[card].key : null, ci: card, cast: o.castShadow, dr: Number.isFinite(g.drawRange.count) ? g.drawRange.count : -1 });
  });
  return { f, set: S.set, water: !!SETS[S.set].water, fov: camera.fov, cam: Array.from(camera.matrixWorld.elements), focus: D.focus, cinf: D.cinf, L, lights, objs };
};
window.exportGeo = (k) => { const g = _reg[k], p = g.attributes.position, q = (a) => { if (!a) return null; if (!a.isInterleavedBufferAttribute && a.array instanceof Float32Array) return b64(a.array); const r = new Float32Array(a.count * a.itemSize); for (let i = 0; i < a.count; i++) for (let j = 0; j < a.itemSize; j++) r[i * a.itemSize + j] = a.getComponent(i, j); return b64(r); };
  return { p: q(p), n: q(g.attributes.normal), uv: q(g.attributes.uv), i: g.index ? b64(new Uint32Array(g.index.array)) : null }; };
window.exportTex = (k) => { const t = _reg[k], im = t.image; let c = im; if (!im.toDataURL) { c = document.createElement('canvas'); c.width = im.width; c.height = im.height; if (im.data) return null; c.getContext('2d').drawImage(im, 0, 0); } return c.toDataURL('image/png'); };
window.exportCard = (ci) => cards[ci].c.toDataURL('image/png');
// طبقة الشخصيات والعدّادات وحدها بشفافية (تنحط فوگ رندر بلندر حتى تبقى حادة)
const depthOnly = new THREE.MeshBasicMaterial({ colorWrite: false, side: THREE.DoubleSide }); let _uz = null;
window.renderCards = (f) => {
  window._sceneOnly = true; window.renderFrame(f); window._sceneOnly = false; scene.updateMatrixWorld(true); const sw = [];
  scene.traverse((o) => { if (!o.isMesh) return; const m = o.material, isCard = cards.some((c) => c.mesh === o), num = m.isMeshBasicMaterial && m.map && m.map !== blobTex; if (isCard || num) return; sw.push([o, m, o.visible]); if (o === sky || o.userData.sky || o === water || m.transparent) o.visible = false; else o.material = depthOnly; });
  renderer.setRenderTarget(rtColor); renderer.setClearColor(0x000000, 0); renderer.clear(); const sm = renderer.shadowMap.enabled; renderer.shadowMap.enabled = false; renderer.render(scene, camera); renderer.shadowMap.enabled = sm; for (const [o, m, v] of sw) { o.material = m; o.visible = v; }
  _uz = _uz || fs(new THREE.ShaderMaterial({ uniforms: { src: { value: rtColor.texture } }, blending: THREE.NoBlending, vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`, fragmentShader: `uniform sampler2D src; varying vec2 vUv; void main(){ vec4 c=texture2D(src,vUv); float a=clamp(c.a,0.,1.); vec3 k=a>0.?c.rgb/a:vec3(0.); gl_FragColor=vec4(linearToOutputTexel(vec4(k,1.)).rgb*a,a); }` }));
  renderer.setRenderTarget(null); renderer.setClearColor(0x000000, 0); renderer.clear(); renderer.render(_uz, fsCam); return true;
};
window.TOTAL = STORY.TOTAL;
window.ready = true;
