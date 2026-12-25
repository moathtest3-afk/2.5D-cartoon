export const INK = "#241726";
export const SKIN = "#ffe2c2";
const WHITE = "#ffffff";
const MOUTH = "#5a1e28";
const TONGUE = "#e86e78";
const SH_SKIN = [
    0.96,
    0.86,
    0.84
];
const SH_CLOTH = [
    0.64,
    0.66,
    0.74
];
const SH_FELT = [
    0.62,
    0.62,
    0.7
];
const rad = (d)=>d * Math.PI / 180;
const clamp = (x, a, b)=>Math.max(a, Math.min(b, x));
export const mul = (c, m)=>{
    const n = parseInt(c.slice(1), 16);
    const ch = (v, k)=>Math.min(255, Math.round(v * k)).toString(16).padStart(2, "0");
    return `#${ch(n >> 16 & 255, m[0])}${ch(n >> 8 & 255, m[1])}${ch(n & 255, m[2])}`;
};
export const shade = (c, k)=>mul(c, [
        k,
        k,
        k
    ]);
export const mix = (a, b, t)=>{
    const A = parseInt(a.slice(1), 16), B = parseInt(b.slice(1), 16);
    const ch = (s)=>Math.round((A >> s & 255) * (1 - t) + (B >> s & 255) * t).toString(16).padStart(2, "0");
    return `#${ch(16)}${ch(8)}${ch(0)}`;
};
const rnd = (seed, k)=>{
    const x = Math.sin(seed * 127.1 + k * 311.7) * 43758.5453;
    return x - Math.floor(x);
};
const rotPts = (pts, a, cx, cy)=>pts.map(([x, y])=>[
            cx + (x - cx) * Math.cos(a) - (y - cy) * Math.sin(a),
            cy + (x - cx) * Math.sin(a) + (y - cy) * Math.cos(a)
        ]);
const rotAbout = (q, a, c)=>rotPts([
        q
    ], a, c[0], c[1])[0];
const lerp2 = (a, b, t)=>[
        a[0] + (b[0] - a[0]) * t,
        a[1] + (b[1] - a[1]) * t
    ];
const curve = (a, k, b, n = 10)=>{
    const c = [
        2 * k[0] - (a[0] + b[0]) / 2,
        2 * k[1] - (a[1] + b[1]) / 2
    ], out = [];
    for(let i = 0; i <= n; i++){
        const t = i / n, s = 1 - t;
        out.push([
            s * s * a[0] + 2 * s * t * c[0] + t * t * b[0],
            s * s * a[1] + 2 * s * t * c[1] + t * t * b[1]
        ]);
    }
    return out;
};
export const RIFLEMAN = {
    jacket: "#357650",
    pants: "#3d4440",
    boots: INK,
    hat: "shako",
    belt: "#f1efe6",
    buttons: "#d9dde0",
    rifle: true
};
export const OFFICER = {
    ...RIFLEMAN,
    hat: "shako_tall",
    buttons: "#e8c45a",
    sash: "#c0353a",
    sword: true,
    moustache: "#4a3020",
    rifle: false,
    belt: null,
    build: "stout"
};
export const KID = {
    jacket: "#f08a2c",
    pants: "#3b5b9a",
    boots: "#f4f1ea",
    hat: "cap",
    cap: "#e2453c",
    build: "kid"
};
export const PARENT = {
    jacket: "#7b5ac9",
    pants: "#3b3f52",
    boots: "#5a3b2a",
    hat: "hair",
    hair: "#5a3b2a"
};
export const SKINS = [
    SKIN,
    "#f5c9a0",
    "#ecd0b6",
    "#c99067"
];
export const soldier = (v = 0, extra = {})=>{
    const o = {
        ...RIFLEMAN,
        skin: SKINS[v % 4]
    };
    if (v % 4 === 1) o.moustache = "#4a3426";
    if (v % 4 === 3) o.moustache = "#2a201a";
    return {
        ...o,
        ...extra
    };
};
export const townsfolk = (v = 0)=>{
    const coats = [
        "#3f6fb5",
        "#8c3b4a",
        "#5d7a3a",
        "#b5653f",
        "#2f5f6a",
        "#7b5ac9"
    ];
    const o = {
        jacket: coats[v % 6],
        pants: "#3b3f52",
        boots: "#4a3426",
        skin: SKINS[v % 4]
    };
    return v % 2 ? {
        ...o,
        hat: "bonnet",
        dress: [
            "#d9a441",
            "#c25a7a",
            "#5a8fc2"
        ][v % 3]
    } : {
        ...o,
        hat: "tophat"
    };
};
export class Pen {
    g;
    ol = 12;
    rot = null;
    constructor(g){
        this.g = g;
    }
    P(x, y) {
        if (!this.rot) return [
            x,
            y
        ];
        const r = this.rot, a = r[0], cx = r[1], cy = r[2], dx = r.length > 3 ? r[3] : 0, dy = r.length > 4 ? r[4] : 0, c = Math.cos(a), s = Math.sin(a);
        return [
            cx + (x - cx) * c - (y - cy) * s + dx,
            cy + (x - cx) * s + (y - cy) * c + dy
        ];
    }
    path(pts, close) {
        const g = this.g;
        g.beginPath();
        pts.forEach((p, i)=>{
            const [x, y] = this.P(p[0], p[1]);
            if (i) g.lineTo(x, y);
            else g.moveTo(x, y);
        });
        if (close) g.closePath();
    }
    poly(pts, fill, ol) {
        const g = this.g, w = ol ?? this.ol;
        this.path(pts, true);
        if (fill) {
            g.fillStyle = fill;
            g.fill();
        }
        if (w) {
            g.lineWidth = w;
            g.strokeStyle = INK;
            g.lineJoin = "round";
            g.stroke();
        }
    }
    ell(cx, cy, rx, ry, fill, ol, a0 = 0, a1 = 360, rot = 0) {
        this.poly(ellPts(cx, cy, rx, ry, a0, a1, rot), fill, ol);
    }
    line(pts, fill, w, ink = true) {
        const g = this.g;
        g.lineCap = "round";
        g.lineJoin = "round";
        if (ink) {
            this.path(pts, false);
            g.strokeStyle = INK;
            g.lineWidth = w + 2 * this.ol * 0.9;
            g.stroke();
        }
        this.path(pts, false);
        g.strokeStyle = fill;
        g.lineWidth = w;
        g.stroke();
    }
    stroke(pts, w, fill = INK) {
        const g = this.g;
        g.lineCap = "round";
        g.lineJoin = "round";
        this.path(pts, false);
        g.strokeStyle = fill;
        g.lineWidth = w;
        g.stroke();
    }
    arc(cx, cy, rx, ry, a0, a1, w, fill = INK) {
        const pts = [];
        for(let i = 0; i <= 24; i++)pts.push([
            cx + rx * Math.cos(rad(a0 + (a1 - a0) * i / 24)),
            cy + ry * Math.sin(rad(a0 + (a1 - a0) * i / 24))
        ]);
        this.stroke(pts, w, fill);
    }
    dot(cx, cy, r, fill = INK) {
        const [x, y] = this.P(cx, cy);
        this.g.beginPath();
        this.g.arc(x, y, r, 0, Math.PI * 2);
        this.g.fillStyle = fill;
        this.g.fill();
    }
    clip(pts, fn) {
        const g = this.g;
        g.save();
        this.path(pts, true);
        g.clip();
        fn();
        g.restore();
    }
    shadedFill(pts, base, shadow, light, R, shift = 0.45, r0 = 1.05, r1 = 1.25) {
        const g = this.g, n = pts.length;
        let cx = 0, cy = 0;
        for (const [x, y] of pts){
            cx += x / n;
            cy += y / n;
        }
        const [gx, gy] = this.P(cx + Math.cos(light) * shift * R, cy + Math.sin(light) * shift * R);
        const gr = g.createRadialGradient(gx, gy, 0, gx, gy, r1 * R);
        gr.addColorStop(0, base);
        gr.addColorStop(r0 / r1, base);
        gr.addColorStop(1, shadow);
        this.path(pts, true);
        g.fillStyle = gr;
        g.fill();
    }
    gradFill(pts, base, shadow, light, flat = 0.22) {
        const g = this.g, dx = Math.cos(light), dy = Math.sin(light), n = pts.length;
        let cx = 0, cy = 0, lo = Infinity, hi = -Infinity;
        for (const [x, y] of pts){
            cx += x / n;
            cy += y / n;
            const d = x * dx + y * dy;
            lo = Math.min(lo, d);
            hi = Math.max(hi, d);
        }
        const dc = cx * dx + cy * dy;
        const [ax, ay] = this.P(cx + dx * (hi - dc), cy + dy * (hi - dc)), [bx, by] = this.P(cx + dx * (lo - dc), cy + dy * (lo - dc));
        const gr = g.createLinearGradient(ax, ay, bx, by);
        gr.addColorStop(0, base);
        gr.addColorStop(flat, base);
        gr.addColorStop(1, shadow);
        this.path(pts, true);
        g.fillStyle = gr;
        g.fill();
    }
    inkRing(pts, w0, thick, k = 0.45, col = INK) {
        const n = pts.length;
        let cx = 0, cy = 0;
        for (const [x, y] of pts){
            cx += x / n;
            cy += y / n;
        }
        const out = [], inn = [];
        pts.forEach((q, i)=>{
            const a = pts[(i + n - 1) % n], b = pts[(i + 1) % n];
            let nx = b[1] - a[1], ny = a[0] - b[0];
            const l = Math.hypot(nx, ny) || 1;
            nx /= l;
            ny /= l;
            const h = 0.5 * w0 * (1 + k * Math.cos(Math.atan2(q[1] - cy, q[0] - cx) - thick));
            out.push([
                q[0] + nx * h,
                q[1] + ny * h
            ]);
            inn.push([
                q[0] - nx * h,
                q[1] - ny * h
            ]);
        });
        const g = this.g;
        const trace = (r)=>{
            r.forEach(([x0, y0], i)=>{
                const [x, y] = this.P(x0, y0);
                if (i) g.lineTo(x, y);
                else g.moveTo(x, y);
            });
            g.closePath();
        };
        g.beginPath();
        trace(out);
        trace(inn.reverse());
        g.fillStyle = col;
        g.fill("evenodd");
    }
    band(pts, fill, w, rim, cap = "butt") {
        const g = this.g;
        g.lineCap = cap;
        g.lineJoin = "round";
        this.path(pts, false);
        g.strokeStyle = INK;
        g.lineWidth = w + 2 * rim;
        g.stroke();
        this.path(pts, false);
        g.strokeStyle = fill;
        g.lineWidth = w;
        g.stroke();
        g.lineCap = "round";
    }
}
const ellPts = (cx, cy, rx, ry, a0 = 0, a1 = 360, rot = 0, n = 48)=>{
    const r = rad(rot), pts = [];
    for(let i = 0; i <= n; i++){
        const a = rad(a0 + (a1 - a0) * i / n), x = rx * Math.cos(a), y = ry * Math.sin(a);
        pts.push([
            cx + x * Math.cos(r) - y * Math.sin(r),
            cy + x * Math.sin(r) + y * Math.cos(r)
        ]);
    }
    return pts;
};
const rrect = (x0, y0, x1, y1, r, n = 8)=>{
    const pts = [];
    for (const [cx, cy, a] of [
        [
            x1 - r,
            y0 + r,
            -90
        ],
        [
            x1 - r,
            y1 - r,
            0
        ],
        [
            x0 + r,
            y1 - r,
            90
        ],
        [
            x0 + r,
            y0 + r,
            180
        ]
    ])for(let i = 0; i <= n; i++)pts.push([
        cx + r * Math.cos(rad(a + 90 * i / n)),
        cy + r * Math.sin(rad(a + 90 * i / n))
    ]);
    return pts;
};
const taper = (p, a, b, wa, wb, col = INK)=>{
    const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l, ny = dx / l;
    p.poly([
        [
            a[0] + nx * wa / 2,
            a[1] + ny * wa / 2
        ],
        [
            b[0] + nx * wb / 2,
            b[1] + ny * wb / 2
        ],
        [
            b[0] - nx * wb / 2,
            b[1] - ny * wb / 2
        ],
        [
            a[0] - nx * wa / 2,
            a[1] - ny * wa / 2
        ]
    ], col, 0);
    p.dot(a[0], a[1], wa / 2, col);
    p.dot(b[0], b[1], wb / 2, col);
};
export const blobPts = (cx, cy, B, n = 72)=>{
    const ph = [
        rnd(B.seed, 11),
        rnd(B.seed, 12),
        rnd(B.seed, 13)
    ].map((v)=>v * Math.PI * 2);
    const pts = [];
    for(let i = 0; i < n; i++){
        const t = i / n * Math.PI * 2, c = Math.cos(t), s = Math.sin(t), e = 2 / (s < 0 ? B.nTop : B.nBot);
        let X = Math.sign(c) * Math.abs(c) ** e;
        const Y = Math.sign(s) * Math.abs(s) ** e;
        X *= (1 + B.egg * Y) * (1 + B.asym * Math.sign(X));
        const r = 1 + B.noise * (Math.cos(2 * t + ph[0]) + 0.7 * Math.cos(3 * t + ph[1]) + 0.5 * Math.cos(4 * t + ph[2]));
        const x = B.a * X * r, y = B.b * Y * r;
        pts.push([
            cx + x * Math.cos(B.rot) - y * Math.sin(B.rot),
            cy + x * Math.sin(B.rot) + y * Math.cos(B.rot)
        ]);
    }
    return pts;
};
export const headBlob = (seed, a = 118, facing = 0)=>({
        a,
        b: a * (0.94 + 0.08 * (rnd(seed, 1) - 0.5)),
        nTop: 1.75 + 0.3 * (rnd(seed, 2) - 0.5),
        nBot: 2.3 + 0.3 * (rnd(seed, 3) - 0.5),
        egg: -0.12 + 0.06 * (rnd(seed, 4) - 0.5),
        asym: (0.06 + 0.04 * rnd(seed, 5)) * (facing || (rnd(seed, 6) < 0.5 ? -1 : 1)),
        rot: rad(8 * (rnd(seed, 7) - 0.5)),
        noise: 0.008,
        seed
    });
