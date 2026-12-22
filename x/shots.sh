#!/bin/bash
# stills of a project tiled in one sheet: bash x/shots.sh <project> "<frames>" <out.jpg> [cols] [width]
cd "$(dirname "$0")/../$1"; rm -rf s; WEB=$PWD/web node ../x/render.mjs s "$2" ${5:-540} 2>&1 | tail -6; python3 - "$3" "${4:-5}" <<'P'
import sys,glob
from PIL import Image,ImageDraw
fs=sorted(glob.glob('s/*.jpg')); n=int(sys.argv[2]); w,h=324,576; c=Image.new('RGB',(n*w,-(-len(fs)//n)*h))
for i,f in enumerate(fs):
    m=Image.open(f).resize((w,h)); ImageDraw.Draw(m).text((8,6),f[-9:-4],fill=(255,255,0)); c.paste(m,((i%n)*w,(i//n)*h))
c.save(sys.argv[1],quality=86)
P
