// KayKit models (CC0, Kay Lousberg) inside the inked 2.5D look.
//   const kit = await createKit(E);  await kit.put('city', 'car_taxi', parent, x, y, z, scale, rotY)
// Names and raw sizes: models/kaykit/index.json. Add packs with: bash x/kaykit_fetch.sh <pack>
import { GLTFLoader } from './lib/GLTFLoader.js';
/** metres per unit that make each pack fit a ~1.9 m character card (starting values) */
export const SCALE = { city: 4.4, restaurant: 0.8, furniture: 0.75, halloween: 0.85, medieval: 4, dungeon: 0.8, space: 3, prototype: 0.8 };
export async function createKit(E) {
  const { THREE } = E, loader = new GLTFLoader(), cache = {}, mats = {};
  const grad = E.soft ? E.grad : new THREE.DataTexture(new Uint8Array([112, 112, 112, 255, 205, 205, 205, 255, 255, 255, 255, 255]), 3, 1); if (!E.soft) grad.minFilter = grad.magFilter = THREE.NearestFilter; grad.needsUpdate = true;
  const toon = (o) => new THREE.MeshToonMaterial({ gradientMap: grad, ...o });
  const index = await (await fetch('models/kaykit/index.json')).json();
  // the packs use one flat colour atlas; this paints bricks, asphalt grain, cracks and grounded darkening over it in world space
  const paintMat = (map, kind) => { const m = toon({ map }); if (kind === 'prop') return m; m.onBeforeCompile = (sh) => {
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp; varying vec3 vWn;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvWp=(modelMatrix*vec4(position,1.)).xyz; vWn=normalize(mat3(modelMatrix)*normal);');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
    varying vec3 vWp; varying vec3 vWn; float h21(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);} float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}`)
    .replace('#include <map_fragment>', `#include <map_fragment>
    { vec3 c=diffuseColor.rgb; float mx=max(c.r,max(c.g,c.b)), mn=min(c.r,min(c.g,c.b)), st=(mx-mn)/max(mx,.001);
     ${kind === 'building' ? `if(abs(vWn.y)<.3){ float u=abs(vWn.x)>.5?vWp.z:vWp.x; vec2 b=vec2(u/.62,vWp.y/.26); float row=floor(b.y); b.x+=mod(row,2.)*.5; vec2 id=vec2(floor(b.x),row), q=fract(b);
        float fw=clamp(fwidth(b.y)*1.5,0.,1.); float line=max(smoothstep(.10,.04,min(q.x,1.-q.x)*2.4),smoothstep(.12,.04,min(q.y,1.-q.y)));
        float on=smoothstep(.38,.55,st)*(1.-fw); float patchy=smoothstep(.42,.62,vn(vec2(u,vWp.y)*.55)); c*=1.-on*patchy*.30*line; c*=1.+on*(h21(id)-.5)*.16; }
        c*=mix(.72,1.,smoothstep(0.,2.6,vWp.y)); c*=.93+.14*vn(vWp.xy*1.3+vWp.z);` : `float n=vn(vWp.xz*1.1)*.5+vn(vWp.xz*4.)*.3+h21(floor(vWp.xz*26.))*.2; c*=.80+.42*n; float cr=abs(vn(vWp.xz*.9+9.)-.5); c*=1.-.42*smoothstep(.016,.004,cr)*step(.45,vn(vWp.xz*.35));`}
     diffuseColor.rgb=c; }`); }; m.customProgramCacheKey = () => 'kaykit-' + kind; return m; };
  const load = async (pack, name) => { const k = pack + '/' + name; if (!cache[k]) { const e = index[pack] && index[pack][name]; if (!e) throw new Error('kaykit: no model ' + k);
    const kind = /^(building|base$)/.test(name) ? 'building' : name.startsWith('road') ? 'road' : 'prop', s = (await loader.loadAsync(`models/kaykit/${pack}/${e.f}`)).scene;
    s.traverse((o) => { if (!o.isMesh) return; const mk = pack + kind + (o.material.name || ''); mats[mk] = mats[mk] || (o.material.map ? paintMat(o.material.map, kind) : toon({ color: o.material.color })); o.material = mats[mk]; o.castShadow = o.receiveShadow = true; }); cache[k] = s; } return cache[k]; };
  const put = async (pack, name, parent, x = 0, y = 0, z = 0, s = SCALE[pack] || 1, ry = 0) => { const o = (await load(pack, name)).clone(); o.position.set(x, y, z); o.scale.setScalar(s); o.rotation.y = ry; parent.add(o); return o; };
  return { load, put, index, toon, grad };
}
