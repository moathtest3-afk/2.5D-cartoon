import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z);
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const lerp=(a,b,t)=>a+(b-a)*t;
export const sm=(t)=>{t=clamp(t);return t*t*(3-2*t)};
export const back=(t)=>{t=clamp(t);const c=1.9;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};
const C=(c)=>new THREE.Color(c);
export const mat=(c,o={})=>new THREE.MeshPhongMaterial({color:c,shininess:38,specular:0x2c2c2c,...o});
const vmat=()=>new THREE.MeshPhongMaterial({vertexColors:true,shininess:38,specular:0x2a2a2a,side:THREE.DoubleSide});
export const rbox=(w,h,d,r,m,x=0,y=0,z=0)=>{const g=new THREE.Mesh(new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2-.001,h/2-.001,d/2-.001)),m);g.position.set(x,y,z);g.castShadow=g.receiveShadow=true;return g};
export const sph=(r,m,x=0,y=0,z=0,sx=1,sy=1,sz=1)=>{const g=new THREE.Mesh(new THREE.SphereGeometry(r,28,20),m);g.position.set(x,y,z);g.scale.set(sx,sy,sz);g.castShadow=g.receiveShadow=true;return g};

// ---- lofted, deforming body part (superellipse cross-sections)
class Loft{
  constructor(nr,ns=18,p=3.6,m){this.nr=nr;this.ns=ns;this.p=p;
    const n=(nr*(ns+1))+2;this.pos=new Float32Array(n*3);this.nor=new Float32Array(n*3);this.col=new Float32Array(n*3);
    const g=this.g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(this.pos,3));g.setAttribute('normal',new THREE.BufferAttribute(this.nor,3));g.setAttribute('color',new THREE.BufferAttribute(this.col,3));
    const ix=[];for(let r=0;r<nr-1;r++)for(let s=0;s<ns;s++){const a=r*(ns+1)+s,b=a+1,c=a+ns+1,d=c+1;ix.push(a,c,b,b,c,d)}
    const c0=nr*(ns+1),c1=c0+1,l=(nr-1)*(ns+1);for(let s=0;s<ns;s++){ix.push(c0,s,s+1,c1,l+s+1,l+s)}
    g.setIndex(ix);this.mesh=new THREE.Mesh(g,m||vmat());this.mesh.castShadow=this.mesh.receiveShadow=true;this.mesh.frustumCulled=false;
    this.ct=[];for(let s=0;s<=ns;s++){const a=s/ns*Math.PI*2,c=Math.cos(a),q=Math.sin(a),e=2/p;const x=Math.sign(c)*Math.pow(Math.abs(c),e),z=Math.sign(q)*Math.pow(Math.abs(q),e);
      let nx=Math.sign(c)*Math.pow(Math.abs(c),2-e),nz=Math.sign(q)*Math.pow(Math.abs(q),2-e);const L=Math.hypot(nx,nz)||1;this.ct.push([x,z,nx/L,nz/L,a])}}
  // rings:[{o:Vector3,x:Vector3,z:Vector3,w,d}], col(ringIndex,angle)->Color
  set(rings,col){const {nr,ns,pos,nor}=this;let k=0;
    if(!this.ok){this.ok=1;const t=rings[nr>>1].o.clone().sub(rings[(nr>>1)-1].o);if(rings[nr>>1].x.clone().cross(t).dot(rings[nr>>1].z)<0){const a=this.g.index.array;for(let i=0;i<a.length;i+=3){const q=a[i];a[i]=a[i+1];a[i+1]=q}}}
    for(let r=0;r<nr;r++){const R=rings[r];for(let s=0;s<=ns;s++){const t=this.ct[s];
      pos[k]=R.o.x+R.x.x*t[0]*R.w+R.z.x*t[1]*R.d;pos[k+1]=R.o.y+R.x.y*t[0]*R.w+R.z.y*t[1]*R.d;pos[k+2]=R.o.z+R.x.z*t[0]*R.w+R.z.z*t[1]*R.d;
      nor[k]=R.x.x*t[2]+R.z.x*t[3];nor[k+1]=R.x.y*t[2]+R.z.y*t[3];nor[k+2]=R.x.z*t[2]+R.z.z*t[3];
      if(col){const c=col(r,t[4]);this.col[k]=c.r;this.col[k+1]=c.g;this.col[k+2]=c.b}k+=3}}
    for(const [R,Q,rr] of [[rings[0],rings[1],0],[rings[nr-1],rings[nr-2],nr-1]]){pos[k]=R.o.x;pos[k+1]=R.o.y;pos[k+2]=R.o.z;const n=R.o.clone().sub(Q.o).normalize();nor[k]=n.x;nor[k+1]=n.y;nor[k+2]=n.z;if(col){const c=col(rr,Math.PI/2);this.col[k]=c.r;this.col[k+1]=c.g;this.col[k+2]=c.b}k+=3}
    this.g.attributes.position.needsUpdate=this.g.attributes.normal.needsUpdate=true;if(col)this.g.attributes.color.needsUpdate=true;}
}
function ik(a,c,l1,l2,pole){const d=c.clone().sub(a);let L=d.length();const mx=(l1+l2)*.995;if(L>mx){d.multiplyScalar(mx/L);L=mx}if(L<.05){L=.05}
  const n=d.clone().normalize();const x=(l1*l1-l2*l2+L*L)/(2*L),h=Math.sqrt(Math.max(0,l1*l1-x*x));
  const p=pole.clone().addScaledVector(n,-pole.dot(n)).normalize();return{b:a.clone().addScaledVector(n,x).addScaledVector(p,h),c:a.clone().add(d),p}}
