# the whole sound of the film: python3 mix_full.py -> mix_full.wav (voice, then one sound for every thing that moves)
from flow import *
import tl,wave,json
E=json.load(open('events.json')); K=T['k']; N=int((tl.t+.05)*SR); vo=np.zeros(N+SR,np.float32); fx=np.zeros(N+SR,np.float32)
def put(B,x,t,g=1.):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(B)-i)
    if n>0: B[i:i+n]+=x[:n]*g
def nrm(s): return ''.join(c for c in s.lower() if c.isalnum() or c=="'")
def w(n,s,k=0): return [x for x in T[n]['w'] if nrm(x[0])==nrm(s)][k][1]
def a(n,i): return T[n]['s'][i][0]-.06
for p in P:
    t0,n,s,e=p[:4]; g=(p[4] if len(p)>4 else 1.)*1.; put(vo,cut(V[n],s,e),t0,g)
rng=np.random.default_rng(4)
def pop(f=520,d=.07):
    s=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*(f*s+f*2.2*s*s))*np.exp(-s*55)*np.minimum(1,s*900)).astype(np.float32)
def whoosh(d=.32,lo=300,hi=2600):
    n=int(d*SR); x=rng.standard_normal(n); y=np.zeros(n); a=b=0.
    for i in range(n):
        p=i/n; fc=lo+(hi-lo)*np.sin(np.pi*p)**2; k=1-np.exp(-2*np.pi*fc/SR); a+=k*(x[i]-a); b+=k*.25*(a-b); y[i]=a-b
    return (y*np.sin(np.pi*np.arange(n)/n)**2/np.abs(y).max()).astype(np.float32)
def scratch(d=.2):   # pen line
    return whoosh(d,1800,5200)*(.7+.3*np.sin(2*np.pi*70*np.arange(int(d*SR))/SR)).astype(np.float32)
def rise(d=.7,lo=180,hi=520): # a bar grows
    s=np.arange(int(d*SR))/SR; fr=lo+(hi-lo)*(1-(1-s/d)**3); y=np.sin(2*np.pi*np.cumsum(fr)/SR); return (y*np.minimum(1,s*60)*np.exp(-s*3.2)).astype(np.float32)
def N_(n,i,s,k=0):   # the word s in sentence i, as the pictures use it
    p=T[n]['s'][i]; return [x for x in T[n]['w'] if nrm(x[0])==nrm(s) and p[0]-.02<=x[1]<p[1]][k][1]-.04
def tone(fs,d,vol=1.):
    s=np.arange(int(d*SR))/SR; return (sum(np.sin(2*np.pi*f*s) for f in fs)/len(fs)*np.minimum(1,s*300)*np.exp(-s*3)*vol).astype(np.float32)
def fade(x,i=.02,o=.05):
    x=x.copy(); a_,b_=int(i*SR),int(o*SR); x[:a_]*=np.linspace(0,1,a_); x[-b_:]*=np.linspace(1,0,b_); return x
S={}
for n in [f[:-4] for f in __import__('os').listdir('a') if f[:-4] not in('brian','klarp','girl','jake')]:
    x=loadf('a/%s.mp3'%n); S[n]=x/np.abs(x).max()
def hit(n):  # where the loudest moment of a sound is
    x=np.abs(S[n]); m=np.convolve(x,np.ones(96)/96,'same'); return float((m>m.max()*.5).argmax())/SR
H={n:hit(n) for n in S}; print({n:round(h,2) for n,h in H.items()})
def at(n,t,g): put(fx,S[n],t-H[n],g)          # the hit lands on t
i=int(np.abs(S['tick'][int(2.2*SR):int(2.6*SR)]).argmax())+int(2.2*SR); tk=S['tick'][i-int(.008*SR):i+int(.09*SR)].copy(); tk*=np.exp(-np.arange(len(tk))/SR*22); tk/=np.abs(tk).max()
def amb(n,t0,t1,g,fi=.35,fo=.5):  # a place: loops softly, fades in and out
    L=int((t1-t0)*SR); x=S[n]; xf=int(.5*SR); y=np.zeros(L+len(x),np.float32); p=0; e=np.ones(len(x),np.float32); e[:xf]=np.sin(np.linspace(0,np.pi/2,xf)); e[-xf:]=np.cos(np.linspace(0,np.pi/2,xf))
    while p<L: y[p:p+len(x)]+=x*e; p+=len(x)-xf
    y=y[:L]; r=np.sqrt((y**2).mean()); y=y/r; m=int(fi*SR); o=int(fo*SR); y[:m]*=np.linspace(0,1,m); y[-o:]*=np.linspace(1,0,o); put(fx,y,t0,g)
