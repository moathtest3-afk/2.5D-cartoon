// Cinematic set + flat 2D characters.
// The set is the cinematic project's own meshes, painted by projecting its own Blender renders ("plates") back onto them,
// so the camera flies through real depth while nothing is re-rendered in Blender. Between two plates the picture is blended,
// each surface taking it from the plate that really sees it. Ink lines come from depth and normals. Characters are cards in the same space.
import * as T from '/kit/engine/web/lib/three.module.js';
import { rick } from '/kit/characters/rick.js';
const J = await (await fetch('/shot/shot.json')).json(), cams = await (await fetch('/shot/web/cams.json')).json();
const q = new URLSearchParams(location.search), SS = +(q.get('ss') ?? 1.5), N = J.frames, FPS = J.fps, OW = 1080, OH = Math.round(1080 / J.aspect / 2) * 2, W = Math.round(OW * SS), H = Math.round(OH * SS);
const G = { z0: -.4, z1: .16, xmax: 1e9, ...J.ground }, INK = { strength: 1, near: 12, far: 330, color: [.125, .085, .12], ...J.ink }, SKY = (J.sky_distance ?? 5000) * .9;
const cv = document.getElementById('c'), R = new T.WebGLRenderer({ canvas: cv, antialias: false, preserveDrawingBuffer: true });
R.setPixelRatio(1); R.setSize(W, H, false); R.autoClear = false; R.outputColorSpace = T.LinearSRGBColorSpace;
const bin = async (u, C) => new C(await (await fetch(u)).arrayBuffer());
const tex = async (u) => { const t = await new T.TextureLoader().loadAsync(u); t.colorSpace = T.NoColorSpace; t.generateMipmaps = true; t.minFilter = T.LinearMipmapLinearFilter; t.anisotropy = 8; return t; };
const setM = (c, m) => { c.matrix.set(...m.flat()); c.matrix.decompose(c.position, c.quaternion, c.scale); c.matrixWorld.copy(c.matrix); c.matrixWorldInverse.copy(c.matrix).invert(); };
const mkCam = (lens, m) => { const long = 36 / lens, v = J.aspect < 1 ? long : long / J.aspect, c = new T.PerspectiveCamera(2 * Math.atan(v / 2) * 180 / Math.PI, J.aspect, J.near ?? .3, 2.2 * Math.max(SKY, 4500)); c.matrixAutoUpdate = false; setM(c, m); return c; };
const rt = (w, h) => new T.WebGLRenderTarget(w, h, { type: T.FloatType, format: T.RGBAFormat, minFilter: T.NearestFilter, magFilter: T.NearestFilter });
const geo = new T.BufferGeometry(); geo.setAttribute('position', new T.BufferAttribute(await bin('/shot/web/v.bin', Float32Array), 3)); geo.setIndex(new T.BufferAttribute(await bin('/shot/web/i.bin', Uint32Array), 1));
const world = new T.Scene(), mesh = new T.Mesh(geo); mesh.frustumCulled = false; world.add(mesh);
const dome = new T.Mesh(new T.SphereGeometry(Math.max(SKY, 4500) * 1.5, 48, 32)); dome.position.set(...cams[N >> 1].slice(0, 3).map((r) => r[3])); dome.frustumCulled = false; world.add(dome);
// rgb = face normal, a = distance. The flat ground counts as one plane, so slab joints and paint get no ink.
const dMat = new T.ShaderMaterial({ side: T.DoubleSide, vertexShader: `varying vec3 p;varying float z;void main(){vec4 w=modelMatrix*vec4(position,1.);p=w.xyz;vec4 q=viewMatrix*w;z=-q.z;gl_Position=projectionMatrix*q;}`,
  fragmentShader: `varying vec3 p;varying float z;void main(){vec3 n=normalize(cross(dFdx(p),dFdy(p)));if(p.z<float(${G.z1})&&p.z>float(${G.z0})&&p.x<float(${G.xmax}))n=vec3(0.,0.,1.);gl_FragColor=vec4(n,z);}` });
