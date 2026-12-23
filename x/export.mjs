// يطلع حالة الفريمات لبلندر: WEB=<web> node x/export.mjs <outdir> "a-b,c"
import { chromium } from 'playwright'; import http from 'http'; import fs from 'fs'; import path from 'path'; import crypto from 'crypto';
const [, , out, spec] = process.argv; fs.mkdirSync(out, { recursive: true }); const frames = []; for (const p of spec.split(',')) { const [a, b] = p.split('-').map(Number); for (let f = a; f <= (b ?? a); f++) frames.push(f); }
const root = process.env.WEB, MT = { '.js': 'text/javascript', '.html': 'text/html', '.ttf': 'font/ttf', '.json': 'application/json' };
const srv = http.createServer((q, s) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(p)) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': MT[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(s); }).listen(0); await new Promise((r) => srv.on('listening', r));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), pg = await b.newPage({ viewport: { width: 270, height: 480 } }); pg.on('pageerror', (e) => console.log('ERR', e.message));
await pg.goto(`http://localhost:${srv.address().port}/index.html?w=270`); await pg.waitForFunction(() => window.ready || window.err, null, { timeout: 180000 }); const sv = (n, d) => fs.writeFileSync(path.join(out, n), d); const have = (n) => fs.existsSync(path.join(out, n)); const seen = new Set();
for (const f of frames) { const r = await pg.evaluate((f) => window.exportFrame(f), f);
  for (const o of r.objs) { if (!seen.has(o.g)) { seen.add(o.g); sv(o.g + '.json', JSON.stringify(await pg.evaluate((k) => window.exportGeo(k), o.g))); }
    if (o.map && (!seen.has(o.map[0]) || o.basic)) { const d = await pg.evaluate((k) => window.exportTex(k), o.map[0]); if (d) { const h = o.basic ? o.map[0] + '_' + crypto.createHash('md5').update(d).digest('hex').slice(0, 8) : o.map[0]; if (!have(h + '.png') || !seen.has(h)) sv(h + '.png', Buffer.from(d.split(',')[1], 'base64')); seen.add(o.map[0]); seen.add(h); o.tex = h; } } else if (o.map) o.tex = o.map[0];
    if (o.card) { const h = 'c' + crypto.createHash('md5').update(o.card).digest('hex').slice(0, 12); o.card = h; if (!have(h + '.png')) sv(h + '.png', Buffer.from((await pg.evaluate((i) => window.exportCard(i), o.ci)).split(',')[1], 'base64')); } }
  sv(`f${String(f).padStart(5, '0')}.json`, JSON.stringify(r)); }
console.log('exported', frames.length); await b.close(); srv.close();
