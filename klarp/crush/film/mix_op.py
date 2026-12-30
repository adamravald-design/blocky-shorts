# builds the voice timeline and the whole sound: mix.py -> time.json, mix.wav
import subprocess,json,numpy as np
SR=48000
def load(n):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'a/{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def rms(x): 
    e=np.array([np.sqrt((x[i:i+2400]**2).mean()) for i in range(0,len(x)-2400,2400)]); return np.sqrt((e[e>e.max()*.15]**2).mean())
def cut(x,a,b,f=.012):
    y=x[int(a*SR):int(b*SR)].copy(); n=int(f*SR); y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n); return y
V={n:load(n) for n in ('brian','girl','klarp')}
for n in V: V[n]*=.125/rms(V[n])
seg=[('walks','brian',0,1.98,.35),('hike','girl',.08,1.68,.10),('five','brian',4.05,5.38,.28),('say','brian',5.66,6.36,.22),
('got','brian',6.95,7.34,5.55),('hold','brian',7.87,11.52,.30),('almost','brian',12.05,16.08,.36),('kills','brian',16.52,18.30,.32),('steals','brian',18.72,19.74,.34),
('likes','brian',20.14,22.22,.36),('end','brian',22.70,24.84,.42),('this','brian',25.58,26.40,.62),('talk','brian',26.98,30.33,.42),('put','brian',30.75,32.12,.42),
('happens','brian',32.52,33.80,.30),('smell','klarp',.12,3.80,.55),('what','girl',2.55,3.45,.75)]
t=0;T={};parts=[]
for k,v,a,b,gap in seg:
    t+=gap; T[k]=[round(t,3),round(t+b-a,3)]; parts.append((t,cut(V[v],a,b)*(.92 if v=='klarp' else 1))); t+=b-a
T['clock']=round(T['say'][1]+.28,3); T['drain']=round(T['what'][1]+.45,3); T['total']=round(T['drain']+3.4,2)
# word helpers inside a segment: source word start -> film time
src={k:(a,T[k][0]) for k,v,a,b,g in seg}
w=lambda k,s:round(src[k][1]+s-src[k][0],3)
T['w']=dict(crush=w('walks',.2),walks=w('walks',.48),hiking=w('hike',.48),weekend=w('hike',1.12),five=w('five',4.48),comments=w('hold',9.92),three=w('almost',15.2),end=w('end',23.04),which=w('end',24.0),klarp=w('this',26.08),
 four=w('talk',28.8),nothing=w('talk',30.24),her=w('put',31.36),happens=w('happens',33.12),you=w('smell',1.44),person=w('smell',2.72))
json.dump(T,open('op/time_check.json','w'),indent=1)
out=np.zeros(int(T['total']*SR)+SR,np.float32)
def put(x,t,g=1.):
    i=max(0,int(t*SR)); n=min(len(x),len(out)-i); out[i:i+n]+=x[:n]*g
for tt,x in parts: put(x,tt)
rng=np.random.default_rng(4)
def pop(f=520,d=.07): 
    s=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*(f*s+f*2.2*s*s))*np.exp(-s*55)*np.minimum(1,s*900)).astype(np.float32)
def whoosh(d=.32,lo=300,hi=2600):
    n=int(d*SR); x=rng.standard_normal(n); y=np.zeros(n); a=b=0.
    for i in range(n):
        p=i/n; fc=lo+(hi-lo)*np.sin(np.pi*p)**2; k=1-np.exp(-2*np.pi*fc/SR); a+=k*(x[i]-a); b+=k*.25*(a-b); y[i]=a-b
    return (y*np.sin(np.pi*np.arange(n)/n)**2/np.abs(y).max()).astype(np.float32)
S={n:load(n) for n in ('tick','laugh','thud','grab','drain','paper')}
for n in S: S[n]/=np.abs(S[n]).max()
i=int(np.abs(S['tick'][int(2.2*SR):int(2.6*SR)]).argmax())+int(2.2*SR); tick=S['tick'][i-int(.008*SR):i+int(.09*SR)].copy(); tick*=np.exp(-np.arange(len(tick))/SR*22); tick/=np.abs(tick).max()
W=T['w']; ev=[]
wh=whoosh(); ws=whoosh(.22,500,3400)
put(wh,T['walks'][0]-.02,.10); put(pop(480),T['hike'][0]-.03,.10)
put(wh,T['five'][0]-.05,.08)
for k in range(5): put(tick,T['clock']+k,.30+.05*k); put(tick,T['clock']+k+.5,.13+.02*k)
put(pop(900,.16),T['clock']+5,.16)
put(ws,T['hold'][0]-.05,.09); put(pop(560),W['comments'],.10)
for k in range(3): put(pop(420+90*k),W['three']-.55+k*.16,.10)
for k in range(15): put(pop(380+(k*67)%260,.05),T['almost'][0]-.08+k*.115,.045)
put(whoosh(.5,300,2400),W['three']-1.0,.11)
put(S['thud'],T['kills'][0]+.42-.25,.34); put(S['grab'],T['steals'][0]+.30-.10,.36); put(pop(660,.12),T['likes'][0]+.62,.16); put(pop(990,.14),T['likes'][0]+.72,.12)
put(S['paper'],T['end'][0]-.42,.40)
put(ws,T['this'][0]-.1,.09); put(S['thud'],W['klarp']-.27,.16)
put(S['laugh'],T['talk'][0]+.05,.17)
put(wh,W['her']-.15,.10); put(pop(300),W['happens']-.05,.13); put(pop(230),W['happens']+.33,.15)
put(pop(480),T['smell'][0]+.05,.08); put(pop(300),T['what'][0]-.02,.08)
put(S['drain'],T['drain']+.45,.30)
out=out[:int(T['total']*SR)]
import wave
np.save('mix_open.npy',out); p=np.clip(out,-1,1); f=wave.open('op/mix_check.wav','wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((p*32767).astype('<i2').tobytes()); f.close()
print(json.dumps(T)); print('peak',np.abs(out).max())
