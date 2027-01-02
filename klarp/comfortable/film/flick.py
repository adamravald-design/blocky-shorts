# finds single frames that differ from both neighbours while those two are alike (a picture that blinks)
import numpy as np,sys
from PIL import Image
from multiprocessing import Pool
N=18788
def m(f):
    p=Image.open('full/%05d.jpg'%f); p.draft('L',(240,135)); return np.asarray(p.convert('L').resize((96,54),Image.BOX),np.int16)
if __name__=='__main__':
    with Pool(4) as P: A=np.stack(P.map(m,range(N),64))
    d1=np.abs(A[1:]-A[:-1]).mean((1,2)); d2=np.abs(A[2:]-A[:-2]).mean((1,2)); np.save('fr.npy',A)
    lum=(A>60).mean((1,2))
    for w in(1,2,3):
        for f in range(1,N-w):
            a,b=d1[f-1],d1[f+w-1]; c=np.abs(A[f+w]-A[f-1]).mean()
            if min(a,b)>1.2 and c<.4*min(a,b): print('blink',w,f,round(f/30,2),round(a,1),round(b,1),round(float(c),1))
    s=None
    for i,x in enumerate(list(lum)+[1]):
        if x<.004 and s is None: s=i
        if x>=.004 and s is not None:
            if i-s>=4: print('dark %.2f-%.2f'%(s/30,i/30))
            s=None
