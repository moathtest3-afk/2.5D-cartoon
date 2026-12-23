#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint32_t S=7; static float rnd(){S^=S<<13;S^=S>>17;S^=S<<5;return (S&0xffffff)/16777216.f;}
/* cv: canvas rgb, hh: paint height, ref: target rgb, ori: stroke angle, id: object index, det: detail 0..1 */
void layer(int W,int H,float*cv,float*hh,const float*ref,const float*ori,const uint8_t*id,const float*det,float R,float len,float step,float dmin,float thr,float jit,float relief,uint32_t seed){
  S=seed; int gw=W/step+2,gh=H/step+2,n=gw*gh; int*ord=malloc(n*4); for(int i=0;i<n;i++)ord[i]=i; for(int i=n-1;i>0;i--){int j=rnd()*(i+1);int t=ord[i];ord[i]=ord[j];ord[j]=t;}
  float*mk=calloc(W*H,4),*ms=malloc(W*H*4L),*mg=malloc(W*H*4L); float br[64];
  for(int q=0;q<n;q++){ float x=(ord[q]%gw+rnd()-.5f)*step,y=(ord[q]/gw+rnd()-.5f)*step; int X=x,Y=y; if(X<0||Y<0||X>=W||Y>=H)continue; int k=Y*W+X; if(det[k]<dmin)continue;
    const float*c0=ref+3*k; float e=0; for(int c=0;c<3;c++)e+=fabsf(cv[3*k+c]-c0[c]); if(thr>0&&e<thr)continue;
    int me=id[k]; float r=R*(.75f+.5f*rnd()),L=len*(.6f+.8f*rnd()); float px[40],py[40]; int m=0; float ax=x,ay=y,pdx=0,pdy=0;
    /* walk backwards first, then forwards, so the seed is mid-stroke */
    float bx[20],by[20];int nb=0,nf=0; float fx[20],fy[20]; for(int s=-1;s<=1;s+=2){ax=x;ay=y;pdx=pdy=0; int M=L/2/r+1; if(M>18)M=18; for(int i=0;i<M;i++){int xi=ax,yi=ay; if(xi<0||yi<0||xi>=W||yi>=H)break; int kk=yi*W+xi; if(id[kk]!=me)break; float d2=0;for(int c=0;c<3;c++)d2+=fabsf(ref[3*kk+c]-c0[c]); if(d2>.34f)break; if(s<0){bx[nb]=ax;by[nb++]=ay;}else{fx[nf]=ax;fy[nf++]=ay;} float a=ori[kk],dx=cosf(a)*s,dy=sinf(a)*s; if(pdx*dx+pdy*dy<0){dx=-dx;dy=-dy;} ax+=dx*r;ay+=dy*r;pdx=dx;pdy=dy;}}
    for(int i=nb-1;i>0;i--){px[m]=bx[i];py[m++]=by[i];} for(int i=0;i<nf;i++){px[m]=fx[i];py[m++]=fy[i];} if(m<1)continue; if(m==1){float a=ori[k];px[1]=px[0]+cosf(a)*r*.6f;py[1]=py[0]+sinf(a)*r*.6f;m=2;}
    float col[3],lj=(rnd()-.5f)*jit; for(int c=0;c<3;c++)col[c]=c0[c]*(1+lj)+(rnd()-.5f)*jit*.22f;
    int nbz=6+r*.55f; if(nbz>60)nbz=60; for(int i=0;i<=nbz;i++)br[i]=rnd(); float load=.6f+.4f*rnd(); float x0=1e9,y0=1e9,x1=-1e9,y1=-1e9; for(int i=0;i<m;i++){x0=fminf(x0,px[i]);x1=fmaxf(x1,px[i]);y0=fminf(y0,py[i]);y1=fmaxf(y1,py[i]);}
    float T=m-1; int a0=fmaxf(0,x0-r-2),a1=fminf(W-1,x1+r+2),b0=fmaxf(0,y0-r-2),b1=fminf(H-1,y1+r+2);
    for(int s=0;s<m-1;s++){float ux=px[s+1]-px[s],uy=py[s+1]-py[s],l2=ux*ux+uy*uy+1e-6f,l=sqrtf(l2); int ix0=fmaxf(0,fminf(px[s],px[s+1])-r-1),ix1=fminf(W-1,fmaxf(px[s],px[s+1])+r+1),iy0=fmaxf(0,fminf(py[s],py[s+1])-r-1),iy1=fminf(H-1,fmaxf(py[s],py[s+1])+r+1);
      for(int j=iy0;j<=iy1;j++)for(int i=ix0;i<=ix1;i++){float vx=i-px[s],vy=j-py[s],t=(vx*ux+vy*uy)/l2,tc=t<0?0:t>1?1:t; float qx=vx-tc*ux,qy=vy-tc*uy,d=sqrtf(qx*qx+qy*qy)/r; if(d>=1.05f)continue; int kk=j*W+i; if(1.06f-d<=mk[kk])continue; mk[kk]=1.06f-d; float cr=ux*vy-uy*vx; ms[kk]=cr<0?-d:d; mg[kk]=(s+tc)/T; }}
    for(int j=b0;j<=b1;j++)for(int i=a0;i<=a1;i++){int kk=j*W+i; if(mk[kk]<=0)continue; float d=1.06f-mk[kk],sg=ms[kk],g=mg[kk]; mk[kk]=0; float b=(sg*.5f+.5f)*nbz; int bi=b<0?0:b>=nbz?nbz-1:b; float bf=b-bi; if(bf<0)bf=0;if(bf>1)bf=1; bf=bf*bf*(3-2*bf); float bv=br[bi]*(1-bf)+br[bi+1]*bf;
        float dry=g>.55f?(g-.55f)/.45f:0; float a=(1.05f-d)*r*.9f; a=a>1?1:a; float dr=1-dry*1.15f*(1-load*.5f)*(bv<.5f?1:.25f); a*=dr<0?0:dr; if(id[kk]!=me)a*=.25f; float sh=1+(bv-.5f)*.26f*(jit*3>1?1:jit*3); for(int c=0;c<3;c++)cv[3*kk+c]+=(col[c]*sh-cv[3*kk+c])*a;
        float ridge=d>.72f?1-(d-.72f)*2.6f:.62f+.38f*(d/.72f)*(d/.72f); float hv=relief*r*load*ridge*(.55f+.6f*bv)*(1-.35f*g); hh[kk]+=(hv-hh[kk]*.65f)*a; }
  } free(mk);free(ms);free(mg);free(ord);}
