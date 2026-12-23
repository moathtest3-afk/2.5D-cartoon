// متتبّع ضوء لعالم المكعبات: Embree + تراكم زمني + OIDN
#include <embree4/rtcore.h>
#include <OpenImageDenoise/oidn.hpp>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <thread>
#include <atomic>
#include <unordered_map>
#include <string>
#include <algorithm>
#include <chrono>
#include <sys/stat.h>
#define STB_IMAGE_WRITE_IMPLEMENTATION
#include "stb_image_write.h"
struct V{float x,y,z;V(float a=0):x(a),y(a),z(a){}V(float a,float b,float c):x(a),y(b),z(c){}};
#define OP(o) static inline V operator o(V a,V b){return V(a.x o b.x,a.y o b.y,a.z o b.z);}
OP(+)OP(-)OP(*)OP(/)
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float len(V a){return sqrtf(dot(a,a));}
static inline V norm(V a){float l=len(a);return l>1e-12f?a*V(1/l):V(0,1,0);}
static inline V mix(V a,V b,float k){return a+(b-a)*V(k);}
static inline float cl(float x,float a=0,float b=1){return x<a?a:x>b?b:x;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline float lum(V c){return .2126f*c.x+.7152f*c.y+.0722f*c.z;}
struct Rng{uint32_t s;Rng(uint32_t a,uint32_t b,uint32_t c){s=a*1973u+b*9277u+c*26699u|1u;for(int i=0;i<2;i++)next();}uint32_t next(){s^=s<<13;s^=s>>17;s^=s<<5;return s*2685821657u;}float f(){return (next()>>8)*(1.f/16777216.f);}};
static inline float hash3(int x,int y,int z){uint32_t h=(uint32_t)x*374761393u+(uint32_t)y*668265263u+(uint32_t)z*2147483647u*3u+(uint32_t)z*1274126177u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffff)/65535.f;}
struct Mat{V c;float rough,metal,emis,px;int slot,kind;}; // kind 0 عادي 1 زجاج 2 ماي 3 صورة فوك اللون 4 صورة مضوية
struct Mesh{int nt;std::vector<V>p;std::vector<V>n;std::vector<float>uv;std::vector<int>m;RTCScene sc=0;};
struct Item{int mesh;float M[12];V t[3];int tex;float emis;float N[9];};
struct Group{std::vector<Item>it;std::vector<int>ti,tt;std::vector<V>p;RTCScene sc=0;};
struct Tex{int w,h;std::vector<uint8_t>d;};
struct Light{V p,c;float r;V d;float cs;};
struct Inst{int mesh;float M[12];V t[3];int tex;float emis;int key;int flags;float N[9];float P[12];bool hasP;};
static std::vector<Mat>mats;static std::vector<Mesh>meshes;static std::vector<Group>groups;static std::vector<Tex>texs;static RTCDevice dev;
struct Fr{int idx,cut;V cp,cl_;float roll,fov,focus,apert;V sd,sc;float sa;V st,sh,sg;float stars;V fc;float fd,vol;float expo,sat,con;V tint;float time,grey,glowEdge,bloom,vig,spp,split,x0,scope;std::vector<std::pair<V,float>>sph;std::vector<Light>L;std::vector<Inst>I;RTCScene S;};
static inline V xf(const float*M,V p){return V(M[0]*p.x+M[1]*p.y+M[2]*p.z+M[3],M[4]*p.x+M[5]*p.y+M[6]*p.z+M[7],M[8]*p.x+M[9]*p.y+M[10]*p.z+M[11]);}
static inline V xn(const float*N,V p){return norm(V(N[0]*p.x+N[1]*p.y+N[2]*p.z,N[3]*p.x+N[4]*p.y+N[5]*p.z,N[6]*p.x+N[7]*p.y+N[8]*p.z));}
static void nmat(const float*M,float*N){ // مصفوفة العوامل المرافقة
 V a(M[0],M[4],M[8]),b(M[1],M[5],M[9]),c(M[2],M[6],M[10]);V x=cross(b,c),y=cross(c,a),z=cross(a,b);float s=dot(a,x)<0?-1:1;
 N[0]=x.x*s;N[1]=y.x*s;N[2]=z.x*s;N[3]=x.y*s;N[4]=y.y*s;N[5]=z.y*s;N[6]=x.z*s;N[7]=y.z*s;N[8]=z.z*s;}
static bool invA(const float*M,float*R){V a(M[0],M[4],M[8]),b(M[1],M[5],M[9]),c(M[2],M[6],M[10]),t(M[3],M[7],M[11]);V x=cross(b,c),y=cross(c,a),z=cross(a,b);float d=dot(a,x);if(fabsf(d)<1e-14f)return false;V k(1/d);x=x*k;y=y*k;z=z*k;R[0]=x.x;R[1]=x.y;R[2]=x.z;R[3]=-dot(x,t);R[4]=y.x;R[5]=y.y;R[6]=y.z;R[7]=-dot(y,t);R[8]=z.x;R[9]=z.y;R[10]=z.z;R[11]=-dot(z,t);return true;}
static RTCScene mkscene(const std::vector<V>&p,int nt,bool solid,const std::vector<char>*skip=0){RTCScene s=rtcNewScene(dev);rtcSetSceneBuildQuality(s,RTC_BUILD_QUALITY_HIGH);RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_TRIANGLE);
 float*v=(float*)rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,12,p.size());memcpy(v,p.data(),p.size()*12);unsigned*ix=(unsigned*)rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,12,nt);for(int i=0;i<nt*3;i++)ix[i]=i;
 if(skip)for(int i=0;i<nt;i++)if((*skip)[i])ix[i*3+1]=ix[i*3+2]=ix[i*3];rtcSetGeometryMask(g,~0u);rtcCommitGeometry(g);rtcAttachGeometry(s,g);rtcReleaseGeometry(g);rtcCommitScene(s);return s;}
