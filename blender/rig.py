# The people, alive in Blender: six stiff parts moved by real human movement (blender/moves) or by hand, feet that never slide or sink, hands that reach
# an exact place, eyes and mouths that change. Runs after kit.py. Z up; a person with yaw 0 looks to -Y and has their left hand at +X. 5.2 units tall at scale 1.
PEOPLE_DIR=G['dir']+'/people/'; MV=np.load(G['dir']+'/quaternius.npz'); MVC={}; FPS=30
I3=np.eye(3)
def rx(a): c,s=math.cos(a),math.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=math.cos(a),math.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a): c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
D2=math.pi/180
def clamp(x,a=0.0,b=1.0): return a if x<a else b if x>b else x
def smooth(x): x=clamp(x); return x*x*(3-2*x)
def ramp(t,a,b): return smooth((t-a)/max(1e-6,b-a))                           # 0 before a, 1 after b, soft at both ends
def snap(t,a,d=.18,over=.10):                                                 # a quick move that shoots a little past its place and settles
    u=(t-a)/d
    return 0.0 if u<=0 else 1+over*math.exp(-3.2*(u-1))*math.sin((u-1)*5.5) if u>=1 else (lambda k:k*(1+over*0))(1-(1-u)**3)
def nrm(v): v=np.asarray(v,float); return v/max(1e-9,np.linalg.norm(v))
def orth(M): U,_,Vt=np.linalg.svd(M); return U@Vt
def slerp(A,B,w):                                                             # between two turns, the short way
    if w<=0: return A
    if w>=1: return B
    Rl=A.T@B; c=clamp((np.trace(Rl)-1)/2,-1,1); a=math.acos(c)
    if a<1e-5: return A
    if a>3.10: return orth(A*(1-w)+B*w+1e-4*rz(1))
    k=np.array([Rl[2,1]-Rl[1,2],Rl[0,2]-Rl[2,0],Rl[1,0]-Rl[0,1]])/(2*math.sin(a)); return A@axang(k,a*w)
def axang(k,a): x,y,z=k; K=np.array([[0,-z,y],[z,0,-x],[-y,x,0]]); return I3+math.sin(a)*K+(1-math.cos(a))*K@K
def limb(d,side):                                                             # turn of a stiff limb that hangs along -Z so that it points along d; no jumps on the way up
    x,y,z=nrm(d); r=math.asin(clamp(x,-1,1)); p=math.atan2(-y,-z); c=math.cos(r)
    if c<.35: p*=smooth(c/.35)
    return _limb(p,r)
def _limb(p,r):                                                               # first out to the side by r (about the front axis), then forward by p
    A=np.array([[math.cos(r),0,-math.sin(r)],[0,1,0],[math.sin(r),0,math.cos(r)]])                        # (0,0,-1) -> (sin r,0,-cos r)
    B=np.array([[1,0,0],[0,math.cos(p),math.sin(p)],[0,-math.sin(p),math.cos(p)]]); return B@A          # -> (sin r,-cos r sin p,-cos r cos p)
ARMX,HIPZ,SHZ,LEGL=1.0,2.0,4.0,2.0
def fixarm(d,s):                                                              # an arm never cuts into the chest: hanging it stays outside, held forward it may turn in a little
    x,y,z=nrm(d); x*=s; fwd=clamp((-y-.35)/.4); lim=.03-.42*fwd; x=max(x,lim); return nrm((x*s,y,z))
def move(name,t,loop=True,speed=1.0):
    """The pose of one real movement at time t (seconds)."""
    if name not in MVC: MVC[name]={k.split('/')[1]:MV[k].astype(float) for k in MV.files if k.startswith(name+'/')}
    Q=MVC[name]; n=len(Q['T'])-1; f=t*speed*FPS; f=f%n if loop else clamp(f,0,n-1e-4); i=int(f); u=f-i; j=min(i+1,n); L=lambda k:Q[k][i]*(1-u)+Q[k][j]*u; o={'T':orth(L('T')),'H':orth(L('H')),'air':float(L('air'))}
    for s,sg in(('L',1),('R',-1)):
        o['a'+s]=limb(fixarm(L('a'+s),sg),sg); d=nrm(L('l'+s)); d=nrm((sg*clamp(d[0]*sg,0,.14),d[1],d[2])); o['l'+s]=limb(d,sg); o['d'+s]=float(L('d'+s))
    return o
