import json,sys,subprocess
S=json.load(open('events.json'))['shots']+[533.15]
fr=[]
for t in map(float,sys.argv[1:]):
    i=max(k for k in range(len(S)-1) if S[k]<=t); a=int(S[i]*30)-1; b=int(S[i+1]*30)+2; fr+=range(a,b); print(i,a,b)
fr=sorted(set(f for f in fr if 1428<=f<15995)); print(len(fr)); n=4
ps=[subprocess.Popen(['node','film3.js','0','1','full',','.join(map(str,fr[k::n]))]) for k in range(n)]
[p.wait() for p in ps]