struct Hit{bool ok;float t;V p,n,ng,op;V alb;float rough,metal;V em;int kind;int inst;V tintc;float al;};
static thread_local int pxid;static bool gChk=false;
static inline V texs_(const Tex&T,float u,float v,float&a){float x=cl(u)*(T.w-1),y=cl(1-v)*(T.h-1);int x0=(int)x,y0=(int)y,x1=std::min(x0+1,T.w-1),y1=std::min(y0+1,T.h-1);float fx=x-x0,fy=y-y0;float r[4];for(int k=0;k<4;k++){float A=T.d[(y0*T.w+x0)*4+k],B=T.d[(y0*T.w+x1)*4+k],C=T.d[(y1*T.w+x0)*4+k],D=T.d[(y1*T.w+x1)*4+k];r[k]=((A*(1-fx)+B*fx)*(1-fy)+(C*(1-fx)+D*fx)*fy)/255.f;}a=r[3];return V(r[0]*r[0]*(.3f+.7f*r[0]),r[1]*r[1]*(.3f+.7f*r[1]),r[2]*r[2]*(.3f+.7f*r[2]));}
static Hit trace(const Fr&F,V o,V d,float tn,float tf){RTCRayHit r;r.ray.org_x=o.x;r.ray.org_y=o.y;r.ray.org_z=o.z;r.ray.dir_x=d.x;r.ray.dir_y=d.y;r.ray.dir_z=d.z;r.ray.tnear=tn;r.ray.tfar=tf;r.ray.time=0;r.ray.mask=~0u;r.ray.flags=0;r.hit.geomID=RTC_INVALID_GEOMETRY_ID;r.hit.instID[0]=RTC_INVALID_GEOMETRY_ID;
 rtcIntersect1(F.S,&r);Hit h;h.ok=r.hit.geomID!=RTC_INVALID_GEOMETRY_ID;if(!h.ok)return h;h.t=r.ray.tfar;h.p=o+d*V(h.t);int ii=r.hit.instID[0];const Inst&I=F.I[ii];h.inst=ii;float u=r.hit.u,v=r.hit.v,w=1-u-v;int pr=r.hit.primID;
 const Mesh*m;const V*t;int tex;float em;V n,op;
 if(I.mesh>=10000){const Group&G=groups[I.mesh-10000];const Item&it=G.it[G.ti[pr]];m=&meshes[it.mesh];V gp=G.p[pr*3]*V(w)+G.p[pr*3+1]*V(u)+G.p[pr*3+2]*V(v);op=gp;pr=G.tt[pr];n=m->n[pr*3]*V(w)+m->n[pr*3+1]*V(u)+m->n[pr*3+2]*V(v);n=xn(I.N,xn(it.N,n));t=it.t;tex=it.tex;em=it.emis*I.emis;}
 else{m=&meshes[I.mesh];op=m->p[pr*3]*V(w)+m->p[pr*3+1]*V(u)+m->p[pr*3+2]*V(v);n=m->n[pr*3]*V(w)+m->n[pr*3+1]*V(u)+m->n[pr*3+2]*V(v);n=xn(I.N,n);t=I.t;tex=I.tex;em=I.emis;}
 V ng=norm(V(r.hit.Ng_x,r.hit.Ng_y,r.hit.Ng_z));ng=xn(I.N,ng);if(dot(ng,d)>0)ng=V(0)-ng;if(dot(n,ng)<0)n=V(0)-n;if(dot(n,d)>-.02f){n=norm(n-d*V(dot(n,d)+.02f));}
 h.ng=ng;h.n=n;h.op=op;const Mat&M=mats[m->m[pr]];V c=M.slot>0?t[M.slot-1]:M.c;h.rough=M.rough;h.metal=M.metal;h.kind=M.kind;h.em=V(0);
 if(M.kind>=3){float fu=m->uv[pr*6]*w+m->uv[pr*6+2]*u+m->uv[pr*6+4]*v,fv=m->uv[pr*6+1]*w+m->uv[pr*6+3]*u+m->uv[pr*6+5]*v;if(tex>=0&&tex<(int)texs.size()){float a;V q=texs_(texs[tex],fu,fv,a);c=mix(c,q,a);}if(M.kind==4){h.em=c*V(M.emis*em);}h.kind=0;if(M.kind==5){float a=0;if(tex>=0&&tex<(int)texs.size())c=texs_(texs[tex],fu,fv,a);h.kind=5;h.metal=0;h.rough=1;h.al=a;}}
 if(M.px>0){float s=16;int X=(int)floorf(op.x*s+.01f),Y=(int)floorf(op.y*s+.01f),Z=(int)floorf(op.z*s+.01f);float q=hash3(X,Y,Z)-.5f;float q2=hash3(X>>2,Y>>2,Z>>2)-.5f;c=c*V(1+M.px*(q*1.1f+q2*.7f));}
 if(F.grey>0&&!(I.flags&1)){float k=1,e=0;for(auto&s:F.sph){float dd=len(h.p-s.first)-s.second;k=std::min(k,ss(-.15f,.15f,dd));e=std::max(e,expf(-fabsf(dd)*2.2f));}V g(lum(c));g=g*V(.9f,.95f,1.02f);c=mix(c,g,k*F.grey);if(F.glowEdge>0)h.em=h.em+V(1.f,.85f,.5f)*V(e*F.glowEdge);}
 if(M.emis>0&&M.kind!=4)h.em=h.em+c*V(M.emis*em);
 h.alb=c;return h;}
