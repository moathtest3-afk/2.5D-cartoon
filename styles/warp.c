// Move the camera over a finished picture: every pixel knows its place in the world, so we redraw it as a tiny mesh.
// gcc -O3 -march=native -ffast-math -shared -fPIC -o warp.so warp.c -lm
#include <math.h>
#include <stdlib.h>
#include <string.h>
// col: W*H*4 premultiplied, pos: W*H*3 world. cam x,y,z ; k = lens/36*H2 ; s = shift*H2. looks along +Y
void warp(const float*col,const float*pos,int W,int H,float cx,float cy,float cz,float k,float s,float*out,float*zb,int W2,int H2){
  float*P=malloc(sizeof(float)*W*(size_t)H*3); long n=(long)W2*H2; for(long i=0;i<n;i++) zb[i]=1e9f; memset(out,0,sizeof(float)*n*4);
  for(long i=0;i<(long)W*H;i++){ float d=pos[i*3+1]-cy; if(d<0.05f)d=0.05f; P[i*3]=W2*0.5f+(pos[i*3]-cx)/d*k-0.5f; P[i*3+1]=H2*0.5f-(pos[i*3+2]-cz)/d*k+s-0.5f; P[i*3+2]=d; }
  for(int j=0;j<H-1;j++)for(int i=0;i<W-1;i++){
    long v[4]={(long)j*W+i,(long)j*W+i+1,(long)(j+1)*W+i+1,(long)(j+1)*W+i}; float zmin=1e9,zmax=-1; int far_=0; for(int q=0;q<4;q++){ float z=P[v[q]*3+2]; if(z<zmin)zmin=z; if(z>zmax){zmax=z;far_=q;} }
    int edge=zmax>zmin*1.035f; static const int T[2][3]={{0,1,2},{0,2,3}};
    for(int t=0;t<2;t++){ const float*a=P+v[T[t][0]]*3,*b=P+v[T[t][1]]*3,*c=P+v[T[t][2]]*3; float mx=fminf(a[0],fminf(b[0],c[0])),Mx=fmaxf(a[0],fmaxf(b[0],c[0])),my=fminf(a[1],fminf(b[1],c[1])),My=fmaxf(a[1],fmaxf(b[1],c[1]));
      if(Mx<0||My<0||mx>W2-1||my>H2-1) continue; int x0=(int)ceilf(mx),x1=(int)floorf(Mx),y0=(int)ceilf(my),y1=(int)floorf(My); if(x0<0)x0=0; if(y0<0)y0=0; if(x1>W2-1)x1=W2-1; if(y1>H2-1)y1=H2-1; if(x1-x0>400||y1-y0>400) continue;
      float D=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]); if(fabsf(D)<1e-12f) continue; float iD=1.f/D; const float*ca=col+v[T[t][0]]*4,*cb=col+v[T[t][1]]*4,*cc=col+v[T[t][2]]*4,*cf=col+v[far_]*4;
      for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){ float u=((x-a[0])*(c[1]-a[1])-(c[0]-a[0])*(y-a[1]))*iD,w=((b[0]-a[0])*(y-a[1])-(x-a[0])*(b[1]-a[1]))*iD; if(u<-1e-3f||w<-1e-3f||u+w>1.001f) continue; long o=(long)y*W2+x; float z=edge?zmax*1.0005f:a[2]+(b[2]-a[2])*u+(c[2]-a[2])*w; if(z>=zb[o]) continue; zb[o]=z; float*O=out+o*4; if(edge) memcpy(O,cf,16); else for(int q=0;q<4;q++) O[q]=ca[q]+(cb[q]-ca[q])*u+(cc[q]-ca[q])*w; }
    } }
  free(P); }
