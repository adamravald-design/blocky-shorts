# the whole sound of the film: python3 mix_full.py -> mix_full.wav (voice, then one sound for every thing that moves)
from flow import *
import tl,wave,json
E=json.load(open('events.json')); K=T['k']; N=int((tl.t+.05)*SR); vo=np.zeros(N+SR,np.float32); fx=np.zeros(N+SR,np.float32)
def put(B,x,t,g=1.):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(B)-i)
    if n>0 and g>0: B[i:i+n]+=x[:n]*g
def nrm(s): return ''.join(c for c in s.lower() if c.isalnum() or c=="'")
def w(n,s,k=0): return [x for x in T[n]['w'] if nrm(x[0])==nrm(s)][k][1]
def a(n,i): return T[n]['s'][i][0]-.06
from ext import extend
P=extend(P,V,SR)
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
mute=[(K[q][0],K[q][1]) for q in('hush','freeze','hall','ok','mem','breath')]+[(K['laugh'][0]-.1,K['laugh'][0]+.9)]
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

card=lambda t,g=.16: flip(t,g)
# --- 1
seg('fork',0,.5,a('n1',2)+1.9,.05); wl(a('n1',2)-.1,.06)

k_=N_('n1',5,'knocking')-.05; seg('rolls',.45,2.6,k_+.30,.30,i=.05,o=.4); seg('rolls',.45,1.6,k_+1.25,.18,i=.1,o=.5)
at('stamp',N_('n1',7,'least')+.16,.20); at('stamp',N_('n1',8,'better')+.16,.20)
# --- 2
at('clunk',K['door'][0]+.02,.16); at('creak',K['door'][0]+.45,.14)
seg('roomlaugh',0,3.2,K['roar'][0]-.02,.34,i=.03,o=1.2); seg('laughgirl',0,1.2,K['roar'][0]+.4,.06,o=.4)
FK=K['fork'][0]+.42; at('fork',FK,.42); seg('fork',0,.5,FK+.23,.16); seg('fork',0,.5,FK+.42,.08); at('ting',FK,.10)
for t in(N_('n2',2,'floor'),N_('n2',3,'sorry')+.3): put(fx,rs,t,.05)
t=N_('n2',4,'hide'); wl(t-.35,.08,.5); at('ting',t+.15,.10)
put(fx,rise(1.9,140,430),N_('n2',6,'blood')+.15,.07)
for i in range(6): at('heart',N_('n2',6,'blood')+.3+i*(.62-.05*i),.10+.01*i)
t=N_('n2',20,'glass'); wl(t-.55,.07,.4); wl(t+.3,.05,.4)
put(fx,whoosh(.7,2000,300),N_('n2',26,'smaller')-.25,.10); at('ting',N_('n2',26,'smaller')+.45,.07)

# --- 3
b=N_('n3',3,'seven')-.15
for i in range(7): seg('fork',0,.3,b+i*.07,.10)
for i in range(7): seg('fork',0,.4,K['count'][0]+.12+.21*i,.15); put(fx,pop(420+45*i,.06),K['count'][0]+.12+.21*i,.05)
wl(K['count'][0]+1.72,.06,.4); at('ting',K['count'][0]+2.1,.15)
for q,g in((0,.10),(1,.06)): at('clunk',a('n3',5)+.02+q*.2,g)
wl(K['arm'][0]+.25,.07,1.3); seg('closet',.5,1.5,K['arm'][0]+.3,.05,o=.4)
seg('soup',0,.8,N_('n3',15,'soup')-.05,.07,o=.3)
# --- 4
at('clunk',a('n4',1)+.2,.0); wl(N_('n4',18,'turn')-.1,.09,.5); at('clunk',N_('n4',18,'turn')+.40,.14)
t=N_('n4',22,'tiny')
for i in range(3): seg('fork',0,.3,t-.3+i*.45,.06)
seg('envelope',0,.9,N_('n4',23,'reading'),.08)
wl(K['spoon'][0]+.1,.05)
# --- 5
def pour(t,d,g): seg('drain',.5,.5+d,t,g,i=.15,o=.25)
pour(a('n5',0)+.05,1.6,.045)
at('creak',N_('n5',12,'door')+.05,.08)
w0=N_('n5',18,'guest') if any(nrm(q[0])=='guest' and T['n5']['s'][18][0]<=q[1]<T['n5']['s'][18][1] for q in T['n5']['w']) else a('n5',18)+1.5
flip(297.50,.20)
seg('rattle',.75,2.7,a('n5',20)+.3,.20,i=.1,o=.3); seg('rattle',.75,2.2,K['tray'][0]+.0,.30,i=.03,o=.15)
at('ting',K['bad'][0]-.3,.05)
wl(K['lean'][0]+.3,.06,.5); seg('fork',0,.5,K['eat'][0]+.05,.20)

