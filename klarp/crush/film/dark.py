import numpy as np,glob
from PIL import Image
from multiprocessing import Pool
def m(f):
    p=Image.open(f); p.draft('L',(240,135)); a=np.asarray(p.convert('L').resize((240,135))); return float((a>60).mean())
if __name__=='__main__':
    F=['full/%05d.jpg'%f for f in range(1428,15995)]
    with Pool(3) as P: v=P.map(m,F,64)
    s=None
    for i,x in enumerate(v+[1]):
        if x<.004 and s is None: s=i
        if x>=.004 and s is not None:
            if i-s>=4: print('%.2f-%.2f'%((s+1428)/30,(i+1428)/30))
            s=None
