import * as THREE from 'three';
import {V,lerp,clamp,sm,back,rbox,mat} from './rig.js';
import {make} from './cast.js';
import * as M from './moves.js';
import {buildWorld,istikan} from './world.js';
const Wd=1080,Ht=1920,PI=Math.PI,S=Math.sin;
await Promise.all(['900 40px Cairo','900 40px Lalezar'].flatMap(f=>[document.fonts.load(f,'دبچة گ'),document.fonts.load(f,'@muath')]));
const Q=new URLSearchParams(location.search);const SC=+(Q.get('s')||1);const W0=Math.round(Wd*SC),H0=Math.round(Ht*SC);
const gl=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});gl.setSize(W0,H0,false);gl.shadowMap.enabled=true;gl.shadowMap.type=THREE.PCFShadowMap;gl.toneMapping=THREE.NoToneMapping;
const sc=new THREE.Scene();sc.fog=new THREE.Fog('#bfe6ff',90,330);const cam=new THREE.PerspectiveCamera(35,9/16,.1,900);
const W=buildWorld(sc);
// ---------- cast
const jasim=make.jasim(),sattar=make.sattar(),hajja=make.hajja(),kid=make.kid(),alien=make.alien();const drummer=make.drummer(),piper=make.piper();let ex1;for(let i=1;i<400&&!ex1;i++){const m=make.man(i);if(m.o.robe&&m.o.stache&&m.o.scale!==.94&&m.o.shirt=='#9aa7b8')ex1=m}
const main={jasim,sattar,hajja,kid,alien,ex1,drummer,piper};for(const k in main)sc.add(main[k].root);sc.add(hajja.cane);
alien.root.scale.setScalar(12);const ag=[W.glow(),W.glow()];ag.forEach((g,i)=>{alien.head.add(g);g.position.set((i?1:-1)*.2,.48,.12);g.scale.set(.75,.55,1)});
const teaCup=istikan(1);sc.add(teaCup);
const crowd=[];{let n=0;for(let ring=0;ring<4;ring++){const r=8.6+ring*1.75,N=[11,13,14,12][ring];for(let i=0;i<N;i++){const a=lerp(-.62,PI+.62,(i+.5+(ring%2)*.3)/N);const R=make.man(n+20);R.p=V(Math.cos(a)*r*1.02+S(n*7)*.3,0,S(a)*r*.98+1+S(n*5)*.3);R.s=n*1.7;R.ry=Math.atan2(-R.p.x,-R.p.z);sc.add(R.root);crowd.push(R);n++}}}
for(let i=0;i<13;i++){const R=make.man(i*3+101);const x=-10.5+i*1.75;if(Math.abs(x)<.2)continue;R.p=V(x,0,-8.2-1.5*(i%2)-(Math.abs(x)<4?.4:0));R.s=i*2.3;R.ry=Math.atan2(-R.p.x*.6,-R.p.z);R.bk=1;sc.add(R.root);crowd.push(R)}
const band=(t,play=1)=>{const u=U(t),e=(x)=>Math.exp(-(((x%1)+1)%1)*6);const a=play?e(u):.2,b=play?e(u*2+.5):.2;put(drummer,-1.62,Y,-3.9,.3,{...M.idle(t),py:-.09+.08*Math.abs(S(u*PI)),sh:play?[.06*S(u*4*PI),-.06*S(u*4*PI)]:[0,0],fL:[-.17,0,0],fR:[.17,0,0],hL:[-.52+.14*a,1.02+.05*(1-a),.42],hR:[.52-.14*b,1.02+.05*(1-b),.42],eL:[1,.0,-.4],eR:[1,.0,-.4],cl:.1*S(u*PI)*play,hr:.12*S(u*PI)*play});
  put(piper,1.62,Y,-3.9,-.3,{...M.idle(t),py:-.05+.05*Math.abs(S(u*PI)),fL:[-.17,0,0],fR:[.17,0,0],cp:-.05+.12*S(u*PI)*play,twist:.2*S(u*PI*.5)*play,hp:-.05,hL:[-.07,1.18,.6],hR:[.07,1.08,.68],eL:[1,-.5,0],eR:[1,-.5,0]})};
