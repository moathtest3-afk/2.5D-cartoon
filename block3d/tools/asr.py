import sys,json
import numpy as np,subprocess
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[1],device='cpu',compute_type='int8',cpu_threads=2)
for i,o in zip(sys.argv[2::2],sys.argv[3::2]):
    s,_=m.transcribe(np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',i,'-ac','1','-ar','16000','-f','f32le','-']),np.float32),language='ar',word_timestamps=True,beam_size=2,vad_filter=False,condition_on_previous_text=False)
    W=[[round(w.start,2),round(w.end,2),w.word.strip()] for x in s for w in x.words]; json.dump(W,open(o,'w'),ensure_ascii=False); print(o,len(W),' '.join(w[2] for w in W)[:600])
