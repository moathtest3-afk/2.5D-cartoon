#!/bin/bash
# setup.sh : gets Blender (pip package bpy) and the cinematic project. Run once per machine, about 2 minutes. Safe to run again.
set -e; . "$(dirname "$0")/env.sh"; mkdir -p "$CINE_HOME"
REPO=https://github.com/Prithvi-Web/cinematic-city-blender PIN=e507bb439a4e7f8b549265dad5738ed6b8b5b3d0     # the version this was tested with
[ -d "$CINE_SRC/.git" ] || git clone --depth 1 "$REPO" "$CINE_SRC"
if [ "$(git -C "$CINE_SRC" rev-parse HEAD)" != "$PIN" ]; then git -C "$CINE_SRC" fetch -q --depth 1 origin "$PIN" && git -C "$CINE_SRC" checkout -q "$PIN" || echo "NOTE: tested version not available, using the newest one"; fi
if [ ! -x "$CINE_HOME/venv/bin/python" ]; then python3 -m venv "$CINE_HOME/venv"; fi
# numpy stays below 2.5: the city's sign code uses 2D cross products, which 2.5 removed
"$CINE_HOME/venv/bin/pip" install -q "bpy==5.3.1" "numpy<2.5" scipy OpenImageIO opencv-python-headless
printf '#!/bin/bash\nexec "%s" "%s" "$@"\n' "$CINE_HOME/venv/bin/python" "$CINE/tools/blender_shim.py" > "$CINE_HOME/blender"; chmod +x "$CINE_HOME/blender"
. "$CINE/tools/env.sh"; T="$CINE_HOME/textures"
if [ ! -f "$T/.done" ]; then rm -rf "$CINE_HOME/_tex"; "$CINE_SRC/skill/cinematic-blender-shots/scripts/new_shot.sh" "$CINE_HOME/_tex" >/dev/null; (cd "$CINE_HOME/_tex" && "$PYTHON" lib/textures.py | tail -1); mkdir -p "$T"; mv "$CINE_HOME/_tex/textures/"* "$T/"; rm -rf "$CINE_HOME/_tex"; touch "$T/.done"; fi
echo "READY  $CINE_HOME"
