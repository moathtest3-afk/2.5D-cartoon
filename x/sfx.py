# مؤثرات من مكتبة أصوات حقيقية (sfx/wav) بدون أي صوت مصنوع بالكود.
# الحدث: (الوقت, الاسم, القوة, {'at':بداية من الملف,'d':المدة,'r':سرعة/حدّة,'in':دخول,'out':خروج})
import numpy as np, wave, functools
SR=48000; D='/root/c25d/sfx/wav/'
@functools.lru_cache(None)
def load(n):
    w=wave.open(D+n+'.wav'); return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
def clip(n,o):
    x=load(n); a=int(o.get('at',0)*SR); x=x[a:a+int(o['d']*SR)] if 'd' in o else x[a:]; r=o.get('r',1)
    if r!=1: x=np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x).astype(np.float32)
    x=x.copy(); i=min(len(x)//2,max(1,int(o.get('in',.004)*SR))); k=min(len(x)//2,max(1,int(o.get('out',.03 if 'd' not in o else .08)*SR))); x[:i]*=np.linspace(0,1,i); x[-k:]*=np.linspace(1,0,k); return x
def mix(ev,dur,path):
    y=np.zeros(int(dur*SR)+SR,np.float32)
    for e in ev:
        t,n,g=e[:3]; x=clip(n,e[3] if len(e)>3 else {}); a=int(max(0,t)*SR); x=x[:len(y)-a]; y[a:a+len(x)]+=x*g
    y=np.tanh(y*1.1)/1.1; y=y[:int(dur*SR)]; w=wave.open(path,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32000).astype(np.int16).tobytes()); w.close()
def steps(a,b,every,g=.1,n='runc',jit=.02):          # خطوات مفردة مقصوصة من تسجيل حقيقي
    S={'runc':[.28,.55,.83,1.1,1.38,1.65,1.93,2.23,2.5],'steps':[.6,1.2,1.8]}[n]; o=[]; t=a; i=0
    while t<b: o.append((t+jit*((i*7)%3-1),n,g*(1 if i%2 else .85),{'at':S[i%len(S)]-.03,'d':min(.24,every*.95),'out':.05})); t+=every; i+=1
    return o
knock=lambda t,g=.3: [(t,'knock',g,{'at':.42,'d':.2,'out':.05})]
