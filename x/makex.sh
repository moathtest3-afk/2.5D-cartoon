#!/bin/bash
# رندر مشروع إضافات (بلا افتتاحية): bash x/makex.sh <مشروع_x>
cd /root/c25d; P=$1; bash x/link.sh $P; mkdir -p $P/br $P/cl; export SKIP=
for k in $(seq 30); do STEP=${STEP:-3} SMP=${SMP:-5} python3 x/blender/bridge.py $P all > /tmp/br_$P.log 2>&1 && break; done
L=$(python3 x/refine.py $P 80 2>/dev/null); [ -n "$L" ] && for k in 1 2 3; do python3 x/blender/bridge.py $P "$L" > /tmp/rf_$P.log 2>&1 && break; done
N=$(node -e "import('/root/c25d/$P/web/story.js').then(s=>console.log(s.TOTAL-1))"); cd $P; CARDS=1 WEB=$PWD/web node ../x/render.mjs cl "0-$N" 1080 > /tmp/cl_$P.log 2>&1; echo DONE > /tmp/done_$P
