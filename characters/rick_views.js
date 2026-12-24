
// ================= multi-view characters (front, 45, side, back 45, back and everything between) =================
// opts.view = degrees the character is turned: 0 front, 45 three-quarter, 90 side facing screen-right, 180 back, negative = facing left.
// The head is treated as a sphere and the body as a cylinder: the approved front drawing (face, beard, glasses, clothes) is wrapped
// round them column by column, and arms, legs and hats are placed in 3D. So one drawing gives every angle and the look never changes.
const _vc = []; const vCanvas = (i, w, h) => { const c = _vc[i] || (_vc[i] = document.createElement("canvas")); c.width = w; c.height = h; return c; };
const normA = (a) => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };
/** wrap a front drawing (centred on x = 0) round a vertical cylinder of radius R, turned by th. edge = what the hidden back shows: null nothing, or the angle whose column is repeated */
const wrapTurn = (g, i, R, y0, y1, th, draw, edge = null) => {
  const Q = 3, W = Math.ceil(2 * R), H = y1 - y0, c = vCanvas(i, W * Q, Math.ceil(H * Q)), k = c.getContext("2d"); k.setTransform(Q, 0, 0, Q, R * Q, -y0 * Q); draw(k);
  // remap on an integer pixel grid (no seams), then place the result once
  const d = vCanvas(i + 10, c.width, c.height), m = d.getContext("2d"), RQ = R * Q, lim = edge ?? Math.PI / 2; m.clearRect(0, 0, d.width, d.height);
  for (let x = 0; x < c.width; x++) { const u0 = Math.max(-1, (x - RQ) / RQ), u1 = Math.min(1, (x + 1 - RQ) / RQ); if (u0 >= 1) break; const a0 = normA(Math.asin(u0) - th), a1 = a0 + Math.asin(u1) - Math.asin(u0); let s0, s1;
    if (Math.abs(a0) >= lim || Math.abs(a1) >= lim) { if (edge == null) continue; s0 = Math.sin(lim) * Math.sign(a0); s1 = s0; } else { s0 = Math.sin(a0); s1 = Math.sin(a1); }
    m.drawImage(c, (s0 + 1) * RQ, 0, Math.max(1, (s1 - s0) * RQ), c.height, x, 0, 1, c.height); }
  g.drawImage(d, -R, y0, d.width / Q, d.height / Q);
};
/** visible part of a cap on the head sphere whose lower edge is at elevation(azimuth from the face), in degrees */
const headCap = (cx, cy, rx, ry, th, low) => { const p = [], E = (f, al) => f(Math.abs(normA(al - th)) / D2R) * D2R;
  for (let a = -90; a <= 90; a += 5) { const al = a * D2R, h = E(low, al); p.push([cx + rx * Math.sin(al) * Math.cos(h), cy - ry * Math.sin(h)]); }
  const hr = E(low, Math.PI / 2), hl = Math.PI - E(low, -Math.PI / 2); for (let i = 1; i < 24; i++) { const t = hr + (hl - hr) * i / 24; p.push([cx + rx * Math.cos(t), cy - ry * Math.sin(t)]); } return p; };
/** a band round the head (hair under a hat, the fringe of a bald head) from azimuth `from` to the nape; returns one polygon per visible side */
const headBand = (cx, cy, rx, ry, th, low, high, from) => { const runs = []; let cur = null; for (let a = -90; a <= 90; a += 3) { const al = a * D2R, z = Math.abs(normA(al - th)) / D2R; if (z < from) { cur = null; continue; } if (!cur) runs.push(cur = []); cur.push([al, low(z) * D2R, high(z) * D2R]); }
  const at = (al, h) => [cx + rx * Math.sin(al) * Math.cos(h), cy - ry * Math.sin(h)], side = (q, a, b) => Array.from({ length: 7 }, (_, i) => at(q, a + (b - a) * (i + 1) / 8));
  return runs.filter((q) => q.length > 1).map((q) => { const e = q[q.length - 1], o = q[0]; return [...q.map((v) => at(v[0], v[1])), ...side(e[0], e[1], e[2]), ...[...q].reverse().map((v) => at(v[0], v[2])), ...side(o[0], o[2], o[1])]; }); };
const lerpK = (K) => (a) => { for (let i = 0; i < K.length - 1; i++) if (a <= K[i + 1][0]) return K[i][1] + (K[i + 1][1] - K[i][1]) * (a - K[i][0]) / (K[i + 1][0] - K[i][0]); return K[K.length - 1][1]; };
const HAIRLINE = lerpK([[0, 45], [40, 43], [56, 32], [62, -4], [72, -8], [78, 14], [100, 14], [108, -16], [140, -38], [180, -44]]), LONGLINE = lerpK([[0, 45], [40, 43], [58, 28], [70, -30], [82, -62], [180, -66]]), CLOTHLINE = lerpK([[0, 46], [46, 40], [64, 4], [78, -50], [180, -62]]), NAPE = lerpK([[0, 60], [54, 44], [60, 2], [70, -4], [77, 16], [100, 16], [108, -14], [140, -36], [180, -42]]);
// cartoon cheat: in profile the face stays a bit towards us, so one eye and half the mouth always read
const FACETURN = lerpK([[0, 0], [30, 28], [60, 46], [90, 60], [115, 84], [140, 128], [180, 180]]);
// depth (towards where the character faces) of elbow and hand for every arm pose
const ARMZ = { hang: [4, 14], hip: [-26, 18], wave: [12, 20], up: [12, 22], point: [26, 40], hold: [42, 92], holdUp: [46, 84], staff: [34, 62], chin: [66, 96], mouth: [62, 98], cross: [56, 84], thumb: [34, 56] };
// ================= "pro" detail level (opt-in per cast member with pro: true) =================
const OUTFIT_BACK = {};
// signed hairline for the side-parted cut: parting at -33 degrees (screen-left in the front view), sideburns in front of the ears, tidy nape
const PARTLINE = lerpK([[-180, -42], [-150, -40], [-125, -30], [-108, -14], [-100, 10], [-84, 12], [-80, -5], [-72, -6], [-66, 10], [-56, 30], [-45, 43], [-41, 47], [-33, 66], [-25, 48], [-15, 47], [0, 46], [25, 45], [43, 42], [56, 30], [66, 10], [72, -6], [80, -5], [84, 12], [100, 10], [108, -14], [125, -30], [150, -40], [180, -42]]);
/** dress shoe: flat sole, heel block and toe that follow the turn (d = sin of the view: 0 seen from the front, +-1 in profile) */
const proShoe = (g, d, w, col) => { const a = Math.abs(d), sg = d < 0 ? -1 : 1, L = (17 + 6 * a) * w, B = 8.5 * w, ar = 4.4 * a * w, p = [];
  for (let i = 0; i <= 20; i++) { const f = Math.PI * (1 - i / 20), x = L * Math.cos(f), H = (17.5 - 5.5 * a * sg * x / L) * w; p.push([x, B - H * Math.pow(Math.sin(f), 0.72)]); }   // upper: tall at the heel, low at the toe
  const bot = [[L, B], [L * 0.02, B], [-L * 0.1, B - ar], [-L * 0.4, B - ar], [-L * 0.46, B], [-L, B]].map(([x, y]) => [sg * x, y]); if (sg < 0) bot.reverse();   // sole with the arch cut out in front of the heel
  const poly = [...p, ...bot]; P(g, poly); g.fillStyle = col; g.fill(); g.lineWidth = 2.5 * w; g.strokeStyle = col; g.lineJoin = "round"; g.stroke();
  clip(g, poly, () => { g.fillStyle = "#6a4c36"; g.fillRect(-L - 4, B - 3.4 * w, 2 * L + 8, 6 * w); g.fillStyle = "rgba(255,255,255,0.30)"; g.beginPath(); g.ellipse(sg * L * (0.2 + 0.3 * a), B - 11.5 * w, L * 0.3, 2.3 * w, -sg * 0.25 * a, 0, 7); g.fill(); }); };
