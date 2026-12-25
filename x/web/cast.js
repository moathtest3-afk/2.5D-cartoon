
// ================= cast additions (Muath / X_man videos) — same locked look =================
HATS.ghutra = (g, cx, cy, o) => { const c = o.hatCol ?? "#fbfaf6";
  const dome = [[cx - 104, cy - 6], ...qc([cx - 104, cy - 6], [cx - 112, cy - 124], [cx, cy - 122]), ...qc([cx, cy - 122], [cx + 112, cy - 124], [cx + 104, cy - 6]), ...qc([cx + 104, cy - 6], [cx + 70, cy - 66], [cx, cy - 70]), ...qc([cx, cy - 70], [cx - 70, cy - 66], [cx - 104, cy - 6])];
  softShade(g, dome, cx, cy - 80, 110, c, mulc(c, 0.84)); inkRing(g, dome, 9, 0.3, Math.PI * 0.5, FC);
  for (const k of [0, 14]) line(g, qc([cx - 92, cy - 84 + k], [cx, cy - 108 + k], [cx + 92, cy - 84 + k]), 9, "#1d1a1c"); };
HAIR_BEHIND.ghutraBack = (g, cx, cy, o) => { const c = o.hatCol ?? "#fbfaf6"; const pts = [[cx - 108, cy - 40], ...qc([cx - 108, cy - 40], [cx - 150, cy + 80], [cx - 120, cy + 170]), [cx - 50, cy + 150], [cx + 50, cy + 150], ...qc([cx + 120, cy + 170], [cx + 150, cy + 80], [cx + 108, cy - 40])];
  softShade(g, pts, cx, cy + 40, 150, c, mulc(c, 0.8)); inkRing(g, pts, 9, 0.3, Math.PI * 0.5, FC); };
OUTFIT.thobe = (g, b, o) => { const c = o.top ?? "#f7f5ef"; g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40);
  for (const s of [-1, 1]) { P(g, [[b.cx, b.y0 + 2], [b.cx + s * 30, b.y0 - 8], [b.cx + s * 22, b.y0 + 20]]); fillLine(g, "#ffffff", 3); }
  line(g, [[b.cx, b.y0 + 14], [b.cx, b.y0 + 120]], 3, "#b9b3a6"); for (const k of [34, 62, 90]) ell(g, b.cx, b.y0 + k, 4.5, 4.5, "#d9d3c6", 2);
  for (const dx of [-36, 34]) line(g, qc([b.cx + dx, b.y0 + 130], [b.cx + dx * 1.1, b.y0 + 170], [b.cx + dx * 0.9, b.y1 + 6]), 2.2, "#cfc8ba"); };
OUTFIT.robe = (g, b, o) => { const c = o.top ?? "#1f1d24"; g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40);
  P(g, [[b.cx - 22, b.y0 - 10], [b.cx + 22, b.y0 - 10], [b.cx + 14, b.y0 + 70], [b.cx - 14, b.y0 + 70]]); fillLine(g, "#f7f4ee", 3);
  line(g, [[b.cx, b.y0 - 6], [b.cx, b.y0 + 68]], 2.5, "#bdb7aa");
  for (const s of [-1, 1]) { P(g, [[b.cx + s * 24, b.y0 - 12], [b.cx + s * 52, b.y0 - 4], [b.cx + s * 44, b.y1 + 20], [b.cx + s * 30, b.y1 + 20]]); fillLine(g, o.trim ?? "#a12a34", 3); } };
OUTFIT.sailor = (g, b, o) => { g.fillStyle = "#f4f6f8"; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); for (let k = 30; k < 150; k += 24) { g.fillStyle = o.top ?? "#2f5f9a"; g.fillRect(b.x0 - 20, b.y0 + k, b.w + 40, 11); }
  g.fillStyle = o.pants ?? "#3b3f52"; g.fillRect(b.x0 - 20, b.y1 - 60, b.w + 40, 90); line(g, [[b.x0 - 20, b.y1 - 60], [b.x1 + 20, b.y1 - 60]], 3); };
PROPS.folder = (g, x, y) => { P(g, [[x - 34, y - 26], [x + 34, y - 26], [x + 34, y + 30], [x - 34, y + 30]]); fillLine(g, "#e8a23a", 3.5, FC); P(g, [[x - 34, y - 26], [x - 6, y - 26], [x - 2, y - 36], [x - 30, y - 36]]); fillLine(g, "#e8a23a", 3, FC); P(g, [[x - 22, y - 12], [x + 22, y - 12], [x + 22, y + 8], [x - 22, y + 8]]); fillLine(g, "#fff", 2, FC); };
PROPS.gavel = (g, x, y) => { line(g, [[x, y], [x + 14, y - 64]], 11, FC); line(g, [[x, y], [x + 14, y - 64]], 6, "#a8743f"); g.save(); g.translate(x + 16, y - 72); g.rotate(0.2); P(g, sup(0, 0, 34, 17, 4, 4)); fillLine(g, "#7a4a2a", 4, FC); g.restore(); };
PROPS.paper = (g, x, y) => { P(g, [[x - 30, y - 44], [x + 30, y - 44], [x + 30, y + 40], [x - 30, y + 40]]); fillLine(g, "#fbf8ee", 3.5, FC); for (let i = 0; i < 5; i++) line(g, [[x - 20, y - 28 + i * 13], [x + 20, y - 28 + i * 13]], 2.4, "#8a8a9a"); ell(g, x + 12, y + 26, 9, 9, "#c0392b", 2); };

// ---------- street cast (burger) ----------
HATS.chef = (g, cx, cy) => { g.save(); g.translate(cx, cy - 6); g.rotate(-5 * D2R);
  for (const [x, y, r] of [[-56, -150, 44], [56, -150, 44], [0, -172, 56]]) { const q = sup(x, y, r, r * .9, 2, 2); softShade(g, q, x, y, r, "#fff3d6", "#e2c79a"); inkRing(g, q, 9, .3, Math.PI * .5, FC); }
  const m = [[-78, -66], [-84, -150], [84, -150], [78, -66]]; softShade(g, m, 0, -110, 110, "#fff3d6", "#e8cfa4"); g.strokeStyle = FC; g.lineWidth = 9; g.beginPath(); g.moveTo(-84, -146); g.lineTo(-78, -66); g.moveTo(84, -146); g.lineTo(78, -66); g.stroke();
  for (const x of [-34, 2, 36]) line(g, [[x, -150], [x * .9, -108]], 4, "#b99b6b");
  const b = [[-86, -102], ...qc([-86, -102], [0, -112], [86, -102]), [82, -62], ...qc([82, -62], [0, -74], [-82, -62])]; softShade(g, b, 0, -84, 90, "#e2412f", "#a8261f"); inkRing(g, b, 9, .3, Math.PI * .5, FC); g.restore(); };
HATS.sidara = (g, cx, cy) => { g.save(); g.translate(cx, cy - 8); const p = [[-88, -58], ...qc([-88, -58], [-70, -150], [8, -164]), ...qc([8, -164], [84, -150], [92, -58]), ...qc([92, -58], [0, -78], [-88, -58])];
  softShade(g, p, 0, -100, 95, "#3a3340", "#1f1a26"); line(g, qc([-74, -84], [-10, -100], [10, -158]), 5, "#6a5f78"); inkRing(g, p, 9, .3, Math.PI * .5, FC); g.restore(); };
OUTFIT.stripe = (g, b, o) => { g.fillStyle = "#ffd23f"; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); g.fillStyle = "#ef5b3a"; for (let i = 0; i < 4; i++) g.fillRect(b.x0 - 20, b.y0 + 26 + i * 32, b.w + 40, 14);
  g.fillStyle = "#2f5fa8"; g.fillRect(b.x0 - 20, b.y1 - 40, b.w + 40, 60); line(g, [[b.x0 - 20, b.y1 - 40], [b.x1 + 20, b.y1 - 40]], 4);
  for (const s of [-1, 1]) { P(g, [[b.cx + s * 34, b.y0 - 10], [b.cx + s * 50, b.y0 - 10], [b.cx + s * 52, b.y0 + 110], [b.cx + s * 38, b.y0 + 110]]); fillLine(g, "#24a08c", 3.5); } };
PROPS.istikan = (g, x, y) => { ell(g, x, y + 20, 26, 7, "#f4f0ff", 3.5); P(g, [[x - 14, y - 26], [x + 14, y - 26], [x + 8, y - 4], [x + 13, y + 16], [x - 13, y + 16], [x - 8, y - 4]]); fillLine(g, "#b5401c", 4, FC); g.fillStyle = "#ffe9c9"; g.fillRect(x - 11, y - 24, 22, 7); };
// ---------- tailored suit (pro): real construction, front and back ----------
// line weights: silhouette 11-14 (rig), construction 3 (lapel, collar, hem), stitching and seams 2.2 in a darker tint of the cloth, never black
const goldAnchor = (g, x, y, k = 1) => { const pa = () => { g.beginPath(); g.moveTo(x, y - 5 * k); g.lineTo(x, y + 10 * k); g.moveTo(x - 5.5 * k, y - 2 * k); g.lineTo(x + 5.5 * k, y - 2 * k); g.moveTo(x - 9 * k, y + 3 * k); g.quadraticCurveTo(x - 8 * k, y + 11 * k, x, y + 11 * k); g.quadraticCurveTo(x + 8 * k, y + 11 * k, x + 9 * k, y + 3 * k); g.moveTo(x + 3.6 * k, y - 8.6 * k); g.arc(x, y - 8.6 * k, 3.6 * k, 0, 7); };
  g.lineCap = "round"; g.lineJoin = "round"; pa(); g.lineWidth = 6.6 * k; g.strokeStyle = "#2a1c12"; g.stroke(); pa(); g.lineWidth = 3.3 * k; g.strokeStyle = "#f2c230"; g.stroke(); g.fillStyle = "rgba(255,250,220,0.9)"; g.beginPath(); g.arc(x - 1.2 * k, y - 0.5 * k, 1.1 * k, 0, 7); g.fill(); };
OUTFIT.tailored = (g, b, o) => { const c = o.top ?? "#2b2f3d", y = b.y0, cx = b.cx, hem = b.y1 - 44, pants = o.pants ?? mulc(c, 0.74), seam = mulc(c, 0.55), lap = mulc(c, 1.2), sh = o.shirt ?? "#f6f3ee";
  g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40);
  // trousers under the jacket hem, with the open quarters at the front
  g.fillStyle = pants; g.fillRect(b.x0 - 20, hem, b.w + 40, 80); P(g, [[cx - 15, hem + 1], [cx + 1, hem - 40], [cx + 17, hem + 1]]); g.fill();
  line(g, [[cx + 1, hem - 2], [cx + 1, b.y1 + 10]], 2.2, mulc(pants, 0.62));
  line(g, [[b.x0 - 20, hem], [cx - 15, hem]], 3.4); line(g, [[cx + 17, hem], [b.x1 + 20, hem]], 3.4);
  line(g, qc([cx - 15, hem], [cx - 3, hem - 14], [cx - 1, hem - 52]), 3); line(g, qc([cx + 17, hem], [cx + 4, hem - 12], [cx + 1, hem - 40]), 3);
  // shirt, collar and tie (the knot sits below the chin so it is seen)
  P(g, [[cx - 46, y + 16], [cx + 46, y + 16], [cx, y + 124]]); fillLine(g, sh, 0);
  if (o.tie) { const t = o.tie, bl = [[cx - 6.5, y + 58], [cx + 6.5, y + 58], [cx + 13, y + 104], [cx, y + 120], [cx - 13, y + 104]]; P(g, bl); fillLine(g, t, 3);
    clip(g, bl, () => { for (let k = 0; k < 4; k++) line(g, [[cx - 20, y + 64 + k * 17], [cx + 20, y + 80 + k * 17]], 3.2, mulc(t, 0.72)); });
    P(g, [[cx - 11.5, y + 39], [cx + 11.5, y + 39], [cx + 7.5, y + 59], [cx - 7.5, y + 59]]); fillLine(g, mulc(t, 1.12), 3); line(g, [[cx - 2, y + 62], [cx + 1, y + 72]], 2, mulc(t, 0.62)); }
  for (const s of [-1, 1]) { P(g, [[cx + s * 4, y + 34], [cx + s * 36, y + 24], [cx + s * 27, y + 64], [cx + s * 10, y + 52]]); fillLine(g, "#ffffff", 2.6); }
  // notch lapels with a soft drop shadow so they read as a raised layer; wearer's left over right
  const lapel = (s) => [[cx + s * 46, y + 14], [cx + s * 64, y + 20], [cx + s * 49, y + 54], [cx + s * 36, y + 60], [cx + s * 49, y + 75], [cx - s * 2, y + 128]];
  for (const s of [-1, 1]) { P(g, lapel(s).map(([px, py]) => [px + s * 3, py + 4.5])); g.fillStyle = mulc(c, 0.66); g.fill(); P(g, lapel(s)); fillLine(g, lap, 3); line(g, [[cx + s * 36, y + 60], [cx + s * 26, y + 55]], 2.6); }
  // buttons, pockets, pocket square, lapel pin
  for (const by of [y + 138, y + 163]) { ell(g, cx - 1, by, 5.2, 5.2, mulc(c, 0.48), 2.2); ell(g, cx - 2.6, by - 1.6, 1.5, 1.5, "rgba(255,255,255,0.6)", 0); }
  for (const s of [-1, 1]) { P(g, [[cx + s * 27, y + 150], [cx + s * 64, y + 147], [cx + s * 64, y + 160], [cx + s * 28, y + 163]]); fillLine(g, mulc(c, 1.09), 2.2, seam); }
  P(g, [[cx + 32, y + 100], [cx + 32, y + 92.5], [cx + 58, y + 89], [cx + 58, y + 97]]); fillLine(g, "#fdfcf8", 2.2); line(g, [[cx + 29, y + 101], [cx + 60, y + 97]], 3, seam);
  if (o.pin) goldAnchor(g, cx + 33, y + 76, 0.95); };
OUTFIT_BACK.tailored = (g, b, o) => { const c = o.top ?? "#2b2f3d", y = b.y0, cx = b.cx, hem = b.y1 - 44, seam = mulc(c, 0.55), top = (x) => y + 51 - 15 * (x / 50) ** 2, xs = Array.from({ length: 33 }, (_, i) => -72 + i * 4.5);
  // shirt collar peeking over the jacket collar, centre seam, shaped side seams, single vent, trouser crease
  P(g, [...xs.map((x) => [cx + x, top(x) - 6.5]), ...[...xs].reverse().map((x) => [cx + x, top(x) + 2])]); fillLine(g, "#ffffff", 2.4);
  P(g, [...xs.map((x) => [cx + x, top(x)]), ...[...xs].reverse().map((x) => [cx + x, top(x) + 16])]); fillLine(g, mulc(c, 1.2), 3);
  line(g, [[cx, y + 68], [cx, hem - 50]], 2.2, seam); for (const s of [-1, 1]) line(g, qc([cx + s * 44, y + 66], [cx + s * 30, y + 118], [cx + s * 40, hem - 2]), 2.2, seam);
  P(g, [[cx, hem - 50], [cx + 9, hem + 1], [cx, hem + 1]]); fillLine(g, mulc(c, 0.7), 0); line(g, [[cx, hem - 50], [cx, hem]], 3); line(g, [[cx, hem - 50], [cx + 9, hem]], 2.2, seam);
  line(g, [[cx, hem + 2], [cx, b.y1 + 10]], 2.2, mulc(o.pants ?? mulc(c, 0.74), 0.62)); };
// ---------- folk-tale cast (السعلوة): outfits, hats and props ----------
// dishdasha: one long garment, stand collar, placket with three buttons, chest pocket; o.stripe adds fine stripes
OUTFIT.dish = (g, b, o) => { const c = o.top ?? "#e9e6dc", sm = mulc(c, 0.62), cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40);
  if (o.stripe) for (let x = b.x0 - 16; x <= b.x1 + 16; x += 15) line(g, [[x, y - 20], [x, b.y1 + 20]], 2.6, o.stripe);
  P(g, [[cx - 24, y + 8], [cx + 24, y + 8], [cx + 17, y + 27], [cx - 17, y + 27]]); fillLine(g, mulc(c, 1.08), 3);
  line(g, [[cx, y + 27], [cx, y + 112]], 3, sm); for (const k of [44, 70, 96]) ell(g, cx, y + k, 4.6, 4.6, "#fbfaf4", 2.2);
  P(g, [[cx + 24, y + 78], [cx + 52, y + 76], [cx + 52, y + 106], [cx + 24, y + 108]]); fillLine(g, mulc(c, 1.05), 2.4, sm);
  for (const dx of [-38, 36]) line(g, qc([cx + dx, y + 130], [cx + dx * 1.12, y + 170], [cx + dx * 0.92, b.y1 + 8]), 2.2, sm); };
// flowered frock: round white collar, ribbon and bow at the waist
OUTFIT.frock = (g, b, o) => { const c = o.top ?? "#f2c94c", pr = o.print ?? "#e2453c", cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40);
  for (let r = 0; r < 6; r++) for (let q = -3; q <= 3; q++) { const fx = cx + q * 34 + (r % 2) * 17, fy = y + 46 + r * 26 + (r > 1 ? 16 : 0); for (let a = 0; a < 4; a++) ell(g, fx + 5.4 * Math.cos(a * 1.571 + 0.6), fy + 5.4 * Math.sin(a * 1.571 + 0.6), 4.2, 4.2, pr, 0); ell(g, fx, fy, 2.6, 2.6, "#fffbe8", 0); }
  for (const sd of [-1, 1]) { P(g, [[cx, y + 4], ...qc([cx, y + 4], [cx + sd * 30, y - 12], [cx + sd * 46, y + 10]), ...qc([cx + sd * 46, y + 10], [cx + sd * 26, y + 34], [cx, y + 22])]); fillLine(g, "#fdfbf4", 3); }
  g.fillStyle = pr; g.fillRect(b.x0 - 20, y + 84, b.w + 40, 13); line(g, [[b.x0 - 20, y + 84], [b.x1 + 20, y + 84]], 2.4); line(g, [[b.x0 - 20, y + 97], [b.x1 + 20, y + 97]], 2.4);
  for (const sd of [-1, 1]) { P(g, [[cx, y + 90], [cx + sd * 22, y + 78], [cx + sd * 22, y + 103]]); fillLine(g, pr, 2.6); } ell(g, cx, y + 90, 5.5, 5.5, mulc(pr, 0.8), 2.4);
  for (let i = -2; i <= 2; i++) line(g, [[cx + i * 22, y + 104], [cx + i * 30, b.y1 + 10]], 2, mulc(c, 0.74)); };
// abaya: black, open at the front over a flowered house dress
OUTFIT.abaya = (g, b, o) => { const c = o.top ?? "#1f1d26", dr = o.dress ?? "#7a3f6e", cx = b.cx, y = b.y0, lt = mulc(c, 2.1); g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40);
  const fr = [[cx - 15, y + 50], [cx + 15, y + 50], [cx + 44, b.y1 + 20], [cx - 44, b.y1 + 20]]; P(g, fr); fillLine(g, dr, 0);
  clip(g, fr, () => { for (let r = 0; r < 9; r++) for (const q of [-2, -1, 0, 1, 2]) { const fx = cx + q * 17 + (r % 2) * 8, fy = y + 66 + r * 21; ell(g, fx, fy, 3.4, 3.4, "#f2c94c", 0); ell(g, fx + 6, fy + 8, 2, 2, "#fbe9f2", 0); } });
  line(g, [[cx - 15, y + 50], [cx - 44, b.y1 + 20]], 3.2, lt); line(g, [[cx + 15, y + 50], [cx + 44, b.y1 + 20]], 3.2, lt); line(g, [[cx, y + 4], [cx - 15, y + 50]], 3.2, lt); line(g, [[cx, y + 4], [cx + 15, y + 50]], 3.2, lt);
  for (const dx of [-52, 50]) line(g, qc([cx + dx, y + 60], [cx + dx * 1.1, y + 130], [cx + dx * 0.98, b.y1 + 10]), 2.4, lt); };
OUTFIT_BACK.abaya = (g, b, o) => { const c = o.top ?? "#1f1d26", lt = mulc(c, 2.1); g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); for (const dx of [-40, -14, 14, 40]) line(g, qc([b.cx + dx, b.y0 + 70], [b.cx + dx * 1.12, b.y0 + 140], [b.cx + dx, b.y1 + 10]), 2.4, lt); };
OUTFIT_BACK.dish = (g, b, o) => { const c = o.top ?? "#e9e6dc", sm = mulc(c, 0.62); g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); if (o.stripe) for (let x = b.x0 - 16; x <= b.x1 + 16; x += 15) line(g, [[x, b.y0 - 20], [x, b.y1 + 20]], 2.6, o.stripe);
  line(g, qc([b.x0 - 10, b.y0 + 46], [b.cx, b.y0 + 62], [b.x1 + 10, b.y0 + 46]), 2.6, sm); line(g, [[b.cx, b.y0 + 56], [b.cx, b.y1 + 10]], 2.2, sm); };
OUTFIT_BACK.frock = (g, b, o) => { const c = o.top ?? "#f2c94c", pr = o.print ?? "#e2453c", cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40);
  for (let r = 0; r < 7; r++) for (let q = -3; q <= 3; q++) { const fx = cx + q * 34 + (r % 2) * 17, fy = y + 22 + r * 26 + (r > 2 ? 16 : 0); for (let a = 0; a < 4; a++) ell(g, fx + 5.4 * Math.cos(a * 1.571 + 0.6), fy + 5.4 * Math.sin(a * 1.571 + 0.6), 4.2, 4.2, pr, 0); ell(g, fx, fy, 2.6, 2.6, "#fffbe8", 0); }
  g.fillStyle = pr; g.fillRect(b.x0 - 20, y + 84, b.w + 40, 13); line(g, [[b.x0 - 20, y + 84], [b.x1 + 20, y + 84]], 2.4); line(g, [[b.x0 - 20, y + 97], [b.x1 + 20, y + 97]], 2.4); for (const sd of [-1, 1]) { P(g, [[cx, y + 90], [cx + sd * 24, y + 74], [cx + sd * 24, y + 106]]); fillLine(g, pr, 2.6); } ell(g, cx, y + 90, 5.5, 5.5, mulc(pr, 0.8), 2.4);
  for (let i = -2; i <= 2; i++) line(g, [[cx + i * 22, y + 104], [cx + i * 30, b.y1 + 10]], 2, mulc(c, 0.74)); };
