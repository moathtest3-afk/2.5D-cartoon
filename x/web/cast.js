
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
export const CASTX = {
  // street cast (burger)
  thief:  { kid: true, outfit: "stripe", hat: "cap", hatCol: "#2f7fe0", backpack: "#24a08c" },
  chef:   { outfit: "apron", top: "#3d8f5a", pants: "#3b3f52", hat: "chef", moustache: "#2b1f1c" },
  haji:   { outfit: "suit", top: "#6a5a8c", tie: "#e0a530", hat: "sidara", moustache: "#cfc8bd" },
  lady:   { outfit: "dress", top: "#e0457b", hairStyle: "long", hair: "#5a2f22" },
  builder: { outfit: "vest", top: "#ff8a1f", hat: "hardhat", hatCol: "#f5c02e", moustache: "#3a2a22" },
  teen:   { outfit: "hoodie", top: "#2aa7b8", hairStyle: "curly", hair: "#1e1714" },
  amer:   { outfit: "suit", top: "#1f2c4d", shirt: "#f6f3ee", tie: "#9b2335", hair: "#b9b6b0", shoes: "#16130f", pin: true },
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
};
const K_CH = 1.1;
export const drawChar = (g, who, o = {}) => { const c = CASTX[who] || CASTX.cit1; g.save(); g.translate(300, o.pose === "sit" ? 790 : 975); g.scale(K_CH, K_CH);
  if (NEEDS_TURN(o)) { rickTurn(g, c, o); g.restore(); return; }
  rick(g, c, o);
  if (c.pin) { const by = (o.pose === "sit" ? -225 : -480) + 74; ell(g, 40, by, 10, 10, "#f0c040", 3); ell(g, 40, by, 4.5, 4.5, "#e0641a", 0); }
  g.restore(); };
