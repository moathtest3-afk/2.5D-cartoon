
// ================= beasts: creatures with a body of their own (not the human rig) =================
// Same ink line, soft shading and face language as the cast, so they sit in the same world.
// They take the cast's options (view, walk, run, L, R, expr, look, blink, talk, headTilt, headView, squash, lean, propL, propR),
// and the bird adds wing (0 folded .. 1 spread), flap (degrees) and pose: "fly".
// Design box 600 x 1000 with the feet on the ground at (300, 975); `size` in the cast entry scales the creature inside the box.
EYES.none = () => {}; RMOUTH.none = () => {};
/** the standard expression with its eyes and mouth blanked: brows, blink and sweat still come from face() */
const monExpr = (e) => { const k = "m_" + e; if (!FACES[k]) FACES[k] = { ...(FACES[e] ?? FACES.neutral), eyes: ["none", "none"], mouth: "none" }; return k; };
/** coloured eyes and a wide mouth with long teeth, for every standard expression. m = { eyes: [left, right], eyeK, teeth, beak } */
const monFace = (k, m, expr, look, opts) => { const F = FACES[expr] ?? FACES.neutral, ey = -10, lx = look * 8, K = m.eyeK ?? 1, ex = 27 + (K - 1) * 14;
  [-1, 1].forEach((s, i) => { const ek = F.eyes[i], x = s * ex + lx, col = m.eyes[i]; if (opts.blink && !["dash", "happy", "chev", "wink"].includes(ek)) return;
    if (ek === "dot" || ek === "ring") { const r = (ek === "ring" ? 20 : 16) * K; ell(k, x, ey, r, r, col, 5.5); ell(k, x + lx * 0.3, ey + 1, r * 0.34, r * 0.5, FC, 0); ell(k, x - r * 0.32, ey - r * 0.36, r * 0.17, r * 0.17, "#ffffff", 0); }
    else if (ek === "half" || ek === "smug") { const r = 16 * K; k.save(); k.beginPath(); k.rect(x - r - 8, ey - 4, 2 * r + 16, r + 12); k.clip(); ell(k, x, ey, r, r, col, 5.5); ell(k, x + lx * 0.3, ey + 3, r * 0.34, r * 0.42, FC, 0); k.restore(); line(k, [[x - r - 3, ey - 4], [x + r + 3, ey - 4]], 7, FC); }
    else EYES[ek](k, x, ey, s); });
  if (m.beak) return;
  const mx = lx * 0.6, my = 32, mk = opts.talk ? (opts.talk > 0.5 ? "open" : "small") : F.mouth, T = m.teeth ?? 4, DK = "#3a1420";
  const tooth = (x, y, w, h, up = false) => { const d = up ? -1 : 1; P(k, [[x - w, y], [x + w, y], [x + w * 0.28, y + d * h], [x - w * 0.28, y + d * h]]); fillLine(k, "#fffdf2", 3, FC); };
  if (["grin", "open", "smile", "smirk"].includes(mk)) { const W = 54, dp = mk === "open" ? 76 : mk === "grin" ? 58 : 46, mp = [...qc([mx - W, my - 8], [mx, my + 6], [mx + W, my - 8], 18), ...qc([mx + W, my - 8], [mx, my + dp], [mx - W, my - 8], 18)];
    P(k, mp); fillLine(k, DK, 0); clip(k, mp, () => { ell(k, mx + 6, my + dp * 0.66, 24, 12, "#d8566a", 0); const hh = [24, 36, 20, 40, 26, 32, 18], n = T >= 3 ? T + 3 : T + 1;
      for (let i = 0; i < n; i++) { const x = mx - W + 14 + i * (2 * W - 28) / Math.max(1, n - 1); tooth(x, my - 12, 7.5, hh[(i + T) % 7] * dp / 58); } if (T >= 2) for (const dx of [-18, 16]) tooth(mx + dx, my + dp * 0.62, 7, 22 * dp / 58, true); });
    P(k, mp); fillLine(k, null, 6.5, FC); }
  else if (mk === "o") { ell(k, mx, my + 8, 14, 17, DK, 5.5); tooth(mx - 5, my - 7, 4.5, 15); if (T >= 2) tooth(mx + 6, my - 7, 4.5, 11); }
  else { const W = mk === "small" || mk === "tiny" ? 30 : 46, bend = mk === "frown" || mk === "tinyfrown" ? -16 : mk === "flat" ? 0 : 5, lip = qc([mx - W, my + 6 - bend * 0.5], [mx, my + 6 + bend], [mx + W, my + 6 - bend * 0.5], 16);
    (T >= 3 ? [-0.55, 0.1, 0.6] : T === 2 ? [-0.45, 0.4] : [0.2]).forEach((u, i) => { const q = lip[Math.round((u + 1) / 2 * 16)]; tooth(q[0], q[1] - 2, 7, [26, 18, 30][i]); }); line(k, lip, 7, FC); } };
// half the head under thick hair, the other half bald: signed hairline (hair on the creature's right, screen-left from the front)
const HALFLINE = lerpK([[-180, -46], [-140, -40], [-108, -18], [-100, 12], [-78, 12], [-72, -10], [-62, -6], [-56, 30], [-40, 43], [-4, 47], [4, 62], [10, 88], [180, 88]]);
const headCapS = (cx, cy, rx, ry, th, low) => { const p = [], E = (al) => low(normA(al - th) / D2R) * D2R; for (let a = -90; a <= 90; a += 3) { const al = a * D2R, h = E(al); p.push([cx + rx * Math.sin(al) * Math.cos(h), cy - ry * Math.sin(h)]); }
  const hr = E(Math.PI / 2), hl = Math.PI - E(-Math.PI / 2); for (let i = 1; i < 24; i++) { const t = hr + (hl - hr) * i / 24; p.push([cx + rx * Math.cos(t), cy - ry * Math.sin(t)]); } return p; };
