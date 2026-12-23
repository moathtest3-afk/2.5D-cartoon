# mids.sh <proj> <dur> <out>: لقطة من نص كل مشهد + ورقة
cd /root/c25d/$1; M=$(node -e "const fs=require('fs');const s=fs.readFileSync('web/story.js','utf8');const b=s.slice(s.indexOf('const S = ['),s.indexOf('\n];'));const T=[...b.matchAll(/^  \[([\d.]+), /gm)].map(m=>+m[1]);T.push($2);console.log(T.slice(0,-1).map((a,i)=>Math.floor((a+(T[i+1]-a)*.65)*24)).join(','))"); [ -n "$4" ] && M=$4; rm -rf $3; WEB=$PWD/web timeout 590 node ../x/render.mjs $3 "$M" 360 2>&1 | tail -6
python3 -I - $3 <<'PY'
import glob,sys; from PIL import Image,ImageDraw
fs=sorted(glob.glob(sys.argv[1]+'/*.jpg')); n=len(fs); c=min(9,n); r=-(-n//c)
S=Image.new('RGB',(270*c,480*r))
for k,f in enumerate(fs):
    im=Image.open(f).resize((270,480)); ImageDraw.Draw(im).text((5,5),str(k),fill='red'); S.paste(im,(k%c*270,k//c*480))
S.save(sys.argv[1]+'.jpg',quality=86)
PY
