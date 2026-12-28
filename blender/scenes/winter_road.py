# The long road at night: storm, trees, river, footprints, his face, the dark, his hand. Pictures 1004-1837, 1880-2160 and 2718-2770.
G['frost']=(-900,-800); G.setdefault('fur',9000); G['headtop']=1.42; G['flakeglow']=.22
# ==== world
src_=open(HERE+'/stills/winter_A.py',encoding='utf-8').read(); cut_=lambda a,b:src_[src_.index(a):src_.index(b)]; sc_=open(HERE+'/stills/winter_C.py',encoding='utf-8').read()
exec(compile(cut_('FAST=',"s=2 if FAST else 1"),'g','exec')); _g0=ground_h
RIV=(250.0,272.0); P0=(0.0,372.0)
def ground_h(x,y):
    h=_g0(x,y)*.5+.8*(fbm(x*.06+5,y*.06,5,31)-.5)+.22*(fbm(x*.5,y*.5,3,37)-.5); r=np.abs(x+2.2*np.sin(y*.03)); h=h+2.4*np.clip((r-14)/12,0,1)**1.4; c=np.exp(-(((x-P0[0])/16)**2+((y-P0[1])/20)**2)**2); f=np.exp(-(((x)/13)**4+((y-326)/30)**6)); h=h*(1-.85*np.maximum(c,f)); q=np.clip(1-np.abs(y-261)/13.5,0,1); return h-4.2*q**.7*(q>0)
gh=lambda px,py: float(ground_h(np.array([float(px)]),np.array([float(py)]))[0])
exec(compile(open(HERE+'/scenes/winter_lib.py',encoding='utf-8').read(),'lib','exec')); exec(compile(part('def cap(seed','ex=lambda'),'cap','exec')) if False else None
SNOWG=scan('snowroad','snow_02',11,'#e4edf8',1.0,.6,.35,snow=0,dirt=0,rv=None) if os.path.exists(PH+'snow_02/Rough.jpg') else SNOW
x=np.linspace(-120,120,260); y=np.linspace(20,470,520); X,Y=np.meshgrid(x,y,indexing='ij'); grid('ground',X,Y,ground_h(X,Y),SNOWG)
# pines, stones
PN=[pine(400+i,R.uniform(17,27)) for i in range(3 if G.get('fast') else 5)]; R.seed(5)
for k in range(150):
    sd=R.choice((-1,1)); y=R.uniform(60,452); x_=sd*R.uniform(19,58)
    if RIV[0]-6<y<RIV[1]+6 or (abs(y-P0[1])<44 and abs(x_)<30): continue
    put(R.choice(PN),(x_,y,gh(x_,y)-.4),(0,0,R.uniform(0,6)),R.uniform(.7,1.35))
BO=[model(a) for a in('boulder_01','namaqualand_boulder_05')]
for k in range(110): sd=R.choice((-1,1)); y=R.uniform(60,450); x_=sd*R.uniform(14,40); s_=R.uniform(.5,2.2); put(R.choice(BO),(x_,y,gh(x_,y)-.3*s_),(R.uniform(-.3,.3),R.uniform(-.3,.3),R.uniform(0,6.3)),s_*2) if abs(y-P0[1])>30 else None
SNOWM,_n,_b=mat('snowm','#f2f6fc',.7); _b.inputs['Subsurface Weight'].default_value=.25; _b.inputs['Subsurface Radius'].default_value=(.2,.25,.35)
exec(compile(part('def cap(seed','ex=lambda'),'cap','exec')); ex=lambda x,y,z,s=1:(lambda M:(M.__setitem__((slice(0,3),3),(x,y,z)),M)[1])(np.diag([s,s,s,1.0])); HEADTOP=1.42
exec(compile(open(HERE+'/scenes/winter_cast.py',encoding='utf-8').read(),'cast','exec'))
K=Person('kit',1.0,'KLERK'); CAPH=cap(3,.94,.94,.40,.36); CAPL=cap(5,.52,.54,.17,.10); CAPR=cap(8,.52,.54,.19,.10); K.extra=[['armL',CAPL,ex(.5,0,0)],['armR',CAPR,ex(-.5,0,0)],['head',CAPH,ex(0,.05,HEADTOP)]]
protos(); PEOPLE_+=[K]; WI=Winter(3.2); SN=Snow(3400,(44,44,26),(.020,.055)); SF=Snow(1600,(130,130,80),(.07,.18),8); ROPE=Rope(110,.05,REDY,'trail'); STR=Rope(220,.07,REDY,'longstring'); HIDE+=[SN.o,SF.o,LAN,LANL,ROPE.o,STR.o]
# night and light
exec(compile(sc_[sc_.index('# night: a cold moon'):sc_.index('cam=bpy.data.cameras.new')],'night','exec')); NT_=sc.world.node_tree; RAMP=[n for n in NT_.nodes if n.bl_idname=='ShaderNodeValToRGB'][0]; RIDX=sorted(range(3),key=lambda i:RAMP.color_ramp.elements[i].position); BGN=[n for n in NT_.nodes if n.bl_idname=='ShaderNodeBackground'][0]; STN=[n for n in NT_.nodes if n.bl_idname=='ShaderNodeMath' and n.operation=='MULTIPLY' and abs(n.inputs[1].default_value-3.0)<1e-6 and not n.inputs[1].links]
MOON=[o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='SUN'][0]; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='AREA' and o not in(KEY_,KEY2)]
LV=dict(dusk=dict(sky=[(.17,.24,.36),(.09,.14,.24),(.03,.05,.11)],stars=0,bg=1.5,moon=1.1,mc='#a9c4ff',md=(-.50,.45,-.62),ma=5,haze=(.135,.20,.31),hd=230,exp=.75),
 storm=dict(sky=[(.10,.155,.25),(.05,.085,.16),(.015,.03,.07)],stars=0,bg=1.4,moon=.75,mc='#9cbcff',md=(-.50,.45,-.62),ma=5,haze=(.075,.12,.205),hd=135,exp=.85),
 dark=dict(sky=[(.012,.02,.04),(.006,.01,.022),(.002,.004,.01)],stars=0,bg=1.0,moon=.05,mc='#8fb4ff',md=(-.6,-.2,-.6),ma=4,haze=(.006,.010,.020),hd=70,exp=1.0),
 moonlit=dict(sky=[(.06,.11,.21),(.03,.06,.13),(.01,.02,.05)],stars=.5,bg=1.4,moon=2.0,mc='#a4c4ff',md=(-.62,-.38,-.62),ma=1.2,haze=(.035,.062,.12),hd=220,exp=.95),
 calm=dict(sky=[(.075,.15,.30),(.030,.070,.17),(.008,.020,.062)],stars=3.0,bg=1.7,moon=2.6,mc='#a9c8ff',md=(-.62,-.38,-.60),ma=.8,haze=(.045,.085,.165),hd=430,exp=.95),
 dawn=dict(sky=[(1.0,.60,.38),(.46,.42,.56),(.12,.22,.46)],stars=.2,bg=1.0,moon=5.2,mc='#ffc48c',md=(.62,-.50,-.42),ma=1.2,haze=(.70,.55,.50),hd=900,exp=.45))
