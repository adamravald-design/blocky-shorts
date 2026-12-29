# Four-legged animals with real joints and real fur: a big ranch dog, a mountain lion, a coyote. Runs after kit.py, realkit.py and rig.py.
# An animal with yaw 0 looks to -Y, its left side is +X, like the people. Every part is stiff (the fur sits on it and moves with it), so a picture costs nothing extra.
# The ground covered belongs to the paw that stands on it: a paw is put down once and stays exactly there until it is lifted.
def _ico(sub): bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); v=np.array([p.co[:] for p in bm.verts]); f=np.array([[q.index for q in x.verts] for x in bm.faces]); bm.free(); return v,f
_ICO={}
def softbox(size,p=3.4,sub=4,shape=None):                                          # a box with round edges; shape(v) may taper or bend it (v goes from -1 to 1)
    if sub not in _ICO: _ICO[sub]=_ico(sub)
    d,F=_ICO[sub]; a=np.array(size,float)/2; m=np.abs(d).max(1,keepdims=True); d=d*(.55+.45/m)**1.0; r=(np.abs(d)**p).sum(1)**(-1/p); u=d*r[:,None]; X=u*a
    if shape: X=shape(u,X)
    n=np.zeros_like(X); fn=np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]]); [np.add.at(n,F[:,i],fn) for i in range(3)]; n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); return X,F,n
def furmat(name,rough=.55,spec=.25,trans=.0):
    m,nt,b=mat(name,'#888888',rough); b.inputs['Specular IOR Level'].default_value=spec; at=node(nt,'ShaderNodeAttribute',attribute_name='tone'); nt.links.new(at.outputs['Color'],b.inputs['Base Color']); b.inputs['Sheen Weight'].default_value=.12; return m
lin=lambda c:np.array(srgb(c)[:3])
def tapers(ax,lo,hi):                                                              # narrower or wider along an axis: factor lo at -1, hi at +1
    def f(u,X): k=lo+(hi-lo)*(u[:,ax]+1)/2; o=[i for i in range(3) if i!=ax]; X=X.copy(); X[:,o]*=k[:,None]; return X
    return f
SPEC={}
# part: joint, middle, size, fur length, way of the fur, colour name(s), hairs for each square unit, shape
SPEC['dog']=dict(k=1.0,hs=1.12,len=2.35,sh=(.44,-.10,-.30),hp=(.44,.10,-.25),st=(2.30,2.22),front=(.98,.96),back=(.95,.93,.84),paw=.24,col=dict(a='#fff1d6',b='#ecc68c',c='#c79f6c',d='#8d6a48',n='#15110f'),neck=((0,-.74,.55),1.02),nk=1.0,
 parts=[('chest',(0,-.12,.14),(1.46,1.95,1.62),.34,(0,.75,-.65),'ab',1.0,None),('belly',(0,0,.16),(1.30,1.95,1.36),.34,(0,.7,-.7),'ab',1.0,None),('hip',(0,.12,.13),(1.34,1.65,1.42),.34,(0,.75,-.65),'ab',1.0,tapers(1,1.0,.86)),('chest',(0,-.78,.30),(1.30,.95,1.35),.46,(0,-.25,-.95),'a',1.0,None),
  ('neck',(0,.02,.45),(1.12,1.10,1.35),.42,(0,.35,-.9),'ab',1.0,None),
  ('head',(0,-.36,.12),(1.24,1.10,1.06),.15,(0,.9,-.25),'a',1.5,tapers(1,.96,1.0)),('head',(0,-1.10,-.12),(.70,.80,.54),.07,(0,.95,-.1),'bc',1.8,tapers(1,.86,1.06)),('head',(0,-.22,-.26),(1.16,.62,.44),.24,(0,.65,-.75),'a',1.3,None),('jaw',(0,-.33,-.06),(.52,.68,.20),.05,(0,.9,-.3),'b',1.6,tapers(1,.84,1.0)),
  ('earL',(.06,.02,-.36),(.20,.56,.84),.13,(0,.1,-1),'cd',1.7,tapers(2,.72,1.0)),('earR',(-.06,.02,-.36),(.20,.56,.84),.13,(0,.1,-1),'cd',1.7,tapers(2,.72,1.0)),
  ('t0',(0,.34,0),(.38,.86,.40),.40,(0,.8,-.45),'ab',1.3,None),('t1',(0,.32,0),(.36,.80,.38),.48,(0,.8,-.5),'ab',1.3,None),('t2',(0,.30,0),(.32,.74,.34),.46,(0,.85,-.4),'ab',1.4,None),('t3',(0,.26,0),(.26,.66,.28),.38,(0,1,-.2),'a',1.5,tapers(1,1.05,.6))]
  +[q for s_ in 'LR' for q in(('fu'+s_,(0,.02,-.42),(.58,.74,1.35),.22,(0,.4,-.9),'a',1.1,tapers(2,.78,1.08)),('fl'+s_,(0,0,-.52),(.46,.50,1.22),.13,(0,.45,-.9),'a',1.2,tapers(2,.92,1.0)),('fp'+s_,(0,-.15,-.05),(.60,.82,.40),.07,(0,-.6,-.5),'a',1.4,None),('hu'+s_,(0,0,-.40),(.62,1.02,1.40),.28,(0,.5,-.85),'ab',1.1,tapers(2,.62,1.1)),('hl'+s_,(0,0,-.46),(.46,.54,1.16),.22,(0,.7,-.7),'ab',1.2,tapers(2,.80,1.12)),('hm'+s_,(0,0,-.40),(.40,.42,.98),.11,(0,.45,-.9),'a',1.3,None),('hp'+s_,(0,-.15,-.05),(.58,.80,.38),.07,(0,-.6,-.5),'a',1.4,None))],
 eye=(.345,-.880,.215,.190),nose=(0,-1.47,.01,.155),earat=(.60,-.30,.52),jawat=(0,-.74,-.36),tail=4)
