import {sm,lerp,clamp,back} from './rig.js';
const PI=Math.PI,S=Math.sin,Co=Math.cos;
// foot/scalar keyframes on beats: [beat, ...values]; moves land ON the beat
export function tr(u,K,N,w=.55,lift=.13){u=((u%N)+N)%N;let a=K[K.length-1],b=[K[0][0]+N,...K[0].slice(1)];if(u<K[0][0]){b=K[0]}else for(let i=0;i<K.length;i++){if(u>=K[i][0]){a=K[i];b=K[i+1]||[K[0][0]+N,...K[0].slice(1)]}}
  const ww=Math.min(w,b[0]-(a[0]>u?a[0]-N:a[0]));const p=clamp((u-(b[0]-ww))/ww),e=sm(p);const o=[];for(let i=1;i<b.length;i++)o.push(lerp(a[i],b[i],e));if(lift&&o.length>=3){const mv=Math.hypot(b[1]-a[1],b[3]-a[3])>.02||0;if(mv&&a[2]<.05&&b[2]<.05)o[1]+=S(PI*p)*lift}return o}
const bnc=(u)=>Math.pow(Math.abs(S(PI*u)),.8); // 0 on the beat (down), 1 between
const hit=(u)=>Math.exp(-((u%1+1)%1)*5);
export const idle=(t,s=0)=>({py:-.01+.008*S(t*2+s),fL:[-.14,0,0],fR:[.14,0,0],aL:[.14,-.96,.12+.02*S(t*1.7+s)],aR:[.14,-.96,.12+.02*S(t*1.9+s)],hy:.12*S(t*.6+s*3)});
export function walk(ph,sp=1){const f=(p)=>{p=((p%1)+1)%1;const z=p<.5?lerp(.3,-.3,p*2):lerp(-.3,.3,sm((p-.5)*2));const y=p<.5?0:.14*S(PI*(p-.5)*2);return[z*sp,y]};const a=f(ph),b=f(ph+.5);return{py:-.03+.03*Co(ph*4*PI),fL:[-.12,a[1],a[0],-.3*a[0]*0],fR:[.12,b[1],b[0]],aL:[.16,-.92,.45*S(ph*2*PI)],aR:[.16,-.92,-.45*S(ph*2*PI)],twist:.12*S(ph*2*PI),roll:.03*S(ph*2*PI)}}
// ---- the chobi line step, 8 beats, stepping left then back right with two kicks
export function chobi(u,a=1){const L=tr(u,[[0,-.14,0,0],[2,-.6,0,0],[5,.02,0,.24],[7,.04,.44,.6]],8);const R=tr(u,[[1,-.2,0,.24],[3,-.32,.44,.6],[4,.0,0,.02],[6,.44,0,0]],8);
  const x=tr(u,[[0,0,0,0],[2,-.4,0,0],[4,-.14,0,0],[6,.22,0,0]],8,1.6,0)[0];const m=((u%8)+8)%8;const kick=Math.exp(-Math.pow((m-3)/.35,2))+Math.exp(-Math.pow((m-7)/.35,2));const stomp=(m>=4&&m<5?hit(m):0)+(m<1?hit(m):0);
  return{px:x,py:-.075+.075*bnc(u)*a+.04*kick-.07*stomp,fL:L,fR:R,cp:.06+.1*stomp-.06*kick,pitch:.03,sh:[.045*S(u*4*PI),-.045*S(u*4*PI)],twist:.1*S(u*4*PI)*a,cl:.05*S(u*PI),hp:-.05+.09*hit(u),hr:.06*S(u*PI),u,flare:.4*kick}}
const mix=(P,o)=>Object.assign(P,o);
// police: traffic signals on every beat, body like a plank
export function copDance(u){const P=chobi(u,.55);const a=[[.98,.0,.1],[.12,-.1,.98],[.25,.97,.05],[.98,0,.1],[-.5,-.12,.55],[.25,.97,.05],[.12,-.1,.98],[.2,-.95,.1]],b=[[.2,-.95,.1],[.98,.0,.1],[.12,-.1,.98],[-.5,-.1,.55],[.98,0,.1],[.3,-.9,.1],[.25,.97,.05],[.98,0,.1]];
  const q=(A)=>{const i=Math.floor(u),f=u-i;const N=A.length,x=A[((i-1)%N+N)%N],y=A[((i)%N+N)%N];const e=back(clamp(f/.32));return[0,1,2].map(k=>lerp(x[k],y[k],e))};
  return mix(P,{aL:q(a),aR:q(b),eL:[.8,-.3,-.4],eR:[.8,-.3,-.4],cl:0,twist:.05*S(u*2*PI),cp:0,hy:[.0,-.6,0,.6][((Math.floor(u)%4)+4)%4]*sm((u%1)/.3)||0,hr:0,sh:[0,0]})}