// long coat over a blouse and skirt, lanyard with a card: the researcher
OUTFIT.coat = (g, b, o) => { const c = o.top ?? "#d8a339", cx = b.cx, y = b.y0, sm = mulc(c, 0.62); g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40);
  P(g, [[cx - 32, y - 12], [cx + 32, y - 12], [cx + 15, b.y1 + 20], [cx - 15, b.y1 + 20]]); fillLine(g, o.shirt ?? "#f6f3ee", 0); g.fillStyle = o.pants ?? "#3b4a6a"; g.fillRect(cx - 30, y + 126, 60, b.y1 - y - 100);
  for (const sd of [-1, 1]) { P(g, [[cx + sd * 32, y - 12], [cx + sd * 58, y], [cx + sd * 40, y + 50], [cx + sd * 22, y + 96], [cx + sd * 15, b.y1 + 20], [cx + sd * 80, b.y1 + 20], [cx + sd * 80, y - 20]]); fillLine(g, c, 0); line(g, [[cx + sd * 32, y - 12], [cx + sd * 58, y], [cx + sd * 40, y + 50], [cx + sd * 22, y + 96], [cx + sd * 15, b.y1 + 20]], 3); }
  line(g, [[cx - 18, y - 6], [cx, y + 76]], 3.4, "#2f6fb0"); line(g, [[cx + 18, y - 6], [cx, y + 76]], 3.4, "#2f6fb0");
  P(g, [[cx - 12, y + 74], [cx + 12, y + 74], [cx + 12, y + 104], [cx - 12, y + 104]]); fillLine(g, "#ffffff", 2.6); g.fillStyle = "#2f6fb0"; g.fillRect(cx - 8, y + 79, 8, 9); for (const k of [93, 98]) line(g, [[cx - 8, y + k], [cx + 8, y + k]], 1.8, "#8a8a9a");
  for (const k of [118, 150]) ell(g, cx + 30, y + k, 4.6, 4.6, sm, 2.2); P(g, [[cx - 62, y + 150], [cx - 30, y + 148], [cx - 30, y + 160], [cx - 62, y + 162]]); fillLine(g, mulc(c, 1.08), 2.2, sm); };
// kufi: crocheted skull cap
HATS.kufi = (g, cx, cy, o) => { const c = o.hatCol ?? "#fbfaf4"; g.save(); g.translate(cx, cy); const d = [[-88, -56], ...qc([-88, -56], [-92, -120], [0, -120]), ...qc([0, -120], [92, -120], [88, -56]), ...qc([88, -56], [0, -72], [-88, -56])];
  softShade(g, d, 0, -90, 95, c, mulc(c, 0.8)); clip(g, d, () => { for (let k = -160; k <= 160; k += 22) { line(g, [[k - 60, -130], [k + 60, -40]], 2, mulc(c, 0.78)); line(g, [[k + 60, -130], [k - 60, -40]], 2, mulc(c, 0.78)); } g.fillStyle = mulc(c, 0.9); g.fillRect(-100, -74, 200, 22); line(g, qc([-90, -72], [0, -88], [90, -72]), 2.4, mulc(c, 0.7)); }); inkRing(g, d, 9, 0.3, Math.PI * 0.5, FC); g.restore(); };
// props
PROPS.cane = (g, x, y) => { const q = [...qc([x - 30, y - 6], [x - 34, y - 44], [x - 4, y - 40]), ...qc([x - 4, y - 40], [x + 14, y - 36], [x + 12, y]), [x + 18, y + 372]]; line(g, q, 13, FC); line(g, q, 7.5, "#a8743f"); ell(g, x + 18, y + 374, 8, 5, "#3a2a22", 0); };
PROPS.tube = (g, x, y) => { const cy = y + 40; g.beginPath(); g.arc(x, cy, 50, 0, 7); g.lineWidth = 38; g.strokeStyle = FC; g.stroke(); g.beginPath(); g.arc(x, cy, 50, 0, 7); g.lineWidth = 28; g.strokeStyle = "#34343c"; g.stroke();
  g.beginPath(); g.arc(x, cy, 56, 3.5, 4.6); g.lineWidth = 6; g.strokeStyle = "rgba(255,255,255,0.55)"; g.lineCap = "round"; g.stroke(); line(g, [[x + 34, cy + 34], [x + 44, cy + 44]], 7, "#b8332b"); };
PROPS.tablet = (g, x, y) => { const q = sup(x, y - 6, 34, 42, 5, 5); softShade(g, q, x, y - 10, 50, "#d2ab74", "#a9814e"); inkRing(g, q, 7, 0.3, Math.PI * 0.5, FC); for (let r = 0; r < 5; r++) for (let k = 0; k < 4; k++) { const wx = x - 22 + k * 14 + (r % 2) * 4, wy = y - 34 + r * 14; P(g, [[wx, wy], [wx + 7, wy + 2], [wx + 1, wy + 8]]); fillLine(g, "#6e4f2c", 0); } };
PROPS.lantern = (g, x, y) => { const gl = g.createRadialGradient(x, y + 44, 4, x, y + 44, 76); gl.addColorStop(0, "rgba(255,214,110,0.75)"); gl.addColorStop(1, "rgba(255,214,110,0)"); g.fillStyle = gl; g.beginPath(); g.arc(x, y + 44, 76, 0, 7); g.fill();
  line(g, qc([x - 14, y + 16], [x, y - 8], [x + 14, y + 16]), 4.5, FC); P(g, [[x - 18, y + 16], [x + 18, y + 16], [x + 12, y + 26], [x - 12, y + 26]]); fillLine(g, "#4a6a5a", 3.5, FC);
  P(g, sup(x, y + 46, 20, 22, 2.4, 2.4)); fillLine(g, "#ffe9a8", 4, FC); P(g, [[x - 5, y + 54], ...qc([x - 5, y + 54], [x - 8, y + 42], [x, y + 34]), ...qc([x, y + 34], [x + 8, y + 42], [x + 5, y + 54])]); fillLine(g, "#f08a1c", 0);
  P(g, [[x - 20, y + 66], [x + 20, y + 66], [x + 16, y + 80], [x - 16, y + 80]]); fillLine(g, "#4a6a5a", 3.5, FC); };
// ================= طاقم السوگ البغدادي القديم =================
// leather apron over a striped shirt, tool pocket, brass chain: the watchmaker
OUTFIT.saati = (g, b, o) => { const c = o.top ?? "#e8dfc8", cx = b.cx, y = b.y0, lt = o.leather ?? "#8a5a34", sm = mulc(lt, 0.62); g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40);
  for (let x = b.x0 - 16; x <= b.x1 + 16; x += 13) line(g, [[x, y - 20], [x, b.y1 + 20]], 2.6, o.stripe ?? "#7f93a8"); g.fillStyle = o.pants ?? "#4a4038"; g.fillRect(b.x0 - 20, b.y1 - 40, b.w + 40, 60);
  for (const s of [-1, 1]) { P(g, [[cx, y + 26], [cx + s * 30, y + 8], [cx + s * 38, y + 30], [cx + s * 16, y + 48]]); fillLine(g, "#fbf7ec", 2.8); } P(g, [[cx - 9, y + 30], [cx + 9, y + 30], [cx + 6, y + 44], [cx - 6, y + 44]]); fillLine(g, "#7a2f35", 2.6);
  for (const s of [-1, 1]) line(g, [[cx + s * 40, y - 6], [cx + s * 36, y + 66]], 9, lt);
  const ap = [[cx - 42, y + 62], [cx + 42, y + 62], [cx + 58, y + 112], [cx + 62, b.y1 - 6], ...qc([cx + 62, b.y1 - 6], [cx, b.y1 + 12], [cx - 62, b.y1 - 6]), [cx - 58, y + 112]]; softShade(g, ap, cx, y + 130, 120, lt, mulc(lt, 0.7)); P(g, ap); fillLine(g, null, 3.4);
  line(g, [[cx - 38, y + 68], [cx + 38, y + 68]], 2, mulc(lt, 1.5)); for (const s of [-1, 1]) ell(g, cx + s * 36, y + 66, 5, 5, "#e2b23e", 2.4);
  // tools stand in the pocket
  line(g, [[cx - 22, y + 134], [cx - 22, y + 104]], 6, "#c94f3a"); line(g, [[cx - 22, y + 104], [cx - 22, y + 94]], 3.4, "#d5dae0"); line(g, [[cx - 6, y + 134], [cx - 8, y + 98]], 3.2, "#d5dae0"); line(g, [[cx, y + 134], [cx - 2, y + 98]], 3.2, "#d5dae0"); ell(g, cx + 20, y + 118, 13, 13, "#e2b23e", 3); ell(g, cx + 20, y + 118, 8.5, 8.5, "#fdf8ea", 0); line(g, [[cx + 20, y + 112], [cx + 20, y + 118], [cx + 25, y + 120]], 2);
  P(g, [[cx - 38, y + 126], [cx + 38, y + 126], [cx + 34, y + 172], [cx - 34, y + 172]]); fillLine(g, mulc(lt, 1.14), 3); line(g, [[cx - 32, y + 133], [cx + 32, y + 133]], 2, sm); };
OUTFIT_BACK.saati = (g, b, o) => { const c = o.top ?? "#e8dfc8", cx = b.cx, y = b.y0, lt = o.leather ?? "#8a5a34"; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); for (let x = b.x0 - 16; x <= b.x1 + 16; x += 13) line(g, [[x, y - 20], [x, b.y1 + 20]], 2.6, o.stripe ?? "#7f93a8"); g.fillStyle = o.pants ?? "#4a4038"; g.fillRect(b.x0 - 20, b.y1 - 40, b.w + 40, 60);
  line(g, [[cx - 40, y - 6], [cx + 58, y + 122]], 9, lt); line(g, [[cx + 40, y - 6], [cx - 58, y + 122]], 9, lt); line(g, [[b.x0 - 20, y + 124], [b.x1 + 20, y + 124]], 8, lt); for (const s of [-1, 1]) { P(g, [[cx, y + 124], [cx + s * 24, y + 110], [cx + s * 24, y + 136]]); fillLine(g, mulc(lt, 1.14), 2.6); line(g, [[cx, y + 126], [cx + s * 12, y + 164]], 5, lt); } };
// white dishdasha under a brown jacket, watch chain, the tower key on a cord. stain: clock oil on the white cloth
OUTFIT.mukhtar = (g, b, o) => { const c = o.top ?? "#f4f0e4", j = o.jacket ?? "#5f4634", cx = b.cx, y = b.y0, sm = mulc(c, 0.72), hem = y + 196; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40);
  for (const dx of [-40, -14, 16, 40]) line(g, qc([cx + dx, y + 180], [cx + dx * 1.1, y + 250], [cx + dx * 0.95, b.y1 + 8]), 2.3, sm); line(g, [[cx, y + 22], [cx, y + 128]], 2.8, sm); for (const k of [50, 78, 106]) ell(g, cx, y + k, 4.6, 4.6, "#d9c38a", 2.2);
  for (const s of [-1, 1]) { P(g, [[cx, y + 24], [cx + s * 22, y + 10], [cx + s * 26, y + 26], [cx + s * 8, y + 38]]); fillLine(g, "#ffffff", 2.6);
    P(g, [[cx + s * 34, y - 14], [cx + s * 27, y + 60], [cx + s * 24, y + 150], [cx + s * 34, hem], [cx + s * 90, hem + 4], [cx + s * 90, y - 20]]); fillLine(g, j, 3.2);
    P(g, [[cx + s * 34, y - 12], [cx + s * 58, y + 10], [cx + s * 52, y + 44], [cx + s * 42, y + 48], [cx + s * 50, y + 60], [cx + s * 26, y + 112]]); fillLine(g, mulc(j, 1.24), 3);
    P(g, [[cx + s * 38, y + 144], [cx + s * 68, y + 141], [cx + s * 68, y + 154], [cx + s * 38, y + 157]]); fillLine(g, mulc(j, 1.12), 2.4); }
  line(g, qc([cx - 30, y + 118], [cx - 2, y + 146], [cx + 28, y + 122]), 4.4, FC); line(g, qc([cx - 30, y + 118], [cx - 2, y + 146], [cx + 28, y + 122]), 2.4, "#e9bd4a");
  if (o.stain) { for (const [x, yy, w, h, r] of [[-2, 206, 26, 11, -0.35], [14, 222, 15, 8, 0.3], [-20, 226, 8, 6, 0], [6, 240, 5, 9, 0.1]]) ell(g, cx + x, y + yy, w, h, "rgba(34,28,38,0.82)", 0, r); } };
OUTFIT_BACK.mukhtar = (g, b, o) => { const c = o.top ?? "#f4f0e4", j = o.jacket ?? "#5f4634", cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); for (const dx of [-40, -14, 16, 40]) line(g, qc([cx + dx, y + 190], [cx + dx * 1.1, y + 250], [cx + dx * 0.95, b.y1 + 8]), 2.3, mulc(c, 0.72));
  g.fillStyle = j; g.fillRect(b.x0 - 20, y - 20, b.w + 40, 218); line(g, [[b.x0 - 20, y + 198], [b.x1 + 20, y + 198]], 3.4); line(g, [[cx, y + 30], [cx, y + 198]], 2.4, mulc(j, 0.6)); P(g, qc([cx - 40, y - 4], [cx, y + 22], [cx + 40, y - 4])); fillLine(g, mulc(j, 1.24), 3); line(g, [[cx - 34, y + 120], [cx + 34, y + 120]], 5, mulc(j, 0.7)); };
// undershirt and striped pyjama trousers: straight out of bed on the roof
OUTFIT.bijama = (g, b, o) => { const cx = b.cx, y = b.y0, c = o.top ?? "#fbfaf4", w = y + 116, st = o.stripe ?? "#4f7fa8"; g.fillStyle = "#f3e3d2"; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40);
  P(g, [[cx - 40, y - 20], ...qc([cx - 40, y - 6], [cx - 40, y + 44], [b.x0 - 20, y + 62]), [b.x0 - 20, w], [b.x1 + 20, w], ...qc([b.x1 + 20, y + 62], [cx + 40, y + 44], [cx + 40, y - 6]), [cx + 26, y - 20], ...qc([cx + 26, y + 6], [cx, y + 48], [cx - 26, y + 6]), [cx - 26, y - 20]]); fillLine(g, c, 3);
  for (const dx of [-34, -12, 12, 34]) line(g, [[cx + dx, y + 66], [cx + dx * 1.05, w - 4]], 2, mulc(c, 0.86));
  g.fillStyle = "#f2efe6"; g.fillRect(b.x0 - 20, w, b.w + 40, b.y1 - w + 30); for (let x = b.x0 - 14; x <= b.x1 + 14; x += 17) line(g, [[x, w], [x, b.y1 + 20]], 6, st); g.fillStyle = "#f2efe6"; g.fillRect(b.x0 - 20, w - 6, b.w + 40, 15); line(g, [[b.x0 - 20, w - 6], [b.x1 + 20, w - 6]], 3); line(g, [[b.x0 - 20, w + 9], [b.x1 + 20, w + 9]], 2.4);
  line(g, qc([cx - 3, w + 2], [cx - 20, w + 22], [cx - 12, w + 40]), 3.6, FC); line(g, qc([cx + 3, w + 2], [cx + 18, w + 18], [cx + 10, w + 34]), 3.6, FC); };
OUTFIT_BACK.bijama = (g, b, o) => { const cx = b.cx, y = b.y0, c = o.top ?? "#fbfaf4", w = y + 116; g.fillStyle = "#f3e3d2"; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); P(g, [[cx - 34, y - 20], ...qc([cx - 34, y], [cx - 36, y + 40], [b.x0 - 20, y + 62]), [b.x0 - 20, w], [b.x1 + 20, w], ...qc([b.x1 + 20, y + 62], [cx + 36, y + 40], [cx + 34, y]), [cx + 34, y - 20]]); fillLine(g, c, 3);
  g.fillStyle = "#f2efe6"; g.fillRect(b.x0 - 20, w, b.w + 40, b.y1 - w + 30); for (let x = b.x0 - 14; x <= b.x1 + 14; x += 17) line(g, [[x, w], [x, b.y1 + 20]], 6, o.stripe ?? "#4f7fa8"); line(g, [[b.x0 - 20, w], [b.x1 + 20, w]], 3); };
// house dress with small roses, buttoned yoke
OUTFIT.wardi = (g, b, o) => { const c = o.top ?? "#3f4a6e", pr = o.print ?? "#e7a6a0", cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40);
  for (let r = 0; r < 13; r++) for (let q = -3; q <= 3; q++) { const x = cx + q * 32 + (r % 2) * 16, yy = y + 6 + r * 30; if (Math.abs(x) > 62) continue; ell(g, x, yy, 7, 6.4, pr, 0); line(g, qc([x - 3, yy - 1], [x, yy - 5], [x + 3, yy + 1]), 1.8, mulc(pr, 0.66)); P(g, [[x + 6, yy + 5], [x + 14, yy + 5], [x + 8, yy + 11]]); fillLine(g, "#8fb08a", 0); }
  P(g, [[cx - 32, y - 14], [cx + 32, y - 14], [cx + 26, y + 72], ...qc([cx + 26, y + 72], [cx, y + 86], [cx - 26, y + 72])]); fillLine(g, mulc(c, 1.28), 3); line(g, [[cx, y + 10], [cx, y + 76]], 2.4, mulc(c, 0.6)); for (const k of [28, 48, 68]) ell(g, cx, y + k, 4.2, 4.2, "#fdf4e2", 2.2);
  for (const dx of [-44, -16, 16, 44]) line(g, qc([cx + dx, y + 150], [cx + dx * 1.1, y + 230], [cx + dx * 0.95, b.y1 + 8]), 2.4, mulc(c, 0.66)); };
OUTFIT_BACK.wardi = (g, b, o) => { const c = o.top ?? "#3f4a6e", pr = o.print ?? "#e7a6a0", cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); for (let r = 0; r < 13; r++) for (let q = -3; q <= 3; q++) { const x = cx + q * 32 + (r % 2) * 16, yy = y + 6 + r * 30; if (Math.abs(x) > 62) continue; ell(g, x, yy, 7, 6.4, pr, 0); line(g, qc([x - 3, yy - 1], [x, yy - 5], [x + 3, yy + 1]), 1.8, mulc(pr, 0.66)); P(g, [[x + 6, yy + 5], [x + 14, yy + 5], [x + 8, yy + 11]]); fillLine(g, "#8fb08a", 0); } for (const dx of [-44, -16, 16, 44]) line(g, qc([cx + dx, y + 150], [cx + dx * 1.1, y + 230], [cx + dx * 0.95, b.y1 + 8]), 2.4, mulc(c, 0.66)); };
// tea house keeper: collarless shirt, trimmed waistcoat, striped sash, towel on the shoulder
OUTFIT.yelek = (g, b, o) => { const c = o.top ?? "#f6f1e2", v = o.vest ?? "#6e2f3a", tr = "#d9a93c", cx = b.cx, y = b.y0, w = y + 134; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); line(g, [[cx, y + 16], [cx, w]], 2.6, "#c9bfa6"); for (const k of [36, 62, 88]) ell(g, cx, y + k, 4, 4, "#ffffff", 2.2); line(g, qc([cx - 28, y + 6], [cx, y + 30], [cx + 28, y + 6]), 3.4);
  for (const s of [-1, 1]) { P(g, [[cx + s * 30, y - 14], ...qc([cx + s * 30, y + 6], [cx + s * 10, y + 60], [cx + s * 16, w]), [cx + s * 90, w], [cx + s * 90, y - 20]]); fillLine(g, v, 3); line(g, qc([cx + s * 36, y + 2], [cx + s * 17, y + 62], [cx + s * 23, w]), 4.4, tr); for (const k of [56, 80, 104]) ell(g, cx + s * 27, y + k + 6, 3.4, 3.4, tr, 0); P(g, [[cx + s * 40, y + 100], [cx + s * 64, y + 97], [cx + s * 64, y + 106], [cx + s * 40, y + 109]]); fillLine(g, mulc(v, 1.3), 2.2); }
  g.fillStyle = o.pants ?? "#54525c"; g.fillRect(b.x0 - 20, w + 24, b.w + 40, b.y1 - w + 10); line(g, [[cx, w + 30], [cx, b.y1 + 8]], 2.4, "#35343c"); g.fillStyle = "#c98f3a"; g.fillRect(b.x0 - 20, w, b.w + 40, 26); for (const k of [5, 13, 21]) line(g, [[b.x0 - 20, w + k], [b.x1 + 20, w + k]], 3, ["#7a2f35", "#f3e2b8", "#2f5a62"][(k - 5) / 8]); line(g, [[b.x0 - 20, w], [b.x1 + 20, w]], 3); line(g, [[b.x0 - 20, w + 26], [b.x1 + 20, w + 26]], 3); P(g, [[cx + 30, w + 14], [cx + 44, w + 14], [cx + 50, w + 58], [cx + 32, w + 58]]); fillLine(g, "#c98f3a", 2.8);
  P(g, [[cx - 62, y - 16], [cx - 34, y - 16], [cx - 28, y + 84], [cx - 58, y + 88]]); fillLine(g, "#fdfbf4", 3.2); for (const k of [54, 64, 74]) line(g, [[cx - 57, y + k + 3], [cx - 30, y + k]], 3.6, "#4f8a96"); };
OUTFIT_BACK.yelek = (g, b, o) => { const v = o.vest ?? "#6e2f3a", cx = b.cx, y = b.y0, w = y + 134; g.fillStyle = v; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); g.fillStyle = o.pants ?? "#54525c"; g.fillRect(b.x0 - 20, w + 24, b.w + 40, b.y1 - w + 10); g.fillStyle = "#c98f3a"; g.fillRect(b.x0 - 20, w, b.w + 40, 26); line(g, [[b.x0 - 20, w], [b.x1 + 20, w]], 3); line(g, [[b.x0 - 20, w + 26], [b.x1 + 20, w + 26]], 3); line(g, [[cx, y + 20], [cx, w]], 2.4, mulc(v, 0.6)); ell(g, cx, y + 66, 17, 17, null, 3); line(g, qc([cx - 24, y + 66], [cx, y + 28], [cx + 24, y + 66]), 3.4, "#d9a93c"); line(g, qc([cx - 24, y + 66], [cx, y + 104], [cx + 24, y + 66]), 3.4, "#d9a93c"); P(g, [[cx + 34, y - 16], [cx + 62, y - 16], [cx + 58, y + 64], [cx + 32, y + 60]]); fillLine(g, "#fdfbf4", 3.2); for (const k of [34, 44]) line(g, [[cx + 32, y + k], [cx + 58, y + k + 3]], 3.6, "#4f8a96"); };
// goldsmith: shirt, bow tie, sage waistcoat with a heavy gold chain
OUTFIT.sayegh = (g, b, o) => { const v = o.vest ?? "#5d6f58", cx = b.cx, y = b.y0, w = y + 158; g.fillStyle = "#fbf8ee"; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); g.fillStyle = o.pants ?? "#3a3a44"; g.fillRect(b.x0 - 20, w, b.w + 40, b.y1 - w + 30);
  P(g, [[cx - 40, y - 16], [cx, y + 82], [cx + 40, y - 16], [cx + 90, y - 20], [cx + 90, w], [cx + 14, w], [cx, w + 16], [cx - 14, w], [cx - 90, w], [cx - 90, y - 20]]); fillLine(g, v, 3.2); line(g, [[cx, y + 82], [cx, w + 14]], 2.8); for (const s of [-1, 1]) { P(g, [[cx + s * 40, y - 14], [cx + s * 54, y + 26], [cx, y + 82]]); fillLine(g, mulc(v, 1.22), 2.8); P(g, [[cx + s * 28, y + 122], [cx + s * 60, y + 118], [cx + s * 60, y + 128], [cx + s * 28, y + 132]]); fillLine(g, mulc(v, 1.15), 2.2); P(g, [[cx, y + 28], [cx + s * 26, y + 14], [cx + s * 26, y + 42]]); fillLine(g, "#8a2f3a", 3); }
  ell(g, cx, y + 28, 6, 7, "#6e222d", 2.6); for (const k of [98, 118, 138]) ell(g, cx + 8, y + k, 4.6, 4.6, "#e2b23e", 2.2); for (const [w1, col] of [[6.6, FC], [4, "#f0c040"]]) line(g, qc([cx + 8, y + 108], [cx + 26, y + 146], [cx + 44, y + 124]), w1, col); ell(g, cx + 45, y + 128, 7, 7, "#f0c040", 2.6); };