_L=SPEC['lion']=dict(k=1.02,len=2.75,sh=(.36,-.05,-.25),hp=(.36,.10,-.22),st=(2.10,2.12),front=(.90,.90),back=(.92,.88,.78),paw=.22,col=dict(a='#c99a62',b='#b58452',c='#e9d3b0',d='#4a3323',n='#3a211d'),neck=((0,-.70,.42),.80),nk=1.0,
 parts=[('chest',(0,-.08,.06),(1.08,1.80,1.22),.12,(0,.95,-.2),'ab',2.0,None),('belly',(0,0,.05),(.98,2.10,1.06),.12,(0,.95,-.2),'ab',2.0,None),('hip',(0,.10,.04),(1.04,1.60,1.16),.12,(0,.95,-.2),'ab',2.0,tapers(1,1.0,.84)),('neck',(0,.0,.35),(.80,.80,1.10),.13,(0,.6,-.6),'a',2.0,None),
  ('head',(0,-.30,.08),(1.02,.92,.86),.09,(0,.95,-.1),'a',2.2,tapers(1,.90,1.0)),('head',(0,-.86,-.13),(.62,.46,.46),.045,(0,.95,0),'c',2.4,None),('jaw',(0,-.24,-.05),(.50,.50,.22),.04,(0,.9,-.2),'c',2.0,None),
  ('earL',(0,.02,.16),(.34,.18,.40),.06,(0,.2,.9),'bd',2.4,tapers(2,1.1,.62)),('earR',(0,.02,.16),(.34,.18,.40),.06,(0,.2,.9),'bd',2.4,tapers(2,1.1,.62)),
  ('t0',(0,.40,0),(.28,.98,.28),.06,(0,1,0),'ab',2.0,None),('t1',(0,.38,0),(.25,.94,.25),.06,(0,1,0),'ab',2.0,None),('t2',(0,.36,0),(.24,.90,.24),.07,(0,1,0),'b',2.0,None),('t3',(0,.32,0),(.26,.80,.26),.09,(0,1,0),'d',2.0,None)]
  +[q for s_ in 'LR' for q in(('fu'+s_,(0,.02,-.38),(.48,.66,1.20),.12,(0,.4,-.9),'a',1.8,tapers(2,.76,1.1)),('fl'+s_,(0,0,-.46),(.38,.42,1.06),.10,(0,.45,-.9),'ac',1.8,None),('fp'+s_,(0,-.14,-.04),(.54,.74,.36),.08,(0,-.6,-.5),'c',2.0,None),('hu'+s_,(0,0,-.38),(.52,.94,1.26),.12,(0,.5,-.85),'ab',1.8,tapers(2,.60,1.1)),('hl'+s_,(0,0,-.42),(.38,.46,1.04),.10,(0,.7,-.7),'a',1.8,tapers(2,.80,1.12)),('hm'+s_,(0,0,-.36),(.34,.36,.88),.10,(0,.45,-.9),'ac',1.8,None),('hp'+s_,(0,-.14,-.04),(.52,.72,.34),.08,(0,-.6,-.5),'c',2.0,None))],
 eye=(.27,-.745,.13,.125),nose=(0,-1.09,-.01,.088),earat=(.34,-.16,.42),jawat=(0,-.62,-.32),tail=4)
