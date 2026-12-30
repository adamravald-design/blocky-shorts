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
# opening as approved, then the voices
op=np.load('mix_open.npy').astype(np.float32); put(vo,op,0)
for p in P:
    t0,n,s,e=p[:4]; g=(p[4] if len(p)>4 else 1.)*(.92 if n=='k' else 1.); put(vo,cut(V[n],s,e),t0,g)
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
S={}
for n in('thud','grab','paper','clunk','bagpop','brake','drive','bounce','smack','stamp','heart','bark','shelf','glove','envelope','laugh2','cafe','party','train','rain','stadium','tick'):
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
sh=E['shots']; end=sh[1:]+[tl.t]
def shot(t): return max(i for i,s in enumerate(sh) if s<=t+1e-3)
q0,q1=K['quiet']; b0,b1=K['black']; f0=K['floor'][0]
mute=[(q0-.05,q1),(K['stare'][0],K['stare'][1]),(K['stare2'][0],K['stare2'][1]),(b0-.1,b1+.05),(K['mouth'][0]+.2,K['mouth'][1])]
ok=lambda t:not any(x<=t<y for x,y in mute)
OWN={'OW.','SHIRT.','FULL BRAKES','JUST TURN','4','“pets?”','INTERVIEW'}
last=-9; nl=0
for t,k,s,z,c,i in E['ev']:
    s=s.strip()
    if not ok(t) or s in OWN or s.rstrip('%').strip().isdigit() or s.endswith(' s') : continue
    if k in('tx','big') and t-last<.10 and k!='tick': continue   # two lines of one text = one sound
    if k=='tx': put(fx,pop(430+(hash(s[:3])*0+len(s)*37)%240),t-.01,.055+.05*min(1,(z or 60)/200))
    elif k=='big': at('thud',t+.05,.17)
    elif k=='bub': put(fx,pop(500 if (c!='R' and c!='r') else 620),t,.10)
    elif k=='lab': put(fx,pop(380,.09),t,.11)
    elif k in('tick','heart'): put(fx,pop(780,.10),t,.07)
    elif k=='chip': put(fx,pop(900,.05),t,.05)
    elif k=='bar': put(fx,rs,t,.07)
    elif k=='comment': put(fx,ws,t-.05,.08)
    if k in('tx','big'): last=t
# red lines that cross something out
for t in [T['open']+.02, w('n1','broken')+.35,w('n1','clever')+.2-.04,w('n1','clever')+.4-.04,w('n4','problem')-.09,w('n4','head')-.04,w('n4','signs')+.16,w('n4','try')+.06,w('n4','speech')+.26]:
    put(fx,sc[nl%3],t,.13); nl+=1
# a new place: a soft whoosh when the camera or a figure moves in (not on every cut)
for i in range(len(sh)):
    if ok(sh[i]) and i%2==0 and end[i]-sh[i]>1.6 and i not in(shot(q0-.3),): put(fx,wh[i%4],sh[i]-.10,.035)
# --- things that happen
ttl=lambda n,i:at('thud',a(n,i)+.08,.10)
ttl('n1',10); ttl('n2',0); ttl('n2',22); ttl('n4',1)
at('clunk',w('n1','off')-.04,.42)
at('thud',a('n1',25)+.10,.26)
i=shot(w('n1','embarrassing')); put(fx,whoosh(.7,250,1800),w('n1','embarrassing')-.6,.07); put(fx,whoosh(.9,250,1500),w('n1','walk')-.15,.06)
at('bagpop',a('n2',3)+.03,.34)
at('brake',w('n2','slamming')+.05,.22); put(fx,S['drive'],w('n2','turning')-.1,.20)
for x in(('n1',26,'n2',2),('n2',10,'n2',13)):  # hearts beat with the picture (.72 s)
    t0,t1=a(x[0],x[1]),a(x[2],x[3]); k=int(np.ceil(t0/.72))
    h=S['heart']
    while k*.72<t1-.3: put(fx,h,k*.72+.04-H['heart'],.20); k+=1
