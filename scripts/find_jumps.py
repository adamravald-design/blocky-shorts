# python scripts/find_jumps.py <pictures folder> <scene.py ...> : run on every finished film before it is sent
# sudden one-step jumps inside a shot: step k-1->k much bigger than the steps around it, locally
import sys,re,glob,numpy as np
from PIL import Image
from multiprocessing import Pool
F=sys.argv[1]; cuts=set(); N_=len(glob.glob(F+'/[0-9]*.png'))
for p in sys.argv[2:]:
    for a,b in re.findall(r'@shot\((\d+),(\d+)',open(p).read()): cuts|={int(a),int(b)}
def g(k): return np.asarray(Image.open(f'{F}/{k:05d}.png').convert('L').resize((90,160),2),float)
with Pool(4) as P: D=np.array(P.map(g,range(0,N_),32))
def blk(x): return x.reshape(16,10,9,10).mean((1,3))   # local average change
st=[blk(np.abs(D[k]-D[k-1])) for k in range(1,N_)]; o=[]
for k in range(4,N_-3):
    if any((k+j) in cuts for j in(-2,-1,0,1,2)): continue
    s=st[k-1]; n=np.maximum(np.maximum(st[k-2],st[k-3]),np.maximum(st[k],st[k+1])); r=(s-1.6*n-6); o.append((r.max(),k,np.unravel_index(r.argmax(),r.shape),s.max()))
o=sorted(o)[::-1]; print(len(cuts),[(k,round(float(m),1),tuple(int(q) for q in w)) for m,k,w,_ in o[:45] if m>0])
