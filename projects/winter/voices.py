"""The whole voice of the winter story: the opening (audio/intro.wav) + the rest (body/audio/narration.wav, take A) from second 8, with silence where a picture has to land.
python projects/winter/voices.py  -> audio/narration.wav, words.json, script.txt"""
import json, os, wave, numpy as np
D=os.path.dirname(os.path.abspath(__file__)); START=8.0; SR=48000
HOLD={"rules.":.10,"out.":.15,"once.":.35,"now.":.40,"alone.\"":.35,"yarn.":.30,"walked.":.55,"worse.":.15,"cracked.":.20,"jumping.":.30,"out.#2":.60,"stopped.":.70,"sky.":.90,"out.#3":1.10,"thing.":.15,"shaking.":.40,"hand.":.60,"dark.":.50,"alone.\"#2":.25,"hand.#2":1.20,"stopped.#2":.60,"eyes.":1.50,"window.":.35,"knitting.#2":.45,"home?\"":.20,"gone.\"":.50,"snow.":.10,"home.#1":.60,"thawed.":.35,"coats.":.45,"scarf.":.40,"home.#2":.35}
def rd(p): w=wave.open(p); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float).reshape(-1,w.getnchannels()).mean(1); assert w.getframerate()==SR; return x
A=rd(D+'/audio/intro.wav'); I=json.load(open(D+'/words_intro.json'))['words']; X=rd(D+'/body/audio/narration.wav'); W=json.load(open(D+'/body/words.json'))['words']
def quiet(a,b): a,b=int(a*SR),int(b*SR); n=960; E=[np.abs(X[i:i+n]).mean() for i in range(a,max(a+1,b-n),120)]; return a+int(np.argmin(E))*120+n//2
cnt={}; out=[]; last=0; add=0.0; T=[]; used=set()
for i,x in enumerate(W):
    w=x['w']; cnt[w]=cnt.get(w,0)+1; k=w+'#%d'%cnt[w]; key=k if k in HOLD else w if cnt[w]==1 and w in HOLD else None
    T.append(dict(w=w,t=round(START+x['t']+add,3),end=round(START+x['end']+add,3)))
    if key and i+1<len(W):
        used.add(key); t1=W[i+1]['t']; c=quiet(max(x['t']+.6*(x['end']-x['t']),t1-.40),t1+.02); s=X[last:c].copy(); s[-240:]*=np.linspace(1,0,240); out+=[s,np.zeros(int(HOLD[key]*SR))]; X[c:c+240]*=np.linspace(0,1,240); last=c; add+=HOLD[key]
assert used==set(HOLD),set(HOLD)-used
for p,x in zip(T,T[1:]):                                                           # a word the listener gave no length: it begins right after the pause behind the word before it
    if x['end']-x['t']<.02: x['t']=round(p['end']+.15,3)
out.append(X[last:]); Y=np.concatenate([A[:int(START*SR)],np.zeros(max(0,int(START*SR)-len(A))),*out]); w=wave.open(D+'/audio/narration.wav','w'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes(np.clip(Y,-32767,32767).astype(np.int16).tobytes()); w.close()
json.dump(dict(speech_end=T[-1]['end'],words=I+T),open(D+'/words.json','w'),indent=0); open(D+'/script.txt','w').write(' '.join(x['w'] for x in I+T))
print('%.2f s, %d words'%(len(Y)/SR,len(I+T)))
if __name__=='__main__':
    s='';p=0
    for i,x in enumerate(I+T): s+='%s@%d '%(x['w'],round(x['t']*30)); s+='\n' if x['w'][-1] in '.?"' else ''
    print(s)
