// حدود اللقطات: node x/shotlist.mjs <مشروع> -> [["hook",0,71],...]
import path from 'path'; const S = await import(path.resolve(process.argv[2], 'web/story.js')); const o = []; for (let f = 0; f < S.TOTAL; f++) { const s = S.shotAt(f); if (!o.length || o[o.length - 1][0] !== s.id) o.push([s.id, f, f]); else o[o.length - 1][2] = f; } console.log(JSON.stringify(o));