static inline bool occl(const Fr&F,V o,V d,float tf){RTCRay r;r.org_x=o.x;r.org_y=o.y;r.org_z=o.z;r.dir_x=d.x;r.dir_y=d.y;r.dir_z=d.z;r.tnear=.002f;r.tfar=tf;r.time=0;r.mask=1u;r.flags=0;rtcOccluded1(F.S,&r);return r.tfar<0;}
static inline float dk(const Fr&F,V p){return F.split>0?1-F.split*ss(-.6f,.6f,p.x-F.x0-.35f*sinf(p.z*.9f)):1.f;}
static V sky0(const Fr&F,V d,bool prim);
static V sky(const Fr&F,V d,bool prim){if(F.split<=0)return sky0(F,d,prim);float k=F.split*ss(-.05f,.07f,d.x-(F.x0-F.cp.x)/260.f);V c=sky0(F,d,prim);float h=cl(d.y,0,1);V n=mix(V(.035f,.075f,.20f),V(.006f,.012f,.045f),powf(h,.5f));if(prim&&h>0){V q=d*V(150);int X=floorf(q.x),Y=floorf(q.y),Z=floorf(q.z);float r=hash3(X,Y,Z);if(r>.993f){V ce=V(X+.5f,Y+.5f,Z+.5f);n=n+V(1.f,.95f,.85f)*V((r-.993f)*500*ss(.55f,.1f,len(q-ce)));}}return mix(c,n,k);}
static V sky0(const Fr&F,V d,bool prim){float h=cl(d.y,-1,1);V c=h>0?mix(F.sh,F.st,powf(h,.6f)):mix(F.sh,F.sg,cl(-h*4));float s=std::max(0.f,dot(d,F.sd));c=c+F.sc*V(.045f*powf(s,18)+.10f*powf(s,220));if(prim){c=c+F.sc*V(5*ss(.9994f,.9997f,s));if(F.stars>0&&h>0){V q=d*V(150);int X=floorf(q.x),Y=floorf(q.y),Z=floorf(q.z);float r=hash3(X,Y,Z);if(r>.9945f){V ce=V(X+.5f,Y+.5f,Z+.5f);float dd=len(q-ce);c=c+V(1.f,.95f,.85f)*V(F.stars*(r-.9945f)*400*ss(.55f,.1f,dd));}}}return c;}
static inline V cosdir(V n,Rng&R){float a=6.2831853f*R.f(),z=1-2*R.f(),r=sqrtf(std::max(0.f,1-z*z));return norm(n+V(r*cosf(a),r*sinf(a),z)*V(.999f));}
static inline V cone(V d,float a,Rng&R){float p=6.2831853f*R.f(),r=a*sqrtf(R.f());V u=norm(fabsf(d.y)<.9f?cross(d,V(0,1,0)):cross(d,V(1,0,0))),v=cross(d,u);return norm(d+u*V(r*cosf(p))+v*V(r*sinf(p)));}
static V direct(const Fr&F,const Hit&h,V vd,Rng&R,V o){V c(0);float nl=dot(h.n,F.sd)*dk(F,h.p);if(nl>1e-3f&&lum(F.sc)>1e-4f){V d=cone(F.sd,F.sa,R);if(!occl(F,o,d,1e6f)){c=c+F.sc*V(nl);if(h.rough<.75f){V hv=norm(d-vd);float e=2/(h.rough*h.rough+.02f);c=c+F.sc*V(nl*powf(std::max(0.f,dot(h.n,hv)),e)*(e+2)*.045f*(.3f+h.metal));}}}
 int n=F.L.size();if(n){float w[64],s=0;n=std::min(n,64);for(int i=0;i<n;i++){V d=F.L[i].p-h.p;float d2=dot(d,d)+.05f;float k=lum(F.L[i].c)/d2;V dn=norm(d);float nl=dot(h.n,dn);if(nl<=0)k=0;if(F.L[i].cs>-1){float q=dot(V(0)-dn,F.L[i].d);k*=ss(F.L[i].cs,F.L[i].cs+.12f,q);}w[i]=k;s+=k;}
  if(s>1e-5f){float r=R.f()*s;int i=0;while(i<n-1&&r>w[i])r-=w[i++];if(w[i]>0){const Light&L=F.L[i];float a=6.283f*R.f(),z=1-2*R.f(),q=sqrtf(1-z*z);V lp=L.p+V(q*cosf(a),q*sinf(a),z)*V(L.r);V d=lp-h.p;float D=len(d);d=d*V(1/D);float nl=std::max(0.f,dot(h.n,d));if(nl>0&&!occl(F,o,d,D-.01f)){V e=L.c*V(1/(D*D+.05f));if(L.cs>-1)e=e*V(ss(L.cs,L.cs+.12f,dot(V(0)-d,L.d)));V k=e*V(nl*s/w[i]);c=c+k;if(h.rough<.6f){V hv=norm(d-vd);float ex=2/(h.rough*h.rough+.02f);c=c+k*V(powf(std::max(0.f,dot(h.n,hv)),ex)*(ex+2)*.03f);}}}}}
 return c;}
