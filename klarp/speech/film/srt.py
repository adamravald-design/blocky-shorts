# correct subtitles for the film: python3 srt.py -> klarp_speech_subtitles.srt
import json
T=json.load(open('time_full.json'));K=T['k'];C=[]
for n in('n1','n2','n3','n4','n5','n6','n7'):
    cur=[]
    W=[w for w in T[n]['w'] if w[0]]
    for i,w in enumerate(W):
        r=''   # what is left of this sentence: a last lonely word stays on the line
        for x in W[i:]:
            r+=' '+x[0]
            if x[0].rstrip('"”')[-1] in '.?!:': break
        if cur and (len(' '.join(x[0] for x in cur))+(len(r) if len(r)<16 else len(w[0]))>(78 if len(r)<16 else 60) or cur[-1][0].rstrip('"”')[-1] in '.?!:' or w[1]-cur[-1][2]>.6):
            C.append((cur[0][1],cur[-1][2],' '.join(x[0] for x in cur)));cur=[]
        cur.append(w)
    C.append((cur[0][1],cur[-1][2],' '.join(x[0] for x in cur)))
for k,s in dict(but='But that’s my speech!',dry='Three in the morning! Rain! My car is...',whis='Three in the morning. Rain. My car is dead.',ath='And then?',mic1='Three in the morning. Rain. My car is dead.',
 more='I had more. But I forgot it.',thx='So... thank you for coming that night, man.|I never said that.',toast='To the man in the slippers!',hey='Hey. I liked your speech.',smell='Thanks! You smell...').items():
    p=s.split('|'); a,b=K[k]
    if len(p)==2: m=T['kw'][k][8][1]; C+=[(a,m-.05,'“'+p[0]+'”'),(m,b,'“'+p[1]+'”')]
    else: C.append((a,b,'“'+s+'”'))
C.sort(); f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000); out=[]
for i,(a,b,s) in enumerate(C):
    nx=C[i+1][0] if i+1<len(C) else T['total']; b=min(max(b+.25,a+.8),nx-.02); out.append('%d\n%s --> %s\n%s\n'%(i+1,f(a),f(b),s))
open('klarp_speech_subtitles.srt','w').write('\n'.join(out))
if __name__=='__main__': print(len(C),min(C[i+1][0]-C[i][0] for i in range(len(C)-1))); print([c[2] for c in C if len(c[2])<9])