def light(a,b=None,w=0.0):
    p,q=LV[a],LV[b or a]; L=lambda k:lerp(p[k],q[k],w); ca,cb=A(srgb(p['mc'])[:3]),A(srgb(q['mc'])[:3])
    for i,j in enumerate(RIDX): RAMP.color_ramp.elements[j].color=(*lerp(p['sky'][i],q['sky'][i],w),1)
    for n in STN: n.inputs[1].default_value=float(L('stars'))
    BGN.inputs[1].default_value=float(L('bg')); MOON.data.energy=float(L('moon')); MOON.data.color=tuple(lerp(ca,cb,w)); MOON.data.angle=float(L('ma'))*D2; MOON.rotation_euler=V(tuple(nrm(L('md')))).to_track_quat('-Z','Y').to_euler(); return dict(haze=dict(c=tuple(L('haze')),d=float(L('hd')),h=120,skyk=.55),grade=dict(exp=float(L('exp')),sat=1.05,glow=.45),vols=[],focus=8)
def wind_off(f):                                                                  # how far the storm has carried the snow: grows wilder, stops dead when he takes the hand
    t=min(f,2020)/30; a=(t-33); s=max(0,min(a,34)); w=A([-2.0-.16*s,-5.0-.42*s,-6.0]); return A([-2.0*a-.08*s*s,-5.0*a-.21*s*s,-6.0*a]),(w if f<2020 else w*0)
def flk(f,c,eye,amount=1.0,far=True,size=1.0):
    off,v=wind_off(f); off=off if f<2300 else A([0,0,-1.6])*f/30; SN.set(c,off,v,eye,size,amount=amount)
    if far: SF.set(A(c)+A([0,-20,20]),off*1.15,v*1.15,eye,near=20,amount=amount)
def gust(c,amount=.8,h=9): return dict(kind='wall',y=c[1]-60,h=h,len=400,z0=c[2]-1,lo=(c[0]-34,c[1]-38,c[2]-1),hi=(c[0]+34,c[1]+30,c[2]+h),t=NOW[0]/30,move=(.3,1.5,-.05),scale=9,amount=amount,k=.030,steps=26,lit=(.34,.42,.56),shade=(.10,.15,.24),sd=3,rag=2)
def puff(f,f0,n,c,r,dim=.4,**k):
    if not f0<=f<f0+n: return []
    u=(f-f0)/n; e=1-(1-u)**2.6; q=r*(.3+.9*e); return [dict(dict(kind='puff',c=(c[0],c[1],c[2]+q*.3),r=(q*1.25,q,q*.7),lo=(c[0]-q*1.3,c[1]-q,c[2]-.2),hi=(c[0]+q*1.3,c[1]+q,c[2]+q*1.2),t=f/30,move=(0,0,-.3),scale=max(.5,r*.55),amount=k.pop('amount',1)*(1-u**1.5),soft=1.6,rag=3.0,k=3.2/max(.5,r),steps=20,lit=(1.1*dim,1.2*dim,1.5*dim),shade=(.4*dim,.5*dim,.75*dim)),**k)]
def walkpose(W_,f,lean_=8.0,wild=1.0,lan='L'):                                    # he leans into the storm, one arm before his face, the lantern swings
    p,l,y=W_.at(f/30); l=A([l[0],l[1],gh(l[0],l[1])-.10]); g=math.sin(f*.23)+.5*math.sin(f*.51+1); p=lean(p,lean_+1.6*g*wild,1.6*g*wild); p=arm(p,lan,(.18,-.84+.05*g,-.12)); o='R' if lan=='L' else 'L'; p=arm(p,o,(-.10,-.80,.52+.06*g),wild*.9); return p,l,y
def carry(f,l,yaw,e=2600,fl=1.0,wild=1.0,sd='L'): H=K.hand(sd); lantern(tuple(grip(K,sd)),yaw,((.10+.20*wild)*math.sin(f*.31)+.18*wild,.14*wild*math.sin(f*.23+1)),fl*flick(f),e,tuple(rz(yaw)@A([0,-1.0,-.1]))); return H
def trail(l,yaw,back=16,hand=None):                                               # the red string from his hand to the ground and far behind
    bw=rz(yaw)@A([0,1.,0]); h=A(hand if hand is not None else K.hand('R')); q=np.linspace(0,1,106)[1:]; D=1.4+back*q; X=l[0]+bw[0]*D+.28*np.sin((l[1]+bw[1]*D)*.5); Y=l[1]+bw[1]*D; G_=np.stack([X,Y,[gh(a,b_)+.07 for a,b_ in zip(X,Y)]],1); m=(h+G_[0])/2+A([0,0,-.5]); ROPE.set(np.r_[[h,h*.6+m*.4,m,m*.5+G_[0]*.5],G_])
stride_=open(HERE+'/scenes/winter_town.py',encoding='utf-8').read(); exec(compile(stride_[stride_.index('def stride('):stride_.index('@shot(786,825)')],'stride','exec')); exec(compile(stride_[stride_.index('def facepose('):stride_.index('@shot(344,372)')],'fp','exec'))
# ================================================================ with every step, the storm got worse
W1=Walk([(990/30,(0,150,0)),(1112/30,(0,150+4.5*122/30,0))],'walk',soft=.0); PA=Patch(-7,7,146,172,.10,SNOWG); PA.marks=[(-1,(.55 if i%2 else -.55),140+i*1.05,.5,.62,.34,math.pi) for i in range(0)]+steps_of(K,W1,990,1108,.36); HIDE.append(PA.o)
@shot(1004,1038)
class R1:
    def act(s,f):
        r=light('dusk','storm',ramp(f,1004,1060)*.7); p,l,y=walkpose(W1,f); act(K,l,y,p,'mouthSmall__'); carry(f,l,y,1500,wild=.5); PA.set(f); trail(l,y); flk(f,(l[0],l[1],3),(-3,l[1]-5,1.4),.8); r['vols']=[gust(l,.6)]; s.l=l; return r
    def cam(s,f): y=W1.at(f/30)[1][1]; z=gh(0,y); return ck(f,[(1004,(-2.6,y-9.4,z+1.5),(.2,y-.6,z+1.5),46),(1038,(-3.6,y-8.6,z+2.5),(.1,y+.2,z+2.5),48)],hand=1.6)
@shot(1038,1068)
class R2:
    def act(s,f):
        r=light('dusk','storm',.45+.5*ramp(f,1038,1066)); p,l,y=walkpose(W1,f,10,1.2); act(K,l,y,p,'nervous__' if f>1050 else 'worried__'); carry(f,l,y,2600,wild=1.1); PA.set(f); W_=A([5.5,l[1]-24,0]); W_[2]=gh(*W_[:2]); WI.pose(f,stride(f*.11),W_,math.pi,(0,l[1]+20,14),3.2,wind=.9); flk(f,(l[0],l[1]+3,6),(1.5,l[1]+14,5)); r['vols']=[gust(l,.9,12)]; return r
    def cam(s,f): y=W1.at(f/30)[1][1]; z=gh(0,y); return ck(f,[(1038,(-1.6,y+12.0,z+2.6),(1.0,y,z+7.4),56),(1068,(.4,y+16.5,z+3.6),(1.8,y,z+10.2),58)],hand=2.0,shake=.0022)
