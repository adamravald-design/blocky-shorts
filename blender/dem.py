# real height data (US public-domain elevation, "terrarium" tiles): dem.py folder/ name lat lon zoom radius
import sys,math,subprocess,concurrent.futures as cf,numpy as np,io
from PIL import Image
n,la,lo,z,r=sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); D=sys.argv[1]+'_dem/'
X=(lo+180)/360*2**z; Y=(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*2**z; x0,y0=int(X),int(Y)
def t(q): 
    b=subprocess.run(['curl','-s','-f','-m','25','-A','asset-client/1.0',f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{q[0]}/{q[1]}.png'],capture_output=True).stdout; a=np.asarray(Image.open(io.BytesIO(b)).convert('RGB'),float); return q,a[...,0]*256+a[...,1]+a[...,2]/256-32768
Q=[(x0+i,y0+j) for i in range(-r,r+1) for j in range(-r,r+1)]; H=np.zeros(((2*r+1)*256,)*2)
with cf.ThreadPoolExecutor(12) as ex:
    for (x,y),a in ex.map(t,Q): i,j=x-x0+r,y-y0+r; H[j*256:j*256+256,i*256:i*256+256]=a
cx,cy=(X-x0+r)*256,(Y-y0+r)*256; mpp=156543.03*math.cos(math.radians(la))/2**z; np.savez_compressed(D+n+'.npz',h=H.astype(np.float32),cx=cx,cy=cy,mpp=mpp)
k=max(1,H.shape[0]//600); h=H[::k,::k]; gy,gx=np.gradient(h,mpp*k); s=np.clip((.6-gx*.5+gy*.5)/np.sqrt(1+gx**2+gy**2),0,1); Image.fromarray(np.uint8(s*255)).save(D+n+'.png'); print(n,H.shape,H.min(),H.max(),'m/px',round(mpp,1),'peak at',np.unravel_index(H.argmax(),H.shape),cx,cy)
