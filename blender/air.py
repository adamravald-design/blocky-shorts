# The air of a drawn picture: haze, clouds of snow and steam (marched through soft noise, stopped by whatever stands in front), glow, film colours. Used by real_film.py.
import numpy as np, math
from scipy import ndimage as ndi
from PIL import Image
def _noise(n=96,seed=1,beta=1.75):
    g=np.random.default_rng(seed); f=np.fft.fftn(g.normal(size=(n,n,n))); k=np.fft.fftfreq(n)*n; r=np.sqrt(k[:,None,None]**2+k[None,:,None]**2+k[None,None,:]**2); r[0,0,0]=1; f/=r**beta; f[r<1.5]=0; x=np.real(np.fft.ifftn(f)); x=(x-x.mean())/x.std(); return np.clip(x*.22+.5,0,1).astype(np.float32)
N1=_noise(96,1,1.9); N2=_noise(96,2,1.35)
def look(N,P): return ndi.map_coordinates(N,[np.mod(P[...,i],1)*N.shape[0] for i in range(3)],order=1,mode='grid-wrap',prefilter=False).astype(np.float32)
SUN=np.array([-.50,-.62,.62]); SUN/=np.linalg.norm(SUN)
def dens(v,P,cheap=False):
    """density at places P. v: dict(kind, c, r, age, amount, scale, ...)"""
    if v['kind']=='trail':                                                      # the smoke he leaves behind: tables of the way (z, x, y), how thick (r) and how strong (a); the noise grows with the thickness
        z=P[...,2]; r=np.interp(z,v['zs'],v['rs']); dx=P[...,0]-np.interp(z,v['zs'],v['xs']); dy=P[...,1]-np.interp(z,v['zs'],v['ys']); s=np.interp(z,v['zs'],v['ss']); q=np.stack([dx/r*.55,dy/r*.55,s*.55],-1); n=look(N1,q*.35); n=n if cheap else n*.70+look(N2,q*1.3+.37)*.30
        return np.clip((1-np.sqrt(dx*dx+dy*dy)/r)*1.5+(n-.5)*3.0,0,1)*np.interp(z,v['zs'],v['as'])*((z>=v['z0'])&(z<v['z1']))
    q=P*(1/v['scale'])+np.array(v.get('move',(0,0,0)))*v['t']; n=look(N1,q*.35); n=n if cheap else n*.72+look(N2,q*1.3+.37)*.28
    if v['kind']=='puff':                                                       # a ball of cloud
        d=np.sqrt((((P-np.array(v['c']))/np.array(v['r']))**2).sum(-1)); return np.clip((1-d)*v.get('soft',1.0)+(n-.5)*v.get('rag',2.6),0,1)*v['amount']
    if v['kind']=='many':
        D=np.full(P.shape[:-1],-9.,np.float32)
        for c,r in v['balls']: D=np.maximum(D,1-np.sqrt((((P-np.array(c))/r)**2).sum(-1)))
        return np.clip(D*v.get('soft',1.6)+(n-.5)*v.get('rag',2.4),0,1)*v['amount']
    if v['kind']=='wall':                                                       # the storm rolling down the valley (towards -y): front at v['y']
        f=v['y']+22*(look(N1,np.stack([P[...,0]/170+.2,np.zeros_like(P[...,0])+.3,P[...,2]/200+v['t']*.02],-1))-.5)*2; b=(P[...,1]-f); h=v['h']*np.clip(b/14,0,1)**.5*np.clip(1.15-np.clip(b,0,None)/v['len'],0,1); e=np.clip((h-P[...,2]+v['z0'])/(v['h']*.45),-1,1); return np.where(b>0,np.clip(e*1.25+(n-.5)*2.6,0,1),0)*v['amount']*np.clip(b/3,0,1)
    if v['kind']=='sea':                                                        # fog that fills a valley up to v['z']
        b=look(N1,np.stack([P[...,0]/v.get('wave',70)+v['t']*.012,P[...,1]/v.get('wave',70),0*P[...,0]+.3+v['t']*.01],-1)); return np.clip((v['z']+(b-.5)*v['amp']*2+(n-.5)*v.get('rag',7)-P[...,2])/v.get('soft',5),0,1)*v['amount']
    if v['kind']=='column':                                                     # steam and smoke that rises and drifts
        z=(P[...,2]-v['c'][2])/v['H']; u=np.clip(z,0,1); cx=v['c'][0]+v.get('wind',(0,0))[0]*u**1.4; cy=v['c'][1]+v.get('wind',(0,0))[1]*u**1.4; r=v['r']*(.35+1.3*u); d=np.sqrt((P[...,0]-cx)**2+(P[...,1]-cy)**2)/r; return np.where((z>0)&(z<1),np.clip((1-d)*1.2+(n-.55)*3.2,0,1)*np.clip(z*8,0,1)*(1-u)**1.2,0)*v['amount']
