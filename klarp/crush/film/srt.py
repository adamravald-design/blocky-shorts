import json
O=json.load(open('time.json'));T=json.load(open('time_full.json'));K=T['k'];C=[]
def line(t,s):  # one sentence, split in readable pieces by length
    w=s.split();out=[];c=''
    for x in w:
        if len(c)+len(x)>62: out.append(c);c=''
        c=(c+' '+x).strip()
    out.append(c);n=sum(map(len,out));a=t[0]
    for p in out: d=(t[1]-t[0])*len(p)/n; C.append((a,a+d,p)); a+=d
for k,s in dict(walks='Your crush walks up to you and says:',hike='“I went hiking this weekend!”',five='You have five seconds.',say='What do you say?',got='Got it?',hold='Hold on to that answer, or write it in the comments before you hear the rest.',
 almost='Almost everything you could have said falls into one of three groups.',kills='One kills the conversation.',steals='One steals it.',likes='And one makes people like you more.',end='At the end, I’ll tell you which one you picked.',this='This is Klarp.',
 talk='Klarp can talk to his friends for four hours about nothing.',put='But put her in front of him,',happens='and this happens.',smell='“Hey! You smell... like a person.”',what='“...What?”').items(): line(O[k],s)
for n in('n1','n2','n3','n4','n5','n6'):
    cur=[]
    for w in T[n]['w']:
        if not w[0]: continue
        if cur and (len(' '.join(x[0] for x in cur))+len(w[0])>60 or cur[-1][0].rstrip('"”')[-1] in '.?!' or w[1]-cur[-1][2]>.6):
            C.append((cur[0][1],cur[-1][2],' '.join(x[0] for x in cur)));cur=[]
        cur.append(w)
    C.append((cur[0][1],cur[-1][2],' '.join(x[0] for x in cur)))
for k,s in dict(ex1='“I’m excited.”',ex2='“I’M EXCITED!”',q1='“This line is insane. What are you getting?”',q2='“I understood maybe half of that. Did you get the last part?”',q3='“I know exactly two people here. How do you know them?”',lat='“Oh, just a latte. I was up way too late.”',cool='“Cool.”',
 pets='“So... do you have any pets?”',lat2='“I was up way too late.”',late='“Up late doing something fun, or something terrible?”',shelf='“I was up late too. I lost a fight with a shelf from the internet.”',wait='“Wait, you never told me why you were up so late.”',
 came='“That came out so much worse than it sounded in my head.”',cof='“I liked talking to you. Want to get a coffee this week?”',wor='“No worries. It was nice talking to you.”',hike='“I went hiking this weekend!”',q4='“This line is insane. What are you getting?”',lat3='“A latte. I was up way too late.”').items(): line(K[k],s)
C.sort(); f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000); out=[]
for i,(a,b,s) in enumerate(C):
    nx=C[i+1][0] if i+1<len(C) else 533; b=min(max(b+.25,a+.8),nx-.02); out.append('%d\n%s --> %s\n%s\n'%(i+1,f(a),f(b),s))
open('klarp_subtitles.srt','w').write('\n'.join(out)); print(len(C)); print('\n'.join(out)[2200:4200])
