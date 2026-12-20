// 3 seconds at the crossing: a man in a hurry with his coffee, a kid runs off with a burger and the cook after him. Traffic is the project's own.
import { drawChar } from '/repo/x/web/toon.js';
export default ({ man, cam, birds, cl, ease, hump }) => {
  const D = Math.PI / 180, who = (n) => man((g, o) => { g.save(); g.translate(-300, -975); drawChar(g, n, o); g.restore(); });
  // degrees for opts.view: 0 faces the lens, 90 faces screen right. h = heading in the scene [x, y]
  const view = (p, h) => { const c = [cam.position.x - p[0], cam.position.y - p[1]], v = Math.atan2(h[0] * -c[1] + h[1] * c[0], h[0] * c[0] + h[1] * c[1]) / D; return Math.round(v) || .01; };
  const kerb = (x, y) => .15 * Math.max(ease((y + .95 - Math.max(0, (x + 15.5) * 1.1)) / .5), x < -14.6 ? ease((-10.5 - y) / .5) : 0) + .02;
  const S = .84, put = (a, p, o, s = S) => a.put(p[0], p[1], s, o, { z: kerb(p[0], p[1]) });
  const walker = (n, a, b, v, o = {}, s) => { const c = who(n), L = Math.hypot(b[0] - a[0], b[1] - a[1]), h = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]; return (t) => { const d = v * t, p = [a[0] + h[0] * d, a[1] + h[1] * d]; put(c, p, { view: view(p, h), walk: (d / 1.15 + (o.ph || 0)) % 1, L: 'swing', R: 'swing', expr: 'neutral', squash: .012 * Math.sin(d * 11), ...o }, s); }; };
  const extras = [
    walker('lady', [-13.3, -5.2], [-14.3, 6], 1.45, { ph: .3 }), walker('prof', [-19.2, 3.2], [-14, 4.2], 1.0, { ph: .1 }), walker('press2', [-17.4, 9.5], [-17.2, 0], 1.3, { expr: 'smile', ph: .5 }),
    walker('boss', [-15.1, 7.5], [-14.6, 20], 1.4, { ph: .7 }), walker('cit3', [-16.1, 15], [-15.6, 0], 1.3, { ph: .2 }), walker('captain', [-18.6, 13], [-18.4, 30], 1.2), walker('ng', [-14.7, 24], [-14.4, 0], 1.5, { expr: 'grin' }), walker('cit2', [-17.2, 28], [-16.8, 0], 1.4)];
  const kw1 = who('kw1'), kw2 = who('kw2'), build = who('builder'), hero = who('iq2'), kid = who('thief'), chef = who('chef');
  const flock = birds(6, (j, t) => [-22 + j * 6 + t * (3 + j * .3), 40 + j * 9, 24 + j * 3.4 + Math.sin(t * 2 + j) * .5], 1.1);
  const run = (a, b, v) => { const L = Math.hypot(b[0] - a[0], b[1] - a[1]), h = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]; return (t) => ({ d: v * t, p: [a[0] + h[0] * v * t, a[1] + h[1] * v * t], h }); };
  const path = run([-20.2, -1.3], [-9.5, -6.4], 4.9);
  return (t) => {
    extras.forEach((f) => f(t)); flock(t);
    put(kw1, [-17.0, .75], { view: 28, expr: t < 1.5 ? 'beam' : 'shock', L: 'hip', R: { a: 'point', b: 'up', t: ease(t / .5) }, headTilt: 5 * Math.sin(t * 3) });
    put(kw2, [-18.1, .9], { view: t < 1 ? 20 : 20 + 50 * ease((t - 1) / .3), expr: t < 1.1 ? 'smile' : 'shock', L: 'hang', R: 'holdUp', propR: 'phone', headTilt: 3 * Math.sin(t * 4) });
    put(build, [-13.9, 3.3], { view: -15 + 40 * ease((t - 1.7) / .3), expr: t < 1.7 ? 'bored' : 'laugh', L: 'hip', R: { a: 'holdUp', b: 'wave', t: ease((t - 1.8) / .25) }, propR: t < 1.75 ? 'coffee' : null });
    // the chase
    const k = path(t - .05), c = path(t - .58);
    put(kid, k.p, { view: view(k.p, k.h), walk: ((k.d / 1.9) % 1 + 1) % 1, run: 1, lean: 9, L: 'swing', R: 'swing', expr: 'beam', squash: .03 * Math.sin(k.d * 6.6) }, .8);
    put(chef, c.p, { view: view(c.p, c.h), walk: ((c.d / 1.9) % 1 + 1) % 1, run: 1, lean: 11, L: 'swing', R: 'fwd', expr: 'angry', squash: .03 * Math.sin(c.d * 6.6) });
    // the man with the coffee: hurries at us, the two fly past behind him, he spins round and looks after them
    const d = 2.35 * (t < 1.75 ? t : 1.75 + .32 * (1 - Math.exp(-(t - 1.75) * 4))), p = [-15.05 + d * .25, -2.6 - d], stop = t > 1.75, j = hump((t - 1.78) / .28), look = ease((t - 1.5) / .22);
    put(hero, p, { view: 8 + 62 * look - 34 * ease((t - 2.35) / .25), walk: (d / 1.2) % 1, L: stop ? { a: 'hang', b: 'up', t: ease((t - 1.8) / .18) } : 'swing', R: 'hold', propR: 'coffee', expr: t < 1.5 ? 'stern' : t < 2.4 ? 'shock' : 'nervous', headTilt: -8 * j, squash: -.07 * j + (stop ? .006 * Math.sin(t * 6) : .014 * Math.sin(d * 10)), blink: t > .7 && t < .78 }, .88);
  };
};
