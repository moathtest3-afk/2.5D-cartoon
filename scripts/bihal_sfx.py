# مؤثرات مصنوعة بالكود (بلا ملفات ولا حقوق): boom thud pop clink boing slide hic roar growl sob snore ... وبعدها build(name, events, beds) يمزجها تحت التعليق
# events: [(ثانية, صوت(), قوة)]  beds: [(من, إلى, صوت(طول), قوة)]
import numpy as np, soundfile as sf, subprocess, sys
from scipy.signal import butter, sosfilt, fftconvolve
SR=48000; R=np.random.default_rng(5); PI2=2*np.pi
T=lambda d: np.arange(int(d*SR))/SR
def flt(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x)
    return x
nz=lambda d: R.normal(size=int(d*SR))
ph=lambda f: np.cumsum(f)*PI2/SR
nrm=lambda x: x/(np.abs(x).max()+1e-9)
def fade(x,a=.004,b=.02): n,m=int(a*SR),int(b*SR); x=x.copy(); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m); return x
def boom(d=.9,f=62): t=T(d); return fade(nrm(np.sin(ph(f*(1+1.3*np.exp(-t*28))))*np.exp(-t*5.5)+.35*flt(nz(d),None,240)*np.exp(-t*9)*3))
def thud(): t=T(1.3); return fade(nrm(np.sin(ph(46*(1+1.6*np.exp(-t*20))))*np.exp(-t*3.8)+.8*flt(nz(1.3),60,700)*np.exp(-t*11)))
def pop(f=520): t=T(.11); return fade(np.sin(ph(f*(1+1.4*np.exp(-t*60))))*np.exp(-t*38))
def clink(f=2350,d=.7): t=T(d); return fade(nrm(sum(a*np.sin(PI2*f*k*t+i)*np.exp(-t*(7+5*i)) for i,(k,a) in enumerate([(1,1),(2.32,.6),(3.9,.4),(5.6,.22)]))),.001)
def boing(f0=150,f1=430,d=.75): t=T(d); f=(f0+(f1-f0)*(1-np.exp(-t*9)))*(1+.13*np.sin(PI2*11*t)*np.exp(-t*3.2)); p=ph(f); return fade(nrm((np.sin(p)+.45*np.sin(2*p)+.22*np.sin(3*p))*np.exp(-t*3.6)))
def slide(d=1.0,f0=330,f1=1250): t=T(d); u=t/d; p=ph(f0*(f1/f0)**(u**1.2)*(1+.012*np.sin(PI2*6.5*t))); return fade(nrm(np.sin(p)+.16*np.sin(2*p)+.05*flt(nz(d),900,3500))*np.minimum(1,u*12)*(1-u**6),.02,.06)
def hic(): t=T(.26); p=ph(300*(1+1.5*np.minimum(1,t*9)**1.4)); return fade(nrm((np.sin(p)+.5*np.sin(2*p)+.3*np.sin(3*p))*np.exp(-((t-.09)/.065)**2)),.004,.05)
def vocal(d,f0,forms,rough=.25,env=None,vib=0):
    t=T(d); f=f0(t) if callable(f0) else np.full(len(t),f0); f=f*(1+vib*np.sin(PI2*5.5*t))*(1+.03*flt(nz(d),None,30)*3); p=ph(f); src=2*((p/PI2)%1)-1; src=src*(1-rough)+rough*nz(d)*.6; src*=1+.5*np.sin(ph(f*.5)); y=0
    for fc,bw,a in forms: y=y+a*sosfilt(butter(2,[max(30,fc-bw),fc+bw],'bp',fs=SR,output='sos'),src)
    return fade(nrm(np.tanh(2.2*nrm(y)))*(env(t/d) if env else 1),.02,.08)
