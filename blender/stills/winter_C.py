# Still C: night on the long road. Winter has real eyes now and holds Klerk's hand; the warm town is far behind them.
G.setdefault('frost',(-14,26)); src_=open(HERE+'/stills/winter_A.py',encoding='utf-8').read(); cut=lambda a,b:src_[src_.index(a):src_.index(b)]
exec(compile(cut('FAST=',"real_mountain('teton'").replace("gr=grid('ground',X,Y,ground_h(X,Y),SOIL)","None"),'g','exec'))
KP=(-5.0,152.0); WP=(6.0,133.0); PR=[]                                             # footprints: Klerk's small ones, Winter's long drags
for i in range(26): y=KP[1]-1.5-i*2.1; PR.append((KP[0]+(.55 if i%2 else -.55)+.25*math.sin(y*.1),y,.52,.80,.55))
for i in range(12): y=WP[1]-1-i*6.6; PR.append((WP[0]+(3.0 if i%2 else -3.0),y,2.4,3.4,1.5))
_gh0=ground_h
def ground_h(x,y):
    h=_gh0(x,y)*.6+.9*(fbm(x*.06+5,y*.06,5,31)-.5)+.25*(fbm(x*.5,y*.5,3,37)-.5); r=np.abs(x); h=h+2.2*np.clip((r-15)/12,0,1)**1.4
    for px,py,a_,b_,d_ in PR:
        m_=(np.abs(x-px)<a_*3)&(np.abs(y-py)<b_*3)
        if not m_.any(): continue
        q=((np.abs(x[m_]-px)/a_)**4+(np.abs(y[m_]-py)/b_)**4)**.25; h[m_]+= -d_*(1-np.clip((q-.75)/.35,0,1))+d_*.35*np.exp(-((q-1.35)/.22)**2)
    return h
gh=lambda px,py: float(ground_h(np.array([float(px)]),np.array([float(py)]))[0])
x=np.linspace(-190,190,300); y=np.linspace(-240,60,300); X,Y=np.meshgrid(x,y,indexing='ij'); grid('ground',X,Y,ground_h(X,Y),SOIL)
x=np.linspace(-60,60,900 if not FAST else 450); y=np.linspace(59,225,1300 if not FAST else 640); X,Y=np.meshgrid(x,y,indexing='ij'); grid('road',X,Y,ground_h(X,Y),SNOW)
exec(compile(cut('gate()\n',"# leaves on the ground of our side").replace('range(26): sd=R.choice((-1,1)); y=R.uniform(-215,-18)','range(8): sd=R.choice((-1,1)); y=R.uniform(-60,-22)'),'w','exec'))
PN=[pine(400+i,R.uniform(17,27)) for i in range(2 if FAST else 5)]; R.seed(5)
for k in range(64): sd=R.choice((-1,1)); y=R.uniform(44,138); x_=sd*R.uniform(20,56); put(R.choice(PN),(x_,y,gh(x_,y)-.4),(0,0,R.uniform(0,6)),R.uniform(.7,1.35))
exec(compile(cut('# ---- people',"names=['dad'"),'p','exec'))
k0=gh(*KP); GK=G.get('gk',2.3); GI=winter_giant(GK); gx,gy=WP; g0=gh(*WP); A=np.array
K=Person('kit',1.0,'KLERK'); yw=math.pi+.12; K.setface(G.get('kf','neutralTalk__')); q=rest(); q=arm(q,'R',(-.05,-.05,-1)); WR=A(G.get('hand',[KP[0]+3.35,KP[1]-.2,k0+4.5]))
def look_at(P,p,loc,yaw,tgt): d=rz(-yaw)@nrm(np.asarray(tgt,float)-(np.asarray(loc,float)+[0,0,4.6])); return head(p,math.degrees(math.atan2(d[0],-d[1])),-math.degrees(math.asin(d[2])))
SHO=A([gx+.5,gy+4,g0+10.0*GK]); HD=A([gx-2.2,gy+11,g0+10.4*GK])
yk=math.pi; L_=(KP[0],KP[1],k0-.42); q=lean(q,3); q=look_at(K,q,L_,yk,tuple(A(G.get('kl',[2.0,172,11.5])))); q,_=K.reach(q,'R',WR,L_,yk) if False else (q,0)
K.solve(q,L_,yk); hr={sd:K.hand(sd) for sd in 'LR'}; near='L' if hr['L'][0]>hr['R'][0] else 'R'; far='R' if near=='L' else 'L'; T_=A([KP[0]+2.7,KP[1]-.2,k0+4.4]); q,_=K.reach(q,near,T_,L_,yk); q=arm(q,far,((.12 if far=='L' else -.12),-.62,-.62)); K.solve(q,L_,yk); K.apply(); HN=K.hand(near); HF=K.hand(far)
gsd='R' if True else 'L'                                                          # he looks to +Y here (towards us), so his right hand is at our right... choose the side nearest to Klerk
def giant_pose(near_side):
    o_='L' if near_side=='R' else 'R'; W_=HN+A([3.9,-1.2,3.3])
    GI.pose(foot=A([gx,gy-3,g0-1]),shoulder=SHO,headp=HD,look=A([KP[0]+.6,KP[1]+5,k0+4.0]),hands={near_side:dict(w=W_,z=(-.62,.22,-.62),y=(-.62,0,.55),curl=(.45,.5,.55,.6,.35),spread=.55,size=.72,el=A(G.get('el',[gx-9,gy+9,g0-4]))),o_:dict(w=A([gx+4.4*GK,gy+4,g0+4.2*GK]),z=(-.05,.12,-1),y=(-.9,0,0),curl='relax')},yaw=math.pi,mouth=0.0,soft=G.get('soft',1.0),gaze=(0,-.1),roll=G.get('roll',-.12),t=0.0)
