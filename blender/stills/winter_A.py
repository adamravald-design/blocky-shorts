# Still A: the first picture. Our town in autumn, the gate of two hands, winter waiting behind it, Klerk alone on the road.
FAST=G.get('fast',0)
def ground_h(x,y):
    r=np.abs(x+6*np.sin(y*.012)); h=3.2*(fbm(x*.035,y*.035,6,3)-.5)+1.1*(fbm(x*.22,y*.22,4,8)-.5); road=np.exp(-(r/13)**4); h=h*(1-.75*road)-.9*road; side=np.clip((np.abs(x)-58)/40,0,1); return h+side**1.5*30+np.clip((y-60)/600,0,1)*14
s=2 if FAST else 1; x=np.linspace(-190,190,520//s); y=np.linspace(-260,420,900//s); X,Y=np.meshgrid(x,y,indexing='ij'); gr=grid('ground',X,Y,ground_h(X,Y),SOIL)
gh=lambda px,py: float(ground_h(np.array([px]),np.array([py]))[0])
real_mountain('teton',MOUNT,G.get('ms',.15),G.get('my',430),lift=G.get('ml',1.0),step=2 if FAST else 1)
gate()
# canyon walls: scanned rock, bigger than life
C2,C1=model('namaqualand_cliff_02'),model('namaqualand_cliff_01'); FR=model('rock_face_01')
R.seed(21)
for sd in(-1,1):
    for k in range(7):
        y=-190+k*95; put(C2,(sd*(118+R.uniform(-6,8)-(26 if y>60 else 0)),y,-6),(0,0,(math.pi/2 if sd<0 else -math.pi/2)+R.uniform(-.12,.12)),(6.6*R.uniform(.9,1.1),7,R.uniform(11,14.5)))
        put(FR,(sd*(138+R.uniform(-6,8)-(26 if y>60 else 0)),y+40,50+R.uniform(-8,8)),(0,0,(math.pi/2 if sd<0 else -math.pi/2)+R.uniform(-.15,.15)),(22,16,R.uniform(22,30)))
    for k in range(5): put(C2,(sd*(66+k*5+R.uniform(-4,4)),46+k*70,-12),(0,0,(math.pi/2 if sd<0 else -math.pi/2)+R.uniform(-.25,.25)-sd*.1),(4.2,5,R.uniform(9,12.5)))
BO=[model(a) for a in('boulder_01','namaqualand_boulder_05')]
for k in range(260):
    sd=R.choice((-1,1)); y=R.uniform(-200,330); x=sd*R.uniform(20,62)*(1 if y<0 else R.uniform(.5,1)); s=R.uniform(.4,2.2)*(1+3*(R.random()<.12)*(y>10)); put(R.choice(BO),(x,y,gh(x,y)-.25*s),(R.uniform(-.3,.3),R.uniform(-.3,.3),R.uniform(0,6.3)),s*2)
# the town: terraces up the rock on both sides
H_=[rhouse(100+i) for i in range(5 if FAST else 14)]; T_=[rhouse(200+i,True) for i in range(2 if FAST else 4)]; A_=[atree(300+i,R.uniform(13,19)) for i in range(3 if FAST else 6)]
b=B(); R.seed(33)
for sd in(-1,1):
    for k in range(7):
        x0=43+k*13.5; z=2.5+k*11.5; y=-236
        b.box((sd*(x0+9),-128,z-7),(18,222,15),WALLS); n=74
        for i in range(n): yy=-238+i*3; b.box((sd*(x0-.2),yy,z+1.1),(1.1,1.3,2.1),WALLS,j=.05)                                       # a low wall with posts
        b.box((sd*(x0-.2),-128,z+2.3),(1.5,222,.5),WALLS)
        for i in range(0,n,9): yy=-238+i*3; b.box((sd*(x0-.9),yy,z-7),(2.4,2.6,16),WALLS); b.cone((sd*(x0-.9),yy,z+1),.14,6,IRON,6); b.box((sd*(x0-.9),yy,z+7),(.8,.8,1.1),LIT)
        while y<-24:
            m=R.choice(T_) if R.random()<.13 else R.choice(H_); w=max(m.vertices[i].co.x for i in range(0,len(m.vertices),37)); y+=w; sc_=R.uniform(.85,1.12)
            if y<-24: put(m,(sd*(x0+7.5+R.uniform(-.8,1.2)),y,z+.2),(0,0,(math.pi/2 if sd<0 else -math.pi/2)*1.0+R.uniform(-.06,.06)),sc_)
            y+=w+R.uniform(.2,1.4)+(R.random()<.16)*7
            if R.random()<.35 and y<-26: put(R.choice(A_),(sd*(x0+4),y,z),(0,0,R.uniform(0,6)),R.uniform(.55,.95))
    for k in range(26):                                                           # washing lines and flags across the terraces
        y=R.uniform(-225,-30); q=R.randrange(0,5); x0,z=43+q*13.5,2.5+q*11.5; p,q2=V((sd*(x0),y,z+9)),V((sd*(x0+4),y+R.uniform(12,20),z+10)); L=(q2-p).length; n=int(L/1.5)
        for i in range(n): u=(i+.5)/n; c=p.lerp(q2,u); c.z-=4*u*(1-u)*2; c2=p.lerp(q2,(i+1.4)/n); c2.z-=4*u*(1-u)*2; h=R.uniform(1.2,2.2); b.quad([c,c2,c2-V((.1,0,h)),c-V((-.1,0,h))],R.choice(CLOTHS)) if R.random()<.8 else None
for i in range(90): b.box((R.uniform(-1,1)*2,0,-50),(1,1,1),WALLS)
put(b.obj('terraces'),(0,0,0))
for k in range(26): sd=R.choice((-1,1)); y=R.uniform(-215,-18); x=sd*R.uniform(27,39); put(R.choice(A_),(x,y,gh(x,y)-.3),(0,0,R.uniform(0,6)),R.uniform(.6,1.1))
# leaves on the ground of our side
rg=np.random.default_rng(5); n=9000 if FAST else 42000; px=rg.normal(0,1,n)*24*np.sign(rg.uniform(-1,1,n)); py=rg.uniform(-225,18,n); z=ground_h(px,py)+.08; a=rg.uniform(0,6.28,n); s=rg.uniform(.14,.32,n); t=rg.uniform(-.12,.2,n); u=np.stack([np.cos(a)*s,np.sin(a)*s,t*s],-1); v=np.stack([-np.sin(a)*s*.7,np.cos(a)*s*.7,0*t],-1); c=np.stack([px,py,z],-1)
MAPLE=np.array([(-1.25,0),(-.55,.10),(-.75,.62),(-.25,.48),(-.12,1.0),(.25,.55),(.62,.72),(.55,.25),(1.15,0),(.55,-.25),(.62,-.72),(.25,-.55),(-.12,-1.0),(-.25,-.48),(-.75,-.62),(-.55,-.10)])*1.05
if G.get('melt'): kp=rg.uniform(0,1,n)>np.clip((py-G['melt'][0])/(G['melt'][1]-G['melt'][0]),0,1)*.93; u,v,c,n=u[kp],v[kp],c[kp],int(kp.sum())     # leaves disappear under the frost
curl_=rg.uniform(.0,.22,n)[:,None]; nm=np.array([0,0,1.])
q=np.stack([c+u*m_[0]+v*1.35*m_[1]+nm*(curl_*(m_[0]**2+m_[1]**2)*.28) for m_ in MAPLE],1).reshape(-1,3); L_=len(MAPLE); b=B(); b.v=list(map(tuple,q)); b.f=[[L_*i+j for j in range(L_)] for i in range(n)]; [b.mi(m) for m in LEAF]; b.m=list(rg.integers(0,3,n)); b.r=list(rg.uniform(0,1,n)); put(b.obj('leaves'),(0,0,0))
# ---- people
def pose_person(P,p,loc,yaw): P.solve(p,loc,yaw); P.apply()
def crowd(P,p,spots):
    """copies of one posed person at many places"""
    P.solve(p,(0,0,0),0); P.apply(); 
    for (x,y,yaw,s) in spots:
        T=mu.Matrix.Translation((x,y,gh(x,y)-.05))@mu.Matrix.Rotation(yaw,4,'Z')@mu.Matrix.Scale(s,4)
        for o in P.obs: c=o.copy(); col.objects.link(c); c.matrix_world=T@o.matrix_world
    P.show(False)
names=['dad','dadout','mom','girl','tobias','may1','may2']; R.seed(9); sp={n:[] for n in names}
for sd in(-1,1):
    for row in range(4):
        y=-168+R.uniform(0,3)
        while y<-26: x=sd*(11+row*3.9+R.uniform(-1.5,1.5)+2.2*math.sin(y*.09+row)); n=R.choice(names); s=R.uniform(.9,1.08)*(.72 if n in('girl','kid') else 1); sp[n].append((x,y,math.pi+sd*.55*(1 if R.random()<.8 else 2.2)+R.uniform(-.3,.3),s)); y+=R.uniform(2.9,7.5)
for n in names: P=Person(n); P.setface('worried__'); crowd(P,rest(),sp[n])
GK=G.get('gk',4.2); GI=winter_giant(GK); gx,gy=G.get('gp',(4,46)); g0=gh(gx,gy); A=np.array; GI.pose(foot=A([gx,gy+4,g0-1]),shoulder=A([gx-1,gy-3,g0+10.6*GK]),headp=A([gx-3,gy-3-2.2*GK,g0+11.9*GK]),look=A(G.get('gl',[0,-150,30])),hands={'L':dict(w=A([gx+5.0*GK,gy-6*GK,g0+4.2*GK]),z=(-.15,-.75,-.6),y=(0,-.5,.85),curl='relax'),'R':dict(w=A([gx-6.0*GK,gy-.5*GK,g0+2.6*GK]),z=(.05,-.2,-1),y=(.9,-.1,0),curl='claw')},mouth=0.0,soft=0.0,t=0.0)
for n_,o_ in GI.o.items():
    if n_.startswith('neck'): o_.matrix_world=mu.Matrix.Translation(V((gx-2,gy-1.0*GK,g0+11.0*GK)))@mu.Matrix.Scale(GK*.8,4)
K=Person('kit',1.0,'KLERK'); p=rest(); K.solve(p,(0,G.get('ky',-197),gh(0,G.get('ky',-197))),math.pi); K.apply()
# ---- things in the air: snow behind the gate, leaves on our side
b=B(); rg=np.random.default_rng(3)
for i in range(2600): x,y,z=rg.uniform(-70,70),rg.uniform(-6,190)*1.0,rg.uniform(0,125); r_=rg.uniform(.10,.26); b.blob((x,y,z),(r_,r_,r_),FLAKE,1,.3)
put(b.obj('flakes'),(0,0,0)); b=B()
for i in range(150):
    d_=rg.uniform(14,190); y=-262+d_; x=rg.uniform(-.34,.34)*d_; z=23+rg.uniform(-.28,.42)*d_; s_=rg.uniform(.13,.3)*(1 if d_>40 else .6)
    if z<.5: continue
    M_=mu.Matrix.Translation((x,y,z))@mu.Euler(rg.uniform(0,6.3,3)).to_matrix().to_4x4(); b.add([(m_[0]*s_,m_[1]*s_*.9,.18*s_*(m_[0]**2)) for m_ in MAPLE],[list(range(len(MAPLE)))],LEAF[i%3],M_)
put(b.obj('airleaves'),(0,0,0))
# ---- light: a hard low sun from the left behind us, deep blue sky
WD=bpy.data.worlds.new('w'); sc.world=WD; WD.use_nodes=True; nt=WD.node_tree; bg=nt.nodes['Background']; env=node(nt,'ShaderNodeTexEnvironment'); env.image=bpy.data.images.load(PH+'qwantani_puresky/qwantani_puresky.hdr'); mp=node(nt,'ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,G.get('skyrot',2.6)); tc=node(nt,'ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],env.inputs[0]); hs=node(nt,'ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.8; nt.links.new(env.outputs[0],hs.inputs['Color']); nt.links.new(hs.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=G.get('sky',1.0)
b2=node(nt,'ShaderNodeBackground'); gm=node(nt,'ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],gm.inputs[0]); rp=node(nt,'ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].position=.0; e[0].color=(*G.get('sky0',(.50,.62,.74)),1); e[1].position=.62; e[1].color=(*G.get('sky1',(.060,.135,.30)),1); q=e.new(.18); q.color=(*G.get('skym',(.235,.36,.56)),1); nt.links.new(gm.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],b2.inputs[0]); b2.inputs[1].default_value=G.get('skyb',1.0)
lp=node(nt,'ShaderNodeLightPath'); ms=node(nt,'ShaderNodeMixShader'); nt.links.new(lp.outputs['Is Camera Ray'],ms.inputs[0]); nt.links.new(bg.outputs[0],ms.inputs[1]); nt.links.new(b2.outputs[0],ms.inputs[2]); nt.links.new(ms.outputs[0],nt.nodes['World Output'].inputs[0])
lamp('SUN',(0,0,0),G.get('sunc','#ffdcb0'),G.get('sun',6.5),.6,G.get('sundir',(.50,.62,-.62)))
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); cam.sensor_fit='VERTICAL'; cam.angle=math.radians(G.get('fov',60)); cam.clip_end=6000; cam.clip_start=.5; sc.camera=co; co.location=G.get('cam',(3,-262,23)); co.rotation_euler=(V(G.get('look',(0,0,65)))-co.location).to_track_quat('-Z','Y').to_euler()
HAZE=dict(c=G.get('hazec',(.60,.70,.82)),d=G.get('hazed',2300),h=G.get('hazeh',160))
