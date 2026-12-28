# Animals that really live where he is (owner's wish): a sea turtle near the top, a swordfish, a giant squid, an anglerfish, a dumbo octopus, snailfish. Every one bends when it swims. Runs after deep_things.py. Nose at x=0, tail along +x, up is z; 1 long.
from scipy.interpolate import PchipInterpolator as _PI
def skin(name,back,belly,rough=.4,edge=(.42,.62),spots=0.0,spotc='#ffffff'):          # dark back, pale belly, a little marbled
    m,nt,b=mat(name,'#888888',rough); L=nt.links; o=node(nt,'ShaderNodeTexCoord').outputs['UV']; s=node(nt,'ShaderNodeSeparateXYZ'); L.new(o,s.inputs[0]); n=node(nt,'ShaderNodeTexNoise',i_Scale=7,i_Detail=6); L.new(o,n.inputs['Vector']); f=M2(nt,'ADD',s.outputs[1],M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',n.outputs[0],.5),.22)); c=mixc(nt,ramp2(nt,f,*edge),srgb(belly),srgb(back))
    if spots: c=mixc(nt,M2(nt,'MULTIPLY',ramp2(nt,n.outputs[0],.56,.64),spots),c,srgb(spotc))
    L.new(c,b.inputs['Base Color']); return m
class Beast:
    def __init__(s,name): s.name=name; s.G=[]; s.R=[]; s.all=[]; s.fix=[]
    def sheet(s,X,Y,Z,m,v=None,amp=1.0):                                               # any net of points; it bends with the body
        o=grid(s.name,X,Y,Z,m); me=o.data; l=me.uv_layers.new(name='UVMap'); vi=np.zeros(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); v_=(np.clip((Z-Z.min())/max(1e-6,Z.max()-Z.min()),0,1) if v is None else v); l.data.foreach_set('uv',np.stack([X.ravel(),v_.ravel()],1)[vi].astype(np.float32).ravel()); s.G.append((o,np.stack([X,Y,Z],-1),amp)); s.all.append(o); return o
    def body(s,U,W,H,C,m,n=.85):
        u=U[-1]*np.linspace(0,1,70)**1.15; T,U_=np.meshgrid(np.linspace(0,2*np.pi,41),u,indexing='ij'); q=lambda a:_PI(U,a)(U_); W=[0]+list(W); H=[0]+list(H); C=[C[0]]+list(C); U=[-1e-3]+list(U); cl=np.ones_like(U_); cl[:,0]=0; cl[:,-1]=0; q0=q; q=lambda a:q0(a)*(1 if a is C else cl); p=lambda a:np.sign(a)*np.abs(a)**n; sz=p(np.sin(T)); return s.sheet(U_,q(W)*p(np.cos(T)),q(C)+q(H)*sz,m,.5+.5*sz)
    def fin(s,P,m,t=.012):                                                             # a flat fin: corners P in the x-z plane (or anywhere), thin
        P=A(P,float); c=P.mean(0); k=np.linspace(0,1,9)[None,:,None]; Q=np.r_[P,P[:1]]; seg=np.concatenate([np.linspace(Q[i],Q[i+1],9)[:-1] for i in range(len(P))]+[Q[:1]]); nn=nrm(np.cross(P[1]-P[0],P[2]-P[0]));
        for sg in(1,-1): X=seg[:,None,:]*(k)+c*(1-k)+nn*sg*t*np.sqrt(np.clip(1-k**2,0,1)); X=X if sg>0 else X[::-1]; s.sheet(X[...,0],X[...,1],X[...,2],m,np.full(X.shape[:2],.8))
    def eyes(s,u,y,z,r,pr=.55,white='#ffffff',at=None):
        w=mat('beye'+s.name,white,.08,Coat_Weight=1.0)[0]; p=mat('bpup','#07090c',.04,Coat_Weight=1.0)[0]
        for sg in(1,-1): b=B(); b.blob((0,0,0),(r,r*.55,r),w,3,0); b.blob((-r*.10,sg*r*.32,0),(r*pr,r*.36,r*pr),p,3,0); b.blob((-r*.28,sg*r*.62,r*.26),(r*.16,r*.08,r*.16),w,1,0); o=mk(b,'beye'); s.fix.append((o,A([u,sg*y,z]))); s.all.append(o)
    def show(s,v): [setattr(o,'hide_render',not v) for o in s.all]
    def wave(s,X,f): u=X[...,0]; t=f/30; a=s.a0+s.a1*np.clip(u,0,1.2)**2; o=X.copy(); o[...,1]=o[...,1]+a*np.sin(s.w*t-u*s.kx); return o
    a0,a1,w,kx=.008,.075,9.0,4.6
    def pose(s,f,p,h,k,up=(0,0,1)):                                                    # p: the middle, h: where it swims, k: how long it is
        s.show(True); hx=-nrm(A(h,float)); z=nrm(A(up,float)-hx*(A(up,float)@hx)); y=np.cross(z,hx); R_=np.stack([hx,y,z],1); M=fr_(R_*k,A(p,float)-R_@A([.5*k,0,0])); s.M=M
        for o,X,amp in s.G: V_=s.wave(X,f).reshape(-1,3); o.data.vertices.foreach_set('co',V_.astype(np.float32).ravel()); o.data.update(); o.matrix_world=m4x(M)
        for o,q in s.fix: q2=s.wave(q[None],f)[0]; o.matrix_world=m4x(M@fr_(I3,q2))
        s.more(f,k); s.close=None
    def more(s,f,k): pass
    def at(s,q): q=A(q,float); return (M_h:=(np.c_[q.reshape(-1,3),np.ones(q.size//3)]@s.M.T))[:,:3]
class Swordfish(Beast):
    a1=.06; w=10.0
    def __init__(s):
        super().__init__('sword'); m=skin('sword','#27456f','#dfe9f2',.25); d=skin('swordf','#1d3558','#27456f',.4); s.body([0,.10,.24,.30,.36,.46,.60,.76,.90,1],[.002,.006,.012,.030,.046,.056,.050,.032,.014,.008],[.002,.005,.012,.036,.060,.078,.068,.042,.018,.012],[0,0,0,.002,.004,.006,.004,.002,0,0],m)
        s.fin([(.36,0,.05),(.40,0,.21),(.43,0,.22),(.47,0,.07)],d); s.fin([(.97,0,.01),(1.10,0,.19),(1.07,0,.08),(1.03,0,0)],d); s.fin([(.97,0,-.01),(1.10,0,-.18),(1.07,0,-.08),(1.03,0,0)],d); s.fin([(.86,0,.02),(.90,0,.045),(.91,0,.02)],d); s.fin([(.80,0,-.03),(.85,0,-.075),(.86,0,-.02)],d); [s.fin([(.38,sg*.04,-.03),(.50,sg*.13,-.12),(.45,sg*.05,-.05)],d) for sg in(1,-1)]; s.eyes(.325,.036,.012,.020,.7); s.show(False)
class Angler(Beast):
    a0,a1,w,kx=.004,.10,6.0,3.0
    def __init__(s):
        super().__init__('angler'); m=skin('angler','#3a2a2c','#59423f',.55,(.2,.7),.35,'#7a5b52'); d=skin('anglerf','#4a3436','#6d4f4a',.6); s.body([0,.05,.14,.28,.45,.62,.78,.90,1],[.10,.17,.23,.27,.25,.17,.09,.05,.03],[.12,.20,.27,.31,.29,.20,.11,.07,.05],[-.02,-.01,0,.01,.01,.01,.01,.01,.01],m,.95)
        s.fin([(.97,0,.05),(1.20,0,.17),(1.25,0,0),(1.20,0,-.15),(.97,0,-.04)],d); s.fin([(.66,0,.17),(.74,0,.33),(.84,0,.27),(.84,0,.09)],d); s.fin([(.68,0,-.15),(.76,0,-.29),(.85,0,-.22),(.84,0,-.07)],d); [s.fin([(.48,sg*.23,-.02),(.62,sg*.37,.06),(.66,sg*.33,-.08)],d) for sg in(1,-1)]; s.eyes(.10,.165,.12,.052,.42,'#d8fff4')
        T=mat('teeth','#f3ecd2',.25)[0]; D_=mat('maw','#120608',.9)[0]; u=np.linspace(-1,1,41); th=np.linspace(0,2*np.pi,15); Uu,Th=np.meshgrid(u,th,indexing='ij'); an=Uu*1.15; rr=.030*np.sqrt(np.clip(1-Uu**2,0,1))+.006; R0=.205; X=.14-R0*.78*np.cos(an)-rr*.6*np.cos(Th); Y=R0*1.02*np.sin(an); Z=-.075+.05*Uu**2+rr*1.5*np.sin(Th); s.sheet(X,Y,Z,D_)
        for i in range(17):                                                             # crooked teeth, some from above, some from below
            a=(-1+2*i/16)*1.02; up=i%2; l=.085*(1-.45*abs(a))*(1 if up else 1.25); q=np.linspace(0,1,7); tt=np.linspace(0,2*np.pi,9); Q,TT=np.meshgrid(q,tt,indexing='ij'); r=.013*(1-Q); z0=-.075+.05*(a/1.15)**2+(.036 if up else -.036); s.sheet(.14-R0*.86*math.cos(a)+r*np.cos(TT)-.012*Q,R0*1.08*math.sin(a)+r*np.sin(TT),z0+(-1 if up else 1)*l*Q,T)
        s.rod=Rope(16,.012,d,'rod'); s.gm,s.ge=glowmat('lure','#a8fff0',30); b=B(); b.blob((0,0,0),(1,1,1),s.gm,3,0); s.lure=mk(b,'lure'); s.l=bpy.data.lights.new('lure','POINT'); s.l.color=srgb('#9dffe9')[:3]; s.l.shadow_soft_size=.6; s.L=bpy.data.objects.new('lurel',s.l); col.objects.link(s.L); s.all+=[s.rod.o,s.lure,s.L]; s.show(False)
    def more(s,f,k):
        t=f/30; u=np.linspace(0,1,16)[:,None]; a,b_,c=A([.26,0,.29]),A([.10,0,.66]),A([-.26+.03*math.sin(t*2.1),.03*math.sin(t*1.6),.36+.03*math.sin(t*2.7)]); P=s.at((1-u)**2*a+2*u*(1-u)*b_+u*u*c); s.rod.set(P); s.rod.c.bevel_depth=.012*k; e=P[-1]; g=.8+.2*math.sin(t*5)+.1*math.sin(t*11); s.lure.matrix_world=m4x(fr_(I3*.042*k,e)); s.L.location=tuple(e+A([0,-.10*k,0])); s.l.energy=2600*g*(k/10)**2; s.ge.inputs[1].default_value=26*g; s.e=e
class Snail(Beast):
    a0,a1,w,kx=.006,.12,7.0,5.0
    def __init__(s,i=0):
        super().__init__('snail%d'%i); m=skin('snail','#f3c9cf','#fff1f1',.35,(.2,.8)); d=skin('snailf','#f7dde0','#ffffff',.4); s.body([0,.04,.12,.24,.38,.55,.75,.90,1],[.045,.075,.105,.115,.090,.052,.026,.012,.005],[.040,.070,.100,.112,.092,.062,.036,.018,.008],[-.01,-.005,0,0,.004,.008,.008,.006,.004],m,1.0)
        s.fin([(.34,0,.08),(.50,0,.125),(.80,0,.075),(1.04,0,.004),(.80,0,.02),(.5,0,.05)],d,.008); s.fin([(.42,0,-.06),(.55,0,-.105),(.80,0,-.06),(1.04,0,0),(.80,0,-.01),(.5,0,-.03)],d,.008); [s.fin([(.20,sg*.09,-.03),(.33,sg*.20,-.09),(.38,sg*.17,.02),(.30,sg*.10,.03)],d,.008) for sg in(1,-1)]; s.eyes(.085,.088,.030,.018,.9,'#30343c'); s.show(False)
class Turtle(Beast):
    a0,a1=0,0
    def __init__(s):
        super().__init__('turtle'); m,nt,b=mat('tshell','#5c5a30',.35,Coat_Weight=.3); L=nt.links; o=node(nt,'ShaderNodeTexCoord').outputs['Object']; v=node(nt,'ShaderNodeTexVoronoi',i_Scale=6.5,feature='DISTANCE_TO_EDGE'); L.new(o,v.inputs['Vector']); L.new(mixc(nt,ramp2(nt,v.outputs[0],.02,.09),srgb('#d8c98a'),srgb('#6b5a2c')),b.inputs['Base Color']); k_=skin('tskin','#6d8a4e','#dfe0b4',.5,(.2,.5),.7,'#3f5a34'); bl=mat('tbelly','#ecdfae',.5)[0]
        th,ph=np.meshgrid(np.linspace(0,2*np.pi,49),np.linspace(0,1,20),indexing='ij'); r=np.sin(ph*math.pi/2); X=.52+.33*r*np.cos(th)*(1+.10*np.cos(th)); Y=.27*r*np.sin(th); s.sheet(X,Y,.02+.155*np.sqrt(np.clip(1-r**2,0,1)),m); s.sheet(X[::-1],Y[::-1],.02-.055*np.sqrt(np.clip(1-r[::-1]**2,0,1)),bl); s.body([0,.03,.08,.14,.20,.28],[.02,.046,.062,.056,.042,.04],[.02,.044,.058,.050,.036,.034],[.03,.035,.04,.035,.02,.01],k_,1.0) if 0 else None
        T,P=np.meshgrid(np.linspace(0,2*np.pi,33),np.linspace(0,1,24),indexing='ij'); q=np.sqrt(np.clip(1-(2*P-1)**2,0,1)); s.sheet(.02+.16*P,.062*q*np.cos(T),.045+.056*q*np.sin(T),k_); s.sheet(.13+.14*P,.040*np.cos(T),.03+.036*np.sin(T)-.01*P,k_); s.eyes(.075,.052,.060,.017,.75); s.F=[]
        for front in(1,0):
            for sg in(1,-1): n0=len(s.G); L_=.40 if front else .20; s.fin([(0,0,0),(-.02,sg*L_*.45,0),(.10,sg*L_,0),(.13,sg*L_*.55,0),(.10,0,0)],k_,.014); s.F.append((n0,front,sg))
        s.show(False)
    def more(s,f,k):
        t=f/30; a=math.sin(t*3.4)
        for n0,front,sg in s.F:
            R_=rx(sg*(.55*a-.05))@ry(.25*math.cos(t*3.4)) if front else rx(sg*.22*math.sin(t*3.4+1.2)); P=A([.29,sg*.19,.01]) if front else A([.78,sg*.14,.0]); [setattr(s.G[i][0],'matrix_world',m4x(s.M@fr_(R_,P))) for i in(n0,n0+1)]
class Squid(Beast):
    a0,a1=0,0
    def __init__(s):                                                                  # it swims with the pointed end first; the arms trail behind
        super().__init__('squid'); m=skin('squid','#a83a34','#e39a86',.35,(.1,.9),.6,'#7c1f22'); s.m=m; s.body([0,.03,.10,.20,.32,.42,.46,.50,.55,.58],[.004,.030,.060,.080,.082,.070,.052,.058,.050,.03],[.004,.030,.060,.080,.082,.070,.052,.058,.050,.03],[0]*10,m,1.0); [s.fin([(.01,0,0),(.12,sg*.20,.0),(.24,sg*.07,0)],m,.012) for sg in(1,-1)]; s.eyes(.505,.050,.005,.036,.55); s.arms=[Rope(16,.017 if i<8 else .008,m,'sqarm',2) for i in range(10)]; s.all+=[r.o for r in s.arms]; s.show(False)
    def more(s,f,k):
        t=f/30; q=.5+.5*math.sin(t*2.6)
        for i,rp in enumerate(s.arms): an=i*2*math.pi/8+.3; L_=.36 if i<8 else .62; u=np.linspace(0,1,16); sp=.030+(.07+.05*q)*u*(1-.55*u); P=np.stack([.555+u*L_,math.cos(an)*sp+.030*u*np.sin(t*3-u*5+i),math.sin(an)*sp+.030*u*np.cos(t*2.6-u*5+i*1.7)-.02*u],1); rp.set(s.at(P)); rp.c.bevel_depth=(.017 if i<8 else .008)*k
class Dumbo(Beast):
    a0,a1=0,0
    def __init__(s):                                                                  # stands upright: x is up here is not used, z is up. 1 high
        super().__init__('dumbo'); m=skin('dumbo','#f28f7c','#ffd0bd',.4,(-.2,1.1)); s.m=m; T,P=np.meshgrid(np.linspace(0,2*np.pi,57),np.linspace(0,1,40),indexing='ij'); s.T,s.P=T,P; s.sk=s.sheet(.5+0*T+.001*np.cos(T),.001*np.sin(T),-P,m); 
        w=mat('beyedumbo','#ffffff',.08,Coat_Weight=1.0)[0]; p_=mat('bpup','#07090c',.04,Coat_Weight=1.0)[0]
        for sg in(1,-1): b=B(); b.blob((0,0,0),(.060,.036,.066),w,3,0); b.blob((0,-.018,0),(.040,.024,.046),p_,3,0); b.blob((.012,-.036,.018),(.012,.006,.012),w,1,0); o=mk(b,'beye'); s.fix.append((o,A([0,0,0]))); s.all.append(o)
        s.ear=[]
        for sg in(1,-1): n0=len(s.G); s.fin([(sg*x_,0,z_) for x_,z_ in((0,-.06),(.04,.05),(.11,.13),(.20,.16),(.28,.13),(.31,.05),(.27,-.03),(.18,-.08),(.08,-.09))],m,.018); s.ear.append((n0,sg))
        s.show(False)
    def pose(s,f,p,h,k,up=(0,0,1)):
        s.show(True); t=f/30; w=t*3.0; q=.5+.5*math.sin(w); T,P=s.T,s.P; M=fr_(rz(.25*math.sin(t*.9))*k,A(p,float)+A([0,0,.05*k*math.sin(w-1)])); s.M=M
        r=np.where(P<.45,.235*np.sqrt(np.clip(1-(1-P/.45)**2,0,1))*(1-.12*(P/.45)**3),.207+(.22-.09*q)*((P-.45)/.55)**1.3); sc_=(1-.16*np.clip((P-.5)/.5,0,1)*(.5-.5*np.cos(8*T))); z=.42-.78*P*(1+.06*q)-.09*np.clip((P-.6)/.4,0,1)*(.5-.5*np.cos(8*T))*-1; V_=np.stack([r*sc_*np.cos(T),r*sc_*np.sin(T),z],-1).reshape(-1,3); s.sk.data.vertices.foreach_set('co',V_.astype(np.float32).ravel()); s.sk.data.update(); s.sk.matrix_world=m4x(M)
        for (o,_),sg in zip(s.fix,(1,-1)): o.matrix_world=m4x(M@fr_(rz(-math.pi/2+sg*.0),(sg*.105,-.175,.13))@fr_(rz(-sg*math.pi/2) if 0 else I3,(0,0,0))) if 0 else m4x(M@fr_(rz(sg*.42),(sg*.100,-.195,.13)))
        for n0,sg in s.ear: R_=ry(sg*(-.10+.42*math.sin(w+.6))); [setattr(s.G[i][0],'matrix_world',m4x(M@fr_(R_,(sg*.155,0,.24)))) for i in(n0,n0+1)]
BEASTS=dict(turtle=Turtle(),sword=Swordfish(),squid=Squid(),angler=Angler(),dumbo=Dumbo(),snail=Snail(0),snail2=Snail(1))
