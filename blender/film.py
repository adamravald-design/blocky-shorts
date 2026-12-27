# The film itself: which places are seen, where the camera flies, who does what on which word. Runs after kit.py, world_lumi.py (functions), rig.py, giant.py and an opened world file.
# A shot is a function of time (seconds of the whole film). Everything is worked out anew for each picture, so any picture can be drawn alone, on any machine.
SHOTS=[]; O_=bpy.data.objects; PN=np.load(G['dir']+'/panes.npz'); WLD=json.load(open(G['dir']+'/world.json')); W=lambda i:WORDS[i]['t']; E=lambda i:WORDS[i]['end']
A3=lambda *v:np.array(v,float); COLS={c.name:c for c in bpy.data.collections}
def shot(name,t0,t1,sets,sky='night',**k):
    def deco(f): SHOTS.append(dict(name=name,t0=t0,t1=t1,sets=sets,sky=sky,fn=f,init=None,**k)); return f
    return deco
CUR=[None]; FRAME={}                                                                      # shot: [(second, how far everything moves up, in picture heights)]
# ---- the camera: slow drift, quick flight, slow drift; never overshoots a place
def pchip(T,X,t):
    T=np.asarray(T,float); X=np.asarray(X,float); n=len(T); 
    if n==1: return X[0]
    h=np.diff(T); d=np.diff(X,axis=0)/h[:,None]; m=np.zeros_like(X)
    for i in range(1,n-1):
        a,b=d[i-1],d[i]; w1,w2=2*h[i]+h[i-1],h[i]+2*h[i-1]; m[i]=np.where(a*b>0,(w1+w2)/(w1/np.where(a==0,1,a)+w2/np.where(b==0,1,b)),0)
    m[0],m[-1]=d[0]*.6,d[-1]*.6; t=clamp(t,T[0],T[-1]); i=min(n-2,max(0,int(np.searchsorted(T,t,'right'))-1)); u=(t-T[i])/h[i]; return (2*u**3-3*u*u+1)*X[i]+(u**3-2*u*u+u)*h[i]*m[i]+(-2*u**3+3*u*u)*X[i+1]+(u**3-u*u)*h[i]*m[i+1]
CAMO=bpy.data.cameras.new('film'); CO=bpy.data.objects.new('film',CAMO); sc.collection.objects.link(CO); CAMO.sensor_fit='VERTICAL'; CAMO.clip_end=3000; CAMO.clip_start=.04; sc.camera=CO; CAM=dict(p=np.zeros(3),q=np.array([0,1.,0]),fov=50)
DRIFT={}                                                                           # shot: how much of the drone drift it gets (1 = normal, negative = the other way)
def drift(T,X,k):
    """While the picture is held the camera glides round what it looks at and closes in a little, on in the direction it came from (the winners' cameras are still 7 % of the time, ours were 30 %)."""
    X=X.copy(); O=X.copy(); n=len(T)
    if not k: return X
    for i in range(n-1):
        dt=T[i+1]-T[i]; d=np.linalg.norm(O[i,3:6]-O[i,:3])
        if dt<.25 or np.linalg.norm(O[i+1,:3]-O[i,:3])>.16*d*max(dt,.6) or np.linalg.norm(O[i+1,3:6]-O[i,3:6])>.2*d*max(dt,.6): continue
        f=(O[i,3:6]-O[i,:3])/d; sd=np.array([f[1],-f[0],0]); sd/=max(1e-6,np.linalg.norm(sd)); mv=O[i,:3]-O[i-1,:3] if i else (O[i+2,:3]-O[i+1,:3] if n>i+2 else O[i+1,:3]-O[i,:3]); g=1. if mv@sd>=0 else -1.; own=(O[i+1,:3]-O[i,:3])@sd; g=np.sign(own) if abs(own)>.02*d else g
        A=min(.065*d*dt,.15*d)*k; F=min(.02*d*dt,.045*d)*abs(k); X[i,:3]+=-g*A*sd-F*f; X[i+1,:3]+=g*A*sd+F*f
    return X
