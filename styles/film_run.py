"""all frames -> mp4.   python film_run.py [out=film/test.mp4]      two workers, one per processor core"""
from film_comp import *; import subprocess
st=arg('step',2); out=arg('out','film/test.mp4'); J=arg('jobs',2); part=arg('part',-1)
def soft(a): return cv2.GaussianBlur(a,(0,0),0.55)
def work(p,i0,i1):
    cv2.setNumThreads(1); c=Comp(); last=None
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-threads','1','-pix_fmt','yuv420p',f'film/_part{p}.mp4'],stdin=subprocess.PIPE)
    for i in range(i0,i1):
        k=i-i%st
        if last!=k: kid_=soft(C4(f'film/kid_{k:03d}.exr')); last=k
        q=f'film/cat_{i:03d}.exr'; ct=soft(C4(q)) if os.path.exists(q) else None; f=c.frame(i,kid_,cam_at(k/FPS),ct,film.cat_at(i/FPS)[0][1] if ct is not None else None); ff.stdin.write(f.tobytes())
        if i%8==0 or i in(53,55,57,59,93,99,105): cv2.imwrite(f'film/s_{i:03d}.jpg',f,[1,92])
    ff.stdin.close(); ff.wait()
if part>=0: work(part,part*N//J,(part+1)*N//J); sys.exit()
t0=time.time(); ps=[subprocess.Popen([sys.executable,__file__,f'jobs={J}',f'part={p}'],env={**os.environ,'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1'}) for p in range(J)]
bad=[p.wait() for p in ps]; assert not any(bad),bad
open('film/_parts.txt','w').write(''.join(f"file '_part{p}.mp4'\n" for p in range(J))); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','film/_parts.txt','-c','copy','-movflags','+faststart',out],check=True)
for p in range(J): os.remove(f'film/_part{p}.mp4')
print('COMP',N,'frames',round(time.time()-t0,1),'s')
