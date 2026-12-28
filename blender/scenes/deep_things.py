# Things met on the way down: signs on a rope, glowing plankton, jellyfish, the whale; and how a body is turned in the water. Runs after deep_lib.py.
def orient(h,c):                                                                   # turn of a body in the water: h = where the head points, c = where the chest looks (as far as possible)
    z=nrm(A(h,float)); y=-(A(c,float)-z*(A(c,float)@z)); y=nrm(y); return np.stack([np.cross(y,z),y,z],1)
def sway(f,s=0): t=f/30; return A([noise1(t*.5,s),noise1(t*.5,s+3),noise1(t*.5,s+7)])
def camto(e,t,ang,f=0,s=0,hand=.10,roll=0.0): e=A(e,float)+sway(f,s)*hand; return e,rot_(e,A(t,float),roll+.012*noise1(f/30,s+2)),math.radians(ang)
_FNT=bpy.data.fonts.load(os.path.abspath(HERE+'/../public/fonts/Poppins-Bold.ttf'))
def letters(s,size,m,depth=.02):
    c=bpy.data.curves.new('txt','FONT'); c.body=s; c.font=_FNT; c.size=size; c.extrude=depth; c.align_x='CENTER'; c.align_y='CENTER'; c.materials.append(m); o=bpy.data.objects.new('txt',c); col.objects.link(o); return o
def glowmat(name,c,e):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); em=node(n,'ShaderNodeEmission',i_Color=srgb(c),i_Strength=e); n.links.new(em.outputs[0],node(n,'ShaderNodeOutputMaterial').inputs[0]); m.cycles.emission_sampling='NONE'; return m,em
class Glow:                                                                        # small living lights in the dark; groups wake up at their own time
    def __init__(s,n,seed=1,box=(26,16,22),size=(.05,.15),groups=6):
        rg=random.Random(seed); s.M=[glowmat('gl%d_%d'%(seed,i),('#4df3ff','#7dffd8','#5aa8ff','#9df7ff','#42ffc0','#8fc7ff')[i%6],8) for i in range(groups)]; s.o=[]; s.q=[]; s.box=box
        for i in range(n):
            b_=B(); g=i%groups
            if i<groups: b_.blob((0,0,0),(1,1,1),s.M[g][0],1,0); s.me=getattr(s,'me',[])+[b_.obj('gl')]
            o=put(s.me[g],(0,0,0))[0]; s.o.append(o); s.q.append((rg.uniform(-1,1)*box[0],rg.uniform(-1,1)*box[1],rg.uniform(-1,1)*box[2],rg.uniform(*size)*rg.uniform(.5,1),rg.uniform(0,6.28)))
        s.show(False)
    def show(s,v): [setattr(o,'hide_render',not v) for o in s.o]
    def pose(s,f,c,on=lambda g:1.0,push=None,flow=(0,0,0),blur=0.0):                # a box of lights around c that is filled again and again as he moves
        t=f/30; s.show(True); X,Y,Z=s.box
        for g,(m,e) in enumerate(s.M): e.inputs[1].default_value=9*on(g)*(.8+.2*math.sin(t*(1.3+.4*g)+g*2))
        for o,(x,y,z,r,ph) in zip(s.o,s.q):
            q=[]
            for v,cc,b_,fl in((x,c[0],X,flow[0]),(y,c[1],Y,flow[1]),(z,c[2],Z,flow[2])): v=v+fl*t; q.append(cc+((v-cc+b_)%(2*b_))-b_)
            p=A(q)+A([math.sin(t*.8+ph),math.cos(t*.7+ph*2),math.sin(t*.6+ph*3)])*.35
            if push: p=push(p)
            e=max(abs(p[0]-c[0])/X,abs(p[1]-c[1])/Y,abs(p[2]-c[2])/Z); k=clamp((1-e)*6); o.location=tuple(p); o.scale=(max(1e-4,r*k*nearcam(p)),)*3