OUTFIT_BACK.sayegh = (g, b, o) => { const v = o.vest ?? "#5d6f58", cx = b.cx, y = b.y0, w = y + 158; g.fillStyle = mulc(v, 0.9); g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); g.fillStyle = o.pants ?? "#3a3a44"; g.fillRect(b.x0 - 20, w, b.w + 40, b.y1 - w + 30); line(g, [[b.x0 - 20, w], [b.x1 + 20, w]], 3); line(g, [[cx, y + 10], [cx, w]], 2.4, mulc(v, 0.6)); line(g, [[b.x0 - 10, y + 116], [cx - 8, y + 122]], 4, mulc(v, 0.6)); line(g, [[b.x1 + 10, y + 116], [cx + 8, y + 122]], 4, mulc(v, 0.6)); P(g, [[cx - 9, y + 115], [cx + 9, y + 115], [cx + 9, y + 130], [cx - 9, y + 130]]); fillLine(g, "#e2b23e", 2.4); };
// Baghdadi jarrawiya: a patterned cloth wound round a cap, one end hanging
HATS.jarrawiya = (g, cx, cy, o) => { const c = o.hatCol ?? "#efe4cb", k = o.hatPat ?? "#4a3f4e"; g.save(); g.translate(cx, cy);
  const d = [[-84, -78], ...qc([-84, -78], [-70, -142], [0, -142]), ...qc([0, -142], [70, -142], [84, -78])]; softShade(g, d, 0, -110, 90, "#fbfaf4", "#cfc6b4"); inkRing(g, d, 8, 0.3, Math.PI * 0.5, FC);
  const roll = (x0, y0, x1, y1, bow, w) => { const p = [...qc([x0, y0 - w], [(x0 + x1) / 2, (y0 + y1) / 2 - w - bow], [x1, y1 - w]), ...qc([x1, y1 - w], [x1 + (x1 > x0 ? 16 : -16), y1], [x1, y1 + w]), ...qc([x1, y1 + w], [(x0 + x1) / 2, (y0 + y1) / 2 + w - bow], [x0, y0 + w]), ...qc([x0, y0 + w], [x0 - (x1 > x0 ? 16 : -16), y0], [x0, y0 - w])]; softShade(g, p, 0, y0, 110, c, mulc(c, 0.8)); clip(g, p, () => { for (let q = -130; q <= 130; q += 17) { line(g, [[q, -170], [q + 14, 0]], 2.6, k); } for (let q = -160; q <= -20; q += 14) line(g, qc([-130, q], [0, q - bow], [130, q]), 2.2, k); }); inkRing(g, p, 8, 0.3, Math.PI * 0.5, FC); };
  roll(-94, -62, 94, -84, 18, 17); roll(-92, -90, 92, -62, 18, 17); g.restore(); };
// black faisaliya: tall folded cap with the pinch along the top
HATS.faisaliya = (g, cx, cy, o) => { const c = o.hatCol ?? "#24202b"; g.save(); g.translate(cx, cy - 4); g.rotate(-6 * D2R); const p = [[-94, -54], ...qc([-94, -54], [-100, -118], [-66, -150]), ...qc([-66, -150], [-10, -196], [50, -166]), ...qc([50, -166], [94, -136], [94, -54]), ...qc([94, -54], [0, -76], [-94, -54])]; softShade(g, p, -10, -120, 110, mulc(c, 1.35), c);
  clip(g, p, () => { P(g, [...qc([-80, -146], [-6, -142], [66, -150]), [60, -210], [-80, -210]]); g.fillStyle = mulc(c, 0.7); g.fill(); line(g, qc([-80, -142], [-6, -136], [70, -148]), 4.5, mulc(c, 2.6)); line(g, qc([-94, -76], [0, -98], [94, -76]), 3, mulc(c, 2.2)); }); inkRing(g, p, 9, 0.3, Math.PI * 0.5, FC); g.restore(); };
PROPS.towerkey = (g, x, y) => { g.beginPath(); g.arc(x, y + 14, 21, 0, 7); g.lineWidth = 11; g.strokeStyle = FC; g.stroke(); g.beginPath(); g.arc(x, y + 14, 21, 0, 7); g.lineWidth = 5.5; g.strokeStyle = "#cfa446"; g.stroke(); for (const [w, c] of [[14, FC], [8, "#e2b23e"]]) { line(g, [[x + 4, y + 36], [x + 14, y + 108]], w, c); line(g, [[x + 10, y + 88], [x + 30, y + 84]], w * 0.86, c); line(g, [[x + 13, y + 106], [x + 34, y + 102]], w * 0.86, c); } };
PROPS.naal = (g, x, y) => { g.save(); g.translate(x, y); g.rotate(-0.35); const q = sup(0, -46, 21, 54, 2.2, 2.4); softShade(g, q, 0, -46, 60, "#c9584a", "#8f352d"); inkRing(g, q, 6.5, 0.3, Math.PI * 0.5, FC); P(g, [...qc([-19, -46], [0, -78], [19, -46]), ...qc([19, -46], [0, -58], [-19, -46])]); fillLine(g, "#f2d9a0", 3.6, FC); g.restore(); };
PROPS.tray = (g, x, y) => { for (const [dx, k] of [[-40, 1], [0, 1], [40, 1]]) { P(g, [[x + dx - 11, y - 44], [x + dx + 11, y - 44], [x + dx + 6, y - 26], [x + dx + 10, y - 12], [x + dx - 10, y - 12], [x + dx - 6, y - 26]]); fillLine(g, "#b5481f", 3.4, FC); g.fillStyle = "#ffe9c9"; g.fillRect(x + dx - 8, y - 42, 16, 5); } ell(g, x, y - 6, 68, 12, "#d8b35a", 4.5); ell(g, x, y - 9, 56, 7, "#f0d28a", 0); };
PROPS.goldbag = (g, x, y) => { const p = [...qc([x - 16, y - 34], [x - 62, y + 4], [x - 46, y + 48]), ...qc([x - 46, y + 48], [x, y + 66], [x + 46, y + 48]), ...qc([x + 46, y + 48], [x + 62, y + 4], [x + 16, y - 34])]; softShade(g, p, x, y + 10, 64, "#b98a52", "#805a30"); inkRing(g, p, 7, 0.3, Math.PI * 0.5, FC); for (const [dx, dy] of [[-14, -46], [4, -52], [18, -44]]) ell(g, x + dx, y + dy, 11, 9, "#f5c93a", 3.4); line(g, [[x - 20, y - 32], [x + 20, y - 32]], 7, "#e8d6a8"); ell(g, x, y + 16, 15, 15, "#f5c93a", 3.4); };
// ================= طاقم المدينة الثلجية القديمة =================
// grey morning coat, white shirt, silk cravat and a lily in the lapel: dressed for his own funeral
OUTFIT.dafina = (g, b, o) => { const c = o.top ?? "#7c8594", v = o.vest ?? "#e9dfc6", cx = b.cx, y = b.y0, hem = b.y1 - 40; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); g.fillStyle = o.pants ?? "#3d414c"; g.fillRect(b.x0 - 20, hem, b.w + 40, 70); for (const x of [-46, -28, -10, 10, 28, 46]) line(g, [[cx + x, hem], [cx + x, b.y1 + 10]], 1.8, "#6a7080");
  P(g, [[cx - 38, y - 14], [cx + 38, y - 14], [cx + 20, y + 146], [cx, y + 160], [cx - 20, y + 146]]); fillLine(g, v, 3); P(g, [[cx - 34, y - 14], [cx + 34, y - 14], [cx, y + 66]]); fillLine(g, "#fdfbf4", 2.6);
  P(g, [[cx - 24, y + 14], ...qc([cx - 24, y + 14], [cx, y + 4], [cx + 24, y + 14]), [cx + 16, y + 40], [cx + 9, y + 62], [cx - 9, y + 62], [cx - 16, y + 40]]); fillLine(g, "#8a3346", 3); line(g, qc([cx - 14, y + 34], [cx, y + 42], [cx + 14, y + 34]), 2.2, "#5f1f2e"); ell(g, cx, y + 40, 5, 5, "#f0c040", 2.4);
  for (const k of [84, 106, 128]) ell(g, cx, y + k, 4.4, 4.4, "#b9922f", 2.2); line(g, [[cx, y + 66], [cx, y + 158]], 2.2, "#b8ac8e");
  for (const s of [-1, 1]) { P(g, [[cx + s * 38, y - 12], [cx + s * 60, y + 8], [cx + s * 54, y + 40], [cx + s * 42, y + 46], [cx + s * 52, y + 58], [cx + s * 21, y + 146]]); fillLine(g, mulc(c, 1.2), 3); line(g, qc([cx + s * 21, y + 146], [cx + s * 34, y + 172], [cx + s * 60, hem + 6]), 3.4); }
  line(g, [[cx + 45, y + 70], [cx + 40, y + 92]], 3.4, "#5f8a52"); for (const a of [-1.1, -0.35, 0.4]) { g.save(); g.translate(cx + 46, y + 66); g.rotate(a); ell(g, 0, -11, 5.4, 12, "#ffffff", 2.4); g.restore(); } ell(g, cx + 46, y + 65, 3.6, 3.6, "#f0c040", 0); };
OUTFIT_BACK.dafina = (g, b, o) => { const c = o.top ?? "#7c8594", cx = b.cx, y = b.y0, hem = b.y1 - 24; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); g.fillStyle = o.pants ?? "#3d414c"; g.fillRect(b.x0 - 20, hem, b.w + 40, 60); line(g, [[b.x0 - 20, hem], [b.x1 + 20, hem]], 3); line(g, [[cx, y + 118], [cx, hem]], 3.2); line(g, [[cx, y + 10], [cx, y + 118]], 2.2, mulc(c, 0.62)); for (const s of [-1, 1]) { ell(g, cx + s * 17, y + 118, 4.6, 4.6, mulc(c, 0.5), 2); line(g, qc([cx + s * 56, y + 40], [cx + s * 26, y + 80], [cx + s * 17, y + 118]), 2.2, mulc(c, 0.62)); } };
// mourning dress: near-black teal, lace collar with a cameo, lace tiers on the skirt
OUTFIT.widow = (g, b, o) => { const c = o.top ?? "#2c4148", lc = "#10191d", lt = mulc(c, 1.5), cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40);
  for (const dx of [-30, -15, 15, 30]) line(g, qc([cx + dx, y + 40], [cx + dx * 0.8, y + 90], [cx + dx * 0.6, y + 126]), 2.2, lt); for (let k = 56; k < 124; k += 16) ell(g, cx, y + k, 4, 4, "#0d1417", 2); g.fillStyle = "#1a282d"; g.fillRect(b.x0 - 20, y + 124, b.w + 40, 15); line(g, [[b.x0 - 20, y + 124], [b.x1 + 20, y + 124]], 2.6); line(g, [[b.x0 - 20, y + 139], [b.x1 + 20, y + 139]], 2.6); P(g, [[cx - 9, y + 122], [cx + 9, y + 122], [cx + 9, y + 141], [cx - 9, y + 141]]); fillLine(g, "#b9b3a6", 2.6);
  for (const t of [218, 282, 346]) if (y + t < b.y1 + 6) { const p = [[b.x0 - 20, y + t - 16]]; for (let x = b.x0 - 18; x <= b.x1 + 18; x += 14) p.push(...qc([x, y + t], [x + 7, y + t + 13], [x + 14, y + t])); p.push([b.x1 + 20, y + t - 16]); P(g, p); fillLine(g, mulc(c, 0.62), 2.4); for (let x = b.x0 - 11; x <= b.x1 + 14; x += 14) ell(g, x, y + t - 4, 2, 2, lt, 0); }
  for (const dx of [-42, -18, 18, 42]) line(g, qc([cx + dx, y + 142], [cx + dx * 1.15, y + 230], [cx + dx, b.y1 + 8]), 2.2, lt);
  const q = [[b.x0 - 20, y - 20]]; for (let i = 0; i <= 12; i++) { const a = Math.PI * i / 12; q.push([cx - 62 * Math.cos(a), y + 2 + 40 * Math.sin(a) + (i % 2 ? 7 : 0)]); } q.push([b.x1 + 20, y - 20]); P(g, q); fillLine(g, "#efe9dc", 3); for (let i = 1; i < 12; i++) { const a = Math.PI * i / 12; ell(g, cx - 50 * Math.cos(a), y + 2 + 30 * Math.sin(a), 2.2, 2.2, "#b8ae9c", 0); }
  ell(g, cx, y + 34, 10, 12.5, "#d9a93c", 3); ell(g, cx, y + 34, 6, 8.5, "#7fa3a8", 0); ell(g, cx, y + 33, 2.8, 4.4, "#fdfbf4", 0); };
OUTFIT_BACK.widow = (g, b, o) => { const c = o.top ?? "#2c4148", lt = mulc(c, 1.5), cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); g.fillStyle = "#1a282d"; g.fillRect(b.x0 - 20, y + 124, b.w + 40, 15); for (const s of [-1, 1]) { P(g, [[cx, y + 132], [cx + s * 34, y + 114], [cx + s * 34, y + 152]]); fillLine(g, "#1a282d", 3); P(g, [[cx, y + 134], [cx + s * 10, y + 134], [cx + s * 22, y + 204], [cx + s * 6, y + 196]]); fillLine(g, "#1a282d", 2.6); } ell(g, cx, y + 132, 7, 8, "#2c4148", 2.6);
  for (const t of [218, 282, 346]) if (y + t < b.y1 + 6) { const p = [[b.x0 - 20, y + t - 16]]; for (let x = b.x0 - 18; x <= b.x1 + 18; x += 14) p.push(...qc([x, y + t], [x + 7, y + t + 13], [x + 14, y + t])); p.push([b.x1 + 20, y + t - 16]); P(g, p); fillLine(g, mulc(c, 0.62), 2.4); } for (let k = 20; k < 118; k += 17) ell(g, cx, y + k, 3.6, 3.6, "#0d1417", 2); for (const dx of [-42, 42]) line(g, qc([cx + dx, y + 142], [cx + dx * 1.15, y + 230], [cx + dx, b.y1 + 8]), 2.2, lt); };
// long nightshirt with moons and stars
OUTFIT.nightshirt = (g, b, o) => { const c = o.top ?? "#c9d3e6", sm = mulc(c, 0.7), cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); for (let r = 0; r < 9; r++) for (let q = -2; q <= 2; q++) { const x = cx + q * 27 + (r % 2) * 13 - 6, yy = y + 34 + r * 34; if (Math.abs(x) > 58 || (Math.abs(x - cx) < 16 && r < 4)) continue; if ((r + q) % 2) { ell(g, x, yy, 6.5, 6.5, o.print ?? "#6f83b5", 0); ell(g, x + 3.4, yy - 2, 5.6, 5.6, c, 0); } else { const st = []; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, R = i % 2 ? 2.8 : 6.6; st.push([x + R * Math.cos(a), yy + R * Math.sin(a)]); } P(g, st); fillLine(g, "#e0b04a", 0); } }
  P(g, [[cx - 13, y + 10], [cx + 13, y + 10], [cx + 13, y + 110], [cx, y + 120], [cx - 13, y + 110]]); fillLine(g, mulc(c, 1.06), 2.6, sm); for (const k of [40, 66, 92]) ell(g, cx, y + k, 4.4, 4.4, "#ffffff", 2.2); for (const s of [-1, 1]) { P(g, [...qc([cx, y + 16], [cx + s * 26, y - 6], [cx + s * 44, y + 10]), ...qc([cx + s * 44, y + 10], [cx + s * 30, y + 34], [cx, y + 28])]); fillLine(g, "#ffffff", 2.8); } };
OUTFIT_BACK.nightshirt = (g, b, o) => { const c = o.top ?? "#c9d3e6", cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); for (let r = 0; r < 9; r++) for (let q = -2; q <= 2; q++) { const x = cx + q * 27 + (r % 2) * 13 - 6, yy = y + 34 + r * 34; if (Math.abs(x) > 58) continue; if ((r + q) % 2) { ell(g, x, yy, 6.5, 6.5, o.print ?? "#6f83b5", 0); ell(g, x + 3.4, yy - 2, 5.6, 5.6, c, 0); } } line(g, qc([b.x0 - 10, y + 30], [cx, y + 46], [b.x1 + 10, y + 30]), 2.6, mulc(c, 0.7)); };
// quilted dressing gown with a shawl collar and a tasselled cord, pyjama stripes under it
OUTFIT.robdesham = (g, b, o) => { const c = o.top ?? "#a8823c", col = o.trim ?? "#5a3a34", cx = b.cx, y = b.y0, w = y + 138; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); g.save(); g.globalAlpha = 0.5; for (let k = -300; k <= 460; k += 22) { line(g, [[cx - 80, y + k], [cx + 80, y + k + 150]], 2, mulc(c, 0.7)); line(g, [[cx + 80, y + k], [cx - 80, y + k + 150]], 2, mulc(c, 0.7)); } g.restore();
  const v = [[cx - 34, y - 16], [cx + 34, y - 16], [cx + 3, w]]; P(g, v); fillLine(g, "#f4efe2", 0); clip(g, v, () => { for (let x = -36; x <= 36; x += 12) line(g, [[cx + x, y - 20], [cx + x, w]], 3.4, "#8f4a4a"); }); line(g, [[cx + 3, w], [cx - 6, b.y1 + 10]], 3.2);
  for (const s of [-1, 1]) { P(g, [[cx + s * 32, y - 16], [cx + s * 62, y - 4], ...qc([cx + s * 62, y + 4], [cx + s * 54, y + 80], [cx + 3 + s * 8, w]), [cx + 3, w]]); fillLine(g, col, 3); P(g, [[cx + s * 26, y + 176], [cx + s * 58, y + 173], [cx + s * 58, y + 206], [cx + s * 28, y + 210]]); fillLine(g, mulc(c, 1.1), 2.6); line(g, [[cx + s * 26, y + 178], [cx + s * 58, y + 175]], 7, col); }
  for (const [lw, cc] of [[13, FC], [8, "#e8d6a4"]]) { line(g, [[b.x0 - 20, w + 4], [b.x1 + 20, w + 4]], lw, cc); line(g, qc([cx + 4, w + 6], [cx - 14, w + 34], [cx - 10, w + 66]), lw * 0.7, cc); line(g, qc([cx + 4, w + 6], [cx + 16, w + 30], [cx + 12, w + 52]), lw * 0.7, cc); } for (const [x, k] of [[-10, 70], [12, 56]]) { P(g, [[cx + x - 6, w + k], [cx + x + 6, w + k], [cx + x + 9, w + k + 18], [cx + x - 9, w + k + 18]]); fillLine(g, "#e8d6a4", 2.8); } };
OUTFIT_BACK.robdesham = (g, b, o) => { const c = o.top ?? "#a8823c", cx = b.cx, y = b.y0, w = y + 138; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); g.save(); g.globalAlpha = 0.5; for (let k = -300; k <= 460; k += 22) { line(g, [[cx - 80, y + k], [cx + 80, y + k + 150]], 2, mulc(c, 0.7)); line(g, [[cx + 80, y + k], [cx - 80, y + k + 150]], 2, mulc(c, 0.7)); } g.restore(); P(g, qc([cx - 60, y - 14], [cx, y + 46], [cx + 60, y - 14])); fillLine(g, o.trim ?? "#5a3a34", 3); for (const [lw, cc] of [[13, FC], [8, "#e8d6a4"]]) line(g, [[b.x0 - 20, w + 4], [b.x1 + 20, w + 4]], lw, cc); };
// flannel nightgown with a crocheted shawl tied in front
OUTFIT.shawl = (g, b, o) => { const c = o.top ?? "#e3cfc6", sh = o.shawl ?? "#6f7f5a", cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); for (let k = 150; y + k < b.y1; k += 24) for (let q = -2; q <= 2; q++) { const x = cx + q * 25 + (k % 48 ? 0 : 12); if (Math.abs(x) < 60) { ell(g, x, y + k, 3.6, 3.6, "#b5656b", 0); ell(g, x + 5, y + k + 4, 2, 2, "#7f9a6a", 0); } } for (const dx of [-38, -12, 14, 40]) line(g, qc([cx + dx, y + 150], [cx + dx * 1.12, y + 230], [cx + dx * 0.96, b.y1 + 8]), 2.2, mulc(c, 0.76)); const fr = [[b.x0 - 20, b.y1 - 26]]; for (let x = b.x0 - 18; x <= b.x1 + 18; x += 13) fr.push(...qc([x, b.y1 - 18], [x + 6, b.y1 - 6], [x + 13, b.y1 - 18])); fr.push([b.x1 + 20, b.y1 - 26]); P(g, fr); fillLine(g, "#fbf6ee", 2.4);
  for (const s of [-1, 1]) { const p = [[cx, y + 8], [cx + s * 40, y - 18], [cx + s * 90, y - 18], [cx + s * 90, y + 118], ...qc([cx + s * 70, y + 128], [cx + s * 36, y + 120], [cx, y + 84])]; P(g, p); fillLine(g, sh, 3); clip(g, p, () => { for (let k = -100; k < 190; k += 15) { line(g, [[cx - 90, y + k], [cx + 90, y + k + s * 60]], 2.2, mulc(sh, 1.35)); line(g, [[cx - 90, y + k + 60], [cx + 90, y + k - s * 30]], 2, mulc(sh, 0.72)); } }); P(g, p); fillLine(g, null, 3); } for (const s of [-1, 1]) { P(g, [[cx, y + 78], [cx + s * 8, y + 76], [cx + s * 24, y + 128], [cx + s * 6, y + 132]]); fillLine(g, sh, 2.8); } ell(g, cx, y + 79, 11, 10, mulc(sh, 1.15), 3); };
