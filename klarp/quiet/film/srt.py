# correct subtitles for the film: python3 srt.py -> klarp_quiet_subtitles.srt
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
            C.append((cur[0][1],cur[-1][2],' '.join(x[0] for x in cur)));cur=[]
        cur.append(w)
    C.append((cur[0][1],cur[-1][2],' '.join(x[0] for x in cur)))
for k,s in {'half': 'I ran a half marathon. Top ten. Barely trained.', 'stroll': 'I ran for two hours, and a lady with a stroller passed me. Twice.', 'boat': 'So, I have a boat!', 'what': 'So, what do you do?', 'ware': 'I work in a warehouse.', 'ducks': 'Last week, we lost four hundred rubber ducks.', 'meet': 'How did you two meet?', 'smell': 'I told her she smelled.', 'true': 'It’s true.', 'dog': 'So yesterday, my dog got into the...', 'like': 'That’s like my boat!', 'did': 'Wait. Maya. What did the dog do?', 'cake': 'He ate my sister’s wedding cake. The whole thing!', 'bike': 'So... I have a bicycle.', 'so7': 'So, my boat...', 'loud': 'So! My boat!', 'why': 'Rick. Why a boat?', 'dads': 'It was my dad’s.', 'flt': 'It doesn’t even float.', 'love': 'My friends love you.', 'twelve': 'I’ve said, like, twelve things.', 'all': 'They remember all twelve.', 'still': 'You still haven’t cooked for me.', 'fri': 'Friday!', 'eight': 'You said that eight weeks ago.'}.items():
    a,b=K[k]; C.append((a,b,'“'+s+'”'))
C.sort(); f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000); out=[]
for i,(a,b,s) in enumerate(C):
    nx=C[i+1][0] if i+1<len(C) else T['total']; b=min(max(b+.25,a+.8),nx-.02); out.append('%d\n%s --> %s\n%s\n'%(i+1,f(a),f(b),s))
open('klarp_quiet_subtitles.srt','w').write('\n'.join(out))
if __name__=='__main__': print(len(C),min(C[i+1][0]-C[i][0] for i in range(len(C)-1))); print([c[2] for c in C if len(c[2])<9])