def rest(): return {'T':I3,'H':I3,'aL':limb((.06,0,-1),1),'aR':limb((-.06,0,-1),-1),'lL':I3,'lR':I3,'dL':0.,'dR':0.,'air':0.}
def mix(p,q,w,only=None):                                                     # p -> q by w; only: which parts ('aL','aR','T','H',...)
    w=clamp(w); o=dict(p)
    for k in(only or p):
        o[k]=p[k]*(1-w)+q[k]*w if isinstance(p[k],float) else slerp(p[k],q[k],w)
    return o
def tone(p,k,only=('T','H','aL','aR')):                                       # less of a movement (a calm version): towards rest
    return mix(rest(),p,k,None) if only is None else mix(p,rest(),1-k,only)
def arm(p,side,d,w=1.0):                                                      # point an arm: d in the chest's own frame, x is outwards, -y forward, z up
    sg=1 if side=='L' else -1; o=dict(p); o['a'+side]=slerp(p['a'+side],limb((d[0]*sg,d[1],d[2]),sg),clamp(w)); return o
def lean(p,pitch=0,roll=0,yaw=0,w=1.0): o=dict(p); o['T']=slerp(p['T'],rz(yaw*D2)@rx(pitch*D2)@ry(roll*D2)@p['T'],w); return o   # pitch + = forward
def head(p,yaw=0,pitch=0,roll=0,w=1.0): o=dict(p); o['H']=slerp(p['H'],rz(yaw*D2)@rx(pitch*D2)@ry(roll*D2),w); return o          # yaw + = to their own left, pitch + = down
# ---- one person
FACE_IMG={}
def faceimg(key):
    if key not in FACE_IMG:
        f=PEOPLE_DIR+'face_'+key+'.png'; assert os.path.exists(f),'no face '+key; im=bpy.data.images.load(f,check_existing=True); FACE_IMG[key]=im
    return FACE_IMG[key]