SPEC['coyote']=dict(k=.72,len=2.15,sh=(.30,-.05,-.22),hp=(.30,.08,-.20),st=(2.20,2.18),front=(.98,.96),back=(.94,.92,.86),paw=.20,col=dict(a='#a58a68',b='#7d6a54',c='#d9c6a4',d='#5b4734',n='#120f0e'),neck=((0,-.62,.40),.88),nk=1.0,
 parts=[('chest',(0,-.08,.06),(.98,1.60,1.16),.20,(0,.85,-.45),'ab',1.3,None),('belly',(0,0,.10),(.82,1.80,.92),.18,(0,.85,-.45),'ab',1.3,None),('hip',(0,.08,.06),(.88,1.35,1.02),.18,(0,.85,-.45),'ab',1.3,None),('neck',(0,.0,.38),(.78,.80,1.20),.26,(0,.5,-.8),'ac',1.3,None),
  ('head',(0,-.28,.08),(.90,.86,.76),.10,(0,.9,-.2),'a',1.7,tapers(1,.82,1.0)),('head',(0,-.96,-.10),(.42,.76,.38),.05,(0,.95,0),'ca',2.0,tapers(1,.74,1.1)),('jaw',(0,-.30,-.04),(.34,.62,.15),.04,(0,.9,-.2),'c',1.8,tapers(1,.7,1.0)),
  ('earL',(0,.02,.34),(.38,.18,.80),.07,(0,.2,.9),'bd',2.0,tapers(2,1.1,.28)),('earR',(0,.02,.34),(.38,.18,.80),.07,(0,.2,.9),'bd',2.0,tapers(2,1.1,.28)),
  ('t0',(0,.32,0),(.30,.84,.30),.26,(0,.9,-.3),'ab',1.4,None),('t1',(0,.32,0),(.34,.82,.34),.30,(0,.9,-.3),'ab',1.4,None),('t2',(0,.30,0),(.32,.76,.32),.28,(0,.95,-.2),'b',1.4,None),('t3',(0,.26,0),(.24,.62,.24),.24,(0,1,0),'d',1.5,tapers(1,1.0,.5))]
  +[q for s_ in 'LR' for q in(('fu'+s_,(0,.02,-.40),(.42,.60,1.28),.12,(0,.4,-.9),'a',1.4,tapers(2,.66,1.1)),('fl'+s_,(0,0,-.50),(.28,.32,1.16),.07,(0,.45,-.9),'ac',1.5,None),('fp'+s_,(0,-.12,-.04),(.38,.60,.30),.05,(0,-.6,-.5),'c',1.6,None),('hu'+s_,(0,0,-.38),(.44,.84,1.28),.14,(0,.5,-.85),'ab',1.4,tapers(2,.54,1.1)),('hl'+s_,(0,0,-.44),(.30,.38,1.10),.09,(0,.7,-.7),'a',1.4,tapers(2,.80,1.12)),('hm'+s_,(0,0,-.40),(.26,.28,.94),.06,(0,.45,-.9),'ac',1.5,None),('hp'+s_,(0,-.12,-.04),(.38,.60,.28),.05,(0,-.6,-.5),'c',1.6,None))],
 eye=(.235,-.685,.13,.105),nose=(0,-1.33,-.02,.105),earat=(.27,-.10,.36),jawat=(0,-.60,-.26),tail=4)
FAMILY=('chest','belly','hip','neck')
def m4q(M): return mu.Matrix(np.asarray(M).tolist())
def frq(Rm,t): o=np.eye(4); o[:3,:3]=Rm; o[:3,3]=t; return o
def along(d,back=(0,1.,0)):                                                        # a turn whose -Z looks along d and whose +Y stays as far back as it can
    z=-nrm(d); y=np.asarray(back,float); y=y-z*(y@z); y=nrm(y) if np.linalg.norm(y)>1e-4 else nrm(np.cross(z,[1.,0,0])); return np.stack([np.cross(y,z),y,z],1)
def knee(a,b,l1,l2,pole):                                                          # the middle joint of two bones from a to b; it bends towards `pole` (a direction). Returns joint, end
    d=b-a; L=np.linalg.norm(d); L_=clamp(L,abs(l1-l2)+.03,(l1+l2)*.9995); u=d/max(L,1e-6); x=(l1*l1-l2*l2+L_*L_)/(2*L_); h=math.sqrt(max(0,l1*l1-x*x)); q=np.asarray(pole,float); q=nrm(q-u*(q@u)); return a+u*x+q*h,a+u*L_
