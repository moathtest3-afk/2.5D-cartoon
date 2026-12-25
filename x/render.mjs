// usage: WEB=<webdir> node render.mjs <outdir> <frames "a-b" or "1,2"> [width]
import { chromium } from 'playwright'; import http from 'http'; import fs from 'fs'; import path from 'path';
const [,, outdir, spec, width = '1080'] = process.argv; fs.mkdirSync(outdir, { recursive: true });
let frames = []; for (const part of spec.split(',')) { if (part.includes('-')) { const [a, b] = part.split('-').map(Number); for (let f = a; f <= b; f++) frames.push(f); } else frames.push(+part); }
const root = process.env.WEB || path.resolve('web');
const MT = { '.js': 'text/javascript', '.html': 'text/html', '.ttf': 'font/ttf', '.json': 'application/json' };
const srv = http.createServer((q, s) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(p)) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': MT[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(s); }).listen(0);
await new Promise(r => srv.on('listening', r));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
pg.on('console', m => { const t = m.text(); if (!t.includes('GPU stall')) console.log('PAGE', t); }); pg.on('pageerror', e => console.log('ERR', e.message, e.stack));
await pg.goto(`http://localhost:${srv.address().port}/index.html?w=${width}&${process.env.Q || ''}`);
await pg.waitForFunction(() => window.ready || window.err, null, { timeout: 180000 });
if (await pg.evaluate(() => window.err)) { console.log('page error', await pg.evaluate(() => window.err)); process.exit(1); }
if (process.env.SIGNS) { const R = []; for (const f of frames) R.push([f, await pg.evaluate(([f, k]) => window[k](f), [f, process.env.PROBE || 'signIn'])]); fs.writeFileSync(process.env.SIGNS, JSON.stringify(R)); await b.close(); srv.close(); process.exit(0); }
const t0 = Date.now(); let n = 0;
const CARDS = !!process.env.CARDS; // CARDS=1: طبقة الشخصيات وحدها PNG شفاف
for (const f of frames) { const fn = path.join(outdir, `f${String(f).padStart(5, '0')}.${CARDS ? 'png' : 'jpg'}`); if (fs.existsSync(fn)) continue;
  await pg.evaluate((f) => window.prep && window.prep(f), f);
  const d = await pg.evaluate(([f, k]) => { if (k) { window.renderCards(f); return document.getElementById('c').toDataURL('image/png'); } window.renderFrame(f); return document.getElementById('c').toDataURL('image/jpeg', 0.95); }, [f, CARDS]);
  fs.writeFileSync(fn + '.tmp', Buffer.from(d.split(',')[1], 'base64')); fs.renameSync(fn + '.tmp', fn); n++; }
console.log(`done ${n} frames, ${((Date.now() - t0) / Math.max(1, n) / 1000).toFixed(2)} s/frame`);
await b.close(); srv.close();
