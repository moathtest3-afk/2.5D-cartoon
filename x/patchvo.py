# يبدّل كلمات داخل التعليق بنفس الوقت: python3 x/patchvo.py <مشروع> <نتيجة ElevenLabs> s0 s1 a b "كلمة,كلمة,.."
import json,subprocess,sys,os,shutil,wave,numpy as np
K,res,s0,s1,a,b,ws=sys.argv[1:8]; s0,s1,a,b=map(float,(s0,s1,a,b)); P=f'/root/c25d/{K}/'; SR=48000
for n in ('audio/vo.mp3','audio/words.json','web/env.js'):
    k=P+n.replace('.','_zero.',1)
    if not os.path.exists(k): shutil.copy(P+n,k)
subprocess.run(['curl','-sSL','--fail','-o','/tmp/gen.mp3',[g['download_url'] for g in json.load(open(res))['generation_links'] if g['kind']=='audio'][0]],check=True)
rd=lambda p,e=[]: np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,*e,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
o=rd(P+'audio/vo_zero.mp3'); dur=b-a; room=s1-s0; sp=max(1,dur/room); z=rd('/tmp/gen.mp3',['-ss',str(a),'-t',str(dur),'-af',f'atempo={sp:.4f}']); rms=lambda x: np.sqrt(np.mean(x[np.abs(x)>.02]**2)); i0,i1=int(s0*SR),int(s1*SR); g=rms(o[i0:i1])/rms(z); z*=g; print(K,'speed',round(sp,3),'gain',round(float(g),2),'edges',[round(float(np.abs(o[int(t*SR):int((t+.02)*SR)]).max()),3) for t in (s0-.02,s0,s1-.02,s1)])
f=int(.012*SR); z[:f]*=np.linspace(0,1,f); z[-f:]*=np.linspace(1,0,f); o[i0:i1]=0; o[i0:i0+len(z)]+=z
w=wave.open('/tmp/vo.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/vo.wav','-b:a','192k',P+'audio/vo.mp3'],check=True)
G=[]; tag=False
for x in json.load(open(res))['media'][0]['words']:
    if x['text'].startswith('['): tag=True
    if not tag and a-.05<=x['start'] and x['end']<=b+.3 and x['start']<b-.1: G.append(x)
    if x['text'].endswith(']'): tag=False
W=json.load(open(P+'audio/words_zero.json')); ix=[i for i,x in enumerate(W) if s0-.03<=x[0] and x[1]<=s1+.12 and not x[2].startswith('[')]; print([W[i][2] for i in ix],'->',[x['text'] for x in G]); W[ix[0]:ix[-1]+1]=[[round(s0+(x['start']-a)/sp,3),round(s0+(x['end']-a)/sp,3),x['text']] for x in G]
json.dump(W,open(P+'audio/words.json','w'),ensure_ascii=False)
E=json.loads(open(P+'web/env_zero.js').read().split('=')[1].strip().rstrip(';')); h=SR/24; e=np.array([np.sqrt(np.mean((o[int(i*h):int((i+1)*h)]*32768)**2)) if len(o[int(i*h):int((i+1)*h)]) else 0 for i in range(len(E))]); e=np.clip(e/np.percentile(e,92),0,1)
for i in range(int(s0*24),int(s1*24)+1): E[i]=round(float(e[i]),2)
open(P+'web/env.js','w').write('export const ENV = '+str(E)+';\n')
