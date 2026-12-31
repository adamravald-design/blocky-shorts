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
mute=[(K['splash'][0]+.9,K['splash'][1]),(K['freeze'][0]+.1,K['freeze'][1]),(K['hush'][0],K['hush'][1])]
ok=lambda t:not any(x<=t<y for x,y in mute)
OWN={'STOP.','NO.','$9','?'}
last=-9; nl=0
for t,k,s,z,c,i in E['ev']:
    s=s.strip()
    if not ok(t) or s in OWN: continue
    if k in('tx','big') and t-last<.10: continue
    if k=='tx': put(fx,pop(430+(len(s)*37)%240),t-.01,.055+.05*min(1,(z or 60)/200))
    elif k=='big': at('thud',t+.05,.17)
    elif k=='bub': put(fx,pop(500 if (c!='R' and c!='r') else 620),t,.10)
    elif k=='tick': put(fx,pop(780,.10),t,.07)
    elif k=='crossm': put(fx,pop(240,.12),t,.10)
    elif k=='card': put(fx,pop(330,.08),t,.07)
    elif k=='bar': put(fx,rs,t,.07)
    if k in('tx','big'): last=t
for t in [a('n2',12)-.02,a('n3',29)+.3,W('n4',7,"won't"),W('n8',17,"don't")-.45]: put(fx,sc[nl%3],t,.13); nl+=1
for i in range(len(sh)):
    if ok(sh[i]) and i%2==0 and end[i]-sh[i]>1.6: put(fx,wh[i%4],sh[i]-.10,.035)