OUTFIT_BACK.shawl = (g, b, o) => { const c = o.top ?? "#e3cfc6", sh = o.shawl ?? "#6f7f5a", cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); for (const dx of [-38, 40]) line(g, qc([cx + dx, y + 150], [cx + dx * 1.12, y + 230], [cx + dx * 0.96, b.y1 + 8]), 2.2, mulc(c, 0.76)); const p = [[b.x0 - 20, y - 20], [b.x1 + 20, y - 20], [b.x1 + 20, y + 100], [cx, y + 210], [b.x0 - 20, y + 100]]; P(g, p); fillLine(g, sh, 3); clip(g, p, () => { for (let k = -40; k < 260; k += 15) { line(g, [[cx - 90, y + k], [cx, y + k + 50]], 2.2, mulc(sh, 1.35)); line(g, [[cx + 90, y + k], [cx, y + k + 50]], 2.2, mulc(sh, 1.35)); } }); for (let i = 0; i <= 12; i++) { const t = i / 12, x = b.x0 - 14 + t * (b.w + 28), yy = y + 100 + 110 * (1 - Math.abs(t * 2 - 1)); line(g, [[x, yy], [x, yy + 13]], 3, sh); } };
// tail coat thrown over a nightshirt, stethoscope round the neck: dragged out of bed
OUTFIT.hakim = (g, b, o) => { const c = o.top ?? "#2b2f40", cx = b.cx, y = b.y0; g.fillStyle = "#efeadd"; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); for (const x of [-26, -13, 0, 13, 26]) line(g, [[cx + x, y - 10], [cx + x, b.y1 + 10]], 2.4, "#b9c0c9"); for (const k of [48, 80, 112]) ell(g, cx, y + k, 4.4, 4.4, "#ffffff", 2.2);
  for (const s of [-1, 1]) { P(g, [[cx + s * 34, y - 16], [cx + s * 26, y + 70], [cx + s * 30, y + 150], [cx + s * 44, b.y1 + 14], [cx + s * 90, b.y1 + 14], [cx + s * 90, y - 20]]); fillLine(g, c, 3.2); P(g, [[cx + s * 34, y - 14], [cx + s * 60, y + 10], [cx + s * 52, y + 42], [cx + s * 42, y + 46], [cx + s * 50, y + 60], [cx + s * 26, y + 112]]); fillLine(g, mulc(c, 1.5), 3); P(g, [[cx + s * 38, y + 134], [cx + s * 68, y + 130], [cx + s * 68, y + 142], [cx + s * 38, y + 146]]); fillLine(g, mulc(c, 1.25), 2.4); }
  for (const [lw, cc] of [[8.5, FC], [4.6, "#6f7683"]]) { line(g, qc([cx - 32, y - 8], [cx - 34, y + 54], [cx + 2, y + 82]), lw, cc); line(g, qc([cx + 32, y - 8], [cx + 34, y + 54], [cx + 2, y + 82]), lw, cc); line(g, [[cx + 2, y + 82], [cx + 4, y + 116]], lw, cc); } ell(g, cx + 4, y + 124, 12, 12, "#d6b04a", 3.4); ell(g, cx + 4, y + 124, 6.5, 6.5, "#f4efe0", 2); };
OUTFIT_BACK.hakim = (g, b, o) => { const c = o.top ?? "#2b2f40", cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); P(g, qc([cx - 56, y - 14], [cx, y + 36], [cx + 56, y - 14])); fillLine(g, mulc(c, 1.5), 3); line(g, [[cx, y + 118], [cx, b.y1 + 10]], 3, mulc(c, 0.5)); for (const s of [-1, 1]) ell(g, cx + s * 16, y + 118, 4.6, 4.6, "#d6b04a", 2.2); };
// frilled sleeping bonnet with a ribbon
HATS.mobcap = (g, cx, cy, o) => { const c = o.hatCol ?? "#fbf6ee", rb = o.ribbon ?? "#b5656b"; g.save(); g.translate(cx, cy); const d = [[-98, -52], ...qc([-98, -52], [-134, -168], [0, -172]), ...qc([0, -172], [134, -168], [98, -52]), ...qc([98, -52], [0, -78], [-98, -52])]; softShade(g, d, 0, -110, 110, c, mulc(c, 0.8)); for (const x of [-56, -20, 20, 56]) line(g, qc([x * 0.5, -160], [x * 1.1, -120], [x, -74]), 2.6, mulc(c, 0.76)); inkRing(g, d, 8, 0.3, Math.PI * 0.5, FC);
  const f = []; for (let i = 0; i <= 11; i++) { const t = i / 11, x = -112 + 224 * t, y = -50 - 26 * Math.sin(Math.PI * t); f.push([x, y]); } const fr = [...f.map(([x, y]) => [x * 0.94, y - 16])]; for (let i = 11; i > 0; i--) fr.push(...qc(f[i], [(f[i][0] + f[i - 1][0]) / 2, (f[i][1] + f[i - 1][1]) / 2 + 20], f[i - 1], 6)); P(g, fr); fillLine(g, "#ffffff", 5.5, FC); line(g, qc([-96, -70], [0, -100], [96, -70]), 13, FC); line(g, qc([-96, -70], [0, -100], [96, -70]), 7, rb); for (const s of [-1, 1]) { P(g, [[60, -86], [60 + s * 22, -102], [60 + s * 24, -74]]); fillLine(g, rb, 4, FC); } ell(g, 60, -87, 6, 6, mulc(rb, 0.8), 3.4); g.restore(); };
// small tilted mourning hat: ribbon, dark roses, a net veil over the brow
HATS.mourning = (g, cx, cy, o) => { const c = o.hatCol ?? "#1b2529"; g.save(); g.translate(cx + 12, cy - 16); g.rotate(9 * D2R); const br = sup(0, -70, 96, 17, 2, 2); softShade(g, br, 0, -74, 100, mulc(c, 1.4), c); inkRing(g, br, 7.5, 0.3, Math.PI * 0.5, FC); const d = [[-54, -76], [-46, -140], ...qc([-46, -140], [0, -154], [46, -140]), [54, -76], ...qc([54, -76], [0, -62], [-54, -76])]; softShade(g, d, 0, -110, 70, mulc(c, 1.5), c); inkRing(g, d, 8, 0.3, Math.PI * 0.5, FC); line(g, qc([-52, -88], [0, -74], [52, -88]), 12, "#8a8478"); for (const [x, y, r, k] of [[-34, -92, 17, "#7a3346"], [-10, -84, 14, "#93505f"], [-54, -80, 12, "#93505f"]]) { ell(g, x, y, r, r * 0.92, k, 4); line(g, qc([x - r * 0.5, y], [x, y - r * 0.6], [x + r * 0.4, y + 2]), 2.4, mulc(k, 0.6)); } line(g, qc([44, -96], [98, -150], [84, -196]), 8, FC); for (let i = 0; i < 9; i++) { const t = i / 8, x = 44 + 46 * t, y = -96 - 96 * t; line(g, [[x, y], [x + 20 * (1 - t * 0.5), y + 6]], 4.5, "#39484d"); line(g, [[x, y], [x - 12 * (1 - t * 0.5), y - 12]], 4.5, "#39484d"); } g.restore(); };
PROPS.misha = (g, x, y) => { line(g, [[x, y - 92], [x + 6, y + 186]], 14, FC); line(g, [[x, y - 92], [x + 6, y + 186]], 8, "#b98a52"); line(g, [[x - 20, y - 96], [x + 20, y - 97]], 14, FC); line(g, [[x - 20, y - 96], [x + 20, y - 97]], 8, "#b98a52"); const p = [[x - 27, y + 180], [x + 39, y + 178], ...qc([x + 39, y + 178], [x + 44, y + 246], [x + 8, y + 268]), ...qc([x + 8, y + 268], [x - 30, y + 248], [x - 27, y + 180])]; softShade(g, p, x + 4, y + 214, 50, "#a9b4c0", "#66717f"); inkRing(g, p, 6.5, 0.3, Math.PI * 0.5, FC); line(g, [[x + 6, y + 190], [x + 7, y + 236]], 3.4, "#59636f"); };
PROPS.teacup = (g, x, y) => { ell(g, x, y + 4, 38, 9, "#f7f1e6", 4); P(g, [[x - 24, y - 34], [x + 24, y - 34], ...qc([x + 24, y - 34], [x + 22, y], [x, y + 2]), ...qc([x, y + 2], [x - 22, y], [x - 24, y - 34])]); fillLine(g, "#fdfaf2", 4, FC); ell(g, x, y - 34, 24, 6, "#a8582c", 3.4); line(g, qc([x + 23, y - 26], [x + 42, y - 24], [x + 20, y - 8]), 5, FC); for (const d of [-10, 2]) ell(g, x + d, y - 15, 3.6, 3.6, "#b5656b", 0); for (const s of [-7, 8]) line(g, [...qc([x + s, y - 46], [x + s - 9, y - 58], [x + s, y - 68]), ...qc([x + s, y - 68], [x + s + 8, y - 78], [x + s, y - 88])], 3.4, "rgba(120,120,135,0.5)"); };
PROPS.shobak = (g, x, y) => { g.save(); g.translate(x, y); g.rotate(-0.5); for (const [a, b2, w, c] of [[-104, 12, 17, "#8a5a34"], [-84, -20, 34, "#d8b07a"]]) { line(g, [[0, a], [0, b2]], w + 8, FC); line(g, [[0, a], [0, b2]], w, c); } line(g, [[-8, -80], [-8, -26]], 4, "#f0d5a8"); g.restore(); };
PROPS.shahada = (g, x, y) => { g.save(); g.translate(x, y - 34); g.rotate(0.08); P(g, [[-46, -62], [46, -62], [46, 62], [-46, 62]]); fillLine(g, "#f8f0da", 5, FC); g.strokeStyle = "#3a3440"; g.lineWidth = 3; g.strokeRect(-38, -54, 76, 108); g.fillStyle = "#3a3440"; g.font = "800 13px C8, Cairo, sans-serif"; g.textAlign = "center"; g.direction = "rtl"; g.fillText("شهادة وفاة", 0, -33); if (globalThis.USERTAG) { g.direction = "ltr"; g.font = "800 10.5px C8, Cairo, sans-serif"; g.fillStyle = "#f8f0da"; g.fillRect(-33, 47, 66, 12); g.fillStyle = "#b3323c"; g.fillText(globalThis.USERTAG, 0, 57); g.fillStyle = "#3a3440"; } for (const k of [-16, -3, 10]) line(g, [[-28, k], [28, k]], 2.6, "#a39a86"); line(g, qc([-26, 34], [-14, 20], [-6, 36]), 2.8, "#2f4f8a"); line(g, qc([-6, 36], [2, 24], [8, 34]), 2.8, "#2f4f8a"); ell(g, 22, 34, 12, 12, null, 3.4); g.restore(); };
// ================= طاقم شارع الشجرة =================
// traffic chief: white shirt, epaulettes, navy tie and belt, gold badge
OUTFIT.murur = (g, b, o) => { const cx = b.cx, y = b.y0, hem = b.y1 - 58, c = "#f6f5ee"; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); g.fillStyle = "#26365f"; g.fillRect(b.x0 - 20, hem, b.w + 40, 90); g.fillStyle = "#1a1c28"; g.fillRect(b.x0 - 20, hem - 8, b.w + 40, 17); P(g, [[cx - 13, hem - 11], [cx + 13, hem - 11], [cx + 13, hem + 12], [cx - 13, hem + 12]]); fillLine(g, "#e2b23e", 3);
  P(g, [[cx - 9, y + 12], [cx + 9, y + 12], [cx + 13, y + 92], [cx, y + 108], [cx - 13, y + 92]]); fillLine(g, "#26365f", 3); for (const s of [-1, 1]) { P(g, [[cx + s * 2, y + 6], [cx + s * 36, y - 8], [cx + s * 28, y + 26], [cx + s * 9, y + 24]]); fillLine(g, "#ffffff", 3); P(g, [[cx + s * 24, y + 52], [cx + s * 58, y + 50], [cx + s * 58, y + 86], [cx + s * 24, y + 88]]); fillLine(g, "#fffdf6", 2.6, "#a9a698"); line(g, [[cx + s * 24, y + 62], [cx + s * 58, y + 60]], 2.4, "#a9a698"); P(g, [[cx + s * 42, y - 6], [cx + s * 70, y + 6], [cx + s * 68, y + 20], [cx + s * 40, y + 8]]); fillLine(g, "#26365f", 2.8); ell(g, cx + s * 55, y + 7, 3.6, 3.6, "#e2b23e", 0); }
  const st = []; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, R = i % 2 ? 6 : 14; st.push([cx + 41 + R * Math.cos(a), y + 42 + R * Math.sin(a)]); } P(g, st); fillLine(g, "#f0c040", 2.8); };
OUTFIT_BACK.murur = (g, b, o) => { const cx = b.cx, y = b.y0, hem = b.y1 - 58; g.fillStyle = "#f6f5ee"; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); g.fillStyle = "#26365f"; g.fillRect(b.x0 - 20, hem, b.w + 40, 90); g.fillStyle = "#1a1c28"; g.fillRect(b.x0 - 20, hem - 8, b.w + 40, 17); line(g, qc([cx - 50, y + 26], [cx, y + 36], [cx + 50, y + 26]), 2.4, "#a9a698"); };
// high-visibility vest over a shirt
OUTFIT.hivis = (g, b, o) => { const cx = b.cx, y = b.y0, hem = b.y1 - 50, v = o.vest ?? "#ff8a2a"; g.fillStyle = o.top ?? "#5f7fa8"; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); g.fillStyle = o.pants ?? "#4a4f66"; g.fillRect(b.x0 - 20, hem, b.w + 40, 90); for (const s of [-1, 1]) { const p = [[cx + s * 4, y + 40], [cx + s * 30, y - 16], [cx + s * 90, y - 16], [cx + s * 90, hem], [cx + s * 4, hem]]; P(g, p); fillLine(g, v, 3.2); clip(g, p, () => { for (const k of [62, 100]) { g.fillStyle = "#f4f1c8"; g.fillRect(cx - 90, y + k, 180, 15); line(g, [[cx - 90, y + k], [cx + 90, y + k]], 2); line(g, [[cx - 90, y + k + 15], [cx + 90, y + k + 15]], 2); } g.fillStyle = "#f4f1c8"; g.fillRect(cx + s * 40 - 7, y - 16, 14, 80); }); } };
OUTFIT_BACK.hivis = (g, b, o) => { const y = b.y0, hem = b.y1 - 50; g.fillStyle = o.vest ?? "#ff8a2a"; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); g.fillStyle = o.pants ?? "#4a4f66"; g.fillRect(b.x0 - 20, hem, b.w + 40, 90); for (const k of [62, 100]) { g.fillStyle = "#f4f1c8"; g.fillRect(b.x0 - 20, y + k, b.w + 40, 15); } line(g, [[b.x0 - 20, hem], [b.x1 + 20, hem]], 3); };
PROPS.fas = (g, x, y) => { g.save(); g.translate(x, y); g.rotate(0.35); line(g, [[0, 70], [0, -120]], 15, FC); line(g, [[0, 70], [0, -120]], 8, "#b98a52"); P(g, [[-6, -122], [46, -140], ...qc([46, -140], [64, -104], [46, -66]), [-6, -88]]); fillLine(g, "#c23f35", 5, FC); P(g, [[36, -136], [46, -140], ...qc([46, -140], [64, -104], [46, -66]), [36, -72]]); fillLine(g, "#dfe4ec", 3); g.restore(); };
PROPS.needle = (g, x, y) => { g.save(); g.translate(x, y); g.rotate(0.5); line(g, [[0, 40], [0, -128]], 15, FC); line(g, [[0, 40], [0, -122]], 7, "#dfe5ec"); P(g, [[-5, 38], [5, 38], [0, 70]]); fillLine(g, "#dfe5ec", 4, FC); ell(g, 0, -112, 4, 13, FC, 0); line(g, qc([0, -112], [58, -150], [74, -70]), 9, FC); line(g, qc([0, -112], [58, -150], [74, -70]), 4.5, "#7fa6cf"); g.restore(); };
PROPS.goldneedle = (g, x, y) => { g.save(); g.translate(x, y); g.rotate(0.5); line(g, [[0, 40], [0, -128]], 15, FC); line(g, [[0, 40], [0, -122]], 7, "#dfe5ec"); P(g, [[-5, 38], [5, 38], [0, 70]]); fillLine(g, "#dfe5ec", 4, FC); ell(g, 0, -112, 4, 13, FC, 0); line(g, qc([0, -112], [70, -170], [88, -60]), 13, FC); line(g, qc([0, -112], [70, -170], [88, -60]), 7, "#ffcf3a"); g.restore(); };
PROPS.scissors = (g, x, y) => { g.save(); g.translate(x, y); g.rotate(0.35); for (const s of [-1, 1]) { ell(g, s * 19, 34, 17, 21, null, 8); P(g, [[s * 9, 14], [s * -2, 14], [s * -17, -92], [s * -9, -88]]); fillLine(g, "#dfe5ec", 5, FC); } ell(g, 0, 4, 6, 6, "#c9a23a", 3); g.restore(); };
PROPS.threads = (g, x, y) => { for (const [i, c] of [[0, "#7fa6cf"], [1, "#e9edf2"], [2, "#c9d9ea"]]) { const q = qc([x - 34 + i * 6, y - 14 + i * 12], [x + 4, y + 46 + i * 10], [x + 40 - i * 5, y - 12 + i * 12]); line(g, q, 14, FC); line(g, q, 7.5, c); } };
PROPS.onethread = (g, x, y) => { const q = [...qc([x, y + 34], [x - 34, y - 24], [x + 4, y - 60]), ...qc([x + 4, y - 60], [x + 40, y - 96], [x + 6, y - 140])]; line(g, q, 16, FC); line(g, q, 8.5, "#7fa6cf"); };
PROPS.orange = (g, x, y) => { ell(g, x, y - 14, 34, 33, "#f08a2a", 6); ell(g, x - 10, y - 26, 8, 6, "rgba(255,255,255,0.55)", 0); ell(g, x + 8, y - 48, 14, 7, "#4f9a48", 4); };
PROPS.breadp = (g, x, y) => { ell(g, x, y - 8, 46, 26, "#d9964a", 6); line(g, [[x - 20, y - 12], [x - 6, y + 2]], 4, "#a8642a"); line(g, [[x + 2, y - 18], [x + 16, y - 4]], 4, "#a8642a"); };
// ================= طاقم «زيت العاصفة» (بحّارة البصرة والقراصنة) =================
HATS.laffa = (g, cx, cy, o) => { const c = o.hatCol ?? "#fbf6e8", k = o.hatPat ?? "#d8a93f"; g.save(); g.translate(cx, cy);
  const d = [[-78, -110], ...qc([-78, -110], [-60, -196], [6, -192]), ...qc([6, -192], [72, -190], [80, -110])]; softShade(g, d, 0, -150, 80, "#c9543c", "#8f2f28"); inkRing(g, d, 9, 0.3, Math.PI * 0.5, FC);
  const roll = (y, w, r, tilt) => { g.save(); g.rotate(tilt); const p = sup(0, y, w, r, 2.3, 2.3); softShade(g, p, 0, y - 6, w, c, mulc(c, 0.8)); clip(g, p, () => { for (let q = -130; q <= 130; q += 26) line(g, qc([q, y - r], [q + 16, y], [q - 4, y + r]), 2.6, mulc(c, 0.72)); line(g, qc([-w, y + r * 0.45], [0, y + r * 0.2], [w, y + r * 0.45]), 6, k); }); inkRing(g, p, 9, 0.3, Math.PI * 0.5, FC); g.restore(); };
  roll(-122, 92, 27, 0.07); roll(-84, 106, 30, -0.05); g.restore(); };
HATS.bandana = (g, cx, cy, o) => { const c = o.hatCol ?? "#2b8f86"; g.save(); g.translate(cx, cy); P(g, [[86, -62], [128, -44], [120, -22], [92, -44]]); fillLine(g, mulc(c, 0.8), 6, FC); P(g, [[86, -62], [118, -84], [128, -66], [92, -50]]); fillLine(g, c, 6, FC);
  const d = [[-101, -46], ...qc([-101, -46], [-98, -124], [0, -122]), ...qc([0, -122], [98, -124], [101, -46]), ...qc([101, -46], [0, -72], [-101, -46])]; softShade(g, d, 0, -90, 105, c, mulc(c, 0.7)); clip(g, d, () => { for (let i = -4; i <= 4; i++) line(g, qc([i * 26 - 10, -130], [i * 30, -90], [i * 34, -40]), 7, o.hatPat ?? "#f2e6c8"); }); inkRing(g, d, 9, 0.3, Math.PI * 0.5, FC); g.restore(); };
const scorpion = (g, x, y, k, c = "#f2e6c8") => { g.save(); g.translate(x, y); g.scale(k, k); g.lineCap = g.lineJoin = "round"; for (const s of [-1, 1]) { for (const a of [0, 1, 2]) line(g, [[s * 6, -4 + a * 7], [s * 19, -9 + a * 9], [s * 24, 1 + a * 10]], 3.4, c); line(g, [[s * 6, 14], [s * 16, 26], [s * 12, 36]], 4.5, c); ell(g, s * 13, 39, 7, 6, c, 0); P(g, [[s * 8, 40], [s * 15, 54], [s * 20, 40]]); g.fillStyle = c; g.fill(); } P(g, sup(0, 6, 10, 17, 2.2, 2.2)); g.fillStyle = c; g.fill(); line(g, [...qc([0, -8], [0, -34], [15, -34]), ...qc([15, -34], [28, -32], [22, -18])], 6, c); P(g, [[16, -20], [27, -20], [20, -8]]); g.fillStyle = c; g.fill(); g.restore(); };
HATS.pirate = (g, cx, cy, o) => { const c = o.hatCol ?? "#2c2036", t = "#d9a93c"; g.save(); g.translate(cx, cy - 6); for (const [dx, a, q] of [[62, .5, "#e2543c"], [44, .2, "#f0a63a"]]) { g.save(); g.translate(dx, -96); g.rotate(a); const f = [...qc([0, 0], [-34, -70], [4, -128]), ...qc([4, -128], [38, -66], [0, 0])]; softShade(g, f, 0, -60, 60, q, mulc(q, 0.7)); inkRing(g, f, 7, 0.3, Math.PI * 0.5, FC); line(g, [[0, 0], [3, -110]], 3, mulc(q, 0.55)); g.restore(); }
  const b = [[-138, -66], ...qc([-138, -66], [-112, -156], [-44, -128]), ...qc([-44, -128], [0, -186], [44, -128]), ...qc([44, -128], [112, -156], [138, -66]), ...qc([138, -66], [0, -28], [-138, -66])]; softShade(g, b, 0, -96, 130, c, mulc(c, 0.55)); clip(g, b, () => { const e = b.map(([x, y]) => [x * 0.93, (y + 92) * 0.88 - 92]); line(g, [...e, e[0]], 5, t); }); inkRing(g, b, 10, 0.3, Math.PI * 0.5, FC); scorpion(g, 0, -98, 0.86); g.restore(); };
OUTFIT.tabbakh = (g, b, o) => { const cx = b.cx, y = b.y0, c = o.top ?? "#f3e6c9"; OUTFIT.dish(g, b, { top: c, stripe: "#dcc79a" });
  const a = o.apron ?? "#fffdf6"; P(g, [[cx - 38, y + 62], [cx + 38, y + 62], [cx + 64, y + 118], [cx + 66, b.y1 + 20], [cx - 66, b.y1 + 20], [cx - 64, y + 118]]); fillLine(g, a, 4); g.fillStyle = "#c9543c"; g.fillRect(cx - 80, y + 112, 160, 12); line(g, [[cx - 80, y + 112], [cx + 80, y + 112]], 3); line(g, [[cx - 80, y + 124], [cx + 80, y + 124]], 3);
  P(g, [[cx - 27, y + 142], [cx + 27, y + 142], [cx + 24, y + 176], [cx - 24, y + 176]]); fillLine(g, mulc(a, 0.93), 3); line(g, [[cx + 10, y + 158], [cx + 14, y + 122]], 5, "#a8743f"); ell(g, cx + 15, y + 114, 8, 11, "#c8935a", 3); ell(g, cx - 42, y + 168, 11, 8, "rgba(232,176,40,0.65)", 0); ell(g, cx + 46, y + 152, 6, 7, "rgba(232,176,40,0.6)", 0); };