// path samples of a bent limb with a rounded joint
const SM=[0,.25,.5,.74,.86,.95,1.05,1.14,1.26,1.5,1.75,2];
function limbRings(a,b,c,hinge,w0,w1,w2,d0,d1,d2){const out=[],q=V();for(const s of SM){let p;const k=.3;
    if(s<=1-k)p=a.clone().lerp(b,s);else if(s>=1+k)p=b.clone().lerp(c,s-1);else{const u=(s-(1-k))/(2*k);const A=a.clone().lerp(b,1-k),D=b.clone().lerp(c,k);p=A.multiplyScalar((1-u)*(1-u)).addScaledVector(b,2*u*(1-u)).addScaledVector(D,u*u)}out.push({o:p})}
  for(let i=0;i<out.length;i++){const t=out[Math.min(i+1,out.length-1)].o.clone().sub(out[Math.max(0,i-1)].o).normalize();const x=hinge.clone().addScaledVector(t,-hinge.dot(t)).normalize();const s=SM[i];out[i].x=x;out[i].z=t.clone().cross(x).normalize();out[i].t=t;
    out[i].w=s<1?lerp(w0,w1,s):lerp(w1,w2,s-1);out[i].d=s<1?lerp(d0,d1,s):lerp(d1,d2,s-1)}return out}