// kebab man: belly leads, fan overhead, squats and a spin
export function bellyDance(u){const sp=u%8;const spin=sp>=6?sm((sp-6)/1.7)*2*PI:0;const L=tr(u,[[0,-.2,0,0],[1,-.2,.0,.02],[2,-.34,0,0],[3,-.16,.3,.4],[4,-.26,0,0],[6,-.2,0,0]],8),R=tr(u,[[0,.34,0,0],[1,.16,.3,.4],[2,.26,0,0],[4,.36,0,0],[5,.16,.3,.4],[6,.22,0,0]],8);const d=sp>=4&&sp<6?.12:0;
  return{px:.12*S(u*PI),py:-.12+.09*bnc(u)-d,fL:L,fR:R,yawRoot:spin,roll:.09*S(u*PI),cl:-.12*S(u*PI),cp:-.12,twist:.18*S(u*PI),aR:[.28+.18*S(u*2*PI),.9,.15+.1*Co(u*2*PI)],eR:[1,-.1,-.3],aL:[.7,-.05+.25*S(u*2*PI),.42],eL:[.6,-.8,-.3],belly:.95*S(u*2*PI-.9)*(1-.25*S(u*PI)),bellyX:S(u*PI),sh:[.04*S(u*4*PI),-.04*S(u*4*PI)],hp:-.1+.1*hit(u),hr:.12*S(u*PI),u}}
// hajja: double-time feet, deep drops, spins and a jump
export function hajjaDance(u){const m=((u%12)+12)%12;let P;
  if(m<4){const v=u*2;const l=Math.max(0,S(v*PI)),r=Math.max(0,-S(v*PI));P={px:.1*S(u*PI*.5),py:-.06+.06*bnc(v),fL:[-.14-.1*l,.3*l,.34*l],fR:[.14+.1*r,.3*r,.34*r],cp:.18,twist:.22*S(v*PI),aL:[.5,.55+.3*S(v*PI),.45],aR:[.35,.9,.1],sh:[.06*S(u*4*PI),-.06*S(u*4*PI)],hr:.14*S(u*PI)}}
  else if(m<8){const q=m-4;const dr=.34*(.5-.5*Co(q*PI));const a=q*PI*1.0;P={px:0,py:-.05-dr,fL:[-.3,0,.05],fR:[.3,0,.05],yawRoot:sm(q/4)*4*PI,cp:.1+dr*.5,aL:[.95,.15+.2*S(a),.1],aR:[.4,.9,.1],flare:1.0,hr:.1*S(u*PI*2)}}
  else if(m<10){const q=(m-8)/2;const c=q<.3?sm(q/.3):q<.42?1-sm((q-.3)/.12):0;const j=q>.38&&q<.86?S((q-.38)/.48*PI):0;P={py:-.02-.36*c+.0,jump:.85*j,fL:[-.16-.35*j,.12*j,0],fR:[.16+.35*j,.12*j,0],aL:[.35+.4*j,.3+.6*j,.2],aR:[.35+.4*j,.3+.65*j,.2],cp:.25*c-.1*j,flare:j*1.4}}
  else{P=chobi(u*2,1);P.aL=[.5,.6+.3*S(u*2*PI),.4];P.aR=[.3,.92,.1];P.cp=.12}
  P.eL=[.9,-.5,-.3];P.eR=[1,-.1,-.3];P.u=u;return P}
// alien: huge slow-limbed chobi with a shoulder shimmy, the ground hears it
export function alienDance(u){const P=chobi(u,1.3);const o=P.px;P.px*=.42;for(const f of[P.fL,P.fR])f[0]=P.px+(f[0]-o)*.85;const m=((u%8)+8)%8;P.py=-.17+.13*bnc(u)-(m>=4&&m<6?.16*bnc(u*.5):0);P.kn=.9;P.sh=[.05*S(u*4*PI),-.05*S(u*4*PI)];P.twist=.22*S(u*2*PI);P.roll=.07*S(u*PI);P.cl=-.12*S(u*PI);
  const up=S(u*PI/2);P.aL=[.62,.35+.35*S(u*PI),.25];P.aR=[.62,.35-.35*S(u*PI),.25];P.eL=P.eR=[.6,-1,-.1];if(m>=4){P.aR=[.3,.92,.1];P.aL=[.05,-.5,.35];P.eL=[1,-.1,-.4]}P.hr=.16*S(u*PI);P.hy=.25*S(u*PI*.5);return P}
export const cheer=(u,s,amp=1)=>{const b=bnc(u+s*.0);return{py:-.05+.05*b,jump:.12*amp*b*(S(s*9)>0?1:.3),fL:[-.15,0,0],fR:[.15,0,0],aL:[.4,.75+.15*S(u*PI*2+s),.35],aR:[.4,.75-.15*S(u*PI*2+s),.35],hr:.08*S(u*PI+s)}};
export const clap=(u,s)=>{const c=Math.pow(Math.abs(S(PI*u)),.6);return{py:-.03+.03*bnc(u),fL:[-.15,0,0],fR:[.15,0,0],aL:[-.42+.34*c,-.15,.6],aR:[-.42+.34*c,-.15,.6],eL:[.8,-.7,-.2],eR:[.8,-.7,-.2],hr:.07*S(u*PI+s),cl:.05*S(u*PI)}};
export const scared=(t,s)=>({py:-.1+.015*S(t*24+s),px:.012*S(t*31+s),fL:[-.13,0,0],fR:[.13,0,0],aL:[-.02,.5,.3],aR:[-.02,.5,.3],eL:[1,-.4,.1],eR:[1,-.4,.1],cp:.1,hp:-.15});
