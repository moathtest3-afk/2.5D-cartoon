# python3 rend.py color|door [F=فريمات] [part=0/2] : طبقة الوحش، فريم إي وفريم لا، لكل لقطة -> lay/<proj>/<بداية>/b_XXX.png
import json; P0=sys.argv[1] if 0 else __import__('sys').argv[1]
from common import *
DAT={int(f):x for f,x in json.load(open(f'{HERE}/{P0}.json')) if x}; FULL={1342,1368,1348} if P0=='door' else {1348}
G=[]
for f in sorted(DAT):
    if G and G[-1][1]==f-1 and DAT[f]['a']==DAT[G[-1][0]]['a']: G[-1][1]=f
    else: G.append([f,f])
if __name__=='__main__':
    reset(); q=None; cm=cam_new(); W=arg('W',720); s=base(W,arg('spp',4)); lit=None
    if P0=='color': import storm as M; q=M.Storm(arg('n',.75))
    else: import root as M; q=M.Root(arg('n',.8))
    if arg('F',''): todo=[(int(x),next(g for g in G if g[0]<=int(x)<=g[1])) for x in arg('F','').split(',')]
    else: todo=[(f,g) for g in G for f in sorted(set(range(g[0],g[1]+1,1 if g[0] in FULL else 2))|{g[1]})]
    a,b=[int(x) for x in arg('part','0/1').split('/')]; T=[]; todo=todo[a::b] if b>1 else todo; tag='test' if arg('F','') else 'lay'
    def lights(f):
        global lit; k='day' if P0=='color' else ('eve' if f<60 else 'night')
        if k!=lit: [D.objects.remove(o) for o in list(D.objects) if o.type=='LIGHT' and o.data.type=='SUN']; getattr(M,k)(); lit=k
    for i,(f,g) in enumerate(todo):
        out=f'{HERE}/{tag}/{P0}/{g[0]}/b_{f-g[0]:03d}.png'
        if os.path.exists(out): continue
        os.makedirs(os.path.dirname(out),exist_ok=True); x=DAT[f]; lights(f); pts=q.set({'s':1.4 if P0=='color' else 1,**x['o']}); cam_set(cm,x['m'],x['fov']); ar=border(s,cm,pts); s.cycles.seed=f; T.append(look_png(out[:-4]+'_t.png',0,0)); os.replace(out[:-4]+'_t.png',out); print(f'{f} {T[-1]:.1f}s ar={ar:.2f} left~{np.mean(T)*(len(todo)-i-1)/60:.0f}m',flush=True)
