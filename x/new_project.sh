#!/bin/bash
# مشروع فيديو جديد من مثال موجود.
# الاستعمال: bash x/new_project.sh <اسم> [المثال=offer]
set -e
D="$(cd "$(dirname "$0")/.." && pwd)"; n="$1"; from="${2:-offer}"
[ -n "$n" ] || { echo "اكتب اسم المشروع"; exit 1; }
[ -e "$D/$n/web/story.js" ] && { echo "المشروع موجود: $D/$n"; exit 1; }
mkdir -p "$D/$n/web" "$D/$n/work"
cp "$D/$from/web/story.js" "$D/$n/web/story.js"
# env.js مؤقت من المثال حتى تشتغل لقطات الفحص؛ c25prep.py يكتبه من جديد من صوت الفيديو
v="$from"; [ -f "$D/$v/web/env.js" ] || v=offer   # المشاهد بلا صوت (burger, views) تاخذ ملفات الصوت من offer
cp "$D/$v/web/env.js" "$D/$n/web/env.js"
if [ -f "$D/$v/spec.json" ]; then cp "$D/$v/spec.json" "$D/$n/spec.json"; fi
bash "$D/x/link.sh" "$n"
echo "جاهز: $D/$n — عدّل spec.json ثم web/story.js"
