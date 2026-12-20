// node render.mjs SHOT_DIR stills 0,24,71      -> SHOT_DIR/stills/f0000.jpg ...
// node render.mjs SHOT_DIR video  [out.mp4]    -> all frames, then an mp4 without sound. RESUME=1 goes on where it stopped
// KIT=/path/to/cartoon-25d (the cartoon skill: characters and three.js). SS=1 is faster and rougher than the normal 1.5. EMPTY=1 shows the set alone
import { createRequire } from 'module'; import { execSync, execFileSync } from 'child_process'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const req = createRequire(import.meta.url); let pw; try { pw = req('playwright'); } catch { pw = req(execSync('npm root -g').toString().trim() + '/playwright'); }
const here = path.dirname(fileURLToPath(import.meta.url)), [, , dir, mode = 'stills', arg] = process.argv;
if (!dir) { console.log('usage: render.mjs SHOT_DIR stills 0,24 | video [out.mp4]'); process.exit(2); }
const find = () => { const b = process.env.HOME + '/.claude/skills', out = []; const walk = (d, n) => { if (n < 0 || !fs.existsSync(d)) return; for (const e of fs.readdirSync(d)) { const p = path.join(d, e); if (e === 'cartoon-25d') out.push(p); else if (fs.statSync(p).isDirectory()) walk(p, n - 1); } }; walk(b, 3); return out[0]; };
const kit = process.env.KIT ?? find(); if (!kit || !fs.existsSync(kit + '/characters/rick.js')) { console.log('cartoon kit not found, set KIT=/path/to/cartoon-25d'); process.exit(2); }
const shot = path.resolve(dir), roots = { repo: path.resolve(here, '../..'), engine: here, kit: path.resolve(kit), shot }, types = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png' };
const srv = http.createServer((q, s) => { const [, r, ...rest] = decodeURIComponent(q.url.split('?')[0]).split('/'), base = roots[r], p = base && path.join(base, ...rest); if (!p || !p.startsWith(base + path.sep) || !fs.existsSync(p)) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': types[path.extname(p)] ?? 'application/octet-stream' }); if (r === 'kit' && p.endsWith('rick.js') && fs.existsSync(p.replace('rick.js', 'rick_ext.js'))) return s.end(fs.readFileSync(p, 'utf8') + '\n' + fs.readFileSync(p.replace('rick.js', 'rick_ext.js'), 'utf8')); fs.createReadStream(p).pipe(s); }).listen(0, '127.0.0.1');
await new Promise((r) => srv.on('listening', r));
const b = await pw.chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), pg = await b.newPage(); let err = null;
pg.on('console', (m) => { if (!m.text().includes('GPU stall')) console.log('PAGE', m.text()); }); pg.on('pageerror', (e) => { err = e.message; console.log('ERR', e.message); });
await pg.goto(`http://127.0.0.1:${srv.address().port}/engine/index.html?ss=${process.env.SS ?? 1.5}${process.env.EMPTY ? '&empty' : ''}`);
for (let i = 0; i < 1200 && !err && !(await pg.evaluate(() => window.ready)); i++) await new Promise((r) => setTimeout(r, 250)); if (err) { await b.close(); process.exit(1); }
const I = await pg.evaluate(() => window.info), out = path.join(shot, mode === 'video' ? 'frames' : 'stills'); fs.mkdirSync(out, { recursive: true }); const name = (f) => path.join(out, `f${String(f).padStart(4, '0')}.jpg`);
if (mode === 'video' && !process.env.RESUME) for (const f of fs.readdirSync(out)) if (/^f\d{4}\.jpg$/.test(f)) fs.unlinkSync(path.join(out, f));
const F = mode === 'video' ? [...Array(I.N).keys()] : (arg ?? `0,${I.N >> 1},${I.N - 1}`).split(',').map(Number), t0 = Date.now();
for (const f of F) { if (mode === 'video' && fs.existsSync(name(f))) continue; const d = await pg.evaluate((f) => { window.renderFrame(f); return document.getElementById('c').toDataURL('image/jpeg', .96); }, f); if (err) { await b.close(); process.exit(1); } fs.writeFileSync(name(f), Buffer.from(d.split(',')[1], 'base64')); }
console.log(`${F.length} frames, ${((Date.now() - t0) / F.length / 1000).toFixed(2)} s each -> ${out}`); await b.close(); srv.close();
if (mode === 'video') { const mp4 = path.resolve(arg ?? path.join(shot, 'video.mp4')); execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(I.FPS), '-i', path.join(out, 'f%04d.jpg'), '-vf', `scale=${I.OW}:${I.OH}:flags=lanczos,format=yuv420p`, '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-movflags', '+faststart', mp4]); console.log(mp4); }
