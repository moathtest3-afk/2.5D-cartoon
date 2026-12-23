#!/usr/bin/env bash
# bash laptop_pack.sh out.zip    a speed test for any Windows computer with Blender 5.3: same scene, same settings
set -e; cd "$(dirname "$0")"; P="${STYLES_VENV:-$HOME/styles-venv}/bin/python"; O="$(realpath -m "${1:-style1-laptop-test.zip}")"; mkdir -p film
[ -s warp.so ] || gcc -O3 -march=native -ffast-math -shared -fPIC -o warp.so warp.c -lm
$P laptop_build.py out=laptop/scene.blend; $P laptop_sky.py
python3 - "$O" <<'PY'
import zipfile,sys,os
z=zipfile.ZipFile(sys.argv[1],'w',zipfile.ZIP_DEFLATED); T='style1-laptop-test/'
for f in ('RUN.bat','اقرا اول.txt'): z.write('laptop/'+f,T+f)
for f in ('bench.py','cloud.json','scene.blend','sky.npz'): z.write('laptop/'+f,T+'files/'+f)
z.close(); print(sys.argv[1],round(os.path.getsize(sys.argv[1])/1e6,1),'MB')
PY