static inline V fogmix(const Fr&F,V c,float t){float k=1-expf(-t*F.fd);return mix(c,F.fc,k);}
static V lite(const Fr&F,const Hit&h,V d,Rng&R){V o=h.p+h.ng*V(.004f);if(h.kind==2)return F.sh*V(.5f);V e=direct(F,h,d,R,o);V a=mix(F.sg*V(.6f),mix(F.sh,F.st,.5f),h.n.y*.5f+.5f)*V(.42f*std::max(dk(F,h.p),.24f));return h.alb*(e+a)*V(1)+h.em;}
static V clampl(V c,float m){float l=lum(c);return l>m?c*V(m/l):c;}
struct Px{V c,a,n;float z;V op;int inst;float refl;int gl=0;};
static V waterN(const Fr&F,V p){float t=F.time;float x=p.x,z=p.z;float a=cosf(x*1.7f+t*1.6f+z*.6f)*.05f+cosf(z*2.3f-t*1.3f+x*.9f)*.05f+cosf((x+z)*4.1f+t*2.2f)*.03f,b=sinf(z*1.5f+t*1.4f)*.05f+cosf(x*2.9f-z*1.1f+t*1.9f)*.045f+sinf((z-x)*5.3f+t*2.6f)*.025f;return norm(V(a,1,b));}
static V shade(const Fr&F,V o,V d,Rng&R,Px*P){V thr(1),acc(0);float dist=0;int gd_=0;
 for(int k=0;k<4;k++){Hit h=trace(F,o,d,.002f,1e6f);
  if(k==0&&F.vol>0&&!gd_){float tm=std::min(h.ok?h.t:60.f,60.f);float t=R.f()*tm;V q=o+d*V(t);V v(0);if(lum(F.sc)>1e-4f&&!occl(F,q,F.sd,1e6f))v=F.sc*V(.35f+1.4f*powf(std::max(0.f,dot(d,F.sd)),6));int n=F.L.size();if(n){int i=std::min(n-1,(int)(R.f()*n));const Light&L=F.L[i];V e=L.p-q;float D2=dot(e,e)+.3f,D=sqrtf(D2);e=e*V(1/D);float s=1;if(L.cs>-1)s=ss(L.cs,L.cs+.12f,dot(V(0)-e,L.d));if(s>0&&!occl(F,q,e,D-.02f))v=v+L.c*V(s*n*.25f/D2);}acc=acc+clampl(v,6)*V(F.vol*tm*.02f);}
  if(!h.ok){V s=sky(F,d,k==0);if(P&&P->inst<0&&P->a.x<0){P->a=V(1);P->n=V(0);P->z=1e6f;P->op=d;}acc=acc+thr*(k==0?s:clampl(s,8));break;}
  if(h.kind==5){if(R.f()>h.al){o=h.p+d*V(.002f);dist+=h.t;k--;if(++gd_>12)break;continue;}h.kind=0;}
  dist+=h.t;bool gl=h.kind==1,wa=h.kind==2;
  if(gl){V n=h.n;float c=fabsf(dot(n,d));float fr=.05f+.95f*powf(1-c,5);fr=std::min(fr,.42f);if(P&&P->refl<.2f)P->refl=.2f;if(k==0&&!P==0&&P->gl==0){P->gl=1;V rd=norm(d-n*V(2*dot(n,d)));Hit q=trace(F,h.p+h.ng*V(.003f),rd,.002f,1e6f);if(q.ok&&q.kind==5)q.ok=false;V rc=q.ok?fogmix(F,lite(F,q,rd,R),q.t):sky(F,rd,false);acc=acc+thr*clampl(rc,5)*V(fr);thr=thr*V(1-fr);}thr=thr*mix(V(1),h.alb,.13f);acc=acc+thr*h.em;
   // خدوش وضباب خفيف على الزجاج
   if(k==0){V e=direct(F,h,d,R,h.p+h.ng*V(.004f));acc=acc+h.alb*clampl(e,4)*V(.012f);}o=h.p+d*V(.003f);continue;}
  if(P&&P->a.x<0){P->a=h.alb;P->n=h.n;P->z=dist;P->op=h.op;P->inst=h.inst;}
  if(wa){V n=waterN(F,h.p);if(h.ng.y<.5f){n=norm(h.ng+V(n.x,0,n.z)*V(.8f));}float c=fabsf(dot(n,d));float fr=.03f+.97f*powf(1-c,5);if(P)P->refl=.5f;V rd=norm(d-n*V(2*dot(n,d)));if(rd.y<.02f&&h.ng.y>.5f)rd.y=.02f;Hit q=trace(F,h.p+h.ng*V(.01f),rd,.002f,1e6f);V rc=q.ok?fogmix(F,lite(F,q,rd,R),q.t):sky(F,rd,false);rc=clampl(rc,6);V hv=norm(F.sd-d);float sp=powf(std::max(0.f,dot(n,hv)),260)*6;V e=direct(F,h,d,R,h.p+h.ng*V(.01f));V am=mix(F.sh,F.st,.5f)*V(.6f);V bc=h.alb*(e*V(.5f)+am);acc=acc+thr*fogmix(F,mix(bc,rc,fr)+F.sc*V(sp)+h.em,dist);break;}
  V so=h.p+h.ng*V(.003f+.0004f*dist);V c=h.em;V e=direct(F,h,d,R,so);
  if(!gChk||((pxid+F.idx)&1)){V gd=cosdir(h.n,R);Hit q=trace(F,so,gd,.002f,1e6f);V g=q.ok?(q.kind==1?mix(F.sh,F.st,.5f)*V(.7f):lite(F,q,gd,R)):sky(F,gd,false)*mix(V(.40f,.52f,.80f),V(1),dk(F,h.p));e=e+clampl(g,3.5f)*V(gChk?2.f:1.f);}
  c=c+h.alb*e*V(1-.6f*h.metal);
  if(h.rough<.45f){float cs=fabsf(dot(h.n,d));float fr=(h.metal>.5f?.65f:.04f)+(h.metal>.5f?.35f:.5f)*powf(1-cs,5);if(P)P->refl=std::max(P->refl,h.metal>.5f?.35f:.1f);V rd=cone(norm(d-h.n*V(2*dot(h.n,d))),h.rough*h.rough*1.2f,R);if(dot(rd,h.ng)>0){Hit q=trace(F,so,rd,.002f,1e6f);V rc=q.ok?fogmix(F,lite(F,q,rd,R),q.t):sky(F,rd,false);c=c+clampl(rc,5)*V(fr)*(h.metal>.5f?h.alb:V(1));}}
  acc=acc+thr*fogmix(F,c,dist);break;}
 return acc;}
