#!/bin/bash
# رندر طبقة الوحش كاملة ثم إعادة فريمات المشهد: bash full.sh <مشروع>
cd "$(dirname "$0")"; P=$1; rm -rf tmp/$P* ../$P/web/mon
python3 rend.py $P > $P.log 2>&1 || exit 1
python3 pack.py $P > $P.pack.log 2>&1 || exit 1
R=$(python3 -c "
import json
F=[f for f,x in json.load(open('$P.json')) if x]
import os
[os.path.exists(f'../$P/fr/f{f:05d}.jpg') and os.remove(f'../$P/fr/f{f:05d}.jpg') for f in F]
h=len(F)//2; print(','.join(map(str,F[:h])),','.join(map(str,F[h:])))")
set -- $R; cd ../$P; for x in "$1" "$2"; do WEB=$PWD/web node ../x/render.mjs fr "$x" 1080 >> ../mon/$P.eng.log 2>&1 & done; wait; echo done > ../mon/$P.ok