// ---------- post
const rt=new THREE.WebGLRenderTarget(W0,H0,{samples:4,type:THREE.UnsignedByteType});const q1=new THREE.WebGLRenderTarget(W0>>2,H0>>2),q2=new THREE.WebGLRenderTarget(W0>>2,H0>>2);rt.texture.colorSpace=THREE.NoColorSpace;
const fsq=new THREE.Mesh(new THREE.PlaneGeometry(2,2));const fs=new THREE.Scene();fs.add(fsq);fsq.frustumCulled=false;const fc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);const vs='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const sh=(u,f)=>new THREE.ShaderMaterial({uniforms:u,vertexShader:vs,fragmentShader:'varying vec2 u;'+f,depthTest:false,depthWrite:false});
const pB=sh({t:{value:null}},'uniform sampler2D t;void main(){vec3 c=texture2D(t,u).rgb;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(.82,1.05,l),1.);}');
const pG=sh({t:{value:null},d:{value:new THREE.Vector2()}},'uniform sampler2D t;uniform vec2 d;void main(){vec3 c=vec3(0.);float w=0.;for(int i=-6;i<=6;i++){float k=exp(-float(i*i)/14.);c+=texture2D(t,u+d*float(i)).rgb*k;w+=k;}gl_FragColor=vec4(c/w,1.);}');
const pF=sh({t:{value:null},b:{value:null},tc:{value:new THREE.Color()},ta:{value:0},fl:{value:0},bl:{value:.5}},`uniform sampler2D t,b;uniform vec3 tc;uniform float ta,fl,bl;vec3 g(vec3 c){return mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));}
void main(){vec3 c=texture2D(t,u).rgb+texture2D(b,u).rgb*bl;c=c/(1.+max(vec3(0.),c-.75)*.55);c=g(c);float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.16);c=mix(c,(c*.35+l*.75)*tc,ta);vec2 v=u-.5;c*=1.-.32*dot(v,v);c=mix(c,vec3(1.),fl);gl_FragColor=vec4(c,1.);}`);
const pass=(m,to)=>{fsq.material=m;gl.setRenderTarget(to);gl.render(fs,fc)};
const out=document.createElement('canvas');out.width=W0;out.height=H0;document.body.append(out);const g2=out.getContext('2d');
// ---------- time
const B=.67472,U=(t)=>(t-8.37)/B;const TL=await (await fetch('tl.json')).json();const nt=(x)=>{const o=TL.old,n=TL.new;if(!o)return x;let i=0;while(i<o.length-2&&x>=o[i+1])i++;return n[i]+(x-o[i])*(n[i+1]-n[i])/(o[i+1]-o[i])};
// ---------- helpers
const G={}; // per-frame
const look=(p,t,fov=35,roll=0)=>{cam.position.set(...p);cam.up.set(S(roll),Math.cos(roll),0);cam.fov=fov;cam.lookAt(...t);cam.updateProjectionMatrix()};
const L3=(a,b,k)=>a.map((x,i)=>lerp(x,b[i],k));
const put=(R,x,y,z,ry,P)=>{R.root.visible=true;R.root.position.set(x,y+(P.jump||0)*R.root.scale.x,z);R.root.rotation.y=ry+(P.yawRoot||0);R.pose(P)};
const Y=.92;
const agal=(l,r,t)=>{const c={g:'#12ff52',r:'#ff1f1f'};[l,r].forEach((k,i)=>{const on=k!='o';const p=on?1+.12*S(t*13):1;const A=alien.ag[i];A.rope.color.set(on?c[k]:'#17161c').multiplyScalar(on?.55:1);A.rope.emissive.set(on?c[k]:'#000').multiplyScalar(on?.62*p:0);A.led.color.set(on?c[k]:'#3a3222').multiplyScalar(on?1.35*p:1);ag[i].visible=on;if(on)ag[i].material.color.set(c[k]).multiplyScalar(.42*p)})};
const tint=(c,a)=>{pF.uniforms.tc.value.set(c);pF.uniforms.ta.value=a};
const RED='#ff5a55',GRN='#5dff8a';
const crowdDo=(f,vis)=>{for(const R of crowd){const v=vis?vis(R):true;R.root.visible=v;if(!v)continue;const P=f(R);R.root.position.set(R.p.x,(P.jump||0)*R.root.scale.x,R.p.z);R.root.rotation.y=R.ry+(P.yawRoot||0);R.pose(P)}};
const face=(k)=>{for(const R of crowd)R.face(k)};
const near=(d)=>(R)=>!(cam.position.z<-1.5&&cam.position.z>-4.5&&R.p.z<-5)&&!(d<4&&cam.position.z>10&&R.p.z>3&&R.p.z<cam.position.z&&Math.abs(R.p.x-cam.position.x*.6)<4.6)&&Math.hypot(R.p.x-cam.position.x,R.p.z-cam.position.z)>d;
const alienAt=(mode,t,P)=>{ // backdrop alien: bobbing to the beat behind the clock building
  const u=U(t);if(mode=='back'){alien.root.scale.setScalar(12);const Pp=P||{...M.idle(t),py:-.08+.05*Math.abs(S(u*PI)),kn:.8,aL:[-.1,-.6,.5],aR:[-.1,-.55,.55],hp:.32,roll:.03*S(u*PI)};put(alien,8.5,0,-37,-.2,Pp)}};