export const thickAngle = (light)=>Math.atan2(-Math.sin(light) + 0.8, -Math.cos(light));
const DEF_LIGHT = rad(-120);
const FACE = {
    neutral: {
        eye: [
            "lid",
            "lid"
        ],
        brow: [
            0,
            -1
        ],
        mouth: "dash"
    },
    stern: {
        eye: [
            "lid",
            "lid"
        ],
        brow: [
            3,
            -2
        ],
        mouth: "frown"
    },
    grin: {
        eye: [
            "happy",
            "happy"
        ],
        brow: [
            -3,
            -3
        ],
        mouth: "grin"
    },
    laugh: {
        eye: [
            "squeeze",
            "squeeze"
        ],
        brow: [
            -4,
            -4
        ],
        mouth: "laugh"
    },
    whistle: {
        eye: [
            "dash",
            "dash"
        ],
        brow: [
            -2,
            -4
        ],
        mouth: "o"
    },
    nervous: {
        eye: [
            "small",
            "small"
        ],
        brow: [
            -3,
            2
        ],
        mouth: "wave"
    },
    shock: {
        eye: [
            "shock",
            "shock"
        ],
        brow: [
            -7,
            -6
        ],
        mouth: "O"
    },
    relief: {
        eye: [
            "happy",
            "happy"
        ],
        brow: [
            -2,
            1
        ],
        mouth: "smileWide"
    },
    relief_open: {
        eye: [
            "happy",
            "happy"
        ],
        brow: [
            -2,
            1
        ],
        mouth: "grin"
    },
    dazed: {
        eye: [
            "spiral",
            "spiral"
        ],
        brow: [
            -3,
            2
        ],
        mouth: "wave"
    },
    pained: {
        eye: [
            "squeeze",
            "lid"
        ],
        brow: [
            -3,
            2
        ],
        mouth: "teeth"
    },
    smile: {
        eye: [
            "dot",
            "dot"
        ],
        brow: [
            0,
            -1
        ],
        mouth: "smirk"
    },
    smile_closed: {
        eye: [
            "happy",
            "happy"
        ],
        brow: [
            0,
            -1
        ],
        mouth: "smile"
    },
    lick: {
        eye: [
            "dot",
            "dot"
        ],
        brow: [
            0,
            -1
        ],
        mouth: "lick"
    }
};
const halfLid = (k)=>k === "dot" || k === "small" ? "lid" : k === "lid" ? "slit" : k === "shock" ? "shockHalf" : k;
const eyeKind = (k, lid)=>lid >= 1 && k !== "happy" && k !== "squeeze" && k !== "spiral" ? "dash" : lid > 0 ? halfLid(k) : k;
const lidOf = (b)=>b === true ? 1 : Number(b) || 0;
const eye = (p, kind, x, ey, u, side, look, skin)=>{
    const lx = x + look * 3 * u, lw = 3.8 * u;
    switch(kind){
        case "dot":
            p.ell(lx, ey, 3.8 * u, 5.5 * u, INK, 0);
            break;
        case "small":
            p.ell(lx, ey, 3 * u, 4.4 * u, INK, 0);
            break;
        case "lid":
            p.ell(lx, ey - u, 7 * u, 6 * u, INK, 0, 0, 180);
            p.stroke([
                [
                    x - 9 * u,
                    ey - u
                ],
                [
                    x + 9 * u,
                    ey - u
                ]
            ], lw);
            break;
        case "slit":
            p.ell(lx, ey, 7 * u, 2.6 * u, INK, 0, 0, 180);
            p.stroke([
                [
                    x - 9 * u,
                    ey
                ],
                [
                    x + 9 * u,
                    ey
                ]
            ], lw);
            break;
        case "happy":
            p.arc(x, ey + 3 * u, 8 * u, 6 * u, 200, 340, lw);
            break;
        case "dash":
            p.stroke([
                [
                    x - 8.5 * u,
                    ey
                ],
                [
                    x + 8.5 * u,
                    ey
                ]
            ], lw);
            break;
        case "squeeze":
            p.stroke([
                [
                    x + 6 * u * side,
                    ey - 5 * u
                ],
                [
                    x - 6 * u * side,
                    ey
                ],
                [
                    x + 6 * u * side,
                    ey + 5 * u
                ]
            ], lw);
            break;
        case "shock":
        case "shockHalf":
            p.ell(x, ey, 11 * u, 11 * u, WHITE, 2.6 * u);
            p.dot(lx - side * 1.5 * u, ey + 1.5 * u, 3 * u);
            if (kind === "shockHalf") {
                p.ell(x, ey, 11 * u, 11 * u, skin, 0, 180, 360);
                p.stroke([
                    [
                        x - 11 * u,
                        ey
                    ],
                    [
                        x + 11 * u,
                        ey
                    ]
                ], 2.6 * u);
            }
            break;
        default:
            {
                const s = [];
                for(let t = 1; t < 15; t++)s.push([
                    x + Math.cos(t * 0.9) * t * 0.55 * u,
                    ey + Math.sin(t * 0.9) * t * 0.55 * u
                ]);
                p.stroke(s, 2.4 * u);
            }
    }
};
const dmouth = (p, mx, y, rx, ry, u, tongue = false)=>{
    p.ell(mx, y, rx, ry, MOUTH, 0, 0, 180);
    p.clip([
        [
            mx - rx,
            y
        ],
        [
            mx + rx,
            y
        ],
        [
            mx + rx,
            y + 3 * u
        ],
        [
            mx - rx,
            y + 3 * u
        ]
    ], ()=>p.ell(mx, y, rx, ry, WHITE, 0, 0, 180));
    if (tongue) p.ell(mx + 2 * u, y + 0.62 * ry, 0.4 * rx, 0.28 * ry, TONGUE, 0);
    p.ell(mx, y, rx, ry, null, 3 * u, 0, 180);
};
const mouth = (p, kind, mx, my, u, k = 1)=>{
    const mw = 4 * u;
    switch(kind){
        case "dash":
            p.stroke([
                [
                    mx - 5.5 * u * k,
                    my
                ],
                [
                    mx + 5.5 * u * k,
                    my - 0.8 * u
                ]
            ], mw);
            break;
        case "frown":
            p.arc(mx, my + 3 * u, 6.5 * u * k, 3.5 * u, 200, 340, mw);
            break;
        case "smirk":
            p.arc(mx + u, my - 3 * u, 7 * u * k, 4 * u, 10, 150, mw);
            break;
        case "smile":
            p.arc(mx, my - 3 * u, 8 * u * k, 4.5 * u, 20, 160, mw);
            break;
        case "smileWide":
            p.arc(mx, my - 4 * u, 11 * u * k, 6 * u, 15, 165, mw);
            break;
        case "grin":
            dmouth(p, mx, my - u, 12 * u * k, 8 * u, u);
            break;
        case "laugh":
            dmouth(p, mx, my, 16 * u * k, 11 * u, u, true);
            break;
        case "o":
            p.ell(mx + 4 * u, my, 3.5 * u, 4 * u, MOUTH, 2.8 * u);
            break;
        case "O":
            p.ell(mx, my + 2 * u, 9 * u * k, 11 * u, MOUTH, 3.2 * u);
            break;
        case "wave":
            {
                const s = [];
                for(let i = 0; i <= 12; i++)s.push([
                    mx - 9 * u * k + i * 1.5 * u * k,
                    my + 1.5 * u * Math.sin(i * 1.3)
                ]);
                p.stroke(s, 3 * u);
                break;
            }
        case "teeth":
            p.poly([
                [
                    mx - 12 * u * k,
                    my - 4 * u
                ],
                [
                    mx + 12 * u * k,
                    my - 4 * u
                ],
                [
                    mx + 11 * u * k,
                    my + 4 * u
                ],
                [
                    mx - 11 * u * k,
                    my + 4 * u
                ]
            ], WHITE, 3 * u);
            for (const j of [
                -1,
                0,
                1
            ])p.stroke([
                [
                    mx + j * 6 * u * k,
                    my - 4 * u
                ],
                [
                    mx + j * 6 * u * k,
                    my + 4 * u
                ]
            ], 1.5 * u);
            break;
        case "lick":
            p.arc(mx, my - 3 * u, 8 * u * k, 4.5 * u, 20, 160, mw);
            p.ell(mx + 6 * u * k, my + 3 * u, 3.6 * u, 4.6 * u, TONGUE, 2.4 * u);
            break;
    }
};
const faceFront = (p, cx, cy, W, expr, facing, look, lid, brim, skin, moustache, stout = false)=>{
    const u = W / 100, F = FACE[expr], fx = cx + 7 * u * facing;
    const ex = (F.eye[0] === "shock" ? 12 : 13) * u, ey = cy;
    for (const side of [
        -1,
        1
    ]){
        const x = fx + side * ex;
        const kind = eyeKind(F.eye[(facing ? side === facing : side > 0) ? 1 : 0], lid);
        eye(p, kind, x, ey, u, side, look, skin);
        const [dI, dO] = F.brow, by = ey - (brim ? 17 : 20) * u;
        if (kind === "shock" || kind === "shockHalf") p.arc(x, by - 6 * u, 9 * u, 3 * u, 200, 340, 4 * u);
        else taper(p, [
            x - side * 8.5 * u,
            by + dI * u
        ], [
            x + side * 8.5 * u,
            by + dO * u
        ], 5 * u, 2.5 * u);
    }
    const mx = cx + 8 * u * facing, my = cy + 20 * u;
    mouth(p, F.mouth, mx, my, u);
    if (moustache) for (const s of [
        -1,
        1
    ])taper(p, [
        mx + s * 1.5 * u,
        cy + 12.5 * u
    ], [
        mx + s * (stout ? 19 : 15) * u,
        cy + (stout ? 10.5 : 15) * u
    ], stout ? 5.5 * u : 4.5 * u, 1.6 * u, moustache);
    if (expr === "nervous") p.ell(cx + 40 * u * (facing || 1), cy - 22 * u, 3 * u, 5 * u, "#9fd4ff", 2 * u);
};
const faceSide = (p, hx, hy, W, expr, lid, brim, skin, moustache, stout = false)=>{
    const u = W / 100, F = FACE[expr], ex = hx + 27 * u, ey = hy;
    const kind = eyeKind(F.eye[1], lid);
    eye(p, kind, ex, ey, u, 1, 0.6, skin);
    const by = ey - (brim ? 17 : 20) * u, [dI, dO] = F.brow;
    if (kind === "shock" || kind === "shockHalf") p.arc(ex, by - 6 * u, 9 * u, 3 * u, 200, 340, 4 * u);
    else taper(p, [
        ex + 8 * u,
        by + dI * u
    ], [
        ex - 7 * u,
        by - u + dO * u
    ], 5 * u, 2.5 * u);
    p.stroke([
        [
            hx + 44 * u,
            hy + 4 * u
        ],
        [
            hx + 47.5 * u,
            hy + 9 * u
        ],
        [
            hx + 43 * u,
            hy + 10 * u
        ]
    ], 3 * u);
    mouth(p, F.mouth, hx + 33 * u, hy + 21 * u, u, 0.62);
    if (moustache) taper(p, [
        hx + 41 * u,
        hy + 13.5 * u
    ], [
        hx + 25 * u,
        hy + (stout ? 11.5 : 16) * u
    ], stout ? 5.5 * u : 4.5 * u, 1.6 * u, moustache);
    if (expr === "nervous") p.ell(hx - 30 * u, hy - 24 * u, 3 * u, 5 * u, "#9fd4ff", 2 * u);
};
const BONNET = "#e9cf8f", BONNET_BRIM = "#d6b46a";
const hatBehind = (p, o, H, cx, hc, light, thick, ow, side)=>{
    if (o.hat !== "bonnet") return;
    const bb = blobPts(cx - (side ? 12 : 0) * (H.a / 50), hc - 0.07 * 2 * H.b, {
        ...H,
        a: H.a * 1.17,
        b: H.b * 1.13,
        asym: 0,
        egg: 0.04,
        seed: H.seed + 3
    });
    p.shadedFill(bb, BONNET, mul(BONNET, SH_CLOTH), light, H.a * 1.17);
    p.inkRing(bb, ow * 0.85, thick);
};
const hatOn = (p, o, hp, H, cx, hc, light, seed, facing, side)=>{
    const W = 2 * H.a, HH = 2 * H.b, u = W / 100, crown = hc - H.b, ow = 0.85 * 5 * u;
    const a = H.rot + rad(4 * (rnd(seed, 20) - 0.5));
    const R = (pts)=>rotPts(pts, a, cx, hc);
    const sag = (yb, wb)=>{
        const base = [];
        for(let i = 0; i <= 12; i++){
            const t = i / 12;
            base.push([
                cx + wb * (2 * t - 1),
                yb + 3 * u * (1 - (2 * t - 1) ** 2)
            ]);
        }
        return base;
    };
    if (o.hat === "shako" || o.hat === "shako_tall") {
        const tall = o.hat === "shako_tall", yb = crown + 0.25 * HH, ht = (tall ? 0.66 : 0.56) * HH, wb = 46 * u, wt = 52 * u;
        const body = R([
            ...sag(yb, wb).reverse(),
            [
                cx - wt,
                yb - ht
            ],
            [
                cx + wt,
                yb - ht
            ]
        ]);
        p.shadedFill(body, "#3a3d47", "#24262d", light, wt, 0.4);
        if (tall) p.clip(body, ()=>p.band(R([
                [
                    cx - wt - 5 * u,
                    yb - ht + 0.07 * HH
                ],
                [
                    cx + wt + 5 * u,
                    yb - ht + 0.07 * HH
                ]
            ]), "#e8c45a", 0.06 * HH, 1.5 * u));
        p.poly(body, null, ow);
        const deg = a * 180 / Math.PI;
        if (side) {
            p.poly(R([
                [
                    cx + 36 * u,
                    yb - 1 * u
                ],
                [
                    cx + 60 * u,
                    yb + 8 * u
                ],
                [
                    cx + 34 * u,
                    yb + 6 * u
                ]
            ]), "#16171b", 2.5 * u);
            const [tx, ty] = R([
                [
                    cx + 24 * u,
                    yb - ht - 6 * u
                ]
            ])[0];
            p.ell(tx, ty, 7 * u, 7 * u, "#2b7a4b", 2.5 * u);
        } else {
            const [px, py] = R([
                [
                    cx + 3 * u * facing,
                    yb + 3 * u
                ]
            ])[0];
            p.ell(px, py, 34 * u, 0.045 * HH, "#16171b", 2.5 * u, 0, 180, deg);
            const [bx, by] = R([
                [
                    cx,
                    yb - 0.45 * ht
                ]
            ])[0];
            p.ell(bx, by, 7 * u, 6 * u, tall ? "#e8c45a" : "#c9ccd2", 2 * u, 0, 360, deg);
            p.arc(bx, by, 3.5 * u, 2.8 * u, 200, 500, 1.6 * u);
            const [tx, ty] = R([
                [
                    cx,
                    yb - ht - 6 * u
                ]
            ])[0];
            p.ell(tx, ty, 7 * u, 7 * u, "#2b7a4b", 2.5 * u);
        }
    } else if (o.hat === "cap" || o.hat === "hair") {
        const cut = crown + (o.hat === "cap" ? 0.3 : 0.42) * HH;
        const keep = (x, y)=>y < cut || side && o.hat === "hair" && x < cx - 6 * u && y < hc + 0.42 * H.b;
        const n = hp.length, startIdx = Math.max(0, hp.findIndex(([x, y], i)=>keep(x, y) && !keep(hp[(i + n - 1) % n][0], hp[(i + n - 1) % n][1])));
        const arc = [
            ...hp.slice(startIdx),
            ...hp.slice(0, startIdx)
        ].filter(([x, y])=>keep(x, y)).map(([x, y])=>[
                cx + (x - cx) * 1.03,
                hc + (y - hc) * 1.03
            ]);
        if (arc.length < 3) return;
        if (o.hat === "hair") {
            const [x0, y0] = arc[arc.length - 1], [x1, y1] = arc[0];
            for(let i = 1; i < 6; i++)arc.push([
                x0 + (x1 - x0) * i / 6,
                y0 + (y1 - y0) * i / 6 + (i % 2 ? 4 * u : 0)
            ]);
        }
        const col = o.hat === "cap" ? o.cap : o.hair;
        p.shadedFill(arc, col, mul(col, SH_FELT), light, H.a, 0.35);
        p.poly(arc, null, ow);
        if (o.hat === "hair") {
            const s = side ? -1 : facing || 1;
            p.stroke([
                [
                    cx + s * 10 * u,
                    cut - 30 * u
                ],
                [
                    cx + s * 2 * u,
                    cut - 12 * u
                ]
            ], 1.2 * u);
        }
        if (o.hat === "cap") {
            const deg = a * 180 / Math.PI;
            if (side) p.poly(R([
                [
                    cx + 40 * u,
                    cut - 2 * u
                ],
                [
                    cx + 74 * u,
                    cut + 4 * u
                ],
                [
                    cx + 40 * u,
                    cut + 6 * u
                ]
            ]), shade(col, 0.8), ow);
            else {
                const s = facing || (rnd(seed, 21) < 0.5 ? -1 : 1), [px, py] = R([
                    [
                        cx + s * 4 * u,
                        cut + 1.5 * u
                    ]
                ])[0];
                p.ell(px, py, 32 * u, 0.06 * HH, shade(col, 0.8), ow, 0, 180, deg);
            }
        }
    } else if (o.hat === "tophat") {
        const yb = crown + 0.22 * HH, ht = 0.8 * HH, wb = 0.31 * W, wt = 0.33 * W, col = "#2e2a36";
        const body = R([
            ...sag(yb, wb).reverse(),
            [
                cx - wt,
                yb - ht
            ],
            [
                cx + wt,
                yb - ht
            ]
        ]);
        p.shadedFill(body, col, mul(col, SH_FELT), light, wt, 0.4);
        p.clip(body, ()=>p.band(R([
                [
                    cx - wt - 4 * u,
                    yb - 0.13 * HH
                ],
                [
                    cx + wt + 4 * u,
                    yb - 0.13 * HH
                ]
            ]), shade(o.jacket, 0.9), 0.14 * HH, 0.8 * u));
        p.poly(body, null, ow);
        const [bx, by] = R([
            [
                cx,
                yb + 1 * u
            ]
        ])[0];
        p.ell(bx, by, 0.45 * W, 0.05 * HH, "#1d1b22", ow, 0, 360, a * 180 / Math.PI);
    } else if (o.hat === "bonnet") {
        const [bx, by] = R([
            [
                cx + (side ? 6 * u : 0),
                crown + 0.16 * HH
            ]
        ])[0];
        p.arc(bx, by, 0.5 * W, 0.2 * HH, 200, 340, 7 * u, BONNET_BRIM);
        p.arc(bx, by, 0.5 * W + 3.5 * u, 0.2 * HH + 3.5 * u, 200, 340, 1.2 * u);
        const cy = hc + H.b * 0.98;
        p.stroke([
            [
                cx - 14 * u,
                cy - 4 * u
            ],
            [
                cx,
                cy + 2 * u
            ],
            [
                cx + 14 * u,
                cy - 4 * u
            ]
        ], 2 * u, BONNET_BRIM);
    }
};
const BUILD = {
    adult: {
        a: 118,
        torso: 1.1,
        legs: 1.4,
        tw: 0.8
    },
    stout: {
        a: 118,
        torso: 1.15,
        legs: 1.32,
        tw: 0.92
    },
    kid: {
        a: 112,
        torso: 0.85,
        legs: 1.0,
        tw: 0.72
    }
};
const footStroke = (p, a, b, w, col)=>{
    if (col !== INK) p.stroke([
        a,
        b
    ], w + 3, INK);
    p.stroke([
        a,
        b
    ], w, col);
};
export const bodyFront = (p, o, opts)=>{
    const { phase = 0, expr = "neutral", mode = "march", look = 0, blink = false, lift = 60, prop = null, tilt = 0, headTilt = 0, wave, light = DEF_LIGHT, facing = 0, seed = 1 } = opts;
    const Bd = BUILD[o.build ?? "adult"], skin = o.skin ?? SKIN, two = Math.PI * 2, lid = lidOf(blink);
    const H = headBlob(seed, Bd.a, facing), W = 2 * H.a, HH = 2 * H.b, u = W / 100;
    const tall = (1 + Bd.torso + Bd.legs) * HH, sole = 975;
    const bob = mode === "march" ? 0.025 * tall * Math.cos(2 * two * phase) : mode === "stroll" ? 0.015 * tall * Math.cos(2 * two * phase) : 0;
    const torsoBot = mode === "sit" ? sole - 0.2 * HH : sole - Bd.legs * HH + bob;
    const chin = torsoBot - Bd.torso * HH, hc = chin - H.b, crown = hc - H.b, hipY = torsoBot - 0.12 * HH;
    const thick = thickAngle(light), ow = 5 * u;
    const legCol = mix(o.pants, INK, 0.55), armCol = mix(o.jacket, INK, 0.5), footCol = o.boots;
    const legW = 5.8 * u, footW = 7.5 * u;
    p.rot = null;
    if (mode === "sit") {
        for (const side of [
            -1,
            1
        ]){
            const h = [
                300 + side * 15 * u,
                hipY
            ], k = [
                300 + side * 36 * u,
                hipY + 0.2 * HH
            ], f = [
                300 + side * 44 * u,
                sole - 8 * u
            ];
            p.stroke(curve(h, k, f), legW, legCol);
            footStroke(p, [
                f[0] - side * 2 * u,
                f[1]
            ], [
                f[0] + side * 12 * u,
                f[1] - 5 * u
            ], footW, footCol);
        }
    } else if (mode === "fall") {
        const legs = [
            [
                [
                    300 - 15 * u,
                    hipY
                ],
                [
                    300 - 46 * u,
                    hipY + 0.5 * HH
                ],
                [
                    300 - 70 * u,
                    hipY + 0.72 * HH
                ]
            ],
            [
                [
                    300 + 15 * u,
                    hipY
                ],
                [
                    300 + 50 * u,
                    hipY + 0.45 * HH
                ],
                [
                    300 + 76 * u,
                    hipY + 0.22 * HH
                ]
            ]
        ];
        legs.forEach(([h, k, f], i)=>{
            p.stroke(curve(h, k, f), legW, legCol);
            footStroke(p, f, [
                f[0] + (i ? 14 : -14) * u,
                f[1] + (i ? -6 : 4) * u
            ], footW, footCol);
        });
    } else if (o.dress) {
        for (const side of [
            -1,
            1
        ]){
            const fx = 300 + side * 12 * u, fy = sole - 4 * u;
            p.stroke([
                [
                    fx,
                    sole - 0.4 * HH
                ],
                [
                    fx + side * u,
                    fy
                ]
            ], legW, legCol);
            footStroke(p, [
                fx - side * 3 * u,
                fy
            ], [
                fx + side * 12 * u,
                fy + u
            ], footW, footCol);
        }
    } else {
        const L = mode === "march" ? lift * 1.25 : mode === "stroll" ? lift * 0.55 : 0;
        for (const [side, ph] of [
            [
                -1,
                0
            ],
            [
                1,
                0.5
            ]
        ]){
            const up = Math.max(0, Math.sin(two * (phase + ph))) * L;
            const hx = 300 + side * 15 * u, fx = 300 + side * 22 * u, fy = sole - 4 * u - up;
            const k = [
                (hx + fx) / 2 + side * (1.5 * u + up * 0.16),
                (hipY + fy) / 2 - up * 0.08
            ];
            p.stroke(curve([
                hx,
                hipY
            ], k, [
                fx,
                fy
            ]), legW, legCol);
            footStroke(p, [
                fx - side * 3 * u,
                fy
            ], [
                fx + side * 13 * u,
                fy + 0.5 * u
            ], footW, footCol);
        }
    }
    const sway = mode === "march" ? 1.6 * Math.sin(two * phase) : mode === "stroll" ? 1.0 * Math.sin(two * phase) : 0;
    const A = tilt + sway;
    p.rot = A ? [
        rad(A),
        300,
        hipY
    ] : null;
    const dress = !!o.dress && mode !== "sit" && mode !== "fall";
    const T = {
        a: Bd.tw / 2 * W / 1.06,
        b: 0.5 * (torsoBot - (chin - 0.25 * HH)),
        nTop: 2.2,
        nBot: 2.6,
        egg: o.build === "stout" ? 0.17 : 0.12,
        asym: 0.04 * facing,
        rot: 0,
        noise: 0.006,
        seed: seed + 7
    };
    const tcx = 300 + 3 * u * facing, tcy = torsoBot - T.b, tp = blobPts(tcx, tcy, T);
    const sh = (side)=>[
            tcx + side * 0.85 * T.a,
            chin + 0.12 * HH
        ];
    const hang = (side, fwd)=>{
        const S = sh(side), ex = tcx + side * (1.12 * T.a + 4 * u);
        const hx = ex + side * 3 * u - side * 6 * u * Math.max(0, fwd) + side * 4 * u * Math.max(0, -fwd);
        return [
            S,
            [
                ex,
                S[1] + 0.48 * HH
            ],
            [
                hx,
                chin + 1.04 * HH - Math.abs(fwd) * 9 * u
            ]
        ];
    };
    const sw = mode === "march" || mode === "stroll" ? Math.sin(two * phase) : 0;
    const R0 = [
        300 + 47 * u,
        torsoBot + 0.12 * HH
    ], R1 = [
        300 + 64 * u,
        crown - 0.32 * HH
    ];
    const rifle = !!o.rifle && (mode === "march" || mode === "stand" || mode === "stroll");
    const arms = [];
    if (mode === "sit") for (const side of [
        -1,
        1
    ])arms.push({
        pts: [
            sh(side),
            [
                tcx + side * (1.1 * T.a + 6 * u),
                sh(side)[1] + 0.4 * HH
            ],
            [
                tcx + side * (1.2 * T.a + 10 * u),
                torsoBot + 0.04 * HH
            ]
        ],
        front: false
    });
    else if (mode === "fall") for (const side of [
        -1,
        1
    ])arms.push({
        pts: [
            sh(side),
            [
                tcx + side * (1.15 * T.a + 12 * u),
                sh(side)[1] - 0.25 * HH
            ],
            [
                tcx + side * (1.3 * T.a + 24 * u),
                sh(side)[1] - 0.68 * HH
            ]
        ],
        front: false
    });
    else {
        arms.push({
            pts: prop === "shako" ? hang(-1, 0) : hang(-1, -sw),
            front: false
        });
        if (rifle) {
            const G = lerp2(R0, R1, 0.1);
            arms.push({
                pts: [
                    sh(1),
                    [
                        tcx + 1.12 * T.a + 5 * u,
                        sh(1)[1] + 0.45 * HH
                    ],
                    G
                ],
                front: false
            });
        } else if (wave !== undefined) {
            const S = sh(1);
            arms.push({
                pts: [
                    S,
                    [
                        tcx + 1.1 * T.a + 10 * u + 3 * u * wave,
                        S[1] - 0.22 * HH
                    ],
                    [
                        tcx + 1.18 * T.a + 16 * u + 12 * u * wave,
                        S[1] - 0.6 * HH
                    ]
                ],
                front: false
            });
        } else if (prop === "icecream") {
            const S = sh(1);
            arms.push({
                pts: [
                    S,
                    [
                        tcx + 1.05 * T.a + 4 * u,
                        S[1] + 0.45 * HH
                    ],
                    [
                        tcx + 0.5 * T.a,
                        S[1] + 0.4 * HH
                    ]
                ],
                front: true
            });
        } else if (Array.isArray(prop)) {
            const S = sh(1), k = clamp(prop[1], 0, 1);
            const E = lerp2([
                tcx + 1.1 * T.a + 10 * u,
                S[1] - 0.15 * HH
            ], [
                tcx + 1.2 * T.a + 10 * u,
                S[1] + 0.3 * HH
            ], k);
            const Hd = lerp2([
                tcx + 1.15 * T.a + 14 * u,
                S[1] - 0.55 * HH
            ], [
                tcx + 1.45 * T.a + 22 * u,
                S[1] + 0.35 * HH
            ], k);
            arms.push({
                pts: [
                    S,
                    E,
                    Hd
                ],
                front: true
            });
        } else arms.push({
            pts: hang(1, sw),
            front: false
        });
    }
    const drawArm = (a)=>{
        p.stroke(curve(a.pts[0], a.pts[1], a.pts[2]), 5.2 * u, armCol);
        p.dot(a.pts[2][0], a.pts[2][1], 5.5 * u);
    };
    if (rifle) {
        p.band([
            R0,
            R1
        ], "#7a4b2a", 5 * u, 1.5 * u, "round");
        p.band([
            lerp2(R0, R1, 0.6),
            R1
        ], "#8d949c", 2.4 * u, 1.2 * u, "round");
    }
    if (o.sword && mode !== "sit") {
        const s0 = [
            tcx - 0.75 * T.a,
            torsoBot - 0.2 * HH
        ];
        p.band([
            s0,
            [
                s0[0] - Math.sin(rad(25)) * 0.8 * HH,
                s0[1] + Math.cos(rad(25)) * 0.8 * HH
            ]
        ], "#c9ccd2", 3 * u, 1.2 * u, "round");
    }
    for (const a of arms)if (!a.front) drawArm(a);
    if (dress) {
        const D = {
            a: 0.5 * W * 0.98,
            b: 0.5 * (sole - 0.35 * HH - (chin - 0.2 * HH)),
            nTop: 2.0,
            nBot: 3.0,
            egg: 0.35,
            asym: 0.03 * facing,
            rot: 0,
            noise: 0.006,
            seed: seed + 9
        };
        const dp = blobPts(300, sole - 0.35 * HH - D.b, D);
        p.gradFill(dp, o.dress, mul(o.dress, SH_CLOTH), light);
        p.inkRing(dp, ow, thick);
        const Sw = {
            a: 0.37 * W,
            b: 0.3 * HH,
            nTop: 2.2,
            nBot: 2.4,
            egg: 0.1,
            asym: 0,
            rot: 0,
            noise: 0.006,
            seed: seed + 8
        };
        const sp = blobPts(300, chin + 0.12 * HH, Sw);
        p.gradFill(sp, o.jacket, mul(o.jacket, SH_CLOTH), light);
        p.inkRing(sp, ow * 0.9, thick);
    } else {
        p.gradFill(tp, o.jacket, mul(o.jacket, SH_CLOTH), light);
        p.clip(tp, ()=>{
            if (o.belt) {
                for (const s of [
                    -1,
                    1
                ])p.band([
                    [
                        tcx - s * 0.75 * T.a,
                        chin - 0.05 * HH
                    ],
                    [
                        tcx + s * 0.8 * T.a,
                        torsoBot - 0.1 * HH
                    ]
                ], o.belt, 5.5 * u, 1.8 * u);
                const xc = tcx + 0.025 * T.a, yc = chin - 0.05 * HH + (torsoBot - 0.1 * HH - (chin - 0.05 * HH)) * (0.75 / 1.55);
                p.poly([
                    [
                        xc - 3.5 * u,
                        yc - 3.5 * u
                    ],
                    [
                        xc + 3.5 * u,
                        yc - 3.5 * u
                    ],
                    [
                        xc + 3.5 * u,
                        yc + 3.5 * u
                    ],
                    [
                        xc - 3.5 * u,
                        yc + 3.5 * u
                    ]
                ], "#d9dde0", 1.5 * u);
            }
            if (o.sash) p.band([
                [
                    tcx - 1.3 * T.a,
                    torsoBot - 0.32 * HH
                ],
                [
                    tcx + 1.3 * T.a,
                    torsoBot - 0.32 * HH
                ]
            ], o.sash, 0.13 * HH, 1.8 * u);
            for(let i = 0; i < 4; i++){
                const y = chin + 0.12 * HH + i * 0.2 * HH;
                if (o.sash && Math.abs(y - (torsoBot - 0.32 * HH)) < 0.08 * HH) continue;
                p.dot(tcx + 2 * u * facing, y, 2.2 * u + 0.8 * u, INK);
                p.dot(tcx + 2 * u * facing, y, 2.2 * u, o.buttons ?? shade(o.jacket, 0.7));
            }
        });
        if (o.sash) {
            const s = facing || 1;
            p.poly([
                [
                    tcx + s * 0.55 * T.a,
                    torsoBot - 0.3 * HH
                ],
                [
                    tcx + s * 0.75 * T.a,
                    torsoBot + 0.05 * HH
                ],
                [
                    tcx + s * 0.45 * T.a,
                    torsoBot + 0.02 * HH
                ]
            ], o.sash, 1.6 * u);
        }
        p.inkRing(tp, ow, thick);
    }
    for (const a of arms)if (a.front) {
        drawArm(a);
        const [hx, hy] = a.pts[2];
        if (prop === "icecream") {
            p.poly([
                [
                    hx - 8 * u,
                    hy - 12 * u
                ],
                [
                    hx + 8 * u,
                    hy - 12 * u
                ],
                [
                    hx,
                    hy + 7 * u
                ]
            ], "#e0a35a", 1.8 * u);
            p.ell(hx, hy - 19 * u, 11 * u, 10 * u, "#f7c6d9", 2.2 * u);
            p.dot(hx, hy, 5.5 * u);
        } else if (Array.isArray(prop)) {
            const ang = rad(-70 + 105 * clamp(prop[1], 0, 1));
            const Rh = (pts)=>rotPts(pts, ang, hx, hy);
            p.band(Rh([
                [
                    hx,
                    hy + 12 * u
                ],
                [
                    hx,
                    hy - 44 * u
                ]
            ]), "#8a5a34", 5 * u, 1.5 * u, "round");
            p.poly(Rh([
                [
                    hx - 12 * u,
                    hy - 58 * u
                ],
                [
                    hx + 20 * u,
                    hy - 58 * u
                ],
                [
                    hx + 20 * u,
                    hy - 42 * u
                ],
                [
                    hx - 12 * u,
                    hy - 42 * u
                ]
            ]), "#7d848c", 2.2 * u);
            p.dot(hx, hy, 5.5 * u);
        }
    }
    if (prop === "shako") {
        const [hx, hy] = arms[0].pts[2];
        p.poly([
            [
                hx - 14 * u,
                hy + 3 * u
            ],
            [
                hx + 14 * u,
                hy + 3 * u
            ],
            [
                hx + 16 * u,
                hy + 30 * u
            ],
            [
                hx - 16 * u,
                hy + 30 * u
            ]
        ], "#3a3d47", 2.2 * u);
        p.ell(hx, hy + 31 * u, 3.5 * u, 3.5 * u, "#2b7a4b", 1.5 * u);
        p.dot(hx, hy, 5.5 * u);
    }
    const Ah = A + headTilt, [cpx, cpy] = rotAbout([
        300,
        chin
    ], rad(A), [
        300,
        hipY
    ]);
    p.rot = Ah ? [
        rad(Ah),
        300,
        chin,
        cpx - 300,
        cpy - chin
    ] : null;
    hatBehind(p, o, H, 300, hc, light, thick, ow, false);
    const hp = blobPts(300, hc, H);
    p.shadedFill(hp, skin, mul(skin, SH_SKIN), light, H.a);
    p.inkRing(hp, ow, thick);
    hatOn(p, o, hp, H, 300, hc, light, seed, facing, false);
    const brim = !!o.hat && o.hat !== "hair" && o.hat !== "bonnet" && o.hat !== "cap";
    faceFront(p, 300, hc, W, expr, facing, look, lid, brim, skin, o.moustache, o.build === "stout");
    p.rot = null;
};
const ik = (hip, ank, l1, l2)=>{
    const dx = ank[0] - hip[0], dy = ank[1] - hip[1], d = clamp(Math.hypot(dx, dy), 1, l1 + l2 - 0.01);
    const A = Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)), k = Math.atan2(dy, dx) - A;
    return [
        hip[0] + l1 * Math.cos(k),
        hip[1] + l1 * Math.sin(k)
    ];
};
const SWING_HIP = 733;
export const bodySide = (p, o, opts)=>{
    const { phase = 0, expr = "neutral", mode = "march", blink = false, stomp = 1, pose = 0, stride = 1, light = DEF_LIGHT, seed = 1 } = opts;
    const Bd = BUILD[o.build ?? "adult"], skin = o.skin ?? SKIN, two = Math.PI * 2, lid = lidOf(blink);
    const H = {
        ...headBlob(seed, Bd.a, 1),
        asym: 0.12,
        rot: rad(3 + 3 * (rnd(seed, 7) - 0.5))
    };
    const W = 2 * H.a, HH = 2 * H.b, u = W / 100, sole = 975, ankY = sole - 4 * u;
    const thick = thickAngle(light), ow = 5 * u;
    const legLen = (Bd.legs + 0.12) * HH - 4 * u, l1 = legLen / 2, l2 = legLen / 2;
    const nearCol = mix(o.pants, INK, 0.55), farCol = mix(o.pants, INK, 0.75), footCol = o.boots;
    const legs = [];
    let hipY = ankY - legLen * 0.995, lean = 0, nearFwd = 0;
    if (mode === "march") {
        const S = 370 * stride, liftH = Math.max(22, 40 + 70 * (stomp - 1));
        const st = (ph)=>{
            const c = ((phase + ph) % 1 + 1) % 1;
            if (c < 0.5) {
                const s = c / 0.5;
                return {
                    x: S / 2 - S * s,
                    h: 0,
                    stance: true,
                    s
                };
            }
            const s = (c - 0.5) / 0.5;
            return {
                x: -S / 2 + S * s - S / Math.PI * Math.sin(2 * Math.PI * s),
                h: liftH * Math.sin(Math.PI * s),
                stance: false,
                s
            };
        };
        const nL = st(0), fL = st(0.5), stance = nL.stance ? nL : fL;
        const Leff = legLen * (1 - 0.035 * Math.sin(Math.PI * stance.s));
        hipY = ankY - Math.sqrt(Math.max(1, Leff * Leff - stance.x * stance.x));
        for (const [L, near] of [
            [
                fL,
                false
            ],
            [
                nL,
                true
            ]
        ])legs.push({
            ank: [
                300 + L.x,
                ankY - L.h
            ],
            pitch: L.stance ? 0 : rad(35 * Math.sin(Math.PI * L.s) * (1 - 1.6 * L.s)),
            near
        });
        lean = 4 + 3 * Math.cos(2 * two * phase);
        nearFwd = nL.x / (S / 2);
    } else if (mode === "push") {
        hipY = ankY - 0.87 * legLen;
        legs.push({
            ank: [
                300 - 0.5 * legLen,
                ankY
            ],
            pitch: rad(-8),
            near: false
        }, {
            ank: [
                300 + 0.32 * legLen,
                ankY
            ],
            pitch: 0,
            near: true
        });
        lean = 14 * pose;
    } else if (mode === "swing") {
        hipY = SWING_HIP;
        const a = rad(60 * pose);
        for (const [dx, near] of [
            [
                -6,
                false
            ],
            [
                0,
                true
            ]
        ]){
            const knee = [
                300 + l1 * 0.98 + dx * u,
                hipY + 6 * u
            ];
            legs.push({
                ank: [
                    knee[0] + l2 * Math.sin(a),
                    knee[1] + l2 * Math.cos(a)
                ],
                pitch: -a * 0.5,
                near
            });
        }
    } else {
        legs.push({
            ank: [
                300 - 4 * u,
                ankY
            ],
            pitch: 0,
            near: false
        }, {
            ank: [
                300 + 4 * u,
                ankY
            ],
            pitch: 0,
            near: true
        });
    }
    const torsoBot = hipY + 0.12 * HH, chin = torsoBot - Bd.torso * HH, hc = chin - H.b, crown = hc - H.b, hip = [
        300,
        hipY
    ];
    p.rot = null;
    for (const L of legs){
        const knee = mode === "swing" ? [
            300 + l1 * 0.98 + (L.near ? 0 : -6 * u),
            hipY + 6 * u
        ] : ik(hip, L.ank, l1, l2);
        const hp0 = [
            300 + (L.near ? 0 : -5 * u),
            hipY
        ];
        p.stroke([
            hp0,
            knee,
            L.ank
        ], 5.8 * u, L.near ? nearCol : farCol);
        const c = Math.cos(L.pitch), s = Math.sin(L.pitch);
        footStroke(p, [
            L.ank[0] - 3 * u * c,
            L.ank[1] - 3 * u * s
        ], [
            L.ank[0] + 13 * u * c,
            L.ank[1] + 13 * u * s + 0.5 * u
        ], 7.5 * u, L.near ? footCol : footCol === INK ? INK : shade(footCol, 0.82));
    }
    p.rot = lean ? [
        rad(lean),
        300,
        hipY
    ] : null;
    const T = {
        a: (o.build === "stout" ? 0.36 : 0.31) * W,
        b: 0.5 * (torsoBot - (chin - 0.25 * HH)),
        nTop: 2.2,
        nBot: 2.5,
        egg: 0.1,
        asym: 0.06,
        rot: 0,
        noise: 0.006,
        seed: seed + 7
    };
    const tcx = 300 + 2 * u, tcy = torsoBot - T.b, tp = blobPts(tcx, tcy, T);
    const armCol = mix(o.jacket, INK, 0.5), farArm = mix(o.jacket, INK, 0.68);
    const S = [
        tcx + 0.05 * T.a,
        chin + 0.14 * HH
    ], aLen = 0.95 * HH;
    const swingArm = (ang)=>{
        const e = [
            S[0] + Math.sin(ang) * aLen * 0.5,
            S[1] + Math.cos(ang) * aLen * 0.5
        ], a2 = ang + rad(16) * Math.sign(ang || 1);
        return [
            S,
            e,
            [
                e[0] + Math.sin(a2) * aLen * 0.5,
                e[1] + Math.cos(a2) * aLen * 0.5
            ]
        ];
    };
    const rifle = !!o.rifle && (mode === "march" || mode === "stand");
    const B0 = [
        tcx + 0.72 * T.a,
        chin + 0.58 * HH
    ], B1 = [
        tcx - 0.95 * T.a - 22 * u,
        crown - 0.4 * HH
    ];
    let near, far;
    if (mode === "swing") {
        near = [
            S,
            [
                S[0] + 12 * u,
                S[1] - 0.16 * HH
            ],
            [
                300 + 6 * u,
                chin - 0.3 * HH
            ]
        ];
        far = [
            S,
            [
                S[0] + 8 * u,
                S[1] - 0.18 * HH
            ],
            [
                300 + 2 * u,
                chin - 0.36 * HH
            ]
        ];
    } else if (mode === "push") {
        const reach = 0.55 * HH + 0.45 * HH * pose;
        let hN = [
            S[0] + reach,
            S[1] + 0.06 * HH
        ];
        if (opts.hand) {
            const th = -rad(lean), dx = opts.hand[0] - 300, dy = opts.hand[1] - hipY;
            const tg = [
                300 + dx * Math.cos(th) - dy * Math.sin(th),
                hipY + dx * Math.sin(th) + dy * Math.cos(th)
            ];
            hN = [
                hN[0] + (tg[0] - hN[0]) * pose,
                hN[1] + (tg[1] - hN[1]) * pose
            ];
        }
        near = [
            S,
            [
                (S[0] + hN[0]) / 2,
                (S[1] + hN[1]) / 2 + 0.06 * HH
            ],
            hN
        ];
        far = [
            S,
            [
                (S[0] + hN[0]) / 2 - 4 * u,
                (S[1] + hN[1]) / 2 - 0.02 * HH
            ],
            [
                hN[0] - 6 * u,
                hN[1] - 0.08 * HH
            ]
        ];
    } else if (rifle) {
        near = [
            S,
            [
                S[0] - 4 * u,
                S[1] + 0.42 * HH
            ],
            B0
        ];
        far = mode === "march" ? swingArm(rad(30) * nearFwd) : swingArm(0);
    } else {
        near = swingArm(rad(-30) * nearFwd);
        far = mode === "march" ? swingArm(rad(30) * nearFwd) : null;
    }
    if (far) {
        p.stroke(curve(far[0], far[1], far[2]), 5.2 * u, farArm);
        p.dot(far[2][0], far[2][1], 5.5 * u);
    }
    p.gradFill(tp, o.jacket, mul(o.jacket, SH_CLOTH), light);
    p.clip(tp, ()=>{
        if (o.belt) p.band([
            [
                tcx - 0.65 * T.a,
                chin - 0.05 * HH
            ],
            [
                tcx + 0.75 * T.a,
                torsoBot - 0.1 * HH
            ]
        ], o.belt, 5.5 * u, 1.8 * u);
        if (o.sash) p.band([
            [
                tcx - 1.3 * T.a,
                torsoBot - 0.32 * HH
            ],
            [
                tcx + 1.3 * T.a,
                torsoBot - 0.32 * HH
            ]
        ], o.sash, 0.13 * HH, 1.8 * u);
        if (!o.dress) for(let i = 0; i < 3; i++){
            const y = chin + 0.16 * HH + i * 0.24 * HH;
            p.dot(tcx + 0.8 * T.a, y, 3 * u, INK);
            p.dot(tcx + 0.8 * T.a, y, 2.2 * u, o.buttons ?? shade(o.jacket, 0.7));
        }
    });
    p.inkRing(tp, ow, thick);
    if (rifle) {
        p.band([
            B0,
            B1
        ], "#7a4b2a", 5 * u, 1.5 * u, "round");
        p.band([
            lerp2(B0, B1, 0.6),
            B1
        ], "#8d949c", 2.4 * u, 1.2 * u, "round");
    }
    p.stroke(curve(near[0], near[1], near[2]), 5.2 * u, armCol);
    p.dot(near[2][0], near[2][1], 5.5 * u);
    const hx = 300 + 4 * u;
    hatBehind(p, o, H, hx, hc, light, thick, ow, true);
    const hp = blobPts(hx, hc, H);
    p.shadedFill(hp, skin, mul(skin, SH_SKIN), light, H.a);
    p.inkRing(hp, ow, thick);
    hatOn(p, o, hp, H, hx, hc, light, seed, 1, true);
    const brim = !!o.hat && o.hat !== "hair" && o.hat !== "bonnet" && o.hat !== "cap";
    faceSide(p, hx, hc, W, expr, lid, brim, skin, o.moustache, o.build === "stout");
    p.rot = null;
};
export const swingKid = (p, o, kick, expr, light = DEF_LIGHT, blink = 0)=>{
    const rope = 1830, k = 1.1, HH = 2 * headBlob(5, BUILD[o.build ?? "adult"].a, 1).b;
    const seat = rope + 18, x0 = 150, x1 = 550;
    p.line([
        [
            350,
            20
        ],
        [
            x0 + 16,
            seat + 4
        ]
    ], "#a07a4c", 10);
    p.poly(rrect(x0, seat, x1, seat + 36, 10), "#b5653f", 9);
    const g = p.g;
    g.save();
    g.translate(350 - 300 * k, rope + 18 - (SWING_HIP + 0.12 * HH) * k);
    g.scale(k, k);
    bodySide(new Pen(g), o, {
        expr,
        mode: "swing",
        pose: kick,
        light,
        seed: 5,
        blink
    });
    g.restore();
    p.line([
        [
            350,
            20
        ],
        [
            x1 - 16,
            seat + 4
        ]
    ], "#a07a4c", 10);
};
export const fxNote = (p, kind, col = "#1f2a44")=>{
    p.ell(70, 200, 46, 34, col, 8, 0, 360, -20);
    p.stroke([
        [
            110,
            190
        ],
        [
            110,
            40
        ]
    ], 14);
    if (kind === 0) p.poly([
        [
            110,
            40
        ],
        [
            170,
            70
        ],
        [
            170,
            110
        ],
        [
            110,
            82
        ]
    ], col, 8);
    else {
        p.ell(150, 170, 40, 30, col, 8, 0, 360, -20);
        p.stroke([
            [
                186,
                160
            ],
            [
                186,
                20
            ]
        ], 14);
        p.poly([
            [
                110,
                40
            ],
            [
                186,
                20
            ],
            [
                186,
                50
            ],
            [
                110,
                70
            ]
        ], col, 8);
    }
};
export const fxBurst = (p, t, col = "#fff3b0", rays = 10, r0 = 40, r1 = 230)=>{
    const c = 250, e = 1 - (1 - t) ** 3;
    for(let i = 0; i < rays; i++){
        const a = rad(i * 360 / rays + 7 * (i % 2)), ra = r0 + (r1 - r0) * e * (0.75 + 0.25 * (i % 2));
        p.poly([
            [
                c + r0 * 0.5 * Math.cos(a + 0.18),
                c + r0 * 0.5 * Math.sin(a + 0.18)
            ],
            [
                c + ra * Math.cos(a),
                c + ra * Math.sin(a)
            ],
            [
                c + r0 * 0.5 * Math.cos(a - 0.18),
                c + r0 * 0.5 * Math.sin(a - 0.18)
            ]
        ], col, Math.max(3, 8 * (1 - t)));
    }
    if (t < 0.5) p.ell(c, c, r0 * (1.4 - t), r0 * (1.4 - t), WHITE, 8);
};
export const fxSplash = (p, t)=>{
    const c = 400, size = 800, rise = Math.sin(Math.min(1, t * 1.3) * Math.PI);
    const blue = "#bfe8ff", deep = "#6cc0f0";
    if (rise > 0.02) {
        const pts = [];
        for(let i = 0; i < 19; i++){
            const h = (i % 2 ? 260 : 130) * rise * (0.7 + 0.3 * Math.sin(i * 1.7));
            pts.push([
                c - 330 + 660 * i / 18,
                size - 120 - h
            ]);
        }
        p.poly([
            ...pts,
            [
                c + 330,
                size - 90
            ],
            [
                c - 330,
                size - 90
            ]
        ], blue, 10);
        p.ell(c, size - 100, 360, 46, deep, 10);
    }
    for(let i = 0; i < 8; i++){
        const a = rad(200 + i * 18), d = 120 + 380 * t, y = size - 160 + d * Math.sin(a) + 520 * t * t, r = 26 * (1 - t) + 6;
        if (t > 0.08 && y < size - 40) p.ell(c + d * Math.cos(a), y, r, r * 1.25, blue, 7);
    }
};
export const fxPuff = (p, t)=>{
    for(let i = 0; i < 5; i++){
        const a = rad(160 + i * 55), d = 40 + 70 * t, r = (34 + 20 * (i % 2)) * (1 - 0.6 * t);
        p.ell(150 + d * Math.cos(a), 180 + d * 0.45 * Math.sin(a), r, r * 0.8, `rgba(238,225,205,${(1 - t).toFixed(3)})`, 0);
    }
};
export const fxStars = (p, t)=>{
    for(let i = 0; i < 4; i++){
        const a = t * Math.PI * 2 + i * Math.PI / 2, x = 210 + 150 * Math.cos(a), y = 110 + 40 * Math.sin(a), pts = [];
        for(let k = 0; k < 10; k++){
            const r = k % 2 ? 14 : 34, b = rad(k * 36 - 90);
            pts.push([
                x + r * Math.cos(b),
                y + r * Math.sin(b)
            ]);
        }
        p.poly(pts, "#ffd84a", 6);
    }
};
export const fxCreak = (p, t)=>{
    const j = 6 * Math.sin(t * 40);
    for (const a of [
        -30,
        0,
        30
    ]){
        const b = rad(a - 90);
        p.stroke([
            [
                150 + 70 * Math.cos(b) + j,
                230 + 70 * Math.sin(b)
            ],
            [
                150 + 100 * Math.cos(b) + 10 + j,
                230 + 100 * Math.sin(b)
            ],
            [
                150 + 130 * Math.cos(b) + j,
                230 + 130 * Math.sin(b)
            ]
        ], 10);
    }
};
export const fxRing = (p, t)=>{
    const g = p.g;
    for(let k = 0; k < 3; k++){
        const u = t - k * 0.22;
        if (u <= 0 || u >= 1) continue;
        g.beginPath();
        g.ellipse(300, 300, 60 + 230 * u, 60 + 230 * u, 0, 0, Math.PI * 2);
        g.strokeStyle = k === 0 ? "#f6fcff" : "#cfe8fa";
        g.lineWidth = 9 * (1 - u) + 3;
        g.stroke();
    }
};
export const fxSign = (p)=>{
    const g = p.g, RED = "#d42f2f";
    p.poly(rrect(14, 14, 686, 506, 40), "#f6ecd2", 0);
    p.poly(rrect(14, 14, 686, 506, 40), null, 14);
    p.poly(rrect(70, 352, 630, 384, 8), "#8a5a3a", 9);
    g.beginPath();
    g.moveTo(112, 470);
    g.quadraticCurveTo(350, 300, 588, 470);
    g.strokeStyle = INK;
    g.lineWidth = 16;
    g.lineCap = "round";
    g.stroke();
    for (const x of [
        88,
        612
    ])p.poly(rrect(x - 16, 384, x + 16, 470, 4), "#8a5a3a", 9);
    for (const x of [
        150,
        278,
        406,
        534
    ]){
        p.poly(rrect(x - 30, 150, x + 30, 214, 14), "#357650", 9);
        p.stroke([
            [
                x - 8,
                210
            ],
            [
                x + 34,
                262
            ],
            [
                x + 46,
                338
            ]
        ], 15, INK);
        p.stroke([
            [
                x + 6,
                210
            ],
            [
                x - 12,
                274
            ],
            [
                x - 36,
                336
            ]
        ], 15, INK);
        p.poly(rrect(x + 30, 330, x + 74, 350, 9), INK, 0);
        p.poly(rrect(x - 52, 328, x - 8, 348, 9), INK, 0);
    }
    for (const [a, b] of [
        [
            [
                96,
                70
            ],
            [
                604,
                452
            ]
        ],
        [
            [
                604,
                70
            ],
            [
                96,
                452
            ]
        ]
    ]){
        p.stroke([
            a,
            b
        ], 58, "#ffffff");
        p.stroke([
            a,
            b
        ], 42, RED);
    }
};
export const fxCloud = (p, seed)=>{
    const blobs = [
        [
            150,
            190,
            80
        ],
        [
            250,
            150,
            105
        ],
        [
            360,
            160,
            95
        ],
        [
            450,
            195,
            70
        ],
        [
            300,
            210,
            90
        ]
    ];
    for (const [x, y, r] of blobs)p.ell(x + seed * 37 % 20 - 10, y, r, r * 0.8, "#ffffff", 0);
    p.ell(300, 235, 230, 40, "#ffffff", 0);
};
export const fxShadow = (p, col)=>{
    const g = p.g;
    g.fillStyle = WHITE;
    g.fillRect(0, 0, 128, 256);
    g.save();
    g.filter = "blur(9px)";
    const lg = g.createLinearGradient(0, 205, 0, 22);
    lg.addColorStop(0, mix(col, WHITE, 0.08));
    lg.addColorStop(0.55, mix(col, WHITE, 0.3));
    lg.addColorStop(1, mix(col, WHITE, 0.85));
    g.fillStyle = lg;
    g.beginPath();
    g.moveTo(40, 205);
    g.bezierCurveTo(36, 120, 46, 50, 64, 30);
    g.bezierCurveTo(82, 50, 92, 120, 88, 205);
    g.closePath();
    g.fill();
    g.fillStyle = col;
    g.beginPath();
    g.ellipse(64, 205, 30, 17, 0, 0, Math.PI * 2);
    g.fill();
    g.restore();
};
export const fxContact = (p, col)=>{
    const g = p.g;
    g.fillStyle = WHITE;
    g.fillRect(0, 0, 128, 128);
    const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
    for (const [r, k] of [
        [
            0,
            0
        ],
        [
            0.32,
            0.02
        ],
        [
            0.5,
            0.22
        ],
        [
            0.66,
            0.58
        ],
        [
            0.82,
            0.88
        ],
        [
            1,
            1
        ]
    ])gr.addColorStop(r, mix(col, WHITE, k));
    g.fillStyle = gr;
    g.fillRect(0, 0, 128, 128);
};
export const fxPlank = (p)=>{
    p.poly(rrect(14, 30, 306, 78, 10), "#a8744a", 9);
    p.line([
        [
            40,
            46
        ],
        [
            150,
            44
        ],
        [
            270,
            50
        ]
    ], "#7d5234", 4);
    p.line([
        [
            60,
            62
        ],
        [
            200,
            64
        ],
        [
            284,
            60
        ]
    ], "#7d5234", 4);
    p.dot(36, 54, 5, INK);
    p.dot(284, 54, 5, INK);
};
export const fxDrum = (p)=>{
    p.poly(rrect(40, 70, 220, 190, 16), "#f1ece0", 9);
    p.poly(rrect(32, 58, 228, 86, 12), "#c9373a", 8);
    p.poly(rrect(32, 176, 228, 204, 12), "#c9373a", 8);
    p.line([
        [
            52,
            88
        ],
        [
            82,
            172
        ],
        [
            112,
            88
        ],
        [
            142,
            172
        ],
        [
            172,
            88
        ],
        [
            202,
            172
        ]
    ], INK, 6);
    p.ell(130, 58, 98, 18, "#f7f3ea", 8);
};
export const fxBlob = (p, col)=>{
    const g = p.g;
    g.fillStyle = WHITE;
    g.fillRect(0, 0, 128, 128);
    const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
    for (const [r, k] of [
        [
            0,
            0
        ],
        [
            0.5,
            0.04
        ],
        [
            0.64,
            0.18
        ],
        [
            0.76,
            0.42
        ],
        [
            0.87,
            0.72
        ],
        [
            0.95,
            0.92
        ],
        [
            1,
            1
        ]
    ])gr.addColorStop(r, mix(col, WHITE, k));
    g.fillStyle = gr;
    g.fillRect(0, 0, 128, 128);
};
// ---------------- Ricks Clips style character renderer — LOCKED STYLE (matched to Ricks Clips frames) ----------------
// White round head (slightly wider than tall), THICK near-black brown brush outline heavier at the bottom (~6% of head width),
// pear-shaped pill body with clothes painted on, chunky brown limbs with small dark hands, small dark shoe ovals,
// big expressive face: dark oval / dash / ring / half-lid / >< eyes, thick arched brows high on the forehead,
// wide dark D-grin with a white tooth row, heavy frowns. Hats sit on the crown so the brows always show.
// Units: head radius = 100. Origin = between the feet on the ground (0, 0); pose "sit" origin = the seat. Up is negative y.
// Usage: rick(ctx2d, outfitObject, { pose, expr, look, L, R, propL, propR, headTilt }) after ctx.translate(x, y) + ctx.scale(s, s).

