#!/bin/bash
# لقطات فحص سريعة: bash x/stills.sh <مشروع> "t1,t2,..(ثواني)" <صورة> [أعمدة]
cd /root/c25d/$1; F=$(python3 -c "print(','.join(str(round(float(x)*24)) for x in '$2'.split(',')))"); rm -rf /tmp/st_$1; WEB=$PWD/web node ../x/render.mjs /tmp/st_$1 "$F" 540 | grep -v "^done" ; python3 - <<PY
import cv2,glob,numpy as np
fs=['/tmp/st_$1/f%05d.jpg'%int(x) for x in '$F'.split(',')]; n=${4:-5}; im=[cv2.resize(cv2.imread(f),(324,576),interpolation=3) for f in fs]
for i,f in zip(im,'$2'.split(',')): cv2.putText(i,f,(6,20),0,.6,(0,0,255),2)
while len(im)%n: im.append(np.zeros_like(im[0]))
cv2.imwrite('$3',np.vstack([np.hstack(im[i:i+n]) for i in range(0,len(im),n)]),[1,88])
PY
