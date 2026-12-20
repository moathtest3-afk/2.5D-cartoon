# 2.5D — مكتبة كرتون معاذ (X_man)

كل اللي انبنى بالكود لفيديوهات كرتون 2.5D: المحرّك، المشاهد ثلاثية الأبعاد، الشخصيات، أدوات القصة، خط التركيب، والمشاريع الأربعة (خور عبد الله، المفاوض، الربط السككي، عرض الزيدي) كأمثلة جاهزة، ومعها مجسم الشخصية ثلاثي الأبعاد.

الهدف: أي محادثة جديدة تسحب المستودع وتبدي من هنا، بدون ما ترجع تبني من الصفر.

## التشغيل بمحادثة جديدة (لـ Claude)

```bash
git clone <هذا المستودع> ~/2.5D && bash ~/2.5D/setup.sh
```

`setup.sh` يرجّع نفس بيئة الشغل:

| وين | شنو |
|---|---|
| `~/c25d/` | المحرّك `x/`، المشاريع، `fig/`، `characters/`، `engine/` |
| `/home/claude/scripts/` | `c25prep.py` `c25caps.py` `c25comp.py` `c25sheet.py` |
| `/home/claude/fonts/` | Cairo 600/800 و LANTX (للتركيب) |
| `/home/claude/w/photos/` | صورة أبو القبعة `hat_raw.jpg` وصورة عامر الدائرية |

المسارات تتغيّر بمتغيرات البيئة `C25D` `C25W` `C25S` `C25F` إذا لازم.

المتطلبات: Node + playwright (المتصفح chromium بـ swiftshader)، Python مع numpy / opencv / Pillow، و ffmpeg. `setup.sh` ينزّل playwright إذا مو موجود.

## فيديو جديد بخمس خطوات

1. `bash ~/c25d/x/new_project.sh <اسم> [offer]` — ينسخ `story.js` و`spec.json` و`env.js` (مؤقت) من مشروع مثال ويربط ملفات المحرّك.
2. عدّل `spec.json`: مقاطع الصوت بالترتيب، `["vo", مفتاح, من, إلى]` لتعليق إكس مان و`["live", رقم الفيديو, من, إلى]` لمقطع البث. بعدها `python3 /home/claude/scripts/c25prep.py <اسم>` يبني الصوت و`env.js` وفريمات البث و`segs.json` ويطبع الكلمات بأرقام الفريمات.
3. اكتب `web/story.js`: اللقطات `SHOTS`، الكاميرات `CAMS`، `CFG` و`USE` للمشاهد المطلوبة، و`animate(f, SETS, E)`.
4. الرندر: `cd ~/c25d/<اسم> && WEB=$PWD/web node ../x/render.mjs fr "0-1699" 1080` (يتخطّى الفريمات الموجودة؛ لقطات الفحص بعرض 324 أو 360). عمليتين بالتوازي ≈ فريم بالثانية.
5. التركيب: `comp.json` من `c25caps.build(...)` ثم `python3 /home/claude/scripts/c25comp.py comp.json` — يضيف دائرة المتكلم وموجة الصوت والكابشن وكارت النهاية ويطلّع MP4.

ورقة لقطات للمراجعة: `python3 /home/claude/scripts/c25sheet.py <مجلد> <صورة> <أعمدة>`.

## شنو بالمستودع

```
x/                 المحرّك المشترك
  render.mjs       رندر فريم-فريم (playwright + swiftshader) → JPEG
  build_toon.py    يبني web/toon.js من toonbase + rick + rick_ext + cast (بتعديلات اللمعة)
  link.sh          يربط ملفات المحرّك داخل web/ مال أي مشروع
  new_project.sh   مشروع جديد من مثال
  web/main.js      المسرح: خامات، حبر، عمق ميدان، textTex و sign للكتابة العربية، renderFrame(f)
  web/sets.js      المشاهد ثلاثية الأبعاد (buildSets)
  web/sk.js        عدّة القصة: cam, mkActors, arm, pop, nod, put, mkStory, talkOf, LIGHTS
  web/cast.js      طاقم الشخصيات (CASTX) و drawChar
  web/toon.js      ناتج build_toon.py (جاهز)
khor/ nego/ rail/ offer/   المشاريع الأربعة: story.js, env.js, spec/segs/comp.json, track.json
fig/web/main.js    مجسم ثلاثي الأبعاد حقيقي (شخصية النائب عامر على القاعدة) — 90 فريم
scripts/           خط التركيب
characters/ engine/        ملفات العدّة الأصلية اللي يحتاجها build_toon
assets/ data/      صور، خطوط، تصحيحات الكلمات، تتبّع الوجه للمقاطع المستعملة
```

