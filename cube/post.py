# post.py <proj> <part|-> cap|mix|enc  : كابشن + مؤثرات حقيقية + ترميز
import sys,os,json,re,subprocess,math
P,K=sys.argv[1],sys.argv[2].replace('-',''); DO=sys.argv[3]; os.environ['PART']=K or '1'; sys.argv=['x',P]; exec(open('/root/cube/tl.py').read().split("p=sys.argv[1];")[0]); 
import importlib.util
sys.path[:0]=['/root/c25d','/root/cube']; sp=importlib.util.spec_from_file_location('st',f'/root/cube/{P}/story.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); f=m.f
from cues import CUES,NAMES,SURF,HOTS
key=P+K; O=f'/root/cube/{P}/o{K}'; os.makedirs(O,exist_ok=True); os.chdir(O); END=f.N/24; V=f'/root/c25d/v_{key}/audio/voice.mp3'
W=json.load(open(f'/root/cube/{P}/words{K}.json')); W=W['words'] if isinstance(W,dict) else W; W=[list(w) for w in W]
for i in range(1,len(W)):   # كلمات بلا طول: تاخذ حصتها من جارتها
    if W[i][1]<W[i-1][1]: W[i][1]=W[i-1][2]
    if W[i][2]-W[i][1]<.12:
        nx=W[i+1][2] if i+1<len(W) else W[i][1]+.4; W[i][1]=min(W[i][1],nx-.3); W[i][2]=W[i][1]+max(.14,(nx-W[i][1])*.35)
        if i+1<len(W): W[i+1][1]=W[i][2]
if DO=='cap':
    import postkit; L=[]; cur=[]; HOT=set()
    cl_=lambda w:re.sub(r'[.،:…]','',w)
    for i,w in enumerate(W):
        cur.append(w); t=' '.join(cl_(x[0]) for x in cur); nxt=W[i+1] if i+1<len(W) else None
        if nxt is None or re.search(r'[.،:!؟]$',w[0]) or len(cur)>=2 or len(t)+len(cl_(nxt[0]))>13 or nxt[1]-w[2]>.35 or w[2]-cur[0][1]>.85:
            L.append((cur[0][1],t)); 
            if any(cl_(x[0]).strip('!؟') in HOTS.get(P,()) or '!' in x[0] for x in cur): HOT.add(t)
            cur=[]
    LAST=min(W[-1][2]+.12,END-.7); postkit.caps(L,HOT,END,LAST); s=open('cap.ass').read().replace('@muathtest','@zero_oxz'); s=s.replace('Style: C,Cairo ExtraBold,156','Style: C,Cairo ExtraBold,215'); open('cap.ass','w').write(s); print(len(L),'caps',END)
if DO=='mix':
    from sfxkit import Mix,PK; M=Mix(END); S=f.S; tm=lambda a:S[int(a)]['a']+(a-int(a))*(S[int(a)]['b']-S[int(a)]['a'])
    for q in S:   # خطوات تلقائية
        best=None
        for a in q.get('act',[]):
            o=a[3] if len(a)>3 else {}
            if 'to' in o and o.get('pose','walk') in('walk','run'):
                p=a[1] if len(a[1])==3 else (a[1][0],0,a[1][1]); c=q['cam'][1]; d=math.dist(p,c); z=(d,o.get('pose','walk'),o.get('tw',(0,1))); best=min(best,z) if best else z
        if best:
            d,po,(a,b)=best; w,r_=SURF.get((P,q['set']),SURF.get(q['set'],('walk_stone','run_stone'))); D=(q['b']-q['a'])*(b-a); M.bed(w if po=='walk' else r_,q['a']+D*0+a*(q['b']-q['a']),max(.4,D),-9-min(9,d*.6)+(2 if po=='run' else 0),a=.03,b=.12)
    for ln in CUES[key].strip().split('\n'):
        ln=ln.split('#')[0].strip()
        for c in filter(None,(x.strip() for x in ln.split(';'))):
            t=c.split(); n=t[1]; db=float(t[2]); 
            if n not in PK: print('ناقص',n); continue
            if '-' in t[0]:
                a,b=t[0].split('-'); a=tm(float(a)); b=tm(float(b)+.999) if '.' not in b else tm(float(b)); M.bed(n,a,b-a,db,at=float(t[3]) if len(t)>3 else 0,a=.35 if b-a>2.5 else .08,b=.35)
            else: M.hit(n,tm(float(t[0])),db,k=int(t[4]) if len(t)>4 else 0,dur=float(t[3]) if len(t)>3 else None)
    M.done(V)
if DO=='enc':
    F=f'/home/claude/{NAMES[key]}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-start_number','0','-i',f'/root/cube/{P}/fr{K}/f%05d.jpg','-i','mix.wav','-vf','scale=1080:1920:flags=lanczos,unsharp=5:5:0.45,ass=cap.ass:fontsdir=/root/c25d/saqi/web/fonts','-c:v','libx264','-preset','medium','-crf','20','-maxrate','8M','-bufsize','16M','-pix_fmt','yuv420p','-af','alimiter=limit=0.8:level=disabled','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(END),F],check=True)
    print(subprocess.run(f'ffprobe -v error -show_entries format=duration,size -of csv=p=0 "{F}"; ffmpeg -v info -i "{F}" -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"; ffmpeg -v error -y -i "{F}" -vf "fps=60/{END},scale=190:338,tile=12x5" -frames:v 1 sheet.jpg',shell=True,capture_output=True,text=True).stdout,F)
