// صورة وحدة بأي قياس: WEB=<web> node cover.mjs out.png <frame> <w> <h> [k دقة الشخصيات]
import { chromium } from 'playwright'; import http from 'http'; import fs from 'fs'; import path from 'path';
const [,, out, f, w, h, k = '1'] = process.argv, root = process.env.WEB, MT = { '.js': 'text/javascript', '.html': 'text/html' };
const srv = http.createServer((q, s) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(p)) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': MT[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(s); }).listen(0); await new Promise(r => srv.on('listening', r));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), pg = await b.newPage({ viewport: { width: 800, height: 800 } }); pg.on('pageerror', e => console.log('ERR', e.message));
await pg.goto(`http://localhost:${srv.address().port}/index.html?w=${w}&h=${h}&k=${k}`); await pg.waitForFunction(() => window.ready || window.err, null, { timeout: 180000 });
const d = await pg.evaluate((f) => { window.renderFrame(f); return document.getElementById('c').toDataURL('image/png'); }, +f); fs.writeFileSync(out, Buffer.from(d.split(',')[1], 'base64')); await b.close(); srv.close();
