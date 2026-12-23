# runq.sh: ينفّذ ملفات queue/*.job بالترتيب، سطر: <مشروع> <فريمات>
cd /root/c25d; mkdir -p queue; while true; do j=$(ls queue/*.job 2>/dev/null | head -1); [ -z "$j" ] && { sleep 3; [ -f queue/stop ] && exit; continue; }; set -- $(cat $j); mv $j $j.run
 rm -rf $1/frames; mkdir -p $1/frames; [ "$3" = keep ] || true; rm -f ins/ok_*; for s in $1/blender/ins*.py; do [ -f $s ] && C25D=/root/c25d python3 $s > $1/$(basename $s).log 2>&1; done
 cd $1; h=$(($2/2)); for r in 0-$((h-1)) $h-$(($2-1)); do WEB=$PWD/web node ../x/render.mjs frames $r 720 > r_$r.log 2>&1 & done; wait $(jobs -p); cd ..; mv $j.run $j.done; done
