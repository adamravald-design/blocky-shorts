# Opening pictures of "How Deep Can You Go?". v: A = he jumps, far under him a black hole in the sea; B = the sea cut open: the tower and the mountain fit in it; C = under water, sinking beside the tower that hangs upside down.
G.setdefault('exp',.25); G.setdefault('sat',1.12); v=G.get('v','A'); K=Person('kit',1.0,'KLERK'); HAZE=dict(c=(.62,.76,.90),d=2600,h=200,skyk=.35)
def jump(p,aL,aR,l=(.9,-.5),pitch=10): p=lean(p,pitch); p=arm(arm(p,'L',aL),'R',aR); p=dict(p); p['lL']=_limb(l[0],.10); p['lR']=_limb(l[1],-.10); return p
def cam_to(eye,tgt,fov): 
    cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); cam.sensor_fit='VERTICAL'; cam.angle=math.radians(fov); cam.clip_start=.05; cam.clip_end=20000; sc.camera=co; co.location=eye; co.rotation_euler=(V(eye)*-1+V(tgt)).to_track_quat('-Z','Y').to_euler(); return cam,co
if v=='A':
    K.setface(G.get('kf','scream__')); hole=(-2,-66); cliff(); sea(seamat(hole,33)); sky(G.get('turn',40),G.get('sky',.8)); sun((-.55,-.45,.72),5.2)
    q=jump(rest(),(.85,-.25,.62),(-.85,-.30,.50),(.75,-.55),24); q=head(q,0,14); K.solve(q,(.2,-15,64),0,feet=False); K.apply(); cam,co=cam_to(G.get('cam',(2.6,3.2,76.0)),G.get('look',(.2,-17.5,54)),G.get('fov',68))
elif v=='B':
    K.setface(G.get('kf','scream__')); sky(40,1.7); sun((-.35,-.75,.6),4.5); bw=burj(); o=put(bw,(12,20,0),(math.pi,0,.4),36/828)[0]; cliff(17,-190,-150,-33,60); sea(undermat(),900,2,1500,0,.5)
    x=np.linspace(-150,150,300); b=B(); [b.cone((p,1.5,.35*math.sin(p*.35)+.2*math.sin(p*.9)),.30,.42,mat('lip','#dff8ff',.15)[0],8,ax=mu.Matrix.Rotation(math.pi/2,4,'Y')) for p in np.arange(-60,60,.25)]; mk1(b,'lip')
    PM=36/828; everest(PM,(8,G.get('ey',58),-(10935-8849)*PM)); T_=glow('num','#eafcff',3.0)
    for tx,at,sz in(('Burj Khalifa',(29,20,-24),4.6),('Mount Everest',(8,1,-73),6.0)): put(text(tx,sz,T_),at,(math.pi/2,0,0))
    q=jump(rest(),(.55,-.1,1),(-.55,-.1,1),(.25,-.35),0); loc=A([-1.2,-128,-36.2]); K.solve(q,(0,0,0),0,feet=False); q=dict(q); K.solve(q,loc,.12,feet=False); C0=A([-1.2,-128,-33.6]); Rm=np.eye(4); Rm[:3,:3]=ry(G.get('roll',2.75)); T1=np.eye(4); T1[:3,3]=C0; T2=np.eye(4); T2[:3,3]=-C0; K.J={a:T1@Rm@T2@j for a,j in K.J.items()}; K.apply(); lamp('AREA',(-5,-147,-34),'#fff0dc',1100,6,(-1.2,-128,-34)).visible_camera=False
    cam,co=cam_to((0,-150,-43),(0,0,-43),62); HAZE.update(d=5000,sea=dict(top=(.03,.42,.62),deep=(.001,.006,.020),dz=40,ds=130,rays=.9,rw=26,rz=70,y=0.,dim=.42,k=(.004,.001,.0005)))
else:
    K.setface(G.get('kf','nervous__')); sea(undermat(),1200,-900,1200,0,.6); bw=burj(); o=put(bw,G.get('tw',(24,70,0)),(math.pi,0,.4),G.get('ts',.13))[0]; WD=bpy.data.worlds.new('w'); sc.world=WD; WD.use_nodes=True; WD.node_tree.nodes['Background'].inputs[0].default_value=(.03,.30,.45,1); WD.node_tree.nodes['Background'].inputs[1].default_value=.55; sun((-.25,-.35,.9),4.2,'#d8f6ff',3)
    q=arm(arm(rest(),'L',(.16,-.22,1)),'R',(-1,.12,-.42)); q['lL']=_limb(.42,.06); q['lR']=_limb(-.34,-.06); q=head(q,G.get('hy',-14),G.get('hp',-22)); C0=A(G.get('at',(-.95,0,-38.2))); K.solve(q,C0-[0,0,2.9],0,feet=False); Rm=np.eye(4); Rm[:3,:3]=rx(G.get('tip',-.12))@ry(G.get('dive',2.55))@rz(G.get('yaw',.45)); T1=np.eye(4); T1[:3,3]=C0; T2=np.eye(4); T2[:3,3]=-C0; K.J={n:T1@Rm@T2@j for n,j in K.J.items()}; K.apply()
    lamp('AREA',(-4,-10,-37),'#f2fdff',1500,4,(-1,0,-39)).visible_camera=False; b=B(); R.seed(3); g=mat('bub','#ffffff',.02,Transmission_Weight=1.0,IOR=.9)[0]
    for _ in range(90): u=R.random(); r=R.uniform(.05,.26)*(1-.4*u); b.blob((-2.6+R.gauss(0,.7+1.4*u),R.gauss(1.2,.8),-35+22*u),(r,r,r*.85),g,2,.05)
    mk1(b,'bub'); cam,co=cam_to(G.get('cam',(-.3,-12.0,-39.0)),G.get('look',(.5,0,-38.8)),66); HAZE.update(d=1e6,sea=dict(top=(.09,1.25,1.7),deep=(.0,.004,.014),dz=19,ds=120,rays=1.8,rw=22,rz=80,dim=.15,k=(.010,.0025,.001)))
