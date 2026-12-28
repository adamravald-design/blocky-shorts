"""What is written on the pictures of "How Deep Can You Go?": the running depth at the top, the measuring line from the surface down to him with every mark he has passed (they get smaller and move up while the picture zooms out), the "2 km" under Everest and, on rough versions (DRAFT=1), a DRAFT stamp. finish_film.py calls draw(picture, number)."""
import math, os, runpy
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else 'projects/deep'; D_=runpy.run_path(HERE+'/depth.py'); depth,ypos,line,surf,RX,MARKS,KEYS,STOPS=[D_[k] for k in('depth','ypos','line','surf','RX','MARKS','KEYS','STOPS')]; scale,size=D_['scale'],D_['size']; _F={}
def font(z): return _F.setdefault(z,ImageFont.truetype(FONT,z))
def put(im,s,x,y,z,a=1.0,fill=(255,255,255),anchor='mm'):
    if a<=.02 or z<9: return
    L=Image.new('RGBA',im.size); d=ImageDraw.Draw(L); o=max(2,round(z*.075)); d.text((x+o*.5,y+o*.6),s,font=font(z),fill=(0,0,0,255),stroke_width=o,stroke_fill=(0,0,0,255),anchor=anchor); d.text((x,y),s,font=font(z),fill=fill+(255,),stroke_width=o,stroke_fill=(0,0,0,255),anchor=anchor); b=L.getbbox(); q=L.crop(b); q.putalpha(q.getchannel('A').point(lambda v:round(v*a))); im.paste(q,b[:2],q)
def lines(im,L,a):                                                                 # smooth lines with a dark edge: (x0,y0,x1,y1,thickness,strength)
    if a<=.02 or not L: return im
    S=3; x0=int(min(min(q[0],q[2]) for q in L)-12); y0=int(min(min(q[1],q[3]) for q in L)-12); x1=int(max(max(q[0],q[2]) for q in L)+12); y1=int(max(max(q[1],q[3]) for q in L)+12); M=[Image.new('L',((x1-x0)*S,(y1-y0)*S),0) for _ in(0,1)]
    for m,ex in zip(M,(2.5,0)):
        d=ImageDraw.Draw(m)
        for ax,ay,bx,by,t,k in sorted(L,key=lambda q:q[5]): h=t/2+ex*im.width/1080; e=h if ex else 0; d.rectangle([(min(ax,bx)-x0-(h if ax==bx else e))*S,(min(ay,by)-y0-(h if ay==by else e))*S,(max(ax,bx)-x0+(h if ax==bx else e))*S,(max(ay,by)-y0+(h if ay==by else e))*S],fill=round(255*k*(.75 if ex else 1)))
    M=[m.resize((x1-x0,y1-y0),Image.LANCZOS).point(lambda v:round(v*a)) for m in M]; im.paste((0,0,0),(x0,y0),M[0]); im.paste((255,255,255),(x0,y0),M[1]); return im
def ruler(im,n,a):
    W,H=im.size; k=W/1080; D=depth(n); X=RX*W; yk=line(n)*H; y0=surf(n)*H; px=(yk-y0)/D; L=[(X,max(y0,-20),X,yk,7*k,1)] if y0<-20 else [(X,y0,X,yk,7*k,1),(X-20*k,y0,X+20*k,y0,7*k,1),(X-26*k,yk,X+26*k,yk,9*k,1)]
    if y0<-20: L.append((X-26*k,yk,X+26*k,yk,9*k,1))
    for st in(2,10,50,100,500,1000,5000):                                            # small steps melt away while the picture zooms out, bigger ones take over
        v=min(1,max(0,(st*px-13*k)/(22*k)))
        if v<=0 or (st in(50,500,5000) and 0): continue
        big=min(1,max(0,(st*px-70*k)/(90*k)))
        for i in range(max(1,int(-y0/st/px)),int(D/st)+1): L.append((X,y0+i*st*px,X+(13+11*big)*k,y0+i*st*px,(3+2*big)*k,v))
    T=[]; low=1e9
    for m,s in reversed([q for q in MARKS if q[0]<=D*1.0005]):                       # each name as big as the room up to the next one allows
        y=y0+m*px; r=min(1,size(m,n)); z=min(46,46*r**.42)*k
        z=min(z,(low-y)*.98); low=y-0
        if z<11*k: L.append((X,y,X+30*k,y,4*k,1)); continue
        L.append((X-13*k,y,X+34*k,y,6*k,1)); T.append((s,X+42*k,y,z,1)); low=y-z*.10
    lines(im,L,a)
    for s,x,y,z,v in T: put(im,s,x,y,round(z),a*v,anchor='lm')
def draw(im,n):
    W,H=im.size; k=W/1080
    if 92<=n<1072 or 1288<=n<1316: ruler(im,n,min(1,(n-91)/10))      # not in the close-ups on the bottom, where it would stand over his face
    if KEYS[0][0]<=n<1324:
        g=max([max(0,1-(n-s)/8) if n>=s else 0 for s in STOPS]); a=min(1,(n-KEYS[0][0]+1)/4,(1324-n)/4); put(im,f'{round(depth(n)):,} m',W/2,H*.115,round((112+26*g)*k),a,(255,255-int(40*g),255-int(150*g)))
    if 927<=n<992:                                                                  # what is left under the top of Everest
        a=min(1,(n-926)/7,(992-n)/8); x=.805*W; ya,yb=ypos(8849,n)*H+16*k,ypos(10935,n)*H; e=min(1,(n-926)/9); yb2=ya+(yb-ya)*e; lines(im,[(x,ya,x,yb2,7*k,1),(x-22*k,ya,x+22*k,ya,7*k,1),(x-22*k,yb2,x+22*k,yb2,7*k,1)],a); put(im,'2 km',x+34*k,(ya+yb)/2,round(50*k),a,anchor='lm')
    if 1243<=n<1288:                                                             # seen through the camera at the bottom
        d=ImageDraw.Draw(im); m=round(.055*W); l=round(.10*W); t=max(2,round(7*k)); T_,B_=round(H*.20),round(H*.90)
        for x,sx in((m,1),(W-m,-1)):
            for y,sy in((T_,1),(B_,-1)): d.line([(x,y+sy*l),(x,y),(x+sx*l,y)],fill=(240,245,245),width=t)
        if (n-1243)%30<20: r=round(17*k); d.ellipse([m+34*k,T_+44*k-r,m+34*k+2*r,T_+44*k+r],fill=(235,40,35))
        put(im,'REC',m+86*k,T_+44*k,round(48*k),1,anchor='lm'); put(im,'00:%02d:%02d'%((n-1243)//30+12,(n-1243)%30),W-m-34*k,T_+44*k,round(44*k),1,anchor='rm')
    if os.environ.get('DRAFT'): put(im,'DRAFT',W*.13,H*.030,round(40*k),.85,(255,90,80))
    return im