giant_pose(G.get('nside','L'))
for n_,o_ in GI.o.items():
    if n_.startswith('neck'): o_.matrix_world=mu.Matrix.Translation(V(tuple(SHO*.55+HD*.45)))@mu.Matrix.Scale(GK*.85,4)
LANT=glow('lant','#ff9c3c',9)
# the lantern in Klerk's free hand
lz=HF+A([-.15,.1,-.2]); b=B(); c_=lz-A([0,0,1.75]); q0=lambda x_,y_,z_:tuple(c_+A([x_,y_,z_])); b.box(q0(0,0,-.75),(1.25,1.25,.22),IRON); b.box(q0(0,0,.62),(1.25,1.25,.16),IRON); b.cone(q0(0,0,.68),.86,.55,IRON,4,r2=.12); [b.box(q0(sx*.52,sy*.52,-.05),(.13,.13,1.3),IRON) for sx in(-1,1) for sy in(-1,1)]; [b.box(q0(math.cos(k*.5236)*.42,0,1.12+math.sin(k*.5236)*.5),(.24,.07,.07),IRON,(0,-k*.5236+1.57,0)) for k in range(7)]; b.box(q0(0,0,-.06),(.78,.78,1.15),LANT); put(b.obj('lantern'),(0,0,0)); lamp('POINT',tuple(lz+A([-.35 if HF[0]>KP[0] else .35,1.25,.1])),'#ffa548',G.get('lan',1500),.3); 
# snow in the air
b=B(); rg=np.random.default_rng(3); cl=A(G.get('cam',(-.6,187,7.5)))
for i in range(2400): d_=rg.uniform(9,150); x_=cl[0]+rg.uniform(-.36,.36)*d_; y_=cl[1]-d_; z_=cl[2]+rg.uniform(-.5,.75)*d_; r_=rg.uniform(.02,.05)*(1+d_/40); b.blob((x_,y_,z_),(r_,r_,r_),FLAKE,2,.3) if z_>1 else None
put(b.obj('flakes'),(0,0,0))
# night: a cold moon from behind, warm windows far away
WD=bpy.data.worlds.new('w'); sc.world=WD; WD.use_nodes=True; nt=WD.node_tree; bg=nt.nodes['Background']; tc=node(nt,'ShaderNodeTexCoord'); gm=node(nt,'ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],gm.inputs[0]); rp=node(nt,'ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].color=(.075,.15,.30,1); e[1].position=.7; e[1].color=(.008,.020,.062,1); q_=e.new(.2); q_.color=(.030,.070,.17,1); nt.links.new(gm.outputs[2],rp.inputs[0])
vo=node(nt,'ShaderNodeTexVoronoi',i_Scale=130); nt.links.new(tc.outputs['Generated'],vo.inputs['Vector']); st_=ramp2(nt,vo.outputs['Distance'],.075,.02); sp_=node(nt,'ShaderNodeSeparateColor'); nt.links.new(vo.outputs['Color'],sp_.inputs[0]); st_=M2(nt,'MULTIPLY',st_,M2(nt,'POWER',sp_.outputs[0],5.0)); cs=mixc(nt,1.0,rp.outputs[0],(lambda c_:([nt.links.new(M2(nt,'MULTIPLY',st_,3.0),c_.inputs[i]) for i in range(3)],c_.outputs[0])[1])(node(nt,'ShaderNodeCombineColor')),'ADD'); nt.links.new(cs,bg.inputs[0]); bg.inputs[1].default_value=G.get('sky',1.6)
lamp('SUN',(0,0,0),'#9cc4ff',G.get('moon',2.3),.8,G.get('moondir',(-.66,.30,-.62))); lamp('AREA',(0,-40,30),'#ff9a45',G.get('town',90000),50,(0,40,5)); lamp('AREA',(-20,180,26),'#8fbcff',G.get('fill',9000),16,(2,132,16))
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); cam.sensor_fit='VERTICAL'; cam.angle=math.radians(G.get('fov',52)); cam.clip_end=6000; cam.clip_start=.3; sc.camera=co; co.location=G.get('cam',(-.6,187,7.5)); co.rotation_euler=(V(G.get('look',(1.4,133,15.0)))-co.location).to_track_quat('-Z','Y').to_euler()
HAZE=dict(c=G.get('hazec',(.045,.085,.165)),d=G.get('hazed',420),h=G.get('hazeh',120))
