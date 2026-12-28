# Opening pictures of "The Car Wash Opened Its Eyes". G['v']: A = inside the car, Klerk has not seen what looks in through the rear window; B = outside, the small car between two brushes that open their eyes.
G.setdefault('exp',.35); G.setdefault('sat',1.10); v=G.get('v','A'); LIB=open(HERE+'/scenes/winter_lib.py',encoding='utf-8').read(); exec(compile(LIB[LIB.index('def sit('):LIB.index('_b=FLAKE')],'sit','exec'))
tunnel(); [arch(y,m) for y,m in((-34,NEONC),(-20,NEONP),(16,NEONP),(28,NEONC))]; mk1(type('q',(),{'obj':lambda s,n:car()})(),'car'); b=B(); glass(b); mk1(b,'glass')
b=B(); eye=lambda a,c:(abs(a-.21)<.17 or abs(a-.79)<.17) and .12<c<.95; wet(b,'rear',420,.045,3,1,150,eye); wet(b,'bL',200,.045,4,-1,40); wet(b,'bR',200,.045,5,1,40); wet(b,'cL',80,.045,6,-1,20); wet(b,'cR',80,.045,7,1,20); wet(b,'front',*((420,.05,8,-1,60) if v!='C' else (150,.028,8,-1,34)),hole=lambda a,c:c>.16); mk1(b,'wet')
b=B(); R.seed(12)
for _ in range(620): x,y=R.uniform(-3.4,3.4),R.uniform(-3.6,7); r=R.uniform(.08,.42)*(1 if abs(x)>2 else .8); b.blob((x,y,TOP+.30),(r,r,r*.8),FOAM,2,.08)
for _ in range(420): x,y=R.uniform(-3.9,3.9),R.uniform(-13,-7); r=R.uniform(.06,.34); b.blob((x,y,4.28-.02*abs(x)),(r,r,r*.7),FOAM,2,.08)
mk1(b,'foam')
b=B(); [fingers(b,[(x-.1,6.9,TOP+.42),(x,7.55,TOP+.30),(x+.05*k,7.86,TOP-.35-.1*(k%2)),(x-.05+.05*k,8.12,TOP-1.0-.15*(k%3)),(x+.02,8.34,TOP-1.75-.3*(k%3))],.17) for k,x in enumerate(G.get('fx',(-.86,-.36,.18,.70)))]; FG=mk1(b,'fingers')
K=Person('kit',1.0,'KLERK'); L_=(0,3.95,.80) if v!='C' else (-.75,3.55,.80)
def look_at(p,loc,yaw,tgt): d=rz(-yaw)@nrm(np.asarray(tgt,float)-(np.asarray(loc,float)+[0,0,4.6])); return head(p,math.degrees(math.atan2(d[0],-d[1])),-math.degrees(math.asin(d[2])))
K.setface(G.get('kf','worried__')); q=sit(rest(),1.40); q=lean(q,G.get('lean',6)); q=arm(arm(q,'L',(.10,-.80,-.62)),'R',(.10,-.80,-.62)); q=look_at(q,L_,0,G.get('kl',(-1.2,-9,5.6))); K.solve(q,L_,0,feet=False) if 'feet' in K.solve.__code__.co_varnames else K.solve(q,L_,0); K.apply()
if v=='C':
    D=Person('dad',G.get('dk',1.05),'DAD'); D.setface(G.get('df','dotSmile__')); LD=(2.15,-2.0,.80); q=lean(sit(rest(),1.40),-3); q=arm(arm(q,'L',(.02,-1,-.42)),'R',(.02,-1,-.42)); D.solve(q,LD,0,feet=False); D.apply()
if v!='B': bk=Brush('x',seed=1,n=6500,er=1.12,eyes=2.2,half=6.2); bk.pose(mu.Matrix.Translation((0,11.6,5.75)),glass=-3.05,look=(0,4.3,5.4),brow=G.get('brow',.55),open_=G.get('open',.92))
else:
    for sd in(-1,1): bk=Brush('z',half=6.2,rad=1.9,ln=2.9,n=6000,eyes=1.45,er=1.30,seed=5+sd,out=1.7); bk.E=[e+A([0,0,2.4]) for e in bk.E]; bk.pose(mu.Matrix.Translation((sd*6.6,-10.5,7.0))@mu.Matrix.Rotation(-sd*.24,4,'Z')@mu.Matrix.Rotation(.16,4,'X'),look=(0,-13,4),brow=.6,open_=.95)
WD=bpy.data.worlds.new('w'); sc.world=WD; WD.use_nodes=True; WD.node_tree.nodes['Background'].inputs[0].default_value=(.02,.05,.08,1); WD.node_tree.nodes['Background'].inputs[1].default_value=.5
def ar(p,c,e,s,t): o=lamp('AREA',p,c,e,s,t); o.visible_camera=False; return o
if v!='B':
    lamp('POINT',(0,.6,7.2),'#ffcf95',G.get('dome',95),.35); ar((-1.7,-1.9,6.9),'#ffe3c0',G.get('key',210),1.6,(0,4.2,5.0)); ar((-7,9.0,9.5),'#ff5cae',G.get('pk',2600),4,(-1.5,11,5.5)); ar((7,8.6,10),'#5fdcff',G.get('cy',2600),4,(1.5,11,5.5)); ar((0,8.8,2.6),'#ffb46a',G.get('under',260),3,(0,11,6))
    CAM,LOOK,FV=G.get('cam',(.42,-1.5,6.0)),G.get('look',(0,5,4.95)),G.get('fov',66)
else:
    ar((-9,-30,12),'#ff6cb6',9000,8,(-3,-9,7)); ar((9,-30,12),'#6fe0ff',9000,8,(3,-9,7)); lamp('POINT',(0,1.2,6.4),'#ffcf95',160,.4); ar((0,-24,2),'#ffe0b8',900,5,(0,-10,3)); CAM,LOOK,FV=G.get('cam',(-1.6,-34.5,2.2)),G.get('look',(0,-8,7.0)),G.get('fov',62)
if v!='B': o=lamp('SPOT',(0,9.6,8.9),'#fff0d8',G.get('fl',420),.3,(0,7.9,6.9)); o.data.spot_size=.9
if v=='C': CAM,LOOK,FV=G.get('cam',(-.2,-11.6,6.7)),G.get('look',(.78,0,5.55)),G.get('fov',50); ar((0,-9,9.5),'#cfe6ff',G.get('ff',500),3,(0,-2,5)); ar((2.0,-5.6,4.6),'#ffd9a8',G.get('dd',40),.8,(2.1,-2,5.5))
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); cam.sensor_fit='VERTICAL'; cam.angle=math.radians(FV); cam.clip_start=.05; cam.clip_end=900; sc.camera=co; co.location=CAM; co.rotation_euler=(V(LOOK)-co.location).to_track_quat('-Z','Y').to_euler()
HAZE=dict(c=(.05,.12,.17),d=G.get('hazed',90),h=60,skyk=1.0)
