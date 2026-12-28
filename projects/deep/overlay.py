"""What is written on the pictures of "How Deep Can You Go?": the running depth at the top, the names in the cut-open sea and, on rough versions (DRAFT=1), a big DRAFT stamp. finish_film.py calls draw(picture, number)."""
import json, os
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else 'projects/deep'; LAB=json.load(open(HERE+'/labels.json')); _F={}
# (picture, depth): between two of them the counter runs; it stands still where he meets somebody
KEYS=[(99,14),(108,40),(168,40),(176,46),(204,150),(226,332),(292,332),(318,828),(410,828),(431,1000),(527,1000),(600,1720),(644,1900),(700,2992),(742,2992),(770,3800),(842,3800),(917,8849),(934,9050),(978,10650),(1040,10935),(1288,10935),(1319,0)]
STOPS=(108,226,318,431,700,770,917,1040)                                                            # here the number lands: it swells for a moment
def depth(n):
    if n<=KEYS[0][0]: return KEYS[0][1]
    for (a,p),(b,q) in zip(KEYS,KEYS[1:]):
        if n<=b: u=(n-a)/(b-a); return p+(q-p)*u*u*(3-2*u)
    return KEYS[-1][1]
def font(z): return _F.setdefault(z,ImageFont.truetype(FONT,z))
def put(im,s,x,y,z,a=1.0,fill=(255,255,255),anchor='mm'):
    if a<=0: return
    L=Image.new('RGBA',im.size); d=ImageDraw.Draw(L); o=max(2,round(z*.075)); d.text((x+o*.5,y+o*.6),s,font=font(z),fill=(0,0,0,255),stroke_width=o,stroke_fill=(0,0,0,255),anchor=anchor); d.text((x,y),s,font=font(z),fill=fill+(255,),stroke_width=o,stroke_fill=(0,0,0,255),anchor=anchor); b=L.getbbox(); q=L.crop(b); q.putalpha(q.getchannel('A').point(lambda v:round(v*a))); im.paste(q,b[:2],q)
def draw(im,n):
    W,H=im.size; k=W/1080
    if KEYS[0][0]<=n<1324:
        g=max([max(0,1-(n-s)/8) if n>=s else 0 for s in STOPS]); a=min(1,(n-KEYS[0][0]+1)/4,(1324-n)/4); put(im,f'{round(depth(n)):,} m',W/2,H*.135,round((112+26*g)*k),a,(255,255-int(40*g),255-int(150*g)))
    for t,x,y,fa,fb in LAB.get(str(n),[]):
        a=min(1,(n-fa+1)/5); right=t.startswith('Burj'); y=y if right else max(y+.075,.825); put(im,t,x*W+(34*k if right else 0),y*H,round((50 if right else 62)*k),a,anchor='lm' if right else 'mm')
    if 1243<=n<1288:                                                             # seen through the camera at the bottom
        d=ImageDraw.Draw(im); m=round(.055*W); l=round(.10*W); t=max(2,round(7*k)); T_,B_=round(H*.20),round(H*.90)
        for x,sx in((m,1),(W-m,-1)):
            for y,sy in((T_,1),(B_,-1)): d.line([(x,y+sy*l),(x,y),(x+sx*l,y)],fill=(240,245,245),width=t)
        if (n-1243)%30<20: r=round(17*k); d.ellipse([m+34*k,T_+44*k-r,m+34*k+2*r,T_+44*k+r],fill=(235,40,35))
        put(im,'REC',m+86*k,T_+44*k,round(48*k),1,anchor='lm'); put(im,'00:%02d:%02d'%((n-1243)//30+12,(n-1243)%30),W-m-34*k,T_+44*k,round(44*k),1,anchor='rm')
    if os.environ.get('DRAFT'): put(im,'DRAFT',W*.13,H*.045,round(46*k),.85,(255,90,80))
    return im