def box(v): return np.array(v['lo'],float),np.array(v['hi'],float)
def march(vols,loc,D,dist,steps=36,seed=0):
    """D: unit directions (h,w,3); dist: how far each ray runs before it meets something. Returns light (h,w,3) and what still shines through (h,w)."""
    h,w=dist.shape; L=np.zeros((h,w,3),np.float32); T=np.ones((h,w),np.float32); jit=np.random.default_rng(seed).uniform(0,1,(h,w)).astype(np.float32); jobs=[]
    for v in vols:
        lo,hi=box(v); iv=1/np.where(np.abs(D)<1e-6,1e-6,D); a=(lo-loc)*iv; b=(hi-loc)*iv; t0=np.maximum(np.minimum(a,b).max(-1),.05); t1=np.minimum(np.maximum(a,b).min(-1),dist); m=t1>t0
        if m.sum()>3: jobs.append((float(t0[m].mean()),v,t0,t1,m))
    for _,v,t0,t1,m in sorted(jobs,key=lambda q:q[0]):                           # near ones first
        ys,xs=np.nonzero(m); d=D[ys,xs]; a,b=t0[ys,xs],t1[ys,xs]; n=v.get('steps',steps); st=(b-a)/n; t=a+st*jit[ys,xs]; Tl=T[ys,xs].copy(); Lt=L[ys,xs].copy(); C1=np.array(v.get('lit',(1.0,.93,.82)),np.float32)*v.get('gain',1.0); C0=np.array(v.get('shade',(.34,.42,.55)),np.float32)*v.get('gain',1.0); go=np.arange(len(a))
        for i in range(n):
            P=loc+d[go]*t[go][:,None]; q=dens(v,P)
            on=q>.004
            if on.any():
                g=go[on]; Po=P[on]; s=dens(v,Po+SUN*v.get('sd',v['scale']*.25),True); s2=dens(v,Po+SUN*v.get('sd',v['scale']*.25)*2.4,True); li=np.exp(-(s*1.0+s2*1.3)*v.get('dark',2.2)/max(v['amount'],1e-3)*min(1,v['amount']))[:,None]; al=1-np.exp(-q[on]*st[g]*v['k']); c=C0*(1-li)+C1*li; Lt[g]+=c*(al*Tl[g])[:,None]; Tl[g]*=1-al
            t[go]+=st[go]; go=go[Tl[go]>.02]
            if not len(go): break
        T[ys,xs]=Tl; L[ys,xs]=Lt
    return L,T