def fly(t,keys,shake=0,focus=None,fstop=2.8):
    """keys=[(time,(x,y,z),(tx,ty,tz),fov[,roll])]. Two keys close together = a drift; far apart = a flight."""
    T=[k[0] for k in keys]; X=np.array([[*k[1],*k[2],k[3],k[4] if len(k)>4 else 0] for k in keys],float); n_=CUR[0]['name'].split()[0] if CUR[0] else ''; X=drift(T,X,DRIFT.get(n_,1.)); v=pchip(T,X,t); p,q=v[:3].copy(),v[3:6].copy(); h=A3(math.sin(t*1.3)+.5*math.sin(t*2.9+1),.4*math.sin(t*1.1+2),math.sin(t*1.7+3)+.4*math.sin(t*3.1))*.010; d=np.linalg.norm(q-p); p+=h*min(1,d/12)
    if shake: q=q+A3(math.sin(t*61),math.sin(t*47+1),math.sin(t*53+2))*shake*d*.012
    if CUR[0] and CUR[0]['name'].split()[0] in FRAME: q[2]-=pchip(*zip(*[(k[0],[k[1]]) for k in FRAME[CUR[0]['name'].split()[0]]]),t)[0]*2*np.linalg.norm(q-p)*math.tan(v[6]*D2/2)      # faces stay above the words
    CO.location=p; CO.rotation_euler=((V(q)-V(p)).to_track_quat('-Z','Y').to_matrix().to_4x4()@mu.Matrix.Rotation(v[7]*D2,4,'Z')).to_euler(); CAMO.angle=v[6]*D2; CAM.update(p=p,q=q,fov=v[6]); CAMO.dof.use_dof=False
# ---- light: three film lamps that follow what matters
FL={}
for n_,k_ in(('key','AREA'),('rim','AREA'),('fill','AREA')): l=bpy.data.lights.new('F'+n_,k_); o=bpy.data.objects.new('F'+n_,l); sc.collection.objects.link(o); o.visible_glossy=False; FL[n_]=o
def light(n,pos,tgt,power,c='#ffffff',size=3.0): o=FL[n]; o.data.energy=power; o.hide_render=power<=0; o.data.color=srgb(c)[:3]; o.data.size=size; o.location=pos; o.rotation_euler=(V(tgt)-V(pos)).to_track_quat('-Z','Y').to_euler()
SKYS={'night':('#2a5a86','#12274f','#050a1e',.85,5),'morning':('#ffc9a0','#8fb8e8','#3f78c8',.9,0),'storm':('#7a90a8','#4a6078','#22303f',.55,0),'inside':('#2a5a86','#12274f','#050a1e',.5,5),'happy':('#4a86b8','#1f4a86','#0a1c48',1.1,5)}; SKYW={}
SUN=bpy.data.objects.new('FSUN',bpy.data.lights.new('FSUN','SUN')); sc.collection.objects.link(SUN); SUN.data.angle=1.5*D2
SUNS={'night':('#8fb0ff',.75,(-60,-40,70)),'morning':('#ffd2a0',3.2,(-70,-60,38)),'storm':('#b8cce0',.5,(-30,-60,60)),'inside':('#8fb0ff',.6,(-60,-40,70)),'happy':('#a8c4ff',1.1,(-60,-50,70))}
def setsky(n):
    if n not in SKYW: sky(*SKYS[n]); SKYW[n]=sc.world
    sc.world=SKYW[n]; c,e,p=SUNS[n]; SUN.data.color=srgb(c)[:3]; SUN.data.energy=e; SUN.rotation_euler=(-V(p)).to_track_quat('-Z','Y').to_euler()
# ---- people, the giant, things
CAST=json.load(open(G['dir']+'/cast_sizes.json')); P={}
def who(n):
    if n not in P: P[n]=Person(CAST[n][0],CAST[n][1],n); P[n].show(False)
    return P[n]
