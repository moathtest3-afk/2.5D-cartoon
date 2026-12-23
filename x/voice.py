# voice.py <مشروع> <ملف نتيجة ElevenLabs> : vo.mp3 + words.json + env.js
import json,sys,subprocess,numpy as np,re
P='/root/c25d/'+sys.argv[1]; d=json.load(open(sys.argv[2])); u=[g['download_url'] for g in d['generation_links'] if g['kind']=='audio'][0]
subprocess.run(['curl','-sSL','-o',P+'/audio/vo.mp3',u],check=True)
W=[]; tag=False
src=(d.get('transcripts') or [m for m in d['media'] if m.get('words')])[0]['words']  # توقيت الكلمات موجود بنتيجة الصوت نفسها
for w in src:
    t=(w.get('text') or w.get('word') or '').strip()
    if not t: continue
    if t.startswith('['): tag=True
    if not tag: W.append([w['start'],w['end'],t])
    if t.endswith(']'): tag=False
json.dump(W,open(P+'/audio/words.json','w'),ensure_ascii=False)
SR=16000;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',P+'/audio/vo.mp3','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
h=SR/24;n=int(len(x)/h)+60;e=np.array([np.sqrt(np.mean(x[int(i*h):int((i+1)*h)]**2)) if len(x[int(i*h):int((i+1)*h)]) else 0 for i in range(n)]);e=np.clip(e/np.percentile(e,92),0,1)
open(P+'/web/env.js','w').write('export const ENV = '+str([round(float(v),2) for v in e])+';\n')
print(len(x)/SR); print(' '.join(f"{w[2]}@{w[0]:.2f}" for w in W))