def beams(im,loc,D,dist,B,seed=0,n=40):
    """Lamps that shine through dark water. p: the lamp, d: where it points, a: half the angle, L: how far the light carries, e: strength, c: colour"""
    if len(B)>8:                                                                 # a whole crowd with lamps: worked out on every second pixel, that is plenty for soft light
        z=np.zeros((*dist[::2,::2].shape,3),np.float32); z=beams(z,loc,D[::2,::2],dist[::2,::2],B[:8],seed,14); 
        for i in range(8,len(B),8): z=beams(z,loc,D[::2,::2],dist[::2,::2],B[i:i+8],seed+i,14)
        return im+np.repeat(np.repeat(ndi.gaussian_filter(z,(.6,.6,0)),2,0),2,1)[:dist.shape[0],:dist.shape[1]]
    for b in B:
        p,d=np.asarray(b['p'],float),np.asarray(b['d'],float); n=max(n,b.get('n',n)); d=d/np.linalg.norm(d); L=b.get('L',14.); ta=math.tan(b.get('a',.22)); s0=float(np.linalg.norm(p-loc)); lo=max(0,s0-L*2.2); hi=np.minimum(dist,s0+L*2.2); st=np.clip(hi-lo,0,None)/n; j=np.random.default_rng(seed+5).uniform(0,1,dist.shape); a=np.zeros(dist.shape,np.float32)
        for i in range(n): P=loc+D*(lo+st*(i+j))[...,None]-p; z=P@d; r2=np.maximum((P*P).sum(-1)-z*z,0); w=b.get('r',.3)+np.clip(z,0,None)*ta; a+=(np.exp(-r2/(w*w*.55))*np.exp(-np.clip(z,0,None)/L)*np.clip(z*2.5,0,1)/(1+w*w*.35)*st).astype(np.float32)
        im=im+ndi.gaussian_filter(a,max(.8,dist.shape[0]/900))[...,None]*b.get('e',.2)*np.array(b.get('c',(1.,.90,.66)),np.float32)
    return im
