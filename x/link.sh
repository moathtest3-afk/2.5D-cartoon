#!/bin/bash
# يربط ملفات المحرّك المشتركة داخل web/ مال المشروع.
# الاستعمال: bash x/link.sh <مشروع>
set -e
D="$(cd "$(dirname "$0")/.." && pwd)"; p="$1"
[ -n "$p" ] || { echo "اكتب اسم المشروع"; exit 1; }
mkdir -p "$D/$p/web"; cd "$D/$p/web"
if [ "$p" = fig ]; then L="lib fonts"; else L="fonts index.html lib main.js motion.js paint.js sets.js sk.js toon.js street.js hay.js air.js canyon.js snowtown.js house.js ground.js robo.js food.js pro.js extra.js snowkit.js treeroad.js ship.js amlaq.js palace.js sammaa.js bihal.js zkit.js town.js storykit.js kaykit.js models nihon.js mil.js lux.js film.js fil.js qitar.js wardi.js shatranj.js athath.js dhahab.js nobel.js quffaz.js saqi.js qaa.js color.js door.js crayon.js"; fi
for f in $L; do ln -sfn "../../x/web/$f" "$f"; done