# ================================================================ the trees cracked
TR=pine(431,23); TP=(7.2,181.0); LOWT,UPT=cutmesh(TR,(0,0,6.2),(.22,.05,1)); LT,UT=put(LOWT,(0,0,0))[0],put(UPT,(0,0,0))[0]; TZ=frostable([LT,UT]); b=B(); b.box((0,0,0),(.42,.12,.12),DARK,(.3,.2,.5)); CHIP=b.obj('chip'); CHP=[(put(CHIP,(0,0,0))[0],R.uniform(0,6.28),R.uniform(3,9),R.uniform(1,8)) for i in range(26)]; HIDE+=[LT,UT]+[c[0] for c in CHP]
@shot(1068,1107)
class R3:
    def act(s,f):
        r=light('storm'); tz=gh(*TP)-.3; t0=1078; TZ(tz-1+27*ramp(f,1066,1077)); u=max(0,(f-t0)/21); a=min(1.50,1.50*(u*.25+.75*u*u*u if u<1 else 1)); b_=.05*math.exp(-(f-t0-21)/4)*math.sin((f-t0-21)*.9) if u>1 else 0; place4(LT,fr_(I3,(*TP,tz))); ax=nrm(A([-.10,-1.,0])); pv=A([TP[0],TP[1],tz+6.2]); place4(UT,fr_(axang(ax,a-b_),pv)@fr_(I3,(0,0,-6.2)))
        for o,an,v,vz in CHP: q=(f-t0)/30; place4(o,fr_(axang(nrm(A([math.cos(an),1,.4])),q*12),(pv[0]+math.cos(an)*v*q,pv[1]+math.sin(an)*v*q,max(tz+.4,pv[2]+vz*q-13*q*q))),0<q<1.5)
        duck=ramp(f,1079,1083); y=175.5+2.6*ramp(f,1068,1080)+7.0*ramp(f,1079,1107); L_=A([-3.0-1.0*duck,y+4.2,0]); L_[2]=gh(L_[0],L_[1])-.1; run=clamp((f-1079)/4)*(1-ramp(f,1101,1107)); p=mix(walkloop('walk',f/30)[0] if f<1080 else rest(),walkloop('run',f/30*1.15)[0],run); p=lean(p,8+8*duck*(1-ramp(f,1088,1098))); p=arm(p,'L',(.18,-.84,-.12)); p=arm(p,'R',(.15,-.45,1.0),duck); p=lookat(p,L_,math.pi,pv,(1-duck)*ramp(f,1071,1075)); act(K,L_,math.pi,p,'worried__' if f<1072 else 'shock__u' if f<1079 else 'scream__'); carry(f,L_,math.pi,2600,wild=1+duck); 
        r['vols']=[gust(L_,.7,10)]+puff(f,t0,12,tuple(pv),2.2)+puff(f,t0+20,22,(TP[0]-9,TP[1]-1,tz+1),6.5,.5); flk(f,(0,184,6),(-2.5,197,5)); return r
    def cam(s,f): z=gh(-2,184); return ck(f,[(1068,(-3.4,202.5,z+3.2),(1.6,181,z+7.4),58),(1084,(-3.2,205.0,z+3.0),(.4,181,z+7.0),58),(1107,(-3.0,207.5,z+3.3),(-1.4,183,z+5.0),58)],hand=1.6,shake=.002+hit(f,1078,.010,4)+hit(f,1099,.022,6))