// ---------- faces
const fc={};
export function faceTex(kind,o={}){const key=kind+JSON.stringify(o);if(fc[key])return fc[key];const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');g.lineCap='round';g.lineJoin='round';
  const ink='#1b1512';const eye=(x,r,px=0,py=0)=>{g.fillStyle='#fff';g.strokeStyle=ink;g.lineWidth=5;g.beginPath();g.ellipse(x,104,r,r*1.12,0,0,7);g.fill();g.stroke();g.fillStyle=o.iris||'#5a3414';g.beginPath();g.arc(x+px,106+py,r*.62,0,7);g.fill();g.fillStyle='#000';g.beginPath();g.arc(x+px,106+py,r*.36,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+px+r*.24,98+py,r*.2,0,7);g.fill()};
  const brow=(x,y,a,w=30,t=o.browW||11)=>{g.save();g.translate(x,y);g.rotate(a);g.strokeStyle=o.brow||ink;g.lineWidth=t;g.beginPath();g.moveTo(-w,0);g.quadraticCurveTo(0,-7,w,0);g.stroke();g.restore()};
  const ln=(f,w=8,s=ink)=>{g.strokeStyle=s;g.lineWidth=w;g.beginPath();f();g.stroke()};
  const mouthOpen=(y,w,h)=>{g.fillStyle='#5a1414';g.strokeStyle=ink;g.lineWidth=6;g.beginPath();g.ellipse(128,y,w,h,0,0,7);g.fill();g.stroke();g.save();g.clip();g.fillStyle='#e8606a';g.beginPath();g.ellipse(128,y+h*.8,w*.8,h*.5,0,0,7);g.fill();g.fillStyle='#fff';g.fillRect(128-w*.7,y-h,w*1.4,h*.42);g.restore()};
  if(kind=='happy'){for(const x of[78,178])ln(()=>{g.moveTo(x-24,110);g.quadraticCurveTo(x,78,x+24,110)},10);brow(78,62,-.12);brow(178,62,.12);
     if(o.mouth!==0){g.fillStyle='#5a1414';g.strokeStyle=ink;g.lineWidth=6;g.beginPath();g.moveTo(84,164);g.quadraticCurveTo(128,176,172,164);g.quadraticCurveTo(164,216,128,216);g.quadraticCurveTo(92,216,84,164);g.fill();g.stroke();g.save();g.clip();g.fillStyle='#fff';g.fillRect(80,160,100,20);g.fillStyle='#e8606a';g.beginPath();g.ellipse(128,216,30,18,0,0,7);g.fill();g.restore()}
     g.fillStyle='rgba(255,90,80,.28)';for(const x of[50,206]){g.beginPath();g.ellipse(x,146,20,13,0,0,7);g.fill()}}
  if(kind=='neutral'){eye(80,23);eye(176,23);brow(80,62,0);brow(176,62,0);if(o.mouth!==0)ln(()=>{g.moveTo(104,184);g.quadraticCurveTo(128,196,152,184)})}
  if(kind=='shock'){eye(76,31);eye(180,31);brow(76,48,-.15);brow(180,48,.15);if(o.mouth!==0)mouthOpen(190,20,26)}
  if(kind=='stern'){eye(80,22,0,3);eye(176,22,0,3);g.fillStyle=o.skin||'#c98d5f';g.fillRect(48,70,64,22);g.fillRect(144,70,64,22);ln(()=>{g.moveTo(54,94);g.lineTo(108,94)},7);ln(()=>{g.moveTo(148,94);g.lineTo(202,94)},7);brow(80,74,.26,32,15);brow(176,74,-.26,32,15);if(o.mouth!==0)ln(()=>{g.moveTo(100,200);g.quadraticCurveTo(128,188,156,200)},9)}
  if(kind=='sly'){eye(80,23,5,2);eye(176,23,5,2);brow(80,66,.1);brow(176,54,-.16);ln(()=>{g.moveTo(98,182);g.quadraticCurveTo(136,204,162,172)})}
  if(o.glasses){g.strokeStyle='#20242c';g.lineWidth=9;for(const x of[78,178]){g.beginPath();g.roundRect(x-40,70,80,66,20);g.stroke();g.fillStyle='rgba(200,235,255,.22)';g.fill()}g.beginPath();g.moveTo(118,98);g.lineTo(138,98);g.stroke()}
  if(o.wrink){ln(()=>{g.moveTo(44,158);g.quadraticCurveTo(54,170,48,182)},4,'rgba(90,50,30,.5)');ln(()=>{g.moveTo(212,158);g.quadraticCurveTo(202,170,208,182)},4,'rgba(90,50,30,.5)')}
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return fc[key]=t}
let chk;export function shmaghTex(rep=3){if(!chk){const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');g.fillStyle='#fbf6f0';g.fillRect(0,0,128,128);g.fillStyle='#c8202c';for(let y=0;y<8;y++)for(let x=0;x<8;x++)if((x+y)%2==0)g.fillRect(x*16+1,y*16+1,14,14);chk=c}const t=new THREE.CanvasTexture(chk);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rep,rep);t.colorSpace=THREE.SRGBColorSpace;return t}
let flo;export const dressDots=()=>flo;

// ---------- the person rig
export const HUM={th:.36,sh:.36,ank:.09,hipW:.13,tor:.56,tw:.25,td:.155,shW:.31,ua:.27,fa:.27,aw:.085,lw:.115,head:.5};
export class Rig{
  constructor(o){this.o=o;const D=this.D={...HUM,...(o.dim||{})};const R=this.root=new THREE.Group();R.scale.setScalar(o.scale||1);
    const S=C(o.skin||'#d09a6b');const skinM=this.skinM=mat(o.skin||'#d09a6b');
    this.leg=D.th+D.sh+D.ank;
    this.torso=new Loft(8,22,o.tp||3.8);R.add(this.torso.mesh);
    this.arms=[0,1].map(()=>{const l=new Loft(12,14,3);R.add(l.mesh);return l});
    this.legs=[0,1].map(()=>{const l=new Loft(12,14,3.2);R.add(l.mesh);return l});
    if(o.robe){this.skirt=new Loft(9,26,3);R.add(this.skirt.mesh)}
    const hw=D.aw;this.hands=[0,1].map(i=>{const g=new THREE.Group();const m=o.glove?mat(o.glove):skinM;g.add(rbox(hw*1.9,hw*2.5,hw*1.5,hw*.6,m,0,-hw*1.0,0));g.add(rbox(hw*.7,hw*1.3,hw*.75,hw*.3,m,(i?-1:1)*hw*1.0,-hw*.75,hw*.35));R.add(g);return g});
    const fm=mat(o.shoe||'#2b2320');const fs=o.foot||1;this.feet=[0,1].map(()=>{const g=new THREE.Group();g.add(rbox(.17*fs,.13*fs,.3*fs,.055*fs,fm,0,-.025*fs,.055*fs));if(o.sole)g.add(rbox(.18*fs,.05*fs,.31*fs,.02*fs,mat(o.sole),0,-.068*fs,.055*fs));R.add(g);return g});
    const H=this.head=new THREE.Group();R.add(H);const h=D.head;
    if(o.alien)this.alienHead(H,h);else{
      H.add(rbox(h*.98,h,h*.9,h*.17,skinM,0,h*.5,0));
      for(const s of[-1,1])H.add(rbox(h*.1,h*.2,h*.16,h*.05,skinM,s*h*.51,h*.46,0));
      this.fm=new THREE.MeshBasicMaterial({transparent:true,map:faceTex(o.face||'neutral',o.fo||{}),depthWrite:false});this.fm.color.setScalar(.93);
      const fp=new THREE.Mesh(new THREE.PlaneGeometry(h*.94,h*.94),this.fm);fp.position.set(0,h*.46,h*.4525);H.add(fp);this.fp=fp;
      const nose=rbox(h*.13,h*.17,h*.13,h*.055,skinM,0,h*.4,h*.47);H.add(nose);
      if(o.stache){const mm=mat(o.stache);const g=this.stache=new THREE.Group();const s=o.stS||1;for(const k of[-1,1]){const a=rbox(h*.27*s,h*.105*s,h*.09,h*.045,mm,k*h*.125*s,0,0);a.rotation.z=-k*.2;g.add(a);const b=rbox(h*.1*s,h*.09*s,h*.08,h*.04,mm,k*h*.265*s,-h*.045*s,0);b.rotation.z=-k*.6;g.add(b)}g.position.set(0,h*.275,h*.485);H.add(g)}
      if(o.hat)o.hat(H,h,this)}
    if(o.belly){this.belly=sph(o.belly,mat(o.bellyC||o.shirt));R.add(this.belly);if(o.apron){}}
    this.colS=S;this.shirt=C(o.shirt||'#fff');this.pants=C(o.pants||'#333');this.sleeve=o.sleeve??1.5;this.extra=o.extra?o.extra(this):null;
  }
  alienHead(H,h){const o=this.o;const sk=mat(o.skin,{shininess:90,specular:0x777777});this.hs=sk;H.add(sph(h*.5,sk,0,h*.5,0,1.04,1,.96));
    const blk=mat('#0d0a18',{shininess:160,specular:0xffffff});this.eyes=[-1,1].map(s=>{const g=new THREE.Group();const e=sph(h*.15,blk,0,0,0,1,1.3,.5);g.add(e);const w=new THREE.MeshBasicMaterial({color:'#fff'});const a=sph(h*.042,w,s*-h*.03,h*.07,h*.065);const b=sph(h*.02,w,h*.045,-h*.05,h*.068);a.castShadow=b.castShadow=false;g.add(a,b);g.position.set(s*h*.2,h*.5,h*.405);g.rotation.y=s*.4;g.rotation.z=s*.16;H.add(g);return g});
    const bm=mat('#2a1638');this.brows=[-1,1].map(s=>{const b=rbox(h*.24,h*.055,h*.06,h*.025,bm,s*h*.2,h*.7,h*.43);b.rotation.y=s*.35;H.add(b);return b});
    const mg=this.stache=new THREE.Group();for(const k of[-1,1]){const pts=[[0,0],[.12,.02],[.24,-.03],[.34,.05],[.38,.13]];const cv=new THREE.CatmullRomCurve3(pts.map(p=>V(k*p[0]*h,p[1]*h,-Math.abs(p[0])*h*.35)));for(let i=0;i<14;i++){const t=i/13;const p=cv.getPoint(t);const r=h*lerp(.062,.015,t*t);const m=sph(r,bm,p.x,p.y,p.z);mg.add(m)}}mg.position.set(0,h*.29,h*.47);H.add(mg);
    this.mouth=sph(h*.09,mat('#4a1030'),0,h*.17,h*.385,1.3,.5,.5);H.add(this.mouth);
    // shmagh: folded cloth with a front crease and a white fringe
    const cm=mat('#fff',{map:shmaghTex(9),side:THREE.DoubleSide,shininess:12});const cg=new THREE.SphereGeometry(h*.535,64,22,0,7,0,Math.PI*.345);{const p=cg.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i);const t=clamp(1-(y/(h*.535)-.35)/.65),a=Math.atan2(x,z);const f=1+.016*Math.sin(a*13)*t*t;const cr=Math.exp(-Math.pow(a/.16,2))*Math.pow(t,3);p.setXYZ(i,x*f,y+cr*h*.045,z*f+cr*h*.03)}cg.computeVertexNormals()}
    const cap=new THREE.Mesh(cg,cm);cap.position.y=h*.5;cap.scale.set(1.05,1.02,1);cap.castShadow=true;H.add(cap);
    this.drape=new Loft(7,64,2.3,cm);{const uv=[];for(let r=0;r<7;r++)for(let s=0;s<=64;s++)uv.push(s/64*.9,r/7*.5);uv.push(0,0,0,0);this.drape.g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2))}
    H.add(this.drape.mesh);this.drape.set([0,1,2,3,4,5,6].map(i=>{const t=i/6;return{o:V(0,h*lerp(.7,-.2,t),-h*lerp(.13,.27,Math.sqrt(t))),x:V(1,0,0),z:V(0,0,1),w:h*lerp(.5,.62,t),d:h*lerp(.38,.36,t)}}));
    // agal: two stacked twisted-cord rings, gold bindings, a light seam between them, tassels behind
    const gold=mat('#e9b23a',{shininess:150,specular:0xffe9a8});const Ag=new THREE.Group();Ag.position.set(0,h*.79,-h*.012);Ag.rotation.x=-.1;H.add(Ag);
    this.ag=[-1,1].map(s=>{const rope=new THREE.MeshPhongMaterial({color:'#17161c',shininess:70,specular:0x8a8a96});const led=new THREE.MeshBasicMaterial({color:'#3a3222'});const g=new THREE.Group();const a0=s>0?-Math.PI/2:Math.PI/2;
      const R=(y)=>h*(.487-Math.max(0,y)*.25);
      for(const y of[-.012,.082])for(let k=0;k<4;k++){const pts=[];for(let i=0;i<=90;i++){const a=a0+i/90*Math.PI,q=i/90*Math.PI*17+k*Math.PI/2,rr=h*.024;const r=R(y)+Math.cos(q)*rr;pts.push(V(Math.cos(a)*r*1.03,y*h+Math.sin(q)*rr,Math.sin(a)*r))}const m=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),180,h*.0235,7),rope);m.castShadow=true;g.add(m)}
      const seam=new THREE.Mesh(new THREE.TorusGeometry(h*.497,h*.0125,8,60,Math.PI),led);seam.rotation.set(Math.PI/2,0,0);seam.rotation.z=s>0?-Math.PI/2:Math.PI/2;seam.scale.set(1.03,1,1);seam.position.y=h*.036;g.add(seam);
      for(const y of[-.012,.082])for(const a of[.27,.73]){const t=new THREE.Mesh(new THREE.TorusGeometry(h*.05,h*.012,8,22),gold);const an=a0+a*Math.PI;t.position.set(Math.cos(an)*R(y)*1.03,y*h,Math.sin(an)*R(y));t.rotation.y=-an;const t2=t.clone();t.scale.z=1.9;g.add(t)}
      // tassel
      const cord=new THREE.CatmullRomCurve3([V(s*.12*h,.0,-.49*h),V(s*.36*h,-.12*h,-.5*h),V(s*.56*h,-.34*h,-.3*h),V(s*.6*h,-.62*h,-.16*h)]);const cd=new THREE.Mesh(new THREE.TubeGeometry(cord,30,h*.013,7),mat('#17161c'));g.add(cd);const e=cord.getPoint(1);g.add(sph(h*.034,gold,e.x,e.y,e.z));const ts=new THREE.Mesh(new THREE.CylinderGeometry(h*.022,h*.045,h*.15,14),mat('#17161c'));ts.position.set(e.x,e.y-h*.09,e.z);ts.castShadow=true;g.add(ts);const tb=new THREE.Mesh(new THREE.TorusGeometry(h*.03,h*.009,6,18),gold);tb.rotation.x=Math.PI/2;tb.position.set(e.x,e.y-h*.045,e.z);g.add(tb);
      Ag.add(g);return{rope,led}});
  }
  face(k,extra={}){if(this.fm)this.fm.map=faceTex(k,{...(this.o.fo||{}),...extra})}
  pose(P){const D=this.D,k=this.leg/.81,o=this.o;
    const E=(x,y,z)=>new THREE.Euler(x||0,y||0,z||0,'YXZ');
    const pel=V((P.px||0)*k,this.leg+(P.py||0)*k,(P.pz||0)*k);
    const Qp=new THREE.Quaternion().setFromEuler(E(P.pitch,P.yaw,P.roll));
    const Qc=Qp.clone().multiply(new THREE.Quaternion().setFromEuler(E(P.cp,P.twist,P.cl)));
    const up=V(0,1,0);const upP=up.clone().applyQuaternion(Qp),upC=up.clone().applyQuaternion(Qc);
    const mid=pel.clone().addScaledVector(upP,D.tor*.35);const chest=mid.clone().addScaledVector(upC,D.tor*.45),neck=mid.clone().addScaledVector(upC,D.tor*.65);
    const hs=o.robe&&o.robe.open;const shirt=this.shirt,skin=this.colS,pants=this.pants;
    // torso
    const rings=[];const N=8,wP=o.waist||1;for(let i=0;i<N;i++){const t=i/(N-1);const q=Qp.clone().slerp(Qc,sm(t*1.15));const a=(1-t)*(1-t),b=2*t*(1-t),c=t*t;const p=pel.clone().addScaledVector(upP,-.03).multiplyScalar(a).addScaledVector(mid.clone().addScaledVector(upP,D.tor*.02),b).addScaledVector(neck,c);
      const sh=(i==N-1)?.62:(i==N-2?.97:1);const ww=o.alien?[1.02,1.12,1.1,1,.9,.84,.8,.45][i]:lerp(wP,1,sm(t*1.3))*sh;rings.push({o:p,x:V(1,0,0).applyQuaternion(q),z:V(0,0,1).applyQuaternion(q),w:D.tw*ww,d:D.td*(o.alien?ww*1.02:(i==N-1?.75:1)*(o.waist?lerp(1.25,1,t):1))})}
    this.torso.set(rings,(r,a)=>o.tcol?o.tcol(r,a,this):shirt);
    // legs
    const hip=[-1,1].map(s=>pel.clone().add(V(s*D.hipW,-.01,0).applyQuaternion(Qp)));const lp=[];
    [P.fL||[-.13,0,0],P.fR||[.13,0,0]].forEach((f,i)=>{const s=i?1:-1;const an=V(f[0]*k,f[1]*k+D.ank,f[2]*k);
      const fy=(f[4]||0)+(P.yaw||0)*.8;const pole=V(s*(P.kn??.35)+ Math.sin(fy),0,Math.cos(fy)*1.0);const r=ik(hip[i],an,D.th,D.sh,pole);
      const t=r.c.clone().sub(hip[i]).normalize();const hinge=t.clone().cross(r.p).normalize();const w=D.lw;
      const L=limbRings(hip[i],r.b,r.c,hinge,w,w*.88,w*(o.flare||.8),w*1.05,w*.92,w*(o.flare||.8));lp.push(L);
      const cut=o.shorts?.9:9;this.legs[i].set(L,(ri)=>SM[ri]<cut?pants:skin);
      const F=this.feet[i];F.position.copy(r.c);F.rotation.set(f[3]||0,fy+s*.18,0,'YXZ')});
    if(this.skirt){const hem=o.robe.len??1.72;const R=[];const c0=o.robe.w||1;for(let i=0;i<9;i++){const t=i/8,s=t*hem;let j=0;while(j<SM.length-2&&SM[j+1]<s)j++;const u=clamp((s-SM[j])/(SM[j+1]-SM[j]));const a=lp[0][j].o.clone().lerp(lp[0][j+1].o,u),b=lp[1][j].o.clone().lerp(lp[1][j+1].o,u);
        const x=V(1,0,0).applyQuaternion(Qp),z=V(0,0,1).applyQuaternion(Qp);x.y=0;x.normalize();z.y*=.2;z.normalize();const d=b.clone().sub(a);const m=a.clone().add(b).multiplyScalar(.5);if(i==0)m.copy(pel).addScaledVector(upP,.04);
        const flare=(P.flare||0)*t;R.push({o:m,x,z,w:Math.max(D.tw*lerp(wP,1.02,t)*c0,Math.abs(d.dot(x))*.5+D.lw*1.15)+flare*.12,d:Math.max(D.td*lerp(1.06*(o.waist?1.2:1),1.15,t),Math.abs(d.dot(z))*.5+D.lw*1.15)+flare*.1})}
      this.skirt.set(R,(r,a)=>o.robe.col?o.robe.col(r,a,this):shirt)}
    // arms
    const AL=D.ua+D.fa;this.shp=[];this.hp=[];[0,1].forEach(i=>{const s=i?1:-1;const shr=(P.sh?P.sh[i]:0);const S0=chest.clone().add(V(s*(D.shW-D.aw*.55),D.tor*.09+shr,0).applyQuaternion(Qc));this.shp.push(S0);
      let T;const wld=i?P.hR:P.hL;if(wld)T=V(...wld);else{const a=(i?P.aR:P.aL)||[.22,-.95,.08];T=S0.clone().add(V(s*a[0]*AL,a[1]*AL,a[2]*AL).applyQuaternion(Qc))}
      const pv=(i?P.eR:P.eL)||[.7,-.45,-.7];const pole=V(s*pv[0],pv[1],pv[2]).applyQuaternion(Qc);const r=ik(S0,T,D.ua,D.fa,pole);const t=r.c.clone().sub(S0).normalize();const hinge=t.clone().cross(r.p).normalize();const w=D.aw;
      const L=limbRings(S0,r.b,r.c,hinge,w*1.12,w,w*.86,w*1.12,w,w*.86);const cut=this.sleeve;this.arms[i].set(L,(ri)=>SM[ri]<cut?(o.sleeveC?C(o.sleeveC):shirt):skin);
      const H=this.hands[i];H.position.copy(r.c);const dir=r.c.clone().sub(r.b).normalize();const m=new THREE.Matrix4();const y=dir.clone().negate();let z=V(0,0,1).applyQuaternion(Qc);z.addScaledVector(y,-z.dot(y));if(z.length()<.15){z=V(0,1,0).applyQuaternion(Qc);z.addScaledVector(y,-z.dot(y))}z.normalize();const x=y.clone().cross(z);m.makeBasis(x,y,z);H.quaternion.setFromRotationMatrix(m);this.hp.push(r.c.clone())});
    // head
    const Qh=Qc.clone().slerp(new THREE.Quaternion().setFromEuler(E(0,P.yaw,0)),.55).multiply(new THREE.Quaternion().setFromEuler(E(P.hp,P.hy,P.hr)));
    this.head.position.copy(neck).addScaledVector(upC,-.015);this.head.quaternion.copy(Qh);
    if(this.belly){const b=P.belly||0;const p=mid.clone().addScaledVector(upC,D.tor*-.08+b*.16);p.add(V((P.bellyX||0)*.1,0,D.td*.62).applyQuaternion(Qc));this.belly.position.copy(p);this.belly.quaternion.copy(Qc);this.belly.scale.set(1.12-b*.12,.98+b*.22,.86-b*.06)}
    if(this.extra)this.extra(P,{pel,mid,chest,neck,Qp,Qc});this.Q=Qc}
}