/** a thick limb: dark outline pass, then the colour pass, both tapered */
const fat = (g, pts, w0, w1, col, ow = 9) => { limbStroke(g, pts, w0 + ow, w1 + ow, FC); limbStroke(g, pts, w0, w1, col); };
/** quadratic from a to b that passes through k */
const thru = (a, k, b, n = 14) => qc(a, [2 * k[0] - 0.5 * (a[0] + b[0]), 2 * k[1] - 0.5 * (a[1] + b[1])], b, n);
const glossAt = (g, x, y, rx, ry, a = 0.34) => { g.save(); g.fillStyle = `rgba(255,255,255,${a})`; g.beginPath(); g.ellipse(x, y, rx, ry, 0.1, 0, 7); g.fill(); g.restore(); };
const bodyLight = (g, rx, cy, ry) => { const sg = g.createLinearGradient(-rx, 0, rx, 0); sg.addColorStop(0, "rgba(255,255,255,0.20)"); sg.addColorStop(0.55, "rgba(0,0,0,0)"); sg.addColorStop(1, "rgba(30,15,40,0.26)"); g.fillStyle = sg; g.fillRect(-rx - 40, cy - ry - 20, 2 * rx + 80, 2 * ry + 40);
  const bg = g.createLinearGradient(0, cy, 0, cy + ry); bg.addColorStop(0, "rgba(20,10,35,0)"); bg.addColorStop(1, "rgba(20,10,35,0.34)"); g.fillStyle = bg; g.fillRect(-rx - 40, cy - ry - 20, 2 * rx + 80, 2 * ry + 40); glossAt(g, -rx * 0.5, cy - ry * 0.42, rx * 0.13, ry * 0.2); };
/** three-toed foot with talons (and a spur behind): a = ankle point on screen, X = the rig's projection */
const clawFoot = (g, f, X, col, k = 1, tal = "#2b2430") => { const a0 = [f[0], f[1] - 18 * k]; fat(g, [a0, [f[0] + X(0, -30 * k), f[1] + 1]], 12 * k, 8 * k, col, 8);
  for (const kk of [-1, 1, 0]) { const e = [f[0] + X(kk * 36 * k, (52 + (kk ? 0 : 14)) * k), f[1] + 2], dx = e[0] - a0[0], dy = e[1] - a0[1], l = Math.hypot(dx, dy) || 1, ux = dx / l, uy = dy / l; fat(g, thru(a0, [(a0[0] + e[0]) / 2, a0[1] + 1], e, 6), 16 * k, 11 * k, col, 8);
    P(g, [[e[0] - uy * 7 * k, e[1] + ux * 7 * k - 3], [e[0] + ux * 22 * k, e[1] + Math.max(uy * 22 * k, 5)], [e[0] + uy * 7 * k, e[1] - ux * 7 * k + 3]]); fillLine(g, tal, 4, FC); } };