OUTFIT.nokhatha = (g, b, o) => { const cx = b.cx, y = b.y0, c = o.top ?? "#1f4f86", t = "#e8b93e"; g.fillStyle = "#fbf7ec"; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); line(g, [[cx, y + 10], [cx, y + 108]], 3, "#cbbf9f");
  for (const s of [-1, 1]) { P(g, [[cx + s * 26, y - 14], [cx + s * 13, y + 116], [cx + s * 26, b.y1 + 20], [cx + s * 90, b.y1 + 20], [cx + s * 90, y - 20]]); fillLine(g, c, 3.4); line(g, [[cx + s * 33, y - 10], [cx + s * 21, y + 116], [cx + s * 33, b.y1 + 20]], 5.5, t); for (const k of [40, 66, 92]) ell(g, cx + s * 38, y + k, 5, 5, t, 2.4); }
  g.fillStyle = "#b8352e"; g.fillRect(b.x0 - 20, y + 114, b.w + 40, 24); for (const k of [114, 138]) line(g, [[b.x0 - 20, y + k], [b.x1 + 20, y + k]], 3.2); line(g, [[b.x0 - 20, y + 126], [b.x1 + 20, y + 126]], 3.4, t); P(g, [[cx - 16, y + 110], [cx + 16, y + 110], [cx + 16, y + 142], [cx - 16, y + 142]]); fillLine(g, t, 3.4); };
OUTFIT.qursan = (g, b, o) => { const cx = b.cx, y = b.y0, c = o.top ?? "#6a2f7a", t = "#e8b93e"; g.fillStyle = o.shirt ?? "#f2e6c8"; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); if (o.stripe) for (let k = 16; k < 180; k += 26) { g.fillStyle = o.stripe; g.fillRect(b.x0 - 20, y + k, b.w + 40, 12); } else for (const k of [30, 56, 82]) line(g, [[cx - 9, y + k], [cx + 9, y + k + 10]], 3, "#7a5434");
  if (o.coat !== false) for (const s of [-1, 1]) { P(g, [[cx + s * 28, y - 14], [cx + s * 34, y + 120], [cx + s * 22, b.y1 + 20], [cx + s * 90, b.y1 + 20], [cx + s * 90, y - 20]]); fillLine(g, c, 3.4); P(g, [[cx + s * 28, y - 12], [cx + s * 56, y + 6], [cx + s * 48, y + 60], [cx + s * 31, y + 74]]); fillLine(g, mulc(c, 1.35), 3); for (const k of [86, 112]) ell(g, cx + s * 45, y + k, 5, 5, t, 2.4); }
  g.fillStyle = o.pants ?? "#3a2a35"; g.fillRect(cx - (o.coat === false ? 90 : 27), b.y1 - 42, o.coat === false ? 180 : 54, 70); g.fillStyle = "#4a2f22"; g.fillRect(b.x0 - 20, b.y1 - 60, b.w + 40, 21); for (const k of [60, 39]) line(g, [[b.x0 - 20, b.y1 - k], [b.x1 + 20, b.y1 - k]], 3); P(g, [[cx - 14, b.y1 - 64], [cx + 14, b.y1 - 64], [cx + 14, b.y1 - 35], [cx - 14, b.y1 - 35]]); fillLine(g, t, 3.4); };
for (const k of ["tabbakh", "nokhatha", "qursan"]) OUTFIT_BACK[k] = (g, b, o) => { const c = { tabbakh: o.top ?? "#f3e6c9", nokhatha: o.top ?? "#1f4f86", qursan: o.coat === false ? (o.shirt ?? "#f2e6c8") : (o.top ?? "#6a2f7a") }[k]; g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); if (k === "qursan" && o.stripe && o.coat === false) for (let q = 16; q < 180; q += 26) { g.fillStyle = o.stripe; g.fillRect(b.x0 - 20, b.y0 + q, b.w + 40, 12); } g.fillStyle = { tabbakh: "#c9543c", nokhatha: "#b8352e", qursan: "#4a2f22" }[k]; g.fillRect(b.x0 - 20, k === "qursan" ? b.y1 - 60 : b.y0 + 113, b.w + 40, k === "tabbakh" ? 12 : 22); line(g, [[b.cx, b.y0 + 40], [b.cx, b.y1 - 62]], 2.4, mulc(c, 0.65)); };
export const CASTX = {
  // زيت العاصفة
  abboud:  { turn: true, outfit: "tabbakh", backDraw: true, hat: "laffa", hair: "#6a625a", moustache: "#6a625a", mst: "walrus", browCol: "#4a443e", shoes: "#8a5a2b" },
  nokhatha:{ turn: true, gown: 70, outfit: "nokhatha", backDraw: true, hat: "shmagh", hatPat: "#c8323a", hairStyle: "ghutraBack", moustache: "#1c181d", mst: "handlebar", shoes: "#5a3b2a" },
  bahri1:  { turn: true, outfit: "sailor", top: "#2a9d8f", pants: "#7a5a3a", hat: "bandana", hatCol: "#d9822b", hatPat: "#f7e8c0", shoes: "#5a3b2a" },
  bahri2:  { turn: true, outfit: "dish", top: "#9cc3c9", backDraw: true, hat: "kufi", moustache: "#2a2320", shoes: "#8a5a2b" },
  qursanB: { turn: true, gown: 50, outfit: "qursan", top: "#6a2f7a", backDraw: true, hat: "pirate", hair: "#1c181d", goatee: "#1c181d", moustache: "#1c181d", mst: "handlebar", earrings: true, shoes: "#1c181d" },
  qursan1: { turn: true, outfit: "qursan", coat: false, stripe: "#b8352e", backDraw: true, hat: "bandana", hatCol: "#3a2a55", hatPat: "#8f78c0", eyepatch: true, shoes: "#2b2024" },
  qursan2: { turn: true, outfit: "qursan", top: "#3f6a4a", shirt: "#e9d7a8", backDraw: true, hairStyle: "bald", hair: "#b5532a", moustache: "#b5532a", mst: "walrus", browCol: "#8a3f22", earrings: true, shoes: "#2b2024" },

  // street cast (burger)
  thief:  { kid: true, outfit: "stripe", hat: "cap", hatCol: "#2f7fe0", backpack: "#24a08c" },
  chef:   { outfit: "apron", top: "#3d8f5a", pants: "#3b3f52", hat: "chef", moustache: "#2b1f1c" },
  haji:   { outfit: "suit", top: "#6a5a8c", tie: "#e0a530", hat: "sidara", moustache: "#cfc8bd" },
  lady:   { outfit: "dress", top: "#e0457b", hairStyle: "long", hair: "#5a2f22" },
  builder: { outfit: "vest", top: "#ff8a1f", hat: "hardhat", hatCol: "#f5c02e", moustache: "#3a2a22" },
  teen:   { outfit: "hoodie", top: "#2aa7b8", hairStyle: "curly", hair: "#1e1714" },
  amer:   { outfit: "tailored", top: "#1f2c4d", shirt: "#f6f3ee", tie: "#9b2335", hair: "#b9b6b0", hairStyle: "parted", browCol: "#4a4440", shoes: "#16130f", pin: true, pro: true },
  amer0:  { outfit: "suit", top: "#1f2c4d", shirt: "#f6f3ee", tie: "#9b2335", hair: "#b9b6b0", shoes: "#16130f", pin: true },   // the design before the pro pass, kept for comparison
  pm:     { outfit: "suit", top: "#3a3d45", shirt: "#eef2f6", tie: "#2f6fb0", hair: "#2a2320", moustache: "#2a2320", shoes: "#16130f" },
  aide1:  { outfit: "suit", top: "#5a4a3a", shirt: "#f6f3ee", tie: "#d08a2a", hair: "#3a2a22", glasses: "round" },
  aide2:  { outfit: "suit", top: "#2f5a4a", shirt: "#f6f3ee", tie: "#e0c14e", hairStyle: "bald", moustache: "#5a4a40" },
  iq1:    { outfit: "suit", top: "#6b3a4a", shirt: "#f6f3ee", tie: "#e0c14e", hair: "#1e1714", glasses: "round" },
  iq2:    { outfit: "suit", top: "#2e6a78", shirt: "#f6f3ee", tie: "#b8332b", hair: "#5a4636", moustache: "#5a4636" },
  kw1:    { outfit: "thobe", hat: "ghutra", hairStyle: "ghutraBack", moustache: "#2a2320", goatee: "#2a2320" },
  kw2:    { outfit: "thobe", top: "#efe9dc", hat: "ghutra", hairStyle: "ghutraBack", hatCol: "#f7efe0", glasses: "round" },
  kw3:    { outfit: "thobe", hat: "ghutra", hairStyle: "ghutraBack", hatCol: "#ffffff", moustache: "#6a5a50" },
  judge1: { outfit: "robe", hair: "#d8d4cc", glasses: "round", moustache: "#d8d4cc" },
  judge2: { outfit: "robe", trim: "#2f6f4a", hairStyle: "bald", beard: "#cfcac0" },
  judge3: { outfit: "robe", trim: "#2f4f8a", hair: "#3a2a22", moustache: "#3a2a22" },
  clerk:  { outfit: "suit", top: "#7a6a52", shirt: "#f6f3ee", tie: "#3f8f6f", hair: "#5a3b2a" },
  fisher: { outfit: "sailor", hat: "straw", moustache: "#3a2a22" },
  worker: { outfit: "vest", hat: "hardhat", hatCol: "#f2c230" },
  cit1:   { outfit: "tee", top: "#d9703a", pants: "#3b4a6a", hair: "#1e1714" },
  cit2:   { outfit: "hoodie", top: "#7a5aa8", hair: "#3a2a22", moustache: "#3a2a22" },
  cit3:   { outfit: "tee", top: "#3f9a8a", pants: "#4a3a32", hat: "flatcap" },
  ng:     { outfit: "suit", top: "#c9a227", shirt: "#f6f3ee", tie: "#d9409a", hair: "#1e1714", hairStyle: "spiky" },
  ir1:    { outfit: "suit", top: "#2b2f3d", shirt: "#f6f3ee", beard: "#2a2320", hair: "#2a2320" },
  ir2:    { outfit: "suit", top: "#4a3f36", shirt: "#f6f3ee", beard: "#9a958c", hairStyle: "bald", glasses: "round" },
  ir3:    { outfit: "suit", top: "#34495e", shirt: "#f6f3ee", hair: "#3a2a22", moustache: "#3a2a22", goatee: "#3a2a22" },
  captain:{ outfit: "uniform", hat: "pilot", moustache: "#d8d4cc" },
  eng:    { outfit: "vest", top: "#3f6fb0", hat: "hardhat", hatCol: "#f7f4ee", glasses: "round" },
  doctor: { outfit: "lab", hair: "#3a2a22", glasses: "round" },
  prof:   { outfit: "suit", top: "#7a5a3a", shirt: "#f6f3ee", tie: "#2f6f5a", hairStyle: "bald", beard: "#d8d4cc", glasses: "round" },
  oilman: { outfit: "overalls", top: "#e8a23a", hat: "hardhat", hatCol: "#d9343a", moustache: "#2a2320" },
  boss:   { outfit: "suit", top: "#1c1c22", shirt: "#f6f3ee", tie: "#a8323a", hair: "#16130f", glasses: "aviator", moustache: "#16130f" },
  boss2:  { outfit: "suit", top: "#3a2a3a", shirt: "#f6f3ee", tie: "#c9a227", hairStyle: "bald", glasses: "aviator", goatee: "#2a2320", moustache: "#2a2320" },
  boss3:  { outfit: "suit", top: "#2a3a2f", shirt: "#f6f3ee", tie: "#7a2a2a", hair: "#5a4a40", beard: "#5a4a40" },
  surveyor:{ outfit: "vest", top: "#6a7a4a", hat: "hardhat", hatCol: "#f5c02e", moustache: "#3a2a22" },
  cn1:    { outfit: "suit", top: "#2f3a5a", shirt: "#f6f3ee", tie: "#c8323a", hat: "hardhat", hatCol: "#f7f4ee" },
  cn2:    { outfit: "suit", top: "#3a3d45", shirt: "#f6f3ee", tie: "#c8323a", hair: "#16130f", glasses: "round" },
  press1: { outfit: "hoodie", top: "#3f6fb0", hair: "#3a2a22", hat: "cap" },
  press2: { outfit: "tee", top: "#b8332b", pants: "#2f3a4a", hair: "#1e1714", hairStyle: "long" },
  press3: { outfit: "trench", hair: "#5a3b2a", glasses: "round" },
  gov1:   { outfit: "suit", top: "#4a4f5a", shirt: "#f6f3ee", tie: "#3f6fb0", hair: "#3a2a22", glasses: "round" },
  gov2:   { outfit: "suit", top: "#5a4636", shirt: "#f6f3ee", tie: "#7a2a2a", hairStyle: "bald", moustache: "#5a4a40" },
  // قصة «سكّة الوادي» v3 — طاقم مرتب: شركة سيف كحلي وأبيض، شركة غني عنابي وفحمي، والركاب ألوان هادية
  saif:    { outfit: "overalls", top: "#2d4b73", pants: "#2d4b73", hat: "hardhat", hatCol: "#e8b84a", hair: "#1e1714", shoes: "#2a2320", pro: true },
  abujasim:{ outfit: "suit", top: "#3b4250", shirt: "#f6f3ee", tie: "#2d4b73", hair: "#8a8478", hairStyle: "parted", moustache: "#5a5650", browCol: "#4a4440", shoes: "#16130f", pro: true },
  ghani:   { outfit: "suit", top: "#5a2a33", shirt: "#f6f3ee", tie: "#c9a23a", hair: "#d8d4cc", hairStyle: "parted", moustache: "#d8d4cc", browCol: "#6a6460", shoes: "#16130f", pro: true },
  nazim:   { outfit: "overalls", top: "#6e2f3a", pants: "#6e2f3a", hat: "hardhat", hatCol: "#3a3a40", glasses: "round", moustache: "#2a2320", shoes: "#2a2320", pro: true },
  usta:    { outfit: "overalls", top: "#2d4b73", pants: "#2d4b73", hat: "hardhat", hatCol: "#f4f1ea", moustache: "#cfc8bd", browCol: "#8a8478", shoes: "#2a2320", pro: true },
  hammal:  { outfit: "overalls", top: "#2d4b73", pants: "#2d4b73", hat: "hardhat", hatCol: "#f4f1ea", beard: "#3a2a22", shoes: "#2a2320", pro: true },
  crew3:   { outfit: "overalls", top: "#2d4b73", pants: "#2d4b73", hat: "hardhat", hatCol: "#f4f1ea", hair: "#1e1714", shoes: "#2a2320", pro: true },
  rcrew1:  { outfit: "overalls", top: "#6e2f3a", pants: "#6e2f3a", hat: "hardhat", hatCol: "#3a3a40", moustache: "#2a2320", shoes: "#2a2320", pro: true },
  rcrew2:  { outfit: "overalls", top: "#6e2f3a", pants: "#6e2f3a", hat: "hardhat", hatCol: "#3a3a40", hair: "#1e1714", shoes: "#2a2320", pro: true },
  jaridi:  { kid: true, outfit: "tee", top: "#d9a441", pants: "#3b4250", hat: "cap", hatCol: "#2d4b73" },
  wazir:   { outfit: "suit", top: "#1f2c4d", shirt: "#f6f3ee", tie: "#9b2335", hairStyle: "bald", glasses: "round", moustache: "#8a8478", shoes: "#16130f", pro: true },
  rakba:   { outfit: "dress", top: "#5f8a8b", hairStyle: "long", hair: "#2a1a14" },
  pass1:   { outfit: "suit", top: "#8a7a62", shirt: "#f6f3ee", tie: "#5f8a8b", hat: "sidara", moustache: "#cfc8bd", pro: true },
  pass2:   { outfit: "dress", top: "#9a6a6a", hairStyle: "bun", hair: "#3a2a22" },
  pass3:   { outfit: "hoodie", top: "#6f7f6a", hair: "#1e1714" },
  pass4:   { outfit: "tee", top: "#c9a46a", pants: "#3b4250", hair: "#3a2a22", moustache: "#3a2a22" },
  pass5:   { outfit: "trench", top: "#7a6a5a", hair: "#5a3b2a", glasses: "round" },
  // ---------- المليون خطوة ----------
  sinan:   { turn: true, kid: true, outfit: "hoodie", top: "#f5b81f", pants: "#2d4b73", backDraw: true, hairStyle: "curly", hair: "#2a1a14", shoes: "#c9543c" },
  umsinan: { turn: true, gown: 150, outfit: "abaya", backDraw: true, hat: "veil", hatCol: "#3f6b82", chinWrap: "#3f6b82", hairStyle: "ghutraBack", dress: "#c9704a", shoes: "#2a2320" },
  jiddo:   { turn: true, gown: 140, outfit: "dish", top: "#cfd8c8", backDraw: true, hat: "kufi", hairStyle: "bald", beard: "#f1eee6", moustache: "#f1eee6", glasses: "round", browCol: "#c9c4ba", shoes: "#5a3b2a" },
  // ---------- folk tales: السعلوة (all new; turn: true = always drawn by the turning rig, where their cloth hats and scarves live; gown = a long garment: longer body, less leg) ----------
  ali:      { turn: true, kid: true, gown: 84, outfit: "dish", top: "#d3e6f3", stripe: "#8fb6d9", backDraw: true, hair: "#1e1714", cowlick: "#1e1714", shoes: "#8a5a2b" },
  zainab:   { turn: true, kid: true, gown: 34, outfit: "frock", top: "#f2c94c", print: "#e2453c", backDraw: true, hairStyle: "pigtails", hair: "#3a2418", shoes: "#b8332b" },
  hammoudi: { turn: true, kid: true, outfit: "tee", top: "#3fae6a", pants: "#c9772e", hat: "kufi", hair: "#2a2320", shoes: "#8a5a2b" },
  bibi:     { turn: true, gown: 156, outfit: "abaya", backDraw: true, hat: "veil", hatCol: "#1f1d26", under: "#fbfaf6", chinWrap: "#1f1d26", hairStyle: "ghutraBack", glasses: "round", dress: "#7a3f6e", shoes: "#1f1d26" },
  abuali:   { turn: true, gown: 150, outfit: "dish", top: "#b9bdc6", backDraw: true, hat: "shmagh", hatPat: "#c8323a", hairStyle: "ghutraBack", moustache: "#2a2320", shoes: "#5a3b2a" },
  bahitha:  { turn: true, gown: 120, outfit: "coat", top: "#d8a339", hat: "veil", hatCol: "#2a9d8f", chinWrap: "#2a9d8f", hairStyle: "ghutraBack", glasses: "round", shoes: "#3b4a6a" },
  // creatures have bodies of their own (characters/beasts.js). size = scale inside the 600 x 1000 design box; the scene's `s` makes them tower over people
  saaluwa:  { rig: "beast", quad: true, size: 0.86, fur: "#7a5638", pied: "#dccaa2", skin: "#eef1e0", hair: "#1f1a1c", halfHair: true, strays: "#1f1a1c", ears: "#8f6844", horns: "#a8743f", hornK: 1.35, twig: true, legL: "hoof", legR: "claw", browCol: "#1f1a1c",
              anklet: "#c9a23a", necklace: "#3d9c98", chinTuft: "#1f1a1c", warts: true, weeds: "#5f8a45", mon: { eyes: ["#e0382d", "#f2c230"], eyeR: [1.2, 0.84], pupil: "bar", tusks: true, nose: "#e0382d", teeth: 5 } },
  saalu:    { rig: "beast", quad: true, size: 0.74, fur: "#8a857a", pied: "#d9d4c6", skin: "#efeee6", strays: "#a9a398", ears: "#958f83", horns: "#8a6a48", hornK: 0.7, legL: "hoof", legR: "hoof", beard: "#e6e2d8", browCol: "#8f8a80", mon: { eyes: ["#f2c230", "#f2c230"], pupil: "bar", nose: "#c9654a", teeth: 1, eyeK: 0.92 } },
  maaza:    { rig: "beast", quad: true, size: 0.86, fur: "#cfc6b4", pied: "#6b5a4a", skin: "#e2dac8", ears: "#b8a98f", horns: "#7a6a58", hornK: 0.55, legL: "hoof", legR: "hoof", chinTuft: "#8a7a66", browCol: "#6b5a4a", mon: { eyes: ["#d9a436", "#d9a436"], pupil: "bar", eyeK: 0.8, nose: "#4a3a34", noseR: 14, teeth: 1 } },
  zafaf:    { turn: true, gown: 165, outfit: "wardi", backDraw: true, top: "#f7f2ea", hat: "veil", hatCol: "#fbf8f2", under: "#ffffff", chinWrap: "#fbf8f2", hairStyle: "ghutraBack", shoes: "#d9c7a0" },
  salfooti: { rig: "bird", size: 0.68, fur: "#5d5661", breast: "#e4dccb", disc: "#f3ecdb", wings: "#403a47", feet: "#d9a436", talons: "#1d1a20", tufts: "#2a262e", tuftK: 1.45, speck: "#efe8d6", bars: "#7b7285", shawl: true, patches: ["#3a2f3d", "#5a4636", "#4a3c44", "#6a5440", "#33303a"], browCol: "#1d1a20", mon: { eyes: ["#f59a23", "#f59a23"], eyeK: 1.22, ring: "#2a262e", nose: "#b9564a", teeth: 4, tusks: true, tuskX: 40 } },
  // السوگ البغدادي القديم
  razzouqi: { turn: true, outfit: "saati", backDraw: true, hairStyle: "bald", hair: "#e4e0d6", moustache: "#eeeae0", mst: "walrus", browCol: "#b9b3a6", loupe: true, shoes: "#4a3226" },
  mukhtar:  { turn: true, gown: 150, outfit: "mukhtar", backDraw: true, hat: "faisaliya", hair: "#1c181d", moustache: "#1c181d", mst: "handlebar", shoes: "#2b2024" },
  mukhtarZ: { turn: true, gown: 150, outfit: "mukhtar", backDraw: true, stain: true, hat: "faisaliya", hair: "#1c181d", moustache: "#1c181d", mst: "handlebar", shoes: "#2b2024" },   // same man, clock oil on his dishdasha
  salman:   { turn: true, outfit: "bijama", backDraw: true, hairStyle: "bald", hair: "#2b2320", moustache: "#2b2320", mst: "walrus", shoes: "#5f8f9a" },
  umnajm:   { turn: true, gown: 160, outfit: "wardi", backDraw: true, hat: "veil", hatCol: "#a65e64", under: "#fbf3e6", chinWrap: "#a65e64", hairStyle: "ghutraBack", shoes: "#5a3b46" },
  gahwachi: { turn: true, outfit: "yelek", backDraw: true, hat: "jarrawiya", hair: "#2b2320", moustache: "#2b2320", shoes: "#5a3b2a" },
  sayegh:   { turn: true, outfit: "sayegh", backDraw: true, hairStyle: "parted", hair: "#7a7470", glasses: "round", goatee: "#7a7470", shoes: "#2b2024" },
  // المدينة الثلجية القديمة
  henry:   { turn: true, outfit: "dafina", backDraw: true, hairStyle: "parted", hair: "#4a3226", moustache: "#4a3226", mst: "handlebar", goatee: "#4a3226", monocle: true, shoes: "#1f1c22" },
  martha:  { turn: true, gown: 165, outfit: "widow", backDraw: true, hat: "mourning", hair: "#c49a5a", braid: "#c49a5a", lashes: true, earrings: true, shoes: "#1b2529" },
  marthaS: { turn: true, gown: 40, outfit: "widow", backDraw: true, hat: "mourning", hair: "#c49a5a", braid: "#c49a5a", lashes: true, earrings: true, shoes: "#1b2529" }, // the same Martha for sitting (short skirt under a lap blanket)
  otto:    { turn: true, gown: 120, outfit: "nightshirt", backDraw: true, hairStyle: "bald", hair: "#b5673a", moustache: "#b5673a", mst: "walrus", browCol: "#8a4a28", sleepmask: true, shoes: "#8a6a52" },
  edmund:  { turn: true, gown: 110, outfit: "robdesham", backDraw: true, hat: "bowler", hatCol: "#3a3440", hair: "#3a2f33", moustache: "#3a2f33", shoes: "#5a3a34" },
  greta:   { turn: true, gown: 150, outfit: "shawl", backDraw: true, hat: "mobcap", hair: "#cfcac0", glasses: "round", browCol: "#8a8478", shoes: "#8a6a52" },
  hakim:   { turn: true, gown: 60, outfit: "hakim", backDraw: true, hat: "tophat", hair: "#d8d4cc", moustache: "#d8d4cc", mst: "walrus", goatee: "#d8d4cc", browCol: "#a39d92", shoes: "#2b2f40" },
  town1:   { turn: true, gown: 110, outfit: "robdesham", backDraw: true, top: "#5f7f8c", trim: "#33424f", hat: "flatcap", hatCol: "#4a5a6a", hair: "#8a5a34", moustache: "#8a5a34", mst: "walrus", shoes: "#3a3440" },
  town2:   { turn: true, gown: 150, outfit: "shawl", backDraw: true, top: "#d9c2d8", shawl: "#8a5a86", hat: "mobcap", ribbon: "#6f7fb5", hair: "#8a4a34", lashes: true, shoes: "#5a3a34" },
  town3:   { turn: true, gown: 60, outfit: "hakim", backDraw: true, top: "#5a4636", hat: "bowler", hatCol: "#6a4a34", hair: "#c9a24a", moustache: "#c9a24a", mst: "handlebar", shoes: "#3a2a22" },
  town4:   { turn: true, gown: 150, outfit: "shawl", backDraw: true, top: "#cfd9c6", shawl: "#c2694a", hairStyle: "bun", hair: "#4a3a44", glasses: "round", shoes: "#4a3a34" },
  town5:   { turn: true, gown: 120, outfit: "nightshirt", backDraw: true, top: "#e6cdb4", print: "#b5735a", hat: "straw", hair: "#a8623a", goatee: "#a8623a", shoes: "#6a4a32" },
  // شارع الشجرة
  krane:   { turn: true, outfit: "overalls", top: "#c94f3a", pants: "#4f7fb0", hat: "cap", hatCol: "#e8b23a", hair: "#7a4a2a", moustache: "#7a4a2a", mst: "handlebar", shoes: "#5a3a2a" },
  mudir:   { turn: true, outfit: "murur", backDraw: true, hat: "pilot", hatCol: "#f8f7f0", hair: "#2a2320", moustache: "#2a2320", mst: "walrus", glasses: "round", shoes: "#1a1c28" },
  amil1:   { turn: true, outfit: "hivis", backDraw: true, hat: "hardhat", hatCol: "#f5c02e", hair: "#3a2a22", beard: "#3a2a22", shoes: "#4a3428" },
  amil2:   { turn: true, outfit: "hivis", backDraw: true, top: "#8a5a86", vest: "#b8d838", hat: "hardhat", hatCol: "#4f9ad0", hair: "#8a4a2a", lashes: true, shoes: "#4a3428" },
  saiq1:   { turn: true, outfit: "hoodie", top: "#5aa88a", hairStyle: "curly", hair: "#4a2f22" },
  saiq2:   { turn: true, outfit: "hoodie", top: "#d86a8a", hairStyle: "bun", hair: "#c9a24a", lashes: true },
  saiq3:   { turn: true, outfit: "hoodie", top: "#6f78c0", hairStyle: "bald", goatee: "#a8623a", browCol: "#a8623a" },
};
const K_CH = 1.1;
export const drawChar = (g, who, o = {}) => { const c = CASTX[who] || CASTX.cit1; if (c.rig) { g.save(); g.translate(300, 975); RIGS[c.rig](g, c, o); g.restore(); return; }   // creatures: their own rig
  g.save(); g.translate(300, o.pose === "sit" ? 790 : 975); g.scale(K_CH, K_CH);
  if (NEEDS_TURN(o) || c.pro || c.turn || ["veil", "shmagh", "ghutra"].includes(c.hat)) { rickTurn(g, c, o); g.restore(); return; }   // pro details only exist in the turning rig
  rick(g, c, o);
  if (c.pin) { const by = (o.pose === "sit" ? -225 : -480) + 74; ell(g, 40, by, 10, 10, "#f0c040", 3); ell(g, 40, by, 4.5, 4.5, "#e0641a", 0); }
  g.restore(); };