class Quad:
    """fur: how many hairs (1 = as in the table); wild: a shaggy black shape for the night (nobody can tell what it is)"""
    def __init__(s,kind='dog',name=None,k=1.0,fur=1.0,wild=0.0,seed=3,tint=None,shag=1.0,fine=1.0):
        s.sp=sp=SPEC[kind]; s.wild=wild; s.kind=kind; s.k=k*sp['k']; s.name=name or kind; s.o=[]; rg=np.random.default_rng(seed); M=furmat('skin_'+s.name,.8,.1); HM=furmat('fur_'+s.name,.5,.35 if not wild else .15); C={q:lin(c) for q,c in sp['col'].items()}; s.C=C; dens=3000*fur*fine
        for i,(j,c,size,ln,way,cn,dn,shp) in enumerate(sp['parts']):
            if wild and j[:3]=='ear': continue
            X,F,n=softbox(size,3.6 if j in('head','chest','hip','belly') else 2.8,4 if max(size)>.9 else 3,shp); w=nrm(way); c1=C[cn[0]]; c2=C[cn[-1]]; me=bpy.data.meshes.new(s.name+j); me.from_pydata((X+c).tolist(),[],F.tolist()); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.materials.append(M)
            def tone(P,q=0.0): f=np.clip(.5+(fbm(P[:,0]*1.6+i*3.1+7,P[:,1]*1.6+P[:,2]*1.3,3,4)-.5)*2.4+P[:,2]/max(size[2],.1)*.35,0,1)[:,None] if len(cn)>1 else np.zeros((len(P),1)); return c1*(1-f)+c2*f
            tn=tone(X); at=me.attributes.new('tone','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.c_[tn*(.80 if ln>.1 else .92)*(1-.85*wild),np.ones(len(X))].astype(np.float32).ravel()); o=bpy.data.objects.new(s.name+'_'+j,me); col.objects.link(o); s.o.append((j,o))
            if dens<=0: continue
            ar=np.linalg.norm(np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]]),axis=1)/2; N_=int(ar.sum()*dens*dn); t=rg.choice(len(F),N_,p=ar/ar.sum()); a,b_=rg.uniform(0,1,(2,N_)); fl=a+b_>1; a[fl],b_[fl]=1-a[fl],1-b_[fl]; T=F[t]; P=X[T[:,0]]*(1-a-b_)[:,None]+X[T[:,1]]*a[:,None]+X[T[:,2]]*b_[:,None]; Nn=n[T[:,0]]*(1-a-b_)[:,None]+n[T[:,1]]*a[:,None]+n[T[:,2]]*b_[:,None]; Nn/=np.linalg.norm(Nn,axis=1,keepdims=True)
            cl=np.stack([vnoise(P[:,0]*5.5+q*17+i,P[:,1]*5.5+P[:,2]*4.1+q*5,q)[0]-.5 for q in range(3)],1); cf=np.stack([vnoise(P[:,0]*16+q*17+i,P[:,1]*16+P[:,2]*13+q*5,q+7)[0]-.5 for q in range(3)],1)     # locks: neighbours lean the same way
            wt=w-Nn*(Nn@w)[:,None]; ll=ln*(1+.9*wild*(ln>.2))*(1-(1-shag)*(1 if j[0]!='t' else .3))*rg.uniform(.62,1.12,N_)*(1+.55*cl[:,0]); lift=.42+.25*wild; D0=nrmr(Nn*lift*1.2+wt*.55+cl*.55+cf*.5+rg.normal(size=(N_,3))*.07); D1=nrmr(wt*.95+Nn*(.10+.22*wild)+cl*.8+cf*.6+rg.normal(size=(N_,3))*.09); D0,D1=[nrmr(D+Nn*np.maximum(0,m_-(D*Nn).sum(1))[:,None]) for D,m_ in((D0,.34),(D1,.10))]; q=np.linspace(0,1,5)
            pts=P[:,None]-Nn[:,None]*.02+D0[:,None]*(q*(1-.5*q))[None,:,None]*ll[:,None,None]+D1[:,None]*(q*q*.62)[None,:,None]*ll[:,None,None]; h=bpy.data.hair_curves.new(s.name+'fur'+j); h.add_curves([5]*N_); h.materials.append(HM); h.position_data.foreach_set('vector',(pts+c).astype(np.float32).ravel()); v=tone(P)*rg.uniform(.80,1.12,(N_,1))*(1-.86*wild); q4=np.repeat(np.c_[v,np.ones(N_)][:,None],5,1); q4[:,:,:3]*=np.linspace(.80,1.08,5)[None,:,None]; ta=h.attributes.new('tone','FLOAT_COLOR','POINT'); ta.data.foreach_set('color',np.clip(q4,0,1).astype(np.float32).ravel())
            if 'radius' not in h.attributes: h.attributes.new('radius','FLOAT','POINT')
            h.attributes['radius'].data.foreach_set('value',(np.linspace(1,.12,5)[None]*(.0070+.0065*min(1,ln/.3))*rg.uniform(.7,1.2,(N_,1))/math.sqrt(max(.35,min(1,fur)))/fine**.9).astype(np.float32).ravel()); ho=bpy.data.objects.new(s.name+'_fur_'+j,h); col.objects.link(ho); s.o.append((j,ho))
        s.eyes(sp); s.extra=[]; s.ph=seed*1.7; s.show(False)
    def eyes(s,sp):
        x,y,z,r=sp['eye']; em,s.eye_nt,b=mat('qeye'+s.name,'#1a0f0a' if s.kind=='dog' else '#c9a23a',.06,Coat_Weight=1.0); s.eb=b; b.inputs['Emission Color'].default_value=srgb('#ffcf6a'); b.inputs['Emission Strength'].default_value=0; pu=mat('qpup'+s.name,'#050404',.05,Coat_Weight=1.0)[0]; wh=glow('qspark'+s.name,'#ffffff',1.6); s.wh=wh; s.pupils=[]
        for sd,sg in(('L',1),('R',-1)):
            q=B(); q.blob((0,0,0),(r,r,r),em,3,0); o=place(q.obj('eye'),(0,0,0)); s.o.append(('eye'+sd,o)); q=B(); q.blob((0,-r*(.42 if s.kind=='dog' else .70),0),(r*(.80 if s.kind=='dog' else .42),r*(.64 if s.kind=='dog' else .36),r*(.80 if s.kind=='dog' else .52)),pu,3,0); o=place(q.obj('pup'),(0,0,0)); s.o.append(('eye'+sd,o)); s.pupils.append(o); q=B(); q.blob((-r*.30,-r*.93,r*.38),(r*.20,r*.12,r*.20),wh,2,0); o=place(q.obj('spark'),(0,0,0)); s.o.append(('eye'+sd,o)); s.pupils.append(o)
            lm=mat('qlid'+s.name+sd,'#120d0a' if s.wild>.5 else '#38241a' if s.kind=='lion' else sp['col']['a' if s.kind!='dog' else 'b'],.8)[0]; u=np.linspace(0,1,9)*math.pi/2; w=np.linspace(0,2*math.pi,29); U,W=np.meshgrid(u,w,indexing='ij'); X=np.stack([np.sin(U)*np.cos(W),np.sin(U)*np.sin(W),np.cos(U)],-1).reshape(-1,3)*r*1.13; id_=np.arange(9*29).reshape(9,29); F=np.stack([id_[:-1,:-1],id_[1:,:-1],id_[1:,1:],id_[:-1,1:]],-1).reshape(-1,4); q=B(); q.add(X.tolist(),F.tolist(),lm); o=place(q.obj('lid'),(0,0,0)); s.o.append(('lid'+sd,o))
        nm=mat('qnose'+s.name,sp['col']['n'],.22,Coat_Weight=.6)[0]; nx,ny,nz,nr=sp['nose']; X,F,n=softbox((nr*2,nr*1.1,nr*1.45),2.8,3,tapers(2,.72,1.0)); q=B(); q.add((X+[nx,ny,nz]).tolist(),F.tolist(),nm); q.box((0,ny+.045,nz-nr*1.0),(.016,.08,nr*.9),nm); s.o.append(('head',place(q.obj('nose'),(0,0,0))))
        jx,jy,jz=sp['jawat']; tm=mat('qtong'+s.name,'#e0697a',.35,Coat_Weight=.3)[0]; dk=mat('qmaw'+s.name,'#2a0d0f',.6)[0]; jl=-sp['jawat'][1]+sp['nose'][1]; L_=abs(sp['nose'][1]-jy)*.86; q=B(); q.box((0,-L_*.48,.045),(.34 if s.kind=='dog' else .26,L_*.86,.05),dk); s.o.append(('jaw',place(q.obj('maw'),(0,0,0))))
        X,F,n=softbox((.30 if s.kind=='dog' else .2,.62 if s.kind=='dog' else .4,.07),3,3); q=B(); q.add((X+[0,-.31 if s.kind=='dog' else -.2,0]).tolist(),F.tolist(),tm); s.o.append(('tongue',place(q.obj('tongue'),(0,0,0))))
        s.teeth=[]; th=mat('qteeth'+s.name,'#fbf6e6',.25)[0]; q=B(); [q.cone((sg*.17,-L_*.86,.03),.045,.17 if s.kind!='dog' or s.wild>.5 else .05,th,8) for sg in(1,-1)]; s.o.append(('jaw',place(q.obj('teeth'),(0,0,0))))
    def show(s,v): [setattr(o,'hide_render',not v) for _,o in s.o]; [setattr(o,'hide_render',True) for o in s.pupils if s.wild>.5]; [setattr(e[1],'hide_render',not v) for e in s.extra]
    def add(s,j,o,M=None): s.extra.append((j,o,np.eye(4) if M is None else np.asarray(M,float))); return o
    def shine(s,e,c='#ffcf6a'): s.eb.inputs['Emission Strength'].default_value=e; s.eb.inputs['Emission Color'].default_value=srgb(c)      # eyes that throw the light back
    # ---- one picture. b: the body (from `stand` or QWalk.at): C,RC,H,RH = chest and hips, F = four paws (place, pitch), order fL fR hL hR
    def pose(s,b,neck=(0,0),head=(0,0,0),jaw=0.0,tail=(35,0,12),ears=0.0,lids=.0,tongue=0.0,look=None,lw=1.0,wag=0.0,f=0,angry=0.0):
        """neck: pitch (+ = down), yaw (+ = its own left); head: pitch, yaw, roll on top of that; look: a place it looks at (world), lw how much; tail: lift, yaw, curl in degrees; lids 0 open - 1 shut; ears 0 hanging - 1 pricked or flying"""
        sp,k=s.sp,s.k; J={}; C,RC,H,RH=b['C'],b['RC'],b['H'],b['RH']; t=f/30; J['chest']=frq(RC*k,C); J['hip']=frq(RH*k,H); J['belly']=frq(slerp(RC,RH,.5)*k,(C+H)/2+(RC[:,2]+RH[:,2])/2*b.get('arch',0)*k)
        na,nl=sp['neck']; N0=(J['chest']@np.r_[na,1])[:3]; Rn=RC@rz(neck[1]*D2)@rx((-38+neck[0])*D2+0); up=Rn@np.array([0,0,1.]); 
        def headat(Rn): J['neck']=frq(Rn*k,N0); return (J['neck']@np.array([0,-.02,nl,1]))[:3]
        hp=headat(Rn); base=RC@rz((neck[1]+head[1])*D2)@rx((neck[0]*.35+head[0])*D2)@ry(head[2]*D2); Rh=base
        if look is not None:
            d=np.asarray(look,float)-hp; yw=math.atan2(d[0],-d[1]); pt=math.atan2(-d[2],math.hypot(d[0],d[1])); want=rz(yw)@rx(pt)@ry(head[2]*D2); rel=RC.T@want; ang=math.degrees(math.acos(clamp((np.trace(rel)-1)/2,-1,1))); Rh=slerp(base,RC@slerp(I3,rel,min(1,78/max(ang,1e-3))),lw); Rn2=slerp(Rn,Rn@rz(clamp((yw-math.atan2((RC@np.array([0,-1.,0]))[0],-(RC@np.array([0,-1.,0]))[1])+math.pi)%(2*math.pi)-math.pi,-.8,.8)*.45),lw); Rn=Rn2; hp=headat(Rn)
        J['head']=frq(Rh*k*sp.get('hs',1),hp); J['jaw']=J['head']@frq(rx(jaw*D2),sp['jawat']); J['tongue']=J['jaw']@frq(rx((6+55*tongue)*D2)*max(.02,min(1,.25+tongue)),(0,-abs(sp['nose'][1]-sp['jawat'][1])*(.30+.32*tongue),.085)); ex,ey,ez,er=sp['eye']
        for sd,sg in(('L',1),('R',-1)):
            J['eye'+sd]=J['head']@frq(I3,(sg*ex,ey+er*.45,ez)); J['lid'+sd]=J['head']@frq(ry(sg*angry*D2)@rx((-46+136*lids)*D2),(sg*ex,ey+er*.45,ez)); ax,ay,az=sp['earat']
            J['ear'+sd]=J['head']@frq((ry(-sg*(14+70*ears+4*math.sin(t*2.3+sg+s.ph))*D2)@rx(-(8+20*ears)*D2)) if s.kind=='dog' else ry(sg*(16+4*math.sin(t*1.9+sg*2))*D2)@rx((-6+62*max(0,-ears))*D2),(sg*ax,ay,az))
        # legs: each paw stands where it stands
        for i,(q,sd,sg) in enumerate((('f','L',1),('f','R',-1),('h','L',1),('h','R',-1))):
            P,pp=b['F'][i]; P=np.asarray(P,float); R_=RC if q=='f' else RH; reach=.20*k*clamp((R_.T@(P-(C if q=='f' else H)))[1]/k/.8,-1,1); flat=R_@np.array([0,-1.,0]); yw=math.atan2(flat[0],-flat[1]); Rp=rz(yw)@rx(pp); tip=P+rz(yw)@np.array([0,-.42*k,0]); an=tip+Rp@(np.array([0,.42,sp['paw']])*k); J[q+'p'+sd]=frq(Rp*k,an)
            if q=='f':
                a=(J['chest']@np.array([sg*sp['sh'][0],sp['sh'][1],sp['sh'][2],1]))[:3]+R_[:,1]*reach; l1,l2=[x*k for x in sp['front']]; el,e=knee(a,an,l1,l2,R_@np.array([sg*.12,1.,.1])); J['fu'+sd]=frq(along(el-a,R_[:,1])*k,a); J['fl'+sd]=frq(along(an-el,R_[:,1])*k,el); J['fp'+sd][:3,3]+=e-an; s.miss=max(getattr(s,'miss',0),float(np.linalg.norm(e-an)))
            else:
                a=(J['hip']@np.array([sg*sp['hp'][0],sp['hp'][1],sp['hp'][2],1]))[:3]+R_[:,1]*reach*.5; l1,l2,l3=[x*k for x in sp['back']]; rel=(R_.T@(P-a))[1]/k; hk=b['hock'][i-2] if 'hock' in b else 22-26*clamp(rel,-.9,.9); ho=an+R_@rx(-hk*D2)@np.array([0,0,l3]); kn,e=knee(a,ho,l1,l2,R_@np.array([sg*.16,-1.,.1]))
                for _ in range(3):
                    if np.linalg.norm(e-ho)>1e-3: ho=an+nrm(e-an)*l3; kn,e=knee(a,ho,l1,l2,R_@np.array([sg*.16,-1.,.1]))
                J['hu'+sd]=frq(along(kn-a,R_[:,1])*k,a); J['hl'+sd]=frq(along(ho-kn,R_[:,1])*k,kn); J['hm'+sd]=frq(along(an-ho,R_[:,1])*k,e); J['hp'+sd][:3,3]+=e-ho; s.miss=max(getattr(s,'miss',0),float(np.linalg.norm(e-ho)))
        M=J['hip']@frq(I3,(0,sp['parts'][2][2][1]/2+.02,.42)); 
        for i in range(sp['tail']): lift=(tail[0] if i==0 else tail[2]); w=(tail[1]*(.5 if i else 1)+wag*24*math.sin(t*15-i*.75))*(.55+.25*i); M=M@frq(rz(w*D2)@rx(lift*D2),(0,0,0)); J['t%d'%i]=M; M=M@frq(I3,(0,(.62 if s.kind!='lion' else .76),0))
        s.J=J; [setattr(o,'matrix_world',m4q(J[j])) for j,o in s.o]; [setattr(o,'matrix_world',m4q(J[j]@M_)) for j,o,M_ in s.extra]; s.show(True); return s
    def at(s,j,p): return (s.J[j]@np.r_[np.asarray(p,float),1])[:3]
    def stand(s,loc,yaw,ch=None,hh=None,cp=0.,hpt=0.,feet=None,pp=(0,0,0,0),dx=0.,tw=0.,hock=None,roll=0.,ground=None):
        """standing, sitting or lying: ch, hh = height of chest and hips; cp, hpt = pitch of chest and hips (+ = nose down); feet = four (x, y[, z]) in its own space; tw = bend of the back"""
        sp,k=s.sp,s.k; Rz=rz(yaw); L=sp['len']/2; loc=np.asarray(loc,float); g=ground or (lambda x,y:loc[2]); ch=sp['st'][0] if ch is None else ch; hh=sp['st'][1] if hh is None else hh; W=lambda p:loc+Rz@(np.asarray(p,float)*k); FT=feet or s.neutral(); F=[]
        for q,a in zip(FT,pp): p=W((q[0],q[1],0)); p[2]=g(p[0],p[1])+(q[2]*k if len(q)>2 else 0); F.append((p,a))
        sl=(sum(F[i][0][2] for i in(0,1))-sum(F[i][0][2] for i in(2,3)))/2; zc=(F[0][0][2]+F[1][0][2])/2; zh=(F[2][0][2]+F[3][0][2])/2; c=W((dx,-L,0)); c[2]=zc+ch*k; h=W((dx,L,0)); h[2]=zh+hh*k; pit=-math.atan2(sl,2*L*k)*.8; b=dict(C=c,RC=Rz@rz(tw*D2)@rx(cp*D2+pit)@ry(roll*D2),H=h,RH=Rz@rz(-tw*D2)@rx(hpt*D2+pit)@ry(roll*D2),F=F)
        if hock: b['hock']=hock
        return b
    def neutral(s): sp=s.sp; L=sp['len']/2; return [(sp['sh'][0]+.02,-L+sp['sh'][1]-.0),(-sp['sh'][0]-.02,-L+sp['sh'][1]-.0),(sp['hp'][0]+.02,L+sp['hp'][1]+.22),(-sp['hp'][0]-.02,L+sp['hp'][1]+.22)]