# --- 6
seg('bell',0,1.0,a('n6',0),.14,o=.5)
for q in('q1','q2','q3','q4','q5'): at('ting',K[q][0]+.03,.13)
wl(a('n6',5)-.1,.06,.5)
for i in range(4): put(fx,step,a('n6',3)+.2+i*.42,.05)
wl(K['wave'][0]-.4,.05,.5)
seg('bell',0,1.2,a('n6',16),.07,o=.7)
# --- 7 the cake
at('clunk',K['dark'][0]+.02,.34); at('clunk',K['dark'][0]+.34,.24)
for i in range(3): put(fx,whoosh(.9,180,700),a('n7',1)+.1+i*.5,.025)
wl(a('n7',3)+.3,.05,1.0); wl(a('n7',3)+1.4,.05,1.0); wl(K['stop'][0]+.3,.05,.8)
at('thud',K['land'][0]+.02,.42); seg('rattle',1.1,1.9,K['land'][0]+.05,.16,o=.3)
seg('crowd',0,K['freeze'][0]-a('n7',4)-.05,a('n7',4)+.05,.125,i=.15,o=.03)
at('clunk',K['freeze'][0]+.03,.14)
for i in range(4): at('heart',K['freeze'][0]+.25+i*.36,.24)
for i in range(6): at('heart',a('n7',7)+.1+i*.40,.10)
put(fx,rs,N_('n7',24,'bad')-.1,.03)
# --- 8
seg('crowd',5.0,6.9,K['thaw'][0]-.02,.16,i=.05,o=1.1)
for i in range(6): at('heart',a('n8',1)+.9+i*.38,.09)
t=K['laugh'][0]; seg('laugh',.2,1.15,t+.02,.15,i=.02,o=.3); seg('laughgirl',0,.9,t+.72,.09,o=.3); seg('roomlaugh',0,2.6,t+.95,.34,i=.25,o=1.1)
wl(a('n8',6)+.1,.07,.5); at('clunk',a('n8',6)+.52,.10)
seg('rattle',.75,2.0,a('n8',8)+.9,.06,i=.1,o=.4)
t=K['steps'][0]; i=0
while t<a('n8',12)-.1: put(fx,step,t-.05,.20 if t<a('n8',9)-.1 else .10); t+=.62
seg('crowd',0,2.9,K['join'][0]+.05,.06,i=.3,o=.3)
seg('crowd',0,8.0,K['all'][0]-.02,.30,i=.06,o=1.6); seg('crowd',.05,7.0,K['all'][0]+.03,.12,i=.3,o=1.5)
seg('applause',.3,3.4,K['lights'][0]+1.6,.11,i=.5,o=1.4); seg('breath',0,.9,K['lights'][0]+.5,.0)
# --- 10 the cloakroom
at('clunk',K['hall'][0]+.35,.12)
seg('closet',.5,2.4,a('n8',15)+.35,.10,i=.1,o=.5); at('creak',a('n8',15)-.05,.06)
for i in range(6): at('heart',a('n8',17)+.1+i*.46,.10)
flip(K['flip'][0]+.55,.18); at('thud',K['flip'][0]+.75,.14)
wl(K['mem'][0],.05,.3); seg('roomlaugh',0,1.0,K['mem2'][0]+.05,.07,i=.1,o=.4)
seg('closet',1.5,2.4,K['foot'][0]+.1,.06,i=.1,o=.4)
seg('roomlaugh',0,1.5,K['after'][0]+.1,.07,i=.2,o=.8)
seg('sigh',.9,2.3,K['breath'][0]+.05,.15,o=.4)
# --- 11, 12