// ---------- الجرة القديمة (Zhang Heng) ----------
HATS.guan = (g, cx, cy, o) => { const c = o.hatCol ?? "#1d2233"; const cap = [[cx - 96, cy - 50], ...qc([cx - 96, cy - 50], [cx - 90, cy - 128], [cx, cy - 126]), ...qc([cx, cy - 126], [cx + 90, cy - 128], [cx + 96, cy - 50]), ...qc([cx + 96, cy - 50], [cx, cy - 76], [cx - 96, cy - 50])];
  P(g, sup(cx, cy - 138, 36, 30, 3, 3)); fillLine(g, c, 7, FC); softShade(g, cap, cx, cy - 88, 100, c, mulc(c, 0.7)); inkRing(g, cap, 9, 0.3, Math.PI * 0.5, FC); line(g, [[cx - 62, cy - 134], [cx + 62, cy - 140]], 8, "#d9a93a"); };
HATS.mian = (g, cx, cy) => { const band = [[cx - 90, cy - 62], [cx - 82, cy - 122], [cx + 82, cy - 122], [cx + 90, cy - 62], ...qc([cx + 90, cy - 62], [cx, cy - 82], [cx - 90, cy - 62])]; softShade(g, band, cx, cy - 90, 90, "#c8402f", "#8e2620"); inkRing(g, band, 8, 0.3, Math.PI * 0.5, FC);
  P(g, [[cx - 128, cy - 148], [cx + 128, cy - 148], [cx + 128, cy - 118], [cx - 128, cy - 118]]); fillLine(g, "#241c22", 7, FC); line(g, [[cx - 124, cy - 133], [cx + 124, cy - 133]], 5, "#e6b73e");
  for (const s of [-1, 1]) for (const dx of [70, 92, 114]) { const x = cx + s * dx; line(g, [[x, cy - 118], [x, cy - 56]], 2.5, "#7a5a20"); for (let k = 0; k < 4; k++) ell(g, x, cy - 106 + k * 16, 6, 6, k % 2 ? "#e6b73e" : "#f4efe4", 2); } };
Object.assign(CASTX, {
  zhang:   { outfit: "robe", top: "#2f5f9a", trim: "#d9a93a", hat: "guan", moustache: "#1e1714", goatee: "#1e1714", turn: true },
  emperor: { outfit: "robe", top: "#d79a1f", trim: "#a12a34", hat: "mian", moustache: "#241a14", beard: "#241a14", turn: true },
  court1:  { outfit: "robe", top: "#7a2f3a", trim: "#d9a93a", hat: "guan", moustache: "#3a2a22" },
  court2:  { outfit: "robe", top: "#3f6b52", trim: "#d9a93a", hat: "guan", goatee: "#8a8478", moustache: "#8a8478" },
  rider:   { outfit: "robe", top: "#6a4a32", trim: "#a12a34", hat: "guan", hatCol: "#4a2a1a" },
});

// ---------- زورو: البطل الثابت لسلسلة «بهالمدينة» (لا يتغيّر شكله بين الفيديوهات) ----------
const zeroCloth = (g, b, o, back) => { const c = o.top ?? "#17171d", lt = "#3a3a46"; g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); g.fillStyle = o.pants ?? "#4679b8"; g.fillRect(b.x0 - 20, b.y1 - 40, b.w + 40, 80); line(g, [[b.x0 - 20, b.y1 - 40], [b.x1 + 20, b.y1 - 40]], 5, FC); if (!back) line(g, [[b.cx, b.y1 - 36], [b.cx, b.y1 + 8]], 4, FC);
  line(g, qc([b.cx - 34, b.y0 - 4], [b.cx, b.y0 + (back ? 10 : 24)], [b.cx + 34, b.y0 - 4]), 9, lt); for (const s of [-1, 1]) line(g, qc([b.cx + s * 50, b.y0 + 104], [b.cx + s * 44, b.y0 + 116], [b.cx + s * 34, b.y0 + 122]), 3.5, lt);
  g.save(); g.direction = "rtl"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#ffffff"; g.font = '800 46px C8, Cairo, "Cairo8", sans-serif'; g.fillText("زورو", b.cx, b.y0 + 72); g.restore(); };
OUTFIT.zero = (g, b, o) => zeroCloth(g, b, o, false); OUTFIT_BACK.zero = (g, b, o) => zeroCloth(g, b, o, true);
Object.assign(CASTX, {
  // ---------- الشهادة وحجم البيت ----------
  abuzero:  { turn: true, gown: 150, outfit: "dish", top: "#d8c7a4", backDraw: true, hairStyle: "parted", hair: "#2a2320", moustache: "#2a2320", shoes: "#5a3b2a" },
  umzero:   { turn: true, gown: 150, outfit: "abaya", backDraw: true, hat: "veil", hatCol: "#4f8f6a", hairStyle: "ghutraBack", dress: "#e08a4a", shoes: "#2a2320" },
  mayyar:   { turn: true, kid: true, gown: 34, outfit: "frock", top: "#3f6fd0", print: "#fbfaf6", backDraw: true, hairStyle: "pigtails", hair: "#1c1412", shoes: "#1d1a1c" },
  zero:     { turn: true, kid: true, outfit: "zero", top: "#17171d", pants: "#4679b8", backDraw: true, hair: "#24222c", spikes: true, shoes: "#f4f1ea" },
});

// ---------- الوظيفة اليابانية ----------
Object.assign(CASTX, {
  muwadhaf: { turn: true, outfit: "suit", top: "#2c4a86", shirt: "#f8f5ee", tie: "#e0a92e", hair: "#17131a", hairStyle: "parted", shoes: "#2a1c18" },
  raahi:    { turn: true, outfit: "suit", top: "#6f7a4a", shirt: "#f3ead6", tie: "#b8482e", hair: "#8d8a88", glasses: "round", shoes: "#4a2c1c" },
  modeer:   { turn: true, outfit: "suit", top: "#23232b", shirt: "#f8f5ee", tie: "#b3262e", hairStyle: "bald", hair: "#3a3236", moustache: "#1d181c", mst: "walrus", shoes: "#17131a" },
  zamil1:   { turn: true, outfit: "suit", top: "#8a5a6a", shirt: "#f8f5ee", tie: "#3f6f8f", hairStyle: "bun", hair: "#2a1c1a", shoes: "#2a1c18" },
  zamil2:   { turn: true, outfit: "suit", top: "#5a7f86", shirt: "#f8f5ee", tie: "#8a3a3a", hair: "#3a2a22", glasses: "round", shoes: "#2a1c18" },
  zamil3:   { turn: true, outfit: "suit", top: "#9a8258", shirt: "#f8f5ee", tie: "#3f8f6f", hairStyle: "spiky", hair: "#1e1714", shoes: "#2a1c18" },
});

// ---------- أبو المحل والمليون ----------
OUTFIT.shurta = (g, b, o) => { OUTFIT.suit(g, b, { ...o, top: "#26406e", shirt: "#8fb0de", tie: "#15203a" }); g.fillStyle = "#15203a"; g.fillRect(b.x0 - 20, b.y1 - 78, b.w + 40, 20); g.fillStyle = "#f0c44c"; g.fillRect(b.cx - 15, b.y1 - 80, 30, 24); g.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, r = i % 2 ? 8 : 18; g.lineTo(b.cx + 46 + Math.cos(a) * r, b.y0 + 92 + Math.sin(a) * r); } g.fill(); };
OUTFIT.muhaqqiq = (g, b, o) => { OUTFIT.suit(g, b, o); g.fillStyle = "#17131a"; g.fillRect(b.x0 - 20, b.y1 - 74, b.w + 40, 17); g.fillStyle = "#f0c44c"; g.strokeStyle = "#17131a"; g.lineWidth = 5; g.beginPath(); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6 - Math.PI / 2, r = i % 2 ? 17 : 27; g.lineTo(b.cx + 40 + Math.cos(a) * r, b.y1 - 62 + Math.sin(a) * r); } g.closePath(); g.fill(); g.stroke(); };
Object.assign(CASTX, {
  abumahal: { turn: true, outfit: "apron", top: "#3f8a5e", pants: "#3b3f52", hairStyle: "parted", hair: "#2a1c18", moustache: "#2a1c18", mst: "walrus", shoes: "#2a1c18" },
  zaboon:   { turn: true, outfit: "tee", top: "#e07a34", pants: "#3f5f8f", hairStyle: "curly", hair: "#8a3f1e", shoes: "#f4f1ea" },
  muhaqqiq: { turn: true, outfit: "muhaqqiq", top: "#23252f", shirt: "#f8f5ee", tie: "#b3262e", hairStyle: "curly", hair: "#8a3f1e", shoes: "#17131a" },
  shurti1:  { turn: true, outfit: "shurta", hat: "pilot", hatCol: "#26406e", hair: "#1e1714", shoes: "#17131a" },
  shurti2:  { turn: true, outfit: "shurta", hat: "pilot", hatCol: "#26406e", hair: "#3a2a22", moustache: "#3a2a22", shoes: "#17131a" },
  muwadhafa:{ turn: true, outfit: "suit", top: "#2f7f7a", shirt: "#f8f5ee", tie: "#e0a92e", hairStyle: "bun", hair: "#3a2018", shoes: "#2a1c18" },
  sadiq1:   { turn: true, outfit: "suit", top: "#c9a24a", shirt: "#f8f5ee", tie: "#17131a", hairStyle: "spiky", hair: "#1e1714", glasses: "round", shoes: "#17131a" },
  sadiq2:   { turn: true, outfit: "suit", top: "#7a3fa0", shirt: "#f8f5ee", tie: "#e0a92e", hair: "#2a1c18", shoes: "#17131a" },
});

// ---------- شلون توزن فيل؟ ----------
HATS.taj = (g, cx, cy, o) => { const c = o.hatCol ?? "#f2b632", pt = [[cx - 88, cy - 62], [cx - 98, cy - 150], [cx - 50, cy - 108], [cx, cy - 176], [cx + 50, cy - 108], [cx + 98, cy - 150], [cx + 88, cy - 62], ...qc([cx + 88, cy - 62], [cx, cy - 84], [cx - 88, cy - 62])]; softShade(g, pt, cx, cy - 110, 110, c, mulc(c, 0.66)); inkRing(g, pt, 9, 0.3, Math.PI * 0.5, FC); for (const [x, y, k] of [[cx - 98, cy - 152, "#e2333c"], [cx, cy - 180, "#3fb6e8"], [cx + 98, cy - 152, "#e2333c"]]) ell(g, x, y, 11, 11, k, 5); for (const d of [-46, 0, 46]) ell(g, cx + d, cy - 92 + Math.abs(d) * 0.06, 8, 10, d ? "#3fb6e8" : "#e2333c", 4); };
Object.assign(CASTX, {
  malik1:  { turn: true, outfit: "robe", top: "#2f6fc0", trim: "#f2c84a", hat: "taj", hair: "#6a3a1e", beard: "#6a3a1e", moustache: "#6a3a1e", shoes: "#2a1c18" },
  malik2:  { turn: true, outfit: "robe", top: "#7a2f8a", trim: "#f2c84a", hat: "taj", hatCol: "#f6c944", hair: "#1c1618", moustache: "#1c1618", mst: "handlebar", goatee: "#1c1618", shoes: "#2a1c18" },
  hashiya1:{ turn: true, outfit: "robe", top: "#2f7f6a", trim: "#e8d090", hat: "kufi", hair: "#2a2320", beard: "#2a2320", shoes: "#2a1c18" },
  hashiya2:{ turn: true, outfit: "robe", top: "#b0522a", trim: "#e8d090", hat: "kufi", hair: "#8a8478", beard: "#c8c2b6", shoes: "#2a1c18" },
  alim1:   { turn: true, outfit: "robe", top: "#3a4a7a", trim: "#cfd6e8", hairStyle: "bald", beard: "#e2ded4", glasses: "round", shoes: "#2a1c18" },
  alim2:   { turn: true, outfit: "robe", top: "#6a5a3a", trim: "#e8d090", hairStyle: "bun", hair: "#d8d4cc", moustache: "#d8d4cc", goatee: "#d8d4cc", shoes: "#2a1c18" },
  munadi:  { turn: true, outfit: "robe", top: "#c23a3a", trim: "#f2c84a", hat: "flatcap", hatCol: "#c23a3a", hair: "#2a2320", moustache: "#2a2320", mst: "walrus", shoes: "#2a1c18" },
  waladz:  { turn: true, kid: true, outfit: "tee", top: "#f2a531", pants: "#3f6a5a", hairStyle: "curly", hair: "#2a1a16", shoes: "#8a5a2b" },
});

// ---------- قطار الملاهي ----------
Object.assign(CASTX, {
  sahib:   { turn: true, outfit: "stripe", stripe: "#d8343a", pants: "#3a3f58", hat: "straw", hair: "#7a4424", shoes: "#3a2418" },
  munafis: { turn: true, outfit: "suit", top: "#3a2a6a", shirt: "#f8f5ee", tie: "#f0b62e", hat: "tophat", hatCol: "#2a1f4a", hair: "#17131a", moustache: "#17131a", mst: "handlebar", goatee: "#17131a", shoes: "#17131a" },
});

// ---------- الزنزانة الوردية ----------
Object.assign(CASTX, {
  sijeen:  { turn: true, outfit: "tee", top: "#f07a1e", pants: "#f07a1e", hairStyle: "bald", beard: "#2a1c1a", moustache: "#2a1c1a", browCol: "#2a1c1a", shoes: "#2a2a30" },
  baheth:  { turn: true, outfit: "suit", top: "#f4f6fa", shirt: "#bfe0ef", tie: "#e85a96", hairStyle: "bald", hair: "#8a8f98", glasses: "round", goatee: "#8a8f98", pants: "#4a5a78", shoes: "#2a1c18" },
  haris1:  { turn: true, outfit: "shurta", hat: "pilot", hatCol: "#2f4a6a", hair: "#3a2218", moustache: "#3a2218", mst: "walrus", shoes: "#17131a" },
  haris2:  { turn: true, outfit: "shurta", hat: "pilot", hatCol: "#2f4a6a", hair: "#c07a30", glasses: "round", shoes: "#17131a" },
});

// ---------- روبوت الشطرنج ----------
HATS.bicorne = (g, cx, cy, o) => { const c = o.hatCol ?? "#1c1a26", pt = [[cx - 150, cy - 62], ...qc([cx - 150, cy - 62], [cx - 120, cy - 128], [cx - 60, cy - 150]), ...qc([cx - 60, cy - 150], [cx, cy - 186], [cx + 60, cy - 150]), ...qc([cx + 60, cy - 150], [cx + 120, cy - 128], [cx + 150, cy - 62]), ...qc([cx + 150, cy - 62], [cx, cy - 92], [cx - 150, cy - 62])]; softShade(g, pt, cx, cy - 116, 140, c, mulc(c, 0.6)); inkRing(g, pt, 9, 0.3, Math.PI * 0.5, FC); g.strokeStyle = "#f0c44c"; g.lineWidth = 7; g.beginPath(); g.moveTo(cx - 134, cy - 74); g.quadraticCurveTo(cx, cy - 104, cx + 134, cy - 74); g.stroke(); ell(g, cx + 44, cy - 122, 20, 20, "#2f5fc0", 4); ell(g, cx + 44, cy - 122, 12, 12, "#f8f5ee", 3); ell(g, cx + 44, cy - 122, 6, 6, "#d8343a", 2); };
OUTFIT.imbra = (g, b, o) => { OUTFIT.suit(g, b, { ...o, top: "#24407e", shirt: "#f8f5ee", tie: "#f8f5ee" }); g.fillStyle = "#c8323a"; g.save(); g.translate(b.cx, b.y0 + b.h / 2); g.rotate(-0.55); g.fillRect(-13, -b.h, 26, b.h * 2); g.restore(); for (const s of [-1, 1]) { g.fillStyle = "#f0c44c"; g.strokeStyle = "#17131a"; g.lineWidth = 4; g.beginPath(); g.ellipse(b.cx + s * (b.w / 2 - 8), b.y0 + 26, 26, 13, s * 0.3, 0, 7); g.fill(); g.stroke(); } ell(g, b.cx + 34, b.y0 + 104, 13, 13, "#f0c44c", 4); };
Object.assign(CASTX, {
  nabulyun: { turn: true, outfit: "imbra", hat: "bicorne", hair: "#3a2418", pants: "#f1ece0", shoes: "#17131a" },
  sahibr:   { turn: true, outfit: "suit", top: "#7a2430", shirt: "#f8f5ee", tie: "#e8c25a", hair: "#c9c2b4", hairStyle: "parted", moustache: "#c9c2b4", mst: "handlebar", shoes: "#17131a" },
  laeib:    { turn: true, outfit: "tee", top: "#4f7a5a", pants: "#5a4636", hairStyle: "curly", hair: "#5a2f1a", glasses: "round", shoes: "#2a1c18" },
  nabil1:   { turn: true, outfit: "suit", top: "#2f6a6a", shirt: "#f8f5ee", tie: "#e8c25a", hair: "#2a201c", hairStyle: "parted", shoes: "#17131a" },
  nabil2:   { turn: true, outfit: "suit", top: "#6a3a7a", shirt: "#f8f5ee", tie: "#f0e0a0", hat: "tophat", hatCol: "#3a2448", hair: "#8a4a22", moustache: "#8a4a22", shoes: "#17131a" },
});

