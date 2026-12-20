#!/bin/bash
# build_set.sh SET SHOT_DIR [WIDTH=1224] [SAMPLES=40]
#   SET       harbour | village | city        (which world of the cinematic project)
#   SHOT_DIR  folder with shot.json (camera, lens, sun, frames, plates) and optionally look.json. Missing ones are copied from sets/SET
# Builds the world, renders the plates, exports the meshes -> SHOT_DIR/web. Width 612 and 12 samples for a quick look.
set -e; H="$(cd "$(dirname "$0")" && pwd)"; . "$H/env.sh"; S=$1; D=$2; W=${3:-1224}; Q=${4:-40}
[ -n "$D" ] && [ -d "$CINE/sets/$S" ] || { echo "usage: build_set.sh harbour|village|city SHOT_DIR [WIDTH] [SAMPLES]"; exit 2; }
[ -x "$BLENDER" ] || { echo "run tools/setup.sh first"; exit 2; }
mkdir -p "$D/web"; D="$(cd "$D" && pwd)"; for f in shot.json look.json; do [ -f "$D/$f" ] || cp "$CINE/sets/$S/$f" "$D/"; done
P="$CINE_HOME/work/$S"; K="$CINE_SRC/skill/cinematic-blender-shots"
if [ ! -f "$P/.ready" ]; then rm -rf "$P"; mkdir -p "$(dirname "$P")"
  if [ "$S" = city ]; then cp -R "$CINE_SRC/source" "$P"; cp "$K/templates/shot.py" "$P/lib/shot.py"; cp "$K/templates/scene.py" "$P/scene.py"
  else "$K/scripts/new_shot.sh" "$P" >/dev/null; cp -R "$CINE_SRC/examples/$S/." "$P/"; cp "$CINE_SRC"/source/assets/{people,vehicles}.py "$P/assets/"; fi
  cp -R --update=none "$CINE_HOME/textures/." "$P/textures/"; touch "$P/.ready"; fi
cd "$P"; cp "$D/look.json" look.json; "$PYTHON" "$H/shot_for_blender.py" "$D/shot.json" shot.json
FR="$("$PYTHON" "$H/shot_for_blender.py" "$D/shot.json" --frames)"; echo "plates at frames $FR"
[ -f world.blend ] || ./assemble.sh world.blend | grep -v WARN | tail -3                     # the world itself, once per machine
rm -rf plate movers.json; "$PYTHON" "$H/relight.py" world.blend "$D/shot.json" plate.blend 2>&1 | grep -E 'Error|Traceback' && exit 4
rm -f "$D"/web/m*.*; "$PYTHON" "$H/export_set.py" "$P/plate.blend" "$D/shot.json" "$D/web" 2>&1 | grep -E 'MESHES|MOVERS|Error|Traceback'
"$BLENDER" -b --factory-startup --python pipeline/cam_export.py >/dev/null 2>&1
./pass.sh plate.blend sunmap --w "$([ "$S" = city ] && echo 2048 || echo 4096)" --out plate/sun | grep -E 'Traceback|Killed' && exit 4
for f in $FR; do for k in clean $([ -f movers.json ] && echo full); do "$BLENDER" -b plate.blend --python "$H/plate_pass.py" -- "$f" $k plate/$k "$W" "$Q" 2>&1 | grep -E 'FRAME|Traceback'; done; done
"$H/regrade.sh" "$S" "$D"; echo "SET READY $D/web"
