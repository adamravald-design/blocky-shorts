"""What is written on the pictures of "How High Is The Sky?": the running height at the top, the measuring line from the ground up to his shoes, and on rough versions (DRAFT=1) a DRAFT stamp. finish_film.py calls draw(picture, number)."""
import os, runpy
from PIL import ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else 'projects/sky'; O_=runpy.run_path(HERE+'/../deep/overlay.py',init_globals=dict(FONT=FONT)); put,lines=O_['put'],O_['lines']; W_=runpy.run_path(HERE+'/way.py'); height,hip,seen,U=[W_[k] for k in('height','hip','seen','U')]
RX=.070; MARKS=[(828,'828 m')]; TIP=(23000.,15500.,8849*U)
KM=1000.; _A=[(269,8560),(286,8700),(298,8849),(322,8990),(362,9600),(394,11000),(424,11300),(527,11300),(539,19000),(649,19000),(661,41000),(730,41000),(744,1e5),(829,1e5),(842,4e5),(958,4e5),(985,2.5e6),(1040,1.9e8),(1062,3.844e8),(1386,3.844e8),(1392,3.0e8),(1398,2.0e7),(1404,3000),(1410,300),(1414,20),(1415,1)]; _alt=W_['curve']([(a,b) for a,b in _A],True)
STOPS=(112,298,424,539,661,744,842,1062)
def alt(n): return height(n) if n<269 else _alt(n)
def say(m):                                                                        # metres first, then kilometres
    if m<9999.5: return f'{round(m):,} m'
    k=m/1000; return f'{k:.1f} km' if k<18.95 else f'{round(k):,} km' if k<1e4 else f'{round(k/100)*100:,} km'
def ruler(im,n,a):
    W,H=im.size; k=W/1080; X=RX*W; D=height(n); h=hip(n); y=lambda m:seen((h[0],h[1],m*U),n)[1]*H; y0,yk=y(0),y(D); L=[(X,yk,X,min(y0,H+20),7*k,1),(X-26*k,yk,X+26*k,yk,9*k,1)]
    if y0<H: L.append((X-20*k,y0,X+20*k,y0,7*k,1))
    px=(min(y0,3*H)-yk)/D
    for st in(10,50,100,500,1000,5000):
        v=min(1,max(0,(st*px-13*k)/(22*k))); b=min(1,max(0,(st*px-70*k)/(90*k)))
        if v>0: L+=[(X,y(i*st),X+(13+11*b)*k,y(i*st),(3+2*b)*k,v) for i in range(1,int(D/st)+1) if y(i*st)<H+20]
    T=[(m,s) for m,s in MARKS if m<=D*1.0005]; sz=min(1,max(.52,(y0-y(828))/(300*k))); L+=[(X-13*k,y(m),X+34*k*sz,y(m),6*k*sz,1) for m,_ in T]; lines(im,L,a); [put(im,s,X+42*k*sz,y(m)-(8*k if sz<1 else 0),round(46*k*sz),a*min(1,(n-111)/6),anchor='lm') for m,s in T]
    if n>=247: q=seen(TIP,n); b=min(1,(n-246)/7); put(im,'8,849 m',min(q[0]*W,W-150*k),q[1]*H-44*k,round(58*k),a*b)
def draw(im,n):
    W,H=im.size; k=W/1080
    if 96<=n<269: ruler(im,n,min(1,(n-95)/10))
    v=min(1,(n-9)/5) if n<1096 else max(0,1-(n-1096)/12) if n<1386 else min(1,(n-1385)/4)*max(0,min(1,(1417-n)/5))
    if n>=10 and v>0: g=max([max(0,1-(n-s)/8) if n>=s else 0 for s in STOPS]); put(im,say(alt(n)),W/2,H*.115,round((112+26*g)*k),v,(255,255-int(40*g),255-int(150*g)))
    if os.environ.get('DRAFT'): put(im,'DRAFT',W*.13,H*.030,round(40*k),.85,(255,90,80))
    return im
