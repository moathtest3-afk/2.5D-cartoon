#!/bin/bash
# تركيب + كفر جديد + الكفر كلقطة أخيرة (غلاف تيك توك): bash x/finish.sh <مشروع> <اسم الملف بالمشروع> <اسم التسليم>
cd /root/c25d/$1; python3 compose.py run 2>&1 | tail -1
python3 - <<PY
import sys,re; sys.path.insert(0,'/root/c25d/x'); sys.argv=['x','still','0']
c='cover2.py' if '$1'=='food' else 'cover.py'; s=open(c).read(); m=re.search(r'INSET=(\d+)',s)
if m:
    import cv2; src=open('compose.py').read(); l=re.search(r'FR=(Frames\(R,.*\))\n',src).group(1); from frames import Frames; R='/root/c25d/$1'; F=eval(l); cv2.imwrite('work/inset.jpg',F.get(int(m.group(1))),[1,95])
    s=re.sub(r"Image\.open\('fr/f%05d\.jpg'%INSET\)","Image.open('work/inset.jpg')",s)
exec(compile(s,c,'exec'))
PY
cp cover.jpg /home/claude/$3-cover.jpg
ffmpeg -y -v error -i $2 -loop 1 -framerate 24 -t 0.25 -i cover.jpg -filter_complex "[0:v]setsar=1,format=yuv420p[a];[1:v]scale=1080:1920:out_color_matrix=bt709:out_range=tv,setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1[v];[0:a]apad=pad_dur=0.25[s]" -map "[v]" -map "[s]" -c:v libx264 -preset medium -crf 19 -maxrate 11M -bufsize 22M -c:a aac -b:a 192k -shortest -movflags +faststart /home/claude/$3.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 /home/claude/$3.mp4; ffmpeg -hide_banner -i /home/claude/$3.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