## المشاهد (`sets.js`)

| المشهد | شنو بيه | مقابض الحركة `H.*` |
|---|---|---|
| `office` | مكتب رئيس الوزراء | `plate` `map` `pin` `trophy` `props[3]` — `cfg.plate` |
| `talks` | قاعة مفاوضات بطاولة | `doc` `docStamp` `red` `redSign` `ev[6]` `roll` `mapFlat` `evSign` `clock` `lock` — `cfg.other/banner/city` |
| `court` | محكمة | `gavel` `doc` `stamp` `cal` |
| `intl` | مبنى دولي بنافورة وأعلام | `cfg.title` |
| `sea` | بحر ورصيف والدعامة 162 | `doc` `stamp` `redG` `redSign` `pillar` `boat` `pier` — `cfg.noPillar` |
| `shatt` | شط العرب | `boat` ورأس بمنارة |
| `faw` | ميناء الفاو (x=0) وميناء مبارك (x=300) | `P` `M` `stopP` `stopM`، رافعات وسفن وحاويات |
| `rail` | سكة وقطار وبوابة حدود وتقاطع صفوان | `train` `wheels` `boom` `red` `arrow` `trucks` |
| `oil` | مصفى وبراميل | `barrels` `coins` `arrowUp` `flame` |
| `press` | مؤتمر صحفي | `trophy` `flashes` |

لافتات القصة العامة: `CFG[set].signs = { id: [lines, w, h, opts] }` وتطلع بـ `H.s[id]` (`opts.tail` ذيل فقاعة، `opts.pole` عمود).

أعلام `flag`: `iq` `kw` `tr` `ir` `cn` أو لون. مجسّمات جاهزة: `palm` `ship` `house` `crane` `contStack` `trophy` `chair` `shelf` `chandelier` `mic` `tree` `cloud` `birds` `paperDoc` `stampMesh`.

## الشخصيات (`cast.js`)

`amer` `pm` `aide1-2` `iq1-2` `kw1-3` `judge1-3` `clerk` `fisher` `worker` `cit1-3` `ng` `ir1-3` `captain` `eng` `doctor` `prof` `oilman` `boss` `boss2` `boss3` `surveyor` `cn1-2` `press1-3` `gov1-2`

- الوضعيات: `stand` `sit`. الأذرع: `hang` `hip` `wave` `up` `point` `hold` `holdUp` `staff` `chin` `mouth` `cross` `thumb`.
- التعابير: `neutral` `grin` `beam` `smile` `smugsmile` `smirk` `sly` `bored` `sleepy` `stern` `angry` `shock` `nervous` `think` `laugh` `wink`.
- الأغراض: `book` `briefcase` `clipboard` `coffee` `coin` `flask` `magnifier` `phone` `pipe` `scroll` `wrench` `bill` `cash` `cigar` `envelope` `folder` `gavel` `paper`.
- القبعات: `hair` `bald` `spiky` `hardhat` `pilot` `straw` `flatcap` `cap` `long` `ghutra`.
- بعد أي تعديل على `cast.js`: `python3 ~/c25d/x/build_toon.py`.

## مجسم ثلاثي الأبعاد (`fig/`)

شخصية بنفس شكل ورقة الشخصيات: راس أبيض لمّاع بحد أسود، شعر بقناع ألفا، جاكيت ببروز حقيقي (ياقة، ربطة، هلب ذهبي)، قاعدة معدنية بتوهج، ولوحة اسم. إضاءة استوديو (PMREM) وظلال VSM وتنعيم ×2.

