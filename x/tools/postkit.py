import numpy as np, subprocess, wave
SR=48000; r=np.random.default_rng(3)
ts=lambda t:f'{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}'
HEAD='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,Cairo ExtraBold,156,&H00FFFFFF,&H00FFFFFF,&H00101010,&H96000000,-1,0,0,0,100,100,0,0,1,9,4,2,60,60,430,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
def caps(C,HOT,END,LAST,low=()):
    L=[]; ends=[c[0] for c in C[1:]]+[LAST]
    for (a,t),b in zip(C,ends):
        col=r'\c&H2FD8FF&' if t in HOT else ''; mv=next((m for p,q,m in low if p<=a+.02<q),0)
        L.append(f'Dialogue: 0,{ts(a)},{ts(min(b,a+1.6))},C,,0,0,{mv},,{{\\fscx82\\fscy82\\t(0,90,\\fscx100\\fscy100){col}}}\u200f{t}\u200f')
    L.append(f'Dialogue: 1,{ts(LAST)},{ts(END)},C,,0,0,250,,{{\\fs170\\c&H2FD8FF&\\fscx60\\fscy60\\t(0,140,\\fscx106\\fscy106)\\t(140,230,\\fscx100\\fscy100)}}@muathtest')
    open('cap.ass','w').write(HEAD+'\n'.join(L)+'\n')
class Mix:
    def __init__(s,END): s.END=END; s.N=int(END*SR); s.x=np.zeros(s.N)
    def put(s,t,q,g):
        i=int(t*SR); q=q[:max(0,s.N-i)]; s.x[i:i+len(q)]+=q*g
    def done(s,voice='audio/voice.mp3'):
        w=wave.open('sfx.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(s.x,-1,1)*32767).astype(np.int16).tobytes()); w.close()
        subprocess.run(f'ffmpeg -v error -y -i {voice} -i sfx.wav -filter_complex "[0:a]aresample=48000,apad[v];[v][1:a]amix=inputs=2:duration=shortest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,volume=2.6dB,alimiter=limit=0.84:level=false,aresample=48000" -t {s.END} -ac 2 mix.wav',shell=True,check=True)
def env(d,k): n=int(d*SR); return np.arange(n)/SR, np.exp(-np.arange(n)/SR*k)*np.minimum(1,np.arange(n)/96)
def lp(s,k): return np.convolve(s,np.ones(k)/k,'same')
def fade(n,a=.2,b=.3): return np.minimum(1,np.minimum(np.arange(n)/(a*SR),(n-np.arange(n))/(b*SR)))
def bell(f,d=.9,k=6): t,e=env(d,k); return e*sum(np.sin(2*np.pi*f*m*t)*a for m,a in ((1,1),(2.76,.4),(5.4,.15)))/1.55
def thud(f=110,k=18): t,e=env(.6 if k<10 else .3,k); return e*(np.sin(2*np.pi*f*t)+.3*lp(r.standard_normal(len(t)),6)*np.exp(-t*60))
def tick(f=2100): t,e=env(.05,110); return e*(np.sin(2*np.pi*f*t)+.4*r.standard_normal(len(t))*np.exp(-t*300))
def step(): t,e=env(.09,50); return e*(lp(r.standard_normal(len(t)),14)*3+np.sin(2*np.pi*150*t))
def creak(d=.5,f0=240): n=int(d*SR); t=np.arange(n)/SR; f=f0+90*np.sin(t*7); return np.sin(np.pi*t/d)*np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*lp(r.standard_normal(n),9)
def flip(): n=int(.12*SR); t=np.arange(n)/SR; return lp(r.standard_normal(n),5)*np.sin(np.pi*t/.12)**2*2
def pop(f): n=int(.12*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*28)
def splash(d=.7): n=int(d*SR); t=np.arange(n)/SR; q=r.standard_normal(n); q=q-lp(q,40); return lp(q,4)*np.minimum(1,t/.02)*np.exp(-t*6)*1.6
def water(d): n=int(d*SR); t=np.arange(n)/SR; q=lp(r.standard_normal(n),18); return q*(1+.5*np.sin(2*np.pi*.7*t))*fade(n)*2
def trumpet(d=.8):
    n=int(d*SR); t=np.arange(n)/SR; f=430+260*np.sin(np.pi*t/d)+22*np.sin(2*np.pi*24*t); p=2*np.pi*np.cumsum(f)/SR; return lp(np.tanh(2*(np.sin(p)+.6*np.sin(2*p)+.4*np.sin(3*p))),4)*np.sin(np.pi*t/d)**.6
def beep(f,d=.12): n=int(d*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*f*t)*np.minimum(1,np.minimum(np.arange(n)/200,(n-np.arange(n))/400))
def rumble(d,f=60): n=int(d*SR); t=np.arange(n)/SR; return (lp(r.standard_normal(n),60)*4+.4*np.sin(2*np.pi*f*t))*fade(n)
def clack(f=900): t,e=env(.08,70); return e*(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.52*t))
