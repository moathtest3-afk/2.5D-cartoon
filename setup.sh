#!/bin/bash
# يجهّز بيئة الشغل من المستودع بنفس المسارات اللي انبنت بيها الفيديوهات.
# الاستعمال: bash setup.sh
# تغيير المسارات (اختياري): C25D=~/c25d  C25W=/home/claude/w  C25S=/home/claude/scripts  C25F=/home/claude/fonts
set -e
R="$(cd "$(dirname "$0")" && pwd)"
T="${C25D:-$HOME/c25d}"; W="${C25W:-/home/claude/w}"; S="${C25S:-/home/claude/scripts}"; F="${C25F:-/home/claude/fonts}"
mkdir -p "$T" "$S" "$F" "$W/photos" "$W/deliver" "$W/frames" "$W/tr" "$W/vo"
for d in characters engine x fig khor nego rail offer burger views gaps bihalmadina; do mkdir -p "$T/$d"; cp -a "$R/$d/." "$T/$d/"; done
cp -a "$R/scripts/." "$S/"
cp -a "$R/assets/fonts/." "$F/"
cp -a "$R/assets/photos/." "$W/photos/"
cp "$R/data/fixes.json" "$W/"
cp "$R"/data/tr/*.json "$W/tr/"
for p in khor nego rail offer burger views gaps bihalmadina fig; do bash "$T/x/link.sh" "$p"; done
cd "$T/x"
# playwright: النسخة العامة إذا موجودة (تطابق المتصفح المنصّب)، وإلا تنزيل
if [ ! -e node_modules/playwright ]; then
  G="$(npm root -g 2>/dev/null)/playwright"
  if [ -d "$G" ]; then mkdir -p node_modules && ln -sfn "$G" node_modules/playwright
  else npm i playwright --no-audit --no-fund --silent && npx playwright install chromium; fi
fi
python3 "$T/x/build_toon.py"
echo "جاهز: $T"