static FILE*fi;static float rf(){float x;if(fread(&x,4,1,fi)!=1){fprintf(stderr,"eof\n");exit(2);}return x;}static int ri(){int x;if(fread(&x,4,1,fi)!=1)exit(3);return x;}static V rv(){float x=rf(),y=rf(),z=rf();return V(x,y,z);}
static void loadLib(const char*fn){fi=fopen(fn,"rb");if(!fi){fprintf(stderr,"no %s\n",fn);exit(1);}int nm=ri();mats.resize(nm);for(auto&m:mats){m.c=rv();m.rough=rf();m.metal=rf();m.emis=rf();m.px=rf();m.slot=ri();m.kind=ri();}int n=ri();meshes.resize(n);for(auto&m:meshes){m.nt=ri();m.p.resize(m.nt*3);m.n.resize(m.nt*3);m.uv.resize(m.nt*6);m.m.resize(m.nt);if(m.nt){size_t k=fread(m.p.data(),12,m.nt*3,fi)+fread(m.n.data(),12,m.nt*3,fi)+fread(m.uv.data(),4,m.nt*6,fi)+fread(m.m.data(),4,m.nt,fi);(void)k;}}fclose(fi);}
static void par(int n,std::function<void(int)>f){static int T=getenv("THR")?atoi(getenv("THR")):2;std::atomic<int>a(0);std::vector<std::thread>v;for(int i=0;i<T;i++)v.emplace_back([&]{for(;;){int k=a++;if(k>=n)return;f(k);}});for(auto&t:v)t.join();}
int main(int ac,char**av){ // rt lib scn outdir W H [from-to|list]
 int W=atoi(av[4]),H=atoi(av[5]);std::string out=av[3];mkdir(out.c_str(),0755);dev=rtcNewDevice("threads=2");loadLib(av[1]);
 std::vector<std::pair<int,int>>rg;bool list=false;if(ac>6){char*s=strtok(av[6],",");while(s){int a,b;if(sscanf(s,"%d-%d",&a,&b)==2)rg.push_back({a,b});else{rg.push_back({atoi(s),atoi(s)});list=true;}s=strtok(0,",");}}
 oidn::DeviceRef od=oidn::newDevice(oidn::DeviceType::CPU);od.set("numThreads",getenv("THR")?atoi(getenv("THR")):2);od.set("setAffinity",false);od.commit();
 size_t N=W*H;oidn::BufferRef bc=od.newBuffer(N*12),ba=od.newBuffer(N*12),bn=od.newBuffer(N*12),bo=od.newBuffer(N*12);V*col=(V*)bc.getData(),*alb=(V*)ba.getData(),*nor=(V*)bn.getData(),*res=(V*)bo.getData();
 oidn::FilterRef fl=od.newFilter("RT");fl.setImage("color",bc,oidn::Format::Float3,W,H);fl.setImage("albedo",ba,oidn::Format::Float3,W,H);fl.setImage("normal",bn,oidn::Format::Float3,W,H);fl.setImage("output",bo,oidn::Format::Float3,W,H);fl.set("hdr",true);fl.set("quality",getenv("HQ")?oidn::Quality::High:oidn::Quality::Fast);fl.commit();
 struct HP{V L;float n,z;V nn;int key;};std::vector<HP>h0(N),h1(N);std::vector<Px>px(N);
 fi=fopen(av[2],"rb");int nt=ri();texs.resize(nt);for(auto&t:texs){t.w=ri();t.h=ri();t.d.resize(t.w*t.h*4);size_t k=fread(t.d.data(),1,t.d.size(),fi);(void)k;}
 int ng=ri();groups.resize(ng);std::vector<bool>built(ng,false);for(auto&g:groups){int n=ri();g.it.resize(n);for(auto&i:g.it){i.mesh=ri();for(float&f:i.M)f=rf();for(V&t:i.t)t=rv();i.tex=ri();i.emis=rf();nmat(i.M,i.N);}}
 auto buildG=[&](int k){if(built[k])return;built[k]=true;Group&g=groups[k];for(size_t a=0;a<g.it.size();a++){Mesh&m=meshes[g.it[a].mesh];for(int t=0;t<m.nt;t++){g.ti.push_back(a);g.tt.push_back(t);for(int j=0;j<3;j++)g.p.push_back(xf(g.it[a].M,m.p[t*3+j]));}}
  std::vector<char>gl(g.ti.size());bool any=false;g.sc=mkscene(g.p,g.ti.size(),true);};
 Fr prev;bool hasPrev=false;V pcp,pr,pu,pf;float ptn=0;std::unordered_map<int,int>pk;int done=0;auto t0=std::chrono::steady_clock::now();
 // المشاهد الزجاجية ما ترمي ظل: ننطي كل عنصر بيه زجاج قناع 2
 std::vector<char>glm(meshes.size());for(size_t i=0;i<meshes.size();i++){for(int m:meshes[i].m)if(mats[m].kind==1||mats[m].kind==4&&0)glm[i]=1;}
 for(;;){int idx;if(fread(&idx,4,1,fi)!=1||idx<0)break;Fr F;F.idx=idx;F.cut=ri();F.cp=rv();F.cl_=rv();F.roll=rf();F.fov=rf();F.focus=rf();F.apert=rf();F.sd=norm(rv());F.sc=rv();F.sa=rf();F.st=rv();F.sh=rv();F.sg=rv();F.stars=rf();F.fc=rv();F.fd=rf();F.vol=rf();F.expo=rf();F.sat=rf();F.con=rf();F.tint=rv();F.time=rf();F.grey=rf();F.glowEdge=rf();F.bloom=rf();F.vig=rf();F.spp=rf();F.split=rf();F.x0=rf();F.scope=rf();int ns=ri();for(int i=0;i<ns;i++){V p=rv();float r=rf();F.sph.push_back({p,r});}int nl=ri();for(int i=0;i<nl;i++){Light L;L.p=rv();L.c=rv();L.r=rf();L.d=norm(rv());L.cs=rf();F.L.push_back(L);}int ni=ri();F.I.resize(ni);for(auto&I:F.I){I.mesh=ri();for(float&f:I.M)f=rf();for(V&t:I.t)t=rv();I.tex=ri();I.emis=rf();I.key=ri();I.flags=ri();}
  bool want=rg.empty();for(auto&r:rg)if(idx>=r.first&&idx<=r.second)want=true;char fn[512];snprintf(fn,512,"%s/f%05d.jpg",out.c_str(),idx);struct stat stt;bool have=stat(fn,&stt)==0&&stt.st_size>0;if(!want||have){hasPrev=false;continue;}
  F.S=0;RTCScene top=rtcNewScene(dev);rtcSetSceneBuildQuality(top,RTC_BUILD_QUALITY_MEDIUM);std::unordered_map<int,int>ck;
  std::vector<Inst>keep;for(auto&I:F.I){float iv[12];if(invA(I.M,iv))keep.push_back(I);}F.I.swap(keep);
  for(size_t i=0;i<F.I.size();i++){Inst&I=F.I[i];nmat(I.M,I.N);RTCScene s;bool glass=false;if(I.mesh>=10000){buildG(I.mesh-10000);s=groups[I.mesh-10000].sc;for(auto&a:groups[I.mesh-10000].it){glass=glm[a.mesh];break;}}else{Mesh&m=meshes[I.mesh];if(!m.sc)m.sc=mkscene(m.p,m.nt,true);s=m.sc;glass=glm[I.mesh];}
   RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_INSTANCE);rtcSetGeometryInstancedScene(g,s);rtcSetGeometryTransform(g,0,RTC_FORMAT_FLOAT3X4_ROW_MAJOR,I.M);rtcSetGeometryMask(g,(glass||(I.flags&2))?2u:3u);rtcCommitGeometry(g);rtcAttachGeometryByID(top,g,i);rtcReleaseGeometry(g);ck[I.key]=i;I.hasP=false;if(hasPrev&&!F.cut){auto it=pk.find(I.key);if(it!=pk.end()&&prev.I[it->second].mesh==I.mesh){memcpy(I.P,prev.I[it->second].M,48);I.hasP=true;}}}
  rtcCommitScene(top);F.S=top;
  V f=norm(F.cl_-F.cp),r=norm(cross(f,V(0,1,0))),u=cross(r,f);{float c=cosf(F.roll),s=sinf(F.roll);V a=r*V(c)+u*V(s);u=u*V(c)-r*V(s);r=a;}float tn=tanf(F.fov*.5f*3.14159265f/180);bool hist=hasPrev&&!F.cut;int spp=(int)F.spp;if(!hist)spp=std::max(spp*3,6);if(list)spp=std::max(spp,8);
  auto samp=[&](int x,int y,float jx,float jy,Rng&R,Px&P){float sx=((x+jx)/W*2-1)*tn*W/H,sy=(1-(y+jy)/H*2)*tn;V d=norm(f+r*V(sx)+u*V(sy)),o=F.cp;if(F.apert>0){float a=6.283f*R.f(),q=F.apert*sqrtf(R.f());V fp=o+d*V(F.focus/dot(d,f));o=o+r*V(q*cosf(a))+u*V(q*sinf(a));d=norm(fp-o);}P.a=V(-1);P.inst=-1;P.refl=0;P.gl=0;P.z=1e6f;pxid=x+y;V L=shade(F,o,d,R,&P);if(!(L.x>=0&&L.y>=0&&L.z>=0))L=V(0);if(P.a.x<0){P.a=V(.5f);P.n=V(0);}P.c=clampl(L,30);};
  gChk=hist&&!list;
  static const float RG[8][2]={{.375f,.125f},{.875f,.375f},{.125f,.625f},{.625f,.875f},{.2f,.2f},{.8f,.2f},{.2f,.8f},{.8f,.8f}};
  int base=hist?std::max(1,(int)F.spp-1):4;if(list)base=8;if(F.apert>0)base=std::max(base,2);
  par(H,[&](int y){for(int x=0;x<W;x++){size_t k=y*W+x;Rng R(x,y,idx*7+1);V c(0),a(0),n(0);Px b;float rf_=0;for(int s=0;s<base;s++){Px P;float jx=.5f,jy=.5f;if(base>1){jx=RG[s&7][0];jy=RG[s&7][1];}samp(x,y,jx,jy,R,P);c=c+P.c;a=a+P.a;n=n+P.n;rf_=std::max(rf_,P.refl);if(!s)b=P;}V iv(1.f/base);px[k]=b;px[k].c=c*iv;px[k].a=a*iv;px[k].n=n*iv;px[k].refl=rf_;}});
  auto tA=std::chrono::steady_clock::now();if(base<4){static std::vector<char>ed;ed.assign(N,0);par(H,[&](int y){for(int x=0;x<W;x++){size_t k=y*W+x;const Px&p=px[k];auto df=[&](size_t j){const Px&q=px[j];if(q.inst!=p.inst)return true;if(p.inst<0)return false;if(dot(q.n,p.n)<.9f)return true;if(fabsf(q.z-p.z)>.03f*p.z+.02f)return true;V e=q.a-p.a;return fabsf(e.x)+fabsf(e.y)+fabsf(e.z)>.30f;};if((x&&df(k-1))||(x<W-1&&df(k+1))||(y&&df(k-W))||(y<H-1&&df(k+W)))ed[k]=1;}});
   par(H,[&](int y){for(int x=0;x<W;x++){size_t k=y*W+x;if(!ed[k])continue;Rng R(x,y,idx*13+5);V c(0),a(0),n(0);for(int s=0;s<4;s++){Px P;samp(x,y,RG[s][0],RG[s][1],R,P);c=c+P.c;a=a+P.a;n=n+P.n;}Px&b=px[k];float w=base;V iv(1/(w+4));b.c=(b.c*V(w)+c)*iv;b.a=(b.a*V(w)+a)*iv;b.n=(b.n*V(w)+n)*iv;}});}
  par(H,[&](int y){for(int x=0;x<W;x++){size_t k=y*W+x;Px&P=px[k];V ad(std::max(P.a.x,.04f),std::max(P.a.y,.04f),std::max(P.a.z,.04f));V L=P.c/ad;HP&o=h1[k];o.n=1;o.key=P.inst<0?-1:F.I[P.inst].key;o.z=P.z;o.nn=P.n;
    if(hist){V wp;bool ok=true;if(P.inst<0)wp=pcp+P.op*V(1000);else if(F.I[P.inst].hasP)wp=xf(F.I[P.inst].P,P.op);else ok=false;if(ok){V d=wp-pcp;float z=dot(d,pf);if(z>.01f){float sx=dot(d,pr)/(z*ptn*W/H),sy=dot(d,pu)/(z*ptn);float fx=(sx*.5f+.5f)*W-.5f,fy=(.5f-sy*.5f)*H-.5f;int x0=floorf(fx),y0=floorf(fy);float ax=fx-x0,ay=fy-y0,sw=0,sn=0;V sl(0);float dl=len(d);for(int j=0;j<4;j++){int X=x0+(j&1),Y=y0+(j>>1);if(X<0||Y<0||X>=W||Y>=H)continue;HP&q=h0[Y*W+X];if(q.key!=o.key)continue;if(P.inst>=0&&fabsf(q.z-dl)>.04f*dl+.05f)continue;if(P.inst>=0&&dot(q.nn,P.n)<.6f)continue;float w=((j&1)?ax:1-ax)*((j>>1)?ay:1-ay);sw+=w;sl=sl+q.L*V(w);sn+=q.n*w;}
       if(sw>.05f){sl=sl*V(1/sw);sn/=sw;float mx=P.refl>.4f?2.5f:P.refl>.05f?5:9;o.n=std::min(sn+1,mx);L=mix(sl,L,1/o.n);}}}}
    o.L=L;col[k]=L*ad;alb[k]=V(cl(P.a.x),cl(P.a.y),cl(P.a.z));nor[k]=P.n;}});
  auto tB=std::chrono::steady_clock::now();fl.execute();auto tC=std::chrono::steady_clock::now();if(getenv("PROF")){int ne=0;for(size_t i=0;i<N;i++){}printf("edge+acc %.2f oidn %.2f\n",std::chrono::duration<double>(tB-tA).count(),std::chrono::duration<double>(tC-tB).count());}const char*er;if(od.getError(er)!=oidn::Error::None)fprintf(stderr,"oidn %s\n",er);
  std::swap(h0,h1);pcp=F.cp;pr=r;pu=u;pf=f;ptn=tn;pk=ck;rtcReleaseScene(top);prev=F;hasPrev=true;
  // توهّج + لون
  int w2=W/4,h2=H/4;std::vector<V>B(w2*h2,V(0));if(F.bloom>0){for(int y=0;y<h2;y++)for(int x=0;x<w2;x++){V s(0);for(int j=0;j<16;j++){V c=res[(y*4+(j>>2))*W+x*4+(j&3)]*V(F.expo);float l=lum(c);s=s+c*V(std::max(0.f,l-1.0f)/std::max(l,1e-4f));}B[y*w2+x]=clampl(s*V(1/16.f),6);}
   auto blur=[&](std::vector<V>&A,int r){std::vector<V>T(A.size());for(int p=0;p<2;p++){for(int y=0;y<h2;y++){V s(0);for(int x=-r;x<=r;x++)s=s+A[y*w2+std::min(std::max(x,0),w2-1)];for(int x=0;x<w2;x++){T[y*w2+x]=s*V(1.f/(2*r+1));s=s+A[y*w2+std::min(x+r+1,w2-1)]-A[y*w2+std::max(x-r,0)];}}for(int x=0;x<w2;x++){V s(0);for(int y=-r;y<=r;y++)s=s+T[std::min(std::max(y,0),h2-1)*w2+x];for(int y=0;y<h2;y++){A[y*w2+x]=s*V(1.f/(2*r+1));s=s+T[std::min(y+r+1,h2-1)*w2+x]-T[std::max(y-r,0)*w2+x];}}}};
   std::vector<V>B2=B;blur(B,3);blur(B2,14);for(size_t i=0;i<B.size();i++)B[i]=(B[i]*V(.55f)+B2[i]*V(.75f))*V(F.bloom);}
  std::vector<uint8_t>im(N*3);par(H,[&](int y){for(int x=0;x<W;x++){V c=res[y*W+x]*V(F.expo);float bx=std::max(0.f,(x-1.5f)/4),by=std::max(0.f,(y-1.5f)/4);int x0=std::min((int)bx,w2-1),y0=std::min((int)by,h2-1),x1=std::min(x0+1,w2-1),y1=std::min(y0+1,h2-1);float ax=bx-(int)bx,ay=by-(int)by;c=c+(B[y0*w2+x0]*V(1-ax)+B[y0*w2+x1]*V(ax))*V(1-ay)+(B[y1*w2+x0]*V(1-ax)+B[y1*w2+x1]*V(ax))*V(ay);
    c=c*F.tint;float dx=(x+.5f)/W*2-1,dy=(y+.5f)/H*2-1;c=c*V(1-F.vig*cl((dx*dx*.55f+dy*dy*.6f)-.15f));if(F.scope>0){float ax_=dx*W/H,rr=sqrtf(ax_*ax_+(dy+.12f)*(dy+.12f));c=c*V(ss(F.scope,F.scope-.035f,rr))+V(.02f,.03f,.05f)*V(ss(F.scope-.01f,F.scope+.02f,rr)*.35f);}V o;float*q=&c.x,*z=&o.x;for(int i=0;i<3;i++){float v=std::max(0.f,q[i])*.82f;v=(v*(2.35f*v+.05f))/(v*(2.2f*v+.62f)+.12f);z[i]=v;}float l=lum(o);o=mix(V(l),o,F.sat);for(int i=0;i<3;i++){float v=cl(z[i]);v=v<=.0031308f?v*12.92f:1.055f*powf(v,1/2.4f)-.055f;v=cl(.5f+(v-.5f)*F.con);float dt=(hash3(x,y,i)-.5f);im[(y*W+x)*3+i]=(uint8_t)cl(v*255+.5f+dt*.7f,0,255);}}});
  std::string tmp=std::string(fn)+".tmp";stbi_write_jpg(tmp.c_str(),W,H,3,im.data(),95);rename(tmp.c_str(),fn);done++;}
 double s=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();printf("done %d frames %.2f s/frame\n",done,s/std::max(1,done));fflush(stdout);_Exit(0);}