// ---------- the two-legged beast: السعلوة and السعلو ----------
// cast entry: { rig: "beast", fur, belly, skin, hair, halfHair, strays, ears, horns, hornK, skirt, patches, tail, beard, legL, legR ("hoof" | "claw"), scale, size, hunch, mon, browCol }
const beast = (g, c, o = {}) => {
  const { expr = "neutral", look = 0, L = "hang", R = "hang", headTilt = 0, view = 0, run = 0, propL = null, propR = null } = o, wk = o.walk;
  const th = normA(view * D2R), sn = Math.sin(th), cs = Math.cos(th), asn = Math.abs(sn), X = (x, z) => x * cs + z * sn, Z = (x, z) => z * cs - x * sn;
  const fur = c.fur ?? "#5f6b3f", dkf = mulc(fur, 0.66), skin = c.skin ?? "#eef0e2", S = c.size ?? 1, hunch = c.hunch ?? 1, hc = c.hair ?? "#1c2a1f";
  g.save(); g.scale(S, S); if (o.squash) g.scale(1 + o.squash, 1 - o.squash); if (o.lean) g.rotate(o.lean * D2R * sn);
  const bob = wk == null ? 0 : -8 * Math.abs(Math.sin(2 * Math.PI * wk)) * (1 + run), HIP = -290 + bob, BCY = -466 + bob, BRY = 204, BRX0 = 170, BRX = BRX0 - 20 * asn, SHY = -596 + bob, HY = -718 + bob, HRY = 120;
  // ----- legs: thigh, shank through the hock, then a hoof or a clawed foot -----
  const legs = [-1, 1].map((s) => { const kind = (s < 0 ? c.legL : c.legR) ?? "hoof"; let kn, hk, ft, toe = 0;
    if (wk == null) { kn = [s * 86, -180, 36]; hk = [s * 80, -86, -20]; ft = [s * 84, 0, 8]; }
    else { const p = 2 * Math.PI * (wk + (s > 0 ? 0.5 : 0)), sw = Math.max(0, Math.sin(p)), st = 62 + 52 * run, lift = (36 + 52 * run) * sw, fz = -st * Math.cos(p); ft = [s * 80, -lift, fz]; hk = [s * 79, -86 - lift * 0.85, fz - 28 - 18 * sw]; kn = [s * 84, -180 - lift * 0.35, fz * 0.45 + 36 + 26 * sw]; toe = sw * (Math.cos(p) > 0 ? 1 : -0.4); }
    return { s, kind, kn, hk, ft, toe, d: Z(s * 74, 0) + Z(ft[0], ft[2]) * 0.3 }; }).sort((a, b) => a.d - b.d);
  const drawLeg = ({ s, kind, kn, hk, ft, toe }) => { const h = [X(s * 74, 0), HIP - 6], k = [X(kn[0], kn[2]), kn[1] + bob * 0.5], q = [X(hk[0], hk[2]), hk[1]], f = [X(ft[0], ft[2]), ft[1]], claw = kind === "claw", sc = c.scale ?? "#d9a436";
    fat(g, thru(k, q, [f[0], f[1] - (claw ? 16 : 30)], 12), claw ? 34 : 46, claw ? 21 : 31, claw ? sc : dkf);
    if (claw) { for (const t of [0.35, 0.55, 0.75]) { const a = [k[0] + (q[0] - k[0]) * t * 1.2, k[1] + (f[1] - k[1]) * t]; line(g, [[a[0] - 11, a[1]], [a[0] + 11, a[1] + 3]], 3.4, mulc(sc, 0.62)); } clawFoot(g, f, X, sc, 1.25); }
    else { const w = 32 + 9 * asn, hx = f[0] + X(0, 12), q2 = [[hx - w, f[1] + 5], ...qc([hx - w, f[1] + 5], [hx - w * 0.96, f[1] - 28], [hx - w * 0.5, f[1] - 32]), ...qc([hx + w * 0.5, f[1] - 32], [hx + w * 0.96, f[1] - 28], [hx + w, f[1] + 5])];
      g.save(); g.translate(hx, f[1]); g.rotate(toe * sn * 0.8); g.translate(-hx, -f[1]); softShade(g, q2, hx, f[1] - 16, 40, c.hoof ?? "#3a3038", "#17131a"); P(g, q2); fillLine(g, null, 7, FC); line(g, [[hx - w * 0.52, f[1] - 21], [hx - w * 0.2, f[1] - 24]], 4.5, "rgba(255,255,255,0.5)");
      const tq = []; for (let i = 0; i <= 6; i++) tq.push([hx - w * 0.92 + i * w * 0.307, f[1] - 30 + (i % 2 ? 13 : 0)]); P(g, [[hx - w * 0.92, f[1] - 46], ...tq, [hx + w * 0.92, f[1] - 46]]); fillLine(g, dkf, 5, FC); g.restore(); }
    fat(g, thru(h, [(h[0] + k[0]) / 2 + s * 7 * cs, (h[1] + k[1]) / 2], k, 8), 78, 56, fur); };
  const tail = () => { if (!c.tail) return; const b0 = [X(0, -150), HIP - 16], m = [X(0, -212), HIP - 72], t = [X(0, -200), HIP - 132]; fat(g, thru(b0, m, t, 10), 36, 16, fur); const q = sup(t[0], t[1] - 8, 22, 27, 2, 2, 24); softShade(g, q, t[0], t[1] - 10, 30, dkf, mulc(dkf, 0.7)); P(g, q); fillLine(g, null, 6.5, FC); };
  // ----- arms: long, down to the knees, a paw with three claws -----
  const SH = (s) => [s * 148, SHY, 0];
  const ARM = { hang: [[218, -470, 6], [204, -318, 34]], hip: [[248, -486, -16], [178, -402, 40]], up: [[240, -700, 18], [200, -852, 52]], wave: [[244, -640, 18], [254, -780, 40]], point: [[230, -592, 34], [286, -614, 70]], fwd: [[188, -566, 100], [150, -528, 206]],
    hold: [[206, -474, 66], [70, -428, 160]], chin: [[208, -522, 66], [58, -604, 152]], grab: [[214, -606, 96], [124, -648, 196]], staff: [[216, -500, 40], [206, -420, 86]], cross: [[190, -470, 70], [-30, -470, 150]] };
  const a3 = (s, p) => { if (p === "swing") { const a = wk == null ? 0 : Math.cos(2 * Math.PI * (wk + (s > 0 ? 0.5 : 0))), A = 60 + 50 * run; return [SH(s), [s * 214, -470 + bob, a * A * 0.5], [s * 204, -324 + bob - 20 * Math.abs(a), a * A + 20]]; }
    const q = ARM[p] ?? ARM.hang; return [SH(s), [s * q[0][0], q[0][1] + bob, q[0][2]], [s * q[1][0], q[1][1] + bob, q[1][2]]]; };
  const arm3 = (s, p) => { if (p && typeof p === "object") { const A = a3(s, p.a), B = a3(s, p.b); return A.map((v, i) => v.map((x, j) => x + (B[i][j] - x) * p.t)); } return a3(s, p); };
  const arms = [[-1, L, propL], [1, R, propR]].map(([s, p, pr]) => { const q = arm3(s, p), v = q.map(([x, y, z]) => [X(x, z), y]); return { s, pr, v, d: Z(q[1][0], q[1][2]) * 0.5 + Z(q[2][0], q[2][2]) * 0.5 }; });
  const drawArm = ({ pr, v }) => { const ap = thru(v[0], v[1], v[2], 14); fat(g, ap, 68, 48, fur); const [hx, hy] = v[2], e = ap[11], l = Math.hypot(hx - e[0], hy - e[1]) || 1, ux = (hx - e[0]) / l, uy = (hy - e[1]) / l;
    if (pr && PROPS[pr]) { g.save(); g.translate(hx, hy); g.scale(1.16, 1.16); PROPS[pr](g, 0, 0); g.restore(); }
    for (const a of [-0.62, 0, 0.62]) { const ca = Math.cos(a), sa = Math.sin(a), dx = ux * ca - uy * sa, dy = ux * sa + uy * ca, bx = hx + dx * 26, by = hy + dy * 26; P(g, [[bx - dy * 11, by + dx * 11], [bx + dx * 50, by + dy * 50], [bx + dy * 11, by - dx * 11]]); fillLine(g, c.claws ?? "#f4ecd2", 4.5, FC); }
    const pw = sup(hx, hy, 41, 38, 2.2, 2.2, 28); softShade(g, pw, hx, hy, 46, fur, dkf); P(g, pw); fillLine(g, null, 7, FC); };
  // ----- body: a heavy egg, wide at the shoulders, hunched forward when seen from the side -----
  const body = sup(0, BCY, BRX, BRY, 2.3, 2.5, 72).map(([x, y]) => { const t = (y - BCY) / BRY; return [x * (1 - 0.13 * t) - sn * 22 * hunch * t, y]; }), WB = BRX0 * 1.16, y0 = BCY - BRY - 10, y1 = BCY + BRY + 10;
  const furTex = (k, back) => { k.fillStyle = fur; k.fillRect(-WB - 4, y0, 2 * WB + 8, y1 - y0); for (let r = 0; r < 14; r++) { const y = y0 + 22 + r * 31, off = r % 2 ? 14 : 0, q = []; for (let x = -WB - 20 + off; x <= WB + 20; x += 28) q.push([x, y], [x + 14, y + 17]); line(k, q, 3.4, mulc(fur, r % 3 ? 0.62 : 1.36)); }
    if (back) { line(k, [[0, y0 + 40], [0, y1 - 40]], 16, dkf); for (let r = 0; r < 9; r++) line(k, [[-16, y0 + 60 + r * 40], [0, y0 + 78 + r * 40], [16, y0 + 60 + r * 40]], 3.4, mulc(fur, 1.36)); }
    else if (c.belly) { const q = sup(0, BCY + 34, 94, BRY * 0.64, 2, 2.4); P(k, q); fillLine(k, c.belly, 0); clip(k, q, () => { for (let r = 0; r < 8; r++) line(k, qc([-84, BCY - 84 + r * 34], [0, BCY - 70 + r * 34], [84, BCY - 84 + r * 34]), 3, mulc(c.belly, 0.74)); }); } };
  const drawBody = () => { g.save(); P(g, body); g.clip(); wrapTurn(g, 0, WB, y0, y1, th, (k) => furTex(k, false), 76 * D2R); if (cs < 0.86) wrapTurn(g, 4, WB, y0, y1, normA(th + Math.PI), (k) => furTex(k, true)); bodyLight(g, BRX, BCY, BRY); g.restore(); inkRing(g, body, 13, 0.35, Math.PI * 0.5, FC); };
  // ----- patchwork skirt tied with a rope -----
  const skirt = () => { if (!c.skirt) return; const ya = BCY + BRY * 0.4, yb = BCY + BRY + 30, wT = BRX * 0.93 * (1 - 0.13 * 0.4), wB = BRX * 0.98, sh = -sn * 22 * hunch * 0.7, top = qc([-wT + sh, ya], [sh, ya + 16], [wT + sh, ya], 12), sk = [...top]; for (let i = 0; i <= 8; i++) sk.push([wB + sh - i * wB / 4, (i % 2 ? yb : yb - 26) + (i === 4 ? 8 : 0)]);
    const cols = c.patches ?? ["#8a4f9a", "#d9a436", "#c0453a", "#3f8f8a", "#7a5a3a"], patch = (k) => { k.fillStyle = cols[0]; k.fillRect(-WB - 4, ya - 24, 2 * WB + 8, yb - ya + 60); let i = 1; for (const [yy, hh, ox] of [[ya - 8, 66, 0], [ya + 58, 96, 30]]) for (let x = -WB - 30; x < WB; x += 64) { k.fillStyle = cols[i++ % cols.length]; k.fillRect(x + ox, yy, 64, hh); k.lineWidth = 3; k.strokeStyle = FC; k.strokeRect(x + ox, yy, 64, hh); k.setLineDash([6, 5]); k.strokeStyle = "rgba(255,248,230,0.85)"; k.lineWidth = 2.4; k.strokeRect(x + ox + 7, yy + 7, 50, hh - 14); k.setLineDash([]); } };
    g.save(); P(g, sk); g.clip(); wrapTurn(g, 0, WB, ya - 24, yb + 30, th, patch, 89 * D2R); if (cs < 0.86) wrapTurn(g, 4, WB, ya - 24, yb + 30, normA(th + Math.PI), patch); bodyLight(g, BRX, BCY, BRY); g.restore(); P(g, sk); fillLine(g, null, 8, FC); line(g, top, 13, FC); line(g, top, 7, "#c9a26b"); };
  // ----- head: low on the shoulders, wide jaw -----
  const hth = o.headView ? normA((view + o.headView) * D2R) : th, hsn = Math.sin(hth), hcs = Math.cos(hth), XH = (x, z) => x * hcs + z * hsn, ZH = (x, z) => z * hcs - x * hsn, thF = Math.sign(hth) * FACETURN(Math.abs(hth) / D2R) * D2R, hback = hcs < -0.2;
  const hrx = 134 - 5 * Math.abs(hsn), hp = sup(0, 0, hrx, HRY, 2.05, 2.3, 80).map(([x, y]) => [x * (1 + 0.07 * y / HRY), y]), FS = c.faceK ?? 1.4, FY = c.faceY ?? 4;
  const inHead = (fn) => { g.save(); g.translate(sn * 40 * hunch, HY); if (headTilt) { g.translate(0, 100); g.rotate(headTilt * D2R); g.translate(0, -100); } fn(); g.restore(); };
  const mane = () => { if (!c.halfHair) return; const px = XH(-(hrx - 30), -26), w = 46 + 40 * Math.abs(hcs), pt = [[px - w * 0.8, -96], ...qc([px - w * 0.8, -96], [px - w * 1.5, 40], [px - w, 176])]; for (let i = 1; i <= 6; i++) pt.push([px - w + i * w / 3, (i % 2 ? 214 : 170) + (i === 3 ? 16 : 0)]); pt.push(...qc([px + w, 170], [px + w * 1.2, 30], [px + w * 0.8, -96]));
    softShade(g, pt, px, 30, 190, hc, mulc(hc, 0.7)); P(g, pt); fillLine(g, null, 8, FC); for (const d of [-0.45, 0.05, 0.5]) line(g, qc([px + w * d * 0.8, -30], [px + w * d * 1.3, 70], [px + w * d, 160]), 3.4, mulc(hc, 1.8)); };
  const ears = (near) => { if (!c.ears) return; for (const s of [-1, 1]) { const ez = ZH(s * hrx, -8); if ((ez > 34) !== near) continue; const ex = XH(s * (hrx - 6), -8);
    if (near) { const f = hsn < 0 ? -1 : 1, q = sup(ex - f * 8, 46, 16 + 8 * Math.min(1, ez / 90), 54, 2, 2.6, 32); softShade(g, q, ex, 26, 58, c.ears, mulc(c.ears, 0.7)); P(g, q); fillLine(g, null, 7, FC); line(g, [[ex - f * 8, 16], [ex - f * 8, 78]], 5.5, "#d98f8f"); }
    else { const dir = Math.sign(s * hcs) || s, Ln = 84 * Math.max(0.3, Math.abs(hcs)) + 22; g.save(); g.translate(ex, 0); g.rotate(dir * 0.5); const q = [[0, -19], ...qc([0, -19], [dir * Ln * 0.6, -30], [dir * Ln, 2]), ...qc([dir * Ln, 2], [dir * Ln * 0.55, 32], [0, 19])]; softShade(g, q, dir * Ln * 0.4, 0, Ln, c.ears, mulc(c.ears, 0.7)); P(g, q); fillLine(g, null, 7, FC); line(g, qc([dir * 14, 2], [dir * Ln * 0.5, 9], [dir * Ln * 0.8, 3]), 5.5, "#d98f8f"); g.restore(); } } };
  const horns = () => { if (!c.horns) return; const K = c.hornK ?? 1; for (const s of [-1, 1]) { const bx = XH(s * 66, -8), by = -HRY + 22, ox = XH(s * 54, -50) * K, pth = qc([bx, by + 16], [bx + ox * 0.1, by - 58 * K], [bx + ox, by - 86 * K], 10); fat(g, pth, 30, 7, c.horns, 9);
    for (const i of [2, 4, 6]) { const a = pth[i], b = pth[i + 1], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, nx = -(b[1] - a[1]) / l, ny = (b[0] - a[0]) / l, wv = (30 - 2.3 * i) * 0.42; line(g, [[a[0] - nx * wv, a[1] - ny * wv], [a[0] + nx * wv, a[1] + ny * wv]], 3, mulc(c.horns, 0.6)); } } };
  const beard = () => { if (!c.beard || hcs <= -0.85) return; const bc = c.beard, w = Math.hypot(hcs, 0.66 * hsn), bx = XH(0, 60), Bp = (pt) => pt.map(([x, y]) => [bx + x * w * 1.32, 80 + (y - 62) * 1.25]), bp = Bp([[-72, 44], ...qc([-72, 44], [-92, 132], [-40, 166]), ...qc([-40, 166], [-20, 154], [0, 180]), ...qc([0, 180], [20, 154], [40, 166]), ...qc([40, 166], [92, 132], [72, 44]), ...qc([72, 44], [0, 82], [-72, 44])]);
    softShade(g, bp, bx, 130, 120, bc, mulc(bc, 0.82)); inkRing(g, bp, 10, 0.3, Math.PI * 0.5, FC); for (const dx of [-36, -12, 12, 36]) line(g, Bp(qc([dx, 96], [dx * 1.15, 124], [dx * 0.9, 150])), 3.4, mulc(bc, 0.78)); };
  const head = () => { if (!hback) mane(); horns(); ears(false);
    softShade(g, hp, 0, 0, 140, skin, c.skinSh ?? mulc(skin, 0.8)); inkRing(g, hp, 15, 0.35, Math.PI * 0.5, FC);
    if (hcs > -0.8) { g.save(); P(g, hp); g.clip(); wrapTurn(g, 2, hrx * 1.05, -HRY - 14, HRY + 18, thF, (k) => { k.save(); k.translate(0, FY); k.scale(FS, FS); face(k, 0, 0, monExpr(expr), look, { blink: o.blink, talk: 0, browCol: c.browCol ?? FC }); monFace(k, c.mon, expr, look, o); k.restore(); }); g.restore();
      g.save(); if (c.beard) { g.beginPath(); g.rect(-200, -200, 400, 262); g.clip(); } inkRing(g, hp, 15, 0.35, Math.PI * 0.5, FC); g.restore(); }
    beard();
    if (c.mon.nose && Math.cos(thF) > -0.2) { const s2 = Math.sin(thF), nx = (hrx * 0.98 + 14 * Math.abs(s2)) * s2 * 0.985, r = c.mon.noseR ?? 18, ny = FY + 12 * FS; ell(g, nx, ny, r, r * 0.92, c.mon.nose, 5.5); ell(g, nx - r * 0.34, ny - r * 0.36, r * 0.26, r * 0.2, "rgba(255,255,255,0.8)", 0); }
    if (c.halfHair) { const p = headCapS(0, -2, hrx + 5, HRY + 8, hth, HALFLINE); softShade(g, p, 0, -60, 150, hc, mulc(hc, 0.7)); clip(g, p, () => { for (const d of [-112, -82, -52, -20]) line(g, qc([XH(d * 0.5, 0), -126], [XH(d, 36), -78], [XH(d * 1.1, 24), -8]), 3.4, mulc(hc, 1.8)); if (hsn > -0.3) { g.globalAlpha = 0.42; line(g, qc([-98, -62], [-82, -112], [-32, -124]), 9, "#ffffff"); g.globalAlpha = 1; } }); P(g, p); fillLine(g, null, 8, FC); }
    else { g.save(); g.globalAlpha = 0.9; line(g, qc([-92, -56], [-78, -98], [-40, -108]), 8, "#ffffff"); g.restore(); }
    if (c.strays) for (const [x0, yy, dx, dy] of (c.halfHair ? [[40, -126, 16, -30], [70, -114, 24, -22], [98, -94, 26, -12]] : [[-34, -121, -16, -28], [-4, -127, 6, -34], [28, -122, 22, -24]])) line(g, qc([XH(x0, 0), yy], [XH(x0 + dx * 0.2, 0), yy + dy], [XH(x0 + dx, 0), yy + dy * 1.05]), 4.5, c.strays);
    if (hback) mane(); ears(true); };
  // ----- order -----
  const front = arms.filter((a) => a.d >= -4).sort((a, b) => a.d - b.d), high = (a) => a.v[2][1] < SHY - 60;
  if (cs >= -0.2) tail(); legs.forEach(drawLeg); arms.filter((a) => a.d < -4).sort((a, b) => a.d - b.d).forEach(drawArm);
  if (cs < -0.3) { if (hback) inHead(head); drawBody(); tail(); skirt(); if (hback) inHead(mane); front.forEach(drawArm); if (!hback) inHead(head); }
  else { drawBody(); if (cs < -0.2) tail(); skirt(); front.filter((a) => !high(a)).forEach(drawArm); inHead(head); front.filter(high).forEach(drawArm); }
  g.restore(); };