roar=lambda d=1.25: vocal(d,lambda t: 92*(1+.45*np.sin(np.pi*np.minimum(1,t/d*1.1)))-20*t,[(320,130,1),(760,260,.9),(1500,500,.45),(2700,900,.2)],.42,lambda u: np.minimum(1,u*9)*(1-u)**.55)
growl=lambda d: vocal(d,58,[(210,90,1),(520,180,.6),(1100,350,.2)],.35,lambda u: np.sin(np.pi*u)**.6)
sob=lambda d=.55,f=150: vocal(d,lambda t: f*(1.25-.45*t/d),[(480,140,1),(1000,220,.5),(2300,400,.12)],.12,lambda u: np.sin(np.pi*u)**.8,.03)
def snore(): d=.72; t=T(d); x=flt(nz(d),70,900)*(.35+.65*np.abs(np.sin(PI2*17*t))**2); y=vocal(d,34,[(170,70,1),(430,140,.7),(900,260,.3)],.5); return fade(nrm(nrm(x)*.6+y)*np.sin(np.pi*t/d)**.7,.05,.1)
def whistle(): d=.5; t=T(d); return fade(np.sin(ph(880-420*t/d))*np.sin(np.pi*t/d)**1.2*.5+.12*flt(nz(d),1200,4000)*np.sin(np.pi*t/d),.05,.08)
def sneeze(): d=.42; t=T(d); return fade(nrm(flt(nz(d),900,7500)*np.exp(-((t-.05)/.10)**2)+.5*vocal(d,190,[(700,250,1),(1500,400,.4)],.4)*np.exp(-t*12)))
poof=lambda d=.5: fade(nrm(flt(nz(d),120,1700)*np.exp(-T(d)*8)),.012)
def munch(): t=T(.16); return fade(nrm(flt(nz(.16),700,5200)*(R.random(len(t))>.55)*np.exp(-((t-.05)/.045)**2)))
def gulp(): t=T(.2); return fade(np.sin(ph(210+260*(t/.2)**2))*np.sin(np.pi*t/.2)**1.5)
def creak(d=.7,f=190): t=T(d); p=ph(f*(1+.22*np.sin(np.pi*t/d))); return fade(nrm(flt(np.sign(np.sin(p))*(.5+.5*np.sin(PI2*31*t)),350,2600))*np.sin(np.pi*t/d)**1.5,.05,.1)
def rip(): d=.42; t=T(d); return fade(nrm(flt(nz(d),1500,9000)*(.4+.6*(np.sin(PI2*(60+130*t/d)*t)>0))*np.sin(np.pi*np.minimum(1,t/d*1.05))**.5))
def step(): t=T(.07); return fade(nrm(flt(nz(.07),150,1400)*np.exp(-t*60)))
squish=lambda: fade(nrm(flt(nz(.13),250,1800)*np.sin(np.pi*T(.13)/.13)**2))
def crick(d): t=T(d); g=((t*1.3)%1<.42)*(.5+.5*np.sin(PI2*27*t))**2; g2=((t*.9+.4)%1<.35)*(.5+.5*np.sin(PI2*23*t))**2; return flt(np.sin(PI2*4350*t)*g+.6*np.sin(PI2*3900*t)*g2,2500)*.5
def water(d): t=T(d); return nrm(flt(nz(d),160,1500)*(1+.5*np.sin(PI2*.6*t)*np.sin(PI2*.23*t+1)))
def air(d): t=T(d); return nrm(flt(nz(d),180,700)*(1+.6*np.sin(PI2*.35*t)))
def ring(f=880): return clink(f,1.1)
def crowdno(d=.55): return nrm(sum(np.roll(np.pad(vocal(d,lambda t,f=f: f*(1.08-.12*t/d),[(780,160,1),(1250,220,.7),(2600,400,.15)],.12,lambda u: np.minimum(1,u*12)*(1-u)**.4,.02),(0,3000)),R.integers(0,2400)) for f in (120,150,185,230,265)))
def build(name,ev,beds):
    v,sr=sf.read(f'/home/claude/vo/{name}.wav'); assert sr==SR; v=v/np.abs(v).max()*.86; N=len(v); fx=np.zeros(N)
    for t,s,g in ev: i=int(t*SR); s=s[:max(0,N-i)]; fx[i:i+len(s)]+=s*g
    ir=np.exp(-T(.35)*13)*R.normal(size=int(.35*SR)); ir/=np.sqrt((ir**2).sum()); fx=fx+.14*fftconvolve(fx,ir)[:N]
    e=np.sqrt(fftconvolve(v**2,np.ones(4800)/4800,'same').clip(0)); duck=1-.45*np.clip(e/.12,0,1); b=np.zeros(N)
    for a,c,s,g in beds: i,j=int(a*SR),min(N,int(c*SR)); q=s[:j-i]*g; m=min(len(q)//3,int(.25*SR)); q[:m]*=np.linspace(0,1,m); q[-m:]*=np.linspace(1,0,m); b[i:i+len(q)]+=q
    m=v+fx*duck+b*duck; sf.write(f'{name}_raw.wav',np.clip(m,-1.5,1.5)*.6,SR,subtype='FLOAT')
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{name}_raw.wav','-af','acompressor=threshold=-16dB:ratio=2.2:attack=8:release=120,loudnorm=I=-12.8:TP=-1.2:LRA=9,aresample=48000,alimiter=limit=0.88:level=false',f'{name}_mix.wav'],check=True)
    print(subprocess.run(f"ffmpeg -hide_banner -i {name}_mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +I:|Peak:' | tail -2",shell=True,capture_output=True,text=True).stdout)
