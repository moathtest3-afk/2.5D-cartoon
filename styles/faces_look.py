from film_comp import *
c=Comp(); R={}
for i in(16,72):
    for k in(1,2,3,4): R[i,k]=c.frame(i,cv2.GaussianBlur(C4(f'film/face{k}_{i:03d}.exr'),(0,0),0.45),cam_at(i/FPS))
for k in(1,2,3,4): cv2.imwrite(f'film/facefull_{k}.jpg',R[16,k],[1,94])
rows=[np.concatenate([cv2.resize(R[i,k][y0:y0+600,x0:x0+600],(540,540),interpolation=cv2.INTER_AREA) for k in(1,2,3,4)],1) for i,y0,x0 in((16,1000,210),(72,990,200))]
cv2.imwrite('film/faces.jpg',np.concatenate(rows,0),[1,94])