const at = J.plates ?? [0, .5, 1], plates = []; let PW = 0, PH = 0;
for (let i = 0; i < at.length; i++) {
  const c = mkCam(J.lens * (J.plate_wider ?? .885), cams[Math.round(at[i] * (N - 1))]), p = await tex(`/shot/web/plate${i}.jpg`), s = await tex(`/shot/web/sky${i}.jpg`); PW = p.image.width; PH = p.image.height;
  const d = rt(PW, PH); world.overrideMaterial = dMat; R.setRenderTarget(d); R.setClearColor(0, 0); R.clear(); R.render(world, c);
  plates.push({ p, s, d: d.texture, m: new T.Matrix4().multiplyMatrices(c.projectionMatrix, c.matrixWorldInverse) });
}
const U = {}; for (const k of ['A', 'B', 'dA', 'dB', 'sA', 'sB', 'mA', 'mB', 'k']) U[k] = { value: null };
const pMat = new T.ShaderMaterial({ side: T.DoubleSide, uniforms: U, vertexShader: `varying vec4 a,b;uniform mat4 mA,mB;void main(){vec4 w=modelMatrix*vec4(position,1.);a=mA*w;b=mB*w;gl_Position=projectionMatrix*viewMatrix*w;}`,
  fragmentShader: `varying vec4 a,b;uniform sampler2D A,B,dA,dB,sA,sB;uniform float k;
 float vis(sampler2D d,vec4 q){if(q.w<=0.)return 0.;vec2 u=q.xy/q.w*.5+.5;if(u.x<.001||u.y<.001||u.x>.999||u.y>.999)return 0.;vec2 e=1./vec2(${PW}.,${PH}.);float tol=q.w*.012+.06,s=0.;
  for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)s+=step(q.w,texture2D(d,u+vec2(i,j)*e*.8).a+tol);vec2 g=smoothstep(vec2(0.),vec2(.12),min(u,1.-u));return smoothstep(.55,1.,s/9.)*max(g.x*g.y,.0005);}
 void main(){vec2 ua=a.xy/a.w*.5+.5,ub=b.xy/b.w*.5+.5;if(min(a.w,b.w)>float(${SKY * .5})){gl_FragColor=vec4(mix(texture2D(sA,ua).rgb,texture2D(sB,ub).rgb,k),1.);return;}
  float va=vis(dA,a),vb=vis(dB,b),wa=(1.-k)*va+va*.002+1e-7,wb=k*vb+vb*.002+1e-7;gl_FragColor=vec4((texture2D(A,ua).rgb*wa+texture2D(B,ub).rgb*wb)/(wa+wb),1.);}` });
const main = rt(W, H), nd = rt(W, H), fs = new T.Scene(), oc = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1);
fs.add(new T.Mesh(new T.PlaneGeometry(2, 2), new T.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { C: { value: main.texture }, D: { value: nd.texture } }, vertexShader: `varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}`,
  fragmentShader: `varying vec2 u;uniform sampler2D C,D;vec2 px=1./vec2(${W}.,${H}.);
 float e(float r){vec4 c=texture2D(D,u);float z=c.a,m=0.,n=0.;for(int i=0;i<8;i++){float a=float(i)*.7854;vec4 q=texture2D(D,u+vec2(cos(a),sin(a))*px*r);if(!(abs(c.z)>.95&&abs(q.z)>.95))m=max(m,(q.a-z)/min(z,q.a));n=max(n,1.-abs(dot(q.xyz,c.xyz)));}
  return max(smoothstep(.05,.14,m),smoothstep(.35,.6,n)*.75*smoothstep(float(${INK.near * 3.75}),float(${INK.near * 1.5}),z));}
 void main(){vec3 c=texture2D(C,u).rgb;float z=texture2D(D,u).a,f=0.;if(z<float(${INK.far})){float r=mix(2.4,.87,smoothstep(float(${INK.near}),float(${INK.far / 3}),z))*${SS.toFixed(3)};f=e(r)*.95*smoothstep(float(${INK.far}),float(${INK.far * .18}),z);}
  gl_FragColor=vec4(mix(c,vec3(${INK.color.map((x) => x.toFixed(4)).join(',')}),f*float(${INK.strength})),1.);}` })));
