"""Takes the scenes that Claude leaves in queue/ and renders them, one after another. Runs only scripts from code/. Stops by itself after 5 idle hours, or when queue/stop.txt appears."""
import bpy,os,sys,time,subprocess,glob
R=os.path.dirname(os.path.abspath(__file__)); Q=R+'/queue'; os.makedirs(Q,exist_ok=True); last=time.time(); print('  ready',flush=True)
for f in glob.glob(Q+'/*.run'): os.replace(f,f[:-4]+'.fail')
while time.time()-last<5*3600:
    if os.path.exists(Q+'/stop.txt'): os.replace(Q+'/stop.txt',Q+'/stopped.txt'); break
    open(Q+'/alive.txt','w').write(str(time.time()))
    J=sorted(glob.glob(Q+'/*.job'))
    if not J: time.sleep(1.5); continue
    j=J[0]; a=open(j).read().split(); b=j[:-4]
    if not a: time.sleep(0.5); continue
    os.replace(j,b+'.run'); s=os.path.basename(a[0]); print('  working:',os.path.basename(b),flush=True); t=time.time()
    with open(b+'.log','w') as L: rc=subprocess.call([bpy.app.binary_path,'--background','--quiet','--factory-startup','--python-exit-code','3','--python',R+'/go.py','--',s]+a[1:],stdout=L,stderr=subprocess.STDOUT,cwd=R+'/code')
    os.replace(b+'.run',b+('.done' if rc==0 else '.fail')); print('  finished in',round(time.time()-t),'seconds',flush=True); last=time.time()