const LINE = "#2e211d", HEAD = "#f8f6f2", HEAD_SH = "#bfc4d2", LW = 6;
const D2R = Math.PI / 180;
const mulc = (hex, k) => { const n = parseInt(hex.slice(1), 16), c = [(n >> 16) & 255, (n >> 8) & 255, n & 255].map((v, i) => Math.max(0, Math.min(255, Math.round(v * (Array.isArray(k) ? k[i] : k))))); return "#" + c.map((v) => v.toString(16).padStart(2, "0")).join(""); };

// path helpers
const P = (g, pts, close = true) => { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); if (close) g.closePath(); };
const fillLine = (g, fill, lw = LW, col = LINE) => { if (fill) { g.fillStyle = fill; g.fill(); } if (lw) { g.lineWidth = lw; g.strokeStyle = col; g.lineJoin = "round"; g.lineCap = "round"; g.stroke(); } };
const ell = (g, x, y, rx, ry, fill, lw = LW, rot = 0) => { g.beginPath(); g.ellipse(x, y, Math.abs(rx), Math.abs(ry), rot, 0, Math.PI * 2); fillLine(g, fill, lw); };
const line = (g, pts, lw = LW, col = LINE) => { P(g, pts, false); g.lineWidth = lw; g.strokeStyle = col; g.lineCap = "round"; g.lineJoin = "round"; g.stroke(); };
const qc = (a, c, b, n = 14) => { const o = []; for (let i = 0; i <= n; i++) { const t = i / n, s = 1 - t; o.push([s * s * a[0] + 2 * s * t * c[0] + t * t * b[0], s * s * a[1] + 2 * s * t * c[1] + t * t * b[1]]); } return o; };
const sup = (cx, cy, rx, ry, nT = 2.6, nB = 2.6, n = 64) => { const o = []; for (let i = 0; i < n; i++) { const t = i / n * Math.PI * 2, c = Math.cos(t), s = Math.sin(t), e = 2 / (s < 0 ? nT : nB); o.push([cx + rx * Math.sign(c) * Math.abs(c) ** e, cy + ry * Math.sign(s) * Math.abs(s) ** e]); } return o; };
const clip = (g, pts, fn) => { g.save(); P(g, pts); g.clip(); fn(); g.restore(); };
const softShade = (g, pts, cx, cy, r, base, sh) => { const gr = g.createRadialGradient(cx - 0.35 * r, cy - 0.4 * r, 0.1 * r, cx, cy, 1.25 * r); gr.addColorStop(0, base); gr.addColorStop(0.5, base); gr.addColorStop(1, sh); P(g, pts); g.fillStyle = gr; g.fill(); };


