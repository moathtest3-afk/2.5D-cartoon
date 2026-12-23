# captions as PNG strips + ffmpeg-free overlay compositor: python3 caps.py <name> <framesdir> <out.mp4>
import json,sys,glob,os,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
n,D,out=sys.argv[1:4]; FPS=24; W,H=1080,1920; F=ImageFont.truetype('/home/claude/fonts/cairo800.ttf',74); J=json.load(open(f'/home/claude/vo/{n}.json')); w=J['words']; HOT={'quiet':{'الوحش','هِگ!','زورو.','زورو','دُم،','دُم.','بچى!','عايش!','يشخر!','نام.','صوت!'},'neck':{'لا','لا،','لا!','لا.','لا؟','إي.','زورو','زورو،','زورو.','السد،','للغيم!','تهدموه!'}}[n]
clean=lambda s: s.strip('،.:')
import math
def split(p):
    L=[len(clean(x['w']))+1 for x in p]; best=None
    for m in range(1,len(p)+1):          # fewest chunks that fit, as even as possible: no word left alone at the end
        def rec(i,k):
            if k==1: t=sum(L[i:]); return (t*t,[p[i:]]) if t<=18 or len(p)-i==1 else (1e9,None)
            o=(1e9,None); t=0
            for j in range(i+1,len(p)-k+2):
                t=sum(L[i:j])
                if t>18 and j-i>1: break
                c,r=rec(j,k-1)
                if r is not None and c+t*t<o[0]: o=(c+t*t,[p[i:j]]+r)
            return o
        c,r=rec(0,m)
        if r is not None: return r
    return [p]
G=[];p=[]
for k,x in enumerate(w):
    p.append(x)
    if x['w'][-1] in '،.:!؟' or k+1==len(w) or w[k+1]['l']!=x['l'] or w[k+1]['s']-x['e']>.5: G+=split(p); p=[]
def draw(g,hi):
    ts=[clean(x['w']) for x in g]; kw=dict(direction='rtl',language='ar'); d=ImageDraw.Draw(Image.new('L',(1,1))); L=[d.textlength(t,font=F,**kw) for t in ts]; sp=20; tot=sum(L)+sp*(len(g)-1); im=Image.new('RGBA',(int(tot)+80,170),(0,0,0,0)); q=ImageDraw.Draw(im); x=im.width-40
    for k,t in enumerate(ts): x-=L[k]; col=(255,208,54) if (g[k]['w'] in HOT or (k==hi and len(g)>1)) else (255,255,255); q.text((x,18),t,font=F,fill=col,stroke_width=9,stroke_fill=(18,15,20),**kw); x-=sp
    return np.array(im)
_y=f'/home/claude/vo/{n}_caps_y.json'; YS=json.load(open(_y)) if os.path.exists(_y) else []   # optional [[from,to,centre y],...]: moves a caption off the name on Zero's shirt in close shots
C={}; T1=[G[k+1][0]['s'] if k+1<len(G) else J['dur'] for k in range(len(G))]
def cap(t):
    for k,g in enumerate(G):
        a=g[0]['s']-.04; b=min(T1[k]-.04,g[-1]['e']+.45)
        if a<=t<b:
            hi=max([j for j,x in enumerate(g) if x['s']-.04<=t] or [0]); key=(k,hi)
            if key not in C: C[key]=draw(g,hi)
            u=min(1,(t-a)/.13); s=.78+.22*(1+2.2*(u-1)**3+1.2*(u-1)**2); return C[key],s,next((y_ for a_,b_,y_ in YS if a_<=(a+b)/2<b_),1545)   # one place for the whole caption
    return None
def comp(im,t):
    c=cap(t)
    if c is None: return im
    p,s,cy=c; s=min(s,1000/p.shape[1]) if p.shape[1]*s>1000 else s; p=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); h,wd=p.shape[:2]; x,y=(W-wd)//2,cy-h//2;
    a=p[...,3:4].astype(np.float32)/255; r=im[y:y+h,x:x+wd]; r[:]=(r*(1-a)+p[...,2::-1]*a).astype(np.uint8); return im
if __name__=='__main__':
    fs=sorted(glob.glob(D+'/f*.jpg')); N=int(round(J['dur']*FPS)); assert len(fs)>=N,(len(fs),N)
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-i',f'/home/claude/sfx/{n}_mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-b:v','9500k','-maxrate','13000k','-bufsize','20000k','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
    for f in range(N): e.stdin.write(comp(cv2.imread(f'{D}/f{f:05d}.jpg'),f/FPS).tobytes())
    e.stdin.close(); e.wait(); print('ok',out)