USED=set(); GI=Giant({k:v for k,v in np.load(G['dir']+'/faces.npz').items()},fur=int(G.get('fur',16000))); PROPS={o.name:o for o in COLS['props'].objects}; COPY={}
for o_ in PROPS.values(): o_.hide_render=True
GI.show(False)
def put(n,pose,loc,yaw=0,face='blank__',ground=True):
    a=who(n); a.setface(face); a.solve(pose,loc,yaw); a.apply(); 
    if n not in USED: USED.add(n); a.show(True)
    return a
def prop(n,M,copy=None,s=1.0):
    key=n if copy is None else f'{n}#{copy}'; o=PROPS[n] if copy is None else COPY.get(key)
    if o is None: o=PROPS[n].copy(); sc.collection.objects.link(o); COPY[key]=o
    o.hide_render=s<=0; o.matrix_world=mu.Matrix((np.asarray(M,float)@np.diag([max(s,1e-4)]*3+[1])).tolist()); USED.add(('p',key)); return o
def at(x,y,z,R_=None): return fr(I3 if R_ is None else R_,(x,y,z))
def heldby(a,side,M): return a.J['arm'+side]@M                                 # M in the arm's own space: the hand ends at (0.5|-0.5, 0, -2)
def gkey(t,keys):                                                             # the giant between poses; each part eases, so it starts slowly and settles
    T=[k[0] for k in keys]; t=clamp(t,T[0],T[-1]); i=min(len(T)-2,max(0,int(np.searchsorted(T,t,'right'))-1)) if len(T)>1 else 0
    if len(T)==1: return dict(keys[0][1])
    a,b=keys[i][1],keys[i+1][1]; w=smooth((t-T[i])/max(1e-6,T[i+1]-T[i])); return gmix(a,b,w)
def gmix(a,b,w):
    f=lambda x,y:np.asarray(x,float)*(1-w)+np.asarray(y,float)*w; o={}
    for k in set(a)|set(b):
        if k=='hands': continue
        o[k]=f(a.get(k,GD.get(k,0)),b.get(k,GD.get(k,0))) if not isinstance(a.get(k,b.get(k)),str) else a[k]
        if np.ndim(o[k])==0: o[k]=float(o[k])
    H={}
    for sd in 'LR':
        x,y=a['hands'][sd],b['hands'][sd]; h={}; cv=lambda q:np.array([ (c if isinstance(c,(tuple,list)) else (c*.75,c,c*.8)) for c in (HANDP[q] if isinstance(q,str) else q)],float)
        for k in set(x)|set(y):
            if k=='curl': h[k]=[tuple(r) for r in cv(x.get(k,'relax'))*(1-w)+cv(y.get(k,'relax'))*w]
            elif k=='fan': h[k]=f(x.get(k,FANG) if x.get(k) is not None else FANG,y.get(k,FANG) if y.get(k) is not None else FANG)
            elif k=='press': h[k]=x.get(k) if w<.5 and x.get(k) is not None else y.get(k) if y.get(k) is not None else x.get(k)
            elif k=='pressw': h[k]=f(x.get(k,(0,)*5),y.get(k,(0,)*5))
            elif k=='el' and (k not in x or k not in y): h[k]=x.get(k,y.get(k))
            else: h[k]=f(x.get(k,{'spread':1.,'size':1.}.get(k,0)),y.get(k,{'spread':1.,'size':1.}.get(k,0)))
        if 'press' in h and h['press'] is not None:
            for q,d in((x,1-w),(y,w)):
                if q.get('press') is None: h['pressw']=np.asarray(h.get('pressw',(0,)*5),float)
        H[sd]=h
    o['hands']=H; return o
