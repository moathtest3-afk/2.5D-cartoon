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
rm -rf plate; ./assemble.sh plate.blend | grep -v WARN | tail -3
"$PYTHON" "$H/export_set.py" "$P/plate.blend" "$D/shot.json" "$D/web"
"$BLENDER" -b --factory-startup --python pipeline/cam_export.py >/dev/null 2>&1
./pass.sh plate.blend sunmap --w 4096 --out plate/sun | grep -v WARN
for f in $FR; do ./pass.sh plate.blend beauty --w "$W" --spp "$Q" --min 8 --frames "$f" --out plate/b | grep FRAME; "$PYTHON" pipeline/comp.py plate/b plate/c --sun plate/sun --nosteam --frames "$f" --bits 8 --force; done
"$PYTHON" "$H/toon.py" "$P" "$D/shot.json" "$D/web"; echo "SET READY $D/web"
