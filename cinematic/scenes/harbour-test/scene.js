// 3 seconds: the boss stands on the quay, a worker hurries in and points at the hanging container, the boss is shocked, a third man waves by the trucks.
export default ({ man, birds, cl, ease, back, hump }) => {
  const boss = man({ outfit: 'suit', top: '#2c4f8f', shirt: '#f6f3ee', tie: '#e2453c', hat: 'hardhat', hatCol: '#f4f4f0', moustache: true, hair: '#2b211c' });
  const wrk = man({ outfit: 'vest', top: '#ff8a1f', hat: 'hardhat', hatCol: '#f5c02e', pants: '#33415c' });
  const far = man({ outfit: 'overalls', top: '#e2453c', pants: '#2f9a8f', hat: 'beanie', hatCol: '#7a4fc0' });
  const flock = birds(5, (j, t) => [-30 + j * 11 + t * (2.6 + j * .35) + (j % 2) * 7, 118 + j * 13, 33 + j * 4.3 + Math.sin(t * 1.7 + j) * .5 + (j % 3) * 7]);
  return (t) => {
    const w = cl(t / 1.25), we = 1 - (1 - w) ** 1.7, walk = w < 1, pt = back((t - 1.35) / .28), jp = hump((t - 1.72) / .3);
    wrk.put(-9.7 - 2.75 * we, 59.4, 1, { expr: t < 1.35 ? 'nervous' : t < 2.3 ? 'shock' : 'nervous', look: -.9, walk: walk ? t * 2.3 : null, L: walk ? 'hold' : 'hang', R: walk ? 'hang' : { a: 'hang', b: 'wave', t: cl(pt, 0, 1.12) }, headTilt: walk ? 3 * Math.sin(t * 14) : -3 * pt, talk: t > 1.45 && t < 2.8 ? (Math.sin(t * 26) * .5 + .5) * (Math.sin(t * 9) > -.6 ? 1 : .3) + .01 : 0, squash: walk ? .018 * Math.sin(t * 29) : -.05 * hump((t - 1.3) / .3) });
    boss.put(-14.15, 59.0, 1, { expr: t < .75 ? 'smile' : t < 1.72 ? 'think' : 'shock', look: t < .75 ? .1 : t < 1.95 ? .9 : .75, L: { a: 'hip', b: 'up', t: ease((t - 1.76) / .22) }, R: t < 1.72 ? 'hold' : 'mouth', propR: t < 1.72 ? 'clipboard' : null, headTilt: (t > .7 ? 4 : 0) + 1.5 * Math.sin(t * 2.2) - 7 * jp, blink: (t > .4 && t < .5) || (t > 1.45 && t < 1.54), squash: -.07 * jp + .006 * Math.sin(t * 5) });
    far.put(-19.6, 71.5, 1, { expr: 'beam', look: .5, L: 'hip', R: { a: 'holdUp', b: 'wave', t: .5 + .5 * Math.sin(t * 11) }, headTilt: 3 * Math.sin(t * 4) });
    flock(t);
  };
};