def walkloop(name,t): P,D,sec=gait(name); u=(t/sec)%1; i=int(u*96); return mix(P[i%96],P[(i+1)%96],u*96-i),D,sec
# ================================================================ the river froze with the fish still jumping
WZ=gh(0,240)-1.55; RVM=bpy.data.materials.new('river'); RVM.use_nodes=True; nt=RVM.node_tree; b=nt.nodes['Principled BSDF']; g=node(nt,'ShaderNodeNewGeometry'); sx=node(nt,'ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Position'],sx.inputs[0]); nz=node(nt,'ShaderNodeTexNoise',i_Scale=.35,i_Detail=6); nt.links.new(g.outputs['Position'],nz.inputs['Vector']); FRI=node(nt,'ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); nt.links.new(M2(nt,'ADD',sx.outputs[0],M2(nt,'MULTIPLY_ADD',nz.outputs[0],7,-3.5)),FRI.inputs[0]); FRI.inputs[1].default_value,FRI.inputs[2].default_value,FRI.inputs[3].default_value,FRI.inputs[4].default_value=0,.8,1,0
vc=node(nt,'ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE',i_Scale=.42); nt.links.new(g.outputs['Position'],vc.inputs['Vector']); crk=ramp2(nt,vc.outputs['Distance'],.05,.0); n3=node(nt,'ShaderNodeTexNoise',i_Scale=1.1,i_Detail=8); nt.links.new(g.outputs['Position'],n3.inputs['Vector']); icec=mixc(nt,crk,mixc(nt,ramp2(nt,n3.outputs[0],.42,.62),srgb('#5f9cc8'),srgb('#e4f1fb')),srgb('#ffffff')); nt.links.new(mixc(nt,FRI.outputs[0],srgb('#0b2a3a'),icec),b.inputs['Base Color']); q=node(nt,'ShaderNodeMix'); nt.links.new(FRI.outputs[0],q.inputs[0]); q.inputs[2].default_value=.06; q.inputs[3].default_value=.30; nt.links.new(q.outputs[0],b.inputs['Roughness'])
wv=node(nt,'ShaderNodeTexNoise',noise_dimensions='4D',i_Scale=.55,i_Detail=5); mp=node(nt,'ShaderNodeMapping'); nt.links.new(g.outputs['Position'],mp.inputs[0]); nt.links.new(mp.outputs[0],wv.inputs['Vector']); WAVT=(mp,wv); hh=node(nt,'ShaderNodeMix'); nt.links.new(FRI.outputs[0],hh.inputs[0]); nt.links.new(wv.outputs[0],hh.inputs[2]); nt.links.new(M2(nt,'MULTIPLY',n3.outputs[0],.35),hh.inputs[3]); bp=node(nt,'ShaderNodeBump',i_Strength=.9,i_Distance=.9); nt.links.new(hh.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal']); b.inputs['Coat Weight'].default_value=.4
X,Y=np.meshgrid(np.linspace(-120,120,60),np.linspace(RIV[0]-3,RIV[1]+3,12),indexing='ij'); grid('river',X,Y,0*X+WZ,RVM)
# a small bridge
b=B(); R.seed(8); bz=gh(0,240)+.05
for i in range(26): y=246.5+i*1.16; b.box((R.uniform(-.06,.06),y,bz+.95*math.sin(math.pi*(i+.5)/26)),(5.0,1.02,.26),TIML,(0,R.uniform(-.02,.02),R.uniform(-.02,.02)))
for sx_ in(-1,1):
    for i in range(7): y=247+i*4.75; zz=bz+.95*math.sin(math.pi*min(1,(i*4.08+.5)/26)); b.box((sx_*2.35,y,zz+.6),(.34,.34,4.4),TIMB); b.blob((sx_*2.35,y,zz+2.85),(.30,.30,.16),SNOWM,2,.3)
    for i in range(6): y=249.4+i*4.75; b.box((sx_*2.35,y,bz+2.35+.95*math.sin(math.pi*(i+.5)/6)),(.20,4.8,.22),TIML)
put(b.obj('bridge'),(0,0,0)); BRZ=lambda y:max(gh(0,y),bz+.13+.95*math.sin(math.pi*clamp((y-246.0)/30.2))) if 246<y<276.2 else gh(0,y)
FISHM=mat('fish','#ff7a1f',.3)[0]; FISH2=mat('fish2','#fff2dc',.4)[0]; b=B(); b.box((0,0,0),(1.5,.55,.80),FISHM); b.box((.55,0,0),(.5,.50,.62),FISHM); b.box((-.95,0,0),(.62,.16,.95),FISHM,(0,0,0)); b.box((0,0,.52),(.62,.14,.36),FISHM); b.box((.15,0,0),(.26,.57,.82),FISH2); [b.box((.55,sy*.28,.10),(.24,.05,.26),FISH2) for sy in(-1,1)]; [b.box((.60,sy*.30,.10),(.12,.05,.15),mat('fe','#111111',.3)[0]) for sy in(-1,1)]; FME=b.obj('fish'); FZL=[]
ICEC=mat('icecol','#bfe0ff',.10,Transmission_Weight=.55,IOR=1.31)[0]; R.seed(14); b=B(); [b.cone((math.cos(a)*r_,math.sin(a)*r_,0),.30-.10*r_,h_,ICEC,7,r2=.05,ax=mu.Euler((-math.sin(a)*r_*.5,math.cos(a)*r_*.5,0)).to_matrix().to_4x4()) for a,r_,h_ in [(R.uniform(0,6.28),R.uniform(0,.9),R.uniform(.9,2.7)) for _ in range(20)]]; [b.blob((R.uniform(-1.1,1.1),R.uniform(-1.1,1.1),R.uniform(1,2.6)),(.10,.10,.10),ICEC,2,.2) for _ in range(14)]; ICM=b.obj('splash')
FI=[]; R.seed(19)
for i in range(11): x_=-19+i*4.1+R.uniform(-.8,.8); y_=R.uniform(252.5,269.5); y_=y_+6 if abs(x_)<4 and y_<262 else y_; o=put(FME,(0,0,0))[0]; FI.append(dict(o=o,s=put(ICM,(0,0,0))[0],x=x_,y=y_,h=R.uniform(3.0,5.2),v=R.uniform(.9,1.15),k=R.uniform(.95,1.4),ph=R.uniform(-.12,.30),dr=1))
HIDE+=[q['o'] for q in FI]+[q['s'] for q in FI]
def fish(f,front):                                                                # each jumps in an arc and stops in the middle of the air when the ice comes
    for i,q in enumerate(FI):
        tf=front(q['x']); T_=26.0; pk=(f if f<tf else tf)-tf+T_*(.42+q['ph']); u=clamp(pk/T_); z=WZ+q['h']*4*u*(1-u); x_=q['x']+3.2*(u-.42); an=math.atan2(q['h']*4*(1-2*u),3.2); fr=f>=tf; wig=.30*math.sin(f*1.3+i) if not fr else 0; place4(q['o'],fr_(rz(wig)@ry(-an*.9),(x_,q['y'],z))@np.diag([q['k']]*3+[1.]),0<u<1); g=ramp(f,tf-1,tf+4); place4(q['s'],fr_(rz(i),(x_,q['y'],WZ-.1))@np.diag([q['k'],q['k'],max(.02,g)*(z-WZ+.35)/2.2,1.]),g>.02)
W2=Walk([(1100/30,(0,249,0)),(1180/30,(0,249+4.6*80/30,0))],'walk',soft=0)
@shot(1107,1174)
class R4:
    fr=staticmethod(lambda x:1112+(x+22)*1.02)
    def act(s,f):
        r=light('storm'); fx=(f-1112)/1.02-22 if f>1112 else -40; FRI.inputs[1].default_value,FRI.inputs[2].default_value=fx-.6,fx+.6; WAVT[0].inputs['Location'].default_value=(-f/30*3.0,0,0); WAVT[1].inputs['W'].default_value=f/30*.8; fish(f,s.fr); p,l,y=walkpose(W2,f,6,.8); l[2]=BRZ(l[1])-.02; st=ramp(f,1132,1137); p=mix(p,lean(breath(f),-8),st) if f>1132 else p; q=W2.at(min(f,1135)/30)[1]; l=A([q[0],q[1],BRZ(q[1])-.02]); p=arm(p,'L',(.18,-.84,-.12)); p=lookat(p,l,y,(clamp((fx+4)/20)*12-6,262,WZ+4),st); act(K,l,y,p,'worried__' if f<1133 else 'shock__'); carry(f,l,y,3000,wild=.8); r['vols']=[gust((0,258,WZ),.55,8)]; keylight((-24,240,26),(0,262,0),9000,'#8fb8ff',16); flk(f,(0,258,5),(0,282,8)); return r
    def cam(s,f): z=WZ; return ck(f,[(1107,(-12.5,283,z+10.5),(-9,258,z+1.5),58),(1130,(-10.5,281,z+7.6),(-5.0,257,z+2.8),56),(1174,(-8.5,277,z+5.6),(-1.2,254,z+3.8),52)],hand=1.4,shake=.0015)
# ================================================================ forty pairs of feet
FP=Patch(-11,11,302,350,.115,SNOWG); R.seed(77)
for i in range(24):
    lane=(i%12-5.5)*1.86+R.uniform(-.14,.14); y=299+R.uniform(0,2.0)+(0 if i<12 else 26); k=0; ml=R.uniform(.92,1.08); y1=325+R.uniform(-2,2) if i<12 else 352
    while y<y1: FP.marks.append((-1,lane+(.40 if k%2 else -.40)+.22*math.sin(y*.12+i),y,.30*ml,.47*ml,.34+.10*R.random(),math.pi+R.uniform(-.12,.12))); y+=1.62*ml; k+=1
HIDE.append(FP.o)
KF=(0.0,304.6)
def stand_l(x,y,d=.10): return A([x,y,gh(x,y)-d])
@shot(1174,1203)
class R5a:
    def act(s,f):
        r=light('storm'); L_=stand_l(*KF); FP.set(f); dn=ramp(f,1181,1190); p=lean(breath(f),5+4*dn); p=arm(p,'L',lerp((.18,-.84,-.12),(.10,-.72,-.62),dn)); p=head(p,0,15*dn); act(K,L_,math.pi,p,'worried__' if f<1182 else 'shock__d'); carry(f,L_,math.pi,1500,wild=.7); flk(f,(0,308,5),(0,314,4)); r['vols']=[gust(L_,.6)]; return r
    def cam(s,f): z=gh(*KF); return ck(f,[(1174,(1.5,315.2,z+3.6),(.1,304,z+4.3),48),(1203,(1.0,312.6,z+2.6),(.1,304,z+3.9),48)],hand=1.6)
@shot(1203,1266)
class R5b:
    def act(s,f):
        r=light('storm'); L_=stand_l(*KF); FP.set(f); p=lean(breath(f),4); p=arm(p,'L',(.10,-.86,-.05)); act(K,L_,math.pi,head(p,8*math.sin(f*.09),14),'shock__d'); carry(f,L_,math.pi,3600,wild=.6); keylight((-17,330,7),(0,328,0),5200,'#8db6ff',12); flk(f,(0,316,9),(0,304,12),.7); r['focus']=16; r['haze']['d']=170; return r
    def cam(s,f): z=gh(*KF); return ck(f,[(1203,(2.2,302.2,z+5.6),(.2,310,z+.6),54),(1232,(1.6,300.6,z+12.5),(.2,317,z),56),(1266,(.6,296.5,z+19.5),(.1,317.5,z),58)],hand=1.2)
@shot(1266,1323)
class R5c:
    def act(s,f):
        r=light('storm'); L_=stand_l(*KF); FP.set(f); p=lean(breath(f),-2); p=arm(p,'L',(.16,-.90,.20)); act(K,L_,math.pi,p,'shock__'); carry(f,L_,math.pi,3200,wild=.6); keylight((15,322,6),(0,326,0),3000,'#8db6ff',10); W_=A([4,272,gh(4,272)]); WI.pose(f,HUNCH,W_,math.pi,(0,306,5),3.2,wind=.8); flk(f,(0,318,6),(0,336,3)); r['vols']=[gust((0,300,L_[2]),.7,12)]; r['focus']=16; r['haze']['d']=150; return r
    def cam(s,f): z=gh(0,330); return ck(f,[(1266,(1.0,318.0,z+2.0),(.2,304,z+4.0),54),(1323,(-1.8,343.0,z+2.6),(.4,304,z+8.0),54)],hand=1.4)
# ================================================================ that's when he stopped
W3=Walk([(1310/30,(0,352,0)),(1334/30,(0,355.6,0))],'walk',soft=.0); PB=Patch(-9,9,344,392,.11,SNOWG); PB.marks=steps_of(K,W3,1310,1334,.34); HIDE.append(PB.o); KS=(0.0,355.6)
@shot(1323,1374)
class R6:
    def act(s,f):
        r=light('storm'); stop=1335; PB.set(f); a=ramp(f,stop,stop+4); p,l,y=walkpose(W3,min(f,1334),8,.8); L_=stand_l(l[0],l[1]); p=mix(p,lean(arm(breath(f),'L',(.18,-.84,-.12)),-3),a); tw=ramp(f,1350,1366); p=head(p,62*tw,-4*tw); p=lean(p,0,0,14*tw); act(K,L_,math.pi,p,'worried__' if f<stop else 'shock__' if f<1346 else 'shock__l' if f<1362 else 'nervous__'); carry(f,L_,math.pi,2200,wild=.7*(1-a)+.25); d=min(f,stop)-1323; W_=A([3.2,KS[1]-20+(d-12)*.42,0]); W_[2]=gh(*W_[:2]); WI.pose(f,stride(min(f,stop)*.13+.6*ramp(f,stop,stop+8)*0),W_,math.pi,(0,KS[1]+4,3),3.2,wind=.6); flk(f,(0,360,6),(0,368,4)); r['vols']=[gust(L_,.7,10)]+puff(f,stop,18,(W_[0]-1,W_[1]+4,W_[2]),5,.4); return r
    def cam(s,f): z=gh(*KS); return ck(f,[(1323,(1.4,KS[1]+9.4,z+3.2),(.6,KS[1],z+5.0),52),(1374,(.9,KS[1]+7.6,z+3.9),(.6,KS[1],z+5.0),52)],hand=1.4,shake=.0015+hit(f,1335,.016,6))
@shot(1374,1476)
class R7:
    def act(s,f):
        r=light('storm','dark',.35*ramp(f,1400,1470)); PB.set(f); L_=stand_l(*KS); yw=0.0; p=lean(breath(f),-7*ramp(f,1384,1410)); p=arm(p,'R',(.16,-.88,.10+.10*ramp(f,1384,1410))); p=lookat(p,L_,0,(0,KS[1]-12,L_[2]+16)); act(K,L_,0,p,'shock__'); fl=1-.35*ramp(f,1440,1474)*(.6+.4*math.sin(f*1.7)); H=carry(f,L_,0,3600,fl,.4,'R'); z=L_[2]; u=ramp(f,1376,1428); hd=lerp((1.5,KS[1]-26,z+36),(.2,KS[1]-10.8,z+13.6),u); hd=hd+A([0,1.6,-.7])*ramp(f,1428,1476); ps,lc=facepose(hd,math.pi,back=lerp(5.0,9.5,u),up=1.6,k=3.3); WI.pose(f,ps,lc,math.pi,(0,KS[1]+3,z+5),3.3,mouth=.42*ramp(f,1440,1470),roll=.08*math.sin(f*.05),wind=.5); keylight((-9,KS[1]+6,z+4),tuple(hd),900,'#7fb0ff',9); flk(f,(0,KS[1]-4,9),(0,KS[1]+11,2),.9-.4*u); r['focus']=14; r['haze']['d']=190; r['vols']=puff(f,1456,22,(0,KS[1]-7,z+8),3.4,.35) ; return r
    def cam(s,f): z=gh(*KS); return ck(f,[(1374,(1.2,KS[1]+10.5,z+1.7),(.4,KS[1]-10,z+12.0),62),(1428,(.5,KS[1]+9.5,z+1.4),(.2,KS[1]-10,z+11.4),62),(1476,(.2,KS[1]+8.0,z+1.6),(.1,KS[1]-10,z+12.0),62)],shake=.0015+.002*ramp(f,1400,1476))
@shot(1476,1542)
class R8:
    def act(s,f):
        w=ramp(f,1486,1500); r=light('storm','dark',.35+.65*w); PB.set(f); L_=stand_l(*KS); g=ramp(f,1480,1486); p=lean(breath(f),-6-3*g); p=arm(p,'R',(.10,-.90,.12)); p=lookat(lookat(p,L_,0,(0,KS[1]-10,L_[2]+9)),L_,0,(-.6,KS[1]-3,L_[2]+3.4),ramp(f,1478,1487)); act(K,L_,0,p,'shock__d' if f<1500 else 'shock__'); fl=keyf(f,[(1476,.65),(1481,.45),(1484,.8),(1488,.25),(1491,.45),(1496,.05),(1499,0)],'l'); lantern(tuple(grip(K,'R')),0,(-.42*g*math.exp(-max(0,f-1486)/16)*math.cos((f-1486)*.35),.10*g*math.sin(f*.5)),float(fl)*flick(f),1500,(.3,-1.0,.1)); c=K.hand('R'); keylight((5,KS[1]+5,L_[2]+8),(0,KS[1],L_[2]+4),300,'#7aa8ff',5); keylight((-5,KS[1]-7,L_[2]+6),(0,KS[1],L_[2]+4),70*ramp(f,1494,1506),'#9fc0ff',3,KEY2); r['vols']=[dict(kind='column',c=(c[0],c[1],c[2]-1.0),H=3.0,r=.36,wind=(.5,.8),lo=(c[0]-.9,c[1]-.8,c[2]-1.0),hi=(c[0]+1.6,c[1]+1.9,c[2]+2.2),t=f/30,move=(0,0,-1.4),scale=.8,amount=.9*ramp(f,1496,1502)*(1-ramp(f,1525,1541)),k=1.3,steps=18,lit=(.10,.13,.19),shade=(.03,.045,.08))] if f>1495 else []; SN.set((0,KS[1],4),wind_off(f)[0]+A([0,14.0,0])*max(0,min(f,1500)-1480)/30,A([0,16.,-2]) if 1480<f<1500 else (0,-3,-4),(-2.2,KS[1]-9,L_[2]+3),amount=.6); return r
    def cam(s,f): z=gh(*KS); return ck(f,[(1476,(-2.6,KS[1]-8.2,z+2.9),(-.7,KS[1]-1,z+3.6),44),(1500,(-2.2,KS[1]-7.6,z+3.1),(-.55,KS[1]-1,z+3.7),44),(1542,(-1.7,KS[1]-7.0,z+3.8),(-.2,KS[1]-1,z+4.2),44)],shake=.003*(ramp(f,1480,1486)-ramp(f,1498,1506)))
# ================================================================ only it wasn't the ground
SBIT=[(R.uniform(-3.4,3.4),R.uniform(-3.2,2.2),R.uniform(.05,.14),R.uniform(0,6.28),R.uniform(.6,1.4)) for _ in range(70)]; b=B(); b.blob((0,0,0),(1,1,.8),SNOWM,2,.5); CLM=b.obj('clump'); SBO=[put(CLM,(0,0,0))[0] for _ in SBIT]; HIDE+=SBO
def hops(f,c,z,on=1.0,sp=1.0):                                                    # crumbs of snow that jump when the ground shakes
    for o,(x,y,s_,ph,v) in zip(SBO,SBIT): q=(f*.105*v+ph)%1; place4(o,fr_(rx(q*3)@rz(ph),(c[0]+x*sp,c[1]+y*sp,z+s_*.5+on*1.1*v*4*q*(1-q)))@np.diag([s_]*3+[1.]))
def shiver(f,a=1.0): return A([math.sin(f*1.22),math.sin(f*1.03+1),math.sin(f*1.37+2)])*.030*a
@shot(1542,1604)
class R9:
    def act(s,f):
        r=light('dark'); PB.set(f); q=shiver(f,1.2); L_=stand_l(*KS)+q; sh=.03*math.sin(f*1.3); p=lean(breath(f),-3,3*sh*20*.3); p=arm(arm(p,'L',(.55,-.35,-.75)),'R',(.42,-.55,-.55)); lk=ramp(f,1552,1560)-ramp(f,1564,1572); lk2=ramp(f,1584,1592); p=head(p,48*lk-36*(ramp(f,1566,1574)-ramp(f,1578,1584)),30*lk2); act(K,L_,0,p,'shock__' if f<1556 else 'worried__l' if f<1566 else 'worried__r' if f<1582 else 'shock__d'); lantern(tuple(K.hand('R')),0,(.10*math.sin(f*1.1),.10*math.sin(f*.9)),0); keylight((6,KS[1]+4,L_[2]+9),(0,KS[1],L_[2]+3),420,'#86b0ff',4); keylight((-4,KS[1]-8,L_[2]+4),(0,KS[1],L_[2]+4),85,'#9fc0ff',3,KEY2); hops(f,KS,L_[2]+.14,ramp(f,1572,1582)); SN.set((0,KS[1],4),A([0,-1,-3.])*f/30,(0,-1,-3),(0,KS[1]-9,L_[2]+3),amount=.35); return r
    def cam(s,f): z=gh(*KS); return ck(f,[(1542,(.6,KS[1]-9.6,z+4.6),(0,KS[1],z+4.3),46),(1580,(.3,KS[1]-8.8,z+4.0),(0,KS[1],z+3.7),46),(1604,(.2,KS[1]-8.4,z+3.0),(0,KS[1],z+2.6),48)],shake=.004*ramp(f,1570,1582))
# his hand lies in the snow, palm up, and Klerk stands in it
LANL.data.color=srgb('#ffc890')[:3]; HK=3.4; HSZ=1.55; HP=A([0.0,P0[1]+2.0,0]); HP[2]=gh(HP[0],HP[1])
def handpose(f,lift=0.0,shake=1.0,curl=(.30,.26,.24,.28,.30)):                    # places his left hand so that the middle of the palm is HP + lift
    j=shiver(f,2.4*shake); R1=ry(.05); z_=nrm(A([-.12,1.0,.10])); y_=nrm(A([0,-.10,1.])); hs=HS*HK*HSZ; w=HP+A([0,0,lift-.10*hs-.15])-z_*1.9*hs+j; cv=[c+.022*shake*math.sin(f*1.12+i*.9) for i,c in enumerate(curl)]; return dict(w=w,z=z_,y=y_,curl=cv,spread=1.15,size=HSZ,el=w+A([10,-10,4]))
def winter_scared(f,look,soft=0.0,head=(1.5,None,17.0),shake=1.0,lift=0.0,roll=.12,mouth=0.0,gaze=(0,0),curl=(.30,.26,.24,.28,.30),k=HK):
    hd=A([head[0],HP[1]-17.5 if head[1] is None else head[1],HP[2]+head[2]]); ps,lc=facepose(hd,math.pi,back=6.6,up=1.9,k=k,R_=H_((-1.6,-6.8,7.4),(.80,-.20,.55),(0,.9,.2),'relax',(-7,-1,3))); q=WI.pose(f,ps,lc,math.pi,look,k,soft,mouth,gaze,roll,1.0,shake*.75,.4,worldhand=dict(L=handpose(f,lift,shake,curl))); return q
def in_palm(f,yaw=math.pi,dx=0.0): hs=HS*HK*HSZ; J=WI.GI.J['L']; return A([J['palm'][0]+dx,J['palm'][1],J['palm'][2]+.16*hs])
@shot(1604,1673)
class R10:
    def act(s,f):
        w=ramp(f,1636,1668); r=light('dark','moonlit',.30*w); winter_scared(f,(0,HP[1]+30,HP[2]+10),shake=.5,lift=.55); K_=in_palm(f); PB.set(f,[]); p=lean(breath(f),5); p=arm(arm(p,'L',(.5,-.35,-.78)),'R',(.35,-.45,-.7)); p=head(p,14*math.sin(f*.12),8+6*w); act(K,K_,1.45,p,'shock__d'); lantern(tuple(K.hand('R')),0,(.10*math.sin(f*1.1),.10*math.sin(f*.9)),0); keylight((-9,K_[1]+5,K_[2]+11),tuple(K_+A([0,0,1])),900+1500*w,'#a9c8ff',4); keylight((9,K_[1]-3,K_[2]+8),tuple(K_),120+300*w,'#9fc0ff',4,KEY2); hops(f,K_,K_[2]+.02,1-.5*w,1.0-.25*w); SN.set((0,HP[1],4),A([0,-1,-3.])*f/30,(0,-1,-3),(0,HP[1]-9,3),amount=.35); return r
    def cam(s,f): z=HP[2]; y=HP[1]; return ck(f,[(1604,(9.6,y-.8,z+5.2),(0,y,z+5.4),42),(1640,(10.0,y+.6,z+6.4),(0,y,z+4.6),44),(1673,(10.0,y+3.4,z+10.4),(0,y+.6,z+2.8),48)],shake=.003)
@shot(1673,1720)
class R11:
    def act(s,f):
        w=ramp(f,1670,1690); r=light('dark','moonlit',.30+.70*w); winter_scared(f,(0,HP[1]+30,HP[2]+8),shake=.5,lift=.55+.9*ramp(f,1674,1690)); K_=in_palm(f); PB.set(f,[]); p=lean(breath(f),-5); p=arm(arm(p,'L',(.6,-.25,-.6)),'R',(.6,-.25,-.6)); p=head(p,30*math.sin((f-1673)*.10),12); act(K,K_,1.45,p,'shock__d' if f<1696 else 'shock__'); lantern(tuple(K.hand('R')),0,(.1,.1),0); keylight((-14,HP[1]+8,HP[2]+22),tuple(HP),9000,'#b4ceff',9); hops(f,K_,K_[2],.6,1.2); r['vols']=puff(f,1673,22,(0,HP[1],HP[2]),6.0,.30); flk(f,(0,HP[1],8),(2,HP[1]+18,14),.5); r['focus']=16; return r
    def cam(s,f): z=HP[2]; y=HP[1]; return ck(f,[(1673,(10.0,y+4.0,z+10.4),(0,y+.6,z+1.8),48),(1696,(10.5,y+12,z+20),(0,y+.8,z+1.0),50),(1720,(9.5,y+17,z+21),(.2,y-1.5,z+4.0),54)],shake=.003*(1-ramp(f,1690,1720)))
@shot(1720,1778)
class R12:
    def act(s,f):
        r=light('moonlit'); lk=math.sin((f-1720)*.13); winter_scared(f,(9*lk,HP[1]+26,HP[2]+8+4*math.sin(f*.09)),soft=.0,head=(1.0,HP[1]-15,16.0),shake=1.25,lift=1.45,roll=.14*lk); K_=in_palm(f); PB.set(f,[]); p=lean(breath(f),-6); p=lookat(p,K_,0,(1,HP[1]-15,HP[2]+17)); p=arm(arm(p,'L',(.35,-.3,-.9)),'R',(.35,-.3,-.9)); act(K,K_,0,p,'worried__u'); lantern(tuple(K.hand('R')),0,(.1,.05),0); flk(f,(0,HP[1],10),(0,HP[1]+13,6),.6); r['focus']=16; r['haze']['d']=300; return r
    def cam(s,f): z=HP[2]; y=HP[1]; return ck(f,[(1720,(3.4,y+19.5,z+12.5),(.6,y-10,z+11.5),52),(1778,(2.0,y+17.0,z+12.5),(.7,y-10,z+12.3),52)],shake=.0022)
FTEAR=put((lambda b:(b.blob((0,0,0),(.8,.8,1.1),ICE,2,.1),b.obj('icetear'))[1])(B()),(0,0,0))[0]; HIDE.append(FTEAR)
@shot(1778,1829)
class R13:
    def act(s,f):
        r=light('moonlit'); winter_scared(f,(-6+12*ramp(f,1784,1794)-6*ramp(f,1800,1812),HP[1]+26,HP[2]+10),soft=.22*ramp(f,1784,1812),head=(1.0,HP[1]-15,16.0-1.2*ramp(f,1784,1800)),shake=1.1,lift=1.45,roll=.16*ramp(f,1784,1806)); MH=WI.GI.MH; u=clamp((f-1796)/30); e=(MH@A([.40,-1.02,.10-.95*u*u,1]))[:3]; place4(FTEAR,fr_(I3*.42*min(1,(f-1795)/5+.01),e),f>=1796); flk(f,(0,HP[1]-4,12),(0,HP[1]+4,12),.5); r['focus']=16; r['haze']['d']=300; return r
    def cam(s,f): z=HP[2]; y=HP[1]; return ck(f,[(1778,(.8,y+7.0,z+13.0),(1.0,y-15,z+16.0),56),(1829,(1.2,y+.5,z+14.4),(1.1,y-15,z+15.6),56)],shake=.0022)
# ================================================================ so I ... nobody should have to walk home alone
def kl_front(f,ex,talk=True,**k):
    winter_scared(f,(0,HP[1]+2,HP[2]+5),soft=.22,head=(1.0,HP[1]-15,15.0),shake=k.get('sh',.55),lift=1.45,roll=.12); return in_palm(f)
@shot(1829,1838)
class R14:
    def act(s,f): r=light('moonlit'); K_=kl_front(f,None); PB.set(f,[]); p=head(lean(breath(f),-2),0,-4); act(K,K_,0,p,say(f,'neutralTalk','u')); keylight((3.5,K_[1]-8,K_[2]+7),tuple(K_+A([0,0,4])),330,'#b8d0ff',4); flk(f,(0,HP[1],6),(0,HP[1]-9,6),.6); return r
    def cam(s,f): K_=HP+A([0,0,2.2]); return ck(f,[(1829,(.5,K_[1]-8.6,K_[2]+5.0),(0,K_[1],K_[2]+4.7),42),(1838,(.4,K_[1]-7.9,K_[2]+5.0),(0,K_[1],K_[2]+4.7),42)])
@shot(1880,1952)
class R15:
    def act(s,f): r=light('moonlit'); K_=kl_front(f,None,sh=.55-.2*ramp(f,1920,1950)); PB.set(f,[]); g=ramp(f,1902,1914); p=lean(breath(f),-4+6*g); p=arm(p,'R',lerp((.12,-.2,-1),(.10,-.82,-.10),g)); p=arm(p,'L',(.14,-.15,-1)); p=lookat(p,K_,0,(1,HP[1]-15,HP[2]+14),.75); act(K,K_,0,p,say(f,'neutralTalk' if f<1900 else 'worried','u')); keylight((3.5,K_[1]-8,K_[2]+7),tuple(K_+A([0,0,4])),380,'#c4d6ff',4); keylight((-5,K_[1]+6,K_[2]+7),tuple(K_+A([0,0,4])),420,'#7fb0ff',3,KEY2); flk(f,(0,HP[1],6),(0,HP[1]-9,6),.6); return r
    def cam(s,f): K_=HP+A([0,0,2.2]); return ck(f,[(1880,(1.2,K_[1]-10.2,K_[2]+4.6),(0,K_[1],K_[2]+4.2),44),(1952,(.5,K_[1]-7.0,K_[2]+5.0),(-.05,K_[1],K_[2]+4.6),42)])
# he climbs down and takes one finger of the other hand
HT=A([-1.0,P0[1]-2.0,0]); HT[2]=gh(HT[0],HT[1])
def touch(f,shake,soft,head=(3.5,-11.5,15.5),look=None,k=3.2,gaze=(0,0),roll=.12,touchp=None,w=1.0):   # the tip of his finger in Klerk's hand
    tp=touchp if touchp is not None else HT+A([.95,-1.95,3.35]); j=shiver(f,1.6*shake); hd=HT+A(head); ps,lc=facepose(hd,math.pi,back=6.8,up=1.8,k=k); m=tp+j; WI.pose(f,ps,lc,math.pi,look if look is not None else HT+A([0,0,4.5]),k,soft,0,gaze,roll,.8,shake*.5,.3,tips=m,side='L',finger=1,worldhand=dict(L=dict(w=m+A([1.8,-7,5]),z=nrm(A([-.10,.86,-.42])),y=nrm(A([-.15,-.40,-.9])),curl=(.35,.10,.40,.55,.35),spread=.9,size=.95,el=m+A([14,-12,2])))); return m
def reachtip(f,w,tp,face,extra=None,yaw=0.0):
    p=lean(breath(f,1,.5),7*w); p=arm(p,'R',(.12,-.12,-1)); q,_=K.reach(p,'L',tp+A([-.10,.42,-.05]),HT,yaw); p=mix(p,q,w); p=extra(p) if extra else p; act(K,HT,yaw,p,face); return K.hand('L')
@shot(1952,2019)
class R16:
    def act(s,f):
        r=light('moonlit'); PB.set(f,[]); w=ramp(f,1953,1964); g=ramp(f,1966,1990); m=touch(f,1.0-.9*ramp(f,1966,1988),.22); c=reachtip(f,w,m,'worried__' if f<1966 else 'neutralTalk__' if f<1996 else 'happyArcs__'); keylight((-6,HT[1]-4,HT[2]+8),tuple(HT+A([0,-1,3])),420,'#9cbcff',4); KEY2.data.type=='AREA'; LANL.hide_render=False; LANL.location=tuple(c+A([-.55,-.35,.65])); LANL.data.energy=420*g*(1+.06*math.sin(f*.3)); flk(f,(0,HT[1],5),(-5,HT[1]-3,4),.7); r['vols']=[dict(kind='puff',c=tuple(c+A([0,0,.3])),r=(1.6+1.5*g,)*3,lo=tuple(c-3.4),hi=tuple(c+3.6),t=f/30,move=(0,0,-.5),scale=1.2,amount=.16*g,soft=1.2,rag=2.2,k=.26,steps=20,lit=(1.5,.85,.42),shade=(.9,.45,.20))]; r['focus']=7; return r
    def cam(s,f): z=HT[2]; return ck(f,[(1952,(-7.9,HT[1]-5.4,z+4.4),(-.3,HT[1]-.95,z+3.9),46),(1972,(-7.2,HT[1]-5.4,z+4.2),(-.1,HT[1]-1.1,z+3.8),44),(2019,(-6.4,HT[1]-5.6,z+4.5),(-.1,HT[1]-1.0,z+4.2),44)],shake=.0012*(1-ramp(f,1966,1976)))
@shot(2019,2075)
class R17:
    def act(s,f):
        w=ramp(f,2022,2050); r=light('moonlit','calm',w); PB.set(f,[]); m=touch(f,.0,.22,head=(3.5,-12.5,17)); c=reachtip(f,1.0,m,'shock__u' if f>2030 else 'happyArcs__',lambda p:head(p,14,-24*ramp(f,2026,2034))); LANL.hide_render=False; LANL.location=tuple(c+A([-.55,-.35,.65])); LANL.data.energy=600; flk(f,(0,HT[1],7),s.cam(f)[0],1.0,size=1.25); r['focus']=14; r['grade']['glow']=.6; return r
    def cam(s,f): z=HT[2]; u=(f-2019)/56; a=lerp(-1.15,-2.35,u*.55+.45*smooth(u)); d=lerp(13,22,smooth(u)); return cam_((HT[0]+1.0+d*math.cos(a+math.pi/2*0)*1.0 if False else HT[0]+1.2+d*math.sin(a),HT[1]-3-d*math.cos(a),z+lerp(5.0,3.2,u)),(HT[0]+lerp(.2,1.6,smooth(u)),HT[1]-lerp(1.8,4.5,smooth(u)),z+lerp(5.2,10.8,smooth(u))),60)
@shot(2075,2161)
class R18:
    def act(s,f):
        r=light('calm'); PB.set(f,[]); o_=ramp(f,2078,2104); bl=punch(f,2124,7); m=touch(f,.0,.22+.78*o_,head=(1.6,-11.5,16.0),look=lerp(HT+A([0,0,4.5]),HT+A([-.4,13,11.5]),ramp(f,2096,2122)),roll=.12*ramp(f,2100,2125),gaze=(0,-.30*ramp(f,2100,2122))); c=reachtip(f,1.0,m,'happyArcs__' if f>2112 else 'shock__',lambda p:lookat(p,HT,0,HT+A([1.6,-11.5,16.5]))); LANL.hide_render=False; LANL.location=tuple(c+A([-.55,-.35,.65])); LANL.data.energy=600; hd=WI.q['headp']; keylight(tuple(hd+A([-9,13,5])),tuple(hd),2400*o_,'#ffcf9e',7); keylight(tuple(hd+A([10,8,9])),tuple(hd),1300,'#a9c8ff',7,KEY2); flk(f,(0,HT[1]-3,10),s.cam(f)[0],.8,size=1.1); r['focus']=16; r['grade']['glow']=.6; return r
    def cam(s,f): z=HT[2]; return ck(f,[(2075,(-1.8,HT[1]+15.0,z+8.0),(1.2,HT[1]-11,z+14.8),54),(2105,(-.8,HT[1]+15.0,z+12.0),(1.6,HT[1]-11,z+14.8),54),(2161,(.2,HT[1]+12.4,z+12.6),(2.6,HT[1]-11,z+14.6),54)])
# ================================================================ over the river, through the trees
def longstring(): Y=np.r_[np.linspace(150,246,96),np.linspace(246.5,276,40),np.linspace(277,360,84)]; X=1.0+.9*np.sin(Y*.16)*np.where((Y>244)&(Y<279),.25,1); STR.set(np.stack([X,Y,[(BRZ(y) if 246<y<276.2 else gh(x,y))+.10 for x,y in zip(X,Y)]],1))
@shot(2718,2748)
class RD1:
    def act(s,f):
        r=light('dawn'); FRI.inputs[1].default_value,FRI.inputs[2].default_value=400,401; fish(2718+0*f,lambda x:-50) if False else fish(9999,lambda x:0); longstring(); flk(f,(0,262,6),s.cam(f)[0],.35,far=False); r['focus']=14; r['vols']=[dict(kind='wall',y=200,h=5,len=400,z0=WZ-1,lo=(-40,240,WZ-1),hi=(40,284,WZ+5),t=f/30,move=(.1,.3,-.03),scale=9,amount=.5,k=.03,steps=20,lit=(1.1,.9,.8),shade=(.55,.5,.6),sd=3)]; return r
    def cam(s,f): z=WZ; return ck(f,[(2718,(-1.2,294,z+9.0),(.6,268,z+2.2),60),(2748,(-.2,263,z+7.4),(.8,238,z+2.6),60)])
@shot(2748,2771)
class RD2:
    def act(s,f): r=light('dawn'); longstring(); flk(f,(0,205,6),s.cam(f)[0],.35,far=False); place4(LT,fr_(I3,(*TP,gh(*TP)-.3))); r['focus']=14; r['vols']=[dict(kind='wall',y=100,h=7,len=400,z0=-1,lo=(-40,150,-1),hi=(40,232,8),t=f/30,move=(.1,.3,-.03),scale=11,amount=.5,k=.022,steps=20,lit=(1.2,.92,.78),shade=(.55,.5,.6),sd=3)]; return r
    def cam(s,f): z=gh(1,215); return ck(f,[(2748,(-1.6,226,z+3.4),(1.0,206,z+1.8),60),(2771,(-1.2,190,z+3.0),(1.2,168,z+3.0),60)])