def finish(im,Z,cam,G,vols=(),t=0.0,seed=0):
    """im: linear picture, Z: depth, cam: dict(loc,rot,fov)"""
    H,W=Z.shape; R=np.array(cam['rot']); loc=np.array(cam['loc'],float); th=math.tan(cam['fov']/2); yy,xx=np.mgrid[0:H,0:W]; d=np.stack([(2*(xx+.5)/W-1)*th*W/H,(1-2*(yy+.5)/H)*th,-np.ones((H,W))],-1)@R.T; ln=np.linalg.norm(d,axis=-1); sz=G['haze'].get('skyz',5e4); zm=max(1e5,sz); sky=Z>sz; dist=np.minimum(Z,zm)*ln; Pz=loc[2]+d[...,2]*np.minimum(Z,zm); im=im.astype(np.float32)
    if G['haze'].get('sea'): im,wet=water(im,loc,d/ln[...,None],dist,G['haze']['sea'],t,seed=seed)
    if G['haze'].get('beams'): im=beams(im,loc,d/ln[...,None],dist,G['haze']['beams'],seed)
    Hz=G['haze']; hh=Hz['h']; z0,z1=loc[2],np.clip(Pz,-20,Hz.get('ztop',4000)); dz=z1-z0; f0=np.abs(dz)<1; m=np.where(f0,math.exp(-z0/hh),(math.exp(-z0/hh)-np.exp(-z1/hh))/np.where(f0,1,dz)*hh); a=1-np.exp(-np.minimum(dist,Hz.get('far',6000))/Hz['d']*np.clip(m,0,3)); a=np.where(sky,a*Hz.get('skyk',.55),a); a=np.where(wet,0,a) if Hz.get('sea') else a; a=ndi.uniform_filter(ndi.median_filter(a,3),3); im=im*(1-a[...,None])+np.array(Hz['c'],np.float32)*a[...,None]
    if vols:
        s=2 if H>700 else 1; h,w=H//s,W//s; D=(d/ln[...,None])[s//2::s,s//2::s][:h,:w]; far=dist[:h*s,:w*s].reshape(h,s,w,s); near=far.min((1,3)); L,T=march(vols,loc,D,near,seed=seed)
        if s==1: L,T=ndi.gaussian_filter(L,(.6,.6,0)),ndi.gaussian_filter(T,.6)
        if s>1: up=lambda q:np.stack([ndi.zoom(q[...,i],s,order=1,grid_mode=True,mode='nearest') for i in range(q.shape[-1])],-1); q=up(np.concatenate([ndi.gaussian_filter(L,(.7,.7,0)),ndi.gaussian_filter(T,.7)[...,None]],-1)); q=np.pad(q,((0,H-q.shape[0]),(0,W-q.shape[1]),(0,0)),'edge'); L,T=q[...,:3],q[...,3]
        im=im*T[...,None]+L
    k=H/1920; br=np.maximum(np.minimum(im,30)-G.get('gt',1.2),0); s=max(1,round(4*k)); lo=br[:H//s*s,:W//s*s].reshape(H//s,s,W//s,s,3).mean((1,3)); gl=sum(ndi.gaussian_filter(lo,(r*4*k/s,r*4*k/s,0))*w_ for r,w_ in((2,.45),(7,.3),(22,.25))); gl=np.stack([ndi.zoom(gl[...,i],(H/gl.shape[0],W/gl.shape[1]),order=1) for i in range(3)],-1); im=im+gl*G.get('glow',.35)
    if G.get('lens'):                                                            # frost grows in from the edge of the glass
        q=G['lens']; r=np.sqrt(((xx/W-.5)*1.5)**2+((yy/H-.5)*1.25)**2); n=look(N2,np.stack([xx/W*2.1,yy/H*3.7,0*xx+.4],-1))*.6+look(N1,np.stack([xx/W*1.1,yy/H*2,0*xx+.1],-1))*.4; fz=np.clip((r+(n-.5)*.9-(.95-q*1.1))*4,0,1)[...,None]*min(1,q*1.5); im=im*(1-fz)+fz*np.array([.95,1.05,1.2])*(.55+.7*n[...,None])
    im=im*2**G.get('exp',0); A=np.array([[.59719,.35458,.04823],[.07600,.90834,.01566],[.02840,.13383,.83777]]); B=np.array([[1.60475,-.53108,-.07367],[-.10208,1.10813,-.00605],[-.00327,-.07276,1.07602]]); v=np.maximum(im,0)@A.T; v=(v*(v+.0245786)-.000090537)/(v*(.983729*v+.4329510)+.238081); v=np.clip(v@B.T,0,1); Lm=v@np.array([.2126,.7152,.0722]); v=Lm[...,None]+(v-Lm[...,None])*G.get('sat',.92); v=np.where(v<=.0031308,v*12.92,1.055*np.maximum(v,1e-9)**(1/2.4)-.055)
    q=np.clip(Lm,0,1)[...,None]**.5; v=v+(1-q)*np.array((.012,.008,.0))+q*np.array((.012,.004,-.012)); r2=((xx/W-.5)**2*.8+(yy/H-.5)**2); v=np.clip(v*(1-G.get('vig',.28)*r2)[...,None],0,1)*255; v=v+(v-ndi.gaussian_filter(v,(1.1*max(k,.5),1.1*max(k,.5),0)))*G.get('sharp',.3); v+=np.random.default_rng(seed+1).normal(0,G.get('grain',1.0),(H,W,1)); return np.uint8(np.clip(v,0,255))
def water(im,loc,D,dist,W,t=0.0,n=26,seed=0):
    """The colour of the sea on a linear picture. D: unit directions, dist: how far each ray runs. W: top/deep colours, dz: how deep the light goes, ds: how far one sees, k: how fast red, green, blue die, rays: shafts of sun, y: the sea begins at this y (a cut through it), z: level"""
    loc=np.asarray(loc,float); lv=W.get('z',0.0); dz=np.where(np.abs(D[...,2])<1e-6,1e-6,D[...,2]); dist=np.minimum(dist,W.get('far',4000)); zc=(lv-loc[2])/dz; below=loc[2]<lv
    s0=np.zeros_like(dist) if below else np.where(D[...,2]<0,zc,1e9); s1=np.where((D[...,2]>0)&below,np.minimum(dist,zc),dist)
    if 'y' in W: dy=np.where(np.abs(D[...,1])<1e-6,1e-6,D[...,1]); c=(W['y']-loc[1])/dy; s0=np.maximum(s0,np.where(loc[1]<W['y'],np.where(c>0,c,1e9),0))
    ln=np.clip(s1-s0,0,None); L=np.zeros(im.shape,np.float32); ds=W.get('ds',120.); far=np.minimum(ln,ds*5); j=np.random.default_rng(seed).uniform(0,1,ln.shape); top,deep=np.array(W['top'],np.float32),np.array(W['deep'],np.float32); sd=W.get('sun',(.25,.15)); e0=0
    for i in range(n):                                                        # equal shares of what is seen, near parts finer
        u0,u1=(i/n)**1.6,((i+1)/n)**1.6; s=far*(u0+(u1-u0)*j); P=loc+D*(s0+s)[...,None]; dep=np.clip(lv-P[...,2],0,None); a=np.exp(-dep/W['dz']); w=np.exp(-far*u0/ds)-np.exp(-far*u1/ds)
        if W.get('rays'): q=look(N1,np.stack([(P[...,0]+dep*sd[0])/W.get('rw',38)+t*.02,(P[...,1]+dep*sd[1])/W.get('rw',38),0*a+t*.03],-1)); a=a*(1+W['rays']*(np.clip((q-.52)*5,0,2.5)-.35)*np.exp(-dep/W.get('rz',120)))
        L+=(deep+top*np.clip(a,0,None)[...,None])*w[...,None]
    zP=lv-(loc[2]+D[...,2]*(s0+ln)); dim=np.exp(-np.clip(zP,0,None)/W['dz']*W.get('dim',.5))[...,None]
    if ln.ndim==2: L=calm(L,ln)
    T=np.exp(-ln/ds)[...,None]*np.exp(-ln[...,None]*np.array(W.get('k',(.012,.003,.001)))); o=np.where((ln>0)[...,None],im*T*np.where(ln>0,1,0)[...,None]*dim+L,im).astype(np.float32)
    return (smoothedge(o,ln) if ln.ndim==2 else o),ln>0
def _sh(a,y,x): return np.roll(np.roll(a,y,0),x,1)
def calm(L,ln):                                                               # takes the grain out of the water, never across the edge of a thing
    s=np.zeros_like(L); w=np.zeros(ln.shape,np.float32); tol=.06*ln+.8
    for y in(-2,-1,0,1,2):
        for x in(-2,-1,0,1,2): k=np.exp(-((_sh(ln,y,x)-ln)/tol)**2).astype(np.float32)*math.exp(-(x*x+y*y)/5); s+=_sh(L,y,x)*k[...,None]; w+=k
    return s/w[...,None]
def smoothedge(o,ln):                                                         # where near meets far the depth is ragged: mix the pixels right there
    hi=lo=ln
    for y,x in((0,1),(0,-1),(1,0),(-1,0)): q=_sh(ln,y,x); hi=np.maximum(hi,q); lo=np.minimum(lo,q)
    e=((hi-lo)>.15*lo+1.0).astype(np.float32); e=np.maximum(e,.5*np.maximum(np.maximum(_sh(e,0,1),_sh(e,0,-1)),np.maximum(_sh(e,1,0),_sh(e,-1,0)))); K_=((.25,.5,.25)); g=sum(_sh(o,y,0)*k for y,k in zip((-1,0,1),K_)); g=sum(_sh(g,0,x)*k for x,k in zip((-1,0,1),K_)); return (o*(1-e[...,None])+g*e[...,None]).astype(np.float32)
