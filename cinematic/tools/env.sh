# sourced by every script here. Everything heavy lives in $CINE_HOME, outside the repository.
export CINE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)" CINE_HOME="${CINE_HOME:-$HOME/cine}"
export CINE_SRC="$CINE_HOME/cinematic-city-blender" PYTHON="$CINE_HOME/venv/bin/python"
_l="$(ls -d "$CINE_HOME"/venv/lib/python*/site-packages/bpy/lib 2>/dev/null | head -1)"
if [ -n "$_l" ]; then export BLENDER="$CINE_HOME/blender" OIDN_LIB="$_l/libOpenImageDenoise.so.2" LD_LIBRARY_PATH="$_l"; fi