for p,q in(('sc',0),): pass
q=w('n2','ball')-.04-.02-.35
for dt,g in((.35,.36),(.80,.20),(1.08,.10)): at('bounce',q+dt,g)
t0=a('n2',25); k=0
while t0+k/.72<w('n2','nobody')-.15: put(fx,ws,t0+k/.72+.02,.05); (k and put(fx,pop(240,.06),t0+k/.72,.09)); k+=1
at('smack',w('n2','face')-.02,.42); put(fx,ws,w('n2','face')-.34,.09)
put(fx,ws,w('n2','easy',1)-.1,.08)
for dt,g in((0,.24),(.34,.12),(.56,.05)): at('bounce',w('n2','easy',1)-.14+1.1+dt,g)
s0=w('n3','drops')+.05-.04; put(fx,whoosh(.5,700,200),s0,.10)
fall=f0+.05; s=.36; d=.42; at('bounce',fall+s,.40)
for g in(.22,.12,.06): s+=d; d*=.68; at('bounce',fall+s,g)
put(fx,ws,w('n3','pull')-.05,.12)
put(fx,whoosh(.5,300,2000),w('n3','ones')-.05,.07)
for i in range(3): put(fx,pop(700+90*i),w('n3','liked')+.05+i*.12,.05)
Q=[x[1]-.04 for x in T['n3']['w'] if nrm(x[0])=='question' and x[1]-.04>a('n3',13)-.2][:3]
for t in Q: put(fx,pop(560),t,.10)
put(fx,ws,w('n3','give')-.12,.07); at('stamp',w('n3','police')+.04,.36)
at('shelf',K['shelf'][0]+1.48+.10,.36)
for i,x in enumerate(('ask','listen','give')*2): 
    L=[y[1]-.04 for y in T['n3']['w'] if nrm(y[0])==x and a('n3',17)-.1<y[1]-.04<a('n3',19)]
    if len(L)>i//3: put(fx,pop(420+80*(i%3)),L[i//3],.08)
# the real silence: only a far clock
k=0
while q0+.45+k*1.0<q1-.15: put(fx,tk,q0+.45+k*1.0,.10); k+=1
x=S['laugh2'][int(.45*SR):].copy(); x[:2400]*=np.linspace(0,1,2400); put(fx,x,K['ha'][0]-.10,.30)
put(fx,ws,w('n4','older')-.35,.08)
put(fx,rise(1.1,220,700),w('n4','thirtysix')-.05,.06)
put(fx,whoosh(.8,250,1600),w('n5','only')+.2,.08)
for i in range(3):
    for dt,g in((.0,.20),(.30,.12)): at('bounce',w('n5','three')-.05+i*.2+dt+.2,g)
at('bark',[x[1] for x in T['n5']['w'] if nrm(x[0])=='dog'][-1]+.10,.16)
for i in range(3): put(fx,pop(460+40*i),a('n5',18)+.4+i*.35,.07)
at('thud',w('n5','fourth')+.02,.16)
at('envelope',a('n6',0)+.12,.30)
at('thud',w('n6','wall')-.05,.24); at('grab',w('n6','thief')-.02,.30); at('glove',w('n6','catcher')-.02,.40)
put(fx,whoosh(1.2,150,900),K['mouth'][0]+.1,.05)
for i in range(13): put(fx,tk*.5,w('n6','comments')-.59+i*.069,.09)
put(fx,pop(900,.05),w('n6','comments')+.45,.09)
put(fx,whoosh(.5,300,2200),a('n6',23)-.1,.07)
put(fx,tk,w('n6','subscribe')-.09+1.0,.40); put(fx,pop(880,.14),w('n6','subscribe')-.09+1.08,.10); put(fx,pop(500),w('n6','subscribe')-.09,.09)
# --- places
def A(n,i,j,g,**k): amb(n,sh[i],end[j],g,**k)
def I(t): return shot(t+.02)
A('cafe',I(a('n2',30)),I(a('n2',30)),.012); A('party',I(a('n2',32)),I(a('n2',32)),.013)
A('cafe',I(K['ha'][0]),I(K['ha'][0]),.010); A('rain',I(a('n5',0)),I(a('n5',1)),.016)
A('stadium',I(a('n5',6)),I(a('n5',6)),.016,fi=1.2); A('train',I(a('n5',8)),I(a('n5',9)),.014); A('train',I(a('n5',12)),I(a('n5',12)),.014)
j=I(e_:=T['n6']['s'][18][1]+.40); amb('cafe',sh[j],b0-.02,.012,fo=.03)
fx[:int((T['open']-.1)*SR)]=0
# the sounds step back a little while somebody talks
env=np.abs(vo[:len(fx)]); w_=int(.05*SR); env=np.convolve(env,np.ones(w_)/w_,'same'); duck=1-.25*np.clip(env/.06,0,1)
out=(vo+fx*duck)[:N]
print('len',N/SR,'peak',np.abs(out).max(),'fx rms',np.sqrt((fx**2).mean()),'vo rms',np.sqrt((vo**2).mean()))
(out*.35).astype('<f4').tofile('mix_full.f32')
np.savez('parts.npz',fx=(fx*duck)[:N],vo=vo[:N])
