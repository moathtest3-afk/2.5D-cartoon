import { chromium } from 'playwright'; import http from 'http'; import fs from 'fs'; import path from 'path';
// تصدير مجسم الحي لبلندر: node hay_dump.mjs <web مال أي مشروع USE hay>، يكتب /tmp/hay
const root = process.argv[2], MT = { '.js': 'text/javascript', '.html': 'text/html' };
const srv = http.createServer((q, s) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(p)) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': MT[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(s); }).listen(0); await new Promise(r => srv.on('listening', r));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), pg = await b.newPage(); pg.on('pageerror', e => console.log('ERR', e.message)); pg.on('console', m => { if (m.type() === 'error') console.log(m.text()); });
await pg.goto(`http://localhost:${srv.address().port}/index.html?w=270&dump=1`); await pg.waitForFunction(() => window.HAY, null, { timeout: 60000 });
const d = await pg.evaluate(() => window.HAY); fs.mkdirSync('/tmp/hay', { recursive: true }); for (const k of ['p', 'nr', 'c', 'k', 'fp', 'fc', 'dp']) fs.writeFileSync(`/tmp/hay/${k}.bin`, Buffer.from(d[k], 'base64')); console.log('verts', d.n); await b.close(); srv.close();