GD=dict(mouth=0.,soft=0.,gaze=(0,0),roll=0.,wind=.35)
def giant_at(t,p,life=1.0):
    p=dict(p); b=math.sin(t*1.5)*.10*life; p['shoulder']=np.asarray(p['shoulder'],float)+A3(.08*math.sin(t*.9)*life,0,b); p['headp']=np.asarray(p['headp'],float)+A3(.10*math.sin(t*.9+.4)*life,.05*math.sin(t*1.2)*life,b*1.2); p['roll']=p.get('roll',0)+.02*math.sin(t*1.1)*life; GI.pose(**p,t=t); 
    if 'giant' not in USED: USED.add('giant'); GI.show(True); GI.last=GI.lastc=None; GI.pose(**p,t=t)
    st=CUR[0] and 'storm' in CUR[0]['sets']; H=None                             # a hand never goes under the snow: it presses .3 into it and rests there
    for sd,h in p.get('hands',{}).items():
        Q=[np.asarray(q)[:3] for q in list(GI.J[sd]['joints'])+list(GI.J[sd]['tips'])]; lo=min(q[2]-(sgz(q[0],q[1]) if st else gz(q[0],q[1])) for q in Q if st or q[1]<.4) if any(st or q[1]<.4 for q in Q) else 0
        if lo<-.3: H=H or dict(p['hands']); H[sd]={**h,'w':np.asarray(h['w'],float)+A3(0,0,-lo-.3)}
    if H: p['hands']=H; GI.pose(**p,t=t)
    return GI
# ---- frost on a window: melts round warm places, grows from cold ones, water runs down
PS={}
def frost(name,warm=(),bloom=None,drip=0.0,amount=1.0,seed=0):
    d=PS.setdefault(name,{k.split('/')[1]:PN[k] for k in PN.files if k.startswith(name+'/')}); key=(tuple(map(tuple,np.round(np.array(warm,float).reshape(-1,3),3))),bloom,round(drip,3),amount)
    if d.get('key')==key: return
    d['key']=key; A=d['A']*amount; gx,gz_=d['gx'],d['gz']
    for x,z,r in warm:
        if r<=0: continue
        q=np.hypot(gx-x,gz_-z)*(1+.10*np.sin(7*np.arctan2(gz_-z,gx-x)+x)); 
        if drip>0:
            rg=np.random.default_rng(int(abs(x)*100)+3)
            for k in range(7): dx=x+rg.uniform(-.8,.8)*r; l=drip*rg.uniform(.4,1.6); wob=.05*np.sin(gz_*5+k); q=np.minimum(q,np.where((gz_<z)&(gz_>z-r-l),np.abs(gx-dx-wob)/.075*r*.75,9)); q=np.minimum(q,np.hypot(gx-dx-.05*math.sin((z-r-l)*5+k),gz_-(z-r-l))/.12*r*.75)
        A=A*np.clip((q-r*.75)/(r*.45),0,1)
    if bloom is not None and 'B' in d: A=np.maximum(A,d['B']*np.clip((bloom-d['T'])/.16,0,1))
    o=O_[name]; o.data.attributes['frost'].data.foreach_set('value',A.astype(np.float32).ravel()); o.data.update()
FSN=bpy.data.node_groups['FrostSpread'].nodes
def spread(i,c,r):                                                            # frost over walls, floors, stairs: place i (0-3)
    for k in range(3): FSN[f'C{i}'].inputs[k].default_value=float(c[k])
    FSN[f'R{i}'].outputs[0].default_value=float(r)
