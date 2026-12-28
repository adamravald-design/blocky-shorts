# The giant with real joints. Runs after kit.py, world_lumi.py and rig.py. build once (build_giant), then Giant().pose(...) for every picture.
# Joints: spine (bends), neck, head, jaw and face (haunting -> kind), eyes, shoulders, elbows, wrists, every finger in three places. Long hair falls by its own weight.
L1,L2,HS=6.4,6.6,.66                                         # upper arm, forearm, size of the hands
SPN=11.0                                                     # height of the shoulders when it stands straight
FANG=(-27,-9.5,9.5,27); FLEN=(3.9,4.75,4.6,3.7); FX=(-1.22,-.42,.42,1.2); FPART=((.40,.37,.31),(.33,.32,.25),(.40,.25,.15)); TH=((1.5,.5,.44),(1.35,.44,.34),(1.1,.34,.24))
def m4(M): return mu.Matrix(np.asarray(M).tolist())
def fr(R_,t): o=np.eye(4); o[:3,:3]=R_; o[:3,3]=t; return o
def hand_parts(side,seed=5):
    """The parts of one hand, each in its own joint's space (Z along the bone, palm looks to +Y), size 1."""
    R.seed(seed); b=SB(); P=lambda x,y,z:V((x*side,y,z)); n='R' if side<0 else 'L'
    for x,w in((-1.05,.62),(-.35,.68),(.35,.68),(1.0,.6)): shard(b,P(x*.72,-.05,.15),P(x*1.12,0,3.25),w*.82,w,GICE,7,.12)
    b.blob(P(0,-.42,1.5),(1.2,.42,1.25),SNOW,4,.45,1.8)
    for _ in range(14): x=R.uniform(-1.1,1.1); spike(b,P(x,-.45,R.uniform(.3,.6)),(0,-.6,-1),R.uniform(.5,1.1),R.uniform(.05,.1),ICE)
    b.put('G_palm'+n,.07)
    for k in range(4):
        for sg,(f,r0,r1) in enumerate(FPART):
            b=SB(); L=FLEN[k]*f; shard(b,(0,0,0),(0,0,L*.97),r0,r1,GICE if sg<2 else CLAW,7,.12); b.blob((0,0,0),(r0+.07,r0+.05,r0+.02),GICE,2,.35,2)
            if sg==0: b.blob((0,-r0*.8,0),(.36,.13,.30),SNOW,3,.45,2.4)
            else: [spike(b,(0,0,0),(R.uniform(-.7,.7),-1,R.uniform(-.1,.5)),R.uniform(.5,.95),.13) for _ in range(3)]
            if sg==2: spike(b,(0,0,L*.97),(0,0,1),1.75,.135)
            b.put(f'G_f{n}{k}{sg}',.07)
    for sg,(f,r0,r1) in enumerate(TH):
        b=SB(); shard(b,(0,0,0),(0,0,f),r0,r1,GICE if sg<2 else CLAW); spike(b,(0,0,0),(.5*side,-1,.2),.6,.13)
        if sg==2: spike(b,(0,0,f),(0,0,1),1.5,.15)
        b.put(f'G_f{n}4{sg}',.07)
def arm_part(name,L,r0,r1,seed):                              # a forearm or upper arm along +Z; its underside is -Y (icicles hang there), snow lies on +Y
    R.seed(seed); b=SB()
    for k in range(3): o=V((math.cos(k*2.1)*.40*r0,math.sin(k*2.1)*.40*r0,0)); shard(b,o,V((0,0,L))+o*.55,r0*.66,r1*.62,GICE,7,.15)
    n=int(L/.55)
    for k in range(n):
        u=(k+.5)/n; r=r0*(1-u)+r1*u; b.blob((R.uniform(-.1,.1),.62*r+R.uniform(-.1,.1),L*u),(R.uniform(.45,.7),.34,R.uniform(.5,.8)),SNOW,3,.4,1.8)
        for _ in range(3): spike(b,(R.uniform(-.45,.45)*r,-.55*r,L*u+R.uniform(-.3,.3)),(R.uniform(-.06,.06),-1,R.uniform(-.06,.06)),R.uniform(.5,2.6)*(1.1-.5*u),R.uniform(.08,.17),R.choice((GICE,ICE)))
    b.put(name,.15)