wh=[whoosh() for _ in range(4)]; ws=whoosh(.22,500,3400); sc=[scratch(.2+.03*i) for i in range(3)]; rs=rise()
def seg(n,t0,t1,t,g,i=.02,o=.10):          # a piece of a sound, put at t
    x=S[n][int(t0*SR):int(t1*SR)]; x=x/np.abs(x).max(); put(fx,fade(x,i,o),t,g)
sh=E['shots']; end=sh[1:]+[tl.t]; W=N_
mute=[(K['hush'][0],K['hush'][1]),(K['dice'][0],K['dice'][1]-.05),(K['nobody'][0],K['nobody'][1]),(K['roll'][0],K['roll'][1]),(K['glass'][0],K['glass'][1]),(K['stop'][0],K['stop'][1]),(K['steps'][0],K['steps'][1]),(K['silence'][0],K['silence'][1])]
ok=lambda t:not any(x<=t<y for x,y in mute)
last=-9; nl=0; lp=-9
for t,k,s,z,c,i in E['ev']:
    s=s.strip()
    if not ok(t): continue
    if k in('tx','big') and t-last<.10: continue
    if k=='tx': put(fx,pop(430+(len(s)*37)%240),t-.01,.055+.05*min(1,(z or 60)/200))
    elif k=='big': at('thud',t+.05,.17)
    elif k=='bub': put(fx,pop(500 if (c!='R' and c!='r') else 620),t,.10)
    elif k=='tick': put(fx,pop(780,.10),t,.07)
    elif k=='crossm': put(fx,pop(240,.12),t,.10)
    elif k=='card': put(fx,pop(330,.08),t,.07)
    elif k=='bar': put(fx,rs,t,.07)
    elif k=='lab': put(fx,pop(560,.07),t,.06)
    elif k=='heart' and t-lp>.05: put(fx,pop(640+(int(t*10)%5)*45,.06),t,.035); lp=t
    if k in('tx','big'): last=t
for i in range(len(sh)):
    if ok(sh[i]) and i%2==0 and end[i]-sh[i]>1.6: put(fx,wh[i%4],sh[i]-.10,.035)
