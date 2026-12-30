import subprocess,sys,numpy as np
from faster_whisper import WhisperModel
a,b=float(sys.argv[1]),float(sys.argv[2])
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i','mix_final.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
m=WhisperModel('small',compute_type='int8',cpu_threads=2)
seg,_=m.transcribe(x,language='en',beam_size=1,condition_on_previous_text=False)
open('heard_%d.txt'%a,'w').write(' '.join(s.text.strip() for s in seg))
