"""What is written on the pictures of "How High Is The Sky?": the running height at the top, the measuring line from the ground up to his shoes, and on rough versions (DRAFT=1) a DRAFT stamp. finish_film.py calls draw(picture, number)."""
import os, runpy
from PIL import ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else 'projects/sky'; O_=runpy.run_path(HERE+'/../deep/overlay.py',init_globals=dict(FONT=FONT)); put,lines=O_['put'],O_['lines']; W_=runpy.run_path(HERE+'/way.py'); height,hip,seen,U=[W_[k] for k in('height','hip','seen','U')]
RX=.070; STOPS=(112,); MARKS=[(828,'828 m')]
def ruler(im,n,a):
    W,H=im.size; k=W/1080; X=RX*W; D=height(n); h=hip(n); y=lambda m:seen((h[0],h[1],m*U),n)[1]*H; y0,yk=y(0),y(D); L=[(X,yk,X,min(y0,H+20),7*k,1),(X-26*k,yk,X+26*k,yk,9*k,1)]
    if y0<H: L.append((X-20*k,y0,X+20*k,y0,7*k,1))
    px=(min(y0,3*H)-yk)/D
    for st in(10,50,100,500):
        v=min(1,max(0,(st*px-13*k)/(22*k))); b=min(1,max(0,(st*px-70*k)/(90*k)))
        if v>0: L+=[(X,y(i*st),X+(13+11*b)*k,y(i*st),(3+2*b)*k,v) for i in range(1,int(D/st)+1) if y(i*st)<H+20]
    T=[(m,s) for m,s in MARKS if m<=D*1.0005]; L+=[(X-13*k,y(m),X+34*k,y(m),6*k,1) for m,_ in T]; lines(im,L,a); [put(im,s,X+42*k,y(m)+(0 if D>m*1.02 else 0),round(46*k),a*min(1,(n-111)/6),anchor='lm') for m,s in T]
def draw(im,n):
    W,H=im.size; k=W/1080
    if n>=96: ruler(im,n,min(1,(n-95)/10))
    if n>=10: g=max([max(0,1-(n-s)/8) if n>=s else 0 for s in STOPS]); put(im,f'{round(height(n)):,} m',W/2,H*.115,round((112+26*g)*k),min(1,(n-9)/5),(255,255-int(40*g),255-int(150*g)))
    if os.environ.get('DRAFT'): put(im,'DRAFT',W*.13,H*.030,round(40*k),.85,(255,90,80))
    return im