flip=lambda t,g=.16: put(fx,fade(S['tagflip'][int(.75*SR):int(1.5*SR)],.01,.1),t-.05,g)
step=fade(S['steps'][int(5.62*SR):int(6.10*SR)],.01,.12); step=step/np.abs(step).max()
wl=lambda t,g,d=.9: put(fx,whoosh(d,200,1400),t,g)
# --- the sign with the nights
flip(.28,.10); flip(a('n1',2)+.05,.20); flip(K['enter'][0]+.14,.08)
for t in(K['sign2'][0]+.42,K['sign3'][0]+.30,W('n8',11,'four')-.06,W('n8',12,'five')-.06,K['sign7'][0]+.35,K['sign7'][0]+.85,K['sign8'][0]+.62): flip(t+.06,.20)
for k_ in('sign2','sign3','sign7','sign8'): put(fx,ws,K[k_][0]-.02,.07)
# --- things that happen
seg('roomlaugh',0,2.6,.02,.07,o=1.2); wl(a('n1',1)-.05,.07)
seg('roomlaugh',0,1.0,K['fall'][0]+.02,.05,o=.4)
for i in range(7): flip(a('n1',10)+.25+i*.13,.07)
put(fx,ws,K['medal'][0]-.05,.10); at('ting',K['medal'][0]+.24,.20); at('thud',K['medal'][0]+.24,.10)
seg('breath',0,1.0,K['wheel'][0]+.02,.11,o=.3)
seg('applause',.3,1.5,W('n2',7,'clap')+.05,.09,o=.5)
for k in(0,1): at('glove',W('n2',15,'clap',k)+.10,.20)
at('clunk',W('n2',17,'locked')+.2,.22); at('clunk',K['locked'][0]+.22,.16); at('clunk',K['locked'][0]+.55,.16)
wl(a('n2',21)-.2,.05)
for i in range(3): put(fx,tk,K['tryit'][0]+.12+i*.6,.24)
seg('envelope',0,.9,a('n2',28)+.12,.14); seg('envelope',0,.9,W('n2',28,'result')-.05,.12)
put(fx,whoosh(.8,500,1900),a('n2',29)+.34,.07); at('ting',a('n2',29)+1.12,.18)
seg('bell',0,1.0,K['enter'][0],.20,o=.5)
wl(K['yacht'][0]-.05,.10); seg('spill',.0,.9,K['yacht'][0]+.15,.05,i=.1,o=.4)
x=S['fly'][int(1.72*SR):int(2.98*SR)]; x=np.tanh(x/np.sqrt((x**2).mean())*.5); x*=np.linspace(.35,1,len(x))**1.5; put(fx,fade(x,.1,.03),K['fly'][0]+.02,.05)
at('ting',K['toast'][0]+.16,.20); seg('roomlaugh',0,1.3,K['toast'][0]+.25,.06,i=.1,o=.6)
put(fx,whoosh(.6,900,200),K['gone'][0]-.05,.08)
at('slam',K['slam'][0]+.07,.42)
seg('creak',.1,.75,K['duck'][0]+.12,.10,o=.15); at('squeak',K['duck'][0]+.64,.40)
for i,g in((.05,.10),(.42,.07),(.95,.08)): at('squeak',a('n4',5)+i+.1,g)
at('ting',K['lamp'][0]+.10,.18)
wl(K['turn'][0]+.35,.08,.7)
seg('roomlaugh',0,3.2,K['roar'][0]-.02,.34,i=.03,o=1.3); seg('laughgirl',0,1.2,K['roar'][0]+.35,.07,o=.4)
put(fx,ws,K['like'][0]-.16,.13); at('smack',K['like'][0]+.04,.20)
seg('envelope',0,1.0,W('n4',19,'puts')+.1,.16); seg('envelope',0,.9,K['pocket'][0]-.35,.12)
wl(a('n5',2)-.1,.05); seg('envelope',0,.9,W('n5',7,'back')-.1,.12)
seg('inhale',.08,1.35,K['inhale'][0]+.03,.26,i=.05,o=.2)
put(fx,ws,K['lights'][0]+.34,.10); at('ting',K['lights'][0]+.50,.16); put(fx,rise(.6,420,880),K['lights'][0]+.42,.05)
seg('roomlaugh',0,3.2,K['cream'][0]+.02,.30,i=.05,o=1.3); at('woof',K['cream'][0]+1.55,.26)
at('thud',a('n5',26)+.10,.14)
wl(a('n6',0)+2.5,.05); seg('zip',.25,1.4,a('n6',2)+.25,.08,o=.2); at('creak',W('n6',2,'door')+.1,.07)
at('ting',a('n6',8)+.5,.07)
seg('sigh',.9,2.4,K['bed'][0]+.15,.16,o=.4)
for i in range(4): at('envelope',W('n6',20,'pictures')+i*.13,.05)
for j,s_ in((1,'starts'),(2,'start')): put(fx,scratch(1.0),W('n7',j,s_)+.1,.05)
at('ting',K['cross'][0]-.55,.16)
for i in range(1,7): flip(K['six'][0]-.10+(i-1)*.27+.06,.13)
at('creak',a('n7',16)+.35,.08); at('tick',W('n7',16,'phone')+.05,.10)
for i in range(4): put(fx,tk,W('n7',18,'ten')-.05+i*.14,.20)
at('clunk',W('n8',2,'no')+.05,.16)
put(fx,ws,K['show'][0]+.05,.06); seg('bike',0,1.0,K['bike'][0]+1.1,.10,o=.4)
seg('dice',.25,1.30,K['dice'][0]+.98,.10,i=.05,o=.05); seg('dice',1.66,2.6,K['dice'][0]+2.74,.34,i=.003,o=.3)
at('creak',W('n8',13,'sits')+.05,.12)
seg('dice',.25,1.05,K['roll'][0]+.04,.14,i=.04,o=.06)
at('clunk',K['glass'][0]+.75,.07)
wl(a('n9',3)-.2,.05)
for i in range(7): flip(a('n9',4)+.3+i*.16,.06)
put(fx,ws,a('n9',21)+1.2,.08); at('smack',W('n9',21,'interrupted')+.05,.12)
seg('envelope',0,.9,a('n9',23)+.1,.14); put(fx,rise(.5,420,820),578.84,.045)
t=K['street'][0]+.1; c=np.pi/2/10.7
while t<K['silence'][1]-.1:
    k=np.ceil((t-c)*10.7/(2*np.pi)); t=c+k*2*np.pi/10.7
    quiet=any(K[q][0]<=t<K[q][1]-.05 for q in('street','steps','silence')); put(fx,step,t-.06,.17 if quiet else .07); t+=.2
