import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base=open(ROOT + '/engine/web/toonbase.js').read()
r=open(ROOT + '/characters/rick.js').read()
def rep(a,b):
    global r
    assert a in r, a[:60]
    r=r.replace(a,b)
rep('HEAD_SH = "#d8d1c8"','HEAD_SH = "#bfc4d2"')
rep('gr.addColorStop(0.62, base);','gr.addColorStop(0.5, base);')
rep('shg.addColorStop(0, "rgba(255,255,255,0.10)")','shg.addColorStop(0, "rgba(255,255,255,0.20)")')
rep('g.fillStyle = shg; g.fillRect(-BW - 10, bodyTop - 10, 2 * BW + 20, BH + 20);',
    'g.fillStyle = shg; g.fillRect(-BW - 10, bodyTop - 10, 2 * BW + 20, BH + 20);\n'
    '  { const bg = g.createLinearGradient(0, bodyTop + BH * 0.5, 0, bodyBot); bg.addColorStop(0, "rgba(20,10,35,0)"); bg.addColorStop(1, "rgba(20,10,35,0.30)"); g.fillStyle = bg; g.fillRect(-BW - 10, bodyTop - 10, 2 * BW + 20, BH + 20);\n'
    '    g.fillStyle = "rgba(255,255,255,0.34)"; g.beginPath(); g.ellipse(-BW * 0.46, bodyTop + BH * 0.3, BW * 0.13, BH * 0.22, 0.1, 0, 7); g.fill(); g.fillStyle = "rgba(255,255,255,0.5)"; g.beginPath(); g.ellipse(-BW * 0.5, bodyTop + BH * 0.16, BW * 0.07, BH * 0.045, 0.3, 0, 7); g.fill(); }')
rep('softShade(g, hp, hcx, hcy, 100, HEAD, HEAD_SH); inkRing(g, hp, 12 * weight, 0.35, Math.PI * 0.5, FC);','softShade(g, hp, hcx, hcy, 100, HEAD, HEAD_SH); inkRing(g, hp, 14 * weight, 0.35, Math.PI * 0.5, FC);')
rep('  if (o.laurel) HATS.laurel(g, hcx, hcy, o);',
    '  if (hk && hk !== "bald") { g.save(); g.globalAlpha = 0.42; line(g, qc([hcx - 74, hcy - 50], [hcx - 62, hcy - 92], [hcx - 24, hcy - 104]), 8, "#ffffff"); g.globalAlpha = 0.6; ell(g, hcx - 78, hcy - 30, 4, 6, "#ffffff", 0); g.restore(); }\n'
    '  else { g.save(); g.globalAlpha = 0.9; line(g, qc([hcx - 70, hcy - 44], [hcx - 58, hcy - 78], [hcx - 30, hcy - 88]), 6, "#ffffff"); g.restore(); }\n'
    '  if (o.laurel) HATS.laurel(g, hcx, hcy, o);')
ext=open(ROOT + '/characters/rick_ext.js').read(); views=open(ROOT + '/characters/rick_views.js').read(); beasts=open(ROOT + '/characters/beasts.js').read(); cast=open(ROOT + '/x/web/cast.js').read()
open(ROOT + '/x/web/toon.js','w').write(base+r+ext+views+beasts+cast)
print('toon built')
