#!/bin/bash
# rend.sh <story> <outdir> [عدد العمليات] : عمليتين سوا، يكمل من وين وگف، ويعيد إذا وگعت عملية
export STORY=${STORY:-$(dirname "$(realpath "$0")")/demo}; cd "$(dirname "$0")"; mkdir -p $2; J=${3:-2}; N=$(node render.mjs $1 info | grep -o '"end":[0-9]*' | cut -d: -f2)
for try in 1 2 3 4 5 6; do for k in $(seq 0 $((J-1))); do AA=${AA:-2} MOD=$J K=$k node render.mjs $1 video 0 99999 $2 > /tmp/r_$1_$k.log 2>&1 & done; wait; c=$(ls $2 | wc -l); echo "$1 $c/$N"; [ -n "$N" ] && [ $c -ge $N ] && break; done