at('ting',W('n9',24,'one')+.1,.15)
seg('sigh',.9,2.2,K['tail'][0]+.35,.14,o=.4)
# --- places
amb('party',0,a('n1',3)-.05,.010,fi=.1,fo=.4)
amb('rain',a('n2',17)-.1,a('n2',20)+.1,.010); amb('rain',a('n2',20)+.1,a('n2',22)-.05,.005)
amb('party',K['enter'][0]+.55,K['fly'][0],.011,fi=.6,fo=.5)
amb('lake',K['yacht'][0]-.05,K['yacht'][1]+.9,.010,fi=.1,fo=.4)
amb('party',a('n4',14),K['hush'][0]+.03,.012,fo=.06); amb('party',K['roar'][0]+.9,a('n5',5)-.05,.012,fi=.8)
amb('party',K['cream'][0]+.5,K['cream'][1]+.1,.010); amb('party',a('n6',0)-.1,a('n6',1)-.05,.011); amb('party',a('n6',2)+.6,a('n6',7)-.1,.005)
amb('party',K['sign2'][0],K['dice'][0]+.02,.011,fo=.05); amb('party',K['sign3'][0]+.5,K['so7'][0]-.02,.010,fo=.3)
amb('lake',K['garage'][0],K['garage'][1]+.1,.014,fi=.3,fo=.3); amb('lake',a('n9',7)-.1,a('n9',8),.011,fi=.5,fo=.8)
amb('garage',K['sign8'][0]+.95,a('n9',12)-.02,.020,fi=.6,fo=.7)
amb('party',a('n9',20),a('n9',22)-.05,.008)
# a few voice hits are far over the rest (a hard 'm' at 88.6): turn those down smoothly
q=int(.005*SR); m=len(vo)//q; pk=np.abs(vo[:m*q]).reshape(m,q).max(1); pk=np.array([pk[max(0,i-3):i+4].max() for i in range(m)]); g=np.minimum(1,1.15/np.maximum(pk,1e-6)); g=np.convolve(np.pad(g,3,'edge'),np.ones(7)/7,'valid'); vo[:m*q]*=np.interp(np.arange(m*q),np.arange(m)*q+q/2,g).astype(np.float32)
# the sounds step back a little while somebody talks
env=np.abs(vo[:len(fx)]); w_=int(.05*SR); env=np.convolve(env,np.ones(w_)/w_,'same'); duck=1-.25*np.clip(env/.06,0,1)
out=(vo+fx*duck)[:N]
print('len',N/SR,'peak',np.abs(out).max(),'fx rms',np.sqrt((fx**2).mean()),'vo rms',np.sqrt((vo**2).mean()))
(out*.35).astype('<f4').tofile('mix_full.f32')
np.savez('parts.npz',fx=(fx*duck)[:N],vo=vo[:N])
