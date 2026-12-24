// «الطويل»: مخلوق نحيف ~8م بلا وجه، يمشي ويركع وينزّل راسه. القطع tl_* من props.glb
import {THREE,scene,part,clamp,lerp,sm} from './eng.js';
const PR={ // hip, hz(رجوع الحوض), bend, neck, head, feet[lx,lz,rx,rz], L,R [رفع,برّا,دوران,كوع]
 stand:{hip:3.88,hz:0,bend:.06,nk:.12,hp:-.05,f:[.38,.05,-.38,-.05],L:[.05,.10,.1,.12],R:[.05,.10,.1,.12]},
 loom:{hip:3.5,hz:-.3,bend:.55,nk:.5,hp:-.35,f:[.5,.2,-.5,-.5],L:[.75,.2,.2,.35],R:[.75,.2,.2,.35]},
 peer:{hip:1.35,hz:-1.7,bend:1.22,nk:.62,hp:-1.55,f:[.95,-.6,-.95,-.9],L:[1.1,.75,.0,.55],R:[1.1,.75,.0,.55]},
 kneel:{hip:1.95,hz:-.5,bend:.62,nk:.75,hp:-.35,kn:1,f:[.55,.9,-.45,-1.6],L:[.50,.12,.6,.85],R:[.75,.30,.1,.2]},
 sit:{hip:.55,hz:-.2,bend:.25,nk:.35,hp:-.3,f:[.7,1.6,-.7,1.5],L:[.8,.2,.4,.7],R:[.8,.2,.4,.7]},
 low:{hip:.5,hz:-.4,bend:1.2,nk:.4,hp:-1.2,f:[.8,.2,-.8,-.2],L:[1.0,.5,.3,1.2],R:[1.0,.5,.3,1.2]},
 grab:{hip:3.2,hz:-.4,bend:.8,nk:.4,hp:-.7,f:[.7,.8,-.7,-.9],L:[1.5,.1,.3,.35],R:[1.5,.1,.3,.35]},
 back:{hip:3.6,hz:.1,bend:-.25,nk:-.2,hp:-.1,f:[.7,.7,-.7,-.7],L:[1.1,.9,.2,.9],R:[1.1,.9,.2,.9]}};
export const pr=(a)=>{if(typeof a==='string')return PR[a];const p=pr(a[0]),q=pr(a[1]),k=clamp(a[2]),o={};for(const n of['hip','hz','bend','nk','hp','kn'])o[n]=lerp(p[n]||0,q[n]||0,k);for(const n of['f','L','R'])o[n]=p[n].map((v,i)=>lerp(v,q[n][i],k));return o};
export class Tall{constructor(c,k=1,extra,px='tl_'){const R=this.root=new THREE.Group();scene.add(R);R.scale.setScalar(k);this.k=k;R.visible=false;const P=(n,p)=>{const q=part(n.replace('tl_',px),c);p.add(q);return q},G=(p,x,y,z)=>{const g=new THREE.Group();g.position.set(x,y,z);p.add(g);return g};
  this.pel=G(R,0,3.9,0);this.tor=G(this.pel,0,0,0);P('tl_torso',this.tor);this.nk=G(this.tor,0,2.18,0);const n=P('tl_neck',this.nk);n.rotation.x=Math.PI;n.position.y=0;this.hd=G(this.nk,0,.90,0);P('tl_head',this.hd);if(extra)extra(this);
  this.arm=[1,-1].map(s=>{const sh=G(this.tor,s*.66,2.0,0);sh.rotation.order='ZXY';P('tl_uarm',sh);const e=G(sh,0,-2.3,0);P('tl_farm',e);const h=G(e,0,-2.15,0);const q=P('tl_hand',h);q.scale.x=s;return{s,sh,e,h}});
  this.leg=[1,-1].map(s=>{const h=G(this.pel,s*.30,.05,0);P('tl_thigh',h);const n=G(h,0,-1.95,0);P('tl_shin',n);const f=G(n,0,-1.90,0);P('tl_foot',f);return{s,h,n,f}})}
 pose(P,t){const p=pr(P.p||'stand'),R=this.root;R.visible=true;R.position.set(P.x||0,P.y||0,P.z||0);R.rotation.set(0,P.yaw||0,0);const w=P.walk,ph=(w||0)*Math.PI*2,W=w!=null;let f=p.f.slice(),hip=p.hip;if(W){f=[.34,Math.sin(ph)*1.05,-.34,-Math.sin(ph)*1.05];hip=3.72-Math.abs(Math.sin(ph))*.14}
  this.pel.position.set(0,hip,p.hz);this.tor.rotation.set(p.bend+(P.lean||0)+Math.sin(t*1.2)*.012,(P.twist||0)-(W?Math.sin(ph)*.10:0),0);this.nk.rotation.set(p.nk,0,0);this.hd.rotation.order='YXZ';this.hd.rotation.set(p.hp+(P.hp||0),(P.hy||0),(P.hr||0)+Math.sin(t*.7)*.02);
  this.arm.forEach((a,i)=>{const v=((i?P.R:P.L)||p[i?'R':'L']).slice();if(W){v[0]+=Math.sin(ph)*(i?1:-1)*.32}a.sh.rotation.set(-v[0]+(P.Lc?0:Math.sin(t*1.1+i)*.02),-v[2]*a.s,v[1]*a.s);a.e.rotation.x=-v[3];a.h.rotation.x=P.hand||0});
  this.leg.forEach((l,i)=>{const fx=f[i*2]-l.s*.30,lift=W?Math.max(0,Math.cos(ph+(i?Math.PI:0)))*.5:0,fz=f[i*2+1]-p.hz,fy=hip+.05-.16-lift-(p.kn&&i?.0:0);const L=Math.min(3.84,Math.hypot(fx,fy,fz)),a=Math.acos(clamp(L/3.85,-1,1)),d=Math.atan2(fz,fy);const kn=2*a;l.h.rotation.set(-(d+a),0,Math.atan2(fx,fy)*.8);l.n.rotation.x=kn;l.f.rotation.x=-(kn-(d+a))+(p.kn&&i?.9*p.kn:0)});return this}
 headPos(){const v=new THREE.Vector3(0,.6,.2);this.root.updateMatrixWorld(true);return this.hd.localToWorld(v)}}
