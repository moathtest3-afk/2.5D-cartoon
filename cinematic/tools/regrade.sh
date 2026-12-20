#!/bin/bash
# regrade.sh SET SHOT_DIR : after editing look.json or the "toon" numbers in shot.json. Uses the plates that build_set.sh rendered last for this SET.
set -e; H="$(cd "$(dirname "$0")" && pwd)"; . "$H/env.sh"; P="$CINE_HOME/work/$1"; D="$(cd "$2" && pwd)"; cd "$P"; cp "$D/look.json" look.json
for f in $("$PYTHON" "$H/shot_for_blender.py" "$D/shot.json" --frames); do "$PYTHON" pipeline/comp.py plate/b plate/c --sun plate/sun --nosteam --frames "$f" --bits 8 --force; done
"$PYTHON" "$H/toon.py" "$P" "$D/shot.json" "$D/web"