# ---- snow in the air, snow thrown up, footprints
def cloud(name,n,r,m,sub=1):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); v=np.array([p.co for p in bm.verts]); f=np.array([[q.index for q in x.verts] for x in bm.faces]); bm.free(); me=bpy.data.meshes.new(name); rg=np.random.default_rng(5); me.from_pydata(np.zeros((n*len(v),3)),[],(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,3)); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return dict(o=o,v=v,n=n,r=r*rg.uniform(.5,1.35,n),b=rg.uniform(0,1,(n,3)),w=rg.uniform(0,6.28,(n,3)),s=rg.uniform(.7,1.3,n))
FLK=cloud('Flakes',2600,.042,SNOW,2); BIT=cloud('Bits',900,.075,SNOW)
def snowfall(t,box=26,fall=3.2,wind=(0.6,0),n=2600,size=1.0,center=None,keep=None):
    """Falls in a box in front of the camera; keep(points) -> which of them may be seen (not inside a house)."""
    c=np.asarray(center if center is not None else CAM['p']+(CAM['q']-CAM['p'])/max(1e-6,np.linalg.norm(CAM['q']-CAM['p']))*box*.45); L=A3(box,box,box); d=FLK; v=np.c_[wind[0]*d['s']*t+.5*np.sin(t*1.1+d['w'][:,0]),wind[1]*d['s']*t+.5*np.cos(t*.9+d['w'][:,1]),-fall*d['s']*t]; p=d['b']*L+v; p=c-L/2+np.mod(p-(c-L/2),L); vis=np.arange(d['n'])<n; vis&=np.linalg.norm(p-CAM['p'],axis=1)>2.6
    if keep is not None: vis&=keep(p)
    s=np.where(vis,d['r']*size,0); d['o'].data.vertices.foreach_set('co',(p[:,None]+d['v'][None]*s[:,None,None]).astype(np.float32).ravel()); d['o'].data.update(); d['o'].hide_render=False
OUT=lambda p:p[:,1]<-.9
def bursts(t,L,g=9.0):                                                        # [(start, place, how many, speed, spread)]: lumps of snow or chips of ice that fly up and fall
    d=BIT; p=np.zeros((d['n'],3)); s=np.zeros(d['n']); k=0; on=False
    for t0,c,n,sp,wd in L:
        n=min(n,d['n']-k); i=slice(k,k+n); k+=n; q=t-t0
        if q<0 or q>1.6: continue
        on=True; a=d['w'][i,0]; u=d['b'][i]; v=np.c_[np.cos(a)*wd*u[:,0]*sp,np.sin(a)*wd*u[:,0]*sp,(.35+.65*u[:,1])*sp]; x=np.asarray(c)+v*q+A3(0,0,-.5*g*q*q); land=x[:,2]<c[2]; x[land,2]=c[2]; p[i]=x; s[i]=d['r'][i]*np.where(land,np.clip(1-(q-.7)*1.5,0,1),1)*(.7+1.2*u[:,2])
    d['o'].hide_render=not on
    if on: d['o'].data.vertices.foreach_set('co',(p[:,None]+d['v'][None]*s[:,None,None]).astype(np.float32).ravel()); d['o'].data.update()