class Person:
    def __init__(s,who,scale=1.0,name=None):
        s.who,s.k,s.name=who,scale,name or who; bf=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=PEOPLE_DIR+who+'.glb',import_shading='NORMALS'); new=[o for o in bpy.data.objects if o not in bf]; s.parts={}; s.face=None; s.obs=[]
        for o in new:
            if o.type!='MESH': continue
            o.parent=None; j=o.name.split('__')[0]; o.name=s.name+'_'+o.name; s.parts.setdefault(j,[]).append(o); s.obs.append(o); o.matrix_world=mu.Matrix(); 
            for m in o.data.materials:
                b=m and m.node_tree and m.node_tree.nodes.get('Principled BSDF')
                if b: b.inputs['Specular IOR Level'].default_value=.32
            if '_face' in o.name: s._facemat(o)
        for o in [o for o in new if o.type!='MESH']: bpy.data.objects.remove(o)
        wide=any(m.dimensions.y>1.2 for m in s.parts['legL']); s.sole=np.array([[x,y,-LEGL] for x in(-.49,.49) for y in((-.79,.59) if wide else(-.5,.5))]); s.prints=[]; s.M=np.eye(4); s.extra=[]; s.frozen=None
    def _facemat(s,o):
        m=o.data.materials[0].copy(); o.data.materials[0]=m; nt=m.node_tree; L=nt.links; b=nt.nodes['Principled BSDF']; tc=node(nt,'ShaderNodeTexCoord'); sp=node(nt,'ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sp.inputs[0])
        f=lambda op,a,c,c3=None:(lambda n:([L.new(q,n.inputs[k]) if hasattr(q,'links') else setattr(n.inputs[k],'default_value',q) for k,q in enumerate((a,c,c3)) if q is not None],n.outputs[0])[-1])(node(nt,'ShaderNodeMath',operation=op))
        x,y,z=sp.outputs; r=f('SQRT',f('ADD',f('MULTIPLY',x,x),f('MULTIPLY',y,y)),None); u=f('MULTIPLY_ADD',f('DIVIDE',x,r),.5,.5); v=f('DIVIDE',z,1.2); cb=node(nt,'ShaderNodeCombineXYZ'); L.new(u,cb.inputs[0]); L.new(v,cb.inputs[1])
        im=node(nt,'ShaderNodeTexImage'); im.extension='CLIP'; im.interpolation='Cubic'; im.name='face'; im.image=faceimg('blank__'); L.new(cb.outputs[0],im.inputs[0]); fr=f('MULTIPLY',im.outputs['Alpha'],f('LESS_THAN',y,f('MULTIPLY',r,-.17)))
        old=b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].links else None; mx=node(nt,'ShaderNodeMix',data_type='RGBA'); L.new(fr,mx.inputs[0]); 
        if old: L.new(old,mx.inputs[6])
        else: mx.inputs[6].default_value=b.inputs['Base Color'].default_value
        L.new(im.outputs['Color'],mx.inputs[7]); L.new(mx.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.55; s.face=im; s.facekey=None
    def setface(s,key):
        if key!=s.facekey: s.face.image=faceimg(key); s.facekey=key
    def add(s,joint,o,M=None):                                                # something worn or held: follows that joint ('head','torso','armL','armR',...); M = its place there
        s.extra.append([joint,o,np.eye(4) if M is None else np.asarray(M,float)]); return o
    def show(s,v): 
        for o in s.obs+[e[1] for e in s.extra]: o.hide_render=not v
    def solve(s,p,loc,yaw,ground=None,feet=True):
        """World matrices of all joints for a pose. The lowest corner of the feet stands exactly on the ground (loc z), plus the pose's own time in the air."""
        T=p['T']; J={}; hip=np.array([0,0,HIPZ]); a4=lambda Rm,t:np.vstack([np.c_[Rm,t],[0,0,0,1]])
        J['torso']=a4(T,hip-T@hip); J['head']=a4(T@p['H'],hip+T@np.array([0,0,3.96-HIPZ])); low=[]
        for sd,sg in(('L',1),('R',-1)):
            J['arm'+sd]=a4(T@p['a'+sd],hip+T@np.array([sg*ARMX,0,SHZ-HIPZ])); R_=p['l'+sd]; up=min(.62,p['d'+sd]*1.7); t=hip+np.array([sg*.5,0,0])+R_@np.array([0,0,up]); J['leg'+sd]=a4(R_,t); low.append((s.sole@R_.T+t))
        z=min(q[:,2].min() for q in low); off=(-z if feet else 0)+p['air']*.75+p.get('up',0.); A=np.eye(4); A[:3,:3]=rz(yaw)*s.k; A[:3,3]=np.asarray(loc,float); O=np.eye(4); O[2,3]=off; B_=A@O
        s.M=B_; s.J={k:B_@m for k,m in J.items()}; s.soles={sd:(q+[0,0,off])@A[:3,:3].T+A[:3,3] for sd,q in zip('LR',low)}; return s.J
    def apply(s):
        for j,m in s.J.items():
            q=mu.Matrix(m.tolist())
            for o in s.parts.get(j,()): o.matrix_world=q
        for j,o,M in s.extra: o.matrix_world=mu.Matrix((s.J[j]@M).tolist())
    def hand(s,side): return (s.J['arm'+side]@np.array([.5 if side=='L' else -.5,0,-2,1]))[:3]      # middle of the palm end
    def shoulder(s,side,p,loc,yaw): J=s.solve(p,loc,yaw); return J['arm'+side][:3,3]
    def reach(s,p,side,target,loc,yaw,w=1.0,slide=None):
        """Points an arm so that its hand comes to `target` (world). slide: a direction (world, flat) he may step along so the palm ends exactly there. Returns (pose, loc)."""
        sg=1 if side=='L' else -1; loc=np.array(loc,float); tg=np.asarray(target,float); q=p
        for _ in range(4):
            s.solve(q,loc,yaw); T=s.J['torso'][:3,:3]/s.k; sh=s.J['arm'+side][:3,3]; d=T.T@(tg-sh)/s.k; L=np.linalg.norm(d); o=math.asin(clamp(.5/max(L,.51))); d=nrm(d); ax=T.T@np.array([0,0,1.]); e=nrm(np.cross(d,[0,0,1.]) if abs(d[2])<.9 else np.array([sg,0,0]))*1.0
            R_=limb(d,sg)                                                    # the box hangs half a unit outside its joint: turn it in by that much so the palm's middle hits the place
            for _ in range(5): m=R_@np.array([sg*.5,0,-2.0]); er=nrm(m); R_=orth(axang(*_arc(er,d)))@R_
            q=dict(p); q['a'+side]=slerp(p['a'+side],R_,clamp(w))
            if slide is not None:
                s.solve(q,loc,yaw); miss=tg-s.hand(side); u=nrm(slide); loc=loc+u*float(miss@u)*clamp(w)
        return q,loc
def _arc(a,b): k=np.cross(a,b); n=np.linalg.norm(k); return (np.array([1.,0,0]),0.0) if n<1e-7 else (k/n,math.atan2(n,float(a@b)))
# ---- walking: the ground covered belongs to the planted foot, so nothing can slide
GAITS={}
HEEL,TOE=-.59,.79
STYLES={'walk':dict(sec=.80,reach=25,stance=.5,lift=.26,hop=0,up='Walk_Loop',tw=.55),'stroll':dict(sec=1.0,reach=20,stance=.5,lift=.20,hop=0,up='Walk_Formal_Loop',tw=.5),'carry':dict(sec=.86,reach=23,stance=.5,lift=.24,hop=0,up='Walk_Carry_Loop',tw=.6),
 'sneak':dict(sec=1.1,reach=18,stance=.5,lift=.34,hop=0,up='Crouch_Fwd_Loop',tw=.7),'run':dict(sec=.52,reach=40,stance=.38,lift=.62,hop=.34,up='Sprint_Loop',tw=.55),'jog':dict(sec=.60,reach=34,stance=.42,lift=.50,hop=.22,up='Jog_Fwd_Loop',tw=.6),'march':dict(sec=.9,reach=26,stance=.5,lift=.40,hop=0,up='Zombie_Walk_Fwd_Loop',tw=.5)}
def gait(name):
    """One loop of steps for stiff legs. The legs are worked out so that a foot stands still while the body rolls over it from heel to toe; chest, head and arms come from the real movement, in step."""
    if name in GAITS: return GAITS[name]
    o=STYLES[name]; N_=96; m=o['reach']*D2; st=o['stance']; at=lambda th:(lambda c:c*math.cos(th)+LEGL*math.sin(th)-c)(HEEL if th>0 else TOE)
    def theta(x):
        a,b=-m,m
        for _ in range(40):
            c=(a+b)/2
            if at(c)<x: a=c
            else: b=c
        return (a+b)/2
    span=at(m)-at(-m)
    def leg(u):
        u%=1.0
        if u<st: return theta(at(m)-span*u/st),0.0
        q=(u-st)/(1-st); return -m+2*m*(q*q*(3-2*q)),o['lift']*max(0,math.sin(math.pi*q))**.6
    Q=[move(o['up'],i/FPS) for i in range(len(MV[o['up']+'/T'])-1)]; fw=[math.atan2(-(q['lL']@np.array([0,0,-1.]))[1],-(q['lL']@np.array([0,0,-1.]))[2]) for q in Q]; k0=int(np.argmax(fw)); sec=(len(Q))/FPS; P=[]
    for i in range(N_):
        u=i/N_; p=move(o['up'],k0/FPS+u*sec); p['T']=slerp(I3,p['T'],o['tw']); 
        for sd,sg,du in(('L',1,0),('R',-1,.5)): th,up=leg(u+du); p['l'+sd]=_limb(th,0); p['d'+sd]=up/1.7
        h=max(0,1-st*2)/2; fl=0
        if h>0: v=(u%.5); fl=(v-st)/(.5-st) if v>st else 0
        p['air']=o['hop']*4*fl*(1-fl)/.75 if fl>0 else 0.; P.append(p)
    GAITS[name]=(P,np.linspace(0,span/st,N_+1),o['sec']); return GAITS[name]
class Walk:
    """Along points with times: keys=[(seconds,(x,y,z)),...]. Eases in and out, turns into the bends, legs match the ground covered exactly."""
    def __init__(s,keys,name='walk',k=1.0,turn0=None,turn1=None,soft=.35,phase=0.0):
        s.k=k; s.t0,s.t1=keys[0][0],keys[-1][0]; X=np.array([p for _,p in keys],float); s.n=max(2,int(round((s.t1-s.t0)*FPS))); n=s.n; T=np.array([t for t,_ in keys]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X[:,:2],axis=0),axis=1))]
        S_=np.linspace(0,L[-1],400); C=np.stack([np.interp(S_,L,X[:,i]) for i in range(3)],1); w=max(1,int(400*min(.10,1.2*k/max(L[-1],1e-6)))); ker=np.hanning(2*w+3)[1:-1]; ker/=ker.sum(); pad=np.pad(C[:,:2],((w+0,w+0),(0,0)),mode='edge'); C[:,:2]=np.stack([np.convolve(np.pad(C[:,i],(w,w),mode='reflect',reflect_type='odd'),ker,'valid') for i in(0,1)],1)[:400]
        l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C[:,:2],axis=0),axis=1))]; tt=np.linspace(s.t0,s.t1,n+1); d=np.interp(tt,T,L/L[-1]); u=(tt-s.t0)/(s.t1-s.t0); e=soft*.5
        if e>0:                                                               # start and stop softly
            q=lambda x:np.where(x<e,x*x/(2*e),np.where(x>1-e,1-e-(1-x)**2/(2*e),x-e/2)); d=np.interp(q(u)/q(np.array([1.0]))[0],u,d) if len(keys)>2 else q(u)/q(np.array([1.0]))[0]
        s.dist=d*l[-1]; s.pos=np.stack([np.interp(s.dist,l,C[:,i]) for i in range(3)],1); s.pos[:,2]=np.interp(d*L[-1],L,X[:,2]) if len(keys)>2 else s.pos[:,2]
        g=np.gradient(np.stack([np.interp(np.linspace(0,l[-1],400),l,C[:,i]) for i in(0,1)],1),axis=0); yw=np.unwrap(np.arctan2(g[:,0],-g[:,1])); s.yaw=np.interp(s.dist,np.linspace(0,l[-1],400),yw)
        P,D,sec=gait(name); s.P,s.D=P,D; v=np.gradient(s.dist)*FPS/k; full=D[-1]/sec; s.speed=full*k; s.hurry=float(v.max()/full); s.amp=np.clip(v/(full*.55),0,1); ph=phase*D[-1]; s.ph=[]
        for i in range(n+1): s.ph.append(ph); a=max(.30,s.amp[i]); ph+=(s.dist[min(i+1,n)]-s.dist[i])/k/a
        w_=min(8,n//3)
        for tv,rng in((turn0,range(0,w_+1)),(turn1,range(n-w_,n+1))):
            if tv is None: continue
            for i in rng: u_=smooth((w_-i)/w_ if tv is turn0 and i<=w_ else (i-(n-w_))/w_); dlt=(tv-s.yaw[i]+math.pi)%(2*math.pi)-math.pi; s.yaw[i]+=dlt*u_
    def at(s,t,idle=None):
        f=clamp((t-s.t0)*FPS,0,s.n); i=int(f); u=f-i; j=min(i+1,s.n); L=lambda a:a[i]*(1-u)+a[j]*u; d=(s.ph[i]*(1-u)+s.ph[j]*u)%s.D[-1]; m=int(np.searchsorted(s.D,d,'right'))-1; m=min(m,len(s.P)-1); w=(d-s.D[m])/max(1e-9,s.D[m+1]-s.D[m]); p=mix(s.P[m],s.P[(m+1)%len(s.P)],w); a=L(s.amp); q=idle or rest(); p=mix(q,p,a)
        return p,L(s.pos),L(s.yaw)
# ---- faces: mouth shapes from the letters, blinks, where the eyes go
WORDS=json.load(open(G['dir']+'/words.json'))['words'] if os.path.exists(G['dir']+'/words.json') else []
VIS={**{c:'bigD' for c in 'a'},**{c:'smallD' for c in 'eiyrdntslkgzcxhjq'},**{c:'o' for c in 'ouw'},**{c:'dash' for c in 'mbpfv'}}
def mouth(t,on=True):                                                         # the mouth for the story's voice at time t; None = closed
    if not on: return None
    for i,x in enumerate(WORDS):
        if x['t']>t+.001: break
        e=x['end']
        if x['t']<=t<e+.03:
            ls=[c for c in x['w'].lower() if c in VIS]; ls=[c for k,c in enumerate(ls) if k==0 or VIS[c]!=VIS[ls[k-1]]] or ['e']; n=max(1,min(len(ls),int(round((e-x['t'])/.085)))); k=min(n-1,int((t-x['t'])/max(.05,e+.03-x['t'])*n)); return VIS[ls[int(k*len(ls)/n)]]
    return None
def blink(t,seed=0):                                                          # three pictures every 2 to 4 seconds
    q=(t+seed*1.37)/2.9; i=math.floor(q); o=random.Random(i*7919+seed).uniform(.1,.85); return 0<=(q-i-o)*2.9<.1
def facekey(ex,t,talk=False,look='',seed=0,closed='',tears=False):
    m=mouth(t) if talk else None; m='o' if m=='bigD' and ex not in('bigHappy','laugh','happyArcs','dotSmile','smug') else m; m='o' if m=='smallD' and ex in('worried','shock') else m; locked=ex in('scream','nervous','hollowShock','grittedAngry')
    if tears: return f'{ex}_smallD_t' if m and m!='dash' else f'{ex}__t'
    if blink(t,seed) and ex not in('scream',): return f'{ex}__b'
    return f'{ex}_{"" if locked else (m or closed)}_{look}'
