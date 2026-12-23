from film_comp import *
c=Comp(); i=16; F=[c.frame(i,cv2.GaussianBlur(C4(f'film/{n}.exr'),(0,0),0.45),cam_at(i/FPS)) for n in('head1','head2','head3','head4')]
q=[cv2.resize(f[960:1820,205:850],(540,720),interpolation=cv2.INTER_AREA) for f in F]; cv2.imwrite('film/heads.jpg',np.concatenate([np.concatenate(q[:2],1),np.concatenate(q[2:],1)],0),[1,94])
