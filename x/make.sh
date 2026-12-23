#!/bin/bash
# كل رندر فيديو بلوك برو: bash x/make.sh <مشروع> "<لقطات بلندر أو all>" [SKIP]
cd /root/c25d; P=$1; S=${2:-all}; export SKIP="0-35${3:+,$3}"; bash x/link.sh $P; mkdir -p $P/br $P/cl $P/op
[ -f $P/op/00035.png ] || RES=720 SMP=6 python3 x/blender/city.py $P > /tmp/op_$P.log 2>&1
for k in $(seq 30); do STEP=${STEP:-3} SMP=${SMP:-5} python3 x/blender/bridge.py $P "$S" > /tmp/br_$P.log 2>&1 && break; done
L=$(python3 x/refine.py $P 70 2>/dev/null); [ -n "$L" ] && for k in 1 2 3; do python3 x/blender/bridge.py $P "$L" > /tmp/rf_$P.log 2>&1 && break; done   # أغراض سريعة: فريمات حقيقية
R=$(python3 - <<PY
import json,subprocess,os
S=json.loads(subprocess.run(['node','x/shotlist.mjs','$P'],capture_output=True,text=True).stdout); w=None if '$S'=='all' else '$S'.split(','); sk=[tuple(map(int,q.split('-'))) for q in os.environ['SKIP'].split(',')]
def sub(a,b):
    r=[(a,b)]
    for x,y in sk:
        n=[]
        for p,q in r:
            if y<p or x>q: n.append((p,q)); continue
            if p<x: n.append((p,x-1))
            if q>y: n.append((y+1,q))
        r=n
    return r
o=[f'{p}-{q}' for i,a,b in S if not w or i in w for p,q in sub(a,b)]; g=[f'{p}-{q}' for i,a,b in S if w and i not in w for p,q in sub(a,b)]
print(','.join(o),'|',','.join(g))
PY
)
cd $P; C=$(echo "${R%%|*}"|tr -d ' '); G=$(echo "${R##*|}"|tr -d ' ')
CARDS=1 WEB=$PWD/web node ../x/render.mjs cl "$C" 1080 > /tmp/cl_$P.log 2>&1
[ -n "$G" ] && WEB=$PWD/web node ../x/render.mjs fr2 "$G" 1080 > /tmp/fr_$P.log 2>&1
echo DONE > /tmp/done_$P
