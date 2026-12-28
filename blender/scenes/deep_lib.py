# Shared by all shots of "How Deep Can You Go?": acting tools, the cliff and the sea, the black shaft, Klerk who dives and swims, the scuba diver, bubbles, fish, the light under water.
A=np.array; FAST=G.get('fast',0); LIB=open(HERE+'/scenes/winter_lib.py',encoding='utf-8').read(); INTRO=open(HERE+'/scenes/winter_intro.py',encoding='utf-8').read(); part=lambda a,b:INTRO[INTRO.index(a):INTRO.index(b)]; lib=lambda a,b:LIB[LIB.index(a):LIB.index(b)]
WORDS[:]=json.load(open(HERE+'/../projects/deep/words.json'))['words']; A3=lambda *v:np.array(v,float); GD=dict(mouth=0.,soft=0.,gaze=(0,0),roll=0.,wind=.35); MISS=[]
exec(compile(lib('def lerp','NAMES=['),'lib1','exec')); exec(compile(lib('def cam_','SHOTS=[]'),'lib2','exec')); exec(compile(lib('def mk(','REDY,'),'lib3','exec')); exec(compile(lib('class Rope','class Sheet'),'lib6','exec')); exec(compile(lib('KEY_=lamp','# ---- snow in'),'lib4','exec')); SHOTS=[]
def shot(a,b):
    def w(c): o=c(); o.a,o.b=a,b; SHOTS.append(o); SHOTS.sort(key=lambda q:q.a); return c
    return w
def slim(P):                                                                       # the top of the legs is a little thinner, so that a leg swung far back never comes out through the sweater
    for j in('legL','legR'):
        for o in P.parts[j]:
            o.data=o.data.copy()
            for v in o.data.vertices: u=clamp((v.co.z+.75)/.75); v.co.y*=1-.42*u*u*(3-2*u)
    for j,sg in(('armL',1),('armR',-1)):                                           # and the shoulder is rounded off on the side of the neck
        for o in P.parts[j]:
            o.data=o.data.copy()
            for v in o.data.vertices: u=clamp((v.co.z+.35)/.6); m_=.05+.27*u*u*(3-2*u); v.co.x=sg*max(v.co.x*sg,m_); v.co.y*=1-.30*u*u*(3-2*u)
K=Person('kit',1.0,'KLERK'); GR=41.0; slim(K)                                              # gravity: 1 unit is 24 cm
def whole(P,p,hip,Rm=I3,k=1.0):
    """a person in the air or in the water: the hips are at `hip`, Rm turns the whole body"""
    P.k=k
    P.solve(p,(0,0,0),0,feet=False); T0=np.eye(4); T0[:3,3]=(0,0,-HIPZ*P.k); T1=np.eye(4); T1[:3,:3]=Rm; T1[:3,3]=hip; M=T1@T0; P.J={n:M@j for n,j in P.J.items()}; P.M=M@P.M; P.apply(); P.show(True)
