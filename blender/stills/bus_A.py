# Opening pictures of "The School Bus Had Legs". G['v']: A = we stand behind Klerk's shoulder and look up; B = his face, he has not seen it yet; C = from the side, how big it is.
G.setdefault('exp',.35); G.setdefault('sat',1.08); FAST=G.get('fast',0); A=np.array; v=G.get('v','A')
def road_x(y): return 5*np.sin(np.asarray(y)*.018)*np.clip(np.abs(y)/60,0,1)
def ground_h(x,y):
    r=x-road_x(y); h=.55*(fbm(x*.10,y*.10,5,3)-.5)*2+.25*(fbm(x*.6,y*.6,3,8)-.5); rd=np.exp(-(r/12.6)**8); side=np.clip((np.abs(r)-17)/40,0,1); h=h*(1-rd)+np.where(r>0,side**1.3*34,-side**1.2*10)+.0; return h*(1-rd)-.35*(1-rd)*np.exp(-((np.abs(r)-14)/2.0)**2)
gh=lambda px,py: float(ground_h(np.array([float(px)]),np.array([float(py)]))[0])
CAM=G.get('cam',{'A':(10.2,-12.5,4.6),'B':(9.0,-9.8,4.5),'C':(-30,-34,6.0)}[v]); LOOK=G.get('look',{'A':(4.5,20,13.2),'B':(5.4,20,12.2),'C':(1,10,13.5)}[v]); CX,CY=CAM[:2]; DX,DY=nrm(A([LOOK[0]-CX,LOOK[1]-CY]))
s=2 if FAST else 1; x=np.linspace(-140,140,560//s); y=np.linspace(-60,260,640//s); X,Y=np.meshgrid(x,y,indexing='ij'); grid('ground',X,Y,ground_h(X,Y),MOSS)
t=np.linspace(-1,1,40//s); y=np.linspace(-60,260,640//s); T,Y=np.meshgrid(t,y,indexing='ij'); Xr=road_x(Y)+T*10.6; grid('road',Xr,Y,.16-.16*np.abs(T)**6+.05*(fbm(Xr*.3,Y*.3,3,2)-.5),ASPH)
b=B(); R.seed(2)
for k in range(46): y0=-50+k*6.6; b.box((float(road_x(y0)),y0,.225),(.62,3.4,.07),LINEM,(0,0,-math.atan(.09*math.cos(y0*.018))))
put(b.obj('lines'),(0,0,0))
FR=firs(3 if FAST else 7); R.seed(9)
for k in range(230 if not FAST else 120):
    y0=R.uniform(-45,215); sd=R.choice((-1,1)); r_=sd*(R.uniform(19,75)); x0=float(road_x(y0))+r_
    if sd>0 and abs(y0)<12 and r_<30: continue
    if abs((x0-CX)*DY-(y0-CY)*DX)<13+.22*((x0-CX)*DX+(y0-CY)*DY) and 0<(x0-CX)*DX+(y0-CY)*DY<58: continue
    if math.hypot(x0-CX,y0-CY)<12: continue
    put(R.choice(FR),(x0,y0,gh(x0,y0)-.5),(R.uniform(-.04,.04),R.uniform(-.04,.04),R.uniform(0,6)),R.uniform(.75,1.6))
BO=[model(a) for a in('boulder_01','namaqualand_boulder_05')]; FE=model('fern_02')
for k in range(90): sd=R.choice((-1,1)); y0=R.uniform(-40,150); x0=float(road_x(y0))+sd*R.uniform(13.5,30); s_=R.uniform(.4,1.8); put(R.choice(BO),(x0,y0,gh(x0,y0)-.3*s_),(R.uniform(-.3,.3),R.uniform(-.3,.3),R.uniform(0,6.3)),s_*2)
for k in range(150 if not FAST else 40): sd=R.choice((-1,1)); y0=R.uniform(-30,60); x0=float(road_x(y0))+sd*R.uniform(12.8,24); put(FE,(x0,y0,gh(x0,y0)-.1),(0,0,R.uniform(0,6.3)),R.uniform(2.5,5))
put(busstop(),(16.4,3,gh(14.2,3)+.1)); put(stopsign(),(13.6,-9.5 if v!='A' else 12,gh(13.6,-9.5)))
# Klerk at the edge of the road, school bag on his back
KP=G.get('kp',(9.0,0.0)); K=Person('kit',1.0,'KLERK'); bag=B(); bag.box((0,0,0),(1.7,.85,2.0),mat('bag','#2f6fb0',.8)[0]); bag.box((0,.5,-.35),(1.3,.35,1.0),mat('bag2','#e2a53a',.8)[0]); BG=put(bag.obj('bag'),(0,0,0))[0]; M_=np.eye(4); M_[:3,3]=(0,.95,3.0); K.extra=[['torso',BG,M_]]
def look_at(p,loc,yaw,tgt): d=rz(-yaw)@nrm(np.asarray(tgt,float)-(np.asarray(loc,float)+[0,0,4.6])); return head(p,math.degrees(math.atan2(d[0],-d[1])),-math.degrees(math.asin(d[2])))
BY=G.get('by',42.0); BZ=G.get('bz',25.0); BX=G.get('bx',float(road_x(BY))-1.0); L_=(KP[0],KP[1],.12); q=rest(); lampz=A([BX,BY-18,BZ+3])
if v=='B': yw=G.get('kyaw',.12); K.setface(G.get('kf','deadpan__')); q=lean(q,3); q=arm(q,'L',(.10,-.12,-1)); q=arm(q,'R',(-.12,-.05,-1)); q=look_at(q,L_,yw,G.get('kl',(9.4,-20,5.4)))
else: yw=G.get('kyaw',math.pi+.25); K.setface(G.get('kf','shock__')); q=lean(q,-7); q=arm(q,'L',(.35,-.35,-.8)); q=arm(q,'R',(-.4,-.3,-.75)); q=look_at(q,L_,yw,tuple(lampz))
K.solve(q,L_,yw); K.apply()
# the bus: its body leans down towards him, one front leg is on its way to the ground
BU=Bus(); M=mu.Matrix.Translation((BX,BY,BZ))@mu.Matrix.Rotation(G.get('byaw',-.10),4,'Z')@mu.Matrix.Rotation(G.get('bpitch',.26),4,'X')@mu.Matrix.Rotation(G.get('broll',.05),4,'Y')
F0=G.get('feet',[(-13,-22,0),(8.5,-27,G.get('lift',7.0)),(-17,2,0),(15,-3,0),(-14,20,0),(14,17,0)]); feet=[((BX+a,BY+c,(gh(BX+a,BY+c) if abs(BX+a-float(road_x(BY+c)))>10.4 else .15)+u),.0) for a,c,u in F0]
BU.pose(M,feet,G.get('aim',(KP[0]-3,KP[1]-6,2.0)))
# light: a blue morning before the sun, all the warmth comes from the bus
WD=bpy.data.worlds.new('w'); sc.world=WD; WD.use_nodes=True; nt=WD.node_tree; bg=nt.nodes['Background']; tc=node(nt,'ShaderNodeTexCoord'); gm=node(nt,'ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],gm.inputs[0]); rp=node(nt,'ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].color=(.42,.50,.54,1); e[1].position=.8; e[1].color=(.10,.17,.26,1); nt.links.new(gm.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=G.get('sky',.9)
lamp('SUN',(0,0,0),'#a9c6dc',G.get('sun',.5),40,(.35,-.25,-1)); 
lamp('AREA',(BX+4,BY-62,20),'#dfe9f2',G.get('front',52000),26,(BX,BY-12,BZ+4)); lamp('AREA',(BX-46,BY+6,BZ+26),'#ffe0b8',G.get('rim',45000),20,(BX,BY,BZ+4))
lamp('AREA',{'A':(17,-16,12),'B':(1,-15,9),'C':(-6,-22,12)}[v],'#ffe2c2' if v=='B' else '#cfe0ee',G.get('key',{'A':900,'B':1500,'C':2200}[v]),6,(KP[0],KP[1],4.2))
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); cam.sensor_fit='VERTICAL'; cam.angle=math.radians(G.get('fov',{'A':64,'B':57,'C':62}[v])); cam.clip_end=6000; cam.clip_start=.2; sc.camera=co
co.location=CAM; co.rotation_euler=(V(LOOK)-co.location).to_track_quat('-Z','Y').to_euler()
HAZE=dict(c=G.get('hazec',(.34,.42,.47)),d=G.get('hazed',120),h=G.get('hazeh',70),skyk=1.0)