/** shirt cuff + mitten hand with a thumb. pts = the arm curve, pref = screen direction the thumb likes */
const proHand = (g, pts, w, limb, pref, cuff, drawProp) => { const n = pts.length - 1, h = pts[n], q = pts[n - 2], th = Math.atan2(h[1] - q[1], h[0] - q[0]), dx = Math.cos(th), dy = Math.sin(th);
  if (cuff) { const a = [h[0] - dx * 22.5 * w, h[1] - dy * 22.5 * w], b = [h[0] - dx * 12.5 * w, h[1] - dy * 12.5 * w]; g.lineCap = "butt"; g.beginPath(); g.moveTo(a[0] - dx * 2, a[1] - dy * 2); g.lineTo(b[0] + dx * 2, b[1] + dy * 2); g.lineWidth = limb + 6.5; g.strokeStyle = FC; g.stroke(); g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.lineWidth = limb + 1.5; g.strokeStyle = cuff; g.stroke(); g.lineCap = "round"; }
  drawProp(); const side = (-dy * pref[0] + dx * pref[1]) < 0 ? -1 : 1;
  g.save(); g.translate(h[0], h[1]); g.rotate(th); g.fillStyle = FC; g.beginPath(); g.ellipse(2.5 * w, 0, 13.2 * w, 10.6 * w, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(3.5 * w, side * 9.6 * w, 7.4 * w, 4.9 * w, side * 0.55, 0, 7); g.fill();
  const GV = globalThis.GLV; if (GV) { g.fillStyle = GV.c || GV; g.beginPath(); g.ellipse(3 * w, 0, 12.2 * w, 9.6 * w, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(3.5 * w, side * 9.2 * w, 6.4 * w, 4.1 * w, side * 0.55, 0, 7); g.fill(); if (GV.band) { g.strokeStyle = GV.band; g.lineWidth = 3.4 * w; for (const q of [-4, 3, 10]) { g.beginPath(); g.moveTo(q * w, -8.4 * w); g.lineTo((q + 2) * w, 8.4 * w); g.stroke(); } } }   // كفوف ملونة أو لفّاف
  g.restore(); };
const FOUTA = lerpK([[0, 36], [40, 31], [56, 8], [68, -44], [180, -62]]);   // lower edge of the scarf worn under a veil
const VISOR = { cap: [0.92, 1.6, 60, -70, 8], flatcap: [0.88, 1.3, 62, -68, 6], pilot: [0.86, 1.3, 62, -44, 12], gendarme: [0.82, 1.26, 60, -52, 12] };
const DOME = { cap: "#d9433a", flatcap: "#6b5a48" };

/** hijab / shmagh / ghutra: one tidy draped shape that turns with the head (0,0 = head centre) */
const drawHeadCloth = (g, o, th, checks) => {
  const veil = o.hat === "veil", c = o.hatCol ?? "#fbfaf6", sn = Math.sin(th), cs = Math.cos(th), back = cs < -0.25;
  const k = 1 - 0.07 * Math.abs(sn), R = 117 * k, lean = -sn * 7;                       // the drape trails a little behind the face
  const L = lean, side = (q) => [...qc([q * R, 0], [q * R * 0.99 + L, 40], [q * R * 0.9 + L, 68]), ...qc([q * R * 0.9 + L, 68], [q * R * 0.95 + L, 104], [q * R * 1.14 + L, 128]), ...qc([q * R * 1.14 + L, 128], [q * R * 1.2 + L, 148], [q * R * 0.9 + L, 154])];
  const top = [...qc([-R, 0], [-R, -118], [0, -119]), ...qc([0, -119], [R, -118], [R, 0])];
  const outer = [[-R, 0], ...top, ...side(1), ...qc([R * 0.9 + L, 154], [R * 0.45 + L, 164], [L, 180]), ...qc([L, 180], [-R * 0.45 + L, 164], [-R * 0.9 + L, 154]), ...side(-1).reverse(), [-R, 0]];
  const mid = sn * 62, half = 88 * (0.46 + 0.54 * Math.max(cs, 0)), xl = Math.max(-92, mid - half), xr = Math.min(96, mid + half), xm = (xl + xr) / 2;
  const open = !back && veil ? [[xl, 4], ...qc([xl, 4], [xl, -76], [xm, -74]), ...qc([xm, -74], [xr, -76], [xr, 4]), ...qc([xr, 4], [xr, 86], [xm, 89]), ...qc([xm, 89], [xl, 86], [xl, 4])] : null;
  // shmagh / ghutra: dome + two hanging flaps, the front stays open under the chin
  // pure side view: nothing hangs in front of the face, only the back drape
  const pure = !back && Math.abs(sn) > 0.88, noR = pure && sn > 0, noL = pure && sn < 0;
  const xR = Math.max(xr - 6, 40) + L, xL = Math.min(xl + 6, -40) + L;
  const flapR = noR ? [...qc([R, 0], [R - 1, -12], [xr, -14])]
    : [...qc([R, 0], [R * 1.02 + L, 74], [R * 1.12 + L, 140]), ...qc([R * 1.12 + L, 140], [R * 0.86 + L, 160], [xR, 150]), ...(back ? [] : qc([xR, 150], [xr + 8, 80], [xr, -14]))];
  const mouth = back ? qc([xR, 150], [L, 184], [xL, 150]) : [...qc([xr, -14], [xr - 4, -62], [xm, -63]), ...qc([xm, -63], [xl + 4, -62], [xl, -14])];
  const flapL = noL ? [...qc([xl, -14], [-R + 1, -12], [-R, 0])]
    : [...(back ? [] : qc([xl, -14], [xl - 8, 80], [xL, 150])), ...qc([xL, 150], [-R * 0.86 + L, 160], [-R * 1.12 + L, 140]), ...qc([-R * 1.12 + L, 140], [-R * 1.02 + L, 74], [-R, 0])];
  const flaps = [[-R, 0], ...top, ...flapR, ...mouth, ...flapL];
  const shape = veil ? outer : flaps;
  g.save();
  if (open) { g.beginPath(); g.rect(-400, -400, 800, 800); open.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.clip("evenodd"); }
  softShade(g, shape, 0, -10, 165, c, mulc(c, 0.78));
  if (o.hatPat) clip(g, shape, () => checks(o.hatPat, th * 100));
  const fold = mulc(c, 0.68);
  if (back) for (const d of [-0.45, 0, 0.45]) line(g, qc([R * d * 0.7, 34], [R * d, 92], [R * d * 1.1 + lean, 142]), 3.5, fold);
  else if (veil) { line(g, qc([xl - 12, 40], [xm - 20, 138], [xr + 26, 112]), 4, fold); line(g, qc([xl - 2, 96], [xm, 152], [xr + 12, 138]), 3, fold); }
  else { if (!noL) line(g, qc([xl - 16, -10], [xl - 26, 70], [xl - 20 + lean, 136]), 3.5, fold); if (!noR) line(g, qc([xr + 16, -10], [xr + 26, 70], [xr + 20 + lean, 136]), 3.5, fold); }
  g.restore();
  inkRing(g, shape, 10, 0.2, Math.PI * 0.5, FC);
  if (open) { line(g, [...open, open[0]], 17, o.under ?? mulc(c, 1.16)); line(g, [...open, open[0]], 6, FC); if (o.under) line(g, open.map(([x, y]) => [xm + (x - xm) * 1.11, 6 + (y - 6) * 1.11]).concat([[xm + (open[0][0] - xm) * 1.11, 6 + (open[0][1] - 6) * 1.11]]), 3, FC); }
  if (!veil) for (const d of [0, 15]) line(g, qc([-R * 0.9, -70 + d], [sn * 8, -103 + d + (back ? 34 : 0)], [R * 0.9, -70 + d]), 10, "#1d1a1c");
};
const rickTurnBody = (g, o, opts = {}) => {
  const { pose = "stand", expr = "neutral", look = 0, L = "hang", R = "hang", propL = null, propR = null, headTilt = 0, weight = 1, view = 0, run = 0 } = opts;
  const th = normA(view * D2R), sn = Math.sin(th), cs = Math.cos(th), thF = Math.sign(th) * FACETURN(Math.abs(th) / D2R) * D2R, kid = !!o.kid, BW0 = kid ? 62 : 66, BW = BW0 * (1 - 0.10 * Math.abs(sn)), GOWN = o.gown ?? 0, BH = (kid ? 170 : 225) + GOWN, LL = (kid ? 175 : 255) - GOWN;
  const bodyBot = pose === "sit" ? 0 : -LL, bodyTop = bodyBot - BH, hcy = bodyTop - 62, hcx = 9 * sn, limb = 11.5 * weight, X = (x, z) => x * cs + z * sn, Z = (x, z) => z * cs - x * sn;
  const b = { cx: 0, x0: -BW0, x1: BW0, y0: bodyTop, y1: bodyBot, w: 2 * BW0, h: BH }, wk = opts.walk;
  // ----- legs: real steps along the walking direction -----
  const legs = [-1, 1].map((s) => { const hx = s * 21; let kn, ft, toe = 0;
    if (pose === "sit") { kn = [s * 28, bodyBot + 2, 78]; ft = [s * 30, bodyBot + LL * 0.62, 84]; }
    else if (wk == null) { kn = [s * 25, bodyBot + LL * 0.5, 5]; ft = [s * 25, -6, -s * 11]; }
    else { const p = 2 * Math.PI * (wk + (s > 0 ? 0.5 : 0)), sw = Math.max(0, Math.sin(p)), st = 46 + 46 * run, lift = (26 + 52 * run) * sw; const fz = -st * Math.cos(p); ft = [s * 22, -6 - lift, fz]; kn = [s * 24, bodyBot + LL * 0.5 - lift * 0.5, fz * 0.42 + 12 + (20 + 34 * run) * sw]; toe = sw * (Math.cos(p) > 0 ? 1 : -0.4) * (0.5 + 0.5 * run); }
    return { s, hx, kn, ft, toe, d: Z(hx, 0) + Z(kn[0], kn[2]) * 0.2 }; }).sort((p, q) => p.d - q.d);
  const drawLeg = ({ hx, kn, ft, s, toe }) => { const h = [X(hx, 0), bodyBot - 10], k = [X(kn[0], kn[2]), kn[1]], f = [X(ft[0], ft[2]), ft[1]]; limbStroke(g, qc(h, [1.8 * k[0] - 0.4 * (h[0] + f[0]), 1.8 * k[1] - 0.4 * (h[1] + f[1])], f, 12), limb, limb * 0.92, FC);
    const len = 12 * s * cs + 13 * sn; g.save(); g.translate(f[0] + len, f[1] + 1); g.rotate(toe * sn * 0.9); if (o.pro) proShoe(g, sn + 0.22 * s * cs, weight, o.shoes ?? FC); else ell(g, 0, 0, (17 + 5 * Math.abs(sn)) * weight, 9.5 * weight, o.shoes ?? FC, 0); g.restore(); };
  const ONLY = opts.only; if (ONLY !== "head") legs.forEach(drawLeg);   // only: "head" | "body" splits the drawing in two cards (a long neck runs between them)
  // ----- arms in 3D -----
  const sh = (s) => [s * (BW0 - 8), bodyTop + 52], ARM = {
    hang: (s) => [sh(s), [s * (BW0 + 16), bodyTop + 120], [s * (BW0 + 12), bodyTop + 190]], hip: (s) => [sh(s), [s * (BW0 + 50), bodyTop + 110], [s * (BW0 - 2), bodyTop + 150]], wave: (s) => [sh(s), [s * (BW0 + 52), bodyTop + 20], [s * (BW0 + 62), bodyTop - 70]],
    up: (s) => [sh(s), [s * (BW0 + 40), bodyTop - 20], [s * (BW0 + 34), bodyTop - 110]], point: (s) => [sh(s), [s * (BW0 + 60), bodyTop + 50], [s * (BW0 + 120), bodyTop + 34]], hold: (s) => [sh(s), [s * (BW0 + 26), bodyTop + 130], [s * (BW0 - 30), bodyTop + 118]],
    holdUp: (s) => [sh(s), [s * (BW0 + 40), bodyTop + 120], [s * (BW0 + 34), bodyTop + 50]], staff: (s) => [sh(s), [s * (BW0 + 30), bodyTop + 120], [s * (BW0 + 34), bodyTop + 96]], chin: (s) => [sh(s), [s * (BW0 + 20), bodyTop + 110], [s * 20, hcy + 92]],
    mouth: (s) => [sh(s), [s * (BW0 + 34), bodyTop + 90], [s * 44, hcy + 56]], cross: (s) => [sh(s), [s * (BW0 + 10), bodyTop + 110], [-s * 26, bodyTop + 96]], thumb: (s) => [sh(s), [s * (BW0 + 44), bodyTop + 80], [s * (BW0 + 70), bodyTop + 34]] };
  const pts3 = (s, p) => {
    if (p === "fwd") return [[...sh(s), 0], [s * (BW0 - 2), bodyTop + 66, 62], [s * (BW0 - 14), bodyTop + 44, 140]];                                  // arm straight ahead: reach, point, push
    if (p === "swing") { const a = wk == null ? 0 : -Math.cos(2 * Math.PI * (wk + (s > 0 ? 0.5 : 0))) * -1, A = 52 + 44 * run; return [[...sh(s), 0], [s * (BW0 + 10), bodyTop + 112 - 8 * run, a * A * 0.5 - 26 * run], [s * (BW0 + 4), bodyTop + 172 - 62 * run - 16 * Math.abs(a), a * A + 16 * run]]; } // opposite to the leg
    const q = (ARM[p] ?? ARM.hang)(s), z = ARMZ[p] ?? ARMZ.hang; return [[...q[0], 0], [...q[1], z[0]], [...q[2], z[1]]]; };
  const arm3 = (s, p) => { if (p && typeof p === "object") { const A = pts3(s, p.a), B = pts3(s, p.b); return A.map((v, i) => v.map((x, j) => x + (B[i][j] - x) * p.t)); } return pts3(s, p); };
  const pname = (p) => (p && typeof p === "object" ? (p.t < 0.5 ? p.a : p.b) : p);
  const arms = [[-1, L, propL], [1, R, propR]].map(([s, p, pr]) => { const q = arm3(s, p), v = q.map(([x, y, z]) => [X(x, z), y]); return { s, p, pr, q, v, d: Z(q[1][0], q[1][2]) * 0.5 + Z(q[2][0], q[2][2]) * 0.5 }; }).filter(() => ONLY !== "head");
  const drawArm = ({ s, p, pr, q, v }) => { const ap = qc(v[0], v[1], v[2], 10); limbStroke(g, ap, limb, limb * 0.9); const [hx, hy] = v[2], dp = () => { if (pr && PROPS[pr] && pr !== "pipe") PROPS[pr](g, hx, hy); };
    if (o.pro) proHand(g, ap, weight, limb, [sn - s * cs * 0.7, -0.15], o.cuff === false ? null : (o.cuff ?? o.shirt ?? "#f6f3ee"), dp); else { dp(); const GV = globalThis.GLV; if (GV) { ell(g, hx, hy, 17 * weight, 17 * weight, GV.c || GV, 5 * weight); if (GV.band) for (const q of [-7, 0, 7]) line(g, [[hx - 9, hy + q - 3], [hx + 9, hy + q + 3]], 3, GV.band); } else ell(g, hx, hy, 10.5 * weight, 10.5 * weight, FC, 0); }
    const n = pname(p); if (n === "point") line(g, [[hx, hy], [hx + X(s * 22, 8), hy - 3]], 7, FC); if (n === "fwd") line(g, [[hx, hy], [hx + X(0, 22), hy - 3]], 7, FC); if (n === "thumb") line(g, [[hx, hy], [hx + s * 4 * cs, hy - 22]], 7, FC); };
  const pack = () => { const px = X(0, -46), w = Math.hypot((BW0 + 20) * cs, 44 * sn); const q = sup(px, bodyTop + BH * 0.42, w, BH * 0.4, 3, 3); softShade(g, q, px, bodyTop + BH * 0.4, w * 1.4, o.backpack, mulc(o.backpack, 0.72)); inkRing(g, q, 9 * weight, 0.3, Math.PI * 0.5, FC);
    if (cs < -0.2) { const p2 = sup(px, bodyTop + BH * 0.56, w * 0.62, BH * 0.17, 4, 4); P(g, p2); fillLine(g, mulc(o.backpack, 0.88), 4, FC); line(g, qc([px - 14, bodyTop + BH * 0.04], [px, bodyTop - 12], [px + 14, bodyTop + BH * 0.04]), 5, FC); } };
  if (o.backpack && cs >= -0.2 && ONLY !== "head") pack();
  arms.filter((a) => a.d < -4).sort((a, c) => a.d - c.d).forEach(drawArm);
  // ----- body -----
  if (ONLY !== "head") { const bcy = (bodyTop + bodyBot) / 2, pill = sup(0, bcy, BW, BH / 2, 2.2, 2.5).map(([x, y]) => [x * (1 + 0.13 * (y - bcy) / (BH / 2)), y]), WB = BW * 1.14;
  g.save(); P(g, pill); g.clip(); wrapTurn(g, 0, WB, bodyTop - 8, bodyBot + 8, th, (k) => { k.save(); k.beginPath(); k.rect(-WB, bodyTop - 8, 2 * WB, BH + 16); k.clip(); OUTFIT[o.outfit ?? "tee"](k, b, o); if (o.pin && !o.pro) { ell(k, 40, bodyTop + 74, 10, 10, "#f0c040", 3); ell(k, 40, bodyTop + 74, 4.5, 4.5, "#e0641a", 0); } k.restore(); }, 76 * D2R);
  if ((o.pro || o.backDraw) && OUTFIT_BACK[o.outfit] && cs < 0.86) wrapTurn(g, 4, WB, bodyTop - 8, bodyBot + 8, normA(th + Math.PI), (k) => { k.save(); k.beginPath(); k.rect(-WB, bodyTop - 8, 2 * WB, BH + 16); k.clip(); OUTFIT_BACK[o.outfit](k, b, o); k.restore(); });
  const shg = g.createLinearGradient(-BW, 0, BW, 0); shg.addColorStop(0, "rgba(255,255,255,0.20)"); shg.addColorStop(0.55, "rgba(0,0,0,0)"); shg.addColorStop(1, "rgba(30,15,40,0.22)"); g.fillStyle = shg; g.fillRect(-BW - 14, bodyTop - 10, 2 * BW + 28, BH + 20);
  const bg = g.createLinearGradient(0, bodyTop + BH * 0.5, 0, bodyBot); bg.addColorStop(0, "rgba(20,10,35,0)"); bg.addColorStop(1, "rgba(20,10,35,0.30)"); g.fillStyle = bg; g.fillRect(-BW - 14, bodyTop - 10, 2 * BW + 28, BH + 20);
  g.fillStyle = "rgba(255,255,255,0.34)"; g.beginPath(); g.ellipse(-BW * 0.46, bodyTop + BH * 0.3, BW * 0.13, BH * 0.22, 0.1, 0, 7); g.fill(); g.restore();
  inkRing(g, pill, 11 * weight, 0.35, Math.PI * 0.5, FC);
  if (false && o.pro && o.tie && OUTFIT_BACK[o.outfit] && Math.abs(sn) > 0.8 && cs > -0.4) { const f = sn < 0 ? -1 : 1, am = Math.min(1, (Math.abs(sn) - 0.8) / 0.14) * Math.min(1, (cs + 0.4) / 0.3), hw = (y) => { const t = (y - bcy) / (BH / 2); return BW * Math.pow(1 - Math.pow(Math.abs(t), t < 0 ? 2.2 : 2.5), 1 / (t < 0 ? 2.2 : 2.5)) * (1 + 0.13 * t); }, ys = Array.from({ length: 13 }, (_, i) => bodyTop + 44 + i * 4.6);
    const tp = [...ys.map((y, i) => [f * (hw(y) + (1.5 + 5.5 * Math.sin(Math.PI * Math.pow(i / 12, 0.6))) * am), y]), ...[...ys].reverse().map((y) => [f * (hw(y) - 4), y])]; P(g, tp); fillLine(g, o.tie, 3 * weight, FC); }   // the tie stands proud of the chest, so the profile still says "suit and tie"
  if (o.backpack && cs < -0.2) pack(); }
  const front = arms.filter((a) => a.d >= -4).sort((a, c) => a.d - c.d), atFace = (a) => ["chin", "mouth"].includes(pname(a.p)) || a.v[2][1] < bodyTop + 6; front.filter((a) => !atFace(a)).forEach(drawArm);
  // ----- head ----- (opts.headView turns the head on its own: a look over the shoulder)
  const _hth = opts.headView ? normA((view + opts.headView) * D2R) : th;
  if (ONLY !== "body") { const NK = opts.neck || 0, NB = opts.neckBend || 0; g.save();
  if (NK > 2) { const y0 = bodyTop + 26, y1 = hcy - NK + 60, xx = (t) => hcx * t + NB * t * t * (3 - 2 * t) + (opts.neckWave || 0) * Math.sin(t * Math.PI * 2), w = 25 - Math.min(5, NK / 160), N = 40, Lp = [], Rp = []; for (let i = 0; i <= N; i++) { const t = i / N, y = y0 + (y1 - y0) * t, ww = w + 7 * Math.pow(1 - t, 6) + 5 * Math.pow(t, 8); Lp.push([xx(t) - ww, y]); Rp.push([xx(t) + ww, y]); }
    const q = [...Lp, ...Rp.reverse()]; P(g, q); g.fillStyle = HEAD; g.fill(); clip(g, q, () => { for (let i = 0; i < N; i++) { const t = i / N, y = y0 + (y1 - y0) * t; g.fillStyle = "rgba(150,158,184,0.42)"; g.fillRect(xx(t) + w * 0.25, y + (y1 - y0) / N - 1, w * 1.4, Math.abs(y1 - y0) / N + 2); } for (let y = y0 - 34; y > y1 + 30; y -= 46) { const t = (y - y0) / (y1 - y0), x = xx(t); line(g, qc([x - w * 0.62, y - 4], [x, y + 6], [x + w * 0.62, y - 4]), 3.2, "#a9afc2"); } });
    line(g, Lp, 10 * weight, FC); line(g, Rp, 10 * weight, FC); if (cs > -0.2 && o.outfit === "zero") line(g, qc([-34, bodyTop + 16], [0, bodyTop + 38], [34, bodyTop + 16]), 13, mulc(o.top ?? "#ff7a1a", 0.72)); g.translate(NB, -NK); }
  { const th = _hth, sn = Math.sin(th), cs = Math.cos(th), thF = Math.sign(th) * FACETURN(Math.abs(th) / D2R) * D2R, X = (x, z) => x * cs + z * sn, Z = (x, z) => z * cs - x * sn;
  g.save(); if (headTilt) { g.translate(hcx, hcy + 90); g.rotate(headTilt * D2R); g.translate(-hcx, -(hcy + 90)); } g.translate(hcx, hcy);
  const hs = o.hairStyle, hat = o.hat, hair = o.hair, back = cs < -0.2, hc = hair ?? (hs === "curly" ? "#1e1714" : hs === "long" ? "#6b4226" : "#3a2a22");
  const CLOTH = hat === "ghutra" || hat === "shmagh" || hat === "veil", checks = (col, off) => { g.save(); g.lineWidth = 3.2; g.strokeStyle = col; g.beginPath(); for (let k = -720; k <= 720; k += 18) { const c = k + off; g.moveTo(c - 240, -240); g.lineTo(c + 240, 240); g.moveTo(c + 240, -240); g.lineTo(c - 240, 240); } g.stroke(); g.restore(); };
  const puffs = (n, rad, r) => { for (let i = 0; i < n; i++) { const a = (150 + i * 22) * D2R; ell(g, Math.cos(a) * rad, -10 + Math.sin(a) * rad * 0.93, r, r, hc, 3.5); } };
  const longBack = () => { const pt = sup(X(0, -22), 40, 110 - 10 * Math.abs(sn), 128, 2.2, 3); softShade(g, pt, 0, 0, 130, hc, mulc(hc, 0.7)); inkRing(g, pt, 8, 0.3, Math.PI * 0.5, FC); if (back) for (const d of [-46, -14, 18, 50]) line(g, qc([d * 0.8, 20], [d, 90], [d * 1.05, 150]), 3, mulc(hc, 0.62)); };
  const clothBack = () => { const c = o.hatCol ?? "#fbfaf6", w = Math.hypot(112 * cs, 86 * sn), px = X(0, -34), pt = [[px - w * 0.95, -30], ...qc([px - w * 0.95, -30], [px - w * 1.25, 90], [px - w * 1.08, 172]), [px, 158], ...qc([px + w * 1.08, 172], [px + w * 1.25, 90], [px + w * 0.95, -30])]; softShade(g, pt, px, 40, 150, c, mulc(c, 0.8)); if (o.hatPat) clip(g, pt, () => checks(o.hatPat, th * 100)); inkRing(g, pt, 9, 0.3, Math.PI * 0.5, FC); if (back) for (const d of [-0.5, 0, 0.5]) line(g, qc([px + w * d * 0.8, 40], [px + w * d, 100], [px + w * d * 1.05, 150]), 3, mulc(c, 0.72)); };
  const behind = () => { if (hs === "long" && !["hardhat", "pilot"].includes(hat)) longBack(); if (hs === "ghutraBack" && !CLOTH) clothBack(); if (hs === "curly") puffs(12, 108, 35); if (hs === "bun") ell(g, X(10, -50), -108, 40, 34, hc); if (hs === "pigtails") for (const s of [-1, 1]) { ell(g, X(s * 118, 0), 6, 30, 46, hc, LW, s * cs * -0.4); ell(g, X(s * 96, 0), -30, 9, 9, "#e2453c", 3); } };
  const beard = () => { const bc = o.beard ?? o.chinWrap, cw = !o.beard, w = Math.hypot(cs, 0.66 * sn), bx = X(0, cw ? 30 : 46), top = 62, Bp = (pt) => pt.map(([x, y]) => [bx + x * w, y]), bp = cw ? Bp([[-86, 42], ...qc([-86, 42], [-98, 120], [0, 132]), ...qc([0, 132], [98, 120], [86, 42]), ...qc([86, 42], [0, 116], [-86, 42])]) : Bp([[-72, top - 18], ...qc([-72, top - 18], [-92, top + 70], [-40, top + 104]), ...qc([-40, top + 104], [-20, top + 92], [0, top + 118]), ...qc([0, top + 118], [20, top + 92], [40, top + 104]), ...qc([40, top + 104], [92, top + 70], [72, top - 18]), ...qc([72, top - 18], [0, top + 20], [-72, top - 18])]);
    softShade(g, bp, bx, top + 40, 90, bc, mulc(bc, 0.82)); inkRing(g, bp, 9 * weight, 0.3, Math.PI * 0.5, FC); if (!cw) for (const dx of [-36, -12, 12, 36]) line(g, Bp(qc([dx, top + 34], [dx * 1.15, top + 62], [dx * 0.9, top + 88])), 3, mulc(bc, 0.78)); };
  if ((o.beard || (o.chinWrap && hat !== "veil")) && cs <= -0.45 && cs > -0.85) beard();
  if (!back) behind(); if (o.braid && Z(90, 36) <= -18) { const n = 7; for (let i = n - 1; i >= 0; i--) { const t = i / (n - 1); ell(g, X(96 - 14 * t, 26 + 20 * t) + (i % 2 ? 4 : -4), 34 + 124 * t, 17 - 5 * t, 14, i % 2 ? o.braid : mulc(o.braid, 1.12), 5); } }
  // spiky hair: real locks on the head sphere, standing up in every direction, so any angle agrees. [azimuth, elevation, length, half width, tip azimuth, tip elevation]
  const SPK = o.spikes ? [[0, 84, 74, 30, -30, 78], [60, 70, 78, 29, 62, 66], [-62, 70, 76, 29, -70, 62], [180, 70, 74, 30, 176, 58], [118, 62, 72, 28, 112, 46], [-122, 62, 74, 28, -116, 44], [24, 60, 66, 25, 34, 76], [-26, 60, 68, 25, -34, 72],
    [92, 40, 66, 26, 92, 30], [-92, 40, 66, 26, -94, 28], [150, 36, 66, 28, 146, 18], [-150, 36, 68, 28, -148, 20], [180, 24, 62, 28, 184, 2], [126, 14, 54, 24, 122, -4], [-126, 14, 54, 24, -124, -6], [162, -4, 46, 24, 160, -26], [-162, -4, 48, 24, -164, -28],
    [-38, 47, 44, 20, -46, 14], [-14, 50, 40, 19, -22, 12], [12, 50, 44, 20, 22, 14], [38, 47, 40, 19, 50, 18]].map(([a, e, L, w, a2, e2], i) => { const D3 = (A, E) => { const q = A * D2R + th, r = E * D2R; return [Math.cos(r) * Math.sin(q), Math.sin(r), Math.cos(r) * Math.cos(q)]; }, b = D3(a, e), t = D3(a2, e2), B = [b[0] * 94, -4 - b[1] * 90], T = [B[0] + t[0] * L, B[1] - t[1] * L], z = b[2] * 94 + t[2] * L * 0.4, dx = T[0] - B[0], dy = T[1] - B[1], l = Math.hypot(dx, dy) || 1, k = Math.max(0.55, Math.min(1, l / L + 0.2)), nx = -dy / l * w * k, ny = dx / l * w * k, sg = i % 2 ? 1 : -1;
      const P0 = [B[0] + nx - dx * 0.12, B[1] + ny - dy * 0.12], P1 = [B[0] - nx - dx * 0.12, B[1] - ny - dy * 0.12]; return { z, l, p: [...qc(P0, [B[0] + nx * 0.62 + dx * 0.5 + sg * nx * 0.16, B[1] + ny * 0.62 + dy * 0.5 + sg * ny * 0.16], T, 9), ...qc(T, [B[0] - nx * 0.62 + dx * 0.5 + sg * nx * 0.16, B[1] - ny * 0.62 + dy * 0.5 + sg * ny * 0.16], P1, 9)], c: qc([B[0] + dx * 0.12 - nx * 0.25, B[1] + dy * 0.12 - ny * 0.25], [B[0] + dx * 0.45 - nx * 0.22, B[1] + dy * 0.45 - ny * 0.22], [B[0] + dx * 0.78, B[1] + dy * 0.78], 7) }; }).sort((p, q) => p.z - q.z) : null;
  const spikes = (q) => { g.lineJoin = "round"; for (const k of q) { P(g, k.p); g.lineWidth = 15; g.strokeStyle = FC; g.stroke(); } for (const k of q) { P(g, k.p); g.fillStyle = hc; g.fill(); } g.save(); g.globalAlpha = 0.9; for (const k of q) if (k.l > 24) line(g, k.c, 5, mulc(hc, 1.75)); g.restore(); };
  if (SPK) spikes(SPK.filter((k) => k.z < 8));
  const hp = sup(0, 0, 102 - 3 * Math.abs(sn), 95, 2.05, 2.25, 80); softShade(g, hp, 0, 0, 100, HEAD, "#bfc4d2"); inkRing(g, hp, 14 * weight, 0.35, Math.PI * 0.5, FC);
  // ear (only when turned) so the side reads at a glance
  for (const s of [-1, 1]) { const ez = Z(s * 100, -4); if (ez > 22) { const ex = X(s * 97, -4), w = 11 * Math.min(1, ez / 80); if (o.pro) { const f = sn < 0 ? -1 : 1, we = 15 * Math.min(1, ez / 70), x0 = ex + f * we * 0.45, arc = Array.from({ length: 15 }, (_, i) => { const t = (-90 + i * 180 / 14) * D2R; return [x0 - f * we * Math.cos(t) * (1 - 0.18 * Math.sin(t)), 4 + 15.5 * Math.sin(t)]; });
      P(g, arc); g.fillStyle = "#ece4d9"; g.fill(); line(g, arc, 5, FC); line(g, arc.slice(4, 11).map(([x, y]) => [x0 + (x - x0) * 0.5, 4 + (y - 4) * 0.55]), 2.6, "#a3968b"); }
    else { ell(g, ex, 8, w, 17, HEAD, 5); line(g, qc([ex - w * 0.2, 0], [ex + w * 0.5, 8], [ex - w * 0.2, 15]), 3, FC);  } } }
  if ((o.beard || (o.chinWrap && hat !== "veil")) && cs > -0.45) beard();
  if (cs > -0.8) {
    g.save(); P(g, sup(0, 0, 101, 97, 2.05, 2.25, 60)); g.clip(); wrapTurn(g, 2, 101, -110, 130, thF, (k) => { k.save(); k.translate(0, -8); k.scale(1.2, 1.2); k.translate(0, 8); face(k, 0, 0, expr, look, { blink: opts.blink, talk: opts.talk, moustache: o.moustache, mst: o.mst, goatee: o.goatee, browCol: o.browCol ?? (o.beard && hs === "bald" ? "#9a958c" : LINE), taper: !!o.pro }); k.restore();
      if (o.glasses === "goggles") { line(k, [[-100, 6], [100, 6]], 9, "#3b3f52"); for (const s of [-1, 1]) ell(k, s * 30, 10, 22, 20, "rgba(190,232,255,0.55)", 5); } else if (o.glasses === "aviator") { for (const s of [-1, 1]) { P(k, [[s * 6, -4], [s * 54, -6], [s * 50, 20], [s * 30, 28], [s * 10, 16]]); fillLine(k, "#2a2f3a", 3.5); } } else if (o.glasses === "round") { for (const s of [-1, 1]) ell(k, s * 30, 10, 20, 18, "rgba(255,255,255,0.25)", 4); }
      if (o.loupe) { line(k, qc([-101, -30], [0, -66], [101, -30]), 9, "#5a3b2a"); ell(k, 34, -50, 23, 21, "#c99a3a", 4.5); ell(k, 34, -50, 14, 13, "#bfe3ee", 3); ell(k, 29, -55, 4.5, 3.5, "#ffffff", 0); }   // watchmaker's loupe pushed up on the forehead
      if (o.eyepatch) { line(k, [[-92, -46], [92, 6]], 6, "#1c181d"); P(k, sup(34, -6, 25, 27, 2.6, 2.2)); k.fillStyle = "#1c181d"; k.fill(); line(k, qc([20, -18], [32, -26], [44, -20]), 3, "rgba(255,255,255,.4)"); }
      if (o.monocle) { ell(k, 30, 8, 24, 23, "rgba(205,232,240,0.35)", 5.5); ell(k, 30, 8, 21, 20, null, 2.4); line(k, qc([50, 20], [66, 60], [54, 100]), 2.8, "#d9a93c"); line(k, [[20, -2], [28, -8]], 3, "#ffffff"); }
      if (o.sleepmask) { line(k, qc([-101, -38], [0, -74], [101, -38]), 7, "#2f3a5c"); const q = [...qc([-52, -56], [0, -92], [52, -56]), ...qc([52, -56], [54, -30], [26, -30]), ...qc([26, -30], [8, -32], [0, -46]), ...qc([0, -46], [-8, -32], [-26, -30]), ...qc([-26, -30], [-54, -30], [-52, -56])]; P(k, q); fillLine(k, "#5b6ea6", 4.5, FC); for (const s of [-1, 1]) line(k, qc([s * 14, -52], [s * 26, -42], [s * 38, -54]), 3, "#dfe6f7"); }
      if (o.lashes) for (const s of [-1, 1]) for (const [dx, dy, ex, ey] of [[15, -9, 26, -17], [18, -3, 30, -7]]) line(k, [[s * (32 + dx), -8 + dy], [s * (32 + ex), -8 + ey]], 4.4, FC);
      if (o.smear) { for (const [x, y, w, r] of [[58, 34, 20, -0.5], [64, 46, 12, -0.5]]) ell(k, x, y, w, 5, "rgba(38,32,40,0.78)", 0, r); }   // a smear of clock oil on the cheek
      if (o.glasses) { line(k, [[-10, 6], [10, 6]], 4, FC); for (const s of [-1, 1]) line(k, [[s * 50, 4], [s * 99, 2]], 5, FC); } }); g.restore();
    g.save(); if (o.beard) { g.beginPath(); g.rect(-130, -130, 260, 172); g.clip(); } inkRing(g, hp, 14 * weight, 0.35, Math.PI * 0.5, FC); g.restore(); } // the outline stays whole over a wrapped mouth
  // ----- hair and hats -----
  // side-parted hair with volume: signed hairline, a quiff that travels round the silhouette, strands swept from the parting (all placed on the head sphere, so every angle agrees)
  const partedHair = () => { const RX = 106, RY = 103, CY = -2, low = (al) => PARTLINE(normA(al - th) / D2R) * D2R, p = [];
    const dir = (A, E) => { const a = A * D2R + th, e = E * D2R; return [Math.cos(e) * Math.sin(a), Math.sin(e), Math.cos(e) * Math.cos(a)]; };
    for (let a = -90; a <= 90; a += 2) { const al = a * D2R, h = low(al), kr = 1 - 0.04 * Math.pow(Math.abs(a) / 90, 8); p.push([RX * kr * Math.sin(al) * Math.cos(h), CY - RY * kr * Math.sin(h)]); }   // tucked in at the rim so no tick pokes out of the head outline
    const q = dir(-6, 60), sf = Math.hypot(q[0], q[1]), tb = Math.atan2(q[1], q[0]), hr = low(Math.PI / 2), hl = Math.PI - low(-Math.PI / 2);
    for (let i = 1; i < 48; i++) { const t = hr + (hl - hr) * i / 48, dt = normA(t - tb), e = Math.min(1, (t - hr) / 0.32, (hl - t) / 0.32), ee = e * e * (3 - 2 * e), k = 0.96 + ee * (0.04 + 0.06 * Math.max(0, Math.sin(t)) + 0.07 * sf ** 3 * Math.exp(-dt * dt / 0.2)); p.push([RX * k * Math.cos(t), CY - RY * k * Math.sin(t)]); }
    softShade(g, p, 0, -50, 120, hc, mulc(hc, 0.7));
    // a strand is a path on the head sphere from (azimuth, elevation) to another, drawn between s0 and s1 only where it faces the camera
    const strand = (A0, E0, A1, E1, w, c, pw = 1.6, s0 = 0, s1 = 1) => { let on = false; g.lineWidth = w; g.strokeStyle = c; g.lineCap = "round"; g.lineJoin = "round"; g.beginPath(); for (let i = 0; i <= 18; i++) { const s = s0 + (s1 - s0) * i / 18, d = dir(A0 + (A1 - A0) * s, E0 + (E1 - E0) * Math.pow(s, pw)); if (d[2] > 0.06) { const x = RX * d[0], y = CY - RY * d[1]; if (on) g.lineTo(x, y); else g.moveTo(x, y); on = true; } else on = false; } g.stroke(); };
    clip(g, p, () => { const dk = mulc(hc, 0.76), lt = mulc(hc, 1.16);
      strand(-28, 72, 66, 36, 6.5, lt, 1.6, 0.1, 0.9); strand(150, 64, 196, -26, 6.5, lt, 1.5, 0.2, 0.85);                               // two broad silver bands: fringe sweep, back sweep
      strand(-30, 80, 96, 14, 2.4, dk, 1.6, 0.06, 0.92); strand(-36, 72, -92, 20, 2.4, dk, 1.5, 0.1, 0.9);                             // fringe swept away from the parting, short side combed down
      for (const [a1, e1, s0, s1] of [[78, -8, 0.3, 0.9], [112, -26, 0.22, 0.82], [146, -36, 0.3, 0.92], [182, -40, 0.24, 0.8], [216, -34, 0.3, 0.9], [250, -18, 0.26, 0.82]]) strand(150, 70, a1, e1, 2.4, dk, 1.5, s0, s1);   // back: combed out from the crown
      strand(-33, 47, -33, 89, 3, mulc(hc, 0.5), 1); strand(147, 89, 147, 74, 3, mulc(hc, 0.5), 1);
      g.globalAlpha = 0.4; line(g, qc([-76, -62], [-64, -90], [-34, -100]), 7, "#ffffff"); g.globalAlpha = 1; });                                 // the parting itself
    P(g, p); fillLine(g, null, 8, FC); };   // plain round-joined stroke: the pointed ends of the fringe never throw a spike
  const region = (low, c, high = null, rx = 106, ry = 103, w = 8, from = 52) => { for (const p of high ? headBand(0, -2, rx, ry, th, low, high, from) : [headCap(0, -2, rx, ry, th, low)]) { softShade(g, p, 0, -50, 120, c, mulc(c, 0.7)); inkRing(g, p, w, 0.2, Math.PI * 0.5, FC); } };
  const shine = () => { g.save(); g.globalAlpha = 0.42; line(g, qc([-74, -50], [-62, -88], [-24, -98]), 8, "#ffffff"); g.restore(); };
  const hk = hat ?? hs ?? (hair ? "hair" : null);
  if (CLOTH) drawHeadCloth(g, o, th, checks);
  else if (hat) { region(NAPE, hair ?? o.moustache ?? "#2b211c", () => 46, 103, 97, 6); }
  else if (hs === "bald") { const c = hair ?? "#f2f0ea", b0 = lerpK([[0, 6], [72, 6], [88, -18], [110, -34], [180, -46]]), b1 = lerpK([[0, 6], [72, 6], [90, 18], [120, 8], [180, -10]]); if (sn * sn > 0.02 || back) region(b0, c, b1, 106, 100, 6, 74); else for (const s of [-1, 1]) ell(g, s * 94, -6, 20, 30, c, 3.5); g.save(); g.globalAlpha = 0.9; line(g, qc([-70, -44], [-58, -74], [-30, -82]), 6, "#ffffff"); g.restore(); }
  else if (hs === "parted") partedHair();
  else if (hk) { region(hs === "long" ? LONGLINE : HAIRLINE, hc, null, 107, hs === "curly" ? 100 : 106); line(g, qc([-30 + 30 * sn, -88], [20 + 20 * sn, -98], [60 + 10 * sn, -80]), 4, mulc(hc, 1.5)); if (back) for (const d of [-40, 0, 40]) line(g, qc([d * 0.7, -40], [d, 0], [d * 0.95, 40]), 3, mulc(hc, 0.62));
    if (hs === "curly") for (let i = 0; i < 9; i++) { const a = (195 + i * 19) * D2R; ell(g, Math.cos(a) * 92, -40 + Math.sin(a) * 86, 30, 28, i % 2 ? hc : mulc(hc, 1.2), 3.5); } if (hs === "spiky") { g.save(); g.translate(0, -6); HATS.spiky(g, 0, 0, o); g.restore(); if (back) region(HAIRLINE, hc); } }
  if (back && !CLOTH) { if (hs === "curly") { puffs(12, 92, 34); for (const [x, y] of [[-40, 0], [10, -20], [48, 6], [-10, 34], [34, 48], [-44, 46]]) ell(g, x, y, 34, 32, hc, 3.5); } else behind(); }
  // one braid over the shoulder, with a ribbon; earrings
  const braid = () => { const n = 7; for (let i = n - 1; i >= 0; i--) { const t = i / (n - 1), x = X(96 - 14 * t, 26 + 20 * t), y = 34 + 124 * t; ell(g, x + (i % 2 ? 4 : -4), y, 17 - 5 * t, 14, i % 2 ? o.braid : mulc(o.braid, 1.12), 5); line(g, qc([x - 8, y - 5], [x, y + 2], [x + 8, y - 5]), 2.2, mulc(o.braid, 0.68)); } const bx = X(83, 46), by = 160; for (const s of [-1, 1]) { P(g, [[bx, by], [bx + s * 17, by - 10], [bx + s * 17, by + 10]]); fillLine(g, "#93505f", 3.6, FC); } P(g, [[bx - 6, by + 4], [bx + 6, by + 4], [bx + 9, by + 26], [bx - 9, by + 26]]); fillLine(g, o.braid, 4, FC); };
  if (o.braid && Z(90, 36) > -18) braid(); if (o.earrings) for (const s of [-1, 1]) if (Z(s * 100, 10) > -10) { ell(g, X(s * 101, 4), 34, 5.5, 5.5, "#e2b23e", 3); ell(g, X(s * 101, 4), 47, 6, 8, "#a9c9cf", 3); }
  if (hat && !CLOTH) { const FT = { cap: [14, 1], fedora: [30, 0.9], hardhat: [28, 0.84], straw: [30, 0.95], pilot: [16, 0.86], beanie: [26, 0.84], tophat: [24, 0.95] }[hat] ?? [0, 1];
    const vis = VISOR[hat], drawVisor = () => { const [r0, r1, span, y, dy] = vis, c = hat === "cap" ? mulc(o.hatCol ?? DOME.cap, 0.88) : hat === "flatcap" ? mulc(o.hatCol ?? DOME.flatcap, 0.85) : "#141826", p = []; const at = (r, a) => { const al = a * D2R + th; return [99 * r * Math.sin(al), y + dy * (r - r0) * 1.6 + (r - r0) * 20 * Math.cos(al) + 12 * Math.cos(al)]; }; for (let a = -span; a <= span; a += 8) p.push(at(r0, a)); for (let a = span; a >= -span; a -= 8) p.push(at(r0 + (r1 - r0) * Math.pow(Math.cos(a / span * Math.PI / 2), 0.45), a)); softShade(g, p, 0, y, 130, c, mulc(c, 0.65)); inkRing(g, p, 8, 0.2, Math.PI * 0.5, FC); };
    if (vis && cs < -0.1) drawVisor();
    if (hat === "cap" || hat === "flatcap") { const c = o.hatCol ?? DOME[hat], d = [[-98, -54], ...qc([-98, -54], [-102 - 8 * (hat === "flatcap" ? 1 : 0), -134], [0, -136]), ...qc([0, -136], [102 + 8 * (hat === "flatcap" ? 1 : 0), -134], [98, -54]), ...qc([98, -54], [0, -62 + 22 * cs], [-98, -54])]; softShade(g, d, 0, -90, 105, c, mulc(c, 0.7)); clip(g, d, () => { for (let a = 0; a < 180; a += 45) { const q = normA(a * D2R + th); const x = Math.sin(q) * 98 * (Math.cos(q) >= 0 ? 1 : -1); line(g, qc([0, -134], [x, -126], [x, -44]), 2.6, mulc(c, 0.72)); } }); inkRing(g, d, 9, 0.3, Math.PI * 0.5, FC); ell(g, 0, -134, 9, 6, mulc(c, 0.85), 4);
      if (back && hat === "cap") { const p = qc([-30, -50], [0, -84], [30, -50]); P(g, p); fillLine(g, hair ?? "#2b211c", 6, FC); } }
    else if (vis) { g.save(); g.translate(0, -FT[0]); g.scale(FT[1], 1); const keep = g.ellipse; HATS[hat](g, 0, 0, o); g.restore(); }
    else { g.save(); g.translate(0, -FT[0]); g.scale(FT[1] * (cs < 0 ? -1 : 1) * (hat === "sidara" ? 1 - 0.0 * Math.abs(sn) : 1), 1); HATS[hat](g, 0, 0, o); g.restore(); }
    if (vis && cs >= -0.1 && (hat === "cap" || hat === "flatcap" || Math.abs(sn) > 0.3)) drawVisor(); }
  if (o.cowlick) for (const [x0, dx, dy] of [[-22, -16, -30], [2, 4, -40], [26, 24, -28]]) { const bx = X(x0, 0), q = [[bx - 11, -92], ...qc([bx - 11, -92], [bx + dx * 0.2 - 8, -100 + dy * 0.7], [bx + X(dx, 0), -98 + dy]), ...qc([bx + X(dx, 0), -98 + dy], [bx + dx * 0.4 + 10, -100 + dy * 0.4], [bx + 11, -92])]; P(g, q); fillLine(g, o.cowlick, 6.5, FC); }
  if (SPK) spikes(SPK.filter((k) => k.z >= 8));
  if (o.loop) { const lx = X(4, 6), tl = 0.16 + 0.1 * sn, q = []; for (let i = 0; i <= 40; i++) { const a = i / 40 * 2 * Math.PI, ex = 25 * Math.cos(a), ey = 37 * Math.sin(a); q.push([lx + 8 + ex * Math.cos(tl) - ey * Math.sin(tl), -148 + ex * Math.sin(tl) + ey * Math.cos(tl)]); }
    P(g, [[lx - 20, -92], ...qc([lx - 20, -92], [lx - 10, -104], [lx - 5, -122]), [lx + 11, -118], ...qc([lx + 11, -118], [lx + 12, -104], [lx + 26, -92])]); fillLine(g, o.loop, 6, FC); g.lineJoin = "round"; g.lineCap = "round"; for (const [w, c] of [[25, FC], [14, o.loop]]) { g.beginPath(); q.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.lineWidth = w; g.strokeStyle = c; g.stroke(); } g.globalAlpha = 0.5; line(g, q.slice(22, 29), 4.5, "#ffffff"); g.globalAlpha = 1; }
  if (hk && hk !== "bald" && hs !== "parted") shine();
  if (o.laurel) HATS.laurel(g, 0, 0, o); if (propL === "pipe" || propR === "pipe") PROPS.pipe(g, X(30, 60), 30); g.restore(); }
  g.restore(); }
  front.filter(atFace).forEach(drawArm);
};
export const rickTurn = (g, o, opts = {}) => { const q = opts.squash || 0; g.save(); if (q) g.scale(1 + q, 1 - q); if (opts.lean) g.rotate(opts.lean * D2R * Math.sin((opts.view || 0) * D2R)); rickTurnBody(g, o, opts); g.restore(); };
/** poses that only exist in the turning rig */ export const NEEDS_TURN = (o) => !!(o.view || o.run || [o.L, o.R].some((p) => p === "swing" || p === "fwd" || (p && typeof p === "object" && ["swing", "fwd"].some((k) => p.a === k || p.b === k))));