const setShip=(x,y,z,r=0)=>{W.ship.visible=true;W.ship.position.set(x,y,z);W.ship.rotation.y=r;W.band.rotation.y=0};
const caneAt=(p,rx,rz)=>{hajja.cane.visible=true;hajja.cane.position.set(...p);hajja.cane.rotation.set(rx||0,PI/2,rz||0);hajja.cane.scale.setScalar(.9)};
const people=(t)=>{band(t);crowdDo((R)=>{const m=Math.floor(Math.abs(S(R.s*13))*3);return m==0?M.cheer(U(t),R.s,.8):M.clap(U(t),R.s)},near(3.4))};
const HMANG=(t,k=1)=>[.03*S(t*1.7)*k,.03*S(t*2.1+1)*k];
const backdrop=(t)=>{alienAt('back',t);setShip(-13,29+.4*S(t*1.3),-40,t*.12)};
// dance camera: hard cuts land on the drum, every hit kicks the camera (drop, roll, zoom)
const dc=(t,k,dur,segs,amp=1,fy=0,fx=0)=>{const u=U(t),h2=((u*2)%1+1)%1;const kq=Math.max(0,k-h2/2*B/dur);let i=0;while(i<segs.length-1&&kq>=segs[i+1].k-1e-6)i++;const g=segs[i],e=segs[i+1]?segs[i+1].k:1;const q=sm(clamp((k-g.k)/(e-g.k)))*.65+clamp((k-g.k)/(e-g.k))*.35;
  let p;if(g.orb){const[a0,a1,r0,r1,y0,y1]=g.orb;const a=lerp(a0,a1,q),R=lerp(r0,r1,q);p=[S(a)*R,lerp(y0,y1,q),Math.cos(a)*R]}else p=L3(g.p[0],g.p[1],q);const T=L3(g.t[0],g.t[1]||g.t[0],q);
  const f=((u%1)+1)%1,n=Math.floor(u),A=Math.exp(-f*5.5),A2=Math.exp(-h2*7)*.45,sg=n%2?1:-1;const w=(A+A2)*amp*(g.s??1);
  const D=Math.hypot(p[0]-T[0],p[1]-T[1],p[2]-T[2]);const w1=S(t*47)*w,w2=S(t*39+1)*w;p[0]+=D*(.010*w1+.007*S(t*1.9)+.010*sg*A*amp);p[1]+=D*(.013*w2-.014*A*amp+.006*S(t*2.3));T[0]+=D*.007*w2;T[1]+=D*(.012*w1+.010*A*amp)+fy;p[1]=Math.max(p[1]+fy*.35,.35);T[0]+=fx;p[0]+=fx*.7;
  look(p,T,lerp(g.f[0],g.f[1]??g.f[0],q)*(1-.055*A*amp),(g.r?lerp(g.r[0],g.r[1],q):0)+.022*sg*A*amp+.006*S(t*2.7))};