// ---------- flat characters. Design units of the kit: origin between the feet, up is negative y, about 640 tall.
const CW = 1000, CH = 1000, UM = .0037, RES = 1.3, cast = new T.Scene(), cam = mkCam(J.lens, cams[0]);
const plane = new T.PlaneGeometry(CW * UM, CH * UM); plane.translate(0, (CH * .5 - 60) * UM, 0);
const cardMat = (t, m, op) => new T.ShaderMaterial({ transparent: true, side: T.DoubleSide, depthWrite: false, depthTest: m !== 1, uniforms: { t: { value: t }, op: { value: op } }, vertexShader: `varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  fragmentShader: `varying vec2 u;uniform sampler2D t;uniform float op;void main(){vec4 c=vec4(0.);${m === 0 ? `c=texture2D(t,u);gl_FragColor=vec4(c.rgb/max(c.a,.001),c.a*op);` : `
 float b=${m === 1 ? '.004+.010*u.y' : '.004+.028*u.y'};for(int i=-3;i<=3;i++)for(int j=-3;j<=3;j++)c+=texture2D(t,u+vec2(i,j)*b/3.,2.);c/=49.;
 ${m === 1 ? 'gl_FragColor=vec4(c.rgb/max(c.a,.001)*vec3(.93,.94,1.),c.a*op*(1.-.75*u.y));' : `gl_FragColor=vec4(${(J.shadow_color ?? [.07, .07, .13]).map((x) => x.toFixed(3)).join(',')},c.a*op*(1.-u.y*.9));`}`}}` });
const az = J.sun.shadow_direction * Math.PI / 180, sd = [Math.cos(az), Math.sin(az)], SL = J.shadow_length ?? Math.min(2.6, 1 / Math.tan(J.sun.elevation * Math.PI / 180));
// man(outfit) or man(drawFunction): drawFunction(ctx, pose) paints any other character in the same units (a sprite image, for instance).
// put(x, y, scale, pose, { z, flip }): stands it at metres x, y in the Blender scene
const man = (o, opt = {}) => {
  const c = document.createElement('canvas'); c.width = CW * RES; c.height = CH * RES; const g = c.getContext('2d'), t = new T.CanvasTexture(c); t.premultiplyAlpha = true; t.colorSpace = T.NoColorSpace; t.generateMipmaps = true; t.minFilter = T.LinearMipmapLinearFilter;
  const add = (m, ord) => { const x = new T.Mesh(plane, m); x.renderOrder = ord; x.frustumCulled = x.matrixAutoUpdate = false; cast.add(x); return x; };
  const sh = add(cardMat(t, 2, opt.shadow ?? J.shadow ?? .5), 1), rf = add(cardMat(t, 1, opt.reflection ?? J.reflection ?? 0), 2), b = add(cardMat(t, 0, 1), 3); rf.visible = rf.material.uniforms.op.value > 0;
  const put = (x, y, s = 1, pose = {}, { z = J.ground?.z ?? .03, flip = 1 } = {}) => {
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, c.width, c.height); g.setTransform(RES * flip, 0, 0, RES, c.width / 2, (CH - 60) * RES); (typeof o === 'function' ? o(g, pose) : rick(g, o, pose)); t.needsUpdate = true;
    const yaw = Math.atan2(cam.position.x - x, -(cam.position.y - y)), S = new T.Matrix4().makeScale(s, s, s), B = new T.Matrix4().makeBasis(new T.Vector3(Math.cos(yaw), Math.sin(yaw), 0), new T.Vector3(0, 0, 1), new T.Vector3(Math.sin(yaw), -Math.cos(yaw), 0));
    b.matrix.copy(B).multiply(S).setPosition(x, y, z); rf.matrix.copy(b.matrix).multiply(new T.Matrix4().makeScale(1, -1, 1));
    sh.matrix.makeBasis(new T.Vector3(-sd[1], sd[0], 0).multiplyScalar(Math.sign(-sd[1]) || 1), new T.Vector3(sd[0] * SL, sd[1] * SL, 0), new T.Vector3(0, 0, 1)).multiply(S).setPosition(x, y, z + .005);
    b.renderOrder = 1e4 - Math.hypot(cam.position.x - x, cam.position.y - y); for (const m of [sh, rf, b]) m.matrixWorldNeedsUpdate = true;
  };
  return { put, hide: (v = true) => { b.visible = sh.visible = !v; rf.visible = !v && rf.material.uniforms.op.value > 0; } };
};
// a flock of simple inked birds: birds(n, (j, t) => [x, y, z])
const birds = (n, where, size = 1.9) => { const L = [...Array(n)].map(() => { const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(new Float32Array(18), 3)); const m = new T.Mesh(g, new T.MeshBasicMaterial({ color: 0x2a2233, side: T.DoubleSide })); m.frustumCulled = false; cast.add(m); return g; });
  return (t) => L.forEach((g, j) => { const a = g.attributes.position.array, [x, y, z] = where(j, t), f = Math.sin(t * (13 + j) + j * 2) * .45 + .15; [[0, 0], [-.9, f], [-.15, -.14], [0, 0], [.9, f], [.15, -.14]].forEach(([u, v], i) => { a[i * 3] = x + u * size; a[i * 3 + 1] = y; a[i * 3 + 2] = z + v * size; }); g.attributes.position.needsUpdate = true; }); };
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ease = (x) => { x = cl(x); return x * x * (3 - 2 * x); }, back = (x) => { x = cl(x); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2; }, hump = (x) => Math.sin(cl(x) * Math.PI);
let act = () => {}; try { act = (await import('/shot/scene.js')).default({ T, scene: cast, cam, man, birds, cl, ease, back, hump, J }) ?? act; } catch (e) { if (q.get('empty') == null) throw e; }
window.renderFrame = (f) => {
  const u = f / (N - 1); setM(cam, cams[f]); if (q.get('empty') == null) act(f / FPS, u);
  let i = 0; while (i < at.length - 2 && u > at[i + 1]) i++; const A = plates[i], B = plates[Math.min(i + 1, plates.length - 1)];
  U.A.value = A.p; U.B.value = B.p; U.dA.value = A.d; U.dB.value = B.d; U.sA.value = A.s; U.sB.value = B.s; U.mA.value = A.m; U.mB.value = B.m; U.k.value = at.length > 1 ? cl((u - at[i]) / (at[i + 1] - at[i])) : 0;
  R.setClearColor(0, 0); world.overrideMaterial = dMat; R.setRenderTarget(nd); R.clear(); R.render(world, cam);
  world.overrideMaterial = pMat; R.setRenderTarget(main); R.clear(); R.render(world, cam);
  R.setRenderTarget(null); R.clear(); world.overrideMaterial = dMat; R.render(world, cam); R.render(fs, oc); if (q.get('empty') == null) R.render(cast, cam);
};
window.info = { N, FPS, OW, OH }; window.ready = true;
