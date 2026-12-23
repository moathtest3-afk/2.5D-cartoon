#!/usr/bin/env bash
# bash film_make.sh out.mp4     the moving test of the figures style: 4.6 s, 1080x1920, silent
# about 18 minutes on two processor cores without a graphics card
set -e; cd "$(dirname "$0")"; P="${STYLES_VENV:-$HOME/styles-venv}/bin/python"; O="$(realpath -m "${1:-film/test.mp4}")"; mkdir -p film
[ -s warp.so ] || gcc -O3 -march=native -ffast-math -shared -fPIC -o warp.so warp.c -lm
$P film.py geo                                   # where every point of the street is
$P film.py plate beast=0; $P film.py plate beast=1   # the street once, without and with the creature's shadow
$P film.py beast; $P film.py hand spp=6; $P film.py kid; $P film.py cat
$P film_run.py out="$O"