const inkRing = (g, pts, w0 = 7, k = 0.6, ang = Math.PI * 0.32, col = LINE) => {
  const n = pts.length; let cx = 0, cy = 0; for (const [x, y] of pts) { cx += x / n; cy += y / n; }
  const out = [], inn = [];
  pts.forEach((q, i) => { const a = pts[(i + n - 1) % n], b = pts[(i + 1) % n]; let nx = b[1] - a[1], ny = a[0] - b[0]; const l = Math.hypot(nx, ny) || 1; nx /= l; ny /= l;
    const h = 0.5 * w0 * (1 + k * Math.cos(Math.atan2(q[1] - cy, q[0] - cx) - ang)) * (1 + 0.08 * Math.sin(i * 1.7));
    out.push([q[0] + nx * h, q[1] + ny * h]); inn.push([q[0] - nx * h, q[1] - ny * h]); });
  g.beginPath(); out.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); inn.reverse().forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath();
  g.fillStyle = col; g.fill("evenodd");
};
// tapered brush stroke for limbs
const limbStroke = (g, pts, w0, w1, col = LINE) => { const n = pts.length; for (let i = 0; i < n - 1; i++) { const t = i / (n - 1); line(g, [pts[i], pts[i + 1]], w0 + (w1 - w0) * t, col); } };

// ---------- faces (measured from his close-ups; units: head radius 100) ----------
const FC = "#2b1f1c";
const EYES = {
  dot: (g, x, y) => ell(g, x, y, 8, 12.5, FC, 0),
  dash: (g, x, y) => line(g, [[x - 15, y], [x + 15, y]], 8, FC),
  ring: (g, x, y) => { ell(g, x, y, 18, 18, "#fff", 6); ell(g, x, y, 5, 5, FC, 0); },
  half: (g, x, y, s) => { g.save(); g.beginPath(); g.rect(x - 20, y - 2, 40, 30); g.clip(); ell(g, x, y - 1, 10, 11, FC, 0); g.restore(); line(g, [[x - 13, y - 2], [x + 13, y - 2]], 6, FC); },
  smug: (g, x, y, s) => { g.save(); g.beginPath(); g.rect(x - 20, y, 40, 30); g.clip(); ell(g, x + 2, y + 1, 10, 9, FC, 0); g.restore(); line(g, qc([x - 14, y + 2], [x, y - 3], [x + 14, y + 1]), 6, FC); },
  happy: (g, x, y) => line(g, qc([x - 15, y + 5], [x, y - 11], [x + 15, y + 5]), 7.5, FC),
  wink: (g, x, y) => line(g, qc([x - 14, y - 2], [x, y + 8], [x + 14, y - 2]), 7.5, FC),
  chev: (g, x, y, s) => line(g, [[x + 13 * s, y - 10], [x - 11 * s, y], [x + 13 * s, y + 10]], 7.5, FC),
};
// brow: [innerDy, outerDy, arch] ; arched thick strokes well above the eyes
const FACES = {
  neutral:   { eyes: ["dot", "dot"],   brows: [[0, 0, 6], [0, 0, 6]],       mouth: "small" },
  grin:      { eyes: ["dot", "dot"],   brows: [[-4, -2, 9], [-4, -2, 9]],   mouth: "grin" },
  beam:      { eyes: ["dash", "dash"], brows: [[-6, -4, 9], [-6, -4, 9]],   mouth: "grin" },
  smile:     { eyes: ["dot", "dot"],   brows: [[-3, -1, 7], [-3, -1, 7]],   mouth: "smile" },
  smugsmile: { eyes: ["happy", "happy"], brows: [[-4, -2, 7], [-4, -2, 7]], mouth: "smile" },
  smirk:     { eyes: ["smug", "smug"], brows: [[3, -1, 4], [-6, -10, 8]],   mouth: "smirk" },
  sly:       { eyes: ["smug", "dot"],  brows: [[6, 0, 3], [-8, -12, 9]],    mouth: "smirk" },
  bored:     { eyes: ["dash", "dash"], brows: [[-2, 0, 7], [-2, 0, 7]],     mouth: "flat" },
  sleepy:    { eyes: ["dash", "dash"], brows: [[2, 4, 3], [2, 4, 3]],       mouth: "tiny" },
  stern:     { eyes: ["half", "half"], brows: [[8, -3, 2], [8, -3, 2]],     mouth: "frown" },
  angry:     { eyes: ["half", "half"], brows: [[12, -6, 0], [12, -6, 0]],   mouth: "tinyfrown" },
  shock:     { eyes: ["ring", "ring"], brows: [[-10, -8, 8], [-10, -8, 8]], mouth: "o" },
  nervous:   { eyes: ["ring", "ring"], brows: [[-12, 2, 4], [-12, 2, 4]],   mouth: "squiggle", sweat: true },
  think:     { eyes: ["dot", "dot"],   brows: [[-8, 0, 6], [4, -6, 6]],     mouth: "tinyfrown" },
  laugh:     { eyes: ["chev", "chev"], brows: [[-6, -4, 8], [-6, -4, 8]],   mouth: "open" },
  wink:      { eyes: ["wink", "dot"],  brows: [[0, -2, 7], [-6, -8, 9]],    mouth: "grin" },
};
const RMOUTH = {
  small: (g, x, y) => line(g, [[x - 9, y + 2], [x + 9, y + 2]], 6.5, FC),
  tiny: (g, x, y) => line(g, [[x - 5, y + 4], [x + 6, y + 2]], 6, FC),
  flat: (g, x, y) => line(g, [[x - 14, y + 4], [x + 14, y + 3]], 6.5, FC),
  smile: (g, x, y) => line(g, qc([x - 30, y - 6], [x, y + 18], [x + 30, y - 6]), 7, FC),
  smirk: (g, x, y) => line(g, qc([x - 22, y + 6], [x + 4, y + 12], [x + 26, y - 6]), 7, FC),
  frown: (g, x, y) => line(g, qc([x - 30, y + 18], [x, y - 12], [x + 30, y + 18]), 7.5, FC),
  tinyfrown: (g, x, y) => { P(g, [...qc([x - 12, y + 8], [x, y - 2], [x + 12, y + 8]), ...qc([x + 12, y + 8], [x, y + 4], [x - 12, y + 8])]); fillLine(g, FC, 5, FC); },
  o: (g, x, y) => ell(g, x, y + 8, 11, 13, FC, 0),
  squiggle: (g, x, y) => { const p = []; for (let i = 0; i <= 10; i++) p.push([x - 10 + i * 2, y + 6 + 2.6 * Math.sin(i * 1.6)]); line(g, p, 4.5, FC); },
  grin: (g, x, y) => { const top = qc([x - 50, y - 8], [x, y + 4], [x + 50, y - 8], 18), bot = qc([x + 50, y - 8], [x, y + 60], [x - 50, y - 8], 18);
    P(g, [...top, ...bot]); fillLine(g, FC, 0);
    g.save(); P(g, [...top, ...bot]); g.clip(); g.fillStyle = "#ffffff"; for (let i = -3; i <= 3; i++) { const tx = x + i * 13; g.fillRect(tx - 5, y - 10, 10, 14); } g.restore();
    P(g, [...top, ...bot]); fillLine(g, null, 6, FC); },
  open: (g, x, y) => { const top = qc([x - 42, y - 6], [x, y + 2], [x + 42, y - 6], 18), bot = qc([x + 42, y - 6], [x, y + 80], [x - 42, y - 6], 18);
    P(g, [...top, ...bot]); fillLine(g, FC, 0); g.save(); P(g, [...top, ...bot]); g.clip(); g.fillStyle = "#fff"; for (let i = -2; i <= 2; i++) g.fillRect(x + i * 12 - 5, y - 10, 10, 13); ell(g, x + 4, y + 34, 18, 10, "#d8566a", 0); g.restore(); P(g, [...top, ...bot]); fillLine(g, null, 6, FC); },
};
const face = (g, cx, cy, expr, look = 0, o = {}) => {
  const F = FACES[expr] ?? FACES.neutral, ey = cy - 10, ex = 27, lx = look * 8;
  [-1, 1].forEach((s, i) => {
    const ek = o.blink && !['dash', 'happy', 'chev', 'wink'].includes(F.eyes[i]) ? 'dash' : F.eyes[i];
    EYES[ek](g, cx + s * ex + lx, ey, s);
    if (!o.noBrows) { const [di, dout, arch] = F.brows[i], by = ey - 38, a = [cx + s * 12 + lx, by + di], b = [cx + s * 46 + lx, by + dout];
      const bp = qc(a, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - arch], b); if (o.taper) limbStroke(g, bp, 9.2, 5.2, o.browCol ?? FC); else line(g, bp, 7.5, o.browCol ?? FC); }
  });
  if (F.sweat) { P(g, [[cx + 62, cy - 52], [cx + 54, cy - 36], [cx + 62, cy - 28], [cx + 70, cy - 36]]); fillLine(g, "#8fd0f5", 3.5, FC); }
  const mx = cx + lx * 0.6, my = cy + 28;
  if (o.moustache && o.mst === "handlebar") { for (const s of [-1, 1]) { P(g, [...qc([mx, my - 15], [mx + s * 26, my - 24], [mx + s * 44, my - 6]), ...qc([mx + s * 44, my - 6], [mx + s * 56, my + 2], [mx + s * 60, my - 20]), ...qc([mx + s * 60, my - 20], [mx + s * 70, my + 12], [mx + s * 44, my + 9]), ...qc([mx + s * 44, my + 9], [mx + s * 20, my + 8], [mx, my - 1])]); fillLine(g, o.moustache, 3, FC); line(g, qc([mx + s * 12, my - 12], [mx + s * 30, my - 14], [mx + s * 44, my]), 2.2, mulc(o.moustache, 2.2)); } }
  else if (o.moustache && o.mst === "walrus") { P(g, [...qc([mx, my - 18], [mx + 34, my - 26], [mx + 50, my + 12]), ...qc([mx + 50, my + 12], [mx + 40, my + 20], [mx + 26, my + 8]), ...qc([mx + 26, my + 8], [mx + 12, my + 4], [mx, my + 2]), ...qc([mx, my + 2], [mx - 12, my + 4], [mx - 26, my + 8]), ...qc([mx - 26, my + 8], [mx - 40, my + 20], [mx - 50, my + 12]), ...qc([mx - 50, my + 12], [mx - 34, my - 26], [mx, my - 18])]); fillLine(g, o.moustache, 3.4, FC);
    for (const d of [-32, -18, -6, 6, 18, 32]) line(g, [[mx + d * 0.7, my - 13], [mx + d * 1.12, my + 1 + Math.abs(d) * 0.18]], 2.2, mulc(o.moustache, 0.76)); }
  else if (o.moustache) { for (const s of [-1, 1]) { P(g, [...qc([mx + s * 2, my - 12], [mx + s * 22, my - 18], [mx + s * 34, my - 2]), ...qc([mx + s * 34, my - 2], [mx + s * 38, my - 14], [mx + s * 30, my - 16]), [mx + s * 36, my - 12], ...qc([mx + s * 30, my - 6], [mx + s * 16, my - 4], [mx + s * 2, my - 4])]); fillLine(g, o.moustache, 3, FC); } }
  RMOUTH[o.talk ? (o.talk > 0.5 ? 'o' : 'small') : F.mouth](g, mx, my + (o.moustache ? (o.mst ? 13 : 4) : 0));
  if (o.goatee) { P(g, [[mx - 9, my + 18], [mx + 9, my + 18], [mx + 5, my + 38], [mx, my + 44], [mx - 5, my + 38]]); fillLine(g, o.goatee, 3, FC); }
};

