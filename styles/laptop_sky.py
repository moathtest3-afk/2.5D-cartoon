"""the sky behind the picture (same formulas as film_comp.py), saved small for the laptop file"""
from film_comp import *
i=72; t=i/FPS; cam=cam_at(t); w,h=540,960; y,x=np.mgrid[0:h,0:w].astype(f32); u=(x+0.5)/w; v=(y+0.5)/h
mx=0.5+0.0234*LK*H/W; my=0.5-(0.4477*LK-cam[3]); mr=np.hypot(u-mx,(v-my)*H/W); vv=np.clip(v+(cam[3]-0.285),0,1)[...,None]
sky=np.array([0.010,0.028,0.066],f32)*(1-vv)+np.array([0.035,0.090,0.150],f32)*vv*1.7; sky=sky+np.array([0.30,0.46,0.56],f32)*(1.05*np.exp(-(mr/0.33)**1.4))[...,None]
m=cv2.cvtColor(cv2.imread(f'{HERE}/tex/moon.png',cv2.IMREAD_UNCHANGED),cv2.COLOR_BGRA2RGBA).astype(f32)/255; q=m.shape[0]//12; m=cv2.copyMakeBorder(m,q,q,q,q,cv2.BORDER_CONSTANT,value=(0,0,0,0)); D_=int(2*0.192*w*7/6); m=cv2.GaussianBlur(cv2.resize(m,(D_,D_),interpolation=cv2.INTER_AREA),(0,0),0.8)
mm=cv2.warpAffine(m,np.float32([[1,0,mx*w-D_/2],[0,1,my*h-D_/2]]),(w,h),flags=cv2.INTER_LINEAR); sky=sky*(1-mm[...,3:])+mm[...,:3]**1.6*np.array([3.1,3.0,2.62],f32)*mm[...,3:]
n1=noise(h,w+200,8,2,6,0.58)[:,int(30+t*7):][:,:w]; band=np.clip((n1-0.50)*3.2,0,1)*np.exp(-((v-0.13)/0.16)**2); sky=sky*(1-0.62*band[...,None])+np.array([0.10,0.16,0.21],f32)*(band*np.exp(-(mr/0.62)**2))[...,None]
np.savez_compressed('laptop/sky.npz',sky=sky.astype(np.float16),moon=np.array([mx,my],f32)); print(sky.shape,os.path.getsize('laptop/sky.npz')/1e6,'MB',mx,my)