GRD=O_['GROUND']; GRV=np.array([v.co for v in GRD.data.vertices]); SGR=O_['SGROUND']; SGV=np.array([v.co for v in SGR.data.vertices])
def interp_ground(V0,x,y,n=None): pass
class Patch:
    """A fine piece of snow where somebody walks. Feet press real holes with a small rim into it, and they stay."""
    def __init__(s,x0,x1,y0,y1,res=.10,ground=None,depth=.20,base=None):
        s.X=np.arange(x0,x1+res/2,res); s.Y=np.arange(y0,y1+res/2,res); s.box=(x0,x1,y0,y1); f=ground or (lambda x,y:gz(x,y)-.15); cx,cy=np.arange(x0,x1+.51,.5),np.arange(y0,y1+.51,.5); H=np.array([[f(x,y) for y in cy] for x in cx]); a=np.array([np.interp(s.Y,cy,r) for r in H]); s.H=np.array([np.interp(s.X,cx,a[:,j]) for j in range(len(s.Y))]).T; s.f=f
        rg=np.random.default_rng(2); n=rg.uniform(-1,1,s.H.shape); 
        for _ in range(3): n=(n+np.roll(n,1,0)+np.roll(n,-1,0)+np.roll(n,1,1)+np.roll(n,-1,1))/5
        gx,gy=np.meshgrid(s.X,s.Y,indexing='ij'); ed=np.clip(np.minimum(np.minimum(gx-x0,x1-gx),np.minimum(gy-y0,y1-gy))/1.2,0,1); s.H=s.H+n*.05*ed+(-.10*(1-ed)); s.gx,s.gy,s.ed=gx,gy,ed; s.depth=depth; nx,ny=s.H.shape; id_=np.arange(nx*ny).reshape(nx,ny); me=bpy.data.meshes.new('patch'); me.from_pydata(np.c_[gx.ravel(),gy.ravel(),s.H.ravel()],[],np.stack([id_[:-1,:-1],id_[1:,:-1],id_[1:,1:],id_[:-1,1:]],-1).reshape(-1,4)); me.materials.append(SNOW); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); s.o=bpy.data.objects.new('patch',me); sc.collection.objects.link(s.o); s.base=base or 'g'; s.o.hide_render=True
    def z(s,x,y): i=clamp((x-s.X[0])/(s.X[1]-s.X[0]),0,len(s.X)-1); j=clamp((y-s.Y[0])/(s.Y[1]-s.Y[0]),0,len(s.Y)-1); return float(s.H[int(i),int(j)])
    def show(s,prints):                                                        # prints: [(x,y,heading,half width,half length,how deep 0..1)]
        H=s.H.copy()
        for pr_ in [q for q in prints if q[0]=='path']:                          # something heavy drags itself through deep snow: ('path', points, half width)
            Q=np.asarray(pr_[1],float); w=pr_[2]; d=np.full(H.shape,1e9)
            for (ax,ay),(bx,by) in zip(Q[:-1],Q[1:]):
                L2=max(1e-9,(bx-ax)**2+(by-ay)**2); u=np.clip(((s.gx-ax)*(bx-ax)+(s.gy-ay)*(by-ay))/L2,0,1); d=np.minimum(d,np.hypot(s.gx-ax-u*(bx-ax),s.gy-ay-u*(by-ay)))
            n1=.5+.5*np.sin(s.gx*1.7+1.3*np.sin(s.gy*1.1))*np.sin(s.gy*1.9+1.1*np.sin(s.gx*.8)); d=d+.35*(n1-.5); H-=s.depth*np.clip(1-(d/w)**4,0,1)*(.85+.3*n1); H+=s.depth*.55*np.exp(-((d-w*1.28)/(.24*w))**2)*(.45+.9*n1)
        for x,y,h,w,l,k in [q for q in prints if q[0]!='path']:
            if k<=0: continue
            r=max(w,l)*1.5+.3; i0,i1=np.searchsorted(s.X,(x-r,x+r)); j0,j1=np.searchsorted(s.Y,(y-r,y+r)); 
            if i1<=i0 or j1<=j0: continue
            gx,gy=s.gx[i0:i1,j0:j1]-x,s.gy[i0:i1,j0:j1]-y; c,sn=math.cos(h),math.sin(h); a=np.abs(gx*c+gy*sn)/w; b=np.abs(-gx*sn+gy*c)/l; q=(a**6+b**6)**(1/6); dn=np.clip((1.12-q)/.16,0,1); rim=np.exp(-((q-1.28)/.13)**2)*.33; dp=s.depth*(w/.52)**.6; S=H[i0:i1,j0:j1]; H[i0:i1,j0:j1]=np.minimum(S,s.H[i0:i1,j0:j1]-dp*k*dn)*(dn>0)+(S+rim*dp*k)*(dn<=0)
        s.o.hide_render=False; s.o.data.vertices.foreach_set('co',np.c_[s.gx.ravel(),s.gy.ravel(),H.ravel()].astype(np.float32).ravel()); s.o.data.update()
def open_ground(p):                                                            # the coarse ground makes room for a fine piece
    ob,V0=(GRD,GRV) if p is None or p.base=='g' else (SGR,SGV); v=V0.copy()
    if p is not None: 
        off=A3(0,0,0) if p.base=='g' else np.array(ob.matrix_world.translation); x0,x1,y0,y1=p.box; m=(v[:,0]+off[0]>x0+.3)&(v[:,0]+off[0]<x1-.3)&(v[:,1]+off[1]>y0+.3)&(v[:,1]+off[1]<y1-.3); v[m,2]-=1.6
    ob.data.vertices.foreach_set('co',v.astype(np.float32).ravel()); ob.data.update()
