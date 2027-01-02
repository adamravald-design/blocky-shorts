# correct subtitles for the film: python3 srt.py -> klarp_comfortable_subtitles.srt
import json
T=json.load(open('time_full.json'));K=T['k'];C=[]
for n in('n1','n2','n3','n4','n5','n6','n7','n8','n9'):
    cur=[]
    W=[w for w in T[n]['w'] if w[0]]
    for i,w in enumerate(W):
        r=''   # what is left of this sentence: a last lonely word stays on the line
        for x in W[i:]:
            r+=' '+x[0]
            if x[0].rstrip('"”')[-1] in '.?!:': break
        if cur and (len(' '.join(x[0] for x in cur))+(len(r) if len(r)<16 else len(w[0]))>(78 if len(r)<16 else 60) or cur[-1][0].rstrip('"”')[-1] in '.?!:' or w[1]-cur[-1][2]>.6):
            C.append((cur[0][1],cur[-1][2],' '.join(x[0] for x in cur).replace("'",'’')));cur=[]
        cur.append(w)
    C.append((cur[0][1],cur[-1][2],' '.join(x[0] for x in cur).replace("'",'’')))
for k,W in T['kw'].items():   # what the characters say: same rule, a new line at a full stop or after 60 letters
    cur=[];P=[]
    for w in W:
        if cur and ((cur[-1][0][-1] in '.?!' and sum(len(x[0]) for x in cur)>24) or sum(len(x[0])+1 for x in cur)+len(w[0])>60): P.append(cur);cur=[]
        cur.append(w)
    P.append(cur); e=K[k][1]
    for n,c in enumerate(P):
        x=' '.join(q[0] for q in c).replace("'",'’'); C.append((c[0][1],P[n+1][0][1]-.05 if n+1<len(P) else e,('“' if n==0 else '')+x+('”' if n==len(P)-1 else '')))
C.sort(); f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000); out=[]
for i,(a,b,s) in enumerate(C):
    nx=C[i+1][0] if i+1<len(C) else T['total']; b=min(max(b+.25,a+.8),nx-.02); out.append('%d\n%s --> %s\n%s\n'%(i+1,f(a),f(b),s))
open('klarp_comfortable_subtitles.srt','w').write('\n'.join(out))
if __name__=='__main__': print(len(C),min(C[i+1][0]-C[i][0] for i in range(len(C)-1))); print([c[2] for c in C if len(c[2])<9])
