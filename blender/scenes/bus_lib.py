# Shared by all shots of "The School Bus Had Legs": acting tools (from the winter film), the road with the bus stop, Klerk with his bag, the walking bus, what a heavy foot does to the ground.
A=np.array; FAST=G.get('fast',0); LIB=open(HERE+'/scenes/winter_lib.py',encoding='utf-8').read(); INTRO=open(HERE+'/scenes/winter_intro.py',encoding='utf-8').read(); part=lambda a,b:INTRO[INTRO.index(a):INTRO.index(b)]; lib=lambda a,b:LIB[LIB.index(a):LIB.index(b)]
WORDS[:]=json.load(open(HERE+'/../projects/bus/words.json'))['words']; A3=lambda *v:np.array(v,float); GD=dict(mouth=0.,soft=0.,gaze=(0,0),roll=0.,wind=.35); MISS=[]
exec(compile(lib('def lerp','NAMES=['),'lib1','exec')); exec(compile(lib('def cam_','SHOTS=[]'),'lib2','exec')); exec(compile(lib('def sit(','_b=FLAKE'),'lib5','exec')); exec(compile(lib('def mk(','REDY,'),'lib3','exec')); exec(compile(lib('KEY_=lamp','# ---- snow in'),'lib4','exec'))
SHOTS=[]
def shot(a,b):
    def w(c): o=c(); o.a,o.b=a,b; SHOTS.append(o); SHOTS.sort(key=lambda q:q.a); return c
    return w
# ==== the road (bends far away, straight by the stop)
def road_x(y): return 5*np.sin(np.asarray(y)*.018)*np.clip((np.abs(y)-20)/60,0,1)
def ground_h(x,y):
    r=x-road_x(y); h=.55*(fbm(x*.10,y*.10,5,3)-.5)*2+.25*(fbm(x*.6,y*.6,3,8)-.5); rd=np.exp(-(r/12.6)**8); side=np.clip((np.abs(r)-19)/40,0,1); h=h*(1-rd)+np.where(r>0,side**1.3*34,-side**1.2*10); return h*(1-rd)-.35*(1-rd)*np.exp(-((np.abs(r)-14)/2.0)**2)
