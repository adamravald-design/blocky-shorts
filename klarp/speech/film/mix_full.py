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
    t0,n,s,e=p[:4]; g=(p[4] if len(p)>4 else 1.)*(.92 if n in'ko' else 1.); put(vo,cut(V[n],s,e),t0,g)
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
for n in('thud','grab','paper','clunk','bounce','stamp','heart','cafe','party','train','rain','tick','dryer','squeal','ting','roomlaugh','nose','spill','steps','bike','creak','fire','fork','breath','yawn','applause'):
    x=loadf('a/%s.mp3'%n); S[n]=x/np.abs(x).max()
x=S['fire']; q_=np.sqrt((x**2).mean())*5; S['fire']=(np.tanh(x/q_)*q_).astype(np.float32)   # its loudest cracks are much louder than the rest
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
sh=E['shots']; end=sh[1:]+[tl.t]
def shot(t): return max(i for i,s in enumerate(sh) if s<=t+1e-3)
q0,q1=K['blank']; b0,b1=K['black']
mute=[(q0-.05,q1),(K['still'][0],K['still'][1]),(b0-.1,b1+.02),(K['breath'][0]-.05,K['breath'][1])]
ok=lambda t:not any(x<=t<y for x,y in mute)
OWN={'TING','REMEMBER IT','\u221211 %','NO','6:00'}
last=-9; nl=0
for t,k,s,z,c,i in E['ev']:
    s=s.strip()
    if not ok(t) or s in OWN or (k=='tx' and s.isdigit() and s!='200'): continue
    if k in('tx','big') and t-last<.10: continue
    if k=='tx': put(fx,pop(430+(len(s)*37)%240),t-.01,.055+.05*min(1,(z or 60)/200))
    elif k=='big': at('thud',t+.05,.17)
    elif k=='bub': put(fx,pop(500 if (c!='R' and c!='r') else 620),t,.10)
    elif k=='lab': put(fx,pop(380,.09),t,.11)
    elif k in('tick','heart'): put(fx,pop(780,.10),t,.07)
    elif k=='crossm': put(fx,pop(240,.12),t,.10)
    elif k=='card': put(fx,pop(330,.08),t,.07)
    elif k=='photo': put(fx,ws,t-.05,.09); put(fx,pop(260,.06),t+.10,.08)
    elif k=='bar': put(fx,rs,t,.07)
    if k in('tx','big'): last=t
W=N_
# red lines that cross something out (their own times in shots.js)
for t in [W('n1',20,'ten')-.05,W('n2',15,'magic')-.35,W('n3',3,'words')-.2,W('n3',16,'loyal')-.3,W('n3',30,'remember')-.15,W('n4',15,'whole')-.05,a('n5',9)-.1,a('n5',16)-.05,W('n5',25,'hello')-.15,W('n5',26,'hear')-.05,W('n6',11,'word')-.15,W('n6',14,'nobody'),a('n6',17),W('n7',4,'sorry')-.1,W('n7',18,'try')-.05,W('n7',20,'good')-.32]:
    put(fx,sc[nl%3],t,.13); nl+=1
for i in range(len(sh)):
    if ok(sh[i]) and i%2==0 and end[i]-sh[i]>1.6: put(fx,wh[i%4],sh[i]-.10,.035)
# --- things that happen
put(fx,ws,.02,.10); at('grab',.36,.30)                              # the microphone is pushed at you
put(fx,whoosh(.9,200,1300),a('n1',1)-.15,.09); at('creak',a('n1',1)+.45,.06)
for k in range(5): put(fx,tk,K['count'][0]+k,.42 if k<3 else .55)     # five seconds
at('clunk',K['count'][0]+5.02,.34)
for i in range(16): put(fx,tk*.5,W('n1',6,'comments')-.5+i*.058,.09)
put(fx,pop(900,.05),W('n1',6,'comments')+.5,.08)
for n,i in(('n2',0),('n2',25),('n4',0),('n5',0)): at('thud',a(n,i)+.08,.12)
at('paper',a('n1',15)+.20,.20)
at('spill',K['spill'][0]+.10,.42)
at('thud',W('n1',16,'soup')+.02,.18)
for i in range(3): put(fx,pop(620+70*i),W('n1',17,'ten')+i*.13,.06)
put(fx,whoosh(.8,300,2600),W('n1',19,'sixty')-.05,.06)
at('thud',a('n1',22)+.10,.24)
q_=[(a('n2',2),a('n2',3)),(a('n2',8),a('n2',9)),(a('n5',10),a('n5',12))]
for (t0,t1),pr in zip(q_,(.72,.72,.5)):                              # the heart beats with the picture
    k=int(np.ceil(t0/pr))
    while k*pr<t1-.25: put(fx,S['heart'],k*pr+.04-H['heart'],.22 if pr>.6 else .26); k+=1
