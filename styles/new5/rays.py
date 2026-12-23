import cv2,numpy as np,sys
a=cv2.imread('out/s4_full.png').astype(np.float32)/255; h,w=a.shape[:2]; cy,cx=int(h*.215),w//2; q=cv2.resize(a,(w//4,h//4),interpolation=3); m=np.clip(q-.18,0,1)*1.3; m[int(h*.42)//4:]*=.15; s=np.zeros_like(q)
for i in range(40): k=1+i*.030; M=np.float32([[k,0,cx/4*(1-k)],[0,k,cy/4*(1-k)]]); s+=cv2.warpAffine(m,M,(w//4,h//4))*(1-i/40)
s=cv2.GaussianBlur(s/20,(0,0),3); s=cv2.resize(s,(w,h)); a=1-(1-a)*(1-np.clip(s*.42,0,.6)); v=cv2.cvtColor(np.clip(a,0,1),cv2.COLOR_BGR2HSV); H,S,V=cv2.split(v); k=np.clip((H-7)/7,0,1)*np.clip((34-H)/6,0,1)*np.clip((V-.35)*4,0,1)*np.clip((S-.18)*5,0,1); k[int(h*.76):]*=.3; H=H+k*11; S=np.clip(S*(1+.35*k),0,1); a=cv2.cvtColor(cv2.merge([H,S,V]),cv2.COLOR_HSV2BGR); cv2.imwrite('out/s4_r.png',np.clip(a*255,0,255))