// ---------- الحرامي اللي يحرّك الأثاث ----------
HATS.harami = (g, cx, cy) => { g.save(); g.translate(cx, cy); const d = [[-101, -30], ...qc([-101, -30], [-112, -132], [0, -138]), ...qc([0, -138], [112, -132], [101, -30]), ...qc([101, -30], [0, -56], [-101, -30])]; softShade(g, d, 0, -90, 110, "#2b2a35", "#17161e"); inkRing(g, d, 9, 0.3, Math.PI * 0.5, FC); const b = [[-105, -52], ...qc([-105, -52], [0, -82], [105, -52]), [103, -24], ...qc([103, -24], [0, -52], [-103, -24])]; softShade(g, b, 0, -50, 100, "#3d3b4a", "#24222e"); inkRing(g, b, 7, 0.3, Math.PI * 0.5, FC); ell(g, 0, -146, 20, 18, "#3d3b4a", 6); g.restore(); };
OUTFIT.haram = (g, b, o) => { g.fillStyle = "#e9e6de"; g.fillRect(b.x0 - 30, b.y0 - 30, b.w + 60, b.h + 60); g.fillStyle = "#23222c"; for (let y = b.y0 - 8; y < b.y1 + 20; y += 44) g.fillRect(b.x0 - 30, y, b.w + 60, 22); };
Object.assign(CASTX, {
  harami:   { turn: true, outfit: "haram", pants: "#23222c", hat: "harami", moustache: "#1c181d", mst: "handlebar", shoes: "#17131a" },
  harami2:  { turn: true, outfit: "suit", top: "#2f5a4a", shirt: "#f8f5ee", tie: "#e8b23c", hair: "#1c181d", hairStyle: "parted", moustache: "#1c181d", mst: "handlebar", shoes: "#17131a" },
  abukarar: { turn: true, gown: 150, outfit: "dish", top: "#e9e4d8", backDraw: true, hat: "shmagh", hatPat: "#2a2a30", hairStyle: "ghutraBack", moustache: "#2a2320", mst: "walrus", shoes: "#5a3b2a" },
  umkarar:  { turn: true, gown: 150, outfit: "abaya", backDraw: true, hat: "veil", hatCol: "#8a4f9a", chinWrap: "#8a4f9a", hairStyle: "ghutraBack", dress: "#e0a040", shoes: "#2a2320" },
  bnayya:   { turn: true, kid: true, outfit: "dress", top: "#f07a9a", hairStyle: "bun", hair: "#3a2018", shoes: "#c8323a" },
});

// ---------- ذهب بمنجم ذهب ----------
Object.assign(CASTX, {
  munaqib: { turn: true, outfit: "overalls", top: "#a8483a", pants: "#3f5f8a", hat: "hardhat", hatCol: "#f0b62e", beard: "#6a3a1e", moustache: "#6a3a1e", browCol: "#6a3a1e", shoes: "#3a2418" },
  sahibm:  { turn: true, outfit: "overalls", top: "#4f7a4a", pants: "#6a4a34", hat: "straw", hair: "#1c181d", shoes: "#3a2418" },
  zangeen: { turn: true, outfit: "suit", top: "#f6f3ea", shirt: "#f7c8d0", tie: "#c8262e", hat: "tophat", hatCol: "#f6f3ea", hair: "#c87a2a", moustache: "#c87a2a", mst: "handlebar", pants: "#f6f3ea", shoes: "#7a4424" },
  khabir:  { turn: true, outfit: "vest", top: "#5a4a6a", shirt: "#f0e6d0", tie: "#2a2320", hairStyle: "bald", hair: "#a8a298", glasses: "round", goatee: "#a8a298", shoes: "#2a1c18" },
});

// ---------- الجرة ونوبل / القفاز / السجين ----------
HATS.khudha = (g, cx, cy, o) => { const c = o.hatCol ?? "#6f7a82"; g.save(); g.translate(cx, cy); const d = [[-112, -38], ...qc([-112, -38], [-112, -146], [0, -148]), ...qc([0, -148], [112, -146], [112, -38]), ...qc([112, -38], [0, -76], [-112, -38])]; softShade(g, d, -20, -110, 120, mulc(c, 1.25), mulc(c, 0.7)); inkRing(g, d, 9, 0.3, Math.PI * 0.5, FC); line(g, qc([-104, -54], [0, -92], [104, -54]), 4, mulc(c, 0.55)); g.restore(); };
HATS.fadaa = (g, cx, cy, o) => { const c = o.hatCol ?? "#eef1f4"; g.save(); g.translate(cx, cy); const O1 = sup(0, -6, 132, 132, 2.3, 2.3), I1 = sup(0, 2, 101, 92, 2.6, 2.6); g.beginPath(); O1.forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.closePath(); [...I1].reverse().forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.closePath(); const q = g.createRadialGradient(-40, -90, 10, 0, 0, 190); q.addColorStop(0, "#ffffff"); q.addColorStop(.6, c); q.addColorStop(1, mulc(c, 0.62)); g.fillStyle = q; g.fill("evenodd"); g.strokeStyle = FC; g.lineWidth = 9; g.lineJoin = "round"; for (const L of [O1, I1]) { g.beginPath(); L.forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.closePath(); g.stroke(); g.lineWidth = 6; }
  g.globalAlpha = .55; line(g, qc([-74, -40], [-60, -74], [-26, -80]), 9, "#ffffff"); g.globalAlpha = 1; for (const s of [-1, 1]) { ell(g, s * 124, 6, 14, 26, o.trimCol ?? "#c8453a", 5); } P(g, [[-26, -146], [26, -146], [20, -118], [-20, -118]]); fillLine(g, o.trimCol ?? "#c8453a", 5, FC); g.restore(); };
HATS.sammaa = (g, cx, cy, o) => { HATS.hair(g, cx, cy, o); g.save(); g.translate(cx, cy); line(g, qc([-104, 0], [-112, -150], [0, -150]), 17, FC); line(g, qc([0, -150], [112, -150], [104, 0]), 17, FC); line(g, qc([-104, 0], [-112, -150], [0, -150]), 9, "#4a5264"); line(g, qc([0, -150], [112, -150], [104, 0]), 9, "#4a5264"); for (const s of [-1, 1]) ell(g, s * 104, 8, 20, 32, "#2a2f3c", 6); line(g, qc([-100, 34], [-86, 78], [-34, 74]), 7, FC); ell(g, -30, 73, 11, 8, "#2a2f3c", 4); g.restore(); };
HATS.hadeed = (g, cx, cy, o) => { const c = o.hatCol ?? "#8a94a4"; g.save(); g.translate(cx, cy); const d = [[-104, -34], ...qc([-104, -34], [-104, -120], [0, -168]), ...qc([0, -168], [104, -120], [104, -34]), ...qc([104, -34], [0, -66], [-104, -34])]; softShade(g, d, -30, -110, 120, mulc(c, 1.35), mulc(c, 0.65)); inkRing(g, d, 9, 0.3, Math.PI * 0.5, FC); const b = [[-108, -56], ...qc([-108, -56], [0, -90], [108, -56]), [108, -28], ...qc([108, -28], [0, -60], [-108, -28])]; softShade(g, b, 0, -60, 100, mulc(c, 1.1), mulc(c, 0.6)); inkRing(g, b, 7, 0.3, Math.PI * 0.5, FC); for (const x of [-78, -40, 0, 40, 78]) ell(g, x, -73 + Math.abs(x) * .2 + 8, 5, 5, "#e8d8a0", 2.5); g.restore(); };
HATS.beret = (g, cx, cy, o) => { const c = o.hatCol ?? "#6a2338"; g.save(); g.translate(cx, cy - 8); g.rotate(-8 * D2R); line(g, qc([70, -110], [130, -190], [168, -170]), 20, FC); line(g, qc([70, -110], [130, -190], [168, -170]), 12, "#f0e0b0"); const d = sup(6, -96, 128, 46, 2.2, 2.2); softShade(g, d, -20, -110, 120, mulc(c, 1.4), c); inkRing(g, d, 9, 0.3, Math.PI * 0.5, FC); const b = [[-94, -76], ...qc([-94, -76], [0, -92], [94, -76]), [92, -50], ...qc([92, -50], [0, -66], [-92, -50])]; softShade(g, b, 0, -66, 90, "#e8b84a", "#a8762a"); inkRing(g, b, 6, 0.3, Math.PI * 0.5, FC); g.restore(); };
OUTFIT.jundi = (g, b, o) => { const c = o.top ?? "#6a746c", cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); line(g, [[cx, y], [cx, b.y1]], 2.6, mulc(c, 0.6)); for (const k of [34, 66, 98]) ell(g, cx + 10, y + k, 5, 5, mulc(c, 1.5), 2); for (const s of [-1, 1]) { P(g, [[cx + s * 20, y + 46], [cx + s * 52, y + 46], [cx + s * 52, y + 84], [cx + s * 20, y + 84]]); fillLine(g, mulc(c, 0.9), 2.6); } g.fillStyle = "#3a2c22"; g.fillRect(b.x0 - 20, y + 126, b.w + 40, 19); P(g, [[cx - 13, y + 123], [cx + 13, y + 123], [cx + 13, y + 148], [cx - 13, y + 148]]); fillLine(g, "#b8bcc0", 3); };
OUTFIT.badla = (g, b, o) => { const c = o.top ?? "#7f8a5a", cx = b.cx, y = b.y0, st = o.strap ?? "#e8e4d4"; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); for (let k = 12; k < b.h; k += 30) line(g, qc([b.x0 - 8, y + k], [cx, y + k + 13], [b.x1 + 8, y + k]), 2.4, mulc(c, 0.72)); for (const s of [-1, 1]) { line(g, [[cx + s * 44, y - 14], [cx + s * 20, y + 150]], 16, FC); line(g, [[cx + s * 44, y - 14], [cx + s * 20, y + 150]], 10, st); } line(g, [[b.x0 - 20, y + 104], [b.x1 + 20, y + 104]], 18, FC); line(g, [[b.x0 - 20, y + 104], [b.x1 + 20, y + 104]], 12, st); ell(g, cx, y + 104, 17, 17, "#c8ccd4", 4); ell(g, cx, y + 104, 7, 7, "#c8453a", 2.5); P(g, [[cx - 34, y + 160], [cx + 34, y + 160], [cx + 34, y + 200], [cx - 34, y + 200]]); fillLine(g, "#3a4048", 3.4); ell(g, cx - 14, y + 180, 9, 9, "#7fe0a0", 2.5); ell(g, cx + 14, y + 180, 9, 9, "#ffd060", 2.5); };
OUTFIT.khaysh = (g, b, o) => { const c = o.top ?? "#b89a6c", cx = b.cx, y = b.y0; g.fillStyle = c; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); for (let k = 8; k < b.h; k += 15) line(g, [[b.x0 - 10, y + k], [b.x1 + 10, y + k + 3]], 1.5, mulc(c, 0.82)); P(g, [[cx - 20, y - 12], [cx + 20, y - 12], [cx, y + 44]]); fillLine(g, "#fbf6ee", 3); line(g, [[b.x0 - 20, y + 122], [b.x1 + 20, y + 126]], 13, FC); line(g, [[b.x0 - 20, y + 122], [b.x1 + 20, y + 126]], 7, "#e2cfa0"); P(g, [[cx + 12, y + 60], [cx + 46, y + 56], [cx + 48, y + 92], [cx + 14, y + 96]]); fillLine(g, "#8a6a44", 2.6); const z = []; for (let i = 0; i <= 8; i++) z.push([b.x0 - 20 + i * (b.w + 40) / 8, b.y1 - (i % 2 ? 6 : 30)]); z.push([b.x1 + 20, b.y1 + 30], [b.x0 - 20, b.y1 + 30]); P(g, z); fillLine(g, mulc(c, 0.5), 2.4); };
OUTFIT.haras = (g, b, o) => { const c = o.top ?? "#a8323a", t = o.trim ?? "#e8b84a", cx = b.cx, y = b.y0; g.fillStyle = "#8a94a4"; g.fillRect(b.x0 - 20, y - 20, b.w + 40, b.h + 40); for (let k = -10; k < b.h; k += 13) for (let q = -5; q <= 5; q++) { g.strokeStyle = "#5a6474"; g.lineWidth = 2; g.beginPath(); g.arc(cx + q * 13 + (Math.round(k / 13) % 2 ? 6 : 0), y + k, 6, 0.2, Math.PI - 0.2); g.stroke(); } P(g, [[cx - 40, y - 14], [cx + 40, y - 14], [cx + 46, b.y1 + 20], [cx - 46, b.y1 + 20]]); fillLine(g, c, 4); g.fillStyle = mulc(c, 0.72); g.fillRect(cx, y - 12, 42, b.h + 40); for (const s of [-1, 1]) line(g, [[cx + s * 38, y - 10], [cx + s * 44, b.y1 + 16]], 5, t); ell(g, cx, y + 52, 20, 20, t, 4); g.fillStyle = "#3a261c"; g.fillRect(b.x0 - 20, y + 118, b.w + 40, 18); P(g, [[cx - 14, y + 114], [cx + 14, y + 114], [cx + 14, y + 140], [cx - 14, y + 140]]); fillLine(g, "#d8c070", 3); };
Object.assign(CASTX, {
  kimyai:  { turn: true, outfit: "lab", shirt: "#7ab0a8", tie: "#c8503a", hair: "#5a3420", hairStyle: "parted", moustache: "#5a3420", glasses: "round", shoes: "#2a1c18" },
  alim3:   { turn: true, outfit: "suit", top: "#4a5a7a", shirt: "#f8f5ee", tie: "#c8953a", hair: "#8a6a4a", hairStyle: "parted", moustache: "#8a6a4a", shoes: "#17131a" },
  alim4:   { turn: true, outfit: "suit", top: "#6a4a4a", shirt: "#f8f5ee", tie: "#3a6a8a", hairStyle: "bald", hair: "#9a948a", glasses: "round", shoes: "#17131a" },
  jundi1:  { turn: true, outfit: "jundi", pants: "#565f58", hat: "khudha", hair: "#c8a060", moustache: "#c8a060", shoes: "#17131a" },
  jundi2:  { turn: true, outfit: "jundi", top: "#5f6a72", pants: "#4c555c", hat: "khudha", hatCol: "#66717a", hair: "#3a2a22", browCol: "#3a2a22", shoes: "#17131a" },
  jo:      { turn: true, outfit: "badla", top: "#7f8f5e", pants: "#6c7a50", hat: "fadaa", hair: "#c87a34", browCol: "#c87a34", shoes: "#2a2420" },
  jobela:  { turn: true, outfit: "badla", top: "#7f8f5e", pants: "#6c7a50", hair: "#c87a34", hairStyle: "parted", browCol: "#c87a34", shoes: "#2a2420" },
  joshayeb:{ turn: true, outfit: "suit", top: "#2f4a7a", shirt: "#f8f5ee", tie: "#c8323a", hat: "sammaa", hair: "#eeeae0", browCol: "#cfcac0", shoes: "#2a1c18" },
  qafiz:   { turn: true, outfit: "badla", top: "#e8ecf2", strap: "#c8323a", pants: "#d4dae4", hat: "fadaa", hatCol: "#e8ecf2", trimCol: "#2a5ac8", hair: "#3a2a22", shoes: "#2a2a34" },
  muhandisf:{ turn: true, outfit: "suit", top: "#f4f2ea", shirt: "#f4f2ea", tie: "#2a3448", hair: "#2a201c", hairStyle: "parted", glasses: "round", pants: "#4a5264", shoes: "#17131a" },
  sajin:   { turn: true, outfit: "khaysh", pants: "#8a7048", hairStyle: "curly", hat: "curly", hair: "#6a4426", beard: "#6a4426", moustache: "#6a4426", browCol: "#6a4426", shoes: "#e8c8a8" },
  haris3:  { turn: true, outfit: "haras", pants: "#4a5264", hat: "hadeed", hair: "#8a4a22", moustache: "#8a4a22", mst: "handlebar", shoes: "#3a261c" },
  haris4:  { turn: true, outfit: "haras", top: "#2f5a7a", pants: "#4a5264", hat: "hadeed", hatCol: "#9a8a74", hair: "#2a201c", beard: "#2a201c", shoes: "#3a261c" },
  mudeers: { turn: true, outfit: "robe", top: "#5a2348", trim: "#e8b84a", hat: "beret", hair: "#3a2a22", moustache: "#3a2a22", mst: "handlebar", goatee: "#3a2a22", shoes: "#17131a" },
});

// ---------- قصص الترند بعالم block3d: أغراض وشخصيات مدينة الچيس ----------
PROPS.chis = (g, x, y) => { P(g, [[x - 34, y - 46], [x + 34, y - 46], [x + 36, y + 40], [x - 36, y + 40]]); fillLine(g, "#d2ab74", 4, FC); line(g, [[x - 34, y - 28], [x + 34, y - 28]], 3, "#8a6636"); line(g, [[x, y - 28], [x, y + 38]], 2.4, "#a9824e"); };
PROPS.juga = (g, x, y) => { P(g, [[x - 26, y - 30], [x + 26, y - 30], [x + 34, y + 10], [x + 30, y + 58], [x - 30, y + 58], [x - 34, y + 10]]); fillLine(g, "#bfe6f2", 4, FC); P(g, [[x - 32, y + 8], [x + 32, y + 8], [x + 29, y + 55], [x - 29, y + 55]]); fillLine(g, "#5fb4dc", 0); ell(g, x, y - 38, 14, 8, "#c8503a", 3); };
PROPS.shovel = (g, x, y) => { line(g, [[x, y - 130], [x, y + 120]], 13, FC); line(g, [[x, y - 130], [x, y + 120]], 7, "#b07a44"); line(g, [[x - 20, y - 130], [x + 20, y - 130]], 14, FC); line(g, [[x - 20, y - 130], [x + 20, y - 130]], 8, "#b07a44"); P(g, [[x - 32, y + 112], [x + 32, y + 112], [x + 28, y + 170], [x, y + 192], [x - 28, y + 170]]); fillLine(g, "#aab4c0", 5, FC); };
PROPS.bucket = (g, x, y) => { line(g, qc([x - 34, y + 34], [x, y - 24], [x + 34, y + 34]), 5, FC); P(g, [[x - 38, y + 30], [x + 38, y + 30], [x + 28, y + 92], [x - 28, y + 92]]); fillLine(g, "#9aa6b4", 5, FC); ell(g, x, y + 30, 36, 9, "#f6f2e6", 4); };
PROPS.brush = (g, x, y) => { line(g, [[x, y - 60], [x, y + 20]], 13, FC); line(g, [[x, y - 60], [x, y + 20]], 7, "#b07a44"); P(g, [[x - 24, y - 96], [x + 24, y - 96], [x + 20, y - 58], [x - 20, y - 58]]); fillLine(g, "#f6f2e6", 4.5, FC); };
PROPS.wallet = (g, x, y) => { P(g, [[x - 34, y - 22], [x + 34, y - 22], [x + 34, y + 22], [x - 34, y + 22]]); fillLine(g, "#8a4f2a", 4.5, FC); line(g, [[x - 30, y - 4], [x + 30, y - 4]], 2.6, "#5a3018"); ell(g, x + 20, y + 2, 5, 5, "#f0c23a", 2); };
PROPS.blanket = (g, x, y) => { P(g, sup(x, y + 10, 52, 42, 2.4, 2.4)); fillLine(g, "#7ab0d8", 5, FC); line(g, qc([x - 34, y - 8], [x, y + 14], [x + 34, y - 6]), 3, "#4f86ae"); };
Object.assign(CASTX, {
  sayf2:   { turn: true, kid: true, outfit: "hoodie", top: "#3f9a62", pants: "#46506a", hat: "curly", hairStyle: "curly", hair: "#2a1c16", browCol: "#2a1c16", shoes: "#f0e8d8" },
  umsayf2: { turn: true, outfit: "coat", top: "#4a78b8", hairStyle: "bun", hair: "#2c1a12", browCol: "#2c1a12", pants: "#3a3f58", shoes: "#c8503a" },
  jidda2:  { turn: true, gown: 150, outfit: "abaya", backDraw: true, hat: "veil", hatCol: "#d8c8a0", hairStyle: "ghutraBack", dress: "#6a5a9a", glasses: "round", shoes: "#4a3428" },
  farran2: { turn: true, outfit: "apron", top: "#b8543a", hairStyle: "bald", hair: "#5a3a22", moustache: "#5a3a22", mst: "walrus", pants: "#5a4a40", shoes: "#3a2a20" },
  baqqal2: { turn: true, outfit: "vest", top: "#3a7a52", hairStyle: "parted", hair: "#2a1a12", glasses: "round", pants: "#3a4250", shoes: "#2a2420" },
  jara2:   { turn: true, gown: 60, outfit: "dress", top: "#d8b04a", hairStyle: "bun", hair: "#7a4a24", browCol: "#7a4a24", shoes: "#8a4a30" },
  jara3:   { turn: true, gown: 150, outfit: "abaya", dress: "#c8a0e0", backDraw: true, hat: "veil", hatCol: "#7a5ab0", hairStyle: "ghutraBack", shoes: "#3a2a3a" },
  walad2a: { turn: true, kid: true, outfit: "tee", top: "#e88a2a", hairStyle: "curly", hat: "curly", hair: "#1c1412", pants: "#3a6a86", shoes: "#2c2c34" },
  bint2a:  { turn: true, kid: true, gown: 34, outfit: "frock", top: "#4a9ab0", print: "#fff", backDraw: true, hairStyle: "pigtails", hair: "#b8622a", browCol: "#8a4418", shoes: "#fff" },
  bint2b:  { turn: true, kid: true, gown: 34, outfit: "frock", top: "#e07a9a", print: "#fff", backDraw: true, hairStyle: "bun", hair: "#8a5a30", browCol: "#8a5a30", shoes: "#c8503a" },
  walad2b: { turn: true, kid: true, outfit: "hoodie", top: "#d8a03a", hair: "#1c1412", pants: "#3a4a6a", shoes: "#eee" },
  rajul2a: { turn: true, outfit: "tee", top: "#b8543a", hair: "#8a5a30", moustache: "#8a5a30", pants: "#3a3f4c", shoes: "#3a2a20" },
  rajul2b: { turn: true, outfit: "hoodie", top: "#4a8a9a", hat: "curly", hairStyle: "curly", hair: "#1c1412", pants: "#5a5040", shoes: "#3a2a20" },
  rajul2c: { turn: true, outfit: "vest", top: "#d8b04a", hat: "cap", hatCol: "#3a5a8a", moustache: "#2a1a12", pants: "#3a3f4c", shoes: "#3a2a20" },
  raees2:  { turn: true, outfit: "suit", top: "#38304a", shirt: "#f8f5ee", tie: "#c8283a", hairStyle: "bald", hair: "#e4dcd4", shoes: "#16121c" },
  jad2:    { turn: true, outfit: "coat", top: "#7a5a3a", hat: "curly", hairStyle: "curly", hair: "#2a1c16", moustache: "#2a1c16", pants: "#46506a", shoes: "#4a3428" },
  timthal2:{ turn: true, outfit: "coat", top: "#9aa2a2", hat: "curly", hairStyle: "curly", hair: "#8a9292", browCol: "#6a7272", pants: "#8e9696", shoes: "#7e8686" },
});

