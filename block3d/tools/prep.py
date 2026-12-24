# prep.py <dir> <part>: script + ASR times -> tight voice, words, lip envelope, numbered sentences
import sys,json,re,subprocess,difflib,numpy as np
D,P=sys.argv[1],sys.argv[2]; FPS=24; MAXG=float(sys.argv[3]) if len(sys.argv)>3 else .42
T=re.sub(r'\[.*?\]','',open(f'{D}/t{P}.txt').read()).split(); A=json.load(open(f'{D}/asr{P}.json'))
def n(s):
    s=re.sub(r'[\u064b-\u0652\W]','',s)
    for a,b in zip('گچأإآىةذظ','قجاااايهدض'): s=s.replace(a,b)
    return s
# char stream alignment
sc=[(c,i) for i,w in enumerate(T) for c in n(w)]; ac=[];at=[]
for a,b,w in A:
    k=n(w)
    for j,c in enumerate(k): ac.append(c); at.append((a+(b-a)*j/len(k),a+(b-a)*(j+1)/len(k)))
X=[c for c,_ in sc]; m,k=len(X),len(ac); G=.8
import array
S=np.zeros((m+1,k+1),np.float32); B=np.zeros((m+1,k+1),np.uint8); S[:,0]=-G*np.arange(m+1); S[0,:]=-G*np.arange(k+1); B[1:,0]=1;B[0,1:]=2
sim={('ق','ج'):.5,('ج','ق'):.5,('ق','ك'):.5,('ه','ا'):.3,('ط','ت'):.4,('ض','د'):.4}
for i in range(1,m+1):
    for j in range(1,k+1):
        a,b=X[i-1],ac[j-1]; s=2 if a==b else sim.get((a,b),-.9); v=(S[i-1,j-1]+s,S[i-1,j]-G,S[i,j-1]-G); q=int(np.argmax(v)); S[i,j]=v[q]; B[i,j]=q
t0={};i,j=m,k; pos=[None]*m
while i>0 or j>0:
    q=B[i,j]
    if q==0: i-=1;j-=1; pos[i]=at[j]
    elif q==1: i-=1
    else: j-=1
W=[]
for w in range(len(T)):
    p=[pos[x] for x,(c,i) in enumerate(sc) if i==w and pos[x]]; W.append([p[0][0],p[-1][1]] if p else None)
for w in range(len(T)):
    if W[w] is None:
        a=next((W[x][1] for x in range(w-1,-1,-1) if W[x]),0); b=next((W[x][0] for x in range(w+1,len(T)) if W[x]),a+.3); W[w]=[a,max(a+.05,b)]
for w in range(1,len(T)): W[w][0]=max(W[w][0],W[w-1][1]-.02); W[w][1]=max(W[w][1],W[w][0]+.06)
json.dump(W,open(f'{D}/raw{P}.json','w'))
# tighten silences
raw=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f'{D}/v{P}.mp3','-ac','1','-ar','48000','-f','f32le','-']),np.float32); SR=48000
h=480; e=np.sqrt(np.convolve(raw**2,np.ones(h)/h,'same')[::h]+1e-12); q=e<max(.006,.03*np.percentile(e,95)); keep=[];pv=0;i=0;cuts=[]
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        L=(j-i)*.01
        mg=MAXG
        if L>mg+.06 and j<len(q): a=i*.01+mg*.55; b=j*.01-mg*.45; cuts.append((a,b))
        elif j==len(q): cuts.append((i*.01+.25,len(raw)/SR))
        i=j
    else: i+=1
if q[0]:
    j=int(np.argmin(q)); cuts=[(0,max(0,j*.01-.08))]+[c for c in cuts if c[0]>j*.01]
out=[];pv=0
for a,b in cuts:
    s=raw[int(pv*SR):int(a*SR)].copy(); f=min(240,len(s)//2); s[:f]*=np.linspace(0,1,f); s[len(s)-f:]*=np.linspace(1,0,f); out.append(s); pv=b
out=np.concatenate(out); mp=lambda t:t-sum(min(max(t-a,0),b-a) for a,b in cuts)
W=[[mp(a),mp(b),w] for (a,b),w in zip(W,T)]; out.tofile('/tmp/o.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','/tmp/o.f32','-af','highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=120:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000','-ac','2',f'{D}/mix{P}.wav'],check=True)
h=SR//FPS; n_=len(out)//h; en=[float(np.sqrt((out[i*h:(i+1)*h]**2).mean())) for i in range(n_)]; mx=np.percentile(en,92); en=[round(min(1,x/mx),2) for x in en]
json.dump({'w':[[round(a,3),round(b,3),w] for a,b,w in W],'env':en,'dur':len(out)/SR},open(f'{D}/w{P}.json','w'),ensure_ascii=False)
print('dur',round(len(raw)/SR,1),'->',round(len(out)/SR,1)); s=[]; 
for i,(a,b,w) in enumerate(W):
    if not s: st=(i,a)
    s.append(w)
    if re.search(r'[.!؟…]$|:$',w): print(f'{st[0]}@{st[1]:.1f}',' '.join(s)); s=[]