nrmr=lambda D:D/np.maximum(np.linalg.norm(D,axis=1,keepdims=True),1e-9)
def bmix(p,q,w,lift=0.0):                                                          # between two bodies; lift: how high the paws go on the way
    w=clamp(w); u=w*w*(3-2*w); o=dict(C=p['C']*(1-u)+q['C']*u,H=p['H']*(1-u)+q['H']*u,RC=slerp(p['RC'],q['RC'],u),RH=slerp(p['RH'],q['RH'],u),F=[]); o['arch']=p.get('arch',0)*(1-u)+q.get('arch',0)*u
    for i,((a,x),(b,y)) in enumerate(zip(p['F'],q['F'])): v=clamp(w*1.5-.5*(i%2)-.0); v=v*v*(3-2*v); P=np.asarray(a,float)*(1-v)+np.asarray(b,float)*v; P[2]+=lift*math.sin(math.pi*v)*min(1,np.linalg.norm(np.asarray(a,float)-b)*2); o['F'].append((P,x*(1-v)+y*v))
    if 'hock' in p or 'hock' in q: a,b=p.get('hock',(22,22)),q.get('hock',(22,22)); o['hock']=[x*(1-u)+y*u for x,y in zip(a,b)]
    return o
GAIT={'walk':dict(ph=(.25,.75,.0,.5),st=.64,Ls=2.55,sec=1.05,lift=.34,bob=.05,nod=4,roll=2.2,yaw=4.,fly=0),'prowl':dict(ph=(.25,.75,.0,.5),st=.70,Ls=2.2,sec=1.40,lift=.42,bob=.07,nod=5,roll=3.2,yaw=6.,fly=0),'trot':dict(ph=(.0,.5,.5,.0),st=.46,Ls=3.2,sec=.54,lift=.50,bob=.08,nod=3,roll=1.2,yaw=2.,fly=.10,low=.10),'gallop':dict(ph=(.52,.62,.0,.12),st=.27,Ls=6.4,sec=.42,lift=.80,low=.26,bob=.26,nod=7,roll=0.,yaw=0.,fly=.45)}
class QWalk:
    """keys=[(picture,(x,y)),...]: the way of the middle of the body. The body bends into the curves, paws are planned beforehand."""
    def __init__(s,Q,keys,gait='walk',ground=None,soft=.35,phase=0.0,scale=1.0):
        s.Q=Q; g=s.g=GAIT[gait]; k=Q.k; s.ground=ground or (lambda x,y:0.0); s.f0=keys[0][0]; W=Walk([(a/30,(p[0],p[1],0)) for a,p in keys],'walk',1.0,soft=soft); s.n=W.n; s.d=W.dist; s.pos=W.pos; s.yaw=W.yaw; s.Ls=g['Ls']*k*scale; s.v=np.gradient(s.d); full=s.Ls/(g['sec']*30); s.amp=np.clip(s.v/(full*.5),0,1); s.hurry=float(s.v.max()/full); s.phase=phase; s.R=[]
        nt=Q.neutral(); 
        for i in range(4):
            ox,oy=nt[i][0]*k,-nt[i][1]*k; ph=g['ph'][i]+phase; c=s.d/s.Ls+ph; mid=lambda m:(m+g['st']/2-ph)*s.Ls; N_=lambda dd:s.spot(dd,ox,oy); ev=[]; cur=N_(s.d[0]); fr=c[0]%1; m=math.floor(c[0]); moving0=s.v[0]>full*.25; moving1=s.v[-1]>full*.25
            if moving0: cur=N_(mid(m)) if fr<g['st'] else None
            j=0; L=[]
            if cur is None: a=N_(mid(m)); b=N_(mid(m+1)); q=(fr-g['st'])/(1-g['st']); T=(1-g['st'])*s.Ls/max(s.v[0],1e-6); L.append((-q*T,(1-q)*T,a,b)); cur=b; m+=1
            while True:                                                            # when is this paw lifted next, when does it land
                x=np.nonzero(c>=m+g['st'])[0]
                if not len(x): break
                a=float(x[0]); a=a if x[0]==0 else a-1+(m+g['st']-c[x[0]-1])/max(1e-9,c[x[0]]-c[x[0]-1]); a=max(a,L[-1][1]+1 if L else 0); y=np.nonzero(c>=m+1)[0]; T=(1-g['st'])*g['sec']*30*1.5
                if len(y): e=float(y[0]); e=e if y[0]==0 else e-1+(m+1-c[y[0]-1])/max(1e-9,c[y[0]]-c[y[0]-1]); to=N_(mid(m+1)); e=min(max(e,a+4),a+max(T,6))
                elif moving1: e=a+(m+1-(m+g['st']))*s.Ls/max(s.v[-1],1e-6); to=N_(mid(m+1))
                else: e=a+max(7,T*.6); to=N_(s.d[-1])
                if not moving1 and np.linalg.norm((to-N_(s.d[-1]))[:2])<s.Ls*.0: to=N_(s.d[-1])
                L.append((a,e,cur,to)); cur=to; m+=1
            if not moving1 and np.linalg.norm((cur-N_(s.d[-1]))[:2])>.18*k: a=max(L[-1][1]+2 if L else 0,s.n-7+4*(i%2)+2*(i//2)); L.append((a,a+8,cur,N_(s.d[-1]))); cur=N_(s.d[-1])
            s.R.append((L,cur if not L else None))
        s.end=max([s.n]+[L[-1][1] for L,_ in s.R if L])+s.f0
    def path(s,dd):                                                                # the place on the way after dd; straight on before and after
        if dd<=s.d[0]: p=s.pos[0][:2]; y=s.yaw[0]; e=dd-s.d[0]
        elif dd>=s.d[-1]: p=s.pos[-1][:2]; y=s.yaw[-1]; e=dd-s.d[-1]
        else: return np.array([np.interp(dd,s.d,s.pos[:,0]),np.interp(dd,s.d,s.pos[:,1])]),float(np.interp(dd,s.d,s.yaw))
        return p+e*np.array([math.sin(y),-math.cos(y)]),y
    def spot(s,dd,ox,oy): p,y=s.path(dd+oy); q=p+ox*np.array([math.cos(y),math.sin(y)]); return np.array([q[0],q[1],s.ground(q[0],q[1])])
    def foot(s,i,f):
        L,c=s.R[i]; g=s.g; k=s.Q.k; t=f-s.f0
        if c is not None: return c,0.0
        if t<=L[0][0]: return L[0][2],0.0
        for q,(a,e,p,to) in enumerate(L):
            if t<a: v=float(np.interp(t,np.arange(s.n+1),s.amp)); return p,.62*v*clamp(1-(a-t)/(g['st']*g['sec']*30*.30))**1.5
            if t<e:
                u=(t-a)/(e-a); w=u*u*(3-2*u); far=min(1,np.linalg.norm((to-p)[:2])/(s.Ls*.45)); P=p*(1-w)+to*w; P[2]+=g['lift']*k*(.35+.65*far)*math.sin(math.pi*u)**.9*(1.12-.35*u); v=float(np.interp(clamp(t,0,s.n),np.arange(s.n+1),s.amp)); return P,.62*v*(1-u)**2+(.80*math.sin(math.pi*min(1,u*1.2))*(1-u)-.30*math.sin(math.pi*u)*u)*(.4+.6*far)
        return L[-1][3],0.0
    def marks(s,depth=.10,kf=.30):                                                 # where and when the paws come down
        out=[]
        for i,(L,c) in enumerate(s.R):
            for a,e,p,to in L: d,y=0,s.yaw[int(clamp(e,0,s.n))]; out.append((e+s.f0,to[0]+0*math.sin(y),to[1],kf*s.Q.k,kf*1.25*s.Q.k,depth,y))
        return sorted(out)
    def at(s,f):
        Q,g=s.Q,s.g; k,sp=Q.k,Q.sp; t=clamp(f-s.f0,0,s.n); dd=float(np.interp(t,np.arange(s.n+1),s.d)); a=float(np.interp(t,np.arange(s.n+1),s.amp)); c=dd/s.Ls+s.phase; L=sp['len']/2*k; F=[s.foot(i,f) for i in range(4)]; pc,yc=s.path(dd+L); ph,yh=s.path(dd-L); gz=lambda p,y:sum(s.ground(p[0]+x*math.cos(y)*.45*k,p[1]+x*math.sin(y)*.45*k) for x in(-1,1))/2
        q=2*math.pi; fly=g['fly']; b2=math.cos(2*q*c+.6) if not fly or fly<.2 else 0; zc=gz(pc,yc)+k*(sp['st'][0]-g.get('low',.03)*a-g['bob']*a*math.cos(2*q*c+q*.18)); zh=gz(ph,yh)+k*(sp['st'][1]-g.get('low',.03)*a-g['bob']*a*math.cos(2*q*c-q*.10)); 
        if fly>.2: zc=gz(pc,yc)+k*(sp['st'][0]-g['low']*a+g['bob']*a*math.sin(q*(c-.02))); zh=gz(ph,yh)+k*(sp['st'][1]-g['low']*a+g['bob']*a*math.sin(q*(c+.42)))
        v=pc-ph; yb=math.atan2(v[0],-v[1]); pit=-math.atan2(zc-zh-k*(sp['st'][0]-sp['st'][1]),2*L); C=np.array([pc[0],pc[1],zc]); H=np.array([ph[0],ph[1],zh]); sw=a*g['yaw']*D2*math.sin(q*c); rl=a*g['roll']*D2*math.sin(q*c+.8)
        return dict(C=C,RC=rz(yb+.75*wrapq(yc-yb)+sw)@rx(pit)@ry(rl),H=H,RH=rz(yb+.75*wrapq(yh-yb)-sw)@rx(pit)@ry(-rl),F=F,c=c,amp=a,nod=a*g['nod']*math.cos(2*q*c+q*.3),arch=(.10*a*math.sin(q*(c+.1)) if fly>.2 else 0),yaw=yb)
wrapq=lambda x:(x+math.pi)%(2*math.pi)-math.pi
