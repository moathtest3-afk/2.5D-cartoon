# python3 pack.py color|door [src=lay] : يكمّل الفريمات بـRIFE ويطلعها f00000.png لمجلد الويب
import sys,glob,os,re,subprocess,cv2,numpy as np
P=sys.argv[1]; src=sys.argv[2] if len(sys.argv)>2 else 'lay'; H=os.path.dirname(os.path.abspath(__file__)); out=f'{H}/../{P}/web/mon'; os.makedirs(out,exist_ok=True)
for d in sorted(glob.glob(f'{H}/{src}/{P}/*'),key=lambda x:int(os.path.basename(x))):
    a=int(os.path.basename(d)); w=f'{H}/tmp/{P}{a}'; os.makedirs(w,exist_ok=True)
    for f in glob.glob(d+'/b_???.png'):
        i=cv2.imread(f,-1); al=i[...,3:].astype(np.uint16); i[...,:3]=((i[...,:3].astype(np.uint16)*al+127)//255).astype(np.uint8); cv2.imwrite(f'{w}/b_{f[-7:]}',i,[cv2.IMWRITE_PNG_COMPRESSION,1])
    if src=='lay': subprocess.run(['python3',H+'/tools/rife_fill.py',w+'/b','--ext','png'],check=True)
    for f in glob.glob(w+'/b_???.png'):
        i=cv2.imread(f,-1).astype(np.float32); al=i[...,3:]; i[...,:3]=np.where(al>2,np.minimum(255,i[...,:3]*255/np.maximum(al,1)),0); cv2.imwrite(f'{out}/f{a+int(f[-7:-4]):05d}.png',i.astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1])