// ---------- hats & hair ----------
const HATS = {
  cap: (g, cx, cy, o) => { const c = o.hatCol ?? "#d9433a"; g.save(); g.translate(cx, cy); g.rotate(-7 * D2R);
    const dome = [[-80, -60], ...qc([-80, -60], [-88, -132], [0, -132]), ...qc([0, -132], [88, -132], [80, -60]), ...qc([80, -60], [0, -78], [-80, -60])];
    softShade(g, dome, 0, -100, 90, c, mulc(c, 0.7)); clip(g, dome, () => { for (const dx of [-38, 0, 38]) { g.setLineDash([6, 5]); line(g, qc([dx * 0.15, -128], [dx * 1.05, -112], [dx * 1.5, -66]), 2.6, mulc(c, 1.35)); g.setLineDash([]); line(g, qc([dx * 0.15, -128], [dx * 1.05, -112], [dx * 1.5, -66]), 2, mulc(c, 0.62)); } });
    inkRing(g, dome, 9, 0.3, Math.PI * 0.5, FC); ell(g, 0, -131, 9, 6, mulc(c, 0.85), 4);
    const vis = [...qc([-70, -70], [0, -82], [78, -70]), ...qc([78, -70], [10, -40], [-70, -70])];
    softShade(g, vis, 0, -64, 70, mulc(c, 0.9), mulc(c, 0.65)); g.setLineDash([6, 5]); line(g, qc([-56, -66], [8, -52], [64, -66]), 2.4, mulc(c, 1.35)); g.setLineDash([]); inkRing(g, vis, 8, 0.3, Math.PI * 0.5, FC); g.restore(); },
  hair: (g, cx, cy, o) => { const c = o.hair ?? "#3a2a22"; const pts = [...qc([cx - 99, cy - 10], [cx - 112, cy - 120], [cx - 10, cy - 116]), ...qc([cx - 10, cy - 116], [cx + 108, cy - 118], [cx + 99, cy - 20]), ...qc([cx + 99, cy - 20], [cx + 70, cy - 64], [cx + 20, cy - 66]), ...qc([cx + 20, cy - 66], [cx - 40, cy - 48], [cx - 58, cy - 74]), ...qc([cx - 58, cy - 74], [cx - 80, cy - 40], [cx - 99, cy - 10])]; softShade(g, pts, cx, cy - 70, 100, c, mulc(c, 0.7)); P(g, pts); fillLine(g, null); line(g, qc([cx - 30, cy - 100], [cx + 20, cy - 108], [cx + 60, cy - 90]), 4, mulc(c, 1.5)); },
  fedora: (g, cx, cy, o) => { const c = o.hatCol ?? "#3e3943", b = o.band ?? "#7c2630"; g.save(); g.translate(cx, cy - 18); g.rotate(-6 * D2R); const cr = [[-92, -48], ...qc([-92, -48], [-96, -150], [-60, -150]), ...qc([-60, -150], [0, -134], [60, -150]), ...qc([60, -150], [96, -150], [92, -48])]; softShade(g, cr, 0, -100, 100, c, mulc(c, 0.7)); clip(g, cr, () => { g.fillStyle = b; g.fillRect(-120, -82, 240, 30); line(g, [[-120, -82], [120, -82]], 2.5); }); P(g, cr); fillLine(g, null); line(g, qc([-40, -136], [0, -124], [40, -136]), 3, mulc(c, 0.6)); const br = [...qc([-150, -44], [0, -70], [150, -50]), ...qc([150, -50], [0, -14], [-150, -44])]; softShade(g, br, 0, -40, 150, mulc(c, 1.05), mulc(c, 0.72)); P(g, br); fillLine(g, null); g.restore(); },
  hardhat: (g, cx, cy, o) => { const c = o.hatCol ?? "#f5c02e"; const d = [[cx - 102, cy - 30], ...qc([cx - 102, cy - 30], [cx - 104, cy - 140], [cx, cy - 138]), ...qc([cx, cy - 138], [cx + 104, cy - 140], [cx + 102, cy - 30])]; softShade(g, d, cx, cy - 90, 100, c, mulc(c, [0.8, 0.7, 0.55])); clip(g, d, () => { g.fillStyle = mulc(c, [1.04, 1.02, 0.86]); g.fillRect(cx - 14, cy - 150, 28, 130); }); P(g, d); fillLine(g, null); P(g, [[cx - 122, cy - 32], [cx + 122, cy - 32], [cx + 116, cy - 16], [cx - 116, cy - 16]]); fillLine(g, mulc(c, 0.9)); },
  straw: (g, cx, cy, o) => { const c = "#e9c86f"; const br = sup(cx, cy - 40, 172, 30, 2, 2); softShade(g, br, cx, cy - 40, 170, c, mulc(c, [0.8, 0.72, 0.6])); clip(g, br, () => { for (let i = -10; i <= 10; i++) line(g, [[cx + i * 18, cy - 70], [cx + i * 22, cy - 10]], 1.6, "#c99b42"); }); P(g, br); fillLine(g, null); const cr = [[cx - 82, cy - 46], ...qc([cx - 82, cy - 46], [cx - 84, cy - 132], [cx, cy - 130]), ...qc([cx, cy - 130], [cx + 84, cy - 132], [cx + 82, cy - 46])]; softShade(g, cr, cx, cy - 90, 90, c, mulc(c, [0.8, 0.72, 0.6])); clip(g, cr, () => { g.fillStyle = "#c0392b"; g.fillRect(cx - 100, cy - 78, 200, 22); }); P(g, cr); fillLine(g, null); },
  pilot: (g, cx, cy, o) => { const c = "#28324f"; const top = [[cx - 92, cy - 40], [cx - 118, cy - 112], ...qc([cx - 118, cy - 112], [cx, cy - 140], [cx + 118, cy - 112]), [cx + 92, cy - 40]]; softShade(g, top, cx, cy - 90, 110, c, mulc(c, 0.7)); P(g, top); fillLine(g, null); P(g, [[cx - 94, cy - 64], [cx + 94, cy - 64], [cx + 92, cy - 40], [cx - 92, cy - 40]]); fillLine(g, "#1a2238"); line(g, [[cx - 90, cy - 58], [cx + 90, cy - 58]], 3.5, "#e5c158"); P(g, [...qc([cx - 80, cy - 42], [cx, cy - 52], [cx + 80, cy - 42]), ...qc([cx + 80, cy - 42], [cx, cy - 14], [cx - 80, cy - 42])]); fillLine(g, "#14182a"); ell(g, cx, cy - 92, 10, 10, "#e5c158", 3); for (const s of [-1, 1]) { P(g, [[cx + s * 8, cy - 96], [cx + s * 40, cy - 104], [cx + s * 34, cy - 88], [cx + s * 8, cy - 86]]); fillLine(g, "#e5c158", 2.5); } },
  beanie: (g, cx, cy, o) => { const c = o.hatCol ?? "#c0392b"; const d = [[cx - 101, cy - 34], ...qc([cx - 101, cy - 34], [cx - 104, cy - 150], [cx, cy - 146]), ...qc([cx, cy - 146], [cx + 104, cy - 150], [cx + 101, cy - 34])]; softShade(g, d, cx, cy - 90, 100, c, mulc(c, 0.7)); clip(g, d, () => { for (let i = -6; i <= 6; i++) line(g, [[cx + i * 16, cy - 40], [cx + i * 13, cy - 150]], 2, mulc(c, 0.8)); }); P(g, d); fillLine(g, null); P(g, sup(cx, cy - 40, 106, 20, 2.2, 2.2)); fillLine(g, mulc(c, 0.88)); ell(g, cx, cy - 152, 18, 16, mulc(c, 1.15)); },
  tophat: (g, cx, cy, o) => { const c = "#24222a"; P(g, [[cx - 68, cy - 70], [cx - 74, cy - 230], [cx + 74, cy - 230], [cx + 68, cy - 70]]); fillLine(g, c); g.fillStyle = "#7c2630"; g.fillRect(cx - 69, cy - 104, 138, 26); line(g, [[cx - 69, cy - 104], [cx + 69, cy - 104]], 2.5); line(g, [[cx - 69, cy - 78], [cx + 69, cy - 78]], 2.5); P(g, sup(cx, cy - 70, 112, 16, 2, 2)); fillLine(g, c); line(g, [[cx - 50, cy - 210], [cx - 46, cy - 120]], 5, "#4a4752"); },
  laurel: (g, cx, cy) => { for (const s of [-1, 1]) for (let i = 0; i < 7; i++) { const a = (205 + i * 20) * D2R, x = cx + s * -Math.cos(a) * 98, y = cy - 20 + Math.sin(a) * 92; ell(g, x, y, 15, 7, i % 2 ? "#79a53e" : "#5f8a30", 2.6, s * (0.7 + i * 0.3)); } },
  bald: (g, cx, cy, o) => { for (const s of [-1, 1]) ell(g, cx + s * 94, cy - 6, 20, 30, o.hair ?? "#f2f0ea", 3.5); },
  bun: (g, cx, cy, o) => { HATS.hair(g, cx, cy, o); },
  long: (g, cx, cy, o) => { HATS.hair(g, cx, cy, o); },
  pigtails: (g, cx, cy, o) => { HATS.hair(g, cx, cy, o); },
  curly: (g, cx, cy, o) => { const c = o.hair ?? "#1e1714"; for (let i = 0; i < 9; i++) { const a = (195 + i * 19) * D2R; ell(g, cx + Math.cos(a) * 92, cy - 30 + Math.sin(a) * 86, 30, 28, i % 2 ? c : mulc(c, 1.2), 3.5); } },
  spiky: (g, cx, cy, o) => { const c = o.hair ?? "#f2f0ea", pts = []; for (let i = 0; i <= 12; i++) { const a = (188 + i * 164 / 12) * D2R, r = i % 2 ? 100 : 140; pts.push([cx + Math.cos(a) * r, cy - 22 + Math.sin(a) * r * 0.95]); } softShade(g, pts, cx, cy - 80, 120, c, mulc(c, 0.8)); P(g, pts); fillLine(g, null); },
};
const HAIR_BEHIND = {
  bun: (g, cx, cy, o) => ell(g, cx + 10, cy - 116, 40, 34, o.hair ?? "#2b211c"),
  long: (g, cx, cy, o) => { const c = o.hair ?? "#6b4226", pts = sup(cx, cy + 40, 110, 128, 2.2, 3); softShade(g, pts, cx, cy, 130, c, mulc(c, 0.7)); P(g, pts); fillLine(g, null); },
  pigtails: (g, cx, cy, o) => { for (const s of [-1, 1]) { ell(g, cx + s * 118, cy + 6, 30, 46, o.hair ?? "#5a3b2a", LW, s * -0.4); ell(g, cx + s * 96, cy - 30, 9, 9, "#e2453c", 3); } },
  curly: (g, cx, cy, o) => { const c = o.hair ?? "#1e1714"; for (let i = 0; i < 12; i++) { const a = (150 + i * 22) * D2R; ell(g, cx + Math.cos(a) * 108, cy - 10 + Math.sin(a) * 100, 36, 34, c, 3.5); } },
};

// ---------- clothes painted on the pill body ----------
const OUTFIT = {
  overalls: (g, b, o) => { const sl = o.top ?? "#f2b733"; for (const sd of [-1, 1]) { P(g, sup(b.cx + sd * (b.w / 2 - 6), b.y0 + 44, 26, 40, 2, 2)); fillLine(g, mulc(sl, 0.92), 3); }
    OUTFIT._overalls(g, b, o);
    g.setLineDash([7, 6]); line(g, [[b.cx - 30, b.y0 + 72], [b.cx + 30, b.y0 + 72], [b.cx + 30, b.y0 + 116], [b.cx - 30, b.y0 + 116], [b.cx - 30, b.y0 + 72]], 2.2, "#f2c14e"); line(g, [[b.x0 - 10, b.y0 + 124], [b.x1 + 10, b.y0 + 128]], 2.2, "#f2c14e"); g.setLineDash([]);
    for (let i = 0; i < 3; i++) line(g, qc([b.cx - 40 + i * 30, b.y1 - 70], [b.cx - 36 + i * 30, b.y1 - 40], [b.cx - 42 + i * 30, b.y1 - 12]), 2.2, mulc(o.pants ?? "#5d86b8", 0.75)); },
  _overalls: (g, b, o) => { g.fillStyle = o.top ?? "#f2b733"; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); const den = o.pants ?? "#5d86b8"; P(g, [[b.cx - 46, b.y0 + 62], [b.cx + 46, b.y0 + 62], [b.cx + 50, b.y0 + 116], [b.x1 + 20, b.y0 + 120], [b.x1 + 20, b.y1 + 20], [b.x0 - 20, b.y1 + 20], [b.x0 - 20, b.y0 + 120], [b.cx - 50, b.y0 + 116]]); fillLine(g, den, 3); for (const s of [-1, 1]) { line(g, [[b.cx + s * 40, b.y0 + 64], [b.cx + s * 52, b.y0 - 5]], 14, LINE); line(g, [[b.cx + s * 40, b.y0 + 64], [b.cx + s * 52, b.y0 - 5]], 9, den); ell(g, b.cx + s * 38, b.y0 + 70, 6, 6, "#e5c158", 2.5); } P(g, [[b.cx - 26, b.y0 + 80], [b.cx + 26, b.y0 + 80], [b.cx + 26, b.y0 + 112], [b.cx - 26, b.y0 + 112]]); fillLine(g, mulc(den, 0.92), 2.5); g.setLineDash([5, 5]); line(g, [[b.cx - 22, b.y0 + 84], [b.cx + 22, b.y0 + 84]], 1.6, "#e5c158"); g.setLineDash([]); if (o.patch) { P(g, [[b.cx - 12, b.y0 + 88], [b.cx + 12, b.y0 + 88], [b.cx + 12, b.y0 + 108], [b.cx - 12, b.y0 + 108]]); fillLine(g, o.patch, 2); } },
  suit: (g, b, o) => { const c = o.top ?? "#2b2f3d"; g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); P(g, [[b.cx - 30, b.y0 - 10], [b.cx + 30, b.y0 - 10], [b.cx, b.y0 + 96]]); fillLine(g, o.shirt ?? "#f6f3ee", 3); if (o.tie) { P(g, [[b.cx - 7, b.y0 + 8], [b.cx + 7, b.y0 + 8], [b.cx + 12, b.y0 + 74], [b.cx, b.y0 + 90], [b.cx - 12, b.y0 + 74]]); fillLine(g, o.tie, 3); } for (const s of [-1, 1]) { P(g, [[b.cx + s * 30, b.y0 - 10], [b.cx + s * 60, b.y0 + 4], [b.cx + s * 38, b.y0 + 44], [b.cx + s * 6, b.y0 + 110]]); fillLine(g, mulc(c, 1.15), 3); } if (o.trim) for (const s of [-1, 1]) line(g, [[b.cx + s * 31, b.y0 - 6], [b.cx + s * 5, b.y0 + 108]], 3, o.trim); ell(g, b.cx, b.y0 + 132, 4.5, 4.5, LINE, 0); ell(g, b.cx, b.y0 + 168, 4.5, 4.5, LINE, 0); },
  trench: (g, b, o) => { OUTFIT.suit(g, b, { ...o, top: o.top ?? "#c09257" }); g.fillStyle = mulc(o.top ?? "#c09257", 0.75); g.fillRect(b.x0 - 20, b.y0 + 150, b.w + 40, 16); line(g, [[b.x0 - 20, b.y0 + 150], [b.x1 + 20, b.y0 + 150]], 2.5); line(g, [[b.x0 - 20, b.y0 + 166], [b.x1 + 20, b.y0 + 166]], 2.5); for (const s of [-1, 1]) for (const k of [118, 186]) ell(g, b.cx + s * 26, b.y0 + k, 5, 5, "#4a3222", 2); },
  lab: (g, b, o) => { OUTFIT.suit(g, b, { ...o, top: "#f4f6f8", shirt: o.shirt ?? "#8dbbe4" }); P(g, [[b.cx + 22, b.y0 + 96], [b.cx + 52, b.y0 + 96], [b.cx + 52, b.y0 + 120], [b.cx + 22, b.y0 + 120]]); fillLine(g, "#e9edf1", 2.5); line(g, [[b.cx + 30, b.y0 + 86], [b.cx + 30, b.y0 + 104]], 4, "#3d6fb5"); line(g, [[b.cx + 41, b.y0 + 84], [b.cx + 41, b.y0 + 104]], 4, "#c0392b"); },
  toga: (g, b, o) => { g.fillStyle = "#f3eee2"; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); P(g, [[b.x0 - 20, b.y0 + 4], [b.x0 + 10, b.y0 - 20], [b.x1 + 20, b.y1 - 40], [b.x1 + 20, b.y1 + 10]]); fillLine(g, o.sash ?? "#6b3c8f", 3); for (let i = 0; i < 3; i++) line(g, qc([b.x0, b.y0 + 70 + i * 40], [b.cx - 10, b.y0 + 84 + i * 40], [b.cx + 30, b.y0 + 110 + i * 40]), 2.2, "#cfc6b2"); },
  hoodie: (g, b, o) => { const c = o.top ?? "#3f8f6f"; g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); P(g, sup(b.cx, b.y0 + 4, 52, 20, 2, 2)); fillLine(g, mulc(c, 0.86), 3); for (const s of [-1, 1]) line(g, [[b.cx + s * 12, b.y0 + 18], [b.cx + s * 14, b.y0 + 62]], 3, "#f4f1ea"); P(g, [[b.cx - 44, b.y0 + 140], [b.cx + 44, b.y0 + 140], [b.cx + 52, b.y0 + 186], [b.cx - 52, b.y0 + 186]]); fillLine(g, mulc(c, 0.92), 3); if (o.print) ell(g, b.cx, b.y0 + 96, 20, 20, o.print, 3); },
  vest: (g, b, o) => { g.fillStyle = o.top ?? "#5c6b7a"; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); for (const s of [-1, 1]) { P(g, [[b.cx + s * 12, b.y0 - 20], [b.cx + s * 90, b.y0 - 20], [b.cx + s * 90, b.y1 + 20], [b.cx + s * 10, b.y1 + 20]]); fillLine(g, "#ff8a1f", 3); } for (const y of [b.y0 + 100, b.y0 + 140]) { g.fillStyle = "#eef3f5"; g.fillRect(b.x0 - 20, y, b.w + 40, 12); line(g, [[b.x0 - 20, y], [b.x1 + 20, y]], 2); line(g, [[b.x0 - 20, y + 12], [b.x1 + 20, y + 12]], 2); } },
  pilot: (g, b, o) => { OUTFIT.suit(g, b, { ...o, top: "#28324f", tie: "#1a2238", trim: "#e5c158" }); for (const s of [-1, 1]) { P(g, [[b.cx + s * 40, b.y0 - 2], [b.cx + s * 74, b.y0 + 4], [b.cx + s * 72, b.y0 + 16], [b.cx + s * 40, b.y0 + 12]]); fillLine(g, "#e5c158", 2.5); } },
  school: (g, b, o) => { g.fillStyle = o.top ?? "#ffffff"; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); for (const s of [-1, 1]) { P(g, [[b.cx, b.y0 + 4], [b.cx + s * 34, b.y0 - 6], [b.cx + s * 24, b.y0 + 22]]); fillLine(g, "#ffffff", 2.5); } if (o.tie) { P(g, [[b.cx - 7, b.y0 + 8], [b.cx + 7, b.y0 + 8], [b.cx + 11, b.y0 + 70], [b.cx, b.y0 + 84], [b.cx - 11, b.y0 + 70]]); fillLine(g, o.tie, 3); } g.fillStyle = o.pants ?? "#3b5b9a"; g.fillRect(b.x0 - 20, b.y1 - 46, b.w + 40, 80); line(g, [[b.x0 - 20, b.y1 - 46], [b.x1 + 20, b.y1 - 46]], 3); if (o.backpack) for (const s of [-1, 1]) line(g, [[b.cx + s * 50, b.y0 - 10], [b.cx + s * 56, b.y1 - 50]], 12, o.backpack); },
  tee: (g, b, o) => { g.fillStyle = o.top ?? "#4f7fb8"; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40); line(g, qc([b.cx - 26, b.y0 - 4], [b.cx, b.y0 + 20], [b.cx + 26, b.y0 - 4]), 3); g.fillStyle = o.pants ?? "#3b3f52"; g.fillRect(b.x0 - 20, b.y1 - 46, b.w + 40, 80); line(g, [[b.x0 - 20, b.y1 - 46], [b.x1 + 20, b.y1 - 46]], 3); },
};

// ---------- props (thin outline style) ----------
const PROPS = {
  pipe: (g, x, y) => { line(g, qc([x, y], [x + 22, y + 14], [x + 40, y + 14]), 9); line(g, qc([x, y], [x + 22, y + 14], [x + 40, y + 14]), 5, "#3a271c"); P(g, [[x + 34, y - 10], [x + 60, y - 10], [x + 57, y + 20], [x + 46, y + 26], [x + 37, y + 20]]); fillLine(g, "#6a3f22", 3.5); ell(g, x + 47, y - 10, 13, 4, "#ff8a3d", 3); },
  clipboard: (g, x, y) => { P(g, [[x - 28, y - 40], [x + 28, y - 40], [x + 28, y + 34], [x - 28, y + 34]]); fillLine(g, "#b07a45", 3.5); P(g, [[x - 21, y - 30], [x + 21, y - 30], [x + 21, y + 27], [x - 21, y + 27]]); fillLine(g, "#fff", 2); for (let i = 0; i < 4; i++) line(g, [[x - 14, y - 18 + i * 11], [x + 14, y - 18 + i * 11]], 2, "#8a8a9a"); },
  flask: (g, x, y) => { const f = [[x - 7, y - 40], [x + 7, y - 40], [x + 7, y - 18], [x + 26, y + 18], [x - 26, y + 18], [x - 7, y - 18]]; P(g, f); fillLine(g, "#e9f6ff", 0); clip(g, f, () => { g.fillStyle = "#55e08a"; g.fillRect(x - 30, y - 2, 60, 24); }); P(g, f); fillLine(g, null, 3.5); ell(g, x + 6, y - 54, 6, 6, "#9cf0b8", 2.5); ell(g, x - 4, y - 70, 4, 4, "#9cf0b8", 2.5); },
  pitchfork: (g, x, y) => { line(g, [[x, y + 150], [x, y - 140]], 9); line(g, [[x, y + 150], [x, y - 140]], 5, "#a8743f"); line(g, [[x - 22, y - 140], [x + 22, y - 140]], 6); for (const dx of [-22, 0, 22]) line(g, [[x + dx, y - 140], [x + dx, y - 186]], 4.5); },
  wrench: (g, x, y) => { line(g, [[x, y], [x + 10, y - 60]], 13); line(g, [[x, y], [x + 10, y - 60]], 8, "#b6bec7"); ell(g, x + 12, y - 70, 17, 17, "#b6bec7", 3.5); ell(g, x + 12, y - 82, 7, 9, "#7a4a12", 0); },
  briefcase: (g, x, y) => { P(g, [[x - 36, y + 8], [x + 36, y + 8], [x + 36, y + 56], [x - 36, y + 56]]); fillLine(g, "#5a3524", 3.5); line(g, qc([x - 12, y + 8], [x, y - 10], [x + 12, y + 8]), 4); P(g, [[x - 5, y + 20], [x + 5, y + 20], [x + 5, y + 30], [x - 5, y + 30]]); fillLine(g, "#e5c158", 2); },
  scroll: (g, x, y) => { P(g, sup(x, y, 11, 36, 4, 4)); fillLine(g, "#f2e2b8", 3); for (const s of [-1, 1]) ell(g, x, y + s * 36, 15, 6, "#d9c08a", 3); },
  phone: (g, x, y) => { P(g, sup(x, y, 12, 22, 4, 4)); fillLine(g, "#22232b", 3); P(g, sup(x, y - 1, 9, 17, 4, 4)); fillLine(g, "#7cc4ff", 0); },
  book: (g, x, y) => { P(g, [[x - 32, y - 22], [x, y - 16], [x + 32, y - 22], [x + 32, y + 22], [x, y + 28], [x - 32, y + 22]]); fillLine(g, "#fff", 3); line(g, [[x, y - 16], [x, y + 28]], 2.5); },
  magnifier: (g, x, y) => { line(g, [[x, y], [x + 20, y - 24]], 10); line(g, [[x, y], [x + 20, y - 24]], 6, "#5a3524"); ell(g, x + 34, y - 44, 22, 22, "rgba(200,235,255,0.6)", 4.5); },
  coffee: (g, x, y) => { P(g, [[x - 14, y - 20], [x + 14, y - 20], [x + 11, y + 20], [x - 11, y + 20]]); fillLine(g, "#fff", 3); g.fillStyle = "#b0784a"; g.fillRect(x - 12, y - 6, 24, 10); P(g, [[x - 17, y - 27], [x + 17, y - 27], [x + 17, y - 19], [x - 17, y - 19]]); fillLine(g, "#5a3524", 2.5); },
  coin: (g, x, y) => { ell(g, x, y, 22, 22, "#f2c14e", 3.5); ell(g, x, y, 15, 15, null, 2); },
};

