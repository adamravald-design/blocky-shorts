# compares what whisper hears in mix_final.wav with the script, part by part
import sys,re,json,difflib,subprocess,numpy as np
from faster_whisper import WhisperModel
a,b=float(sys.argv[1]),float(sys.argv[2]); T=json.load(open('time_full.json'))
L=[(w[1],w[0]) for n in T if re.fullmatch(r'n\d',n) for w in T[n]['w'] if w[2]]+[(w[1],w[0]) for k in T['kw'] for w in T['kw'][k]]
L=[w for w in sorted(L) if a<=w[0]<b]; nr=lambda s:re.sub(r"[^a-z0-9]",'',s.lower())
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,a-.1)),'-t',str(b-a+.1),'-i','mix_final.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
m=WhisperModel('small',compute_type='int8',cpu_threads=1)
H=[nr(w) for s in m.transcribe(x,language='en',beam_size=1,condition_on_previous_text=False)[0] for w in s.text.split()]; A=[nr(w[1]) for w in L]
for o,i0,i1,j0,j1 in difflib.SequenceMatcher(None,A,H,False).get_opcodes():
    if o!='equal': print('%.1f'%L[min(i0,len(L)-1)][0],A[i0:i1],'->',H[j0:j1])
