// لوك «برو»: إضاءة ناعمة، AO، ضباب عمق، ظل غيوم، حافة ضوء، توهج، تدرج لوني، وحبر يتلاشى بالبعيد حتى الخلفية ما ترجف.
// يشتغل بـ CFG.pro بـstory.js. قيم الإضاءة الاختيارية لكل ضوء: ao, haze, hazeN, hazeF, cloud, rim, bloom, beam, warm, cool, con, cardTint
export function makePro({ THREE, renderer, W, H, rtColor, rtNd, fs, fsCam }) {
  const VS = `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`, HF = THREE.HalfFloatType, V2 = THREE.Vector2, V3 = THREE.Vector3;
  const rt = (k, o = {}) => new THREE.WebGLRenderTarget(Math.round(W / k), Math.round(H / k), { type: HF, depthBuffer: false, ...o });
  const rtAo = rt(2), rtAo2 = rt(2), rtB1 = rt(4), rtB2 = rt(4), rtB3 = rt(4), rtC = rt(1), rtF = rt(1);
  const pass = (u, frag) => { const s = fs(new THREE.ShaderMaterial({ uniforms: u, vertexShader: VS, fragmentShader: frag })); return (t) => { renderer.setRenderTarget(t); renderer.render(s, fsCam); }; };
  const cam = { tanH: { value: new V2() }, nd: { value: rtNd.texture }, res: { value: new V2(W, H) } };
  const POS = `uniform sampler2D nd; uniform vec2 tanH, res; varying vec2 vUv; vec3 vpos(vec2 uv, float d){ return vec3((uv*2.-1.)*tanH*d, -d); }`;
  // --- ambient occlusion (half res)
  const aoU = { ...cam, rad: { value: 0.7 } };
  const aoP = pass(aoU, `${POS} uniform float rad; float h(vec2 p){ return fract(52.9829189*fract(dot(p, vec2(.06711056,.00583715)))); }
    void main(){ vec4 c = texture2D(nd, vUv); if (dot(c.rgb,c.rgb)<.01 || c.a<=0.) { gl_FragColor=vec4(1.); return; } float d=c.a; vec3 n=normalize(c.rgb*2.-1.), p=vpos(vUv,d);
      float R = rad*(1.+d*.05), sr = min(R/(tanH.y*2.*d), .12), a0 = h(gl_FragCoord.xy)*6.2832, s=0.;
      for(int i=0;i<12;i++){ float fi=(float(i)+.5)/12., a=a0+float(i)*2.39996; vec2 o=vec2(cos(a),sin(a))*sr*sqrt(fi)*vec2(res.y/res.x,1.); vec4 q=texture2D(nd,vUv+o); if(q.a<=0.||dot(q.rgb,q.rgb)<.01) continue;
        vec3 v=vpos(vUv+o,q.a)-p; float vv=dot(v,v); s+=max(0., dot(v,n)-.012*d*.3-.01)/(vv+.03)*smoothstep(R*R*1.6, R*R*.2, vv)*R; }
      gl_FragColor=vec4(vec3(clamp(1.-s*.19,0.,1.)),1.); }`);
  const abU = { nd: { value: rtNd.texture }, src: { value: rtAo.texture }, px: { value: new V2(2 / W, 2 / H) } };
  const abP = pass(abU, `uniform sampler2D nd, src; uniform vec2 px; varying vec2 vUv; void main(){ float d=texture2D(nd,vUv).a, s=0., w=0.; for(int i=-2;i<=2;i++) for(int j=-2;j<=2;j++){ vec2 u=vUv+vec2(float(i),float(j))*px; float k=abs(texture2D(nd,u).a-d)<.06*d+.02?1.:.02; s+=texture2D(src,u).r*k; w+=k; } gl_FragColor=vec4(vec3(s/w),1.); }`);
  // --- composite
  const U = { ...cam, col: { value: rtColor.texture }, aoT: { value: rtAo2.texture }, bl: { value: null }, inv: { value: new THREE.Matrix4() }, sunV: { value: new V3() }, sunC: { value: new THREE.Color() }, sunS: { value: new V2() },
    fogC: { value: new THREE.Color() }, warm: { value: new THREE.Color() }, cool: { value: new THREE.Color() }, P: { value: new THREE.Vector4() }, Q: { value: new THREE.Vector4() }, R: { value: new THREE.Vector4() }, time: { value: 0 }, flash: { value: 0 }, sat: { value: 1 }, vig: { value: .2 }, inkN: { value: 9 }, inkF: { value: 26 } };
  const compP = pass(U, `${POS} uniform sampler2D col, aoT; uniform mat4 inv; uniform vec3 sunV, sunC, fogC, warm, cool; uniform vec2 sunS; uniform vec4 P, Q; uniform float time, sat, inkN, inkF;
    float hs(vec3 p){ return fract(sin(dot(p, vec3(127.1,311.7,74.7)))*43758.5453); }
    float ns(vec3 p){ vec3 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(mix(hs(i),hs(i+vec3(1,0,0)),f.x),mix(hs(i+vec3(0,1,0)),hs(i+vec3(1,1,0)),f.x),f.y),mix(mix(hs(i+vec3(0,0,1)),hs(i+vec3(1,0,1)),f.x),mix(hs(i+vec3(0,1,1)),hs(i+vec3(1,1,1)),f.x),f.y),f.z); }
    float edge(vec2 uv, vec4 c, float r){ float d=c.a, e=0.; vec3 n=c.rgb*2.-1.; float rr=r*clamp(6./d,.55,1.2);
      for(int i=0;i<6;i++){ float a=float(i)*.5236, k=mod(float(i),2.)>.5?.55:1.; vec2 o=vec2(cos(a),sin(a))*rr*k/res; vec4 s1=texture2D(nd,uv+o), s2=texture2D(nd,uv-o);
        bool c1=dot(s1.rgb,s1.rgb)<.01, c2=dot(s2.rgb,s2.rgb)<.01; float d1=s1.a, d2=s2.a; bool k1=c1&&d1>0., k2=c2&&d2>0.; if(c1&&!k1) d1=1e4; if(c2&&!k2) d2=1e4;
        bool pl=!c1&&!c2&&abs(1./d1+1./d2-2./d)*d<.004; if(!pl){ if(!k1) e=max(e,smoothstep(.01,.05,(d1-d)/d)); if(!k2) e=max(e,smoothstep(.01,.05,(d2-d)/d)); }
        if(!c1&&abs(d1-d)/d<.06) e=max(e,smoothstep(.85,.55,dot(n,s1.rgb*2.-1.))*.7); if(!c2&&abs(d2-d)/d<.06) e=max(e,smoothstep(.85,.55,dot(n,s2.rgb*2.-1.))*.7); }
      return e*(1.-smoothstep(inkN,inkF,d)); }
    void main(){ vec3 c=texture2D(col,vUv).rgb; vec4 g=texture2D(nd,vUv); float d=g.a; bool sky=d<=0., card=!sky&&dot(g.rgb,g.rgb)<.01;
      if(!sky&&!card){ vec3 n=normalize(g.rgb*2.-1.), vp=vpos(vUv,d), wp=(inv*vec4(vp,1.)).xyz, wn=normalize((inv*vec4(n,0.)).xyz); float ao=texture2D(aoT,vUv).r;
        float tx=ns(wp*1.7)*.6+ns(wp*4.3+9.)*.4, near=1.-smoothstep(8.,24.,d); c*=1.+(tx-.5)*.16*near;                       // نقشة لونية خفيفة تكسر السطح الفلات
        float cl=smoothstep(.38,.66,ns(vec3(wp.x*.11+time*.05,1.7,wp.z*.11+wp.y*.05))*.7+ns(vec3(wp.x*.27+time*.05,5.1,wp.z*.27))*.3); c*=mix(vec3(1.),mix(cool*1.05,warm,cl)*mix(.72,1.1,cl),P.x); // ظل غيوم
        c*=mix(cool*.38,vec3(1.),mix(1.,ao,P.y));
        float g0=clamp(1.-wp.y*.5,0.,1.)*(1.-abs(wn.y)); c*=1.-g0*.16*P.y;                                                       // تغميق جوه الحيطان
        float rim=pow(clamp(1.-n.z,0.,1.),3.)*clamp(dot(n,sunV)*.6+.5,0.,1.); c+=sunC*rim*P.z*(1.-smoothstep(12.,40.,d));
        float e=edge(vUv,g,2.3); c=mix(c,c*c*.35+vec3(.012,.008,.016),e*.86);
        float hz=1.-exp(-max(0.,d-Q.x)/Q.y); c=mix(c,mix(fogC,warm*fogC,.35),hz*P.w*mix(1.,.7,clamp(wp.y*.06,0.,1.))); }
      if(card){ vec2 o=normalize(sunS+1e-4)*7./res*clamp(5./d,.4,1.4); vec4 q=texture2D(nd,vUv+o); bool out_=!(q.a>0.&&dot(q.rgb,q.rgb)<.01); float fy=0.; c+=out_?sunC*.1*P.z:vec3(0.); }
      gl_FragColor=vec4(c,1.); }`);
  // --- bloom
  const bpU = { src: { value: rtC.texture } }, bpP = pass(bpU, `uniform sampler2D src; varying vec2 vUv; void main(){ vec3 c=texture2D(src,vUv).rgb; float l=max(c.r,max(c.g,c.b)); gl_FragColor=vec4(c*smoothstep(.72,1.25,l),1.); }`);
  const blU = { src: { value: null }, dir: { value: new V2() } }, blP = pass(blU, `uniform sampler2D src; uniform vec2 dir; varying vec2 vUv; void main(){ vec3 s=vec3(0.); float w=0.; for(int i=-7;i<=7;i++){ float k=exp(-float(i*i)/18.); s+=texture2D(src,vUv+dir*float(i)).rgb*k; w+=k; } gl_FragColor=vec4(s/w,1.); }`);
  // --- grade + FXAA
  const gU = { src: { value: rtC.texture }, bl: { value: rtB3.texture }, res: cam.res, S: { value: new THREE.Vector4() }, sunS: U.sunS, sunC: U.sunC, sat: U.sat, vig: U.vig, flash: U.flash, warm: U.warm, cool: U.cool };
  const gP = pass(gU, `uniform sampler2D src, bl; uniform vec2 res, sunS; uniform vec4 S; uniform vec3 sunC, warm, cool; uniform float sat, vig, flash; varying vec2 vUv; float L(vec3 c){ return sqrt(max(0.,dot(c,vec3(.299,.587,.114)))); }
    void main(){ vec2 p=1./res; vec3 m=texture2D(src,vUv).rgb, a=texture2D(src,vUv+p*vec2(-1,-1)).rgb, b=texture2D(src,vUv+p*vec2(1,-1)).rgb, c1=texture2D(src,vUv+p*vec2(-1,1)).rgb, d=texture2D(src,vUv+p).rgb;
      float lm=L(m), la=L(a), lb=L(b), lc=L(c1), ld=L(d), mn=min(lm,min(min(la,lb),min(lc,ld))), mx=max(lm,max(max(la,lb),max(lc,ld))); vec2 dr=vec2(-((la+lb)-(lc+ld)),(la+lc)-(lb+ld));
      float red=max((la+lb+lc+ld)*.03125,.0078), rc=1./(min(abs(dr.x),abs(dr.y))+red); dr=clamp(dr*rc,-8.,8.)*p; vec3 A=.5*(texture2D(src,vUv+dr*(1./3.-.5)).rgb+texture2D(src,vUv+dr*(2./3.-.5)).rgb), B=A*.5+.25*(texture2D(src,vUv-dr*.5).rgb+texture2D(src,vUv+dr*.5).rgb);
      float lB=L(B); vec3 c=(mx-mn<.02)?m:((lB<mn||lB>mx)?A:B);
      c+=texture2D(bl,vUv).rgb*S.x; vec2 q=vUv-.5; float bm=clamp(dot(normalize(sunS+1e-4),q)*1.1+.28,0.,1.); c+=sunC*bm*bm*S.y;                      // ضوه نازل من جهة الشمس
      float l=dot(c,vec3(.299,.587,.114)); c=mix(vec3(l),c,sat); c*=mix(mix(vec3(1.),cool,S.z),mix(vec3(1.),warm,S.z),smoothstep(.06,.6,l));
      c=mix(c,.6+.4*(1.-exp(-(c-.6)/.4)),step(.6,c)); vec3 t=sqrt(clamp(c,0.,1.)); t=mix(t,t*t*(3.-2.*t),S.w); c=t*t; c*=1.-vig*dot(q*vec2(1.,.8),q*vec2(1.,.8))*2.4; c=mix(c,vec3(1.),flash); gl_FragColor=vec4(c,1.); }`);
  const v = new V3(), sunDir = new V3();
  return { out: rtF, card(L) { return L.cardTint || '#ffffff'; }, render(L, camera, sun, f, flash) {
    const th = Math.tan(camera.fov * Math.PI / 360); cam.tanH.value.set(th * camera.aspect, th); U.inv.value.copy(camera.matrixWorld);
    sunDir.copy(sun.position).sub(sun.target.position).normalize(); v.copy(sunDir).transformDirection(camera.matrixWorldInverse); U.sunV.value.copy(v); U.sunS.value.set(v.x || 0.3, Math.max(0.25, v.y)).normalize(); U.sunC.value.set(L.sun);
    U.fogC.value.set(L.haze || L.fog); U.warm.value.set(L.warm || '#fff2dc'); U.cool.value.set(L.cool || '#d6e2ff'); U.P.value.set(L.cloud ?? 0.75, L.ao ?? 1, L.rim ?? 0.5, L.hazeA ?? 0.42); U.Q.value.set(L.hazeN ?? 11, L.hazeF ?? 45, 0, 0); U.time.value = f / 24;
    U.sat.value = (L.sat ?? 1.12) * 1.14; U.vig.value = (L.vig ?? 0.2) * 1.3; U.flash.value = flash; U.inkN.value = L.inkN ?? 9; U.inkF.value = L.inkF ?? 26; gU.S.value.set(L.bloom ?? 0.4, L.beam ?? 0.08, L.tone ?? 0.5, L.con ?? 0.7);
    aoP(rtAo); abP(rtAo2); compP(rtC); bpP(rtB1); blU.src.value = rtB1.texture; blU.dir.value.set(6 / W, 0); blP(rtB2); blU.src.value = rtB2.texture; blU.dir.value.set(0, 6 / H); blP(rtB3); gP(rtF); } };
}