flip=lambda t,g=.16: put(fx,fade(S['tagflip'][int(.75*SR):int(1.5*SR)],.01,.1),t-.05,g)
step=fade(S['steps'][int(5.62*SR):int(6.10*SR)],.01,.12); step=step/np.abs(step).max()
# --- things that happen
at('thud',.10,.16); put(fx,ws,a('n1',1)-.08,.10); at('thud',a('n1',1)+.06,.14)
for i in range(3): put(fx,ws,a('n1',2)-.02+i*.12,.06)
for i,(j,s_) in enumerate(((2,'four'),(3,'nine'),(4,'nothing'))): flip(W('n1',j,s_)-.06)
flip(a('n1',5)+.02,.18)
for i in range(3): put(fx,ws,a('n1',5)+.44+i*.26,.10)
for k in range(5): put(fx,tk,K['count'][0]+k,.42 if k<3 else .55)
at('clunk',K['count'][0]+5.02,.34)
for i in range(13): put(fx,tk*.5,W('n1',9,'comments')-.5+i*.058,.09)
put(fx,pop(900,.05),W('n1',9,'write')+.0,.08)
for i in range(3): flip(W('n1',10,'turn')+i*.16,.14)
at('thud',W('n1',11,'hurt')+.02,.22)
put(fx,whoosh(.8,200,1200),W('n1',13,'girl')-.35,.07)
seg('laughgirl',0,1.4,K['laugh'][0],.10,o=.3)
seg('creak',.1,1.2,K['slide'][0]+.1,.16,o=.3); put(fx,whoosh(.9,250,1100),K['slide'][0]+.1,.07)
for i in range(9): put(fx,tk*.5,a('n1',17)+.3+i*.11,.10)
seg('bell',0,1.6,W('n1',17,'one')+.05,.10,o=.6)
for u in(.38,.72,1.06): put(fx,pop(700,.05),K['flash'][0]+.04+u,.14)
for i in range(3): at('paper',W('n1',23,'money')-.10+i*.10,.14)
at('creak',K['closet'][0]+.55,.26); seg('closet',.0,3.6,K['closet'][0]+1.12,.42,o=.9)
at('creak',a('n2',6)+.15,.08)
at('bell',K['shop'][0]+.30,.16); at('creak',K['shop'][0]+.12,.08)
for t in(a('n2',9),a('n2',13),a('n2',15)): at('envelope',t+.2,.10)
for u in(.05,.87,1.67): put(fx,ws,K['wolf'][0]-.05+u,.09); at('paper',K['wolf'][0]+.05+u,.14)
seg('envelope',0,.9,a('n2',18)+.05,.10); seg('envelope',0,.9,a('n2',19)+.05,.10)
t0=W('n3',5,'five')+.1
for k in range(3): put(fx,tk,t0+.05+k*.6,.26)
for i in range(3): put(fx,pop(520+80*i),a('n3',15)+.02+i*.2,.06)
seg('drive',.75,1.5,K['dogs'][0]+.1,.05,i=.15,o=.3)
put(fx,whoosh(1.1,200,1300),K['shop'][0]+.7,.08); seg('envelope',0,.9,K['shop'][0]+1.2,.10)
seg('sew',.7,3.4,K['sew'][0]+.02,.16,o=.3)
seg('envelope',0,.9,W('n4',5,'fold')-.02,.16); seg('envelope',0,.9,W('n4',5,'twice')-.15,.16)
at('thud',W('n4',7,"won't")+.12,.22)
put(fx,whoosh(1.0,200,1500),K['reveal'][0]+.1,.08); seg('bell',0,1.8,K['reveal'][0]+.95,.10,o=.6)
put(fx,rise(1.2,220,620),W('n4',11,'big')-.4,.05); at('thud',a('n4',12)+.05,.42)
at('shelf',K['thrift'][0]+.35,.18); at('creak',K['thrift'][0]+.05,.12)
seg('zip',.25,1.6,K['cap'][0]+.62,.16,o=.15); put(fx,ws,K['cap'][0]+.05,.08); seg('envelope',0,.9,K['cap'][0]+.55,.14)
at('ting',W('n5',18,'nine')+.12,.18); flip(W('n5',18,'nine')+.20,.12)
put(fx,whoosh(.9,900,200),a('n5',21)-.15,.09)
seg('sniff',0,.7,a('n6',4)+.05,.08); 
seg('scrub',.6,2.8,W('n6',5,'old')+.05,.10,o=.4); seg('soup',.0,.6,W('n6',5,'soap')+.1,.07)
seg('sniff',0,.55,a('n6',10)+.3,.12)
for t in(W('n6',12,'asked')+.05,W('n6',12,'asked')+.95): seg('sniff',0,.55,t,.12)
seg('nose',.0,1.9,a('n6',13)+.15,.10,o=.3)
seg('spray',.5,1.4,W('n6',17,'perfume')+.15,.20); at('clunk',T['n6']['s'][17][1]-.15,.18)
at('bell',W('n6',19,'two')+.0,.16)
for u in(.12,.52,.92): at('smack' if u!=.52 else 'glove',K['fight'][0]+.02+u,.36)
seg('bell',0,1.3,K['nod'][0]+.45,.08,o=.5)
put(fx,whoosh(1.3,150,900),W('n6',25,'he',1)-.1,.06)
seg('scoot',5.0,10.5,K['boy'][0]-.25,.20,i=.6,o=.3)
for i in range(3): at('heart',K['boy'][0]+.25+i*.75,.22)
at('spill',K['splash'][0]+.20,.62); seg('soup',0,1.0,K['splash'][0]+.22,.34,o=.4); at('smack',K['splash'][0]+.18,.30)
for u in(1.72,2.15,2.75): seg('drain',.95,1.25,K['splash'][0]+u,.05)
at('clunk',a('n7',4)+.15,.2)
put(fx,rise(.8,420,150),W('n7',5,'gone')-.1,.07); at('clunk',W('n7',6,'stop')+.0,.26)
seg('envelope',0,1.0,K['off'][0]+.05,.22); put(fx,ws,K['off'][0]+.25,.08)
at('creak',a('n7',9)+.15,.08)
k=0
while .30+k*.588<K['walk'][1]-K['walk'][0]: put(fx,step,K['walk'][0]+.02+.29+k*.588-.05,.19 if k%2 else .16); k+=1
for t in(W('n7',11,'four'),W('n7',17,'nine')-.1,W('n8',0,'zero')-.1): flip(t+.05,.2); at('thud',t+.35,.16)
seg('sew',.7,2.0,a('n8',3)+.1,.07); at('ting',W('n8',5,'thirtynine')+.05,.14)
seg('tick',.24,.40,W('n8',12,'picture')+.02,.5); put(fx,pop(1200,.05),W('n8',12,'picture')+.05,.12)
put(fx,whoosh(1.4,150,900),K['outside'][0]+1.0,.06)
at('clunk',K['freeze'][0]+.10,.30); seg('fork',0,.45,K['freeze'][0]+.16,.24); 
for i in range(5): put(fx,pop(560+70*i),W('n8',19,'he')+i*.05,.035)
at('heart',K['every'][0]+.75,.12)
seg('roll',7.3,9.4,K['look'][0]+.65,.22,i=.4,o=.8); seg('sigh',.9,2.4,K['sigh'][0]-.02,.30,o=.3)
put(fx,tk,a('n8',25)+1.0,.40); put(fx,pop(880,.14),a('n8',25)+1.08,.10)
# --- places
amb('party',a('n1',13)-.05,K['slide'][1],.014); amb('stadium',a('n1',20),a('n1',20)+1.6,.004)
amb('rain',a('n5',21)-.2,a('n6',0),.008); amb('shower',a('n6',6)+.05,a('n6',8),.016,fo=.4)
amb('bikes',a('n6',11),a('n6',12),.016,fi=.25,fo=.4)
amb('resto',K['outside'][0]+.9,K['freeze'][0]+.10,.013,fi=1.0,fo=.03); amb('resto',K['really'][0]-.25,a('n8',19)+2.2,.012,fo=1.2)
amb('resto',K['thank'][0]-.5,a('n8',21)-.05,.012); amb('resto',K['cook'][0]-.85,a('n8',23)-.02,.012,fo=.4)
# the sounds step back a little while somebody talks
env=np.abs(vo[:len(fx)]); w_=int(.05*SR); env=np.convolve(env,np.ones(w_)/w_,'same'); duck=1-.25*np.clip(env/.06,0,1)
out=(vo+fx*duck)[:N]
print('len',N/SR,'peak',np.abs(out).max(),'fx rms',np.sqrt((fx**2).mean()),'vo rms',np.sqrt((vo**2).mean()))
(out*.35).astype('<f4').tofile('mix_full.f32')
np.savez('parts.npz',fx=(fx*duck)[:N],vo=vo[:N])