class Jelly:
    def __init__(s,seed=1,c='#59c9ff'):
        rg=random.Random(seed); s.m=bpy.data.materials.new('jelly%d'%seed); s.m.use_nodes=True; n=s.m.node_tree; n.nodes.clear(); lw=node(n,'ShaderNodeLayerWeight',i_Blend=.5); tr=node(n,'ShaderNodeBsdfTransparent'); s.e=node(n,'ShaderNodeEmission',i_Color=srgb(c),i_Strength=2.0); mi=node(n,'ShaderNodeMixShader'); n.links.new(M2(n,'MULTIPLY_ADD',M2(n,'POWER',lw.outputs['Facing'],1.4),.80,.14),mi.inputs[0]); n.links.new(tr.outputs[0],mi.inputs[1]); n.links.new(s.e.outputs[0],mi.inputs[2]); n.links.new(mi.outputs[0],node(n,'ShaderNodeOutputMaterial').inputs[0]); s.m.cycles.emission_sampling='NONE'
        th=np.linspace(0,2*np.pi,33); a=np.linspace(.02,1.62,12); T,A_=np.meshgrid(th,a,indexing='ij'); s.X,s.Y,s.Z=np.sin(A_)*np.cos(T)*(1+.05*np.cos(8*T)*(A_/1.6)**4),np.sin(A_)*np.sin(T)*(1+.05*np.cos(8*T)*(A_/1.6)**4),np.cos(A_)*.85; s.bell=grid('bell',s.X,s.Y,s.Z,s.m); s.arms=[Rope(16,.035 if i%2 else .06,s.m,'tent',2) for i in range(9)]; s.ph=rg.uniform(0,6.28); s.A=A_; s.show(False)
    def show(s,v): [setattr(o,'hide_render',not v) for o in [s.bell]+[r.o for r in s.arms]]
    def pose(s,f,p,k=1.0,tilt=(0,0),glow=2.0):
        t=f/30; s.show(True); w=t*2.6+s.ph; q=.5+.5*math.sin(w); r=1-.20*q*np.clip(s.A/1.6,0,1)**2; V_=np.stack([s.X*r,s.Y*r,s.Z*(1+.12*q)],-1).reshape(-1,3); s.bell.data.vertices.foreach_set('co',V_.astype(np.float32).ravel()); s.bell.data.update(); s.e.inputs[1].default_value=glow*(.8+.3*q); R_=rx(tilt[0])@ry(tilt[1]); M=fr_(R_*k,A(p,float)+A([0,0,.35*math.sin(w-1)*k])); s.bell.matrix_world=m4x(M)
        for i,rp in enumerate(s.arms): an=i*2*math.pi/9; rr=.62 if i%2 else .30; u=np.linspace(0,1,16); L_=(3.2 if i%2 else 2.3); P=np.stack([math.cos(an)*rr*(1-.18*q)*(1-.4*u)+.16*u*np.sin(w-u*4+i),math.sin(an)*rr*(1-.18*q)*(1-.4*u)+.16*u*np.cos(w-u*4+i*2),-.02-u*L_],1); rp.set((M[:3,:3]@P.T).T+M[:3,3]); rp.c.bevel_depth=(.035 if i%2 else .06)*k