seg('steps',5.6,7.4,K['street'][0]+.05,.06,i=.1,o=.4); seg('steps',5.6,7.0,K['smile'][0]+.02,.05,i=.1,o=.4)
seg('paper',0,1.2,K['paper'][0]+.35,.16,i=.02,o=.3); at('ting',K['paper'][0]+1.05,.14)
at('clunk',K['pan'][0]+.25,.15); at('ting',K['pan'][0]+.27,.10)
put(fx,tk,622.60,.30); at('ting',K['tail'][0]+.15,.10); at('clunk',K['tail'][0]+.12,.07)
seg('bell',0,1.0,K['lift'][0]+.95,.05,o=.6); seg('sigh',.9,2.0,K['down'][0]+.05,.09,o=.4); seg('closet',.5,1.6,K['coats'][0]+.1,.05,i=.1,o=.4)
for i in range(3): at('heart',K['both'][0]+.3+i*.72,.13)
# --- places
amb('resto',0,a('n1',3)-.05,.011,fi=.1,fo=.4)
amb('resto',a('n1',13),K['hush'][0]+.03,.012,fi=.4,fo=.06); amb('resto',K['roar'][0]+1.0,a('n2',2)-.05,.012,fi=.8,fo=.4)
amb('resto',a('n3',0),K['self'][1],.010); amb('resto',a('n3',6),a('n3',10)-.1,.011); amb('resto',a('n3',14),a('n4',0)-.1,.010)
amb('resto',a('n4',21),a('n4',28)-.1,.011); amb('resto',a('n5',19),K['down'][0],.011)
amb('shower',a('n6',14)-.1,a('n6',15)-.05,.006)
amb('resto',K['dark'][0]-.05,K['dark'][0]+.35,.011,fi=.04,fo=.1)
amb('resto',K['laugh'][1]-.3,K['steps'][0]-.1,.010,fi=.5,fo=.8); amb('resto',K['lights'][0]+1.5,K['hall'][0]+.6,.011,fi=.8,fo=.4)
amb('party',a('n8',15),K['mem'][0],.0035,fi=.5,fo=.1); amb('party',K['joke'][0],a('n9',0)-.1,.0035,fi=.3,fo=.5)
amb('rain',K['street'][0]-.05,K['paper'][0]-.02,.008,fi=.3,fo=.2); amb('rain',K['friday'][0],K['friday'][1],.008,fi=.1,fo=.3)
# a few voice hits are far over the rest (a hard 'm' at 88.6): turn those down smoothly
q=int(.005*SR); m=len(vo)//q; pk=np.abs(vo[:m*q]).reshape(m,q).max(1); pk=np.array([pk[max(0,i-3):i+4].max() for i in range(m)]); g=np.minimum(1,1.15/np.maximum(pk,1e-6)); g=np.convolve(np.pad(g,3,'edge'),np.ones(7)/7,'valid'); vo[:m*q]*=np.interp(np.arange(m*q),np.arange(m)*q+q/2,g).astype(np.float32)
# the sounds step back a little while somebody talks
env=np.abs(vo[:len(fx)]); w_=int(.05*SR); env=np.convolve(env,np.ones(w_)/w_,'same'); duck=1-.25*np.clip(env/.06,0,1)
out=(vo+fx*duck)[:N]
print('len',N/SR,'peak',np.abs(out).max(),'fx rms',np.sqrt((fx**2).mean()),'vo rms',np.sqrt((vo**2).mean()))
(out*.35).astype('<f4').tofile('mix_full.f32')
np.savez('parts.npz',fx=(fx*duck)[:N],vo=vo[:N])