gh=lambda px,py: float(ground_h(np.array([float(px)]),np.array([float(py)]))[0])
onroad=lambda px,py: abs(px-float(road_x(py)))<10.4
fl=lambda px,py: .13 if onroad(px,py) else gh(px,py)                               # what a foot stands on
TREES=[]; SHAKY=[]
def world(keep):                                                                   # keep(x,y,r): may something of this size stand here?
    s=2 if FAST else 1; x=np.linspace(-140,140,560//s); y=np.linspace(-210,260,940//s); X,Y=np.meshgrid(x,y,indexing='ij'); grid('ground',X,Y,ground_h(X,Y),MOSS)
    t=np.linspace(-1,1,40//s); y=np.linspace(-210,260,940//s); T,Y=np.meshgrid(t,y,indexing='ij'); Xr=road_x(Y)+T*10.6; grid('road',Xr,Y,.16-.16*np.abs(T)**6+.05*(fbm(Xr*.3,Y*.3,3,2)-.5),ASPH)
    b=B(); R.seed(2)
    for k in range(70): y0=-207+k*6.6; b.box((float(road_x(y0)),y0,.225),(.62,3.4,.07),LINEM)
    put(b.obj('lines'),(0,0,0)); FR=firs(3 if FAST else 7); R.seed(9)
    for k in range(370 if not FAST else 220):
        y0=R.uniform(-190,215); sd=R.choice((-1,1)); r_=sd*R.uniform(22,78); x0=float(road_x(y0))+r_; q=((R.uniform(-.04,.04),R.uniform(-.04,.04),R.uniform(0,6)),R.uniform(.75,1.5))
        if not keep(x0,y0,8): continue
        o=put(R.choice(FR),(x0,y0,gh(x0,y0)-.5),*q)[0]; TREES.append((x0,y0,max(o.dimensions.x,o.dimensions.y)/2,o.dimensions.z)); SHAKY.append((o,o.matrix_world.copy() if False else None,(x0,y0,gh(x0,y0)-.5),q[0],q[1],.012))
    BO=[model(a) for a in('boulder_01','namaqualand_boulder_05')]; FE=model('fern_02')
    for k in range(90):
        sd=R.choice((-1,1)); y0=R.uniform(-60,150); x0=float(road_x(y0))+sd*R.uniform(13.5,30); s_=R.uniform(.4,1.8); q=(R.uniform(-.3,.3),R.uniform(-.3,.3),R.uniform(0,6.3))
        if keep(x0,y0,1.5*s_): put(R.choice(BO),(x0,y0,gh(x0,y0)-.3*s_),q,s_*2)
    for k in range(170 if not FAST else 60):
        sd=R.choice((-1,1)); y0=R.uniform(-50,60); x0=float(road_x(y0))+sd*R.uniform(12.8,24); q=(0,0,R.uniform(0,6.3)); s_=R.uniform(2.5,5)
        if keep(x0,y0,1.6): o=put(FE,(x0,y0,gh(x0,y0)-.1),q,s_)[0]; SHAKY.append((o,None,(x0,y0,gh(x0,y0)-.1),q,s_,.05))
    put(busstop(),(16.4,3,gh(14.2,3)+.1)); put(stopsign(),(13.6,12,gh(13.6,12)))
# ==== Klerk with his school bag
K=Person('kit',1.0,'KLERK'); b=B(); b.box((0,0,0),(1.7,.85,2.0),mat('bag','#2f6fb0',.8)[0]); b.box((0,.5,-.35),(1.3,.35,1.0),mat('bag2','#e2a53a',.8)[0]); BAG=mk(b,'bag'); BAGM=np.eye(4); BAGM[:3,3]=(0,.95,3.0); K.extra=[['torso',BAG,BAGM]]
def bag(up=0.0,swing=0.0): M=np.eye(4); M[:3,:3]=rx(swing); M[:3,3]=(0,.95,3.0+up); K.extra[0][2]=M
def hop(f,f0,n,h): u=(f-f0)/n; return h*4*u*(1-u) if 0<u<1 else 0.0                 # in the air: nothing slides, because he only moves while he flies
def fly(f,f0,n): return ramp(f,f0,f0+n) if False else clamp((f-f0)/n)
# ==== the bus walks: every foot has its places and times; between them it stands still in the world
class Walker:
    """steps[leg]=[(None,0,x,y), (lift, land, x, y[, height]), ...]"""
    def __init__(s,steps): s.S=steps; s.own={}; s.lands=sorted([(q[1],i,q[2],q[3]) for i,L in enumerate(steps) for q in L if q[0] is not None])
    def foot(s,i,f):
        if i in s.own and f<s.own[i][0]:                                          # a foot with a way of its own through the air, down to its first place
            e_,KS=s.own[i]; a0,p0=KS[-1]; q=s.S[i][1]
            if f<a0: return keyf(f,KS,'l') if False else A([np.interp(f,[k[0] for k in KS],[k[1][j] for k in KS]) for j in range(3)]) if False else s.way(f,KS),.35
            u=(f-a0)/(e_-a0); return A([*lerp(p0[:2],(q[2],q[3]),smooth(u)),p0[2]+(fl(q[2],q[3])-p0[2])*u*u]),.35*(1-u)
        L=s.S[i]; p=L[0]
        for q in L[1:]:
            if f>=q[1]: p=q; continue
            if f>q[0]:
                u=(f-q[0])/(q[1]-q[0]); h=q[4] if len(q)>4 else 7.0; w=smooth(clamp(u/.82)); top=.62; z=h*smooth(u/top) if u<top else h*(1-((u-top)/(1-top))**2); a=lerp((p[2],p[3]),(q[2],q[3]),w); g=lerp([fl(p[2],p[3])],[fl(q[2],q[3])],w)[0]; return A([a[0],a[1],g+z]),.5*math.sin(math.pi*clamp(u))*(1 if u<top else .6)
            break
        return A([p[2],p[3],fl(p[2],p[3])]),0.0
    def way(s,f,KS):                                                              # one soft curve through all places
        i=max(0,min(len(KS)-2,sum(f>=k[0] for k in KS)-1)); T=[k[0] for k in KS]; P=A([k[1] for k in KS],float); n=len(KS); h=T[i+1]-T[i]; u=(f-T[i])/h; m=lambda j:(P[min(j+1,n-1)]-P[max(j-1,0)])/(T[min(j+1,n-1)]-T[max(j-1,0)])*h if j<n-1 else P[j]*0; return (2*u**3-3*u*u+1)*P[i]+(u**3-2*u*u+u)*m(i)+(3*u*u-2*u**3)*P[i+1]+(u**3-u*u)*m(i+1)
    def feet(s,f): return [(tuple(p),0.0,t) for p,t in (s.foot(i,f) for i in range(6))]
    def bump(s,f,d=9.0): return sum(math.exp(-(f-q[0])/d)*math.sin((f-q[0])*.42) for q in s.lands if f>=q[0] and f-q[0]<60)     # the whole body gives a little when a foot lands
    def side(s,f): return sum((-1 if i%2==0 else 1)*math.sin(math.pi*clamp((f-q[0])/(q[1]-q[0]))) for i,L in enumerate(s.S) for q in L[1:])   # leans away from the leg in the air
    def shake(s,eye,f,a=.010): return sum(a*math.exp(-(f-q[0])/5.0)*clamp(26/max(8,math.hypot(q[2]-eye[0],q[3]-eye[1])))  for q in s.lands if 0<=f-q[0]<40)
BU=Bus(); EYEB=EYE.node_tree.nodes; EYEP=[n for n in EYEB if n.bl_idname in('ShaderNodeEmission','ShaderNodeBsdfPrincipled')][0]; EY=EYEP.inputs['Strength'] if 'Strength' in EYEP.inputs else EYEP.inputs['Emission Strength']; EY0=EY.default_value; BEAM=bpy.data.materials['beam'].node_tree.nodes['power'].inputs[1]; BEAM0=BEAM.default_value; LAMP0=G.get('beam',90000)
def plan(lands,air,by,off,x=0.0,ahead=9):                                         # footholds from the way of the body: every foot lands a little ahead of its hip
    S_=[]
    for i,T in enumerate(lands): ox,oy=off[i]; q=[(None,0,x+ox,by((T[0][0] if hasattr(T[0],'__len__') else T[0])-air-14)+oy)]; S_.append(q+[(t[0]-(t[3] if len(t)>3 else air),t[0],t[1],t[2]) if hasattr(t,'__len__') else (t-air,t,x+ox+.9*math.sin(i*2.1+t),by(t+ahead)+oy) for t in T])
    return S_
def lamps(k,beam=1.0,spot=1.0): EY.default_value=EY0*(.03+.97*k); BEAM.default_value=BEAM0*k*beam; [setattr(o,'hide_render',beam<.01) for o in bpy.data.objects if o.name.split('.')[0]=='beam']; [setattr(o.data,'energy',LAMP0*k*spot+1) for o,_ in BU.lamps]
def bus(f,W_,pos,yaw,pitch,roll,aim,spin=None):
    b_=W_.bump(f); M=mu.Matrix.Translation((pos[0]+.15*noise1(f/30*.8,3),pos[1],pos[2]-.55*b_+.12*noise1(f/30*1.1,1)))@mu.Matrix.Rotation(yaw+.012*noise1(f/30*.7,5),4,'Z')@mu.Matrix.Rotation(pitch+.012*b_,4,'X')@mu.Matrix.Rotation(roll+.022*W_.side(f)+.008*noise1(f/30*.9,8),4,'Y'); BU.pose(M,W_.feet(f),aim,f*.09 if spin is None else spin); LEGLOG.append((f,[tuple(map(tuple,q)) for q in BU.seg],[list(r) for r in M])); return M
LEGLOG=[]; SOLIDS=[('shelter',(11.2,-2.6,0),(20.2,8.6,9.6)),('sign',(13.3,10.3,0),(13.9,13.7,11.2))]
# ==== what a heavy foot does: slabs break up, stones fly and stay, dust rolls out, trees and ferns shiver
R.seed(21); GRV=[ASPH,ROCK,MOSS]; CH=[]
for m_ in(ASPH,MOSS):
    for k in range(4): b=B(); b.box((0,0,0),(1,R.uniform(.6,1),R.uniform(.35,.6)),m_,(R.uniform(-.3,.3),R.uniform(-.3,.3),0),.12); CH.append(b.obj('chip'))
class Impacts:
    def __init__(s,W_,who=None,path=()):                                                  # who(f): where Klerk is; no stone flies towards him
        s.L=[]; rg=random.Random(5)
        for f0,i,x,y in W_.lands:
            rd=onroad(x,y); g=fl(x,y); ms=CH[:4] if rd else CH[4:]; sl=[]; st=[]
            for k in range(9): a=k*.698+rg.uniform(-.2,.2); r=rg.uniform(1.5,2.5); s_=rg.uniform(.5,.95); sl.append((put(rg.choice(ms),(0,0,0))[0],x+math.cos(a)*r,y+math.sin(a)*r,g+rg.uniform(-.02,.08),(rg.uniform(.15,.4),0,a-math.pi/2),s_))
            for k in range(13): a=rg.uniform(0,6.28); a=s.miss(a,x,y,f0,who); v=rg.uniform(3,9); vz=rg.uniform(7,16); T_=2*vz/39; d_=1.7+v*T_*1.128; a+=next((q for q in(0,.5,-.5,1,-1,1.6,-1.6,2.3,-2.3,3) if all(math.hypot(x+math.cos(a+q)*d_-c[0],y+math.sin(a+q)*d_-c[1])>2.3 for c in path)),0); s_=rg.uniform(.10,.30); st.append((put(rg.choice(ms),(0,0,0))[0],a,v,vz,s_,rg.uniform(4,11),rg.uniform(0,6.28)))
            s.L.append((f0,x,y,g,sl,st))
    def miss(s,a,x,y,f0,who):
        if who is None: return a
        for q in(who(f0),who(f0+12)):
            d=math.hypot(q[0]-x,q[1]-y); w=(a-math.atan2(q[1]-y,q[0]-x)+math.pi)%(2*math.pi)-math.pi
            if d<16 and abs(w)<.2+2.2/max(d,2): return a+math.pi
        return a
    def pose(s,f):
        for f0,x,y,g,sl,st in s.L:
            on=f>=f0; e=ramp(f,f0-1,f0+2)
            for o,px,py,pz,r,s_ in sl: o.hide_render=not on; o.location=(px,py,pz-.5*s_*(1-e)); o.rotation_euler=(r[0]*e,0,r[2]); o.scale=(s_,s_,s_*.7)
            for o,a,v,vz,s_,w,ph in st:
                o.hide_render=not on
                if not on: continue
                t=(f-f0)/30; T=2*vz/39; t2=min(max(0,t-T),.32*T); u=min(t,T); d=1.7+v*u+v*.4*t2; z=vz*u-19.5*u*u if t<T else .32*vz*t2-19.5*t2*t2; px,py=x+math.cos(a)*d,y+math.sin(a)*d; o.location=(px,py,max(0,z)+fl(px,py)+.12*s_); q=w*(u+t2); o.rotation_euler=(q,q*.7,ph); o.scale=(s_,)*3
    def dust(s,f,cnt=3,far=None):
        V_=[]
        for f0,x,y,g,_,_ in s.L[::-1]:
            n=46
            if far and math.hypot(x-far[0],y-far[1])>far[2]: continue
            if f0<=f<f0+n and len(V_)<cnt: u=(f-f0+.5)/n; e=1-(1-u)**2.4; R_=1.6+5.2*e; V_.append(dict(kind='puff',c=(x,y,g+.2+1.0*e),r=(R_*1.2,R_*1.2,R_*.52),lo=(x-R_*1.3,y-R_*1.3,g-.3),hi=(x+R_*1.3,y+R_*1.3,g+1.2+R_*.8),t=f/30,move=(0,0,-.35),scale=3.4,amount=(1-u)**1.4,soft=1.5,rag=3.0,k=.42,steps=26,lit=(.62,.60,.55),shade=(.26,.29,.31)))
        return V_
    def shiver(s,f):
        for o,_,p,r,sc_,am in SHAKY:
            q=0.0
            for L in s.L:
                t=f-L[0]
                if 0<=t<50: d=math.hypot(p[0]-L[1],p[1]-L[2]); t-=d*.12; q+=math.exp(-t/11)*math.sin(t*.85)*clamp(1-d/75)*(1 if t>0 else 0)
            w=.35*math.sin(f/30*1.1+p[0]*.3); o.rotation_euler=(r[0]+am*(q*1.6+w),r[1]+am*(q+w*.7),r[2])
# ==== light
WD=bpy.data.worlds.new('w'); sc.world=WD; WD.use_nodes=True; nt=WD.node_tree; bg=nt.nodes['Background']; tc=node(nt,'ShaderNodeTexCoord'); gm=node(nt,'ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],gm.inputs[0]); rp=node(nt,'ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].color=(.42,.50,.54,1); e[1].position=.8; e[1].color=(.10,.17,.26,1); nt.links.new(gm.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.9
lamp('SUN',(0,0,0),'#a9c6dc',.5,40,(.35,-.25,-1)); LF_=lamp('AREA',(0,0,0),'#dfe9f2',1,26); LR_=lamp('AREA',(0,0,0),'#ffe0b8',1,20)
for o_ in(LF_,LR_,KEY_,KEY2): o_.visible_camera=False
def buslight(p,front=52000,rim=45000): keylight((p[0]+4,p[1]-62,20),(p[0],p[1]-12,p[2]+4),front,'#dfe9f2',26,LF_); keylight((p[0]-46,p[1]+6,p[2]+26),(p[0],p[1],p[2]+4),rim,'#ffe0b8',20,LR_)
HZ=dict(c=(.34,.42,.47),d=120,h=70,skyk=1.0)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); cam.sensor_fit='VERTICAL'; cam.clip_end=6000; cam.clip_start=.2; sc.camera=co
def frame(f):
    s=[q for q in SHOTS if q.a<=f<q.b][0]; NOW[0]=f; frame.cur=s; r=s.act(f); r.setdefault('vols',[]); r.setdefault('focus',10); r.setdefault('haze',HZ); return r
def camera(f): return frame.cur.cam(f)
# ==== nothing goes through anything: measured on every picture
def segd(a,b,c,d,n=24):
    u=np.linspace(0,1,n); P=lerp(a,b,u[:,None]); c,d=np.asarray(c,float),np.asarray(d,float); e=d-c; t=np.clip(((P-c)@e)/max(1e-9,e@e),0,1); return float(np.linalg.norm(P-c-t[:,None]*e,axis=1).min())
def check(a,b):
    W=G.get('walker',globals()['W'])
    LEGLOG.clear(); bad={}; note=lambda k,f,v:bad.setdefault(k,[]).append((round(v,2),f)); last=None; rng={}; kp=None
    for f in range(a,b):
        if not any(q.a<=f<q.b for q in SHOTS): last=None; continue
        n0=len(LEGLOG); frame(f)
        if len(LEGLOG)==n0: last=None; continue
        _,S_,M=LEGLOG[-1]; Mi=mu.Matrix(M).inverted(); kl=K.J['torso'][:3,3]; hx=[(np.abs(A(o.dimensions)/2)) for o in []]
        ce=A(camera(f)[0]); cl=Mi@V(ce); (abs(cl.x)<(4.9 if cl.y<-11.5 else 6) and -20<cl.y<15.5 and -3<cl.z<11.2) and note('camera in the bus',f,cl.x); ce[2]<fl(ce[0],ce[1])+.5 and note('camera in the ground',f,ce[2])
        for i,(h,k,q) in enumerate(S_):
            d=min(segd(h,k,ce,ce),segd(k,q,ce,ce)); d<2.0 and note('camera at leg %d'%i,f,d)
            h,k,q=map(A3,*[[x] for x in ()]) if False else (A(h),A(k),A(q)); r=np.linalg.norm(h-q); rng[i]=(min(rng.get(i,(99,0))[0],r),max(rng.get(i,(99,0))[1],r)); u=np.linspace(0,1,30)[:,None]; sh=lerp(k,q,u); th=lerp(h,k,u)
            if r>LT+LS-.6: note('leg %d stretched'%i,f,r)
            for j in range(i): 
                d=min(segd(k,q,*map(A,S_[j][1:])),segd(h,k,*map(A,S_[j][1:])),segd(k,q,*map(A,S_[j][:2])),segd(h,k,*map(A,S_[j][:2])));  d<1.7 and note('legs %d and %d'%(j,i),f,d)
            L=A([Mi@V(p) for p in sh]); m=(np.abs(L[:,0])<5.2)&(L[:,1]>-18.8)&(L[:,1]<14.3)&(L[:,2]>-1.6)&(L[:,2]<10.5); m.any() and note('shin %d in the bus'%i,f,m.sum())
            L=A([Mi@V(p) for p in th[8:]]); m=(np.abs(L[:,0])<4.6)&(L[:,1]>-18.8)&(L[:,1]<14.3)&(L[:,2]>-.9)&(L[:,2]<10.3); m.any() and note('thigh %d in the bus'%i,f,m.sum())
            d=segd(k,q,(kl[0],kl[1],kl[2]-2),(kl[0],kl[1],kl[2]+3.2)); d<3.0 and note('leg %d near Klerk'%i,f,d)
            for sd in 'LR':
                hd=K.hand(sd); d=segd(k,q,hd,hd); d<1.6 and note('leg %d near hand %s'%(i,sd),f,d); d=float(np.linalg.norm(q+A([0,0,-.4])-hd)); d<3.0 and note('claw %d near hand %s'%(i,sd),f,d)
            if i==0:
                for L_ in IM.L:
                    for o in [q_[0] for q_ in L_[5]]:
                        if not o.hide_render and math.hypot(o.location[0]-kl[0],o.location[1]-kl[1])<1.5 and o.location[2]<5.5: note('stone in Klerk',f,o.location[2])
            for n_,lo,hi in SOLIDS:
                m=((sh>A(lo)-.7)&(sh<A(hi)+.7)).all(1); m.any() and note('leg %d in the %s'%(i,n_),f,m.sum())
            if len(TREES):
                TA=A(TREES)
                for P in(sh,th): d=np.hypot(P[:,0,None]-TA[None,:,0],P[:,1,None]-TA[None,:,1])-TA[None,:,2]*np.clip(1-P[:,2,None]/TA[None,:,3],0,1)-.8; m=(d<0)&(P[:,2,None]<TA[None,:,3]); [note('leg %d in a tree at %d,%d'%(i,TA[j_,0],TA[j_,1]),f,d[:,j_].min()) for j_ in np.nonzero(m.any(0))[0]]
        if last is not None:
            for i in range(6):
                d=float(np.linalg.norm(A(S_[i][2])-A(last[i][2]))); air=any(q[0] is not None and q[0]<f<=q[1] for q in W.S[i][1:]) or (i in W.own and f<=W.own[i][0]); (not air and d>1e-4) and note('foot %d slides'%i,f,d); d>3.2 and note('foot %d too fast'%i,f,d)
            Mi0=mu.Matrix(lastM).inverted()
            for i in range(6): d=(Mi@V(S_[i][1])-Mi0@V(last[i][1])).length; d>3.0 and note('knee %d jumps, too fast'%i,f,d)
            for sd in 'LR':
                h_=A(K.hand(sd))-A(K.J['torso'][:3,3]); d=float(np.linalg.norm(h_-hand0[sd])); d>1.25 and note('hand %s too fast'%sd,f,d)
        last=S_; lastM=M; hand0={sd:A(K.hand(sd))-A(K.J['torso'][:3,3]) for sd in 'LR'}
    for k,v in bad.items(): tell('BAD %s: %d pictures, worst %s, %s..%s'%(k,len(v),min(v) if 'fast' not in k and 'stretch' not in k else max(v),v[0][1],v[-1][1]))
    tell('leg lengths used (most %.1f): '%(LT+LS)+', '.join('%d: %.1f-%.1f'%(i,*r) for i,r in sorted(rng.items()))); tell('check done, %d kinds of faults'%len(bad)); sys.stdout.flush(); os._exit(0)