// ---------- the giant owl: أم الصلفوطي ----------
// cast entry: { rig: "bird", fur, breast, disc, wings, feet, tufts, shawl, size, mon: { eyes, eyeK, nose, teeth } (a face with a mouth and teeth; mon.beak + mon.fangs give a beak instead), browCol }
const bird = (g, c, o = {}) => {
  const { expr = "neutral", look = 0, headTilt = 0, view = 0, run = 0 } = o, wk = o.walk, fly = o.pose === "fly", sp = o.wing ?? (fly ? 1 : 0.12), flap = o.flap ?? 0;
  const th = normA(view * D2R), sn = Math.sin(th), cs = Math.cos(th), asn = Math.abs(sn), X = (x, z) => x * cs + z * sn, Z = (x, z) => z * cs - x * sn;
  const col = c.fur ?? "#8a5a34", dk = mulc(col, 0.66), wc = c.wings ?? mulc(col, 0.86), fc = c.feet ?? "#f2b23b", S = c.size ?? 1;
  g.save(); g.scale(S, S); if (o.squash) g.scale(1 + o.squash, 1 - o.squash); if (o.lean) g.rotate(o.lean * D2R * sn);
  const bob = wk == null ? 0 : -7 * Math.abs(Math.sin(2 * Math.PI * wk)), BCY = -322 + bob, BRY = 212, BRX0 = 160, BRX = BRX0 - 14 * asn, HY = -600 + bob, HRY = 126;
  // ----- legs: feathered thighs, yellow shanks, talons (tucked up when flying) -----
  const legs = [-1, 1].map((s) => { let ft, kn = [s * 68, -126 + bob, 10];
    if (fly) ft = [s * 60, -62, -46]; else if (wk == null) ft = [s * 72, 0, 10]; else { const p = 2 * Math.PI * (wk + (s > 0 ? 0.5 : 0)), sw = Math.max(0, Math.sin(p)); ft = [s * 72, -30 * sw, -34 * Math.cos(p) * (1 + run)]; }
    return { s, kn, ft, d: Z(ft[0], ft[2]) }; }).sort((a, b) => a.d - b.d);
  const drawLeg = ({ s, kn, ft }) => { const k = [X(kn[0], kn[2]), kn[1]], f = [X(ft[0], ft[2]), ft[1]]; fat(g, [[k[0], k[1] + 20], [f[0], f[1] - 18]], 26, 20, fc, 8); clawFoot(g, f, fly ? (x, z) => X(x, -z * 0.5) : X, fc, fly ? 1 : 1.35);
    const q = sup(k[0], k[1], 50, 58, 2.2, 2.6, 30); softShade(g, q, k[0], k[1], 60, col, dk); P(g, q); fillLine(g, null, 7, FC); for (const d of [-18, 0, 18]) line(g, [[k[0] + d - 7, k[1] + 24], [k[0] + d, k[1] + 36], [k[0] + d + 7, k[1] + 24]], 3.4, dk); };
  const tail = () => { for (const kk of [-1, 1, 0]) { const b0 = [X(kk * 22, -128), BCY + BRY - 70], t = [X(kk * 50, -214), BCY + BRY + 58 - Math.abs(kk) * 16], w = 26, dx = t[0] - b0[0], dy = t[1] - b0[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l * w, ny = dx / l * w, q = [[b0[0] - nx * 0.6, b0[1] - ny * 0.6], ...qc([b0[0] - nx * 0.6, b0[1] - ny * 0.6], [(b0[0] + t[0]) / 2 - nx * 1.5, (b0[1] + t[1]) / 2 - ny * 1.5], t), ...qc(t, [(b0[0] + t[0]) / 2 + nx * 1.5, (b0[1] + t[1]) / 2 + ny * 1.5], [b0[0] + nx * 0.6, b0[1] + ny * 0.6])];
    softShade(g, q, b0[0], b0[1], 120, wc, mulc(wc, 0.66)); P(g, q); fillLine(g, null, 7, FC); line(g, [b0, [b0[0] + dx * 0.86, b0[1] + dy * 0.86]], 3.4, mulc(wc, 0.6)); } };
  // ----- wings: a fan of flight feathers; folded they hang at the sides, spread they carry her -----
  const fan = (ax, ay, dir, Ln, angDeg, D) => { const ang = angDeg * D2R, ca = Math.cos(ang), sa = Math.sin(ang), M = ([x, y]) => [ax + dir * (x * ca - y * sa), ay + x * sa + y * ca], n = 6, edge = (t) => [Ln * t, 18 + D * Math.sin(Math.PI * Math.pow(t, 0.72))], lead = qc([0, -16], [Ln * 0.5, -46 - 26 * sp], [Ln, 6], 12), raw = [...lead];
    for (let j = 2 * n - 1; j >= 0; j--) { const e = edge(j / (2 * n)); raw.push([e[0], e[1] - (j % 2 ? 0 : 20)]); } const pts = raw.map(M); softShade(g, pts, ax + dir * Ln * 0.4, ay + 30, Ln * 1.1, wc, mulc(wc, 0.64));
    clip(g, pts, () => { const cov = [...lead.map(([x, y]) => M([x, y - 6])), ...[...lead].reverse().map(([x, y]) => M([x, y + 30 + D * 0.28 * Math.sin(Math.PI * x / Ln)]))]; P(g, cov); fillLine(g, mulc(wc, 1.24), 3.4, mulc(wc, 0.6)); });
    for (let i = 1; i < n; i++) { const t = (2 * i - 1) / (2 * n), a = lead[Math.round(t * 12 * 0.9)], e = edge(t); line(g, [M([a[0], a[1] + 34 + D * 0.24]), M([e[0], e[1] - 10])], 3.4, mulc(wc, 0.6)); } P(g, pts); fillLine(g, null, 8, FC); };
  const wings = () => { for (const s of [-1, 1]) { const wx = s * cs - 0.4 * sn, dir = Math.sign(wx) || s; fan(X(s * (BRX0 - 26), -30), BCY - BRY * 0.5, dir, (150 + 180 * sp) * Math.max(0.3, Math.abs(wx)), 70 - 94 * sp + flap, 78 + 60 * sp); } };
  const sideWing = () => { if (asn <= 0.45) return; const f = sn < 0 ? -1 : 1, k2 = Math.min(1, (asn - 0.45) / 0.3);
    if (sp >= 0.5) { fan(-f * 20, BCY - BRY * 0.46, -f, 250 * k2 + 60, -52 + flap, 110); return; }
    const wxc = -f * 16, q = [[wxc - 70 * k2, BCY - BRY * 0.56], ...qc([wxc - 70 * k2, BCY - BRY * 0.56], [wxc - 100 * k2, BCY + BRY * 0.3], [wxc - f * 60, BCY + BRY * 0.86]), ...qc([wxc - f * 60, BCY + BRY * 0.86], [wxc + 96 * k2, BCY + BRY * 0.3], [wxc + 70 * k2, BCY - BRY * 0.56])];
    softShade(g, q, wxc, BCY - 40, 220, wc, mulc(wc, 0.64)); for (const d of [-0.5, 0, 0.5]) line(g, qc([wxc + d * 78 * k2, BCY - BRY * 0.3], [wxc + d * 70 * k2, BCY + BRY * 0.2], [wxc - f * 52 + d * 20, BCY + BRY * 0.7]), 3.4, mulc(wc, 0.6)); P(g, q); fillLine(g, null, 8, FC); };
  // ----- body: feathers in rows, cream breast with chevrons -----
  const body = sup(0, BCY, BRX, BRY, 2.2, 2.4, 72).map(([x, y]) => { const t = (y - BCY) / BRY; return [x * (1 + 0.1 * t), y]; }), WB = BRX0 * 1.2, y0 = BCY - BRY - 10, y1 = BCY + BRY + 10;
  const rows = (k) => { k.fillStyle = col; k.fillRect(-WB - 4, y0, 2 * WB + 8, y1 - y0); for (let r = 0; r < 12; r++) { const y = y0 + 18 + r * 37, off = r % 2 ? 19 : 0; for (let x = -WB - 40 + off; x <= WB + 40; x += 38) line(k, qc([x, y], [x + 19, y + 30], [x + 38, y]), 3.6, mulc(col, r % 2 ? 0.62 : 1.34)); } };
  const tex = (k, back) => { rows(k); if (back) return; const q = sup(0, BCY + 20, 100, BRY * 0.74, 2, 2.4); P(k, q); fillLine(k, c.breast ?? "#efe1c2", 0); clip(k, q, () => { for (let r = 0; r < 9; r++) for (const dx of [-56, -19, 19, 56]) { const x = dx + (r % 2) * 18 - 9, y = BCY - BRY * 0.5 + r * 36; line(k, [[x - 11, y], [x, y + 14], [x + 11, y]], 4, mulc(col, 0.92)); } }); };
  const drawBody = () => { g.save(); P(g, body); g.clip(); wrapTurn(g, 0, WB, y0, y1, th, (k) => tex(k, false), 76 * D2R); if (cs < 0.86) wrapTurn(g, 4, WB, y0, y1, normA(th + Math.PI), (k) => tex(k, true)); bodyLight(g, BRX, BCY, BRY); g.restore(); inkRing(g, body, 13, 0.35, Math.PI * 0.5, FC); };
  const shawl = () => { if (!c.shawl) return; const ya = BCY - BRY * 0.97, yb = BCY - BRY * 0.34, wAt = (y) => { const t = (y - BCY) / BRY; return BRX * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(t), 2.3)), 1 / 2.3) * (1 + 0.1 * t); }, wB = wAt(yb) + 16, sk = [[-wAt(ya + 30) - 6, ya + 30], ...qc([-wAt(ya + 30) - 6, ya + 30], [0, ya - 6], [wAt(ya + 30) + 6, ya + 30], 10)]; for (let i = 0; i <= 10; i++) sk.push([wB - i * wB / 5, (i % 2 ? yb + 26 : yb) + (i === 5 ? 12 : 0)]);
    const cols = c.patches ?? ["#8a4f9a", "#d9a436", "#c0453a", "#3f8f8a", "#7a5a3a"], patch = (k) => { k.fillStyle = cols[0]; k.fillRect(-WB - 4, ya - 24, 2 * WB + 8, yb - ya + 80); let i = 1; for (const [yy, hh, ox] of [[ya - 8, 74, 0], [ya + 66, 110, 34]]) for (let x = -WB - 34; x < WB; x += 70) { k.fillStyle = cols[i++ % cols.length]; k.fillRect(x + ox, yy, 70, hh); k.lineWidth = 3; k.strokeStyle = FC; k.strokeRect(x + ox, yy, 70, hh); k.setLineDash([6, 5]); k.strokeStyle = "rgba(255,248,230,0.85)"; k.lineWidth = 2.4; k.strokeRect(x + ox + 7, yy + 7, 56, hh - 14); k.setLineDash([]); } };
    g.save(); P(g, sk); g.clip(); wrapTurn(g, 0, WB, ya - 24, yb + 40, th, patch, 89 * D2R); if (cs < 0.86) wrapTurn(g, 4, WB, ya - 24, yb + 40, normA(th + Math.PI), patch); bodyLight(g, BRX, BCY, BRY); g.restore(); P(g, sk); fillLine(g, null, 8, FC); };
  // ----- head: turns all the way round on its own (headView) -----
  const hth = o.headView ? normA((view + o.headView) * D2R) : th, hsn = Math.sin(hth), hcs = Math.cos(hth), XH = (x, z) => x * hcs + z * hsn, thF = Math.sign(hth) * FACETURN(Math.abs(hth) / D2R) * D2R, hback = hcs < -0.2;
  const hrx = 152 - 6 * Math.abs(hsn), hp = sup(0, 0, hrx, HRY, 2.2, 2.25, 80), FS = c.faceK ?? 1.5, FY = c.faceY ?? 8, disc = c.disc ?? "#f3e6c8", tc = c.tufts ?? dk;
  const head = () => { g.save(); g.translate(sn * 14, HY); if (headTilt) { g.translate(0, 110); g.rotate(headTilt * D2R); g.translate(0, -110); }
    softShade(g, hp, 0, 0, 160, col, dk); if (hback) clip(g, hp, () => { for (let r = 0; r < 5; r++) for (let x = -160 + (r % 2) * 19; x <= 160; x += 38) line(g, qc([x, -80 + r * 36], [x + 19, -52 + r * 36], [x + 38, -80 + r * 36]), 3.6, mulc(col, r % 2 ? 0.62 : 1.34)); }); inkRing(g, hp, 15, 0.35, Math.PI * 0.5, FC);
    if (hcs > -0.8) { g.save(); P(g, hp); g.clip(); wrapTurn(g, 2, hrx * 1.04, -HRY - 14, HRY + 18, thF, (k) => { k.save(); k.translate(0, FY); k.scale(FS, FS); const ex = 27 + ((c.mon.eyeK ?? 1) - 1) * 14;
        const lobes = [-1, 1].map((s) => sup(s * (ex + 6), -8, 47, 46, 2, 2, 40)), chin = c.mon.beak ? [[-44, 14], [44, 14], [0, 62]] : sup(0, 36, 70, 42, 2.2, 2.4, 40); for (const q of [...lobes, chin]) { P(k, q); fillLine(k, null, 10, mulc(col, 0.46)); } for (const q of [...lobes, chin]) { P(k, q); fillLine(k, disc, 0); }
        for (const s of [-1, 1]) for (let a = 0; a < 5; a++) { const t = (s > 0 ? -0.9 : Math.PI - 0.9 + 1.8) + (a - 2) * 0.42 * (s > 0 ? 1 : -1); line(k, [[s * (ex + 6) + Math.cos(t) * 33, -8 + Math.sin(t) * 33], [s * (ex + 6) + Math.cos(t) * 43, -8 + Math.sin(t) * 42]], 2.4, mulc(disc, 0.7)); }
        face(k, 0, 0, monExpr(expr), look, { blink: o.blink, talk: 0, browCol: c.browCol ?? "#3a2414" }); monFace(k, c.mon, expr, look, o); k.restore(); }); g.restore(); inkRing(g, hp, 15, 0.35, Math.PI * 0.5, FC); }
    if (!c.mon.beak && c.mon.nose && Math.cos(thF) > -0.2) { const s2 = Math.sin(thF), nx = (hrx * 0.98 + 14 * Math.abs(s2)) * s2 * 0.985, r = c.mon.noseR ?? 19, ny = FY + 11 * FS; ell(g, nx, ny, r, r * 0.92, c.mon.nose, 5.5); ell(g, nx - r * 0.34, ny - r * 0.36, r * 0.26, r * 0.2, "rgba(255,255,255,0.8)", 0); }
    if (c.mon.beak && Math.cos(thF) > -0.2) { const s2 = Math.sin(thF), c2 = Math.cos(thF), nx = (hrx * 0.5 + 60 * Math.abs(s2)) * s2, w = 15 + 11 * Math.abs(c2), tx = nx + 30 * s2, yb = FY + 12, op = o.talk ? (o.talk > 0.5 ? 20 : 10) : 0, bk = c.mon.beak;
      if (c.mon.fangs) for (const s of [-1, 1]) { const fx = nx + s * (w + 9) * Math.max(0.25, Math.abs(c2)); if (s * s2 > 0.5) continue; P(g, [[fx - 8, yb + 16], [fx + 8, yb + 16], [fx + s * 2, yb + 52 + op]]); fillLine(g, "#fffdf2", 4, FC); }
      if (op) { P(g, [[nx - w * 0.7, yb + 26], [nx + w * 0.7, yb + 26], [tx * 0.98, yb + 46 + op]]); fillLine(g, mulc(bk, 0.72), 5, FC); }
      const up = [[nx - w, yb], ...qc([nx - w, yb], [nx, yb - 22], [nx + w, yb]), ...qc([nx + w, yb], [nx + w * 0.5 + 12 * s2, yb + 34], [tx, yb + 54]), ...qc([tx, yb + 54], [nx - w * 0.5 + 12 * s2, yb + 34], [nx - w, yb])]; softShade(g, up, nx, yb + 12, 46, bk, mulc(bk, 0.74)); P(g, up); fillLine(g, null, 6.5, FC); line(g, [[nx - 4 + 5 * s2, yb + 4], [nx - 2 + 6 * s2, yb + 12]], 3.4, FC); }
    for (const s of [-1, 1]) { const tx = XH(s * 98, 0), sg = Math.sign(s * hcs) || s, d = sg * Math.max(0.3, Math.abs(hcs)), q = [[tx - sg * 34, -84], ...qc([tx - sg * 34, -84], [tx + d * 8 - sg * 16, -150], [tx + d * 54, -196]), ...qc([tx + d * 54, -196], [tx + d * 44 + sg * 18, -124], [tx + sg * 32, -78])]; softShade(g, q, tx, -140, 90, tc, mulc(tc, 0.7)); P(g, q); fillLine(g, null, 8, FC); line(g, qc([tx, -96], [tx + d * 18, -136], [tx + d * 40, -168]), 3.6, mulc(tc, 1.6)); }
    g.save(); g.globalAlpha = 0.42; line(g, qc([-108, -58], [-90, -104], [-44, -114]), 9, "#ffffff"); g.restore(); g.restore(); };
  // ----- order -----
  if (cs < -0.3) { if (hback) head(); legs.forEach(drawLeg); drawBody(); tail(); wings(); shawl(); if (!hback) head(); }   // a head turned back to the camera goes on top
  else { tail(); if (cs >= -0.2) wings(); legs.forEach(drawLeg); drawBody(); if (cs < -0.2) wings(); sideWing(); shawl(); head(); }
  g.restore(); };
const RIGS = { beast, bird };
