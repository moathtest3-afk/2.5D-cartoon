#!/bin/bash
# يجيب حزمة موديلات KayKit (رخصة CC0) من جيت هاب ويركّبها بالمحرّك: x/web/models/kaykit/<الاسم>/
# الاستعمال: bash x/kaykit_fetch.sh <اسم> [اسم ...]   (الموجود يتخطّاه، ما يحذف شي)
#   city restaurant furniture halloween medieval dungeon space prototype adventurers skeletons
set -e
D="$(cd "$(dirname "$0")" && pwd)"; M="$D/web/models/kaykit"
declare -A R=( [city]=KayKit-City-Builder-Bits-1.0 [restaurant]=KayKit-Restaurant-Bits-1.0 [furniture]=KayKit-Furniture-Bits-1.0 [halloween]=KayKit-Halloween-Bits-1.0
  [medieval]=KayKit-Medieval-Hexagon-Pack-1.0 [dungeon]=KayKit-Dungeon-Remastered-1.0 [space]=KayKit-Space-Base-Bits-1.0 [prototype]=KayKit-Prototype-Bits-1.0
  [adventurers]=KayKit-Character-Pack-Adventures-1.0 [skeletons]=KayKit-Character-Pack-Skeletons-1.0 )
[ -n "$1" ] || { sed -n 2,4p "$0"; exit 1; }
for n in "$@"; do r="${R[$n]}"; [ -n "$r" ] || { echo "اسم غير معروف: $n"; exit 1; }
  if [ -e "$M/$n" ]; then echo "موجودة أصلاً: $n"; continue; fi
  t="$(mktemp -d)"; git clone -q --depth 1 "https://github.com/KayKit-Game-Assets/$r" "$t/r"
  mkdir -p "$M/$n"
  # كل مجلد gltf بالحزمة (الأصول + الشخصيات إذا موجودة)، بلا ملفات .import مال Godot
  find "$t/r" -type d -iname gltf | while read -r g; do (cd "$g" && tar cf - --exclude='*.import' .) | (cd "$M/$n" && tar xf -); done
  cp "$t/r/LICENSE.txt" "$M/$n/LICENSE.txt"; echo "تم: $n"
done
python3 "$D/kaykit_index.py"
