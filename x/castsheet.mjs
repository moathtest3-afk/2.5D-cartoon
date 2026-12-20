// ورقة تصميم شخصيات بأسماء عربية: node castsheet.mjs <spec.json> <out.jpg>
// spec: { w, h, bg, title, sub, brand, cards: [{ x, y, w, h, name, role, chips:[], items:[{ who, x, y, s, o, clip:[x,y,w,h], label }] }], strip: {...} }
import { chromium } from 'playwright'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url)); const root = process.env.WEB || path.join(here, 'web');
const [, , specPath, out] = process.argv; const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
const mime = { '.js': 'text/javascript', '.ttf': 'font/ttf' };
const srv = http.createServer((q, s) => { const u = decodeURIComponent(q.url.split('?')[0]);
  if (u === '/') { s.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); return s.end('<style>@font-face{font-family:C8;src:url(/fonts/cairo.ttf)}@font-face{font-family:LX;src:url(/fonts/lantx.ttf)}</style><canvas id=c></canvas><script type=module>import * as T from "./toon.js";window.T=T;await Promise.all([document.fonts.load("800 40px C8"),document.fonts.load("40px LX")]);window.ready=1</script>'); }
  const p = path.join(root, u); if (!fs.existsSync(p)) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': mime[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(s); }).listen(0);
await new Promise((r) => srv.on('listening', r));
const b = await chromium.launch(); const pg = await b.newPage(); pg.on('pageerror', (e) => console.log('ERR', e.message)); pg.on('console', (m) => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
await pg.goto('http://localhost:' + srv.address().port + '/'); await pg.waitForFunction(() => window.ready, null, { timeout: 60000 });
const d = await pg.evaluate((S) => { const c = document.getElementById('c'); c.width = S.w; c.height = S.h; const g = c.getContext('2d'), INK = '#2b1f1c';
  g.fillStyle = S.bg || '#f1e3c6'; g.fillRect(0, 0, S.w, S.h);
  // paper speckle so the sheet does not read as a flat fill
  for (let i = 0; i < S.w * S.h / 9000; i++) { const x = (Math.sin(i * 12.9898) * 43758.5453 % 1 + 1) % 1 * S.w, y = (Math.sin(i * 78.233) * 12345.678 % 1 + 1) % 1 * S.h; g.fillStyle = i % 2 ? 'rgba(120,90,40,0.07)' : 'rgba(255,255,255,0.25)'; g.fillRect(x, y, 3, 3); }
  const rr = (x, y, w, h, r) => { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); };
  const text = (t, x, y, px, col = INK, font = 'C8', wt = 800, align = 'right') => { g.font = `${wt} ${px}px ${font}`; g.direction = 'rtl'; g.textAlign = align; g.textBaseline = 'alphabetic'; g.fillStyle = col; g.fillText(t, x, y); return g.measureText(t).width; };
  const chr = (it) => { g.save(); if (it.clip) { g.beginPath(); g.rect(...it.clip); g.clip(); } g.translate(it.x - 300 * it.s, it.y - 975 * it.s); g.scale(it.s, it.s); T.drawChar(g, it.who, it.o || {}); g.restore(); };
  const ground = (x, y, w) => { g.fillStyle = 'rgba(60,40,20,0.16)'; g.beginPath(); g.ellipse(x, y + 2, w, w * 0.16, 0, 0, 7); g.fill(); };
  if (S.title) { text(S.title, S.w - 60, 92, 62, INK, 'LX', 400); if (S.sub) text(S.sub, S.w - 60, 138, 26, '#6a5a48', 'C8', 600); }
  if (S.brand) { g.direction = 'ltr'; g.font = '800 34px C8'; g.textAlign = 'left'; g.fillStyle = INK; const tw = g.measureText(S.brand).width; rr(48, 52, tw + 44, 58, 29); g.fillStyle = '#e8862a'; g.fill(); g.lineWidth = 5; g.strokeStyle = INK; g.stroke(); g.fillStyle = '#fff8ea'; g.fillText(S.brand, 70, 93); }
  for (const k of S.cards || []) { rr(k.x + 7, k.y + 9, k.w, k.h, 26); g.fillStyle = 'rgba(60,40,20,0.2)'; g.fill(); rr(k.x, k.y, k.w, k.h, 26); g.fillStyle = k.fill || '#fff8e8'; g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke();
    if (k.band) { g.save(); rr(k.x, k.y, k.w, k.h, 26); g.clip(); g.fillStyle = k.band; g.fillRect(k.x, k.y, k.w, k.bandH || 96); g.fillStyle = INK; g.fillRect(k.x, k.y + (k.bandH || 96), k.w, 5); g.restore(); }
    if (k.num) { g.fillStyle = INK; g.beginPath(); g.arc(k.x + 50, k.y + 49, 30, 0, 7); g.fill(); g.font = '800 32px C8'; g.textAlign = 'center'; g.direction = 'ltr'; g.fillStyle = '#fff8ea'; g.fillText(k.num, k.x + 50, k.y + 61); }
    text(k.name, k.x + k.w - 30, k.y + 66, 50, k.nameCol || INK, 'LX', 400); if (k.role) { const nw = (g.font = '400 50px LX', g.measureText(k.name).width); text(k.role, k.x + k.w - 30 - nw - 22, k.y + 62, 25, k.roleCol || '#4a3a2c', 'C8', 600); }
    let cy = k.y + (k.bandH || 96) + 44; for (const ch of k.chips || []) { g.font = '600 22px C8'; const tw = g.measureText(ch).width; rr(k.x + k.w - 30 - tw - 28, cy - 28, tw + 28, 40, 20); g.fillStyle = '#f3dfb4'; g.fill(); g.lineWidth = 3; g.strokeStyle = INK; g.stroke(); text(ch, k.x + k.w - 44, cy, 22, INK, 'C8', 600); cy += 50; }
    for (const it of k.items || []) { if (it.ground !== false) ground(it.x, it.y, 70 * it.s * (it.gw || 1)); chr(it); if (it.label) text(it.label, it.x, it.y + 34, 19, '#6a5a48', 'C8', 600, 'center'); } }
  if (S.strip) { const s = S.strip; rr(s.x + 7, s.y + 9, s.w, s.h, 26); g.fillStyle = 'rgba(60,40,20,0.2)'; g.fill(); rr(s.x, s.y, s.w, s.h, 26); g.fillStyle = '#fff8e8'; g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke(); text(s.title, s.x + s.w - 30, s.y + 54, 34, INK, 'LX', 400);
    g.fillStyle = '#d9c391'; g.fillRect(s.x + 30, s.gy, s.w - 60, 6); for (const it of s.items) { ground(it.x, s.gy, 60 * it.s); chr({ ...it, y: s.gy }); text(it.label, it.x, s.gy + 40, 21, INK, 'C8', 800, 'center'); } }
  return c.toDataURL('image/jpeg', 0.93); }, spec);
fs.writeFileSync(out, Buffer.from(d.split(',')[1], 'base64')); await b.close(); srv.close(); console.log('wrote', out);
