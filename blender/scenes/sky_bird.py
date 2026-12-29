# The vulture (Rueppell's griffon, the highest flying bird there is): every feather is its own leaf, the wings bend in three joints, the head turns, the lids are heavy. Runs after sky_lib.py.
# Its own frame: it flies towards -Y, up is z, its left wing is at +X. About 11 units from tip to tip.
def leafmat(n,c,edge,w=.30,rough=.75):
    m,nt,b=mat(n,c,rough); L=nt.links; uv=node(nt,'ShaderNodeTexCoord').outputs['UV']; s=node(nt,'ShaderNodeSeparateXYZ'); L.new(uv,s.inputs[0]); u=M2(nt,'ABSOLUTE',M2(nt,'MULTIPLY_ADD',s.outputs[0],2.,-1.)); e=M2(nt,'MAXIMUM',ramp2(nt,s.outputs[1],1-w,1-w*.35),M2(nt,'MULTIPLY',ramp2(nt,u,1-w*.8,1.0),M2(nt,'MULTIPLY',s.outputs[1],.8))); at=node(nt,'ShaderNodeAttribute',attribute_name='rnd'); hs=node(nt,'ShaderNodeHueSaturation'); hs.inputs['Color'].default_value=srgb(c); L.new(M2(nt,'MULTIPLY_ADD',at.outputs['Fac'],.7,.65),hs.inputs['Value']); q=mixc(nt,M2(nt,'MULTIPLY',e,.85),hs.outputs[0],srgb(edge)); rib=M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',1.0,ramp2(nt,u,.02,.10)),.45); q=mixc(nt,rib,q,srgb('#2a1a10')); L.new(q,b.inputs['Base Color']); b.inputs['Sheen Weight'].default_value=.15; return m
FD=leafmat('fdark','#5a3b26','#e6cda4',.22); FQ=leafmat('fquill','#33231a','#6e5644',.14); FU=leafmat('funder','#a98a68','#efe0c2',.25); FW=leafmat('fwhite','#efe8da','#ffffff',.3,.9); FT=leafmat('ftail','#3a281d','#8d735a',.14)
NU,NV=5,8
class Leaves:                                                                      # many leaves in one mesh; W: half width, Ln: length, dr: how much the tip hangs, cm: how round across
    def __init__(s,name,m,W,Ln,dr,cm):
        n=len(W); s.n=n; u=np.linspace(-1,1,NU); v=np.linspace(0,1,NV); U,V_=np.meshgrid(u,v,indexing='ij'); sh=np.clip(V_/.16,.25,1)**.6*np.sqrt(np.clip(1-np.clip((V_-.60)/.40,0,1)**2.2,0,1)); s.X=np.stack([U*sh,V_,np.zeros_like(U)],-1); s.U,s.V=U,V_; s.W,s.L,s.dr,s.cm=[np.asarray(q,float) for q in(W,Ln,dr,cm)]
        F=A([[i*NV+j,(i+1)*NV+j,(i+1)*NV+j+1,i*NV+j+1] for i in range(NU-1) for j in range(NV-1)]); F=(F[None]+np.arange(n)[:,None,None]*NU*NV).reshape(-1,4); me=bpy.data.meshes.new(name); me.from_pydata(np.zeros((n*NU*NV,3)).tolist(),[],F.tolist()); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(F)); a=me.attributes.new('rnd','FLOAT','FACE'); rg=np.random.default_rng(3); a.data.foreach_set('value',np.repeat(rg.uniform(0,1,n),(NU-1)*(NV-1)).astype(np.float32)); uv=me.uv_layers.new(name='UVMap'); vi=np.zeros(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); q=np.tile(np.stack([(U.ravel()+1)/2,V_.ravel()],1),(n,1)); uv.data.foreach_set('uv',q[vi].astype(np.float32).ravel()); s.o=bpy.data.objects.new(name,me); col.objects.link(s.o)
    def set(s,O,X,Y,Z,M,dr=None):                                                  # O: where each leaf grows, Y: where it points, X: across, Z: its upper side
        d=s.dr if dr is None else dr; x=s.X[None,...,0]*s.W[:,None,None]; y=s.X[None,...,1]*s.L[:,None,None]; z=-s.cm[:,None,None]*(s.X[None,...,0]**2)*s.W[:,None,None]-d[:,None,None]*(s.V[None]**2)*s.L[:,None,None]; P=O[:,None,None]+x[...,None]*X[:,None,None]+y[...,None]*Y[:,None,None]+z[...,None]*Z[:,None,None]; s.o.data.vertices.foreach_set('co',P.reshape(-1,3).astype(np.float32).ravel()); s.o.data.update(); s.o.matrix_world=m4x(M)
