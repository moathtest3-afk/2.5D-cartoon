# ثلاث ستايلات جديدة (تجارب صور ثابتة، الحركة بعدها ما مجرّبة)

| الستايل | الملفات | التشغيل | وقت الفريم المقاس (سيرفر بمعالجين) |
|---|---|---|---|
| لوحة زيتية حيّة | `oil.py` (المشهد) ← `brush.py` + `paint.c` (ضربات الفرشة) | `gcc -O3 -march=native -ffast-math -shared -fPIC paint.c -o paint.so -lm` وبعدها `python oil.py W=540 H=960 spp=24 out=out/oil.exr` و`python brush.py out/oil.exr out/oil.jpg` | حوالي 27 ثانية (540 قاعدة، لوحة 1080×1920) |
| لعبة بكسل HD-2D | `hd2d/` (`sprites.py` يسوي الشخصيات، `px.js` المشهد) | `node r.mjs 1 40 out.jpg` | 15-19 ثانية |
| كنز أور | `ur.py` ← `post.py` | `python ur.py W=540 H=960 spp=32 out=out/ur.png` و`python post.py out/ur.png out/ur.jpg` | 45 ثانية بنص الدقة، حوالي 7 دقايق بالدقة الكاملة |

قبل التشغيل: اربط `../lib.py` و`../ar.py` داخل المجلد (`ln -s ../lib.py ../ar.py .`)، وسوّي مجلد `out/`، والـHDRI ينزل بـ`phget.py` لمجلد `ph/`. خط Cairo بمجلد `fonts/`. مشهد البكسل يحتاج three.js 0.170 وplaywright بـ`node_modules`.
الصور بـ`docs/`.
