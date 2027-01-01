# every figure and object as its own picture -> j/*.jpg and fg.json ; run with the .venv python
import numpy as np,json,cv2
from PIL import Image
from scipy import ndimage as nd
B=dict(rick=dict(r0=(7,232,608,892),r1=(588,283,1042,892),r2=(1035,232,1570,895),r3=(1593,283,2040,895)),
 maya=dict(m0=(14,287,472,890),m1=(539,232,1000,888),m2=(1043,236,1506,901),m3=(1544,239,2046,901)),
 nod=dict(o0=(9,540,474,1116),o1=(530,553,1006,1116),o2=(1072,535,1538,1116),o3=(1604,540,2043,1116)),
 four=dict(w0=(18,193,484,994),w1=(526,193,986,994),w2=(1034,193,1519,994),w3=(1569,193,2033,994)),
 ob4=dict(bike=(36,647,436,1066),door=(78,64,343,545),duckd=(452,44,722,575),dice=(506,757,809,1031),ducks=(778,119,1291,574),paper=(880,762,1173,987),pizza=(1194,670,1634,1091),light=(1361,33,1527,603),bell=(1681,651,2018,1070),medal=(1692,56,1982,579)),
 ob5=dict(yacht=(22,48,764,478),dogh=(91,554,577,1127),sock=(852,70,1269,476),chair=(868,565,1178,1090),coats=(1458,536,1954,1097),phone=(1500,54,1960,465)),
 kp=dict(k1=(6,166,455,990),k2=(462,209,996,985),k3=(976,189,1595,990),k4=(1555,189,2046,990)))
FG={}
for n,D in B.items():
    im=np.asarray(Image.open('j/%s.jpg'%n).convert('RGB')).copy(); H,Wd=im.shape[:2]
    if n=='kp':
        im[160:199,229:293]=0   # the little drawn fly goes: ours flies
        m=np.zeros((H,Wd),np.uint8); cv2.fillPoly(m,[np.array([(1565,0),(1565,745),(1571,755),(1571,775),(1569,790),(1572,824),(1590,838),(1590,858),(1582,866),(1582,1000),(1700,1152),(2048,1152),(2048,0)],np.int32)],1)
    a=im.max(2)>30; l,k=nd.label(nd.binary_dilation(a,iterations=3)); S=nd.find_objects(l)
    for f,(x0,y0,x1,y1) in D.items():
        keep=np.zeros(k+1,bool)
        for i,s in enumerate(S,1):
            sx0,sx1,sy0,sy1=s[1].start,s[1].stop,s[0].start,s[0].stop; ov=max(0,min(x1,sx1)-max(x0,sx0))*max(0,min(y1,sy1)-max(y0,sy0))
            if ov>.7*(sx1-sx0)*(sy1-sy0): keep[i]=1
        M=keep[l]
        if n=='kp' and f in('k3','k4'): M=np.ones((H,Wd),bool)&((m>0)==(f=='k4')); M[:700,:1000]=0
        o=(im*M[...,None])[y0:y1,x0:x1]; Image.fromarray(o).save('j/%s.jpg'%f,quality=95); FG[f]=[f,0,0,x1-x0,y1-y0]
# Klarp as a dotted outline, same box as k1
k=np.asarray(Image.open('j/k1.jpg').convert('L')); k=cv2.copyMakeBorder(k,0,0,0,0,0); m=nd.binary_fill_holes(nd.binary_closing(np.pad(k>24,20),iterations=14))[20:-20,20:-20]; m=nd.binary_opening(m,iterations=6)
up=cv2.resize(m.astype(np.uint8)*255,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); up=(cv2.GaussianBlur(up,(31,31),0)>127).astype(np.uint8)
c=max(cv2.findContours(up,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0,:].astype(float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; o=np.zeros(up.shape,np.uint8); q=0; h2,w2=up.shape
while q<d[-1]-20:
    P=c[(d>=q)&(d<q+26)]
    if len(P)>1 and P[:,1].max()<h2-14: cv2.polylines(o,[P.astype(np.int32)],False,255,9,cv2.LINE_AA)
    q+=52
Image.fromarray(cv2.resize(o,(k.shape[1],k.shape[0]),interpolation=cv2.INTER_AREA)).convert('RGB').save('j/kout.jpg',quality=95); FG['kout']=['kout',0,0,k.shape[1],k.shape[0]]
json.dump(FG,open('fg.json','w')); print({k:v[3:] for k,v in FG.items()})
S=Image.new('RGB',(1900,1180),(70,20,20)); x=y=4
for f,v in FG.items():
    p=Image.open('j/%s.jpg'%f); p.thumbnail((230,230))
    if x+232>1900: x=4; y+=234
    S.paste(p,(x,y)); x+=p.width+6
S.save('e0.png')