// ---------- shots
const sh_=[];const shot=(a,b,f)=>sh_.push({a,b,f});
// مثال: كل شخصية ترقص 4 ثواني. shot(بداية, نهاية, (t,k)=>{...}) والحركات بـ moves.js مربوطة على ضربة الموسيقى (U(t))
const solo=(R,fn)=>(t,k)=>{backdrop(t);look([.5,1.95,6],[0,1.95,0],40);people(t);put(R,0,Y,0,0,fn(U(t)))};
shot(0,4,(t,k)=>{alien.root.scale.setScalar(12);put(alien,0,0,-10.5,0,M.alienDance(U(t)));setShip(-15,36,-46,t*.2);look([0,1.6,29],[0,14.6,-10],51);crowdDo(R=>M.cheer(U(t),R.s,2),near(5))});
shot(4,8,solo(jasim,M.copDance));shot(8,12,(t,k,dur)=>{backdrop(t);put(sattar,0,Y,0,0,M.bellyDance(U(t)));dc(t,k,dur,[{k:0,p:[[-1,1.15,6.3],[-.2,1.4,4.4]],t:[[0,1.75,0]],f:[43,41]},{k:.5,orb:[2.5,3.7,3,3,1.5,2.4],t:[[0,1.85,.5]],f:[54,50]}],1.1);people(t)});shot(12,18,solo(hajja,M.hajjaDance));
function people0(t){band(t,0);crowdDo(R=>({...M.idle(t,R.s)}),near(3.2));}
// ---------- reset + render
const def={a:'#1f86f0',b:'#9edcff',c:'#fff0d2'};
function reset(){for(const k in main){main[k].root.visible=false}hajja.cane.visible=false;hajja.kerchief.mesh.visible=kid.kerchief.mesh.visible=false;teaCup.visible=false;W.space.visible=false;W.city.visible=true;W.ship.visible=false;W.beam.visible=false;W.conf.visible=W.dust.visible=false;W.banner.visible=false;alien.tag.visible=false;for(const c of W.clouds)c.visible=true;for(const R of crowd){R.root.visible=false;R.face(R.s%3>1.4?'happy':'neutral')}
  for(const k in def)W.sky[k].value.set(def[k]);W.hemi.color.set('#dcefff');W.hemi.groundColor.set('#e0b98a');W.hemi.intensity=1.9;W.sun.color.set('#fff0d0');W.sun.intensity=2.6;W.cloudM.color.set('#fff');W.cloudM.emissive.set('#bcd8f5');sc.fog.color.set('#bfe6ff');sc.fog.near=90;sc.fog.far=330;sattar.fan.visible=true;jasim.face('stern');jasim.whistle.visible=false;jasim.stache.rotation.z=0;sattar.face('happy');hajja.face('happy');kid.face('happy');agal('o','o',0);tint('#fff',0);W.tuk.position.set(13,0,12);W.tuk.rotation.set(0,-2.2,0);alien.mouth.scale.y=.35;pF.uniforms.fl.value=0;W.ist.spoon.rotation.y=0}
