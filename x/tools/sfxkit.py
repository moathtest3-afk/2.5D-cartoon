# عدّة المؤثرات الحقيقية: تسجيلات CC0 من sfxlib/pick.json، كل صوت ينقص من بدايته وينضبط مستواه، وينزل تحت الكلام
import json,subprocess,numpy as np,os
SR=48000; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sfx'); PK=json.load(open(D+'/pick.json')); _c={}
def raw(n):
    if n not in _c:
        f=PK[n]['f']; b=subprocess.run(['ffmpeg','-v','error','-t','90','-i',D+'/'+f,'-af','highpass=f=45','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout; _c[n]=np.frombuffer(b,np.float32).reshape(-1,2).astype(np.float64)
    return _c[n]
def env(x,w=480): m=np.sqrt(np.add.reduceat((x**2).mean(1),np.arange(0,len(x),w))/w); return m
def onsets(x,gap=.12):   # بدايات الضربات
    e=env(x); t=e.max()*.22; o=[]; last=-1e9
    for i in range(1,len(e)):
        if e[i]>t and e[i]>1.8*e[max(0,i-4):i].min() and (i-last)*.01>gap: o.append(max(0,i*480-240)); last=i
        elif e[i]>t: last=max(last,i-int(gap*50)) if o else last
    return o or [int(np.argmax(e))*480]
def norm(x,db=-20): e=env(x,2400).max(); return x*(10**(db/20)/max(e,1e-6))
def fade(x,a,b):
    n=len(x); g=np.ones(n); a=min(n,int(a*SR)); b=min(n,int(b*SR)); g[:a]=np.linspace(0,1,a) if a else 1; g[n-b:]*=np.linspace(1,0,b)**1.4 if b else 1; return x*g[:,None]
class Mix:
    def __init__(s,END): s.N=int(END*SR); s.END=END; s.x=np.zeros((s.N,2)); s.log=[]
    def add(s,t,x,pan=0):
        i=int(t*SR); x=x[:max(0,s.N-i)]
        if pan: x=x*np.array([1-max(0,pan),1+min(0,pan)])
        s.x[i:i+len(x)]+=x
    def hit(s,n,t,db=0,k=0,dur=None,pan=0):   # ضربة وحدة من التسجيل، بدايتها بالضبط بوقت t
        x=raw(n); o=onsets(x); K=k; k=k%len(o); a=o[k]; b=o[k+1]-480 if k+1<len(o) else len(x); L=int((dur or min(2.2,(b-a)/SR))*SR); q=x[a:a+int(L*1.1)]
        if K: sp=1+.05*((K*7)%5-2)/2; i=np.arange(0,len(q)-1,sp); q=np.stack([np.interp(i,np.arange(len(q)),q[:,c]) for c in (0,1)],1); db-=.6*(K%3)   # نفس الضربة بطبقة مختلفة شوية
        q=q[:L]; s.add(t-.004,fade(norm(q,-18+db),.002,min(.25,.4*len(q)/SR)),pan); s.log.append((round(t,2),n))
    def bed(s,n,t,d,db=0,at=0,a=.12,b=.25,pan=0):   # مقطع مستمر (خطوات، سحب، هوا...) من ثانية at بعد أول صوت
        x=raw(n); o=onsets(x)[0]+int(at*SR); L=int(d*SR); q=x[o:o+L]
        while len(q)<L: q2=x[:L-len(q)+4800]; m=min(4800,len(q),len(q2)); w=np.linspace(0,1,m)[:,None]; q=np.vstack([q[:-m],q[-m:]*(1-w)+q2[:m]*w,q2[m:]])
        s.add(t,fade(norm(q[:L],-20+db),a,b),pan); s.log.append((round(t,2),n))
    def done(s,voice='audio/voice.mp3'):
        b=subprocess.run(['ffmpeg','-v','error','-i',voice,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout; v=np.frombuffer(b,np.float32).astype(np.float64); v=np.pad(v,(0,max(0,s.N-len(v))))[:s.N]
        e=np.repeat(env(v[:,None]),480)[:s.N]; e=np.pad(e,(0,s.N-len(e))); k=np.ones(int(.12*SR))/int(.12*SR); e=np.convolve(e,k,'same'); duck=1-.45*np.clip(e/(np.percentile(e[e>1e-3],60)+1e-9),0,1)   # حوالي 5 ديسيبل جوه الكلام
        zz=s.x*duck[:,None]; vv=v*10**((-17-20*np.log10(np.sqrt((v[np.abs(v)>.01]**2).mean())))/20); ev=env(vv[:,None],9600); es=env(zz,9600); print('يغطي الكلام:',[(round(i*.2,1),round(20*np.log10(b/a),1)) for i,(a,b) in enumerate(zip(ev,es)) if a>.05 and b>a*.5])
        lv=20*np.log10(np.sqrt((v[np.abs(v)>.01]**2).mean())); y=v[:,None]*10**((-17-lv)/20)+s.x*duck[:,None]; import wave
        for f,q in (('sfx.wav',s.x),('pre.wav',y)):
            w=wave.open(f,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(q,-1,1)*32767).astype(np.int16).tobytes()); w.close()
        subprocess.run(f'ffmpeg -v error -y -i pre.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.84:level=false" -t {s.END} mix.wav',shell=True,check=True); print(len(s.log),'cues',sorted({n for _,n in s.log}))
