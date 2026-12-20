# cinematic: flat characters in a cinematic 3D set

The set comes from [Prithvi-Web/cinematic-city-blender](https://github.com/Prithvi-Web/cinematic-city-blender) (MIT). Nothing is modelled here. Blender renders a few pictures of it ("plates"), they are projected back onto its own meshes, and a browser engine films that with the 2D characters standing inside. One frame takes about 4 s in the cloud, with no GPU and no Blender.

## Ready angles
| Folder | Place | Story in it |
|---|---|---|
| `scenes/harbour-test` | Container harbour at sunrise, wet floor | Boss, worker, third man |
| `scenes/city-crossing` | Manhattan crossing at golden hour, 18 cars driving | Hurried man, kid with a burger, cook. Uses the turning cast of `x/web/toon.js` |

## Quick use: no Blender needed
Needs Node, Playwright, ffmpeg and the `cartoon-25d` skill (characters and three.js). No Blender.
```bash
cp -R cinematic/scenes/city-crossing my-shot                # or harbour-test: same camera, new story
# edit my-shot/scene.js : who stands where and what they do
node cinematic/engine/render.mjs my-shot stills 0,36,71     # look first
node cinematic/engine/render.mjs my-shot video out.mp4      # 72 frames, about 5 minutes, no sound
```
The skill is found under `~/.claude/skills`. Elsewhere: `KIT=/path/to/cartoon-25d`.

## A new camera angle or another world (renders in Blender, slow)
```bash
cinematic/tools/setup.sh                                    # once: pip Blender + the cinematic project, about 3 minutes
mkdir my-shot; cp cinematic/sets/harbour/*.json my-shot/    # edit camera_keys, lens, frames, sun
cinematic/tools/build_set.sh harbour my-shot 612 12         # rough look
cinematic/tools/build_set.sh harbour my-shot                # final plates
```
Cloud, 2 CPU cores: about 5 minutes per plate at 1224 px and 40 samples. Two or three plates per camera move. Keep moves short (a few metres) and reuse angles.

| World | State |
|---|---|
| `harbour` | Used in `scenes/harbour-test/demo.mp4` |
| `city` (Manhattan) | Used in `scenes/city-crossing/demo.mp4`. Builds in about 85 s, 7.48 M triangles. A plate at 1000 px and 14 samples took about 2.6 minutes |
| `village` | Terrain, houses and forest build in the cloud. **Street camera not chosen or rendered yet**: the one in `sets/village` is the project's aerial one |

Only these three worlds exist. Any other city has to be built first, with the cinematic project's own skill or a source from `../SOURCES.md`.

## shot.json
| Key | Meaning |
|---|---|
| `camera_keys`, `lens`, `frames`, `fps`, `aspect` | The film camera. Metres, Blender axes, z up |
| `plates` | Where along the move Blender renders, 0 to 1. `[0,1]` for a small move, `[0,.5,1]` for a cleaner one |
| `remove` | Blender object or collection names to leave out (`men`, `gull`: our characters replace them) |
| `ground` | Height band that counts as flat floor (no ink on it) and `z`, where feet stand |
| `movers`, `freeze` | A Blender collection (`traffic`) whose moving objects become separate meshes and really drive. Time is frozen at frame `freeze` while the plates are rendered, with and without them |
| `reflection`, `shadow` | 0 to 1. Reflection only on wet or polished floors. Shadow direction comes from `sun` |
| `ink`, `toon` | Outline strength and distance; smoothing, contrast and saturation of the plates |

After a change in `look.json` or `toon`: `tools/regrade.sh harbour my-shot`.

## scene.js
`export default ({ man, birds, cl, ease, back, hump, scene, T }) => (t) => { ... }`, called with seconds.
`man(outfit)` is a character from the kit. `man((ctx, pose) => ...)` draws any other character, such as a sprite image: origin between the feet, up is negative y, 640 units tall. Then `.put(x, y, scale, pose, { z, flip })`.

The turning cast: `import { drawChar } from '/repo/x/web/toon.js'`, see `scenes/city-crossing/scene.js` for walking, turning and kerb height.

## Known faults
- City: a pale patch on the orange taxi (another car hid that side in the plates), the big screen is cropped to "IRED.", the light is red while cars drive, and the man's raised arm reads as a black line on his hair at the end.
- Reflections of far things on the wet floor double for a moment halfway between two plates, and a light patch moves at lower left. A third plate should reduce it (not confirmed).
- Harbour: trucks and the hanging container stand still, they are part of the plates.
- Signs are in English and belong to invented companies.

Licence of the set's meshes and pictures in `scenes/*/web`: MIT, see `THIRD_PARTY_cinematic-city-blender_LICENSE.txt`.
