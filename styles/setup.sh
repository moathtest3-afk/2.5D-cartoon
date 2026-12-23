#!/usr/bin/env bash
# One-time setup: Blender as a Python module, free CC0 props (Poly Haven), OFL fonts, drawn textures
set -e; cd "$(dirname "$0")"; V="${STYLES_VENV:-$HOME/styles-venv}"; mkdir -p tex out ph fonts
[ -x "$V/bin/python" ] || python3 -m venv "$V"
"$V/bin/python" -c "import bpy,cv2,shapely,uharfbuzz,fontTools,cairosvg,OpenImageIO,scipy" 2>/dev/null || "$V/bin/pip" install -q bpy numpy scipy opencv-python-headless shapely uharfbuzz fonttools cairosvg OpenImageIO pillow
cp -n ../assets/fonts/cairo800.ttf fonts/ 2>/dev/null || true
for f in amiri/Amiri-Regular lalezar/Lalezar-Regular; do [ -s "fonts/$(basename $f).ttf" ] || curl -sfL -o "fonts/$(basename $f).ttf" "https://raw.githubusercontent.com/google/fonts/main/ofl/$f.ttf"; done
P="$V/bin/python"; $P phget.py model 1k Lantern_01 wooden_crate_01 wicker_basket_01 brass_pot_01 planter_pot_clay brass_vase_01 stationery_supplies
$P phget.py tex 1k wood_table_worn brown_leather; $P phget.py hdri 1k moonlit_golf photo_studio_loft_hall studio_small_09 warm_restaurant_night
$P face.py; $P weave.py; echo "ready: $P"
