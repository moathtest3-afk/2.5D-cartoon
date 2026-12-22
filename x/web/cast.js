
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
export const CASTX = {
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
  // ---------- folk tales: السعلوة (all new; turn: true = always drawn by the turning rig, where their cloth hats and scarves live; gown = a long garment: longer body, less leg) ----------
  ali:      { turn: true, kid: true, gown: 84, outfit: "dish", top: "#d3e6f3", stripe: "#8fb6d9", backDraw: true, hair: "#1e1714", cowlick: "#1e1714", shoes: "#8a5a2b" },
  zainab:   { turn: true, kid: true, gown: 34, outfit: "frock", top: "#f2c94c", print: "#e2453c", backDraw: true, hairStyle: "pigtails", hair: "#3a2418", shoes: "#b8332b" },
  hammoudi: { turn: true, kid: true, outfit: "tee", top: "#3fae6a", pants: "#c9772e", hat: "kufi", hair: "#2a2320", shoes: "#8a5a2b" },
  bibi:     { turn: true, gown: 156, outfit: "abaya", backDraw: true, hat: "veil", hatCol: "#1f1d26", under: "#fbfaf6", chinWrap: "#1f1d26", hairStyle: "ghutraBack", glasses: "round", dress: "#7a3f6e", shoes: "#1f1d26" },
  abuali:   { turn: true, gown: 150, outfit: "dish", top: "#b9bdc6", backDraw: true, hat: "shmagh", hatPat: "#c8323a", hairStyle: "ghutraBack", moustache: "#2a2320", shoes: "#5a3b2a" },
  bahitha:  { turn: true, gown: 120, outfit: "coat", top: "#d8a339", hat: "veil", hatCol: "#2a9d8f", chinWrap: "#2a9d8f", hairStyle: "ghutraBack", glasses: "round", shoes: "#3b4a6a" },
  // creatures have bodies of their own (characters/beasts.js). size = scale inside the 600 x 1000 design box; the scene's `s` makes them tower over people
  saaluwa:  { rig: "beast", fur: "#566238", belly: "#aeb07c", skin: "#eef1e0", hair: "#1c2a1f", halfHair: true, strays: "#1c2a1f", ears: "#7b8552", horns: "#a8743f", hornK: 1.35, twig: true, skirt: true, patches: ["#6b5a3a", "#8a7448", "#4f5a34", "#7a5236", "#a08a5a"], tail: true, legL: "hoof", legR: "claw", browCol: "#1c2a1f",
              shag: true, clawK: 1.45, anklet: "#c9a23a", necklace: "#3d9c98", chinTuft: "#1c2a1f", warts: true, weeds: "#5f8a45", mon: { eyes: ["#e0382d", "#f2c230"], eyeR: [1.2, 0.84], pupil: "bar", tusks: true, nose: "#e0382d", teeth: 5 } },
  saalu:    { rig: "beast", shag: true, size: 0.84, hunch: 1.6, fur: "#7d786e", belly: "#c8c2b0", skin: "#efeee6", strays: "#a9a398", ears: "#958f83", horns: "#8a6a48", hornK: 0.6, tail: true, legL: "hoof", legR: "hoof", beard: "#e6e2d8", browCol: "#8f8a80", mon: { eyes: ["#f2c230", "#f2c230"], nose: "#c9654a", teeth: 1, eyeK: 0.92 } },
  salfooti: { rig: "bird", size: 0.68, fur: "#5d5661", breast: "#e4dccb", disc: "#f3ecdb", wings: "#403a47", feet: "#d9a436", talons: "#1d1a20", tufts: "#2a262e", tuftK: 1.45, speck: "#efe8d6", bars: "#7b7285", shawl: true, patches: ["#3a2f3d", "#5a4636", "#4a3c44", "#6a5440", "#33303a"], browCol: "#1d1a20", mon: { eyes: ["#f59a23", "#f59a23"], eyeK: 1.22, ring: "#2a262e", nose: "#b9564a", teeth: 4, tusks: true, tuskX: 40 } },
  // السوگ البغدادي القديم
  razzouqi: { turn: true, outfit: "saati", backDraw: true, hairStyle: "bald", hair: "#e4e0d6", moustache: "#eeeae0", mst: "walrus", browCol: "#b9b3a6", loupe: true, shoes: "#4a3226" },
  mukhtar:  { turn: true, gown: 150, outfit: "mukhtar", backDraw: true, hat: "faisaliya", hair: "#1c181d", moustache: "#1c181d", mst: "handlebar", shoes: "#2b2024" },
  mukhtarZ: { turn: true, gown: 150, outfit: "mukhtar", backDraw: true, stain: true, hat: "faisaliya", hair: "#1c181d", moustache: "#1c181d", mst: "handlebar", shoes: "#2b2024" },   // same man, clock oil on his dishdasha
  salman:   { turn: true, outfit: "bijama", backDraw: true, hairStyle: "bald", hair: "#2b2320", moustache: "#2b2320", mst: "walrus", shoes: "#5f8f9a" },
  umnajm:   { turn: true, gown: 160, outfit: "wardi", backDraw: true, hat: "veil", hatCol: "#a65e64", under: "#fbf3e6", chinWrap: "#a65e64", hairStyle: "ghutraBack", shoes: "#5a3b46" },
  gahwachi: { turn: true, outfit: "yelek", backDraw: true, hat: "jarrawiya", hair: "#2b2320", moustache: "#2b2320", shoes: "#5a3b2a" },
  sayegh:   { turn: true, outfit: "sayegh", backDraw: true, hairStyle: "parted", hair: "#7a7470", glasses: "round", goatee: "#7a7470", shoes: "#2b2024" },
};
const K_CH = 1.1;
export const drawChar = (g, who, o = {}) => { const c = CASTX[who] || CASTX.cit1; if (c.rig) { g.save(); g.translate(300, 975); RIGS[c.rig](g, c, o); g.restore(); return; }   // creatures: their own rig
  g.save(); g.translate(300, o.pose === "sit" ? 790 : 975); g.scale(K_CH, K_CH);
  if (NEEDS_TURN(o) || c.pro || c.turn) { rickTurn(g, c, o); g.restore(); return; }   // pro details only exist in the turning rig
  rick(g, c, o);
  if (c.pin) { const by = (o.pose === "sit" ? -225 : -480) + 74; ell(g, 40, by, 10, 10, "#f0c040", 3); ell(g, 40, by, 4.5, 4.5, "#e0641a", 0); }
  g.restore(); };
