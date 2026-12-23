from film_comp import *
c=Comp(); i=16; out=[]
for w in arg('who','allawi,noor,hammoudi').split(','):
    k=cv2.GaussianBlur(C4(f'film/hero_{w}.exr'),(0,0),0.5); f=c.frame(i,k,cam_at(i/FPS)); cv2.imwrite(f'film/look_{w}.png',f); out.append(f)
cv2.imwrite('film/look_all.jpg',np.concatenate([cv2.resize(o[620:1840],(720,813),interpolation=cv2.INTER_AREA) for o in out],1),[1,92])