def build_giant(fur=30000,seed=2):
    """Everything stands at the origin, looks to -Y, arms not attached yet. Saved in the world file; the parts are found again by name (G_...)."""
    for sd in(-1,1): hand_parts(sd,8)
    arm_part('G_upL',L1,.95,.62,21); arm_part('G_upR',L1,.95,.62,22); arm_part('G_loL',L2,.70,.62,23); arm_part('G_loR',L2,.70,.62,24)
    for n in 'LR': R.seed(31); b=SB(); b.blob((0,0,0),(.95,.95,.95),GICE,2,.4,1.5); [spike(b,(0,0,0),(R.uniform(-.5,.5),.7,-1+R.uniform(-.3,.3)),R.uniform(1.4,2.2),.30,GICE) for _ in range(3)]; b.put('G_el'+n,.12)
    # the body: a tall cloak of snow with fringes of icicles, straight up; bent later (warp)
    R.seed(seed); b=SB(); sp=[]
    for k in range(17): u=k/16; p=V((0,0,SPN*u)); r=3.3*(1-u)**1.1+1.75*u; sp.append((p,r)); [b.blob(p+V((R.uniform(-.35,.35)*r,R.uniform(-.35,.35)*r,0)),(r*.72,r*.62,r*.8),SNOW,3,.4,1.6) for _ in range(2)]
    for sx in(-1,1): b.blob((sx*2.1,0,SPN+.35),(2.0,1.7,1.25),SNOW,3,.35,1.6); [spike(b,(sx*R.uniform(1.2,3.6),R.uniform(-.8,1),SPN+1.0),(sx*R.uniform(.2,.9),R.uniform(-.3,.3),1),R.uniform(1.4,3.4),.26,GICE) for _ in range(8)]
    for p,r in sp[2:]:
        for _ in range(20): a=R.uniform(0,6.283); spike(b,p+V((math.cos(a)*r*1.12,math.sin(a)*r*1.0,R.uniform(-.3,.3)*r)),(math.cos(a)*.10,math.sin(a)*.10,-1),R.uniform(1.0,3.0),R.uniform(.09,.2),R.choice((GICE,GICE,ICE)))
    b.put('G_body',.15)
    b=SB(); b.blob((0,0,0),(1.3,1.3,1.9),SNOW,3,.3,1.5); b.put('G_neck',.15)
    # three heads in one place: haunting with a closed jaw, with the jaw wide open, and kind. The first one carries the others as shapes
    new=[]
    for jw,sf in((.02,0),(1.0,0),(0,1)): bf=set(bpy.data.objects); mask(mu.Matrix(),1.0,jw,sf,seed,split=True); new.append([o for o in bpy.data.objects if o not in bf])
    pick=lambda i,q:[o for o in new[i] if o.name.startswith(q)]; g=lambda o:np.array([v.co for v in o.data.vertices],np.float32); sh=lambda o:np.array([d.value for d in o.data.attributes['shade'].data],np.float32); ms=[pick(i,'mask')[0] for i in range(3)]; cr=[pick(i,'crown')[0] for i in range(3)]
    G['faces']=dict(v=np.stack([g(m) for m in ms]),s=np.stack([sh(m) for m in ms]),c=np.stack([g(cr[0]),g(cr[1])])); ms[0].name='G_mask'; cr[0].name='G_hard_spikes'; cr[2].name='G_soft_spikes'; pick(1,'threads')[0].name='G_threads'; pick(0,'horns')[0].name='G_horns'
    for i,nm in((0,'G_hard_eye'),(2,'G_soft_eye')):
        for q,o in enumerate(pick(i,'eye')): o.name=nm+str(q); o['m']=[x for r in o.matrix_world for x in r]
    keep={o.name for o in bpy.data.objects if o.name.startswith('G_')}
    for L in new:
        for o in list(L):
            if o.name not in keep: bpy.data.objects.remove(o)
def freeze(prefix='G_'):                                     # turn remeshed snow into plain points, so it can be bent and drawn fast
    dg=bpy.context.evaluated_depsgraph_get()
    for o in [o for o in bpy.data.objects if o.name.startswith(prefix) and o.type=='MESH' and o.modifiers]: me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me