// ---------- قصة المدينة اللي تمشي وهي نايمة ----------
// بجامة مقلّمة بياقة وأزرار وجيب
OUTFIT.bijama = (g, b, o) => { const c = o.top ?? "#f4efe2"; g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); for (let x = b.cx - 105; x <= b.cx + 105; x += 21) { g.fillStyle = o.stripe ?? "#3f7fc0"; g.fillRect(x - 3.5, b.y0 - 20, 7, b.h + 40); } g.fillStyle = o.pants ?? "#33527e"; g.fillRect(b.x0 - 20, b.y1 - 30, b.w + 40, 60); line(g, [[b.x0 - 20, b.y1 - 30], [b.x1 + 20, b.y1 - 30]], 4, FC); line(g, [[b.cx, b.y0 + 30], [b.cx, b.y1 - 30]], 3, FC); for (let y = b.y0 + 50; y < b.y1 - 36; y += 28) ell(g, b.cx + 7, y, 4.5, 4.5, "#fff", 2.5); for (const s of [-1, 1]) { P(g, [[b.cx, b.y0 + 32], [b.cx + s * 40, b.y0 + 34], [b.cx + s * 46, b.y0 + 4], [b.cx, b.y0 + 4]]); fillLine(g, "#ffffff", 3, FC); } };
OUTFIT_BACK.bijama = (g, b, o) => { const c = o.top ?? "#f4efe2"; g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); for (let x = b.cx - 105; x <= b.cx + 105; x += 21) { g.fillStyle = o.stripe ?? "#3f7fc0"; g.fillRect(x - 3.5, b.y0 - 20, 7, b.h + 40); } g.fillStyle = o.pants ?? "#33527e"; g.fillRect(b.x0 - 20, b.y1 - 30, b.w + 40, 60); line(g, [[b.x0 - 20, b.y1 - 30], [b.x1 + 20, b.y1 - 30]], 4, FC); };
PROPS.asir = (g, x, y) => { P(g, [[x - 24, y - 34], [x + 24, y - 34], [x + 19, y + 34], [x - 19, y + 34]]); fillLine(g, "#ffa32e", 4.5, FC); P(g, [[x - 22, y - 30], [x + 22, y - 30], [x + 21, y - 18], [x - 21, y - 18]]); fillLine(g, "#ffe6bd", 0); line(g, [[x + 4, y - 20], [x + 20, y - 62]], 6, "#e84a5a"); };
PROPS.maay = (g, x, y) => { P(g, [[x - 24, y - 34], [x + 24, y - 34], [x + 19, y + 34], [x - 19, y + 34]]); fillLine(g, "#d6f0fa", 4.5, FC); P(g, [[x - 21, y - 16], [x + 21, y - 16], [x + 18, y + 31], [x - 18, y + 31]]); fillLine(g, "#5cb6e4", 0); line(g, [[x - 11, y - 10], [x - 9, y + 22]], 4, "rgba(255,255,255,.8)"); };
PROPS.kharita = (g, x, y) => { P(g, [[x - 58, y - 40], [x + 58, y - 40], [x + 58, y + 40], [x - 58, y + 40]]); fillLine(g, "#fdf3d8", 4.5, FC); line(g, qc([x - 44, y + 24], [x - 10, y - 30], [x + 34, y - 8]), 5, "#d8483a"); line(g, [[x + 26, y - 18], [x + 44, y + 2]], 6, "#d8483a"); line(g, [[x + 44, y - 18], [x + 26, y + 2]], 6, "#d8483a"); P(g, [[x - 50, y + 32], [x - 36, y + 8], [x - 20, y + 32]]); fillLine(g, "#8a7a6a", 3, FC); };
PROPS.sura = (g, x, y) => { P(g, [[x - 34, y - 44], [x + 34, y - 44], [x + 34, y + 44], [x - 34, y + 44]]); fillLine(g, "#ffffff", 4.5, FC); P(g, [[x - 26, y - 36], [x + 26, y - 36], [x + 26, y + 26], [x - 26, y + 26]]); fillLine(g, "#8fb8cc", 0); ell(g, x, y - 2, 15, 15, "#fff", 3); line(g, qc([x - 13, y + 8], [x, y + 1], [x + 13, y + 8]), 6, "#8a8078"); ell(g, x - 5, y - 4, 2, 3, FC, 0); ell(g, x + 5, y - 4, 2, 3, FC, 0); P(g, [[x - 14, y - 12], [x + 14, y - 12], [x + 9, y - 26], [x - 9, y - 26]]); fillLine(g, "#2c2c34", 0); P(g, sup(x, y + 22, 18, 9, 2, 2)); fillLine(g, "#e8dcc0", 0); };
Object.assign(CASTX, {
  karrar3: { turn: true, kid: true, outfit: "bijama", backDraw: true, stripe: "#3f7fc0", pants: "#33527e", hat: "beanie", hatCol: "#e0483a", hair: "#20160f", browCol: "#20160f", shoes: "#d8c8b0" },
  zaynab3: { turn: true, outfit: "hoodie", top: "#7a4fa8", pants: "#3c3658", backDraw: true, hairStyle: "pigtails", hair: "#3a2014", browCol: "#3a2014", shoes: "#e8dcc8", glove: "#ffc23c" },
  najm3:   { turn: true, gown: 60, outfit: "dish", top: "#a8cfc0", backDraw: true, hat: "kufi", hatCol: "#f4efe2", hair: "#efebe2", browCol: "#d8d2c6", beard: "#efebe2", moustache: "#efebe2", shoes: "#8a5a3a" },
  gharib3: { turn: true, gown: 60, outfit: "dish", top: "#a8cfc0", backDraw: true, hat: "kufi", hatCol: "#f4efe2", hair: "#1c1614", browCol: "#1c1614", moustache: "#1c1614", mst: "handlebar", glasses: "round", shoes: "#8a5a3a" },
  hazim3:  { turn: true, outfit: "vest", top: "#e8622a", hat: "hardhat", hatCol: "#f2f2ee", hair: "#2a1a12", moustache: "#2a1a12", mst: "walrus", browCol: "#2a1a12", pants: "#2c3444", shoes: "#241c18" },
  hars3a:  { turn: true, outfit: "vest", top: "#2f5f9a", hat: "hardhat", hatCol: "#f0b42e", hair: "#2a1a12", pants: "#2c3444", shoes: "#241c18" },
  hars3b:  { turn: true, outfit: "vest", top: "#2f5f9a", hat: "hardhat", hatCol: "#f0b42e", hair: "#8a5a30", beard: "#8a5a30", pants: "#2c3444", shoes: "#241c18" },
  ummi3:   { turn: true, gown: 80, outfit: "dress", top: "#3aa08a", backDraw: true, hairStyle: "bun", hair: "#5a3018", browCol: "#5a3018", shoes: "#e8c8a8" },
  mukht3:  { turn: true, outfit: "suit", top: "#e4d2a8", shirt: "#ffffff", tie: "#2f7f5a", hat: "faisaliya", hair: "#8a8078", moustache: "#8a8078", mst: "handlebar", browCol: "#8a8078", pants: "#d8c498", shoes: "#5a3a24" },
  ahl3a:   { turn: true, outfit: "bijama", backDraw: true, stripe: "#c8503a", pants: "#8a3a30", hair: "#6a4224", moustache: "#6a4224", shoes: "#d8c0a0" },
  ahl3b:   { turn: true, gown: 80, outfit: "frock", top: "#f0a0b8", print: "#fff", backDraw: true, hairStyle: "bun", hair: "#1c1412", shoes: "#fff" },
  ahl3c:   { turn: true, outfit: "tee", top: "#f2ead8", pants: "#6a86b0", hairStyle: "bald", hair: "#8a7a6a", moustache: "#8a7a6a", shoes: "#6a4a34" },
  ahl3d:   { turn: true, kid: true, outfit: "bijama", backDraw: true, stripe: "#4aa860", pants: "#2f6a40", hat: "curly", hairStyle: "curly", hair: "#8a4a1e", shoes: "#eee" },
  ahl3e:   { turn: true, kid: true, gown: 40, outfit: "frock", top: "#ffd25a", print: "#e8803a", backDraw: true, hairStyle: "pigtails", hair: "#241812", shoes: "#c8503a" },
  ahl3f:   { turn: true, gown: 150, outfit: "abaya", dress: "#8ac0d8", backDraw: true, hat: "veil", hatCol: "#e8e0f0", hairStyle: "ghutraBack", shoes: "#4a3a34" },
  ahl3g:   { turn: true, outfit: "tee", top: "#5a7a4a", pants: "#c8b48a", hair: "#1c1412", beard: "#1c1412", shoes: "#3a2a20" },
  ahl3h:   { turn: true, outfit: "bijama", backDraw: true, stripe: "#8a6ac0", pants: "#4a3a78", hairStyle: "curly", hat: "curly", hair: "#e0a848", browCol: "#a87a28", shoes: "#d8c8b8" },
});

// ---------- قصة العملاق اللي يبچي ----------
Object.assign(CASTX, {
  salma4:  { turn: true, kid: true, gown: 34, outfit: "overalls", top: "#ffd25a", pants: "#3f7fa8", backDraw: true, hairStyle: "bun", hair: "#5a2f18", browCol: "#5a2f18", shoes: "#d8483a" },
  ab4:     { turn: true, outfit: "overalls", top: "#e8e0cc", pants: "#4a5a78", hat: "flatcap", hatCol: "#6a4a34", hair: "#3a2418", moustache: "#3a2418", mst: "walrus", browCol: "#3a2418", shoes: "#3a2a20" },
  hajiya4: { turn: true, gown: 150, outfit: "abaya", dress: "#c8485a", backDraw: true, hat: "veil", hatCol: "#f0e6d4", hairStyle: "ghutraBack", glasses: "round", shoes: "#4a3428" },
  jar4:    { turn: true, outfit: "tee", top: "#4a9a8a", hairStyle: "bald", hair: "#6a4a34", beard: "#6a4a34", moustache: "#6a4a34", pants: "#8a6a4a", shoes: "#3a2a20" },
  nas4a:   { turn: true, outfit: "coat", top: "#8a5ab0", hairStyle: "curly", hat: "curly", hair: "#2a1a14", pants: "#3a3448", shoes: "#2a2020" },
  nas4b:   { turn: true, gown: 70, outfit: "dress", top: "#e8783a", backDraw: true, hairStyle: "bun", hair: "#c89a4a", browCol: "#9a7030", shoes: "#8a3a2a" },
  nas4c:   { turn: true, outfit: "suit", top: "#5a6a7a", shirt: "#fff", tie: "#e8b83a", hairStyle: "parted", hair: "#1c1412", glasses: "round", shoes: "#1a1614" },
  nas4d:   { turn: true, kid: true, outfit: "tee", top: "#d8483a", hair: "#a8622a", hat: "cap", hatCol: "#3a6ab0", pants: "#3a4a6a", shoes: "#fff" },
  nas4e:   { turn: true, kid: true, gown: 40, outfit: "frock", top: "#7ac0a0", print: "#fff", backDraw: true, hairStyle: "pigtails", hair: "#1c1412", shoes: "#c8503a" },
  nas4f:   { turn: true, outfit: "vest", top: "#3a7ab0", hat: "hardhat", hatCol: "#f0e8d8", hair: "#2a1a12", moustache: "#2a1a12", pants: "#4a4238", shoes: "#2a2018" },
  tayar4:  { turn: true, outfit: "pilot", hat: "pilot", hair: "#3a2a20", moustache: "#3a2a20", shoes: "#1a1614" },
});

// ---------- طاقم المحلّة البغدادية ----------
Object.assign(CASTX, {
  layth5:  { turn: true, kid: true, outfit: "hoodie", top: "#f0b43c", pants: "#3a4668", hairStyle: "spiky", hair: "#6b3318", browCol: "#6b3318", shoes: "#d8483a" },
  maryam5: { turn: true, gown: 60, outfit: "coat", top: "#2f8f86", backDraw: true, hairStyle: "curly", hat: "curly", hair: "#6b3318", browCol: "#6b3318", pants: "#2c3a52", shoes: "#4a2c1c" },
  um5:     { turn: true, gown: 95, outfit: "dress", top: "#a8506a", backDraw: true, hairStyle: "bun", hair: "#4a2614", browCol: "#4a2614", shoes: "#5a3428" },
  um5c:    { turn: true, gown: 120, outfit: "coat", top: "#565a72", backDraw: true, hairStyle: "bun", hair: "#4a2614", browCol: "#4a2614", pants: "#565a72", shoes: "#2a2430" },
  majhul5: { turn: true, gown: 120, outfit: "coat", top: "#565a72", backDraw: true, hairStyle: "bun", hair: "#2c2838", hat: "flatcap", hatCol: "#2c2838", pants: "#565a72", shoes: "#2a2430" },
  samun5:  { turn: true, outfit: "tabbakh", hairStyle: "bald", hair: "#2a1a12", moustache: "#2a1a12", mst: "walrus", browCol: "#2a1a12", pants: "#8a7a68", shoes: "#3a2a20" },
  mualima5:{ turn: true, gown: 80, outfit: "dress", top: "#4a6ab0", backDraw: true, hairStyle: "bun", hair: "#1c1412", glasses: "round", shoes: "#2a2430" },
  rana5:   { turn: true, kid: true, gown: 44, outfit: "frock", top: "#b07ad8", print: "#fff", backDraw: true, hairStyle: "pigtails", hair: "#c8843a", browCol: "#9a6028", shoes: "#f0e8e0" },
  anas5:   { turn: true, kid: true, outfit: "tee", top: "#4a9ad0", pants: "#4a3a30", hat: "cap", hatCol: "#d8483a", hair: "#1c1412", shoes: "#f0f0f0" },
  hallaq5: { turn: true, outfit: "tailored", top: "#c8443a", hairStyle: "parted", hair: "#1c1412", moustache: "#1c1412", mst: "handlebar", pants: "#2a2c38", shoes: "#1a1614" },
  walad5:  { turn: true, kid: true, outfit: "tee", top: "#5aa85a", pants: "#6a5a48", hairStyle: "curly", hat: "curly", hair: "#1c1412", shoes: "#c8503a" },
  bint5a:  { turn: true, kid: true, gown: 40, outfit: "frock", top: "#e86a7a", print: "#ffe", backDraw: true, hairStyle: "pigtails", hair: "#2a1a14", shoes: "#fff" },
  bint5b:  { turn: true, kid: true, gown: 40, outfit: "frock", top: "#5ab0b8", print: "#ffe", backDraw: true, hairStyle: "bun", hair: "#8a4a24", shoes: "#fff" },
  nas5a:   { turn: true, gown: 150, outfit: "abaya", dress: "#6a4a9a", backDraw: true, hat: "veil", hatCol: "#2a2634", hairStyle: "ghutraBack", shoes: "#2a2430" },
  nas5b:   { turn: true, outfit: "dish", hat: "ghutra", hairStyle: "ghutraBack", hair: "#1c1412", moustache: "#1c1412", shoes: "#5a3a24" },
  nas5c:   { turn: true, outfit: "tee", top: "#8a5a3a", hairStyle: "bald", hair: "#6a6a6a", moustache: "#6a6a6a", pants: "#3a4250", shoes: "#2a2420" },
});
// ---------- طاقم المحلّة ٢: مدرسة، سايق، مذيعة، حارس ----------
Object.assign(CASTX, {
  samir7:  { turn: true, kid: true, outfit: "suit", top: "#2f4f8f", shirt: "#ffffff", tie: "#e8b83a", hairStyle: "parted", hair: "#2a1810", browCol: "#2a1810", pants: "#4a5060", shoes: "#2a1a14" },
  samir7b: { turn: true, kid: true, outfit: "hivis", top: "#e8883a", hairStyle: "parted", hair: "#2a1810", browCol: "#2a1810", pants: "#4a5060", shoes: "#2a1a14" },
  jasim7:  { turn: true, outfit: "overalls", top: "#e8d8b8", pants: "#3f7a5a", hat: "flatcap", hatCol: "#2f5a44", hair: "#c8c4bc", moustache: "#c8c4bc", beard: "#c8c4bc", browCol: "#a8a49c", shoes: "#3a2a20" },
  jasim7m: { turn: true, outfit: "suit", top: "#4a3a5a", shirt: "#fff", tie: "#c8443a", hairStyle: "parted", hair: "#5a5650", moustache: "#5a5650", glasses: "round", browCol: "#5a5650", pants: "#3a2e48", shoes: "#1a1614" },
  ummi7:   { turn: true, gown: 80, outfit: "dress", top: "#d8605a", backDraw: true, hairStyle: "bun", hair: "#2a1810", browCol: "#2a1810", shoes: "#8a3a2a" },
  mukht7:  { turn: true, outfit: "suit", top: "#7a2f3f", shirt: "#fff", tie: "#e8c050", hairStyle: "bald", hair: "#3a2a22", moustache: "#3a2a22", mst: "handlebar", browCol: "#3a2a22", pants: "#5a2430", shoes: "#1a1614" },
  mudir7:  { turn: true, outfit: "suit", top: "#5a6a4a", shirt: "#fff", tie: "#2a4a6a", hairStyle: "parted", hair: "#8a8a8a", glasses: "round", browCol: "#6a6a6a", pants: "#4a563e", shoes: "#1a1614" },
  haris7:  { turn: true, outfit: "shurta", hat: "cap", hatCol: "#2a3a5a", hair: "#1c1412", moustache: "#1c1412", mst: "walrus", pants: "#2a3a5a", shoes: "#1a1614" },
  mudhia7: { turn: true, gown: 50, outfit: "coat", top: "#e05a8a", backDraw: true, hairStyle: "curly", hat: "curly", hair: "#e8b050", browCol: "#a87a28", pants: "#3a2a4a", shoes: "#c8305a" },
  ibnw7:   { turn: true, kid: true, outfit: "suit", top: "#8a7ab0", shirt: "#fff", tie: "#3a2a4a", hairStyle: "spiky", hair: "#e0b060", pants: "#6a5a90", shoes: "#1a1614" },
  arm7:    { turn: true, gown: 150, outfit: "abaya", dress: "#4a7a8a", backDraw: true, hat: "veil", hatCol: "#d8d0c0", hairStyle: "ghutraBack", shoes: "#4a3a34" },
  sadiq7a: { turn: true, kid: true, outfit: "suit", top: "#2f4f8f", shirt: "#ffffff", tie: "#e8b83a", hat: "curly", hairStyle: "curly", hair: "#8a4a24", pants: "#4a5060", shoes: "#2a1a14" },
  sadiq7b: { turn: true, kid: true, gown: 40, outfit: "frock", top: "#2f4f8f", print: "#e8b83a", backDraw: true, hairStyle: "bun", hair: "#1c1412", shoes: "#2a1a14" },
  nas7a:   { turn: true, outfit: "tee", top: "#e8a03a", pants: "#3a4a6a", hairStyle: "spiky", hair: "#1c1412", glasses: "round", shoes: "#fff" },
  nas7b:   { turn: true, gown: 70, outfit: "dress", top: "#4ab0a0", backDraw: true, hairStyle: "bun", hair: "#6a3420", browCol: "#6a3420", shoes: "#2a4a4a" },
  nas7c:   { turn: true, outfit: "coat", top: "#5a7ab8", hairStyle: "bald", hair: "#3a2a22", beard: "#3a2a22", moustache: "#3a2a22", pants: "#3a3448", shoes: "#2a2020" },
  nas7d:   { turn: true, kid: true, gown: 40, outfit: "frock", top: "#f08a5a", print: "#fff", backDraw: true, hairStyle: "pigtails", hair: "#c8843a", shoes: "#fff" },
  nas7e:   { turn: true, kid: true, outfit: "tee", top: "#6ab04a", pants: "#4a3a30", hairStyle: "curly", hat: "curly", hair: "#2a1810", shoes: "#d8483a" },
  nas7f:   { turn: true, gown: 60, outfit: "coat", top: "#a87ac8", backDraw: true, hairStyle: "bun", hair: "#7a3a1c", pants: "#3a3448", shoes: "#4a2a40" },
});

// هاتف رافعه لفوگ، وقنينة/ملصق نجوم
PROPS.mic = (g, x, y) => { line(g, [[x, y - 6], [x + 4, y + 34]], 13, FC); line(g, [[x, y - 6], [x + 4, y + 32]], 7, "#3a3448"); ell(g, x - 1, y - 20, 17, 19, FC, 0); ell(g, x - 1, y - 20, 12, 14, "#c8ccd4", 0); };

// ---------- قصة أبو الصفير (الهور) ----------
Object.assign(CASTX, {
  hassan8:  { turn: true, kid: true, gown: 44, outfit: "dish", top: "#8fb8c8", backDraw: true, hairStyle: "spiky", hair: "#1e1410", browCol: "#1e1410", shoes: "#8a5a3a" },
  jiddo8:   { turn: true, gown: 130, outfit: "dish", top: "#efe8d6", backDraw: true, hat: "ghutra", hatCol: "#f6f1e4", hairStyle: "ghutraBack", hair: "#e8e4da", browCol: "#cfcabf", beard: "#efebe2", moustache: "#efebe2", shoes: "#6a4630" },
  ibin8:    { turn: true, gown: 110, outfit: "dish", top: "#b8733a", backDraw: true, hairStyle: "parted", hair: "#17100e", browCol: "#17100e", moustache: "#17100e", shoes: "#4a2c1c" },
  abu8:     { turn: true, gown: 130, outfit: "dish", top: "#8a7a62", backDraw: true, hat: "ghutra", hatCol: "#e8dcc4", hairStyle: "ghutraBack", hair: "#3a2a22", moustache: "#3a2a22", mst: "walrus", shoes: "#4a2c1c" },
  jidab8:   { turn: true, gown: 130, outfit: "dish", top: "#5a6a5a", backDraw: true, hat: "ghutra", hatCol: "#c8bfae", hairStyle: "ghutraBack", hair: "#8a8478", beard: "#8a8478", moustache: "#8a8478", browCol: "#6a645a", shoes: "#3a2418" },
  kabir8:   { turn: true, outfit: "hoodie", top: "#b8503a", pants: "#34466a", hairStyle: "spiky", hair: "#1e1410", browCol: "#1e1410", beard: "#1e1410", moustache: "#1e1410", shoes: "#f0ece4" },
});
// نسخ الگعدة (الدشداشة تنثني بالرجلين)
for (const [k, c] of [["hassan8", "#8fb8c8"], ["jiddo8", "#efe8d6"], ["ibin8", "#b8733a"]]) CASTX[k + "s"] = { ...CASTX[k], gown: 0, pants: c };
// ---------- شخصيات البنك ----------
Object.assign(CASTX, {
  sit9:    { turn: true, gown: 60, outfit: "coat", top: "#8a2f3f", backDraw: true, hat: "veil", hatCol: "#4a9ab8", hairStyle: "ghutraBack", pants: "#3a2430", shoes: "#2a1a20" },
  khabir9: { turn: true, outfit: "suit", top: "#34507a", shirt: "#ffffff", tie: "#c8443a", hairStyle: "parted", hair: "#1c1614", moustache: "#1c1614", mst: "handlebar", glasses: "round", browCol: "#1c1614", pants: "#2c4268", shoes: "#1a1614" },
  khabir9b:{ turn: true, outfit: "tailored", top: "#f0ead8", hairStyle: "parted", hair: "#1c1614", moustache: "#1c1614", mst: "handlebar", glasses: "round", browCol: "#1c1614", pants: "#2c4268", shoes: "#1a1614" },
  jadid9:  { turn: true, outfit: "suit", top: "#4f7a4a", shirt: "#fff6e0", tie: "#e8a83a", hairStyle: "curly", hat: "curly", hair: "#8a4a22", glasses: "round", browCol: "#8a4a22", goatee: "#8a4a22", pants: "#3f6240", shoes: "#2a1a14" },
  muw9a:   { turn: true, outfit: "suit", top: "#2f6a5a", shirt: "#ffffff", tie: "#1c2a3a", hairStyle: "bald", hair: "#5a5048", glasses: "round", pants: "#2c3444", shoes: "#1a1614" },
  muw9b:   { turn: true, outfit: "suit", top: "#6a5a3a", shirt: "#ffffff", tie: "#2f6a5a", hair: "#2a1a12", moustache: "#2a1a12", pants: "#4a4030", shoes: "#1a1614" },
});
