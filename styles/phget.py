# Poly Haven (CC0) downloader: python3 phget.py tex|model|hdri res name...
import sys, json, os, urllib.request, concurrent.futures as cf
kind,res,names=sys.argv[1],sys.argv[2],sys.argv[3:]
H={'User-Agent':'muath-cartoon-styles/1.0'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=90).read()
def save(u,p):
    if os.path.exists(p) and os.path.getsize(p): return
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(get(u))
jobs=[]
for n in names:
    f=json.loads(get('https://api.polyhaven.com/files/'+n))
    if kind=='tex':
        for key,short in (('Diffuse','diff'),('Rough','rough'),('nor_gl','nor'),('Displacement','disp'),('AO','ao'),('arm','arm')):
            if key in f and res in f[key]:
                e=f[key][res]; ext='jpg' if 'jpg' in e else 'png'
                jobs.append((e[ext]['url'],f'ph/{n}/{short}.{ext}'))
    elif kind=='hdri':
        jobs.append((f['hdri'][res]['hdr']['url'],f'ph/{n}.hdr'))
    else:
        if 'gltf' not in f: print('no gltf',n,list(f)); continue
        g=f['gltf'][res]['gltf']; jobs.append((g['url'],f'ph/{n}/{n}.gltf'))
        for k,v in g['include'].items(): jobs.append((v['url'],f'ph/{n}/{k}'))
with cf.ThreadPoolExecutor(8) as ex:
    for r in [ex.submit(save,*j) for j in jobs]: r.result()
print(len(jobs),'files')
