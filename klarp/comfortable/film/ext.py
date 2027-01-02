# gives every voice piece its whole first and last sound: the word times from the speech model often start a little late
import numpy as np
def extend(P,V,SR,log=True):
    P=sorted([list(p) for p in P],key=lambda p:p[0]); h=int(.005*SR); nb=ne=0; R={}
    for n in V:
        x=V[n]; m=len(x)//h; r=np.sqrt((x[:m*h].reshape(m,h)**2).mean(1)); R[n]=np.convolve(r,np.ones(3)/3,'same')
    for i,p in enumerate(P):
        t0,n,s,e=p[:4]; r=R[n]; pk=np.percentile(r[int(s*SR/h):int(e*SR/h)+1],90); th=.07*pk
        room=t0-(P[i-1][0]+P[i-1][3]-P[i-1][2]) if i else t0
        src=min([s-q[3] for q in P if q[1]==n and q[3]<=s+1e-6] or [9])   # never sound that is used already
        lim=max(0,min(.34,room-.01,src)); k=int(s*SR/h); a=k
        while a>0 and k-a<lim*SR/h and r[a]>th: a-=1
        d=(k-a)*h/SR
        if n=='w' and abs(s-2.81)<.01: d=.37   # 'Start': the s stands alone before the t
        if d>.012: p[0]-=d; p[2]-=d; nb+=1; log and d>.05 and print('start %7.2f +%.2f'%(t0,d),end=' ')
    for i,p in enumerate(P):
        t0,n,s,e=p[:4]; r=R[n]; pk=np.percentile(r[int(s*SR/h):int(e*SR/h)+1],90); th=.05*pk
        room=(P[i+1][0] if i+1<len(P) else 1e9)-(t0+e-s); src=min([max(0,q[2]-e-.02) for q in P if q[1]==n and q[2]>s+.05] or [9])
        lim=max(0,min(.30,room-.01,src)); k=int(e*SR/h); b=k
        while b<len(r)-1 and b-k<lim*SR/h and r[b]>th: b+=1
        d=(b-k)*h/SR
        if d>.012: p[3]+=d; ne+=1; log and d>.05 and print('end %7.2f +%.2f'%(t0+e-s,d),end=' ')
    print('\nlonger starts',nb,'longer ends',ne,'of',len(P)); return P