def hipof(P): return (P.M@A([0,0,HIPZ,1]))[:3]
# ==== strokes: arms sweep from far ahead out to the hips, come back close to the chest, then he glides
SW=33.0                                                                            # pictures for one stroke
_AK=((0.,(.46,-.14,1)),(.13,(.90,-.28,.62)),(.25,(1,-.14,-.35)),(.38,(.36,-.12,-1)),(.54,(.42,-.75,-.55)),(.70,(.60,-.80,.20)),(.86,(.66,-.36,.95)),(1.0,(.46,-.14,1)))
def _strokes():                                                                    # the way of the arm as a round loop; the sleeve is carried along it without ever flipping, and the twist that is left over is spread over the whole stroke
    N=360; u=np.arange(N)/N; T=[q[0] for q in _AK]; D=np.stack([np.interp(u,T,[nrm(A(q[1],float))[i] for q in _AK]) for i in range(3)],1); x=np.arange(-40,41); w=np.exp(-(x/17.)**2); w/=w.sum(); D=np.stack([np.convolve(np.r_[D[-40:,i],D[:,i],D[:40,i]],w,'valid') for i in range(3)],1); D/=np.linalg.norm(D,axis=1)[:,None]
    def turn(a,b): k=np.cross(a,b); c=float(a@b); K_=A([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); return I3+K_+K_@K_/(1+c)
    i0=int(np.argmin(D[:,2])); R0=turn(A([0,0,-1.]),D[i0]); F=[R0]
    for i in range(N): F.append(turn(D[(i0+i)%N],D[(i0+i+1)%N])@F[-1])
    H=R0.T@F[-1]; h=math.atan2(H[1,0],H[0,0]); out=[None]*N
    q=math.pi/2; KEYS=[(0,0.)]                                                      # hanging, pointing ahead and straight up, the sleeve stands square beside the chest and the head
    for ax,C in((A([0,-1.,0]),_limb(q,0)),(A([0,0,1.]),ry(math.pi))):
        i=(int(np.argmax(D@ax))-i0)%N; Q=(turn(ax,D[(i0+i)%N])@C).T@F[i]; r=math.atan2(Q[1,0],Q[0,0]); t0=KEYS[-1][1]; KEYS.append((i,t0+(r-t0+q/2)%q-q/2))
    t0=KEYS[-1][1]; KEYS.append((N,h+2*math.pi*round((t0-h)/(2*math.pi))))
    for i in range(N): out[(i0+i)%N]=F[i]@rz(-float(keyf(i,[(k,[v]) for k,v in KEYS])[0]))
    return out
_ST=_strokes(); _MX=np.diag([-1.,1,1])
def smoothstroke(u,sg): q=(u%1.0)*360; i=int(q); R_=slerp(_ST[i%360],_ST[(i+1)%360],q-i); return R_ if sg>0 else _MX@R_@_MX
def stroke(f,ph=0.0,amp=1.0,kick=.34):
    u=((f/SW)+ph); p=dict(rest()); p['aL']=smoothstroke(u,1); p['aR']=smoothstroke(u,-1); s=math.sin(2*math.pi*(u*2)); p['lL']=_limb(kick*s*amp,.05); p['lR']=_limb(-kick*s*amp,-.05); w=2*math.pi*u; p=lean(p,-4+5*math.sin(w+.6)); return p
def surge(f,ph=0.0): u=(f/SW)+ph; return (u*SW)+SW*.075*(-math.cos(2*math.pi*(u-.18)))                      # how far he has come, in "pictures": quicker after every pull
# ==== the scuba diver
def rubber(P,c='#15181c'):
    m=mat('neo_'+P.name,c,.55)[0]
    for j,L in P.parts.items():
        if j!='head': 
            for o in L: o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(m)
def scuba(P,tank='#f2b51d'):
    rubber(P,'#34526e'); Y_=mat('stripe','#f2b51d',.5)[0]; b=B(); [b.box((s*.885,0,3.05),(.24,.90,1.5),Y_) for s in(-1,1)]; b.box((0,-.43,3.78),(1.7,.12,.20),Y_); P.add('torso',mk(b,'stripe_'+P.name)); b=B(); T_=mat('tank',tank,.28,Metallic=.3,Coat_Weight=.6)[0]; D_=mat('rub','#0c0d0f',.6)[0]; C_=mat('chr','#c9ccd2',.2,Metallic=1.0)[0]
    b.cone((0,.98,2.35),.50,1.55,T_,24,r2=.50); b.blob((0,.98,3.9),(.50,.50,.32),T_,2,0); b.cone((0,.98,4.1),.13,.28,C_,12,r2=.13); [b.box((0,.98,z),(1.12,1.10,.13),D_) for z in(2.65,3.55)]; [b.box((s*.62,-.52,3.1),(.26,.12,1.9),D_) for s in(-1,1)]; b.box((0,-.52,2.55),(2.0,.12,.24),D_); P.add('torso',mk(b,'tank_'+P.name))
    b=B(); b.box((0,-.60,.74),(1.02,.22,.50),D_); b.box((0,-.72,.74),(.86,.06,.36),mat('maskg','#7fd8ff',.04,Coat_Weight=1.0)[0]); b.box((0,0,.74),(1.30,1.28,.13),D_); b.cone((0,-.64,.34),.17,.26,D_,14,ax=mu.Matrix.Rotation(math.pi/2,4,'X')); P.add('head',mk(b,'mask_'+P.name))
    F_=mat('fin','#f2b51d',.45)[0]
    for sd in 'LR': b=B(); b.box((0,-1.15,-1.93),(.86,1.9,.10),F_); b.box((0,-.35,-1.80),(.96,.7,.30),D_); P.add('leg'+sd,mk(b,'fin_'+P.name+sd))
    r=Rope(14,.055,D_,'hose_'+P.name); P.hose=r; return P
def hose(P): a=(P.J['torso']@A([.12,.98,4.35,1]))[:3]; c=(P.J['torso']@A([1.25,.35,4.55,1]))[:3]; d=(P.J['head']@A([.62,-.62,.40,1]))[:3]; e=(P.J['head']@A([.14,-.74,.34,1]))[:3]; u=np.linspace(0,1,14)[:,None]; P.hose.set((1-u)**3*a+3*(1-u)**2*u*c+3*(1-u)*u*u*d+u**3*e)
# ==== bubbles: each one has its own birth, way and size, worked out from its number
BUBM=bpy.data.materials.new('bub'); BUBM.use_nodes=True; _n=BUBM.node_tree; _n.nodes.clear(); _lw=node(_n,'ShaderNodeLayerWeight',i_Blend=.42); _tr=node(_n,'ShaderNodeBsdfTransparent'); _em=node(_n,'ShaderNodeEmission',i_Color=(.62,.97,1,1),i_Strength=.9); _mi=node(_n,'ShaderNodeMixShader'); _n.links.new(M2(_n,'MINIMUM',M2(_n,'MULTIPLY_ADD',M2(_n,'POWER',_lw.outputs['Facing'],2.2),.95,.10),1.0),_mi.inputs[0]); _n.links.new(_tr.outputs[0],_mi.inputs[1]); _n.links.new(_em.outputs[0],_mi.inputs[2]); _n.links.new(_mi.outputs[0],node(_n,'ShaderNodeOutputMaterial').inputs[0]); _bb=B(); _bb.blob((0,0,0),(1,1,.82),BUBM,2,.04); BUBME=_bb.obj('bubble'); BUBME2=_bb.obj('bubble')
class Bubbles:
    def __init__(s,n,every,life,seed=1,rise=11.0,size=(.05,.22),spread=.35): rg=random.Random(seed); s.n,s.e,s.life,s.rise=n,every,life,rise; s.q=[(rg.gauss(0,spread),rg.gauss(0,spread),rg.uniform(*size)*rg.uniform(.6,1),rg.uniform(.75,1.25),rg.uniform(0,6.28)) for _ in range(n)]; s.o=[put(BUBME,(0,0,0))[0] for _ in range(n)]; [setattr(o,'hide_render',True) for o in s.o]
    def pose(s,f,src,on=lambda f0:True):                                           # src(f0): where air leaves the mouth at that picture
        for i,o in enumerate(s.o):
            k=math.floor((f-i*s.e)/(s.n*s.e)); f0=i*s.e+k*s.n*s.e; t=(f-f0)/30; ok=0<=t<s.life and on(f0); o.hide_render=not ok
            if not ok: continue
            dx,dy,r,v,ph=s.q[i]; p=src(f0); z=s.rise*v*(t+.25*(math.exp(-4*t)-1)); w=min(1,t*5); r=r*w*(1+.35*t); a=.28*math.sin(t*7*v+ph); o.location=(p[0]+dx*(.3+t)+a,p[1]+dy*(.3+t)+.8*a*math.cos(ph),p[2]+z); o.scale=(r,)*3; o.rotation_euler=(a,ph,0)
# ==== small fish in a school
def fishmesh():
    b=B(); m=mat('fish','#a9c4d6',.25,Metallic=.7)[0]; b.blob((0,0,0),(.13,.55,.26),m,2,0); b.add([(0,.45,0),(0,.95,.30),(0,.80,0),(0,.95,-.30)],[[0,1,2],[0,2,3],[2,1,0],[3,2,0]],m); return b.obj('fish')
class School:
    def __init__(s,n,seed=3,sp=(5,4,3)): rg=random.Random(seed); me=fishmesh(); s.q=[(rg.gauss(0,sp[0]),rg.gauss(0,sp[1]),rg.gauss(0,sp[2]),rg.uniform(.7,1.2),rg.uniform(0,6.28)) for _ in range(n)]; s.o=[put(me,(0,0,0))[0] for _ in range(n)]; s.show(False)
    def show(s,v): [setattr(o,'hide_render',not v) for o in s.o]
    def pose(s,f,c,yaw,push=None):
        t=f/30; s.show(True); ca,sa=math.cos(yaw),math.sin(yaw)
        for o,(x,y,z,k,ph) in zip(s.o,s.q):
            x+=.35*math.sin(t*1.7+ph); z+=.25*math.sin(t*1.3+ph*2); p=A(c)+A([x*ca-y*sa,x*sa+y*ca,z])
            if push is not None: d=p-A(push); r=np.linalg.norm(d); p=p+d/max(r,.1)*max(0,4.5-r)
            o.location=tuple(p); o.rotation_euler=(.12*math.sin(t*2+ph),0,yaw+.16*math.sin(t*16*k+ph)); o.scale=(k,)*3
# ==== places
CT=62.0; HC=A([-1.0,-45.0]); HR=30.0
def firs_(): _s=open(HERE+'/world_bus.py',encoding='utf-8').read(); i=_s.index('def firs('); j=_s.index('\ndef ',i+5) if '\ndef ' in _s[i+5:] else len(_s); return _s[i:j]
def shaft():
    s=2 if FAST else 1; th=np.linspace(0,2*np.pi,420//s); z=np.linspace(-1,-330,520//s); T,Z=np.meshgrid(th,z,indexing='ij'); X0,Y0=np.cos(T),np.sin(T); r=HR+7+9*np.exp(Z/9.)+(fbm(X0*2.2+3,Z*.030+Y0*2.2,6,5)-.5)*20+(fbm(X0*1.2+Y0,Z*.30,4,9)-.5)*5; r=np.maximum(r,HR-2.5); return grid('shaft',HC[0]+X0*r,HC[1]+Y0*r,Z,ownrock)
ownrock=ownmat('shaftrock','rock_face_03',30,'#8fa0a0',1.1,.5,.8,bump=1.2,dirt=.4)
# ==== light: day above, blue below; one world that can be either
WB=sky(40,1.0); _nt=sc.world.node_tree; _env=WB.inputs[0].links[0].from_socket; _mx=node(_nt,'ShaderNodeMix',data_type='RGBA'); _nt.links.new(_env,_mx.inputs[6]); _mx.inputs[7].default_value=(.03,.30,.45,1); _nt.links.new(_mx.outputs[2],WB.inputs[0]); SUNO=sun((-.55,-.45,.72),5.2)
def day(gain=.85,e=5.2,d=(-.55,-.45,.72)): _mx.inputs[0].default_value=0; WB.inputs[1].default_value=gain; SUNO.data.energy=e; SUNO.data.color=srgb('#fff0d8')[:3]; SUNO.data.angle=.6*D2R; SUNO.rotation_euler=V(tuple(-A(d,float))).to_track_quat('-Z','Y').to_euler()
def deep(k=1.0,gain=.55,e=4.2): _mx.inputs[0].default_value=1; WB.inputs[1].default_value=gain*k; SUNO.data.energy=e*k; SUNO.data.color=srgb('#d8f6ff')[:3]; SUNO.data.angle=3*D2R; SUNO.rotation_euler=V((.25,.35,-.9)).to_track_quat('-Z','Y').to_euler()
AIRH=dict(c=(.62,.76,.90),d=2600,h=200,skyk=.35)
def sets(*on):                                                                     # which places are seen in this shot
    for n,L in SETS.items(): [setattr(o,'hide_render',n not in on) for o in L]
SETS={}
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); cam.sensor_fit='VERTICAL'; cam.clip_end=20000; cam.clip_start=.1; sc.camera=co
for o_ in(KEY_,KEY2): o_.visible_camera=False
PEOPLE=[K]; HIDE=[]
def tracked():                                                                    # everything that lives and moves: it moves while the picture is taken too, so what the camera follows stays sharp
    L=[o for P in PEOPLE for q in P.parts.values() for o in q]+[e[1] for P in PEOPLE for e in P.extra]
    for n in('BAG','WL'):
        if n in globals(): L+=[x for v in vars(globals()[n]).values() for x in (v if isinstance(v,(list,tuple)) else [v]) for x in (x if isinstance(x,tuple) else [x]) if isinstance(x,bpy.types.Object)]
    return list(dict.fromkeys(o for o in L if o.type=='MESH' and not o.hide_render))
def frame(f):
    if G.get('check') or G.get('labels'): return frame_(f)
    s=[q for q in SHOTS if q.a<=f<q.b][0]; frame.cur=s; NOW[0]=f; P_=[]
    for g in(-.5,.5): [p.show(False) for p in PEOPLE]; [h(f) for h in HIDE]; s.act(f+g); P_.append({o:A(o.matrix_world.translation) for o in tracked()})
    r=frame_(f); L=[(o,P_[1][o]-P_[0][o]) for o in tracked() if o in P_[0] and o in P_[1]]; r['moves']=[(o,v) for o,v in L if np.linalg.norm(v)>1e-4]; return r
def frame_(f):
    s=[q for q in SHOTS if q.a<=f<q.b][0]; NOW[0]=f; frame.cur=s; [p.show(False) for p in PEOPLE]; [h(f) for h in HIDE]; KEY_.hide_render=KEY2.hide_render=True; r=s.act(f); r.setdefault('vols',[]); r.setdefault('focus',10); r.setdefault('haze',AIRH); return r
def camera(f): return frame.cur.cam(f)
# ==== what can go wrong, measured on every picture
def boxpts(P,j,lo,hi,n=5): g=np.stack(np.meshgrid(*[np.linspace(a,b_,n) for a,b_ in zip(lo,hi)],indexing='ij'),-1).reshape(-1,3); return (P.J[j]@np.c_[g,np.ones(len(g))].T).T[:,:3]
def inside(P,j,X,lo,hi): Mi=np.linalg.inv(P.J[j]); q=(Mi@np.c_[X,np.ones(len(X))].T).T[:,:3]; return ((q>A(lo))&(q<A(hi))).all(1).sum()
ARM=lambda sd:((.05,-.45,-2.) if sd=='L' else (-.95,-.45,-2.),(.95,.45,.4) if sd=='L' else (-.05,.45,.4))
def labels(a,b,path):                                                              # where names stand in the picture: written once, used when the words are put on
    out={}
    for f in range(a,b):
        if not any(q.a<=f<q.b for q in SHOTS): continue
        frame(f); e,R_,an=camera(f)
        for n,pos,fa,fb in LABELS:
            if fa<=f<fb and frame.cur.a<=fa<frame.cur.b: q=R_.T@(A(pos,float)-e); t_=math.tan(an/2); out.setdefault(str(f),[]).append((n,round(.5+q[0]/-q[2]/t_*.5*16/9,4),round(.5-q[1]/-q[2]/t_*.5,4),fa,fb))
    json.dump(out,open(path,'w')); tell('labels written %d'%len(out))
LABELS=[]
def armverts(P,sd):                                                                # the real corners of the arm, where they are now
    k=(P.name,sd)
    if k not in _AV: V_=np.concatenate([np.array([v.co[:] for v in o.data.vertices]) for o in P.parts['arm'+sd]]); _AV[k]=V_[::max(1,len(V_)//400)]
    return (P.J['arm'+sd]@np.c_[_AV[k],np.ones(len(_AV[k]))].T).T[:,:3]
_AV={}
def check(a,b):
    bad={}; note=lambda k,f,v:bad.setdefault(k,[]).append((round(float(v),2),f)); last=None
    for f in range(a,b):
        if not any(q.a<=f<q.b for q in SHOTS): last=None; continue
        frame(f); c=camera(f); vis=[P for P in PEOPLE if not P.obs[0].hide_render]; cur={}
        for P in vis:
            for sd in 'LR':
                X=armverts(P,sd); n=inside(P,'head',X,(-.52,-.52,.05),(.52,.52,1.2)); n and note(P.name+' arm %s in own head'%sd,f,n); lo=boxpts(P,'arm'+sd,(ARM(sd)[0][0],-.45,-2),(ARM(sd)[1][0],.45,-1.0)); n=inside(P,'torso',lo,(-.88,-.40,2.1),(.88,.40,3.9)); n and note(P.name+' hand %s in own chest'%sd,f,n)
            for Q in vis:
                if Q is not P:
                    for j,lo,hi in(('torso',(-1,-.5,2),(1,.5,4)),('head',(-.6,-.6,0),(.6,.6,1.2)),('armL',*ARM('L')),('armR',*ARM('R')),('legL',(-.5,-.5,-2),(.5,.5,0)),('legR',(-.5,-.5,-2),(.5,.5,0))):
                        X=boxpts(P,j,lo,hi)
                        for j2,l2,h2 in(('torso',(-1,-.5,2),(1,.5,4)),('head',(-.6,-.6,0),(.6,.6,1.2)),('armL',*ARM('L')),('armR',*ARM('R')),('legL',(-.5,-.5,-2),(.5,.5,0)),('legR',(-.5,-.5,-2),(.5,.5,0))): n=inside(Q,j2,X,l2,h2); n and note('%s %s in %s %s'%(P.name,j,Q.name,j2),f,n)
            for j in P.J:
                d=np.linalg.norm(P.J[j][:3,3]-c[0]); d<1.6*P.k and note('camera close to %s %s'%(P.name,j),f,d); cur[P.name,j]=P.J[j].copy()
        cur['cam']=c
        if last is not None and frame.cur is lastshot:
            for q,M in cur.items():
                if q=='cam': ang=math.degrees(math.acos(clamp((np.trace(M[1]@last[q][1].T)-1)/2,-1,1))); ang>4.5 and note('camera turns fast',f,ang); continue
                if q not in last: continue
                R_=M[:3,:3]@np.linalg.inv(last[q][:3,:3]); R_=R_/np.cbrt(np.linalg.det(R_)); ang=math.degrees(math.acos(clamp((np.trace(R_)-1)/2,-1,1))); lim=26 if q[1][:3]=='arm' else 20 if q[1][:3]=='leg' else 9; ang>lim and note('%s %s turns fast'%q,f,ang)
                if q[1]=='torso':
                    v=M[:3,3]-last[q][:3,3]
                    if q in vel: dv=np.linalg.norm(v-vel[q]); dv>.16*P.k*(6.8 if P.k>3 else 1) and note('%s jerks'%q[0],f,dv)
                    vel[q]=v
        else: vel={}
        last=cur; lastshot=frame.cur
    for k,v in bad.items(): tell('BAD %s: %d pictures, worst %s, %s'%(k,len(v),max(v)[0],','.join(str(q[1]) for q in v[:12])))
    tell('check done %d-%d, %d kinds of faults'%(a,b,len(bad))); sys.stdout.flush(); os._exit(0)
