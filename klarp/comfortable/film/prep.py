# drawings -> j/*.jpg : pure black behind, everything grey except Klarp's green (the quiet evening and the garage keep their warm light)
import numpy as np
from PIL import Image
from multiprocessing import Pool
import glob,os
def go(f):
    n=os.path.basename(f)[:-4]; A=np.asarray(Image.open(f).convert('RGB')).astype(np.float32); r,g,b=A[...,0],A[...,1],A[...,2]
    y=A@np.array([.299,.587,.114],np.float32); gm=np.clip((g-np.maximum(r,b)-10)/22,0,1)[...,None]
    grey=np.repeat(y[...,None],3,2); keep=.7 if n in('dcake','tray','sing','gcake') else 0.
    B=grey+(A-grey)*np.maximum(gm,keep); B=np.clip((B-7)*255/248,0,255)
    Image.fromarray(B.astype(np.uint8)).save('j/%s.jpg'%n,quality=94)
if __name__=='__main__':
    with Pool(4) as P: P.map(go,sorted(glob.glob('d/*.png')))
