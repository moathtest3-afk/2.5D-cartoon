cd /root/cube; mkdir -p q; while true; do j=$(ls q/*.job 2>/dev/null | head -1); [ -z "$j" ] && { sleep 8; continue; }; read p k r < "$j"; [ "$k" = "-" ] && k=""; mv "$j" "${j%.job}.run"
PART=${k:-1} PYTHONHASHSEED=0 python3 $p/story.py write > $p/w$k.log 2>&1; mkdir -p $p/fr$k; nice -n 5 ./rt lib.bin $p/film$k.scn $p/fr$k 720 1280 $r >> $p/w$k.log 2>&1; mv "${j%.job}.run" "${j%.job}.done"; done
