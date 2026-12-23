#!/usr/bin/env bash
# bash make.sh figures|popup|comic out.png [width] [samples]
set -e; cd "$(dirname "$0")"; P="${STYLES_VENV:-$HOME/styles-venv}/bin/python"; W="${3:-540}"; H=$((W*16/9)); O="$(realpath -m "$2")"
case "$1" in
 figures) $P figures_scene.py W=$W H=$H spp=${4:-20} out=out/f.exr; $P figures_finish.py out/f.exr "$O";;
 popup)   $P popup_scene.py W=$W H=$H spp=${4:-20} out=out/p.exr; $P popup_finish.py out/p.exr "$O";;
 comic)   $P comic_scene.py W=$((W*2)) H=$((H*2)) spp=${4:-2} out=out/c.exr; $P comic_finish.py out/c.exr "$O" S=$($P -c "print(2*$W/1080)") W=$W;;
esac