def frames(Y,Z):                                                                   # from "points along" and "up" to a full frame for each leaf
    Y=Y/np.linalg.norm(Y,axis=1)[:,None]; Z=Z-Y*(Z*Y).sum(1)[:,None]; Z=Z/np.linalg.norm(Z,axis=1)[:,None]; return np.cross(Y,Z),Y,Z
def tube(o,P,r,sq=1.0):                                                            # a soft hose through points P with thickness r; o has (n,17) points
    P=A(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; up=np.tile(A([1.,0,0]),(len(P),1)); N_=np.cross(T,up); N_/=np.linalg.norm(N_,axis=1)[:,None]; Bn=np.cross(T,N_); th=np.linspace(0,2*np.pi,17); return P[:,None]+(np.cos(th)[None,:,None]*N_[:,None]*sq+np.sin(th)[None,:,None]*Bn[:,None])*np.asarray(r)[:,None,None]
def upd(o,P,M): o.data.vertices.foreach_set('co',P.reshape(-1,3).astype(np.float32).ravel()); o.data.update(); o.matrix_world=m4x(M)
class Vulture:
    def __init__(s):
        rg=np.random.default_rng(8); s.all=[]; keep=lambda o:(s.all.append(o),o)[1]; SK,nt,b=mat('vskin','#b9a29a',.6); q=node(nt,'ShaderNodeTexNoise',i_Scale=9,i_Detail=6); tc=node(nt,'ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],q.inputs['Vector']); nt.links.new(mixc(nt,ramp2(nt,q.outputs[0],.35,.7),srgb('#a48d8a'),srgb('#d6c5b8')),b.inputs['Base Color']); bp=node(nt,'ShaderNodeBump',i_Strength=.35,i_Distance=.05); nt.links.new(q.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal']); b.inputs['Subsurface Weight'].default_value=.12; b.inputs['Subsurface Scale'].default_value=.1
        BD=mat('vbody','#4a3020',.9)[0]; HN,nt,b=mat('vhorn','#e0b064',.28,Coat_Weight=.5); sp=node(nt,'ShaderNodeSeparateXYZ'); nt.links.new(node(nt,'ShaderNodeTexCoord').outputs['Object'],sp.inputs[0]); nt.links.new(mixc(nt,ramp2(nt,sp.outputs[1],-1.02,-.80),srgb('#3b3230'),srgb('#e8bb6c')),b.inputs['Base Color']); DK=mat('vdark','#151013',.4)[0]; LEG=mat('vleg','#8f8a80',.6)[0]
        # the body
        yy=np.linspace(-1.35,1.55,40); th=np.linspace(0,2*np.pi,33); s.rx=lambda y:np.interp(y,[-1.36,-1.2,-.7,-.1,.6,1.2,1.56],[.02,.42,.74,.80,.62,.32,.02]); s.rz=lambda y:np.interp(y,[-1.36,-1.2,-.7,-.1,.6,1.2,1.56],[.02,.44,.72,.74,.55,.26,.02]); Y,T=np.meshgrid(yy,th,indexing='ij'); s.body=keep(grid('vbody',s.rx(Y)*np.cos(T),Y,s.rz(Y)*np.sin(T)+.06*Y,BD))
        rows=[(y,j) for j,y in enumerate(np.linspace(-1.18,1.15,15))]; O,Yd,Zd,W,Ln=[],[],[],[],[]
        for y,j in rows:
            n=max(8,int(2*math.pi*(s.rx(y)+s.rz(y))/2/.26))
            for i in range(n):
                a=2*math.pi*(i+.5*(j%2))/n+rg.normal(0,.04); p=lambda y_:A([s.rx(y_)*math.cos(a),y_,s.rz(y_)*math.sin(a)+.06*y_]); nn=nrm(A([math.cos(a)/max(.1,s.rx(y)),0,math.sin(a)/max(.1,s.rz(y))])); d=nrm(p(y+.12)-p(y))+nn*.16; O.append(p(y)+nn*.03); Yd.append(d); Zd.append(nn); W.append(.19*rg.uniform(.85,1.15)); Ln.append(.50*rg.uniform(.85,1.2))
        n=len(W); s.lb=Leaves('vfb',FD,W,Ln,np.full(n,.10),np.full(n,.25)); s.fb=(A(O),*frames(A(Yd),A(Zd))); keep(s.lb.o)
        # the tail
        a=np.linspace(-.50,.50,11); s.ta=a; s.lt=Leaves('vft',FT,np.full(11,.20),1.35-.25*np.abs(a),np.full(11,.10),np.full(11,.1)); keep(s.lt.o)
        # the wings: groups of (where on the arm, length, half width, turn from "back" to "outwards", layer)
        G_=[]
        for i in range(15): u=i/14; G_.append((.06+.60*u,1.75+.10*u,.21,.10+.12*u,0,0))
        for i in range(11): u=i/10; G_.append((.68+.32*u,2.0+.55*math.sin(u*2.4),.185,.30+1.18*u**1.1,.01*i,1))
        for r,(ln,w,h,nn) in enumerate(((1.00,.20,.07,22),(.66,.17,.12,24),(.44,.14,.16,24),(.32,.12,.19,22))):
            for i in range(nn): u=i/(nn-1); G_.append((.03+.95*u,ln*(1.12-.25*u),w,.12+.75*u**2.2,h,2))
        for r,(ln,w,h,nn) in enumerate(((1.05,.21,-.06,20),(.62,.18,-.11,20))):
            for i in range(nn): u=i/(nn-1); G_.append((.03+.95*u,ln*(1.12-.2*u),w,.12+.75*u**2.2,h,3))
        G_=[q+(0.,) for q in G_]
        for h,nn,ln,fw,kd in((.255,30,.36,.10,2),(.16,30,.34,.24,2),(.02,30,.32,.31,2),(-.10,30,.34,.24,2),(-.19,26,.40,.10,3)):
            for i in range(nn): u=i/(nn-1); G_.append((.02+.96*u,ln*(1.1-.3*u),.12,.10+.7*u**2.2,h*(1-.62*u),kd,fw*(1-.62*u)))
        s.G_=A(G_); s.w=[]
        for sg in(1,-1):
            q=[]
            for kind,m_ in((0,FQ),(1,FQ),(2,FD),(3,FU)): I=np.nonzero(s.G_[:,5]==kind)[0]; g=s.G_[I]; q.append((I,Leaves('vfw',m_,g[:,2]*rg.uniform(.92,1.08,len(I)),g[:,1]*rg.uniform(.96,1.04,len(I)),np.full(len(I),.05),np.full(len(I),.22)))); keep(q[-1][1].o)
            X,T_=np.meshgrid(np.linspace(0,1,22),np.linspace(0,1,17),indexing='ij'); ar=keep(grid('varm',X,T_,0*X,BD)); s.w.append((sg,q,ar))
        # neck, ruff, head
        X,T_=np.meshgrid(np.linspace(0,1,24),np.linspace(0,1,17),indexing='ij'); s.neck=keep(grid('vneck',X,T_,0*X,SK)); a=[];
        for r in range(4):
            for i in range(20): a.append((2*math.pi*(i+.5*(r%2))/20+rg.normal(0,.08),r,rg.uniform(.8,1.2)))
        s.ra=A(a); s.lr=Leaves('vruff',FW,np.full(len(a),.15),.62*s.ra[:,2],np.full(len(a),.25),np.full(len(a),.35)); keep(s.lr.o)
        b=B(); b.blob((0,-.05,0),(.31,.43,.30),SK,4,.03); b.blob((0,-.30,-.03),(.21,.26,.20),SK,3,0); [b.blob((sg*.20,-.18,.185),(.13,.20,.055),SK,3,0) for sg in(1,-1)]; s.head=keep(mk(b,'vhead'))
        c=A([(0,-.36,.02),(0,-.55,.045),(0,-.72,.03),(0,-.88,-.05),(0,-.955,-.18),(0,-.95,-.33)]); u=np.linspace(0,1,24); from scipy.interpolate import PchipInterpolator as PI_; tt=np.linspace(0,1,6); P=np.stack([PI_(tt,c[:,i])(u) for i in range(3)],1); r=PI_([0,.3,.6,.85,1],[.185,.165,.125,.07,.012])(u); V_=tube(None,P,r,1.05); s.beak=keep(grid('vbeak',V_[...,0]*.82,V_[...,1],V_[...,2],HN)); P=np.stack([0*u,-.34-.44*u,-.115+.0*u],1); r=np.interp(u,[0,.7,1],[.12,.085,.01]); V_=tube(None,P,r,.62); s.jaw=keep(grid('vjaw',V_[...,0],V_[...,1],V_[...,2],HN))
        b=B(); [b.blob((sg*.125,-.60,.075),(.022,.055,.028),DK,2,0) for sg in(1,-1)]; s.nos=keep(mk(b,'vnos')); W_=mat('veye','#fff6dd',.06,Coat_Weight=1.0)[0]; IR=mat('viris','#e8a21c',.1,Coat_Weight=1.0)[0]; PU=mat('vpup','#07080a',.04,Coat_Weight=1.0)[0]; s.eye=[]; s.lid=[]
        for sg in(1,-1):
            b=B(); b.blob((0,0,0),(.158,.158,.158),W_,4,0); b.blob((0,-.052,0),(.118,.118,.118),IR,4,0); b.blob((0,-.086,0),(.090,.090,.090),PU,4,0); b.blob((.036,-.166,.040),(.022,.012,.022),mat('vglint','#ffffff',.2,Emission_Strength=1.0)[0],2,0); s.eye.append(keep(mk(b,'veye')))
            for lo in(0,1): th,ph=np.meshgrid(np.linspace(0,np.pi,25),np.linspace(0,np.pi/2,12),indexing='ij'); r=.182; s.lid.append(keep(grid('vlid',r*np.cos(th),-r*np.sin(th)*np.cos(ph),r*np.sin(th)*np.sin(ph),SK)))
        b=B()
        for sg in(1,-1): b.cone((sg*.30,.85,-.42),.10,1.0,LEG,10,r2=.06,ax=mu.Matrix.Rotation(-math.pi/2+.10,4,'X')); [b.cone((sg*.30+x,1.80,-.36),.05,.42,LEG,8,r2=.015,ax=mu.Matrix.Rotation(-math.pi/2+.25,4,'X')@mu.Matrix.Rotation(x*2,4,'Y')) for x in(-.09,0,.09)]
        s.leg=keep(mk(b,'vleg')); s.show(False); HIDE.append(lambda f:s.show(False))
    def show(s,v): [setattr(o,'hide_render',not v) for o in s.all]
    def pose(s,p,Rm=I3,k=1.0,flap=0.0,bend=0.0,sweep=0.0,look=(0,0),lid=.42,jaw=0.0,tail=0.0,eye=(0,0),roll=0.0,neck=0.0):
        """flap: how high the wings stand (radians), bend: the outer half against the inner, look: head (turn, down), lid: 0 open .. 1 shut, eye: where the eyes look"""
        s.show(True); M=fr_(A(Rm)*k,p); s.M=M; s.body.matrix_world=m4x(M); s.leg.matrix_world=m4x(M); O,X,Y,Z=s.fb; s.lb.set(O,X,Y,Z,M)
        a=s.ta*(1+.5*tail); O=np.stack([.30*np.sin(a),1.30+0*a,.08+.03*np.cos(a*9)],1); Yd=np.stack([np.sin(a),np.cos(a),0*a-.05],1); s.lt.set(O,*frames(Yd,np.tile(A([0,0,1.]),(len(a),1))),M)
        for sg,q,ar in s.w:
            S=A([.50,-.62,.34]); d=lambda up,bk:A([math.cos(bk)*math.cos(up),math.sin(bk)*math.cos(up),math.sin(up)]); f1=flap*.75+.10; f2=flap+bend*.45; f3=flap*1.05+bend; P=[S,S+1.45*d(f1,.22+sweep*.6)]; P.append(P[-1]+1.65*d(f2,-.16+sweep)); P.append(P[-1]+1.35*d(f3,.20+sweep*1.5)); P=A(P); tt=A([0,.34,.70,1.]); PI_=__import__('scipy.interpolate',fromlist=['x']).PchipInterpolator; C_=[PI_(tt,P[:,i]) for i in range(3)]; at=lambda u:np.stack([c(u) for c in C_],-1); tg=lambda u:(lambda v:v/np.linalg.norm(v,axis=-1)[...,None])(np.stack([PI_(tt,P[:,i]).derivative()(u) for i in range(3)],-1))
            u=np.linspace(0,1,22); V_=tube(None,at(u),np.interp(u,[0,.12,.35,.6,1],[.30,.26,.19,.14,.05]),.8); V_[...,0]*=sg; upd(ar,V_,M)
            for I,lv in q:
                g=s.G_[I]; u=g[:,0]; T=tg(u); up=np.tile(A([0,0,1.]),(len(u),1)); bk=np.cross(up,T); bk/=np.linalg.norm(bk,axis=1)[:,None]; n=np.cross(T,bk); an=g[:,3][:,None]; Yd=bk*np.cos(an)+T*np.sin(an)-n*.05; O=at(u)+n*g[:,4][:,None]-bk*(.06+g[:,6])[:,None]; kind=g[0,5]; dr=np.full(len(u),.03)-(bend*.20+.10)*(kind==1)*np.linspace(.4,1,len(u)); Y_=Yd.copy(); O=O.copy(); O[:,0]*=sg; Y_[:,0]*=sg; Z_=n.copy(); Z_[:,0]*=sg; Z_=Z_*(-1 if kind==3 else 1); X_,Y_,Z_=frames(Y_,Z_); lv.set(O,X_,Y_,Z_,M,dr*(-1 if kind==3 else 1))
        yw,pt=look; H0=A([math.sin(yw*.5)*.25,-2.12+.10*neck,.80+neck*.25]); N0=A([0,-1.02,.18]); u=np.linspace(0,1,24)[:,None]; c1=N0+A([0,-.62,-.12]); c2=H0+A([0,.42,-.42]); P=(1-u)**3*N0+3*(1-u)**2*u*c1+3*(1-u)*u*u*c2+u**3*(H0+A([0,.10,-.05])); upd(s.neck,tube(None,P,np.interp(u[:,0],[0,.25,.8,1],[.36,.27,.20,.21])),M)
        a,r,j=s.ra[:,0],s.ra[:,1],s.ra[:,2]; i=(2+r*1.6).astype(int); C0=P[i]; T=P[i+1]-P[i-1]; T/=np.linalg.norm(T,axis=1)[:,None]; e1=np.tile(A([1.,0,0]),(len(a),1)); e2=np.cross(T,e1); ra=e1*np.cos(a)[:,None]+e2*np.sin(a)[:,None]; s.lr.set(C0+ra*.24,*frames(ra*1.0-T*(1.15-.18*r)[:,None],ra*.6+T*1.0),M)
        Hm=M@fr_(rz(yw)@rx(pt)@ry(roll),H0); s.Hm=Hm; [setattr(o,'matrix_world',m4x(Hm)) for o in(s.head,s.beak,s.nos)]; s.jaw.matrix_world=m4x(Hm@fr_(rx(.55*jaw),A([0,-.30,-.02])-rx(.55*jaw)@A([0,-.30,-.02])))
        for i,sg in enumerate((1,-1)):
            C0=A([sg*.215,-.275,.085]); B0=rz(sg*.50); s.eye[i].matrix_world=m4x(Hm@fr_(rz(sg*.30+eye[0])@rx(eye[1]),C0)); s.lid[i*2].matrix_world=m4x(Hm@fr_(B0@ry(-sg*.10)@rx(-1.15+2.0*lid),C0)); s.lid[i*2+1].matrix_world=m4x(Hm@fr_(B0@rx(math.pi/2+.95-.35*lid),C0))
    def headat(s): return s.Hm[:3,3]
