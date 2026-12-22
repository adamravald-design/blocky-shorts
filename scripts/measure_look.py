"""Look numbers of stills (median and 20-80 % band), to compare with the targets in style/PREMIUM_SKILLSET.md section 2.
usage: .venv/bin/python scripts/measure_look.py out/stills/<ep>/*.jpg"""
import json,sys,glob,numpy as np
from PIL import Image
from multiprocessing import Pool
def m(p):
    im=Image.open(p).convert("RGB"); w=int(im.height*9/16) if im.width/im.height<0.6 else im.width; im=im.resize((270,int(270*im.height/im.width))); a=np.asarray(im).astype(float)/255
    h=a.shape[0]; keep=np.r_[0:int(h*.66),int(h*.80):h] if 'img/' in p else np.r_[0:h]; a=a[keep]       # leave the caption band out
    mx,mn=a.max(2),a.min(2); L=a@[.2126,.7152,.0722]; s=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
    gy,gx=np.gradient(L); e=np.hypot(gx,gy)
    b=[(L[y:y+18,x:x+18].std()<.012) for y in range(0,a.shape[0]-18,18) for x in range(0,252,18)]
    rg=a[...,0]-a[...,1]; yb=.5*(a[...,0]+a[...,1])-a[...,2]; col=np.hypot(rg.std(),yb.std())+.3*np.hypot(rg.mean(),yb.mean())
    return [L.mean(),(mx>.98).mean(),(L<.06).mean(),s.mean(),(s*(mx>.2)>.75).mean(),col,e.mean()*100,np.mean(b),np.percentile(L,95)-np.percentile(L,5),a[...,0].mean()-a[...,2].mean()]
N=["bright","clipped","black","sat","very_sat","colorful","edge","empty","range","warm"]
if __name__=="__main__":
    fs=sys.argv[1:]
    with Pool(4) as q: r=np.array(q.map(m,fs))
    print(len(fs)); print({k:[round(float(np.percentile(r[:,i],q)),3) for q in (20,50,80)] for i,k in enumerate(N)})
