from film_comp import *
c=Comp(); i=16; W_=arg('who','saif,baneen,karrar,dania,ari,mustafa').split(','); O_=arg('out','film/cast6.jpg'); q=[]
for n in W_:
    f=c.frame(i,cv2.GaussianBlur(C4(f'film/cast_{n}.exr'),(0,0),0.45),cam_at(i/FPS)); cv2.imwrite(f'film/castfull_{n}.png',f); q.append(cv2.resize(f[780:1830,80:930],(600,741),interpolation=cv2.INTER_AREA))
cv2.imwrite(O_,np.concatenate([np.concatenate(q[:3],1),np.concatenate(q[3:],1)],0),[1,94])