# ==== the whale: a Cuvier's beaked whale, the deepest diver of all. Its body bends in a wave; everything on it follows
class Whale:
    def __init__(s,L=26.0):
        s.L=L; m,nt,b=mat('whale','#8d7a66',.42); LK=nt.links; P=node(nt,'ShaderNodeTexCoord').outputs['UV']; sp=node(nt,'ShaderNodeSeparateXYZ'); LK.new(P,sp.inputs[0]); g=node(nt,'ShaderNodeNewGeometry'); nz=node(nt,'ShaderNodeTexNoise',i_Scale=5,i_Detail=7); LK.new(P,nz.inputs['Vector']); f=M2(nt,'ADD',sp.outputs[0],M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',nz.outputs[0],.5),.10)); c=mixc(nt,ramp2(nt,f,.10,.30),srgb('#efe6d6'),srgb('#7c8794')); c=mixc(nt,M2(nt,'MULTIPLY',ramp2(nt,sp.outputs[1],.60,.95),.75),c,srgb('#d9dfe2')); sc_=node(nt,'ShaderNodeTexWave',i_Scale=1.1,i_Distortion=14,i_Detail=3); LK.new(P,sc_.inputs['Vector']); c=mixc(nt,M2(nt,'MULTIPLY',ramp2(nt,sc_.outputs[1],.98,1.0),.14),c,srgb('#f3efe6')); LK.new(c,b.inputs['Base Color']); b.inputs['Coat Weight'].default_value=.35; bp=node(nt,'ShaderNodeBump',i_Strength=.25,i_Distance=.10); LK.new(nz.outputs[0],bp.inputs['Height']); LK.new(bp.outputs[0],b.inputs['Normal']); s.m=m
        U=[0,.015,.04,.07,.10,.14,.20,.30,.42,.55,.68,.80,.90,.96,1.0]; W=[.12,.30,.42,.52,.80,1.18,1.55,1.95,2.10,1.95,1.55,1.02,.55,.36,.30]; Hh=[.10,.24,.34,.50,.95,1.40,1.75,2.15,2.35,2.20,1.80,1.25,.80,.60,.50]; ZC=[-.55,-.55,-.52,-.42,-.10,.02,.05,.05,0,0,.05,.12,.18,.20,.20]
        from scipy.interpolate import PchipInterpolator as PI; u=np.linspace(0,1,110); th=np.linspace(0,2*np.pi,61); T,U_=np.meshgrid(th,u,indexing='ij'); w,h,zc=PI(U,W)(U_),PI(U,Hh)(U_),PI(U,ZC)(U_); n_=.72; cx=np.sign(np.cos(T))*np.abs(np.cos(T))**n_; sz=np.sign(np.sin(T))*np.abs(np.sin(T))**n_
        s.B=np.stack([U_*L,w*cx,zc+h*sz],-1); s.body=grid('whale',s.B[...,0],s.B[...,1],s.B[...,2],m); s.uv(s.body,U_,.5-.5*sz); s.u=U_
        s.parts=[]                                                                 # fins: thin grids with a u of their own, so that they bend with the body
        def fin(name,P0,P1,c0,c1,thick,sweep=0.0,n=18):                            # from root P0 to tip P1; chord c0 -> c1 along x
            a=np.linspace(0,1,n); q=np.linspace(0,2*np.pi,25); Q,A_=np.meshgrid(q,a,indexing='ij'); ch=c0*(1-A_)+c1*A_; ch=ch*np.sqrt(np.clip(1-(A_-.0)**8,0,1)); base=(A(P0)[None,None]*(1-A_[...,None])+A(P1)[None,None]*A_[...,None]); d=nrm(A(P1,float)-A(P0,float)); nn=nrm(np.cross(d,[1,0,0])); base=base+A([1,0,0])*((sweep*A_**1.6)[...,None]); X=base+A([1,0,0])*(ch*.5*np.cos(Q))[...,None]+nn*(thick*(1-.75*A_)*np.sin(Q)*(.55+.45*np.cos(Q)*-1))[...,None]; o=grid(name,X[...,0],X[...,1],X[...,2],m); s.uv(o,X[...,0]*0+.6,X[...,0]*0+.3); s.parts.append((o,X)); return o
        fin('dorsal',(L*.66,0,1.75),(L*.69,0,3.15),2.6,.5,.16,1.1)
        for sg in(1,-1): fin('flipper',(L*.23,sg*1.35,-1.0),(L*.29,sg*3.2,-2.4),1.7,.7,.16,.6); fin('fluke',(L*.985,0*sg,.2),(L*1.035,sg*4.3,.25),2.6,.5,.18,1.3)
        ew=mat('weye','#ffffff',.08,Coat_Weight=1.0)[0]; ep=mat('wpup','#07090c',.04,Coat_Weight=1.0)[0]; eg=glowmat('wglint','#ffffff',3.0)[0]; s.eye=[]; s.lid=[]
        for sg in(1,-1):
            b_=B(); b_.blob((0,0,0),(.46,.20,.46),ew,3,0); b_.blob((-.05,sg*.13,0),(.27,.13,.27),ep,3,0); b_.blob((-.14,sg*.245,.11),(.07,.03,.07),eg,1,0); s.eye.append((mk(b_,'weye'),sg)); b_=B(); b_.blob((0,0,0),(.53,.27,.53),m,3,0); s.lid.append((mk(b_,'wlid'),sg))
        s.mouth=Rope(24,.055,mat('wm','#2a2422',.6)[0],'wmouth'); s.all=[s.body]+[o for o,_ in s.parts]+[o for o,_ in s.eye+s.lid]+[s.mouth.o]; s.show(False)
    def uv(s,o,U_,V_): me=o.data; l=me.uv_layers.new(name='UVMap'); vi=np.zeros(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); q=np.stack([U_.ravel(),V_.ravel()],1)[vi]; l.data.foreach_set('uv',q.astype(np.float32).ravel())
    def show(s,v): [setattr(o,'hide_render',not v) for o in s.all]
    def side(s,u,sg,z): i=int(round(u*109)); r=s.B[:,i]; k=np.argmin(np.abs(r[:,2]-z)+100*(r[:,1]*sg<0)); return r[k]
    def pose(s,f,p,h,up=(0,0,1),beat=1.0,lid=0.0,smile=0.0,ph=0.0,yawb=0.0,k=1.0):
        """p: the middle of its head, h: where it swims. lid 0 open .. 1 closed"""
        s.show(True); t=f/30; w=2*math.pi*t*.42*beat+ph; hx=-nrm(A(h,float)); z=nrm(A(up,float)-hx*(A(up,float)@hx)); y=np.cross(z,hx); M=fr_(np.stack([hx,y,z],1)*k,A(p,float)); L=s.L; s.mouth.c.bevel_depth=.055*k
        def bend(X): u=X[...,0]/L; a=.10+1.75*np.clip(u-.18,0,1)**1.7*1.9; ang=w-u*3.4; dz=a*np.sin(ang)-.10*math.sin(w); sl=np.clip(a*np.cos(ang)*-3.4/L*1.0,-.6,.6); o=X.copy(); o[...,2]+=dz+0; o[...,1]+=yawb*np.clip(u-.15,0,1)**2*L; k=np.clip((u-.95)/.05,0,1); o[...,2]+=k*(X[...,0]-L*.97)*(-sl)*1.2; return o
        def put_(o,X): V_=bend(X).reshape(-1,3); o.data.vertices.foreach_set('co',V_.astype(np.float32).ravel()); o.data.update(); o.matrix_world=m4x(M)
        put_(s.body,s.B); [put_(o,X) for o,X in s.parts]
        for (o,sg),(l,_) in zip(s.eye,s.lid):
            q=s.side(.118,sg,.18); C=fr_(rz(-sg*.10),A([q[0],q[1]-sg*.02,q[2]])); o.matrix_world=m4x(M@C); c=clamp(lid); place4(l,M@C@fr_(I3,(0,-sg*.10*(1-c)-0*sg,.62*(1-c)+.0))@np.diag([1,1,.55+.45*c,1]),c>.04)
        n=24; k=np.linspace(-1,1,n); U_=.012+.082*(1-np.abs(k)) if False else .004+.098*np.abs(k); PT=[]
        for kk,uu in zip(k,U_): sg=1 if kk>=0 else -1; q=s.side(uu,sg,-.62+.55*smile*max(0,(abs(kk)-.55)/.45)**2+.12*abs(kk)); PT.append(q*A([1,1.012,1])+A([-.02,0,0]))
        s.mouth.set((M@np.c_[A(PT),np.ones(n)].T).T[:,:3]); s.M=M
    def at(s,q): return (s.M@A([*q,1.]))[:3]
SNOW=[]; _b=B(); _b.blob((0,0,0),(1,1,1),mat('flake','#cfe6ea',.9)[0],1,.2); _me=_b.obj('flake'); rg=random.Random(8)    # small white specks in the water: they show how fast he goes
for k in range(150 if FAST else 260): SNOW.append((put(_me,(0,0,0))[0],rg.random(),rg.random(),rg.random(),rg.uniform(.012,.04)))
def nearcam(p): e=frame.cur.cam(NOW[0])[0]; return clamp((np.linalg.norm(A(p)-e)-3.0)/2.5)
def specks(c,box=(13,16,14)):
    for o,u,v,w,r in SNOW: q=[cc-b_+((x*2*b_-cc)%(2*b_)) for x,cc,b_ in zip((u,v,w),c,box)]; e=max(abs(a-cc)/b_ for a,cc,b_ in zip(q,c,box)); o.hide_render=False; o.location=q; o.scale=(max(1e-4,r*clamp((1-e)*6)*nearcam(q)),)*3
def torch(P):                                                                      # a lamp for the dark, held in the right hand
    b=B(); D_=mat('tor','#e2442f',.35,Coat_Weight=.5)[0]; b.cone((-.5,0,-2.25),.22,1.0,D_,18,r2=.20); b.cone((-.5,0,-2.86),.38,.52,mat('tor2','#15171a',.4)[0],18,r2=.24); o=mk(b,'torch'); b=B(); s_glass,s_e=glowmat('torchglass','#fff3cf',14); b.blob((-.5,0,-3.10),(.33,.33,.06),s_glass,3,0); g=mk(b,'torchg'); P.add('armR',o); P.add('armR',g)
    l=bpy.data.lights.new('beam','SPOT'); l.spot_size=44*D2R; l.spot_blend=.6; l.shadow_soft_size=.3; l.color=srgb('#fff0cc')[:3]; L_=bpy.data.objects.new('beam',l); col.objects.link(L_); L_.visible_camera=False
    P.tor=(o,g,L_,s_e); return P
torch(K)
BEAM=[]
def torchlight(on,tgt=None,e=5200,cone=1.0,L=15.0):                                # on 0..1, below 0: the lamp is in his pocket; tgt: where the light points (else along the lamp)
    o,g,L_,em=K.tor; o.hide_render=on<0; g.hide_render=on<0; L_.hide_render=on<=.01; BEAM[:]=[]
    if on<=.01: em.inputs[1].default_value=0; return
    p=(K.J['armR']@A([-.5,0,-3.2,1]))[:3]; d=nrm(K.J['armR'][:3,:3]@A([0,0,-1.])) if tgt is None else nrm(A(tgt,float)-p); L_.location=tuple(p); L_.rotation_euler=V(tuple(d)).to_track_quat('-Z','Y').to_euler(); L_.data.energy=e*on; em.inputs[1].default_value=14*on; BEAM.append(dict(p=p,d=d,e=.16*on*cone,L=L))
TILT=-28
def roomy(p,sd='R',x=1.0,w=1.0):                                                 # an arm that goes up passes wide of a tilted head
    d=p['a'+sd]@A([0,0,-1.]); u=ease(clamp((d[2]+.35)/.55))*w; sg=1 if sd=='L' else -1; d2=nrm(lerp(d,nrm(A([sg*x,min(d[1],-.25)-.10,d[2]*.42])),u)); k_=np.cross(d,d2); c=float(d@d2); K_=A([[0,-k_[2],k_[1]],[k_[2],0,-k_[0]],[-k_[1],k_[0],0]]); o=dict(p); o['a'+sd]=(I3+K_+K_@K_/(1+c))@p['a'+sd]; return o
def sea_(top,deep_,dz,ds,lv=0.0,**k): return dict(dict(top=top,deep=deep_,dz=dz,ds=ds,z=lv,rays=1.6,rw=22,rz=90,dim=.15,k=(.010,.0025,.001)),**k)
nerv=lambda f,l='':'nervous__'+('b' if blink(f/30,3) else l)
# ==== the plastic bag: a thin sack with two handles that breathes in the water
class Bag:
    def __init__(s):
        m=bpy.data.materials.new('bag'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); L=n.links; g=node(n,'ShaderNodeTexCoord'); nz=node(n,'ShaderNodeTexNoise',i_Scale=3.2,i_Detail=6,i_Distortion=1.2); L.new(g.outputs['UV'],nz.inputs['Vector']); bp=node(n,'ShaderNodeBump',i_Strength=.9,i_Distance=.12); L.new(nz.outputs[0],bp.inputs['Height']); d=node(n,'ShaderNodeBsdfDiffuse',i_Color=(.86,.90,.92,1)); t=node(n,'ShaderNodeBsdfTranslucent',i_Color=(.80,.88,.92,1)); gl=node(n,'ShaderNodeBsdfGlossy',i_Roughness=.22); [L.new(bp.outputs[0],q_.inputs['Normal']) for q_ in(d,t,gl)]; a=node(n,'ShaderNodeMixShader',i_Fac=.5); L.new(d.outputs[0],a.inputs[1]); L.new(t.outputs[0],a.inputs[2]); b=node(n,'ShaderNodeMixShader',i_Fac=.14); L.new(a.outputs[0],b.inputs[1]); L.new(gl.outputs[0],b.inputs[2]); L.new(b.outputs[0],node(n,'ShaderNodeOutputMaterial').inputs[0]); s.m=m; s.dt=(d,t,gl)
        th=np.linspace(0,2*np.pi,73); v=np.linspace(0,1,44); T,V_=np.meshgrid(th,v,indexing='ij'); s.T,s.V=T,V_; r=np.sqrt(np.clip(1-(1-np.clip(V_/.24,0,1))**2,0,1)); s.R=r*(1-.16*V_); s.o=grid('bag',np.cos(T)*s.R,np.sin(T)*s.R*.55,V_*2.5,m); me=s.o.data; l=me.uv_layers.new(name='UVMap'); vi=np.zeros(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); l.data.foreach_set('uv',np.stack([T.ravel()/2,V_.ravel()*2],1)[vi].astype(np.float32).ravel())
        s.h=[]
        for sg in(1,-1): u=np.linspace(0,1,24); w=np.linspace(-.13,.13,4); U,W=np.meshgrid(u,w,indexing='ij'); o=grid('bagh',U,W,U,m); s.h.append((o,U,W,sg))
        s.show(False)
    def dim(s,v): [setattr(q_.inputs['Color'],'default_value',(c_[0]*v,c_[1]*v,c_[2]*v,1)) for q_,c_ in zip(s.dt,((.86,.90,.92),(.80,.88,.92),(.8,.8,.8)))]   # nearly black: only a shape in the dark
    def show(s,v): [setattr(o,'hide_render',not v) for o in [s.o]+[h[0] for h in s.h]]
    def pose(s,f,p,R_=I3,k=1.0,full=1.0,sq=0.0):                                    # p: the middle of the handles; the sack hangs or trails along -z of R_; full: how much water is in it; sq: squeezed at the top by a hand
        s.show(True); t=f/30; T,V_=s.T,s.V; w=1-V_; a=(1.0+.10*np.sin(3*T+V_*5-t*2.4)+.07*np.sin(5*T-V_*7+t*3.1)+.05*np.sin(9*T+V_*11))*s.R*(.55+.45*full); pin=1-.78*sq*np.clip((V_-.45)/.55,0,1)**1.3; X=np.cos(T)*a*pin; Y=np.sin(T)*a*pin*(.40+.30*full); Z=-(.62+w*2.35)+.05*np.sin(T*4+t*2)*V_; sw=w**1.5; X=X+.30*np.sin(t*1.7-w*2.4)*sw; Y=Y+.26*np.sin(t*1.3-w*2.0+1)*sw; M=fr_(A(R_)*k,A(p,float))
        def put_(o,X,Y,Z): o.data.vertices.foreach_set('co',np.stack([X,Y,Z],-1).reshape(-1,3).astype(np.float32).ravel()); o.data.update(); o.matrix_world=m4x(M)
        put_(s.o,X,Y,Z)
        for o,U,W,sg in s.h: q=np.pi*U; c=(.55*(1-.55*sq)); X=np.cos(q)*c+W*np.cos(q)*.6; put_(o,X,sg*(.16*(1-sq)+.02)*np.ones_like(U)+W*.15,-.70+np.sin(q)*(.78+W*.6))
TREAD=arm(arm(lean(rest(),2),'R',(.75,-.60,-.25)),'L',(.75,-.60,-.25)); PULL=arm(arm(lean(rest(),4),'R',(.12,-.55,-1)),'L',(.75,-.60,-.25)); HOLD=arm(arm(lean(rest(),1),'R',(.42,-.40,-1)),'L',(.80,-.50,-.35)); AHEAD=arm(arm(lean(rest(),-3),'R',(.90,-.40,.85)),'L',(.85,-.45,.10)); AHEAD['lL']=_limb(.12,.06); AHEAD['lR']=_limb(-.12,-.06)