```bash
cd ~/c25d/fig && WEB=$PWD/web node ../x/render.mjs fr "0-89" 1080
ffmpeg -framerate 30 -i fr/f%05d.jpg -c:v libx264 -crf 17 -pix_fmt yuv420p out.mp4
```

## قواعد التصميم الثابتة لهالستايل

- دائرة المتكلم فوق يسار: مقطع البث ويّاه شارة «بث مباشر» بنقطة حمرة تنبض واسم «عامر عبد الجبار»، وموجة صوت جوّاها. وقت تعليق إكس مان تتبدل لصورة أبو القبعة ويّا X_man و @marbakh0.
- النهاية: الصوت يختم «أني إكس مان» + سؤال قصير، وكارت برتقالي بصورة أبو القبعة وموجة الصوت.
- بلا موسيقى ولا مؤثرات مزعجة. بلا جمل تحفّظ. الاسم «تجمع الفاو زاخو».
- معايير تيك توك: بلا أسلحة ولا أعلام فصائل ولا دم. الشخصيات العامة كرتون بالراس الأبيض.
- الكابشن بخط Cairo 800 (LANTX ما بيه «گ» ولا لاتيني).
- الصوت الجديد إذا لزم: ElevenLabs، صوت البزاز `7GuGTyc18I5wWanLbbNq`، موديل `eleven_v4`. ممنوع Higgsfield.

## دروس انحلّت (لا ترجعها)

- الكادر العمودي: `fov` مال three.js عمودي، فالـ 9:16 يطلع ضيّق. الحل `FOVK = 1.5` وتكبير الشخصيات `s: 1.3` وتقريب المواقع.
- سواد كاذب على الأرض والطاولة بزوايا مايلة (حواف الحبر من العمق): انحل بفحص الاستواء داخل الشيدر (`abs(1./d1 + 1./d2 - 2./d) * d < .004`).
- ظلال الثريا تطلع بيضويات: `castShadow = false`. السما تبين فوق الحيطان: سقف بخامة basic داخل `room`.
- القطار: لا تحط الكاميرا داخله (فريمات لون واحد). وقّفه عند `z = -7` والكاميرا على `x ≈ 3–4`.
- حاويات ورافعات الفاو كانت تسد الكاميرا: مواقعها الحالية بـ `sets.js` مجرّبة.
- بقعة النفط السودة تبين حفرة: انشالت. فلاشات الصحافة صغّرها (نصف قطر 0.2) وخفيها باللقطات القريبة.
- اللافتات فوق لا تتداخل ويّا دائرة المتكلم (فوق يسار) ولا الكابشن (y≈1345).
- مجموعات الكابشن لا تعبر بين جملتين: علم القطع، أو فراغ أكبر من 0.85 ث.
- إذا مصدر مقطع البث مو صالح (تصوير شخص ثاني يهتز): خيار `still` بالتركيب يحط صورة ثابتة بزوم بطيء.
- المجسم: خطوط تقاطع المجسمات تتسنّن حتى ويّا MSAA، فالتنعيم ×2 (رندر بضعف الحجم وتصغير). الحد الأسود بطريقة الهيكل المقلوب (`BackSide`).

## الرخصة

عدّة الستايل الأصلية (Ricks Clips Style Kit) من @caesarscales برخصة MIT — شوف `LICENSE` و `THIRD_PARTY_NOTICES.md`. القصص والمشاهد والشخصيات هنا أصلية.

## المشاهد السينمائية (`cinematic/`)

يحط شخصياتنا الـ2D داخل مشاهد [cinematic-city-blender](https://github.com/Prithvi-Web/cinematic-city-blender) الواقعية، بكاميرا تتحرك بعمق حقيقي. مشهد الميناء جاهز ويترندر بلا بلندر: `node cinematic/engine/render.mjs cinematic/scenes/harbour-test stills 0,36,71`. الشرح الكامل والحدود: [`cinematic/README.md`](cinematic/README.md). مصادر ثانية للمشاهد والأصول: [`SOURCES.md`](SOURCES.md).