# ---- the living giant
HANDP={'flat':(0,0,0,0,0),'claw':(.35,.35,.35,.35,.3),'hook':(.7,.75,.8,.85,.6),'grip':(.75,.8,.8,.75,.8),'point':(1.40,1.32,1.25,-.02,.95),'relax':(.28,.34,.40,.46,.25),'back':(-.35,-.38,-.38,-.35,-.25)}
class Giant:
    def __init__(s,faces,fur=16000,k=1.0,seed=2,prefix='G_'):
        s.k=k; O=bpy.data.objects; s.o={o.name[2:]:o for o in O if o.name.startswith(prefix) and o.type=='MESH'}; s.FV,s.FS,s.FC=faces['v'],faces['s'],faces['c']; s.lastc=None; s.sad=0.0; s._sad(); s.body=[(o,np.array([v.co for v in o.data.vertices])) for n,o in s.o.items() if n.startswith('body')]
        rg=np.random.default_rng(seed); n1,n2=int(fur*.64),int(fur*.36); a=rg.uniform(-2.3,2.3,n1); s.h1=np.c_[np.sin(a)*.84,rg.uniform(.05,.8,n1),1.25*np.cos(a*.7)*rg.uniform(.6,1,n1)]; s.d1=np.c_[np.sin(a)*.9,np.full(n1,.6),np.full(n1,.25)]; a=rg.uniform(0,6.283,n2); d=np.c_[np.cos(a),np.sin(a),rg.uniform(.1,1,n2)]; d/=np.linalg.norm(d,axis=1,keepdims=True); s.h2=np.c_[d[:,0]*3.2,d[:,1]*1.6,.2+d[:,2]*1.3]; s.d2=d
        nn=n1+n2; s.n1=n1; s.L=np.r_[rg.uniform(4,10.5,n1),rg.uniform(1.5,4.5,n2)]*rg.uniform(.75,1.1,nn); s.pts=9; s.ph=rg.uniform(0,6.28,(nn,3)); s.keep=np.ones(nn,bool); s.rnd=rg.uniform(0,1,nn)>.012; s.hair=None; s.nn=nn; s.rad=rg.uniform(.6,1.3,nn); s.tn=rg.uniform(0,1,nn); s.vis=True; s.J={}; s._cull=False
        c=[o for n,o in s.o.items() if n.startswith('mask')][0]; s.mask=c; s.fm=c.data.materials[0]; s.last=None
    def _sad(s):                                              # the kind face with its smile smoothed out and a mouth that turns down
        v,sh=s.FV[2],s.FS[2]; x,z=v[:,0],v[:,2]; f=v[:,1]<.1; m=f&(z<-.42)&(np.abs(x)<.45); g=m&(sh>.02); z0=-.80+4.1*x*x; near=m&(np.abs(z-z0)<.16); a=np.c_[sh[near],np.ones(near.sum()),x[near],z[near],x[near]**2,z[near]**2,x[near]*z[near]]
        k=np.linalg.lstsq(a,v[near,1],rcond=None)[0][0]; new=np.where(m,.80*np.exp(-((z-(-.735-1.55*x*x))/.021)**2)*np.clip((.31-np.abs(x))/.12,0,1),0); w=v.copy(); w[:,1]+=np.where(m,k*(new-sh),0); q=np.where(m,new,sh); s.FVS,s.FSS=w-v,q-sh
    def show(s,v):
        s.vis=v
        for o in s.o.values(): o.hide_render=not v
        if s.hair: s.hair.hide_render=not v
    def arms(s,sh,target,pole,l1,l2):                         # two bones that reach a wrist; the elbow goes towards `pole`
        d=target-sh; L=np.linalg.norm(d); L_=clamp(L,abs(l1-l2)+.05,(l1+l2)*.999); u=d/max(L,1e-6); a=(l1*l1-l2*l2+L_*L_)/(2*L_); h=math.sqrt(max(0,l1*l1-a*a)); q=pole-sh; q=q-u*(q@u); q=nrm(q); el=sh+u*a+q*h; return el,sh+u*L_
    def bone(s,a,b):                                          # Z along the bone, its underside (-Y) as far down as it can
        z=nrm(b-a); y=np.array([0,0,1.])-z*z[2]; y=np.array([0,1.,0]) if np.linalg.norm(y)<.05 else nrm(y); x=np.cross(y,z); return np.stack([x,y,z],1)
    def _press(s,M,L,n,d0,r):                                 # how far one finger joint has to bend so that the end of its part lies on a wall (n: away from the wall)
        a=float(M[:3,2]@n); b_=float(M[:3,1]@n); A=math.hypot(a,b_); nm=np.linalg.norm(M[:3,2]); k=clamp((d0+r-float(M[:3,3]@n))/L/max(A,1e-6),-1,1); ph=math.atan2(b_,a); q=math.acos(k); c=[(x+math.pi)%(2*math.pi)-math.pi for x in(ph+q,ph-q)]; return clamp(min(c,key=abs),-1.0,1.0)
    def pose(s,foot,shoulder,headp,look,hands,yaw=None,mouth=0.0,soft=0.0,gaze=(0,0),roll=0.0,t=0.0,wind=.35,up=(0,0,1),melt=None):
        """foot, shoulder, headp: places. look: where the face turns. hands: {'L':dict(w=wrist place, z=the way the fingers point, y=the way the palm looks, curl=name|5 numbers, spread=1, el=place the elbow leans to)}"""
        k=s.k; foot,shoulder,headp,look=[np.asarray(v,float) for v in(foot,shoulder,headp,look)]; yw=yaw if yaw is not None else math.atan2((look-shoulder)[0],-(look-shoulder)[1])
        # spine: a soft bend from the foot to the shoulders
        dz=shoulder-foot; m1=foot+np.array([0,0,1.0])*np.linalg.norm(dz)*.55; Rb=rz(yw)
        for o,V0 in s.body:
            u=np.clip(V0[:,2]/SPN,-.3,1.25); c=np.clip(u,0,1)[:,None]; ctr=foot*(1-c)**2+m1*2*c*(1-c)+shoulder*c*c; tg=2*(1-c)*(m1-foot)+2*c*(shoulder-m1); tg/=np.linalg.norm(tg,axis=1,keepdims=True); ctr=ctr+tg*((u-np.clip(u,0,1))[:,None]*SPN*k); xx=np.cross(np.tile(Rb@np.array([0,1.,0]),(len(tg),1)),tg); xx/=np.linalg.norm(xx,axis=1,keepdims=True); yy=np.cross(tg,xx); sw=1+.02*np.sin(t*1.7+V0[:,2]*.4)[:,None]; P=ctr+(xx*V0[:,:1]+yy*V0[:,1:2])*k*sw; o.matrix_world=mu.Matrix(); o.data.vertices.foreach_set('co',P.astype(np.float32).ravel()); o.data.update()
        tgE=nrm(shoulder-m1); xE=nrm(np.cross(Rb@np.array([0,1.,0]),tgE)); yE=np.cross(tgE,xE); RS=np.stack([xE,yE,tgE],1)
        # head
        F=nrm(look-headp); x=nrm(np.cross(-F,np.asarray(up,float))); RH=np.stack([x,-F,np.cross(x,-F)],1)@ry(roll); hs=2.35*k; MH=fr(RH*hs,headp); s.MH=MH; w0=(1-soft)*(1-mouth); w1=(1-soft)*mouth; FVt=s.FV[0]*w0+s.FV[1]*w1+(s.FV[2]+s.FVS*s.sad)*soft; sh=s.FS[0]*w0+s.FS[1]*w1+(s.FS[2]+s.FSS*s.sad)*soft; key=(round(mouth,3),round(soft,3),round(s.sad,2))
        if key!=s.last: s.mask.data.vertices.foreach_set('co',FVt.astype(np.float32).ravel()); s.mask.data.attributes['shade'].data.foreach_set('value',sh.astype(np.float32)); s.mask.data.update(); s.last=key; s.fm.node_tree.nodes['cracks'].inputs['To Min'].default_value=.85*(1-soft)+.18*soft; s.fm.node_tree.nodes['age'].inputs['To Max'].default_value=.95*(1-soft)+.12*soft
        s.mask.matrix_world=m4(MH)
        if key!=s.lastc: s.o['hard_spikes'].data.vertices.foreach_set('co',(s.FC[0]*(1-mouth)+s.FC[1]*mouth).astype(np.float32).ravel()); s.o['hard_spikes'].data.update(); s.lastc=key
        hard=clamp(1-soft*2); kind=clamp(soft*2-1); sc_=lambda q:fr(I3*q,(0,0,0))                                   # what belongs to one face sinks into the head and the other comes out of it
        for n,o in s.o.items():
            if n.startswith('hard'): M=MH@sc_(.78+.22*hard); vis=hard>0
            elif n.startswith('soft'): M=MH@sc_(.86+.14*kind); vis=soft>.36; op=clamp((soft-.36)/.30); op=op*op*(3-2*op)       # the kind eyes light up small in the dark and open, they never just switch on
            elif n.startswith('threads'): M=MH@sc_(1); vis=hard>0 and mouth>.55
            elif n.startswith('horns'): M=MH@fr(I3,(0,0,-.14*soft)); vis=True
            else: continue
            if 'm' in o: q=np.array(list(o['m'])).reshape(4,4); M=(MH@fr(I3,q[:3,3])@fr(rz(gaze[0])@rx(-gaze[1])*.30*(.6+.4*kind),(0,0,0))) if n.startswith('soft') else M@q
            if n.startswith('soft') and op<1: M=M@fr(I3*max(op,.04),(0,0,0)) if 'm' in o else M@fr(I3,(0,.42*(1-op),0))      # brows and the shine in the eyes come out from inside the head
            if s.sad and 'brow' in n: M=M@fr(ry((1 if q[0,3]>0 else -1)*.32*s.sad),(0,0,.03*s.sad)) if 'm' in o else M
            o.hide_render=not(vis and s.vis); o.matrix_world=m4(M)
        nk=(shoulder+headp)/2+np.array([0,0,.2]); [setattr(o,'matrix_world',m4(fr(s.bone(shoulder,headp)*np.array([k,k,k*max(.8,np.linalg.norm(headp-shoulder)/3)]),nk))) for n,o in s.o.items() if n.startswith('neck')]
        # arms and hands
        for sd,sg in(('L',1),('R',-1)):
            h=hands[sd]; w=np.asarray(h['w'],float); S0=shoulder+RS@np.array([sg*2.9,0,.2])*k; hsz=HS*k*h.get('size',1); z=nrm(h['z']); y=np.asarray(h['y'],float); y=nrm(y-z*(y@z)); RW=np.stack([np.cross(y,z),y,z],1); pole=np.asarray(h.get('el',S0+np.array([sg*4,3,-6])),float); el,w2=s.arms(S0,w,pole,L1*k,L2*k); s.J[sd]=dict(sh=S0,el=el,w=w2,R=RW,miss=float(np.linalg.norm(w2-w)))
            for n,a,b in(('up',S0,el),('lo',el,w2)): B0=s.bone(a,b); [setattr(o,'matrix_world',m4(fr(B0*k,a))) for q,o in s.o.items() if q.startswith(n+sd)]
            [setattr(o,'matrix_world',m4(fr(s.bone(el,w2)*k,el))) for q,o in s.o.items() if q.startswith('el'+sd)]
            W0=fr(RW*hsz,w2); [setattr(o,'matrix_world',m4(W0)) for q,o in s.o.items() if q.startswith('palm'+sd)]; cv=h.get('curl','relax'); cv=HANDP[cv] if isinstance(cv,str) else cv; spd=h.get('spread',1.0); tips=[]; jn=[]
            for f in range(5):
                c=cv[f]; c3=c if isinstance(c,(tuple,list)) else (c*.75,c,c*.8)
                if f<4: M=W0@fr(ry(math.radians(h['fan'][f] if h.get('fan') is not None else FANG[f]*spd)*sg),(FX[f]*sg,0,3.2)); seg=[FLEN[f]*q[0]*.97 for q in FPART]
                else: M=W0@fr(ry(math.radians(h.get('thumb',58))*sg),(1.15*sg,0,.9)); seg=[q[0] for q in TH]
                pr=h.get('press'); pw=h.get('pressw',(1,)*5)[f] if pr is not None else 0
                for j in range(3):
                    if f==4 and j: M=M@fr(ry(-math.radians((20,12)[j-1])*sg),(0,0,0))
                    cj=c3[j]
                    if pr is not None:
                        n_,d0=pr; ext=(1.55 if f<4 else 1.4) if j==2 else 0; cj=s._press(M,(seg[j]+ext),np.asarray(n_,float),d0,((.40,.32,.10)[j]*hsz)) if not(f==4 and j==0) else cj; cj=cj*pw+(c3[j]-.42*(j==0))*(1-pw)
                    M=M@fr(rx(-cj),(0,0,0))
                    jn.append(M[:3,3].copy())
                    for q,o in s.o.items():
                        if q.startswith(f'f{sd}{f}{j}'): o.matrix_world=m4(M)
                    M=M@fr(I3,(0,0,seg[j]))
                tips.append((M@np.array([0,0,1.6,1]))[:3])
            s.J[sd]['tips']=np.array(tips); s.J[sd]['joints']=np.array(jn); s.J[sd]['M']=W0; s.J[sd]['palm']=(W0@np.array([0,.25,1.9,1]))[:3]
        s.hairs(MH,RS,shoulder,k,t,wind)
    def hairs(s,MH,RS,shoulder,k,t,wind):
        n=s.nn; P=np.concatenate([s.h1@MH[:3,:3].T+MH[:3,3],s.h2@RS.T*k+shoulder]); D=np.concatenate([s.d1@MH[:3,:3].T,s.d2@RS.T]); D/=np.linalg.norm(D,axis=1,keepdims=True); L=s.L*k; pts=s.pts; out=np.zeros((n,pts,3)); out[:,0]=P; c=P.copy(); d=D.copy(); wx=wind*np.array([math.sin(t*1.1),.4*math.cos(t*.8),0])
        for j in range(1,pts):
            g=min(1,.30+.62*j/pts*1.6); d=d*(1-g)+np.array([0,0,-1.0])*g; d/=np.linalg.norm(d,axis=1,keepdims=True); wv=np.c_[np.sin(s.ph[:,0]+j*.9),np.cos(s.ph[:,1]+j*.8),np.zeros(n)]*.10; q=d+wv+(wx+wind*.35*np.c_[np.sin(t*2.3+s.ph[:,2]),np.cos(t*1.9+s.ph[:,2]),np.zeros(n)])*(j/pts)**1.5*.5; c=c+q*(L/(pts-1))[:,None]; out[:,j]=c
        if s.hair is None:
            Mi=np.linalg.inv(MH); q=out@Mi[:3,:3].T+Mi[:3,3]; bad=((q[...,1]<.12)&(np.abs(q[...,0])<.98-.2*np.clip(-q[...,2],0,1.5))&(q[...,2]>-2.2)&(q[...,2]<1.45)).any(1)&s.rnd; s.keep=~bad
            m=int(s.keep.sum()); h=bpy.data.hair_curves.new('gianthair'); h.add_curves([pts]*m); h.materials.append(bpy.data.materials['frosthair']); o=bpy.data.objects.new('gianthair',h); col.objects.link(o); a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); T_=np.linspace(0,1,pts); a.data.foreach_set('value',(.045*k*s.rad[s.keep][:,None]*(1-T_[None]**1.7*.93)).astype(np.float32).ravel()); tn=h.attributes.new('tone','FLOAT_COLOR','CURVE'); u=s.tn[s.keep][:,None]; A_,B_=np.array(srgb('#2c3f58')),np.array(srgb('#d5e4f2')); tn.data.foreach_set('color',(A_*(1-u)+B_*u).astype(np.float32).ravel()); s.hair=o; o.hide_render=not s.vis
        Mi=np.linalg.inv(MH); q=out[s.keep]
        l=q@Mi[:3,:3].T+Mi[:3,3]; ins=(l[...,1]<.12)&(np.abs(l[...,0])<.98)&(l[...,2]>-2.2)&(l[...,2]<1.45); push=np.where(ins,np.sign(l[...,0])*(.98-np.abs(l[...,0])),0); l[...,0]+=push; q=l@MH[:3,:3].T+MH[:3,3]          # whatever hangs in front of the face is swept aside, never cut
        s.hair.data.position_data.foreach_set('vector',q.astype(np.float32).ravel()); s.hair.data.update_tag()