function sunFit(){const d=new THREE.Vector3();cam.getWorldDirection(d);const big=cam.position.y>12||alien.root.visible&&alien.root.scale.x>6&&cam.position.z>8;const r=big?46:15;const c=big?V(0,8,-6):V(0,1,cam.position.z>8?3:1);if(W.space.visible)c.set(0,4,3);const s=W.sun;s.target.position.copy(c);s.position.copy(c).add(V(-22,46,36));const o=s.shadow.camera;if(o.right!==r){o.left=o.bottom=-r;o.right=o.top=r;o.near=1;o.far=150;o.updateProjectionMatrix()}s.shadow.normalBias=big?.08:.025}
const hl={'أخضر':'#36ff6b','أحمر':'#ff4a3d'};
function caption(t){const P=(TL.lines||[]).find(p=>t>=p.a&&t<p.b);if(!P)return;const k=SC;const pop=back(clamp((t-P.a)/.14));g2.save();g2.translate(W0/2,H0*.8);g2.scale(.8+.2*pop,.8+.2*pop);g2.direction='rtl';g2.textAlign='right';g2.textBaseline='alphabetic';g2.lineJoin='round';let fs=58*k;const F=()=>g2.font=`900 ${fs}px Cairo`;F();const rows=[[]];for(const w of P.w){if(w.br)rows.push([]);rows[rows.length-1].push(w)}
  const wid=(R)=>R.reduce((a,w)=>a+g2.measureText(w.s).width,0)+(R.length-1)*fs*.27;const mx=Math.max(...rows.map(wid));if(mx>W0*.88){fs*=W0*.88/mx;F()}
  rows.forEach((R,ri)=>{const y=(ri-(rows.length-1)/2)*fs*1.5+fs*.3;let x=wid(R)/2;const pos=R.map(w=>{const q=x;x-=g2.measureText(w.s).width+fs*.27;return q});g2.strokeStyle='#14100c';g2.lineWidth=fs*.28;R.forEach((w,i)=>{g2.strokeText(w.s,pos[i],y+fs*.05);g2.strokeText(w.s,pos[i],y)});R.forEach((w,i)=>{const on=t>=w.a&&t<w.b;g2.fillStyle=w.c?(t>=w.a?w.c:'#fff'):on?'#ffd93b':'#fff';g2.fillText(w.s,pos[i],y)})});g2.restore()}
window.renderAt=(t)=>{reset();const s=sh_.find(s=>t>=s.a&&t<s.b)||sh_[sh_.length-1];const k=clamp((t-s.a)/(s.b-s.a));W.us.visible=(t>=nt(65)&&t<nt(72.75))||t>=nt(75.35);W.dust.visible=false;s.f(t,k,s.b-s.a);
  for(const g of ag)if(!alien.root.visible)g.visible=false;W.skyM.position.copy(cam.position);sunFit();if(t-s.a<.07&&s.a>0&&s.flash)pF.uniforms.fl.value=.3;
  gl.setRenderTarget(rt);gl.clear();gl.render(sc,cam);pB.uniforms.t.value=rt.texture;pass(pB,q1);pG.uniforms.t.value=q1.texture;pG.uniforms.d.value.set(4.2/W0,0);pass(pG,q2);pG.uniforms.t.value=q2.texture;pG.uniforms.d.value.set(0,4.2/W0*9/16);pass(pG,q1);pF.uniforms.t.value=rt.texture;pF.uniforms.b.value=q1.texture;pass(pF,null);
  g2.drawImage(gl.domElement,0,0);if(!Q.get('clean'))caption(t)};
window.grab=(t,q=.95)=>{renderAt(t);return out.toDataURL('image/jpeg',q)};window.ready=1;

window.capOnly=(t)=>{g2.clearRect(0,0,W0,H0);caption(t);const c=window._c||(window._c=Object.assign(document.createElement('canvas'),{width:W0,height:320}));const x=c.getContext('2d');x.clearRect(0,0,W0,320);x.drawImage(out,0,-(Math.round(H0*.8)-160));return c.toDataURL('image/png')};
