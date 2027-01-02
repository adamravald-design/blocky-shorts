# every figure and object as its own picture -> j/*.jpg and fg.json ; run with the .venv python
import numpy as np,json,cv2
from PIL import Image
from scipy import ndimage as nd
B=dict(th=dict(t0=(6,216,522,837),t1=(531,280,1032,832),t2=(1022,217,1532,837),t3=(1526,223,2044,837)),
 wa=dict(w0=(0,147,440,908),w1=(482,246,953,908),w2=(923,147,1561,908),w3=(1566,152,2048,908)),
 gr=dict(g0=(4,255,404,966),g1=(481,262,921,963),g2=(1014,174,1535,1018),g3=(1616,145,2042,986)),
 kl=dict(k0=(4,179,469,992),k1=(482,184,981,996),k2=(1007,195,1469,996),k3=(1503,116,2048,1021)),
 teen=dict(e0=(15,172,472,953),e1=(502,169,973,951),e2=(1015,146,1507,955),e3=(1556,226,2037,954)),
 labb=dict(la=(85,146,641,1062),lb=(1278,165,2048,1065)),
 qk=dict(q0=(40,30,384,1092),q1=(504,9,996,1067),q2=(1032,27,1454,1082),q3=(1561,51,2013,1084)),
 ob=dict(fork=(150,50,235,547),spoon=(489,46,613,546),camf=(723,82,1277,503),mirr=(1321,15,1614,548),cake=(1674,39,2018,546),suit=(23,674,497,1056),pan5=(512,586,835,1057),parc=(864,579,1215,1079),slip=(1289,690,1650,1067),glas=(1741,705,1990,1047)))
FG={}
for n,D in B.items():
    im=np.asarray(Image.open('j/%s.jpg'%n).convert('RGB')).copy(); H,Wd=im.shape[:2]
    a=im.max(2)>30; l,k=nd.label(nd.binary_dilation(a,iterations=3)); S=nd.find_objects(l)
    for f,(x0,y0,x1,y1) in D.items():
        keep=np.zeros(k+1,bool)
        for i,s in enumerate(S,1):
            sx0,sx1,sy0,sy1=s[1].start,s[1].stop,s[0].start,s[0].stop; ov=max(0,min(x1,sx1)-max(x0,sx0))*max(0,min(y1,sy1)-max(y0,sy0))
            if ov>.7*(sx1-sx0)*(sy1-sy0): keep[i]=1
        M=keep[l]
        o=(im*M[...,None])[y0:y1,x0:x1]; Image.fromarray(o).save('j/%s.jpg'%f,quality=95); FG[f]=[f,0,0,x1-x0,y1-y0]
json.dump(FG,open('fg.json','w')); print({k:v[3:] for k,v in FG.items()})
S=Image.new('RGB',(1900,1180),(70,20,20)); x=y=4
for f,v in FG.items():
    p=Image.open('j/%s.jpg'%f); p.thumbnail((230,230))
    if x+232>1900: x=4; y+=234
    S.paste(p,(x,y)); x+=p.width+6
S.save('e0.png')
