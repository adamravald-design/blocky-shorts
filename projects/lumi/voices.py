"""lumi: exact pauses. take_tight.wav -> tempo 1.2, then silence is put in after chosen words (index: seconds). python projects/lumi/voices.py"""
import json, subprocess, os, numpy as np, wave
D=os.path.dirname(os.path.abspath(__file__)); A=D+'/audio'; SP=1.20
HOLD={25:.35,47:.10,201:.50,220:.30,230:.25,263:.30,272:.30,283:.55,329:.40,343:.40,362:.65,415:.50,425:.50,445:.40,452:.20,499:.20}
F=D+'/words_fast.json'
if not os.path.exists(F): os.rename(D+'/words.json',F)                      # times of the x1.265 version, from scripts/voice.sh
J=json.load(open(F)); W=J['words']; k=1.265/SP
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',A+'/take_tight.wav','-af',f'atempo={SP}','-ac','1','-ar','48000',A+'/_s.wav'],check=True)
w=wave.open(A+'/_s.wav'); X=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float); w.close(); out=[]; last=0; add=0; T=[]
def quiet(a,b):                                                             # the quietest 20 ms between two words
    a,b=int(a*48000),int(b*48000); n=960; E=[np.abs(X[i:i+n]).mean() for i in range(a,max(a+1,b-n),120)]; return a+int(np.argmin(E))*120+n//2
for i,x in enumerate(W):
    x['t']=x['t']*k+add; e='end' if 'end' in x else 'e' if 'e' in x else None
    if e: x[e]=x[e]*k+add
    if i in HOLD:
        t1=W[i+1]['t']*k; c=quiet(max(x['t']-add,t1-.45),t1+.03); s=X[last:c].copy(); s[-240:]*=np.linspace(1,0,240); out+=[s,np.zeros(int(HOLD[i]*48000))]; X[c:c+240]*=np.linspace(0,1,240); last=c; add+=HOLD[i]
out.append(X[last:]); Y=np.concatenate(out); w=wave.open(A+'/narration.wav','w'); w.setparams((1,2,48000,0,'NONE','')); w.writeframes(Y.astype(np.int16).tobytes()); w.close(); os.remove(A+'/_s.wav')
for q in ('duration','end','dur'): 
    if q in J: J[q]=len(Y)/48000
json.dump(J,open(D+'/words.json','w')); print(round(len(Y)/48000,2),'s')