def steps_of(walk,k,t0=None,pose=None,name=None):
    """Where a walk (or any function t -> (pose, loc, yaw)) puts its feet: [(time, x, y, heading, half width, half length)]"""
    pr=Person.__new__(Person); pr.k=k; pr.sole=np.array([[x,y,-LEGL] for x in(-.49,.49) for y in(-.79,.59)]); pr.extra=[]; f=walk.at if isinstance(walk,Walk) else walk; a,b=(walk.t0,walk.t1) if isinstance(walk,Walk) else t0; out=[]; down={'L':None,'R':None}; n=int(round((b-a)*FPS))
    for i in range(n+1):
        t=a+i/FPS; p,l,y=f(t); l=np.array(l,float); z0=l[2]; l[2]=0; pr.solve(p,l,y)
        for sd,q in pr.soles.items():
            lo=q[:,2].min()<.05*k
            if lo and down[sd] is None: down[sd]=t
            if lo and (down[sd] is not None) and (q[:,2].max()-q[:,2].min())<.22*k:
                c=q.mean(0); last=[o for o in out if o[6]==sd][-1:]
                if not last or math.hypot(last[0][1]-c[0],last[0][2]-c[1])>.45*k: out.append((down[sd],c[0],c[1],y,.52*k,.74*k,sd))
            if not lo: down[sd]=None
    return [o[:6] for o in out]
def pressed(steps,t): return [(x,y,h,w,l,clamp((t-t0)/.10)) for t0,x,y,h,w,l in steps if t>=t0]
# ---- draw one picture
NFR=0; EXPO=G.get('exp',.35)
def begin(s):
    for c in sc.collection.children:
        if c.name in COLS: c.hide_render=c.name not in s['sets'] and c.name not in('props','giant','misc')
    setsky(s['sky']); [spread(i,(0,0,-999),-50) for i in range(4)]; O_['HLampLight'].data.energy=800; O_['DoorL'].rotation_euler=O_['DoorR'].rotation_euler=(0,0,0); O_['T_sash'].location.z=0; O_['N_sash'].location.z=FZ; O_['N'].location.z=FZ; O_['S1'].location.z=0
    if 'patch' in s: s['P']=s.get('P') or s['patch'](); open_ground(s['P'])
    else: open_ground(None)
    for n in('key','rim','fill'): light(n,(0,0,50),(0,0,0),0)
    FLK['o'].hide_render=BIT['o'].hide_render=True
    if s.get('setup') and 'D' not in s: s['D']=s['setup']()
def scene_at(f):
    t=f/FPS; s=next((x for x in SHOTS if x['t0']<=t<x['t1']-1e-6),SHOTS[-1]); 
    if CUR[0] is not s:
        for x in SHOTS:
            if x.get('P'): x['P'].o.hide_render=True
        begin(s); CUR[0]=s
    before=set(USED); USED.clear(); keep=before; PUFFS_USED[0]=0
    for o in PUFFS: o.hide_render=True
    for n in keep:                                                             # everything stays hidden unless this picture asks for it
        if isinstance(n,tuple): (PROPS.get(n[1]) or COPY.get(n[1])).hide_render=True
    ex=s.get('exp',0); sc.view_settings.exposure=EXPO+ex; s['t']=t; run=lambda:s['fn'](t,s.get('D')) if s.get('setup') else s['fn'](t); c0=CAM.get('p'); run()
    if np.linalg.norm(CAM['p']-c0)>.02: PUFFS_USED[0]=0; run()       # somebody may look into the camera: once more, now that it is in place
    if s.get('P') and 'prints' in s: s['P'].show(s['prints'](t,s.get('D')))
    for n in keep-USED:
        if n=='giant': GI.show(False)
        elif not isinstance(n,tuple): P[n].show(False)
    for n in USED:
        if n=='giant': pass
        elif not isinstance(n,tuple) and n not in keep: P[n].show(True)
    return s
