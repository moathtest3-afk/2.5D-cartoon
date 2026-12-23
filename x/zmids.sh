# لقطات من كل مشهد: bash x/zmids.sh <مشروع> <صورة> [نسبة داخل اللقطة=.6] [عرض]
cd /root/c25d/$1; T=$(node -e "const s=require('fs').readFileSync('web/story.js','utf8');console.log([...s.matchAll(/^ \{ a: ([\d.]+), b: ([\d.]+)/gm)].map(m=>(+m[1]+(m[2]-m[1])*${3:-.6}).toFixed(2)).join(','))"); cd ..; bash x/stills.sh $1 "$T" $2 7
