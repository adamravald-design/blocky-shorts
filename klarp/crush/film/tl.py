# the whole film's voice timeline: tl.py -> time_full.json, voice pieces for mix_full.py
import subprocess,json,re,numpy as np
SR=48000
def loadf(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def rms(x):
    e=np.array([np.sqrt((x[i:i+2400]**2).mean()) for i in range(0,len(x)-2400,2400)]); return np.sqrt((e[e>e.max()*.15]**2).mean())
def cut(x,a,b,f=.012):
    y=x[max(0,int(a*SR)):int(b*SR)].copy(); n=int(f*SR); y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n); return y
O=json.load(open('time.json')); TR=json.load(open('tr.json'))
F={n:'v/%s.mp3'%n for n in('n1','n2','n3','n4','n5','n6','k','g')}
V={n:loadf(p) for n,p in F.items()}
for n in V: V[n]*=.125/rms(V[n])
V['girl']=loadf('a/girl.mp3'); V['girl']*=.125/rms(V['girl'])
WD={}
for n in F:
    WD[n]=[[x['text'],x['start'],x['end']] for x in TR[n]['words'] if x['type']=='word']
    # words that stand inside a [stage direction] are not spoken
    out=[];inb=False
    for w in WD[n]:
        if w[0].startswith('['): inb=True
        if not inb: out.append(w)
        if inb and w[0].endswith(']'): inb=False
    WD[n]=out
SE={}
for n in F:
    L=[];a=0
    for i,w in enumerate(WD[n]):
        if re.search(r'[.?!:]"?$',w[0]): L.append([a,i]); a=i+1
    if a<len(WD[n]): L.append([a,len(WD[n])-1])
    SE[n]=L
P=[];WT={n:{} for n in F};KT={}; t=O['total']-.95; CAP=.33
def nar(n,i,j,gap,before={}):
    """sentences i..j of a narrator file; silences longer than CAP are shortened, `before` sets the silence before a sentence"""
    global t
    ws=WD[n]; a=SE[n][i][0]; b=SE[n][j][1]; t+=gap; first={SE[n][q][0]:before[q] for q in before}
    s=max(0,ws[a][1]-.06, (ws[a-1][2]+ws[a][1])/2 if a else 0); base=t-(ws[a][1]-s); q=a
    for x in range(a,b+1):
        if x>a:
            g=ws[x][1]-ws[x-1][2]; want=first.get(x,min(g,CAP))
            if abs(g-want)>.02 and g>.1:
                k=min(g*.5,max(.09,want*.5)); e=ws[x-1][2]+min(k,.16); P.append((base,n,s,e)); s2=ws[x][1]-min(g*.4,.08)
                nb=base+(ws[x-1][2]-s)+want-(ws[x][1]-s2); s=s2; base=nb
        WT[n][x]=[ws[x][0],round(base+ws[x][1]-s,3),round(base+ws[x][2]-s,3)]
    nxt=ws[b+1][1] if b+1<len(ws) else ws[b][2]+.3
    e=min(ws[b][2]+.16,(ws[b][2]+nxt)/2); P.append((base,n,s,e)); t=base+ws[b][2]-s
def say(key,n,a,b,gap,g=1.):
    global t
    t+=gap; P.append((t-.03,n,a-.03,b+.10,g)); KT[key]=[round(t,3),round(t+b-a,3)]; t+=b-a
def rest(key,d):
    global t
    KT[key]=[round(t,3),round(t+d,3)]; t+=d
if __name__=='__main__':
    for n in F: print(n,' | '.join('%d %s'%(i,' '.join(w[0] for w in WD[n][a:b+1])[:34]) for i,(a,b) in enumerate(SE[n])))
