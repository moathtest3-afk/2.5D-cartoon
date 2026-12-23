"""red shmagh: a true hound's-tooth weave -> tex/shmagh.png"""
import numpy as np, cv2, os
H=os.path.dirname(os.path.abspath(__file__)); S=1024; n=128; y,x=np.mgrid[0:n,0:n]
over=((x-y)%4)<2; c=np.where(over,(x%8)<4,(y%8)<4); px=np.repeat(np.repeat(c,S//n,0),S//n,1).astype(np.float32); px=cv2.GaussianBlur(px,(0,0),1.1)
yy,xx=np.mgrid[0:S,0:S]; th=0.5+0.25*np.sin(xx*np.pi/2)+0.125*np.sin(yy*np.pi/2); r=np.array([168,22,30],np.float32); w=np.array([240,228,208],np.float32)
im=w[None,None]*(1-px[...,None])+r[None,None]*px[...,None]; im*=(0.93+0.07*th)[...,None]; cv2.imwrite(f'{H}/tex/shmagh.png',im[...,::-1].clip(0,255).astype(np.uint8))