// ---------- the character ----------
// o: { kid, top, pants, shoes, outfit, tie, shirt, trim, hat, hatCol, band, hair, hairStyle, glasses, beard, moustache, goatee, backpack, sash, print, patch, laurel }
// opts: { pose: "stand"|"sit", expr, look, L, R, propL, propR, lean, headTilt, flip }
const rickBody = (g, o, opts = {}) => {
  const { pose = "stand", expr = "neutral", look = 0, L = "hang", R = "hang", propL = null, propR = null, headTilt = 0, weight = 1 } = opts;
  const kid = !!o.kid, BW = kid ? 62 : 66, BH = kid ? 170 : 225, LL = kid ? 175 : 255;
  const bodyBot = pose === "sit" ? 0 : -LL, bodyTop = bodyBot - BH;
  const hcy = bodyTop - 92 + 30, hcx = 0;
  const legCol = FC, limb = 11.5 * weight;
  const b = { cx: 0, x0: -BW, x1: BW, y0: bodyTop, y1: bodyBot, w: 2 * BW, h: BH };
  // legs
  if (pose === "sit") {
    for (const s of [-1, 1]) { const hx = s * 22, kx = s * 30, ky = bodyBot + 8, fy = bodyBot + LL * 0.66; limbStroke(g, qc([hx, bodyBot - 10], [kx + s * 2, ky - 4], [kx, ky + 6], 6), limb, limb, legCol); limbStroke(g, qc([kx, ky + 6], [kx + s * 4, (ky + fy) / 2], [kx + s * 2, fy], 10), limb, limb * 0.92, legCol); ell(g, kx + s * 12, fy + 2, 19 * weight, 9.5 * weight, o.shoes ?? FC, 0); }
  } else {
    for (const s of [-1, 1]) { const ph = opts.walk == null ? 0 : Math.sin(2 * Math.PI * (opts.walk + (s > 0 ? 0.5 : 0))), up = Math.max(0, ph) * 34, sw = ph * 10;
      const hx = s * 24, fx = hx + s * 2 + sw, fy = -6 - up; limbStroke(g, qc([hx, bodyBot - 10], [hx + s * 4 + sw * 0.5 + up * 0.4 * s, bodyBot + LL * 0.5 - up * 0.3], [fx, fy], 12), limb, limb * 0.92, legCol); ell(g, fx + s * 12, fy + 1, 19 * weight, 9.5 * weight, o.shoes ?? FC, 0); }
  }
  // backpack / long hair behind
  if (o.backpack) { P(g, sup(0, bodyTop + BH * 0.42, BW + 20, BH * 0.4, 3, 3)); fillLine(g, o.backpack, LW); }
  // arms (behind-the-body ones first)
  const sh = (s) => [s * (BW - 8), bodyTop + 52];
  const ARM = {
    hang: (s) => [sh(s), [s * (BW + 16), bodyTop + 120], [s * (BW + 12), bodyTop + 190]],
    hip: (s) => [sh(s), [s * (BW + 50), bodyTop + 110], [s * (BW - 2), bodyTop + 150]],
    wave: (s) => [sh(s), [s * (BW + 52), bodyTop + 20], [s * (BW + 62), bodyTop - 70]],
    up: (s) => [sh(s), [s * (BW + 40), bodyTop - 20], [s * (BW + 34), bodyTop - 110]],
    point: (s) => [sh(s), [s * (BW + 60), bodyTop + 50], [s * (BW + 120), bodyTop + 34]],
    hold: (s) => [sh(s), [s * (BW + 26), bodyTop + 130], [s * (BW - 30), bodyTop + 118]],
    holdUp: (s) => [sh(s), [s * (BW + 40), bodyTop + 120], [s * (BW + 34), bodyTop + 50]],
    staff: (s) => [sh(s), [s * (BW + 30), bodyTop + 120], [s * (BW + 34), bodyTop + 96]],
    chin: (s) => [sh(s), [s * (BW + 20), bodyTop + 110], [s * 20, hcy + 92]],
    mouth: (s) => [sh(s), [s * (BW + 34), bodyTop + 90], [s * 44, hcy + 56]],
    cross: (s) => [sh(s), [s * (BW + 10), bodyTop + 110], [-s * 26, bodyTop + 96]],
    thumb: (s) => [sh(s), [s * (BW + 44), bodyTop + 80], [s * (BW + 70), bodyTop + 34]],
  };
  const front = new Set(["hold", "chin", "mouth", "cross"]);
  const armPts = (s, pose) => { if (pose && typeof pose === 'object') { const A = (ARM[pose.a] ?? ARM.hang)(s), B = (ARM[pose.b] ?? ARM.hang)(s), t = pose.t; return A.map((p, i) => [p[0] + (B[i][0] - p[0]) * t, p[1] + (B[i][1] - p[1]) * t]); } return (ARM[pose] ?? ARM.hang)(s); };
  const pname = (p) => (p && typeof p === 'object' ? (p.t < 0.5 ? p.a : p.b) : p);
  const drawArm = (s, pose0, prop) => {
    const [a, k, h] = armPts(s, pose0), pose = pname(pose0);
    limbStroke(g, qc(a, k, h, 10), limb, limb * 0.9);
    if (prop && PROPS[prop] && prop !== "pipe") PROPS[prop](g, h[0], h[1]);
    ell(g, h[0], h[1], 10.5 * weight, 10.5 * weight, FC, 0);
    if (pose === "point") line(g, [[h[0], h[1]], [h[0] + s * 22, h[1] - 3]], 7, FC);
    if (pose === "thumb") line(g, [[h[0], h[1]], [h[0] + s * 4, h[1] - 22]], 7, FC);
  };
  [[-1, L, propL], [1, R, propR]].forEach(([s, p, pr]) => { if (!front.has(pname(p))) drawArm(s, p, pr); });
  // body pill
  const bcy = (bodyTop + bodyBot) / 2, pill = sup(0, bcy, BW, BH / 2, 2.2, 2.5).map(([x, y]) => [x * (1 + 0.13 * (y - bcy) / (BH / 2)), y]);
  g.save(); P(g, pill); g.clip(); (OUTFIT[o.outfit ?? "tee"])(g, b, o);
  const shg = g.createLinearGradient(-BW, 0, BW, 0); shg.addColorStop(0, "rgba(255,255,255,0.20)"); shg.addColorStop(0.55, "rgba(0,0,0,0)"); shg.addColorStop(1, "rgba(30,15,40,0.22)"); g.fillStyle = shg; g.fillRect(-BW - 10, bodyTop - 10, 2 * BW + 20, BH + 20);
  { const bg = g.createLinearGradient(0, bodyTop + BH * 0.5, 0, bodyBot); bg.addColorStop(0, "rgba(20,10,35,0)"); bg.addColorStop(1, "rgba(20,10,35,0.30)"); g.fillStyle = bg; g.fillRect(-BW - 10, bodyTop - 10, 2 * BW + 20, BH + 20);
    g.fillStyle = "rgba(255,255,255,0.34)"; g.beginPath(); g.ellipse(-BW * 0.46, bodyTop + BH * 0.3, BW * 0.13, BH * 0.22, 0.1, 0, 7); g.fill(); g.fillStyle = "rgba(255,255,255,0.5)"; g.beginPath(); g.ellipse(-BW * 0.5, bodyTop + BH * 0.16, BW * 0.07, BH * 0.045, 0.3, 0, 7); g.fill(); }
  g.restore();
  inkRing(g, pill, 11 * weight, 0.35, Math.PI * 0.5, FC);
  [[-1, L, propL], [1, R, propR]].forEach(([s, p, pr]) => { if (front.has(pname(p))) drawArm(s, p, pr); });
  // head
  g.save(); if (headTilt) { g.translate(hcx, hcy + 90); g.rotate(headTilt * D2R); g.translate(-hcx, -(hcy + 90)); }
  if (HAIR_BEHIND[o.hairStyle] && !["hardhat", "pilot"].includes(o.hat)) HAIR_BEHIND[o.hairStyle](g, hcx, hcy, o);
  const hp = sup(hcx, hcy, 102, 95, 2.05, 2.25, 80);
  softShade(g, hp, hcx, hcy, 100, HEAD, HEAD_SH); inkRing(g, hp, 14 * weight, 0.35, Math.PI * 0.5, FC);
  if (o.beard) { const bc = o.beard, top = hcy + 62;
    const bp = [[hcx - 72, top - 18], ...qc([hcx - 72, top - 18], [hcx - 92, top + 70], [hcx - 40, top + 104]), ...qc([hcx - 40, top + 104], [hcx - 20, top + 92], [hcx, top + 118]), ...qc([hcx, top + 118], [hcx + 20, top + 92], [hcx + 40, top + 104]), ...qc([hcx + 40, top + 104], [hcx + 92, top + 70], [hcx + 72, top - 18]), ...qc([hcx + 72, top - 18], [hcx, top + 20], [hcx - 72, top - 18])];
    softShade(g, bp, hcx, top + 40, 90, bc, mulc(bc, 0.82)); inkRing(g, bp, 9 * weight, 0.3, Math.PI * 0.5, FC);
    for (const dx of [-36, -12, 12, 36]) line(g, qc([hcx + dx, top + 34], [hcx + dx * 1.15, top + 62], [hcx + dx * 0.9, top + 88]), 3, mulc(bc, 0.78)); }
  g.save(); g.translate(hcx, hcy - 8); g.scale(1.2, 1.2); g.translate(-hcx, -(hcy - 8));
  face(g, hcx, hcy, expr, look, { blink: opts.blink, talk: opts.talk, moustache: o.moustache, goatee: o.goatee, browCol: o.beard && o.hairStyle === "bald" ? "#9a958c" : LINE });
  g.restore();
  
  if (o.glasses === "goggles") { line(g, [[hcx - 100, hcy + 6], [hcx + 100, hcy + 6]], 9, "#3b3f52"); for (const s of [-1, 1]) ell(g, hcx + s * 30, hcy + 10, 22, 20, "rgba(190,232,255,0.55)", 5); }
  else if (o.glasses === "aviator") { for (const s of [-1, 1]) { P(g, [[hcx + s * 6, hcy - 4], [hcx + s * 54, hcy - 6], [hcx + s * 50, hcy + 20], [hcx + s * 30, hcy + 28], [hcx + s * 10, hcy + 16]]); fillLine(g, "#2a2f3a", 3.5); } line(g, [[hcx - 6, hcy - 2], [hcx + 6, hcy - 2]], 3.5); }
  else if (o.glasses === "round") { for (const s of [-1, 1]) ell(g, hcx + s * 30, hcy + 10, 20, 18, "rgba(255,255,255,0.25)", 4); line(g, [[hcx - 10, hcy + 8], [hcx + 10, hcy + 8]], 4); }
  const hk = o.hat ?? o.hairStyle ?? (o.hair ? "hair" : null);
  const FIT = { cap: [14, 1], fedora: [30, 0.9], hardhat: [28, 0.84], straw: [30, 0.95], pilot: [16, 0.86], beanie: [26, 0.84], tophat: [24, 0.95], hair: [10, 1], bun: [10, 1], long: [10, 1], pigtails: [10, 1], spiky: [6, 1], curly: [10, 1] };
  if (hk && HATS[hk]) { const [dy, sx] = FIT[hk] ?? [0, 1]; g.save(); g.translate(hcx, hcy - dy); g.scale(sx, 1); HATS[hk](g, 0, 0, o); g.restore(); }
  if (hk && hk !== "bald") { g.save(); g.globalAlpha = 0.42; line(g, qc([hcx - 74, hcy - 50], [hcx - 62, hcy - 92], [hcx - 24, hcy - 104]), 8, "#ffffff"); g.globalAlpha = 0.6; ell(g, hcx - 78, hcy - 30, 4, 6, "#ffffff", 0); g.restore(); }
  else { g.save(); g.globalAlpha = 0.9; line(g, qc([hcx - 70, hcy - 44], [hcx - 58, hcy - 78], [hcx - 30, hcy - 88]), 6, "#ffffff"); g.restore(); }
  if (o.laurel) HATS.laurel(g, hcx, hcy, o);
  if (propL === "pipe" || propR === "pipe") PROPS.pipe(g, hcx + 30, hcy + 30);
  g.restore();
};
export const SIT_LIFT = (kid) => 0; // in pose "sit" the origin is the seat (bottom of the body)

// squash & stretch around the feet; everything else lives in rickBody
export const rick = (g, o, opts = {}) => { const q = opts.squash || 0; if (!q) return rickBody(g, o, opts); g.save(); g.scale(1 + q, 1 - q); rickBody(g, o, opts); g.restore(); };

// ---------- story additions, same locked look (thick FC ink, soft shade, painted detail) ----------
OUTFIT.dress = (g, b, o) => {
  const c = o.top ?? "#8a4f7d"; g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40);
  // white collar, buttons, belt, skirt pleats
  for (const s of [-1, 1]) { P(g, [[b.cx, b.y0 + 6], [b.cx + s * 40, b.y0 - 6], [b.cx + s * 30, b.y0 + 26]]); fillLine(g, "#f6f1e6", 3); }
  for (const k of [50, 80]) ell(g, b.cx, b.y0 + k, 5, 5, "#f6f1e6", 2.5);
  g.fillStyle = mulc(c, 0.7); g.fillRect(b.x0 - 20, b.y0 + 108, b.w + 40, 14); line(g, [[b.x0 - 20, b.y0 + 108], [b.x1 + 20, b.y0 + 108]], 2.5); line(g, [[b.x0 - 20, b.y0 + 122], [b.x1 + 20, b.y0 + 122]], 2.5);
  for (let i = -2; i <= 2; i++) line(g, [[b.cx + i * 22, b.y0 + 130], [b.cx + i * 30, b.y1 + 10]], 2.2, mulc(c, 0.72));
};
HATS.flatcap = (g, cx, cy, o) => { const c = o.hatCol ?? "#6b5a48"; g.save(); g.translate(cx, cy - 12); g.rotate(-5 * D2R);
  const top = [[-84, -62], ...qc([-84, -62], [-92, -128], [10, -126]), ...qc([10, -126], [104, -120], [96, -62]), ...qc([96, -62], [10, -74], [-84, -62])];
  softShade(g, top, 0, -100, 95, c, mulc(c, 0.7)); clip(g, top, () => { for (let i = -5; i <= 5; i++) line(g, [[i * 18, -130], [i * 20, -60]], 1.6, mulc(c, 0.8)); });
  inkRing(g, top, 9, 0.3, Math.PI * 0.5, FC); ell(g, 6, -124, 8, 5, mulc(c, 0.85), 3.5);
  const vis = [...qc([-66, -66], [10, -78], [86, -66]), ...qc([86, -66], [20, -46], [-66, -66])]; softShade(g, vis, 0, -60, 70, mulc(c, 0.9), mulc(c, 0.62)); inkRing(g, vis, 8, 0.3, Math.PI * 0.5, FC); g.restore(); };
HATS.bowler = (g, cx, cy, o) => { const c = o.hatCol ?? "#2a2428"; g.save(); g.translate(cx, cy - 14); g.rotate(-4 * D2R);
  const dome = [[-74, -70], ...qc([-74, -70], [-80, -170], [0, -168]), ...qc([0, -168], [80, -170], [74, -70])];
  softShade(g, dome, 0, -120, 85, c, mulc(c, 0.6)); clip(g, dome, () => { g.fillStyle = "#4a2a2e"; g.fillRect(-90, -96, 180, 22); line(g, [[-30, -150], [-20, -110]], 6, mulc(c, 1.8)); }); inkRing(g, dome, 9, 0.3, Math.PI * 0.5, FC);
  const br = sup(0, -70, 112, 15, 2, 2); softShade(g, br, 0, -70, 110, mulc(c, 1.1), mulc(c, 0.7)); inkRing(g, br, 8, 0.3, Math.PI * 0.5, FC); g.restore(); };
HATS.gendarme = (g, cx, cy, o) => { const c = "#26304d"; g.save(); g.translate(cx, cy - 10);
  const top = [[-82, -62], [-90, -146], ...qc([-90, -146], [0, -158], [90, -146]), [82, -62]]; softShade(g, top, 0, -110, 95, c, mulc(c, 0.65));
  clip(g, top, () => { g.fillStyle = "#b52a32"; g.fillRect(-100, -150, 200, 16); g.fillStyle = "#e5c158"; g.fillRect(-100, -86, 200, 8); }); inkRing(g, top, 9, 0.3, Math.PI * 0.5, FC);
  ell(g, 0, -114, 11, 13, "#e5c158", 4);
  const vis = [...qc([-70, -64], [0, -72], [70, -64]), ...qc([70, -64], [0, -40], [-70, -64])]; softShade(g, vis, 0, -58, 70, "#141826", "#0b0d16"); inkRing(g, vis, 8, 0.3, Math.PI * 0.5, FC); g.restore(); };