put(fx,whoosh(1.6,150,900),a('n2',9),.06)
for t in(a('n2',19),a('n2',21),a('n2',21)+.85): at('paper',t+.12,.22)
at('stamp',a('n2',22)+.42,.16)
for i in range(9): put(fx,pop(420+35*i,.05),a('n3',0)+.05+i*.16,.055)
x=W('n3',2,'lose')+.25; put(fx,pop(200,.12),x,.12); put(fx,whoosh(.55,1200,250),x,.07)
for i in range(4): put(fx,pop(300-30*i,.10),W('n3',2,'everything')-.05+i*.13,.09)
put(fx,whoosh(.8,900,200),W('n3',2,'everything'),.08)
at('paper',a('n3',6)+.15,.14)
x=S['yawn'][int(max(0,H['yawn']-.45)*SR):]; put(fx,fade(x[:int(1.15*SR)],.03,.25),K['yawn'][0]-.05,.34)
put(fx,rise(.7,460,170),W('n3',19,'eleven')-.1,.08); put(fx,rise(.7,460,170),a('n3',26)+.15,.08)
t0,t1=W('n3',23,'tried'),W('n3',23,'times')
for i in range(9): put(fx,tk,t0+(t1-t0)/8.2*i,.34)
put(fx,tone([155,164],.34),a('n3',24),.11); put(fx,tone([155,164],.34),a('n3',24)+.38,.11)
at('clunk',W('n3',32,'six')+.05,.30)
t0,t1=K['dry0'][0],K['dry1'][1]; x=S['dryer'][int(.35*SR):int((.35+t1-t0-.02)*SR)]; at('clunk',t0+.05,.16); put(fx,fade(x,.05,.12),t0+.05,.21)
put(fx,rise(.9,220,620),a('n4',4)+.1,.05)
at('creak',K['stand'][0]+.30,.24); put(fx,whoosh(.5,200,900),K['stand'][0]+.1,.07)
for x in(0,.42,.84): at('ting',K['ting'][0]+.25+x,.32)
put(fx,whoosh(.6,200,1200),a('n4',20)-.25,.08)
st=fade(S['steps'][int(5.62*SR):int(6.10*SR)],.01,.12); st=st/np.abs(st).max()
k=1
while k*.625<K['walk'][1]-K['walk'][0]-.1: put(fx,st,K['walk'][0]-.05+k*.625-.05,.34 if k%2 else .28); k+=1
put(fx,rise(1.1,220,700),W('n5',6,'moment')-.25,.06)
put(fx,ws,a('n5',13)-.05,.09); at('thud',a('n5',13)+.12,.16)
put(fx,rise(.7,620,240),W('n5',14,'down')-.3,.06)
x=S['squeal'][int(1.0*SR):int(1.85*SR)]; put(fx,fade(x,.01,.2),K['squeal'][0]+.48,.24)
put(fx,tk*.6,K['squeal'][0]+.30,.3)
at('fork',K['fork'][0]+.22,.30)
at('clunk',W('n5',19,'stop')+.02,.24)
put(fx,whoosh(1.0,800,3800),a('n5',22)+.05,.05)
B_=S['breath']; put(fx,fade(B_[int(.35*SR):int(1.20*SR)],.05,.12),K['breath'][0]+.02,1.0); put(fx,fade(B_[int(2.30*SR):int(3.05*SR)],.03,.25),K['breath'][0]+.86,.26)
at('creak',W('n5',27,'opened')+.05,.24); put(fx,whoosh(.9,200,1400),W('n5',27,'opened'),.07)
# the room laughs, and then it stops dead
x=S['roomlaugh'][int(1.35*SR):]; L_=int((K['blank'][0]+.02-a('n5',29))*SR); put(fx,fade(x[:L_],.03,.05),a('n5',29),.26)
put(fx,pop(200,.10),K['blank'][0],.05)
for k in range(3): put(fx,tk,K['blank'][0]+.75+k,.12)                 # only a far clock
at('clunk',W('n6',3,'stop'),.24)
put(fx,rise(1.5,200,420),W('n6',8,'feels'),.05); put(fx,pop(700,.08),W('n6',8,'breath')-.15,.07)
put(fx,whoosh(1.4,150,900),W('n6',15,'one')-.1,.07)
at('nose',K['nose'][0]+.50,.34)
x=S['applause']; h=max(0,H['applause']-.25); x=x[int(h*SR):int((h+5.6)*SR)].copy(); g=np.interp(np.arange(len(x))/SR,[0,.05,2.3,3.0,5.6],[0,1,1,.35,0]).astype(np.float32); put(fx,x*g,K['laugh'][0]-.02,.30)
at('grab',a('n7',0)+.20,.16)
at('paper',W('n7',1,'white')-.10,.18)
x=W('n7',5,'loudspeaker')-.25; put(fx,tone([659,1318],.8),x+.02,.07); put(fx,tone([523,1046],1.0),x+.42,.07)
put(fx,ws,W('n7',8,'second')-.05,.09); put(fx,pop(520),W('n7',8,'second')+.42,.08)
put(fx,whoosh(.8,200,1200),W('n7',9,'campfire')-.35,.08)
put(fx,ws,K['glass'][0],.09); at('ting',K['mo'][0]-.02,.16)
put(fx,whoosh(1.9,140,800),K['mo'][0]+.80,.07); at('bounce',K['mo'][0]+2.75,.22); put(fx,pop(300,.1),K['mo'][0]+3.5,.05)
x=S['roomlaugh'][int(1.35*SR):int(3.3*SR)]; put(fx,fade(x,.05,.9),K['mo'][0]+2.75,.11)
for i in range(10): put(fx,tk*.5,a('n7',24)+.4+i*.085,.09)
for i,x in enumerate(('white','loudspeaker','campfire')): put(fx,ws,W('n7',25,x)-.10,.05)
put(fx,tk,a('n7',28)+1.0,.40); put(fx,pop(880,.14),a('n7',28)+1.08,.10); put(fx,pop(500),a('n7',28)+.02,.09)
# --- places
amb('party',a('n1',1),a('n1',2),.012); amb('party',a('n1',13),a('n1',15),.010); amb('party',a('n1',19),a('n1',20),.008)
amb('rain',a('n3',9),a('n3',18),.017,fi=.5); amb('bike',a('n3',13),a('n3',18),.012,fi=.3)
amb('cafe',K['whis'][0]-.4,a('n4',19),.011); amb('party',K['ting'][0]-1.4,K['ting'][0]+1.1,.014,fo=.7)
amb('train',W('n7',5,'loudspeaker')-.25,a('n7',8),.013); amb('fire',W('n7',9,'campfire')-.25,a('n7',13),.018,fo=.8)
amb('cafe',a('n7',20),K['glass'][0],.010); amb('party',K['glass'][0],K['bar'][0],.013,fo=.3); amb('cafe',K['bar'][0]-.02,b0-.02,.013,fi=.1,fo=.03)
# the sounds step back a little while somebody talks
env=np.abs(vo[:len(fx)]); w_=int(.05*SR); env=np.convolve(env,np.ones(w_)/w_,'same'); duck=1-.25*np.clip(env/.06,0,1)
out=(vo+fx*duck)[:N]
print('len',N/SR,'peak',np.abs(out).max(),'fx rms',np.sqrt((fx**2).mean()),'vo rms',np.sqrt((vo**2).mean()))
(out*.35).astype('<f4').tofile('mix_full.f32')
np.savez('parts.npz',fx=(fx*duck)[:N],vo=vo[:N])
