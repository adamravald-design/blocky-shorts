# The air and the colours on a drawn picture: python still_grade.py <picture.png> (reads <picture>.exr and .json). Fast, so it can be tuned without drawing again.
import OpenEXR,numpy as np,json,sys
from PIL import Image
f=sys.argv[1]; J=json.load(open(f+'.json')); G=dict(J['G'],**(json.loads(sys.argv[2]) if len(sys.argv)>2 else {})); Hz=dict(J['haze'],**G.get('haze',{}))
pt={p.name().split('.')[-1]:np.asarray(list(p.channels.values())[0].pixels) for p in OpenEXR.File(f+'.exr').parts}; im=pt['Combined'][...,:3].astype(np.float64); Z=pt['Depth'].astype(np.float64); Z=Z[...,0] if Z.ndim==3 else Z; H,W=Z.shape
R=np.array(J['rot']); th=np.tan(J['fov']/2); yy,xx=np.mgrid[0:H,0:W]; d=np.stack([(2*(xx+.5)/W-1)*th*W/H,(1-2*(yy+.5)/H)*th,-np.ones((H,W))],-1)@R.T; P=np.array(J['loc'])+d*np.minimum(Z,1e5)[...,None]; dist=np.linalg.norm(P-np.array(J['loc']),axis=-1); sky=Z>5e4
if Hz.get('sea'):
    import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import air; im,wet=air.water(im.astype(np.float32),J['loc'],d/np.linalg.norm(d,axis=-1)[...,None],dist,Hz['sea'],n=48)
# haze: thicker low down (mean density along the ray), warmer towards the sun
z0,z1=J['loc'][2],np.clip(P[...,2],-20,4000); hh=Hz['h']; dz=z1-z0; m=np.where(np.abs(dz)<1,np.exp(-z0/hh),(np.exp(-z0/hh)-np.exp(-z1/hh))/np.where(np.abs(dz)<1,1,dz)*hh); a=1-np.exp(-np.minimum(dist,Hz.get('far',6000))/Hz['d']*np.clip(m,0,3)); a=np.where(sky,a*Hz.get('skyk',.55),a); a=np.where(wet,0,a) if Hz.get('sea') else a; a=(lambda q:(q+np.roll(q,1,0)+np.roll(q,-1,0)+np.roll(q,1,1)+np.roll(q,-1,1))/5)(np.median(np.stack([np.roll(np.roll(a,i,0),j,1) for i in(-1,0,1) for j in(-1,0,1)]),0)); col=np.array(Hz['c'])*Hz.get('k',1.0); im=im*(1-a[...,None])+col*a[...,None]
def blur(x,r):
    n=int(r*3); w=np.exp(-.5*(np.arange(-n,n+1)/r)**2); w/=w.sum()
    for ax in(0,1): x=np.apply_along_axis(lambda v:np.convolve(np.pad(v,n,'edge'),w,'valid'),ax,x)
    return x
s=max(1,H//480); lo=im[:H//s*s,:W//s*s].reshape(H//s,s,W//s,s,3).mean((1,3)); br=np.maximum(lo-G.get('gt',1.2),0); gl=sum(blur(br,r)*w for r,w in((2,.45),(7,.3),(22,.25))); gl=np.asarray(Image.fromarray(np.uint8(np.clip(gl/4,0,1)*255)).resize((W,H),Image.BICUBIC),float)/255*4; im=im+gl*G.get('glow',.35)
# film curve (ACES fit), soft split colours, little vignette
im*=2**G.get('exp',0); A=np.array([[.59719,.35458,.04823],[.07600,.90834,.01566],[.02840,.13383,.83777]]); B=np.array([[1.60475,-.53108,-.07367],[-.10208,1.10813,-.00605],[-.00327,-.07276,1.07602]]); v=np.maximum(im,0)@A.T; v=(v*(v+.0245786)-.000090537)/(v*(.983729*v+.4329510)+.238081); v=np.clip(v@B.T,0,1); L=v@np.array([.2126,.7152,.0722]); v=L[...,None]+(v-L[...,None])*G.get('sat',.92); v=np.where(v<=.0031308,v*12.92,1.055*np.maximum(v,1e-9)**(1/2.4)-.055)
t=np.clip(L,0,1)[...,None]**.5; v=v+(1-t)*np.array(G.get('lowc',(.012,.008,.0)))+t*np.array(G.get('hic',(.012,.004,-.012))); r2=((xx/W-.5)**2*.8+(yy/H-.5)**2); v*=(1-G.get('vig',.28)*r2)[...,None]
q=np.asarray(Image.fromarray(np.uint8(np.clip(v,0,1)*255)),float); sh=G.get('sharp',.25); b1=np.asarray(Image.fromarray(np.uint8(q)).resize((W//2,H//2),Image.BOX).resize((W,H),Image.BICUBIC),float); q=q+(q-b1)*sh; q+=np.random.default_rng(1).normal(0,G.get('grain',1.0),(H,W,1)); Image.fromarray(np.uint8(np.clip(q,0,255))).save(f)