OUTFIT.uniform = (g, b, o) => { OUTFIT.suit(g, b, { ...o, top: "#26304d", tie: "#141826", trim: "#e5c158" }); for (const k of [120, 150, 180]) ell(g, b.cx, b.y0 + k, 5, 5, "#e5c158", 2.5); P(g, [[b.cx + 30, b.y0 + 40], [b.cx + 52, b.y0 + 40], [b.cx + 52, b.y0 + 62], [b.cx + 41, b.y0 + 70], [b.cx + 30, b.y0 + 62]]); fillLine(g, "#e5c158", 2.5); };
OUTFIT.apron = (g, b, o) => { OUTFIT.tee(g, b, o); P(g, [[b.cx - 46, b.y0 + 40], [b.cx + 46, b.y0 + 40], [b.cx + 56, b.y1 + 20], [b.cx - 56, b.y1 + 20]]); fillLine(g, "#f1ece0", 3); line(g, [[b.cx - 46, b.y0 + 40], [b.cx - 40, b.y0 - 10]], 3); line(g, [[b.cx + 46, b.y0 + 40], [b.cx + 40, b.y0 - 10]], 3); P(g, [[b.cx - 22, b.y0 + 110], [b.cx + 22, b.y0 + 110], [b.cx + 22, b.y0 + 140], [b.cx - 22, b.y0 + 140]]); fillLine(g, "#e6dfd0", 2.5); };
PROPS.envelope = (g, x, y) => { P(g, [[x - 34, y - 22], [x + 34, y - 22], [x + 34, y + 22], [x - 34, y + 22]]); fillLine(g, "#efe3c4", 4, FC); line(g, [[x - 34, y - 22], [x, y + 4], [x + 34, y - 22]], 3.5, FC); ell(g, x, y + 4, 7, 7, "#b52a32", 2.5); P(g, [[x - 20, y - 30], [x + 18, y - 30], [x + 18, y - 22], [x - 20, y - 22]]); fillLine(g, "#7fae5a", 2.5, FC); };
PROPS.bill = (g, x, y) => { P(g, [[x - 26, y - 30], [x + 26, y - 30], [x + 30, y + 190], [x - 22, y + 196]]); fillLine(g, "#fbf6e8", 4, FC); for (let i = 0; i < 12; i++) line(g, [[x - 16, y - 14 + i * 16], [x + 16 + (i % 3) * 3, y - 14 + i * 16]], 3, "#8a8a9a"); g.fillStyle = "#c0392b"; g.font = "bold 30px sans-serif"; g.fillText("$$$", x - 22, y + 184); ell(g, x, y - 32, 30, 8, "#e8dfc8", 3.5); };
PROPS.cash = (g, x, y) => { for (let i = 0; i < 3; i++) { P(g, [[x - 34, y - 14 + i * 7], [x + 34, y - 18 + i * 7], [x + 36, y + 10 + i * 7], [x - 32, y + 14 + i * 7]]); fillLine(g, "#8fbf6a", 3.5, FC); } ell(g, x, y + 4, 9, 9, "#5f8a3c", 2.5); };
PROPS.cigar = (g, x, y) => { line(g, [[x, y], [x + 34, y + 6]], 11, FC); line(g, [[x, y], [x + 34, y + 6]], 6.5, "#7a4a2a"); ell(g, x + 36, y + 6, 5, 5, "#ff8a3d", 0); };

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
  [-1, 1].forEach((s, i) => { const ek = F.eyes[i], x = s * ex + lx, col = m.eyes[i]; if (m.blind) { line(k, qc([x - 19, ey - 1], [x, ey + 11], [x + 19, ey - 1]), 7.5, FC); for (const d of [-11, 0, 11]) line(k, [[x + d - 2, ey - 4 + (d ? 0 : 3)], [x + d + 2, ey + 13 + (d ? 0 : 3)]], 4, FC); return; } if (opts.blink && !["dash", "happy", "chev", "wink"].includes(ek)) return;
    const ER = m.eyeR ? m.eyeR[i] : 1, bar = m.pupil === "bar"; if (ek === "dot" || ek === "ring") { const r = (ek === "ring" ? 20 : 16) * K * ER; if (m.ring) ell(k, x, ey, r + 8, r + 8, m.ring, 0); ell(k, x, ey, r, r, col, 5.5); ell(k, x + lx * 0.3, ey + 1, r * (bar ? 0.64 : 0.34), r * (bar ? 0.2 : 0.5), FC, 0); ell(k, x - r * 0.32, ey - r * 0.36, r * 0.17, r * 0.17, "#ffffff", 0); }
    else if (ek === "half" || ek === "smug") { const r = 16 * K * ER; k.save(); k.beginPath(); k.rect(x - r - 8, ey - 4, 2 * r + 16, r + 12); k.clip(); ell(k, x, ey, r, r, col, 5.5); ell(k, x + lx * 0.3, ey + 3, r * (bar ? 0.6 : 0.34), r * (bar ? 0.2 : 0.42), FC, 0); k.restore(); line(k, [[x - r - 3, ey - 4], [x + r + 3, ey - 4]], 7, FC); }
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
    (T >= 3 ? [-0.55, 0.1, 0.6] : T === 2 ? [-0.45, 0.4] : [0.2]).forEach((u, i) => { const q = lip[Math.round((u + 1) / 2 * 16)]; tooth(q[0], q[1] - 2, 7, [26, 18, 30][i]); }); line(k, lip, 7, FC); }
  if (m.tusks) for (const s of [-1, 1]) tooth(mx + s * (m.tuskX ?? 50), my + 24, 6.5, 36, true); };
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
  const drawLeg = ({ s, kind, kn, hk, ft, toe, hp, noRing, tw = [78, 56] }) => { const h = hp ? [X(hp[0], hp[2]), hp[1]] : [X(s * 74, 0), HIP - 6], k = [X(kn[0], kn[2]), kn[1] + bob * 0.5], q = [X(hk[0], hk[2]), hk[1]], f = [X(ft[0], ft[2]), ft[1]], claw = kind === "claw", sc = c.scale ?? "#d9a436";
    fat(g, thru(k, q, [f[0], f[1] - (claw ? 16 : 30)], 12), claw ? 34 : 46, claw ? 21 : 31, claw ? sc : dkf);
    if (claw) { for (const t of [0.35, 0.55, 0.75]) { const a = [k[0] + (q[0] - k[0]) * t * 1.2, k[1] + (f[1] - k[1]) * t]; line(g, [[a[0] - 11, a[1]], [a[0] + 11, a[1] + 3]], 3.4, mulc(sc, 0.62)); } clawFoot(g, f, X, sc, 1.25); }
    else { const w = 32 + 9 * asn, hx = f[0] + X(0, 12), q2 = [[hx - w, f[1] + 5], ...qc([hx - w, f[1] + 5], [hx - w * 0.96, f[1] - 28], [hx - w * 0.5, f[1] - 32]), ...qc([hx + w * 0.5, f[1] - 32], [hx + w * 0.96, f[1] - 28], [hx + w, f[1] + 5])];
      g.save(); g.translate(hx, f[1]); g.rotate(toe * sn * 0.8); g.translate(-hx, -f[1]); softShade(g, q2, hx, f[1] - 16, 40, c.hoof ?? "#3a3038", "#17131a"); P(g, q2); fillLine(g, null, 7, FC); line(g, [[hx - w * 0.52, f[1] - 21], [hx - w * 0.2, f[1] - 24]], 4.5, "rgba(255,255,255,0.5)");
      const tq = []; for (let i = 0; i <= 6; i++) tq.push([hx - w * 0.92 + i * w * 0.307, f[1] - 30 + (i % 2 ? 13 : 0)]); P(g, [[hx - w * 0.92, f[1] - 46], ...tq, [hx + w * 0.92, f[1] - 46]]); fillLine(g, dkf, 5, FC); g.restore(); if (c.anklet && !noRing) { const ay = f[1] - 56; line(g, [[f[0] - 25, ay], [f[0] + 25, ay + 3]], 16, FC); line(g, [[f[0] - 24, ay], [f[0] + 24, ay + 3]], 8.5, c.anklet); ell(g, f[0] + 6, ay + 13, 6, 6, c.anklet, 3.4); } }
    fat(g, thru(h, [(h[0] + k[0]) / 2 + s * 7 * cs, (h[1] + k[1]) / 2], k, 8), tw[0], tw[1], fur); };
  const tail = () => { if (!c.tail) return; const b0 = [X(0, -150), HIP - 16], m = [X(0, -212), HIP - 72], t = [X(0, -200), HIP - 132]; fat(g, thru(b0, m, t, 10), 36, 16, fur); const q = sup(t[0], t[1] - 8, 22, 27, 2, 2, 24); softShade(g, q, t[0], t[1] - 10, 30, dkf, mulc(dkf, 0.7)); P(g, q); fillLine(g, null, 6.5, FC); };
  // ----- arms: long, down to the knees, a paw with three claws -----
  const SH = (s) => [s * 148, SHY, 0];
  const ARM = { hang: [[218, -470, 6], [204, -318, 34]], hip: [[248, -486, -16], [178, -402, 40]], up: [[240, -700, 18], [200, -852, 52]], wave: [[244, -640, 18], [254, -780, 40]], point: [[230, -592, 34], [286, -614, 70]], fwd: [[188, -566, 100], [150, -528, 206]],
    hold: [[206, -474, 66], [70, -428, 160]], chin: [[208, -522, 66], [58, -604, 152]], grab: [[214, -606, 96], [124, -648, 196]], staff: [[216, -500, 40], [206, -420, 86]], cross: [[190, -470, 70], [-30, -470, 150]] };
  const a3 = (s, p) => { if (p === "swing") { const a = wk == null ? 0 : Math.cos(2 * Math.PI * (wk + (s > 0 ? 0.5 : 0))), A = 60 + 50 * run; return [SH(s), [s * 214, -470 + bob, a * A * 0.5], [s * 204, -324 + bob - 20 * Math.abs(a), a * A + 20]]; }
    const q = ARM[p] ?? ARM.hang; return [SH(s), [s * q[0][0], q[0][1] + bob, q[0][2]], [s * q[1][0], q[1][1] + bob, q[1][2]]]; };
  const arm3 = (s, p) => { if (p && typeof p === "object") { const A = a3(s, p.a), B = a3(s, p.b); return A.map((v, i) => v.map((x, j) => x + (B[i][j] - x) * p.t)); } return a3(s, p); };
  const arms = [[-1, L, propL], [1, R, propR]].map(([s, p, pr]) => { const q = arm3(s, p), v = q.map(([x, y, z]) => [X(x, z), y]); return { s, pr, v, d: Z(q[1][0], q[1][2]) * 0.5 + Z(q[2][0], q[2][2]) * 0.5 }; });
  const drawArm = ({ pr, v }) => { const ap = thru(v[0], v[1], v[2], 14); if (c.shag) { const m = ap[7], up = v[2][1] < v[0][1] ? -1 : 1; for (const d of [-20, 0, 20]) { P(g, [[m[0] + d - 13, m[1]], [m[0] + d + (d ? d * 0.3 : 0), m[1] + up * (58 - Math.abs(d) * 0.6)], [m[0] + d + 13, m[1]]]); fillLine(g, dkf, 4.5, FC); } } fat(g, ap, 68, 48, fur); const [hx, hy] = v[2], e = ap[11], l = Math.hypot(hx - e[0], hy - e[1]) || 1, ux = (hx - e[0]) / l, uy = (hy - e[1]) / l;
    if (pr && PROPS[pr]) { g.save(); g.translate(hx, hy); g.scale(1.16, 1.16); PROPS[pr](g, 0, 0); g.restore(); }
    for (const a of [-0.62, 0, 0.62]) { const ca = Math.cos(a), sa = Math.sin(a), dx = ux * ca - uy * sa, dy = ux * sa + uy * ca, bx = hx + dx * 26, by = hy + dy * 26; P(g, [[bx - dy * 11, by + dx * 11], [bx + dx * 50 * (c.clawK ?? 1), by + dy * 50 * (c.clawK ?? 1)], [bx + dy * 11, by - dx * 11]]); fillLine(g, c.claws ?? "#f4ecd2", 4.5, FC); }
    const pw = sup(hx, hy, 41, 38, 2.2, 2.2, 28); softShade(g, pw, hx, hy, 46, fur, dkf); P(g, pw); fillLine(g, null, 7, FC); };
  // ----- body: a heavy egg, wide at the shoulders, hunched forward when seen from the side -----
  const body = sup(0, BCY, BRX, BRY, 2.3, 2.5, 72).map(([x, y]) => { const t = (y - BCY) / BRY; return [x * (1 - 0.13 * t) - sn * 22 * hunch * t, y]; }), WB = BRX0 * 1.16, y0 = BCY - BRY - 10, y1 = BCY + BRY + 10;
  const furTex = (k, back) => { k.fillStyle = fur; k.fillRect(-WB - 4, y0, 2 * WB + 8, y1 - y0); for (let r = 0; r < 14; r++) { const y = y0 + 22 + r * 31, off = r % 2 ? 14 : 0, q = []; for (let x = -WB - 20 + off; x <= WB + 20; x += 28) q.push([x, y], [x + 14, y + 17]); line(k, q, 3.4, mulc(fur, r % 3 ? 0.62 : 1.36)); }
    if (back) { line(k, [[0, y0 + 40], [0, y1 - 40]], 16, dkf); for (let r = 0; r < 9; r++) line(k, [[-16, y0 + 60 + r * 40], [0, y0 + 78 + r * 40], [16, y0 + 60 + r * 40]], 3.4, mulc(fur, 1.36)); }
    else if (c.belly) { const q = sup(0, BCY + 34, 94, BRY * 0.64, 2, 2.4); P(k, q); fillLine(k, c.belly, 0); clip(k, q, () => { for (let r = 0; r < 8; r++) line(k, qc([-84, BCY - 84 + r * 34], [0, BCY - 70 + r * 34], [84, BCY - 84 + r * 34]), 3, mulc(c.belly, 0.74)); }); } };
  const shag = () => { if (!c.shag) return; const q = body.map(([x, y], i) => { const dx = x, dy = y - BCY, l = Math.hypot(dx, dy) || 1, side = Math.min(1, Math.abs(dx) / BRX * 1.25 + (dy < -BRY * 0.55 ? 0.5 : 0)), k = (i % 2 ? 34 : 4) * side; return [x + dx / l * k + (i % 2 ? 5 * Math.sign(dx) : 0), y + dy / l * k + (i % 2 ? 14 : 0)]; }); softShade(g, q, 0, BCY, BRX * 1.3, dkf, mulc(dkf, 0.8)); P(g, q); fillLine(g, null, 7, FC); };
  const neck = () => { if (!c.necklace || cs < 0.25) return; const y = SHY + 92, w = BRX * 0.78 * cs, sh = -sn * 30, a = qc([-w + sh, y - 34], [sh, y + 86], [w + sh, y - 34], 14); line(g, a, 8, FC); line(g, a, 3.6, "#c9a26b");
    [2, 4, 6, 7, 8, 10, 12].forEach((i, j) => { const [x, yy] = a[i]; if (j === 3) { ell(g, x, yy + 16, 16, 18, c.necklace, 5.5); ell(g, x, yy + 16, 6, 7, "#fffdf2", 0); ell(g, x, yy + 17, 3, 3.4, FC, 0); } else { P(g, [[x - 7.5, yy + 2], [x + 7.5, yy + 2], [x + (j % 2 ? 3 : -3), yy + 32]]); fillLine(g, "#f4ecd2", 4, FC); } }); };
  const drawBody = () => { shag(); g.save(); P(g, body); g.clip(); wrapTurn(g, 0, WB, y0, y1, th, (k) => furTex(k, false), 76 * D2R); if (cs < 0.86) wrapTurn(g, 4, WB, y0, y1, normA(th + Math.PI), (k) => furTex(k, true)); bodyLight(g, BRX, BCY, BRY); g.restore(); inkRing(g, body, 13, 0.35, Math.PI * 0.5, FC); };
  // ----- patchwork skirt tied with a rope -----
  const skirt = () => { if (!c.skirt) return; const ya = BCY + BRY * 0.4, yb = BCY + BRY + 30, wT = BRX * 0.93 * (1 - 0.13 * 0.4), wB = BRX * 0.98, sh = -sn * 22 * hunch * 0.7, top = qc([-wT + sh, ya], [sh, ya + 16], [wT + sh, ya], 12), sk = [...top]; for (let i = 0; i <= 8; i++) sk.push([wB + sh - i * wB / 4, (i % 2 ? yb : yb - 26) + (i === 4 ? 8 : 0)]);
    const cols = c.patches ?? ["#8a4f9a", "#d9a436", "#c0453a", "#3f8f8a", "#7a5a3a"], patch = (k) => { k.fillStyle = cols[0]; k.fillRect(-WB - 4, ya - 24, 2 * WB + 8, yb - ya + 60); let i = 1; for (const [yy, hh, ox] of [[ya - 8, 66, 0], [ya + 58, 96, 30]]) for (let x = -WB - 30; x < WB; x += 64) { k.fillStyle = cols[i++ % cols.length]; k.fillRect(x + ox, yy, 64, hh); k.lineWidth = 3; k.strokeStyle = FC; k.strokeRect(x + ox, yy, 64, hh); k.setLineDash([6, 5]); k.strokeStyle = "rgba(255,248,230,0.85)"; k.lineWidth = 2.4; k.strokeRect(x + ox + 7, yy + 7, 50, hh - 14); k.setLineDash([]); } };
    g.save(); P(g, sk); g.clip(); wrapTurn(g, 0, WB, ya - 24, yb + 30, th, patch, 89 * D2R); if (cs < 0.86) wrapTurn(g, 4, WB, ya - 24, yb + 30, normA(th + Math.PI), patch); bodyLight(g, BRX, BCY, BRY); g.restore(); P(g, sk); fillLine(g, null, 8, FC); line(g, top, 13, FC); line(g, top, 7, "#c9a26b"); };
  // ----- head: low on the shoulders, wide jaw -----
  const hth = o.headView ? normA((view + o.headView) * D2R) : th, hsn = Math.sin(hth), hcs = Math.cos(hth), XH = (x, z) => x * hcs + z * hsn, ZH = (x, z) => z * hcs - x * hsn, thF = Math.sign(hth) * FACETURN(Math.abs(hth) / D2R) * D2R, hback = hcs < -0.2;
  const hrx = 134 - 5 * Math.abs(hsn), hp = sup(0, 0, hrx, HRY, 2.05, 2.3, 80).map(([x, y]) => [x * (1 + 0.07 * y / HRY), y]), FS = c.faceK ?? 1.4, FY = c.faceY ?? 4;
  // ----- quad: a goat's body on four legs (c.quad). L / R: "up" on both rears her up, "wave" / "point" lift one front leg -----
  const wOf = (p, n) => (p === n ? 1 : p && typeof p === "object" ? (p.a === n ? 1 - p.t : 0) + (p.b === n ? p.t : 0) : 0);
  const QD = c.quad ? (() => { const ph = 0.6 * Math.min(wOf(L, "up"), wOf(R, "up")), cp = Math.cos(ph), sp = Math.sin(ph), R3 = ([x, y, z]) => { const dy = y + 200, dz = z + 150; return [x, -200 + dy * cp - dz * sp + bob, -150 + dz * cp + dy * sp]; }, pr = (v) => { const [x, y, z] = R3(v); return [X(x, z), y]; };
    const mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t), hd = pr([0, -672, 160]); return { ph, R3, pr, mix, head: [hd[0], hd[1]] }; })() : null;
  const drawQuad = (head, mane, hback) => { const { ph, R3, pr, mix } = QD, SEC = [[-204, -392, 74, 86], [-156, -378, 100, 116], [-40, -364, 96, 110], [40, -374, 104, 122], [84, -388, 80, 96]];   // spine: z, y, half width, half height
    const at = (z) => { let i = 0; while (i < SEC.length - 2 && z > SEC[i + 1][0]) i++; const t = Math.max(0, Math.min(1, (z - SEC[i][0]) / (SEC[i + 1][0] - SEC[i][0]))); return mix(SEC[i], SEC[i + 1], t); }, surf = (z, phi) => { const S_ = at(z); return [S_[2] * Math.sin(phi), S_[1] - S_[3] * Math.cos(phi), z]; };
    const cloud = []; for (const [z, y, rx, ry] of SEC) for (let a = 0; a < 40; a++) { const t = a / 40 * 2 * Math.PI; cloud.push(pr([rx * Math.sin(t), y - ry * Math.cos(t), z])); } for (const [zz, y, r] of [[-204, -392, 34], [84, -388, 30]]) for (let a = 0; a < 16; a++) { const t = a / 16 * 2 * Math.PI; cloud.push(pr([r * Math.sin(t), y - r * 1.4 * Math.cos(t), zz + Math.sign(zz) * 34])); }
    cloud.sort((a, b) => a[0] - b[0] || a[1] - b[1]); const cr = (o_, a, b) => (a[0] - o_[0]) * (b[1] - o_[1]) - (a[1] - o_[1]) * (b[0] - o_[0]), half = (P_) => { const h = []; for (const p of P_) { while (h.length > 1 && cr(h[h.length - 2], h[h.length - 1], p) <= 0) h.pop(); h.push(p); } h.pop(); return h; };
    const hull0 = [...half(cloud), ...half([...cloud].reverse())], hull = []; { let L_ = 0; const seg = hull0.map((p, i) => { const n = hull0[(i + 1) % hull0.length], l = Math.hypot(n[0] - p[0], n[1] - p[1]); L_ += l; return l; }), st = L_ / 96; let i = 0, acc = 0; for (let j = 0; j < 96; j++) { const d = j * st; while (acc + seg[i] < d) { acc += seg[i]; i++; } const p = hull0[i], n = hull0[(i + 1) % hull0.length], t = (d - acc) / (seg[i] || 1); hull.push([p[0] + (n[0] - p[0]) * t, p[1] + (n[1] - p[1]) * t]); } }
    const mx = hull.reduce((a, p) => a + p[0], 0) / 96, my = hull.reduce((a, p) => a + p[1], 0) / 96, hw = Math.max(...hull.map((p) => Math.abs(p[0] - mx)));
    const vis = (phi, z) => { const nx = Math.sin(phi), nz = z > 60 ? 0.9 : z < -180 ? -0.9 : 0, l = Math.hypot(1, nz); return (nz * cs - nx * sn) / l > 0.12 || (Math.cos(phi) > 0.75 && Math.abs(nx * sn) < 0.6); };
    // ragged hair hanging from the belly and rump
    const fringe = () => { const lo = hull.filter(([x, y]) => y > my + 34).sort((a, b) => a[0] - b[0]); if (lo.length < 4) return; const n = Math.max(5, Math.round((lo[lo.length - 1][0] - lo[0][0]) / 27)), pt = [[lo[0][0] - 4, lo[0][1] - 40]]; const yAt = (x) => { let b = lo[0]; for (const p of lo) if (Math.abs(p[0] - x) < Math.abs(b[0] - x)) b = p; return b[1]; };
      for (let i = 0; i <= 2 * n; i++) { const x = lo[0][0] + (lo[lo.length - 1][0] - lo[0][0]) * i / (2 * n); pt.push([x + (i % 2 ? 0 : -3), yAt(x) + (i % 2 ? 40 + 14 * Math.sin(i * 2.3) : 6)]); } pt.push([lo[lo.length - 1][0] + 4, lo[lo.length - 1][1] - 40]); softShade(g, pt, mx, my, hw * 1.2, dkf, mulc(dkf, 0.72)); P(g, pt); fillLine(g, null, 6.5, FC); };
    const barrel = () => { fringe(); P(g, hull); fillLine(g, fur, 0); clip(g, hull, () => {
        if (c.pied) for (const [z0, p0, rz, rp] of c.piedAt ?? [[-70, 1.35, 62, 0.62], [-90, -1.3, 58, 0.7], [66, 0.5, 40, 0.7]]) { if (!vis(p0, z0)) continue; const q = []; for (let a = 0; a < 26; a++) { const t = a / 26 * 2 * Math.PI, w = 1 + 0.13 * Math.sin(3 * t + z0) + 0.08 * Math.sin(5 * t); q.push(pr(surf(Math.max(-204, Math.min(84, z0 + rz * w * Math.cos(t))), p0 + rp * w * Math.sin(t)))); } P(g, q); fillLine(g, c.pied, 0); }
        for (let i = 0; i < 14; i++) for (let j = 0; j < 16; j++) { const z = -198 + i * 21 + (j % 2) * 10, phi = -Math.PI + (j + 0.5) / 16 * 2 * Math.PI; if (!vis(phi, z)) continue; const a = pr(surf(z, phi)), ln = 17 + 8 * ((i * 7 + j * 3) % 3); line(g, qc([a[0] - 5, a[1] - ln * 0.4], [a[0] + 3, a[1]], [a[0] - 3, a[1] + ln]), 3.6, mulc(fur, (i + j) % 3 ? 0.6 : 1.4)); }
        const back = []; for (let z = -204; z <= 84; z += 16) back.push(pr([0, at(z)[1] - at(z)[3] + 4, z])); line(g, back, 20, dkf); bodyLight(g, hw, my, 130); });
      inkRing(g, hull, 13, 0.35, Math.PI * 0.5, FC); };
    const tuftTail = () => { const a = pr([0, -440, -216]), m = pr([0, -486, -250]), t = pr([0, -536, -242]); fat(g, thru(a, m, t, 8), 34, 22, fur); const q = [[t[0] - 22, t[1] + 14], [t[0] - 30, t[1] - 22], [t[0] - 10, t[1] - 16], [t[0], t[1] - 46], [t[0] + 12, t[1] - 16], [t[0] + 30, t[1] - 20], [t[0] + 20, t[1] + 14]]; P(g, q); fillLine(g, dkf, 6, FC); };
    // legs: a goat's hind legs bend back at the hock, front legs are straight posts
    const gait = (off) => { if (wk == null) return null; const p = 2 * Math.PI * (wk + off), sw = Math.max(0, Math.sin(p)); return { fz: -(52 + 50 * run) * Math.cos(p), lf: (34 + 44 * run) * sw, sw, cp: Math.cos(p) }; };
    const legsQ = []; for (const s of [-1, 1]) { const po = s < 0 ? L : R, up = ph / 0.6, wv = Math.max(0, wOf(po, "wave")), pt = Math.max(0, wOf(po, "point")), sf = wOf(po, "stomp"), a = gait(s > 0 ? 0.5 : 0), b = gait(s > 0 ? 0 : 0.5);
      let hp = R3([s * 62, -318, 58]), kn = [s * 66, -168, 74], hk = [s * 63, -84, 58], ft = [s * 64, 0, 66], toe = 0; if (a) { ft = [s * 64, -a.lf, 66 + a.fz]; hk = [s * 63, -84 - a.lf, 58 + a.fz - 22 * a.sw]; kn = [s * 66, -168 - a.lf * 0.5, 74 + a.fz * 0.5 + 26 * a.sw]; toe = a.sw * 0.6; }
      const tuck = [[s * 84, -252, 158], [s * 86, -190, 150], [s * 88, -128, 158]].map(R3), wav = [[s * 104, -330, 150], [s * 124, -420, 168], [s * 132, -500 - 0, 190]], pnt = [[s * 78, -330, 160], [s * 82, -330, 220], [s * 84, -322, 290]], stp = [[s * 70, -210, 132], [s * 66, -140, 118], [s * 66, -74, 140]];
      const T3 = [kn, hk, ft].map((v, i) => mix(mix(mix(mix(v, tuck[i], up), wav[i], wv), pnt[i], pt), stp[i], sf)); [kn, hk, ft] = T3; legsQ.push({ s, kind: (s < 0 ? c.legL : c.legR) ?? "hoof", kn, hk, ft, toe, hp, tw: [70, 46], z: 40 });
      let hp2 = R3([s * 60, -330, -150]), k2 = [s * 72, -222, -118], h2 = [s * 66, -112, -196], f2 = [s * 66, 0, -164]; toe = 0; if (b) { f2 = [s * 66, -b.lf, -164 + b.fz]; h2 = [s * 66, -112 - b.lf * 0.9, -196 + b.fz - 12 * b.sw]; k2 = [s * 72, -222 - b.lf * 0.4, -118 + b.fz * 0.45 + 18 * b.sw]; toe = b.sw * 0.6; } legsQ.push({ s, kind: "hoof", kn: k2, hk: h2, ft: f2, toe, hp: hp2, tw: [96, 58], z: -120, noRing: 1 }); }
    for (const l of legsQ) l.d = (l.z + 40) * cs - l.s * 70 * sn; legsQ.sort((a, b) => a.d - b.d); const cap = (l) => { const h = [X(l.hp[0], l.hp[2]), l.hp[1]]; ell(g, h[0], h[1] - 12, l.tw[0] * 0.56, l.tw[0] * 0.66, fur, 0); for (const d of [-14, 6]) line(g, qc([h[0] + d, h[1] - 24], [h[0] + d + 6, h[1] - 6], [h[0] + d + 1, h[1] + 14]), 3.6, mulc(fur, 0.6)); };
    const nk0 = pr([0, -424, 62]), nk1 = pr([0, -590, 128]), neckQ = () => { const m = pr([0, -520, 112]); fat(g, thru(nk0, m, nk1, 10), 138, 104, fur); ell(g, nk0[0], nk0[1] + 6, 62, 62, fur, 0); const N_ = [[-1, 0.2], [0.3, 0.35], [-0.5, 0.55], [0.7, 0.62]]; for (const [u, t] of N_) { const p = mix(nk0, nk1, t); line(g, qc([p[0] + u * 40, p[1] - 12], [p[0] + u * 40 + 5, p[1]], [p[0] + u * 40, p[1] + 20]), 3.6, mulc(fur, 0.6)); }
      if (c.chestTuft !== false && cs > -0.1) { const p = pr([0, -404, 118]), w = 44 * Math.max(0.55, Math.abs(cs)), q = [[p[0] - w, p[1] - 34], [p[0] - w * 0.8, p[1] + 34], [p[0] - w * 0.4, p[1] + 14], [p[0], p[1] + 66], [p[0] + w * 0.4, p[1] + 14], [p[0] + w * 0.8, p[1] + 34], [p[0] + w, p[1] - 34]]; P(g, q); fillLine(g, c.pied ?? c.belly ?? dkf, 6, FC); ell(g, p[0], p[1] - 34, w * 1.02, 16, fur, 0); }
      if (c.necklace && cs > -0.3) { const p = mix(nk0, nk1, 0.42), w = 66, sh = 26 * sn, a = qc([p[0] - w, p[1] - 14], [p[0] + sh, p[1] + 52], [p[0] + w, p[1] - 14], 14); line(g, a, 13, FC); line(g, a, 6.5, "#b8382c"); const m2 = a[7]; for (const j of [3, 5, 9, 11]) { const [x, y] = a[j]; P(g, [[x - 7, y + 3], [x + 7, y + 3], [x, y + 30]]); fillLine(g, "#f4ecd2", 4, FC); } ell(g, m2[0], m2[1] + 19, 17, 19, c.necklace, 5.5); ell(g, m2[0], m2[1] + 19, 7, 8, "#fffdf2", 0); ell(g, m2[0], m2[1] + 20, 3.2, 3.6, FC, 0); } };
    const back = legsQ.filter((l) => l.d <= 0), near = legsQ.filter((l) => l.d > 0), high = near.filter((l) => l.ft[1] < -260), lowN = near.filter((l) => l.ft[1] >= -260);
    if (cs >= -0.2) { tuftTail(); back.forEach(drawLeg); barrel(); lowN.forEach((l) => { drawLeg(l); cap(l); }); neckQ(); inHead(head); high.forEach((l) => drawLeg(l)); }
    else { if (hback) inHead(head); back.forEach(drawLeg); neckQ(); if (hback) inHead(mane); barrel(); near.forEach((l) => { drawLeg(l); cap(l); }); tuftTail(); if (!hback) inHead(head); } };
  const inHead = (fn) => { g.save(); g.translate(...(QD ? QD.head : [sn * 40 * hunch, HY])); if (headTilt) { g.translate(0, 100); g.rotate(headTilt * D2R); g.translate(0, -100); } fn(); g.restore(); };
  const mane = () => { if (!c.halfHair) return; const px = XH(-(hrx - 30), -26), w = 46 + 40 * Math.abs(hcs), pt = [[px - w * 0.8, -96], ...qc([px - w * 0.8, -96], [px - w * 1.5, 40], [px - w, 176])]; for (let i = 1; i <= 6; i++) pt.push([px - w + i * w / 3, (i % 2 ? 214 : 170) + (i === 3 ? 16 : 0)]); pt.push(...qc([px + w, 170], [px + w * 1.2, 30], [px + w * 0.8, -96]));
    softShade(g, pt, px, 30, 190, hc, mulc(hc, 0.7)); P(g, pt); fillLine(g, null, 8, FC); for (const d of [-0.45, 0.05, 0.5]) line(g, qc([px + w * d * 0.8, -30], [px + w * d * 1.3, 70], [px + w * d, 160]), 3.4, mulc(hc, 1.8)); };
  const ears = (near) => { if (!c.ears) return; for (const s of [-1, 1]) { const ez = ZH(s * hrx, -8); if ((ez > 34) !== near) continue; const ex = XH(s * (hrx - 6), -8);
    if (near && c.earK) { const f = hsn < 0 ? -1 : 1, pk = o.ear ?? 0, w = Math.min(1, ez / 80); g.save(); g.translate(ex, -14); g.rotate(-f * (0.5 - 0.42 * pk)); const q = [[-20, 24], ...qc([-20, 24], [-74 * w, -70], [-10, -178], 14), ...qc([-10, -178], [70 * w, -80], [24, 24], 14)]; softShade(g, q, 0, -60, 150, c.ears, mulc(c.ears, 0.7)); inkRing(g, q, 10, 0.3, Math.PI * 0.5, FC); const q2 = [[-6, 4], ...qc([-6, 4], [-44 * w, -70], [-8, -142], 12), ...qc([-8, -142], [40 * w, -74], [12, 4], 12)]; P(g, q2); fillLine(g, "#d98fb0", 5, FC); for (const d of [0.35, 0.65]) line(g, qc([-20 * w * d, -20], [-26 * w * d, -70], [-6, -118 * d - 14]), 3.4, "#a8587c"); g.restore(); }
    else if (near) { const f = hsn < 0 ? -1 : 1, q = sup(ex - f * 8, 46, 16 + 8 * Math.min(1, ez / 90), 54, 2, 2.6, 32); softShade(g, q, ex, 26, 58, c.ears, mulc(c.ears, 0.7)); P(g, q); fillLine(g, null, 7, FC); line(g, [[ex - f * 8, 16], [ex - f * 8, 78]], 5.5, "#d98f8f"); }
    else if (c.earK) { const pk = o.ear ?? 0, dir = Math.sign(s * hcs) || s, m = Math.max(0.42, Math.abs(hcs)); g.save(); g.translate(ex * 0.86, -30); g.rotate(dir * (0.62 - 0.4 * pk)); g.scale(dir * m, 1); const Ln = 88 * c.earK, q = [[-26, 26], ...qc([-26, 26], [-62, -Ln * 0.5], [6, -Ln], 16), ...qc([6, -Ln], [96, -Ln * 0.52], [34, 30], 16)]; softShade(g, q, 10, -Ln * 0.4, Ln, c.ears, mulc(c.ears, 0.7)); inkRing(g, q, 10, 0.3, Math.PI * 0.5, FC); if (hcs > -0.15) { const q2 = [[-8, 6], ...qc([-8, 6], [-34, -Ln * 0.48], [8, -Ln * 0.84], 14), ...qc([8, -Ln * 0.84], [68, -Ln * 0.5], [22, 8], 14)]; P(g, q2); fillLine(g, "#d98fb0", 5, FC); for (const d of [0.4, 0.75]) line(g, qc([8 - 16 * d, -14], [-8 * d, -Ln * 0.42], [10, -Ln * 0.72 * d - 14]), 3.6, "#a8587c"); } g.restore(); }
    else { const dir = Math.sign(s * hcs) || s, Ln = 84 * Math.max(0.3, Math.abs(hcs)) + 22; g.save(); g.translate(ex, 0); g.rotate(dir * 0.5); const q = [[0, -19], ...qc([0, -19], [dir * Ln * 0.6, -30], [dir * Ln, 2]), ...qc([dir * Ln, 2], [dir * Ln * 0.55, 32], [0, 19])]; softShade(g, q, dir * Ln * 0.4, 0, Ln, c.ears, mulc(c.ears, 0.7)); P(g, q); fillLine(g, null, 7, FC); line(g, qc([dir * 14, 2], [dir * Ln * 0.5, 9], [dir * Ln * 0.8, 3]), 5.5, "#d98f8f"); g.restore(); } } };
  const horns = () => { if (!c.horns) return; const K = c.hornK ?? 1; for (const s of [-1, 1]) { const bx = XH(s * 66, -8), by = -HRY + 22, ox = XH(s * 54, -50) * K, pth = qc([bx, by + 16], [bx + ox * 0.1, by - 58 * K], [bx + ox, by - 86 * K], 10); fat(g, pth, 30, 7, c.horns, 9); if (c.twig && s < 0) { const a = pth[6], sg = Math.sign(ox) || -1, e = [a[0] + sg * 36, a[1] - 22]; line(g, [a, e], 10, FC); line(g, [a, e], 5, c.horns); g.save(); g.translate(e[0], e[1]); g.rotate(sg * -0.5); ell(g, sg * 15, -3, 17, 8.5, "#6f9a4a", 4); g.restore(); }
    for (const i of [2, 4, 6]) { const a = pth[i], b = pth[i + 1], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, nx = -(b[1] - a[1]) / l, ny = (b[0] - a[0]) / l, wv = (30 - 2.3 * i) * 0.42; line(g, [[a[0] - nx * wv, a[1] - ny * wv], [a[0] + nx * wv, a[1] + ny * wv]], 3, mulc(c.horns, 0.6)); } } };
  const beard = () => { if (!c.beard || hcs <= -0.85) return; const bc = c.beard, w = Math.hypot(hcs, 0.66 * hsn), bx = XH(0, 60), Bp = (pt) => pt.map(([x, y]) => [bx + x * w * 1.32, 80 + (y - 62) * 1.25]), bp = Bp([[-72, 44], ...qc([-72, 44], [-92, 132], [-40, 166]), ...qc([-40, 166], [-20, 154], [0, 180]), ...qc([0, 180], [20, 154], [40, 166]), ...qc([40, 166], [92, 132], [72, 44]), ...qc([72, 44], [0, 82], [-72, 44])]);
    softShade(g, bp, bx, 130, 120, bc, mulc(bc, 0.82)); inkRing(g, bp, 10, 0.3, Math.PI * 0.5, FC); for (const dx of [-36, -12, 12, 36]) line(g, Bp(qc([dx, 96], [dx * 1.15, 124], [dx * 0.9, 150])), 3.4, mulc(bc, 0.78)); };
  const head = () => { if (!hback) mane(); horns(); ears(false);
    softShade(g, hp, 0, 0, 140, skin, c.skinSh ?? mulc(skin, 0.8)); inkRing(g, hp, 15, 0.35, Math.PI * 0.5, FC);
    if (hcs > -0.8) { g.save(); P(g, hp); g.clip(); wrapTurn(g, 2, hrx * 1.05, -HRY - 14, HRY + 18, thF, (k) => { k.save(); k.translate(0, FY); k.scale(FS, FS); face(k, 0, 0, monExpr(expr), look, { blink: o.blink, talk: 0, browCol: c.browCol ?? FC }); monFace(k, c.mon, expr, look, o); k.restore(); }); g.restore();
      g.save(); if (c.beard) { g.beginPath(); g.rect(-200, -200, 400, 262); g.clip(); } inkRing(g, hp, 15, 0.35, Math.PI * 0.5, FC); g.restore(); }
    beard();
    if (c.chinTuft && hcs > -0.5) { const bx = XH(0, 80), q = [[bx - 30, HRY - 16], [bx - 23, HRY + 40], [bx - 9, HRY + 16], [bx, HRY + 64], [bx + 10, HRY + 16], [bx + 22, HRY + 36], [bx + 30, HRY - 16]]; P(g, q); fillLine(g, c.chinTuft, 6, FC); }
    if (c.warts) for (const [wx, wy, wr] of [[84, -70, 8], [108, -30, 6], [62, -98, 5.5], [100, 46, 6.5]]) { const wz = Math.sqrt(Math.max(0, hrx * hrx - wx * wx)) * 0.5; if (ZH(wx, wz) < 20) continue; ell(g, XH(wx, wz) * 0.94, wy, wr, wr, mulc(skin, 0.8), 3.4); }
    if (c.weeds && hcs > -0.2) { const wx = XH(84, 50) * 0.9; for (const [d, ln] of [[-12, 46], [6, 74], [22, 38]]) { const q = qc([wx + d, -HRY + 2], [wx + d + 14, -HRY + 24 + ln * 0.4], [wx + d + 7, -HRY + 6 + ln]); line(g, q, 9.5, FC); line(g, q, 4.8, c.weeds); const e = q[q.length - 1]; ell(g, e[0], e[1] + 5, 6.5, 9, c.weeds, 3.4); } }
    if (c.mon.nose && Math.cos(thF) > -0.2) { const s2 = Math.sin(thF), nx = (hrx * 0.98 + 14 * Math.abs(s2)) * s2 * 0.985, r = c.mon.noseR ?? 18, ny = FY + 12 * FS; ell(g, nx, ny, r, r * 0.92, c.mon.nose, 5.5); ell(g, nx - r * 0.34, ny - r * 0.36, r * 0.26, r * 0.2, "rgba(255,255,255,0.8)", 0); }
    if (c.halfHair) { const p = headCapS(0, -2, hrx + 5, HRY + 8, hth, HALFLINE); softShade(g, p, 0, -60, 150, hc, mulc(hc, 0.7)); clip(g, p, () => { for (const d of [-112, -82, -52, -20]) line(g, qc([XH(d * 0.5, 0), -126], [XH(d, 36), -78], [XH(d * 1.1, 24), -8]), 3.4, mulc(hc, 1.8)); if (hsn > -0.3) { g.globalAlpha = 0.42; line(g, qc([-98, -62], [-82, -112], [-32, -124]), 9, "#ffffff"); g.globalAlpha = 1; } }); P(g, p); fillLine(g, null, 8, FC); }
    else { g.save(); g.globalAlpha = 0.9; line(g, qc([-92, -56], [-78, -98], [-40, -108]), 8, "#ffffff"); g.restore(); }
    if (c.strays) for (const [x0, yy, dx, dy] of (c.halfHair ? [[40, -126, 16, -30], [70, -114, 24, -22], [98, -94, 26, -12]] : [[-34, -121, -16, -28], [-4, -127, 6, -34], [28, -122, 22, -24]])) line(g, qc([XH(x0, 0), yy], [XH(x0 + dx * 0.2, 0), yy + dy], [XH(x0 + dx, 0), yy + dy * 1.05]), 4.5, c.strays);
    if (hback) mane(); ears(true); };
  if (QD) { drawQuad(head, mane, hback); g.restore(); return; }
  // ----- order -----
  const front = arms.filter((a) => a.d >= -4).sort((a, b) => a.d - b.d), high = (a) => a.v[2][1] < SHY - 60;
  if (cs >= -0.2) tail(); legs.forEach(drawLeg); arms.filter((a) => a.d < -4).sort((a, b) => a.d - b.d).forEach(drawArm);
  if (cs < -0.3) { if (hback) inHead(head); drawBody(); tail(); skirt(); if (hback) inHead(mane); front.forEach(drawArm); if (!hback) inHead(head); }
  else { drawBody(); if (cs < -0.2) tail(); skirt(); neck(); front.filter((a) => !high(a)).forEach(drawArm); inHead(head); front.filter(high).forEach(drawArm); }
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
  const drawLeg = ({ s, kn, ft }) => { const k = [X(kn[0], kn[2]), kn[1]], f = [X(ft[0], ft[2]), ft[1]]; fat(g, [[k[0], k[1] + 20], [f[0], f[1] - 18]], 26, 20, fc, 8); clawFoot(g, f, fly ? (x, z) => X(x, -z * 0.5) : X, fc, fly ? 1 : 1.35, c.talons ?? "#2b2430");
    const q = sup(k[0], k[1], 50, 58, 2.2, 2.6, 30); softShade(g, q, k[0], k[1], 60, col, dk); P(g, q); fillLine(g, null, 7, FC); for (const d of [-18, 0, 18]) line(g, [[k[0] + d - 7, k[1] + 24], [k[0] + d, k[1] + 36], [k[0] + d + 7, k[1] + 24]], 3.4, dk); };
  const tail = () => { for (const kk of [-1, 1, 0]) { const b0 = [X(kk * 22, -128), BCY + BRY - 70], t = [X(kk * 50, -214), BCY + BRY + 58 - Math.abs(kk) * 16], w = 26, dx = t[0] - b0[0], dy = t[1] - b0[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l * w, ny = dx / l * w, q = [[b0[0] - nx * 0.6, b0[1] - ny * 0.6], ...qc([b0[0] - nx * 0.6, b0[1] - ny * 0.6], [(b0[0] + t[0]) / 2 - nx * 1.5, (b0[1] + t[1]) / 2 - ny * 1.5], t), ...qc(t, [(b0[0] + t[0]) / 2 + nx * 1.5, (b0[1] + t[1]) / 2 + ny * 1.5], [b0[0] + nx * 0.6, b0[1] + ny * 0.6])];
    softShade(g, q, b0[0], b0[1], 120, wc, mulc(wc, 0.66)); P(g, q); fillLine(g, null, 7, FC); line(g, [b0, [b0[0] + dx * 0.86, b0[1] + dy * 0.86]], 3.4, mulc(wc, 0.6)); } };
  // ----- wings: a fan of flight feathers; folded they hang at the sides, spread they carry her -----
  const fan = (ax, ay, dir, Ln, angDeg, D) => { const ang = angDeg * D2R, ca = Math.cos(ang), sa = Math.sin(ang), M = ([x, y]) => [ax + dir * (x * ca - y * sa), ay + x * sa + y * ca], n = 6, edge = (t) => [Ln * t, 18 + D * Math.sin(Math.PI * Math.pow(t, 0.72))], lead = qc([0, -16], [Ln * 0.5, -46 - 26 * sp], [Ln, 6], 12), raw = [...lead];
    for (let j = 2 * n - 1; j >= 0; j--) { const e = edge(j / (2 * n)); raw.push([e[0], e[1] - (j % 2 ? 0 : 20)]); } const pts = raw.map(M); softShade(g, pts, ax + dir * Ln * 0.4, ay + 30, Ln * 1.1, wc, mulc(wc, 0.64));
    clip(g, pts, () => { const cov = [...lead.map(([x, y]) => M([x, y - 6])), ...[...lead].reverse().map(([x, y]) => M([x, y + 30 + D * 0.28 * Math.sin(Math.PI * x / Ln)]))]; P(g, cov); fillLine(g, mulc(wc, 1.24), 3.4, mulc(wc, 0.6)); });
    for (let i = 1; i < n; i++) { const t = (2 * i - 1) / (2 * n), a = lead[Math.round(t * 12 * 0.9)], e = edge(t); line(g, [M([a[0], a[1] + 34 + D * 0.24]), M([e[0], e[1] - 10])], 3.4, mulc(wc, 0.6)); } if (c.bars) clip(g, pts, () => { for (const kf of [0.52, 0.8]) { const q = []; for (let j = 0; j <= 12; j++) { const e = edge(j / 12); q.push(M([e[0], e[1] * kf + 10])); } line(g, q, 12, c.bars); } }); P(g, pts); fillLine(g, null, 8, FC); };
  const wings = () => { for (const s of [-1, 1]) { const wx = s * cs - 0.4 * sn, dir = Math.sign(wx) || s; fan(X(s * (BRX0 - 26), -30), BCY - BRY * 0.5, dir, (150 + 180 * sp) * Math.max(0.3, Math.abs(wx)), 70 - 94 * sp + flap, 78 + 60 * sp); } };
  const sideWing = () => { if (asn <= 0.45) return; const f = sn < 0 ? -1 : 1, k2 = Math.min(1, (asn - 0.45) / 0.3);
    if (sp >= 0.5) { fan(-f * 20, BCY - BRY * 0.46, -f, 250 * k2 + 60, -52 + flap, 110); return; }
    const wxc = -f * 16, q = [[wxc - 70 * k2, BCY - BRY * 0.56], ...qc([wxc - 70 * k2, BCY - BRY * 0.56], [wxc - 100 * k2, BCY + BRY * 0.3], [wxc - f * 60, BCY + BRY * 0.86]), ...qc([wxc - f * 60, BCY + BRY * 0.86], [wxc + 96 * k2, BCY + BRY * 0.3], [wxc + 70 * k2, BCY - BRY * 0.56])];
    softShade(g, q, wxc, BCY - 40, 220, wc, mulc(wc, 0.64)); for (const d of [-0.5, 0, 0.5]) line(g, qc([wxc + d * 78 * k2, BCY - BRY * 0.3], [wxc + d * 70 * k2, BCY + BRY * 0.2], [wxc - f * 52 + d * 20, BCY + BRY * 0.7]), 3.4, mulc(wc, 0.6)); P(g, q); fillLine(g, null, 8, FC); };
  // ----- body: feathers in rows, cream breast with chevrons -----
  const body = sup(0, BCY, BRX, BRY, 2.2, 2.4, 72).map(([x, y]) => { const t = (y - BCY) / BRY; return [x * (1 + 0.1 * t), y]; }), WB = BRX0 * 1.2, y0 = BCY - BRY - 10, y1 = BCY + BRY + 10;
  const rows = (k) => { k.fillStyle = col; k.fillRect(-WB - 4, y0, 2 * WB + 8, y1 - y0); for (let r = 0; r < 12; r++) { const y = y0 + 18 + r * 37, off = r % 2 ? 19 : 0; for (let x = -WB - 40 + off; x <= WB + 40; x += 38) line(k, qc([x, y], [x + 19, y + 30], [x + 38, y]), 3.6, mulc(col, r % 2 ? 0.62 : 1.34)); } if (c.speck) for (let i = 0; i < 110; i++) { const h1 = Math.abs(Math.sin(i * 12.9898) * 43758.5453) % 1, h2 = Math.abs(Math.sin(i * 78.233) * 12543.123) % 1; ell(k, -WB + h1 * 2 * WB, y0 + h2 * (y1 - y0), 3.6 + h1 * 2, 4.6 + h2 * 2, c.speck, 0); } };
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
    for (const s of [-1, 1]) { const tx = XH(s * 98, 0), sg = Math.sign(s * hcs) || s, d = sg * Math.max(0.3, Math.abs(hcs)), TK = c.tuftK ?? 1, q = [[tx - sg * 34, -84], ...qc([tx - sg * 34, -84], [tx + d * 8 - sg * 16, -84 - 66 * TK], [tx + d * 54 * TK, -84 - 112 * TK]), ...qc([tx + d * 54 * TK, -84 - 112 * TK], [tx + d * 44 + sg * 18, -124], [tx + sg * 32, -78])]; softShade(g, q, tx, -140, 90, tc, mulc(tc, 0.7)); P(g, q); fillLine(g, null, 8, FC); line(g, qc([tx, -96], [tx + d * 18, -136], [tx + d * 40, -168]), 3.6, mulc(tc, 1.6)); }
    g.save(); g.globalAlpha = 0.42; line(g, qc([-108, -58], [-90, -104], [-44, -114]), 9, "#ffffff"); g.restore(); g.restore(); };
  // ----- order -----
  if (cs < -0.3) { if (hback) head(); legs.forEach(drawLeg); drawBody(); tail(); wings(); shawl(); if (!hback) head(); }   // a head turned back to the camera goes on top
  else { tail(); if (cs >= -0.2) wings(); legs.forEach(drawLeg); drawBody(); if (cs < -0.2) wings(); sideWing(); shawl(); head(); }
  g.restore(); };
const RIGS = { beast, bird };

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
