# The little house at the end of the world, outside and inside. Pictures 2161-2717.
G['frost']=(-900,-800); G.setdefault('fur',9000); G['headtop']=1.42; G['flakeglow']=.22
# ==== world
src_=open(HERE+'/stills/winter_A.py',encoding='utf-8').read(); cut_=lambda a,b:src_[src_.index(a):src_.index(b)]; sc_=open(HERE+'/stills/winter_C.py',encoding='utf-8').read(); town_=open(HERE+'/scenes/winter_town.py',encoding='utf-8').read(); tcut=lambda a,b:town_[town_.index(a):town_.index(b,town_.index(a))]
exec(compile(cut_('FAST=',"s=2 if FAST else 1"),'g','exec')); _g0=ground_h; RX=500.0
EDGE=lambda x:24+3.2*np.sin(x*.11)+1.6*np.sin(x*.31+2)
def ground_h(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float); h=_g0(x,y)*.35+.5*(fbm(x*.06+5,y*.06,5,31)-.5)+.20*(fbm(x*.5,y*.5,3,37)-.5); r=np.maximum(np.abs(x)-9,0); h=h+1.2*np.clip(r/40,0,1)**1.5; f=np.exp(-((x/14)**4+(y/15)**4)); h=h*(1-.95*f); d=np.clip((y-EDGE(x))/5,0,1); h=h-46*d**1.2-1.0*np.clip((y-EDGE(x)+4)/4,0,1)**2; return np.where(x>300,0.0,h)
gh=lambda px,py: float(ground_h(np.array([float(px)]),np.array([float(py)]))[0])
exec(compile(open(HERE+'/scenes/winter_lib.py',encoding='utf-8').read(),'lib','exec')); exec(compile(part('# ---- Klerk: a mug','# ---- the town'),'mug','exec')); K.extra=[]; exec(compile(open(HERE+'/scenes/winter_cast.py',encoding='utf-8').read(),'cast','exec')); HIDE+=[MUG,COC,STRAW,FROZEN,CAPH,CAPL,CAPR,LAN,LANL]+[c[0] for c in CLUMP]
protos(); GP_=grandpa(); PEOPLE_+=[K,GP_]; WI=Winter(3.2); SN=Snow(3200,(44,44,26),(.020,.055)); SF=Snow(1600,(120,120,70),(.06,.16),8); STRG=Rope(200,.07,REDY,'string'); HIDE+=[SN.o,SF.o,STRG.o]
SNOWM,_n,_b=mat('snowm','#f2f6fc',.7); SNOWG=scan('snowhouse','snow_02',11,'#e4edf8',1.0,.6,.35,snow=0,dirt=0,rv=None)
X,Y=np.meshgrid(np.linspace(-110,110,230),np.r_[np.linspace(-150,12,170),np.linspace(12.6,40,64)],indexing='ij'); grid('ground',X,Y,ground_h(X,Y),SNOWG)
# ---- the night around it
exec(compile(sc_[sc_.index('# night: a cold moon'):sc_.index('cam=bpy.data.cameras.new')],'night','exec')); NT_=sc.world.node_tree; RAMP=[n for n in NT_.nodes if n.bl_idname=='ShaderNodeValToRGB'][0]; RIDX=sorted(range(3),key=lambda i:RAMP.color_ramp.elements[i].position); BGN=[n for n in NT_.nodes if n.bl_idname=='ShaderNodeBackground'][0]; STN=[n for n in NT_.nodes if n.bl_idname=='ShaderNodeMath' and n.operation=='MULTIPLY' and abs(n.inputs[1].default_value-3.0)<1e-6 and not n.inputs[1].links]
MOON=[o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='SUN'][0]; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='AREA' and o not in(KEY_,KEY2)]
MM=bpy.data.materials.new('moon'); MM.use_nodes=True; nt=MM.node_tree; b=nt.nodes['Principled BSDF']; g=node(nt,'ShaderNodeNewGeometry'); nz=node(nt,'ShaderNodeTexNoise',i_Scale=.018,i_Detail=9); nt.links.new(g.outputs['Position'],nz.inputs['Vector']); nt.links.new(mixc(nt,ramp2(nt,nz.outputs[0],.40,.62),srgb('#8fa9cf'),srgb('#fff6e2')),b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.5; b.inputs['Base Color'].default_value=(0,0,0,1); b=B(); b.blob((0,0,0),(1,1,1),MM,5,0); MOONB=mk(b,'moonball'); MOONB.scale=(96,)*3; MOONB.location=(70,1300,250); MOONB.visible_diffuse=False
LV=dict(calm=dict(sky=[(.10,.20,.38),(.034,.080,.19),(.008,.020,.062)],stars=3.0,bg=1.7,moon=2.4,mc='#a9c8ff',md=(-.55,.45,-.62),ma=.8,haze=(.055,.105,.20),hd=520,exp=.95),
 crying=dict(sky=[(.13,.19,.29),(.07,.11,.19),(.03,.05,.10)],stars=0,bg=1.5,moon=1.0,mc='#a9c4ff',md=(-.55,.45,-.62),ma=5,haze=(.11,.165,.26),hd=190,exp=.95),
 predawn=dict(sky=[(.62,.42,.36),(.20,.24,.40),(.05,.10,.25)],stars=.6,bg=1.3,moon=2.0,mc='#ffc9a0',md=(-.30,.70,-.40),ma=2,haze=(.30,.27,.33),hd=420,exp=.75),
 room=dict(sky=[(.10,.20,.38),(.034,.080,.19),(.008,.020,.062)],stars=1.0,bg=1.2,moon=0,mc='#a9c8ff',md=(-.55,.45,-.62),ma=1,haze=(.30,.17,.09),hd=900,exp=1.0))
exec(compile((lambda t:t[t.index('def light(a,b=None'):t.index('def wind_off')])(open(HERE+'/scenes/winter_road.py',encoding='utf-8').read()),'light','exec'))
exec(compile(tcut('def puff(','# the crowd along the road'),'puff','exec')); exec(compile(tcut('def stride(','@shot('),'stride','exec')); exec(compile(tcut('def facepose(','@shot('),'fp','exec')); exec(compile((lambda t:t[t.index('def walkloop('):t.index('# ====',t.index('def walkloop('))])(open(HERE+'/scenes/winter_road.py',encoding='utf-8').read()),'wl','exec'))
def flk(f,c,eye,wind=(.4,-.6,-2.4),amount=.7,far=True,size=1.0): SN.set(c,A(wind)*f/30,wind,eye,size,amount=amount); SF.set(A(c)+A([0,10,16]),A(wind)*f/30*1.2,wind,eye,near=20,amount=amount) if far else None
# ==== the house
HK_=1.5; HM_=house(mat('hpaint','#7d3b2c',.8)[0],w=11,d=9,seed=7); HOUSE=put(HM_,(0,0,-.35),(0,0,0),HK_)[0]; DGL=mat('dglass','#0b1420',.12)[0]; BDK=mat('bulboff','#4a3a2a',.4)[0]; IW=[i for i,m in enumerate(HM_.materials) if m.name.startswith('win')]; IB=[i for i,m in enumerate(HM_.materials) if m.name.startswith('bulb')]; IFL=[i for i,m in enumerate(HM_.materials) if m.name.startswith('flame')]; MBULB=HM_.materials[IB[0]]; MFL=HM_.materials[IFL[0]]
[HM_.materials.__setitem__(i,DGL) for i in IW]; PANES=[]
def pane(pts): b=B(); b.quad([tuple(A(p)*HK_+A([0,0,-.35])) for p in pts],WIN); o=mk(b,'pane'); PANES.append(o); HIDE.append(o)
yf=-4.5-.20
for x_,ww in((2.5,2.3),(-3.6,1.7)): pane([(x_-ww/2,yf,4.3-1.25),(x_+ww/2,yf,4.3-1.25),(x_+ww/2,yf,4.3+1.25),(x_-ww/2,yf,4.3+1.25)])
for sg in(1,-1):
    for y_,z_0,ww,hh in((2.1,4.1,1.9,2.2),(0,8.7,1.5,1.7)): xx=sg*(5.5+.20); q=y_*sg; pane([(xx,q-sg*ww/2,z_0-hh/2),(xx,q+sg*ww/2,z_0-hh/2),(xx,q+sg*ww/2,z_0+hh/2),(xx,q-sg*ww/2,z_0+hh/2)])
WLT=[lamp('POINT',(x_*HK_,-8.6,5.0),'#ffb060',1,.5) for x_ in(2.5,-3.6)]; HIDE+=WLT; TW=(2221,2227,2233,2239,2239,2246)       # which picture each window comes on
def windows(f,fl=1.0):
    for o,t0 in zip(PANES,TW): o.hide_render=not(f>=t0 and f!=t0+1)
    for o,t0 in zip(WLT,TW): o.hide_render=not f>=t0; o.data.energy=620*fl
    on=f>=2250; HM_.materials[IB[0]]=MBULB if on else BDK; HM_.materials[IFL[0]]=MFL if on else BDK
def chimney(f,amount=.8): c=A([11*.28*HK_,9*.18*HK_,(7.2+5.2+2.4)*HK_-.4]); return [dict(kind='column',c=tuple(c),H=13,r=1.1,wind=(2.6,1.4),lo=(c[0]-2,c[1]-2,c[2]-.2),hi=(c[0]+8,c[1]+6,c[2]+13),t=f/30,move=(0,0,-1.8),scale=2.6,amount=amount,k=.36,steps=22,lit=(.42,.48,.62),shade=(.16,.20,.31))]
R.seed(6); PN=[pine(400+i,R.uniform(13,19)) for i in range(2 if G.get('fast') else 4)]
for k in range(70): sd=R.choice((-1,1)); y=R.uniform(-140,8); x_=sd*R.uniform(26+max(0,-y-40)*.0,85); put(R.choice(PN),(x_,y,gh(x_,y)-.4),(0,0,R.uniform(0,6)),R.uniform(.7,1.2))
BO=[model(a) for a in('boulder_01','namaqualand_boulder_05')]
for k in range(40): x_=R.uniform(-60,60); y=float(EDGE(x_))-R.uniform(0,2.5); s_=R.uniform(.8,2.4); put(R.choice(BO),(x_,y,gh(x_,y)-.4*s_),(R.uniform(-.3,.3),R.uniform(-.3,.3),R.uniform(0,6.3)),s_*2)
for k in range(14): s_=R.uniform(3,11); put(R.choice(BO),(R.uniform(-90,90),R.uniform(60,220),R.uniform(-26,-6)),(R.uniform(-.4,.4),R.uniform(-.4,.4),R.uniform(0,6.3)),s_*2)       # pieces of land that float away beyond the edge
def seaofclouds(f): return dict(kind='wall',y=62,h=-1.5,len=400,z0=-30,lo=(-140,30,-30),hi=(140,170,1),t=f/30,move=(.8,0,-.02),scale=24,amount=.9,k=.05,steps=26,lit=(.50,.60,.82),shade=(.12,.18,.34),sd=9,rag=2)
# ==== the room (a separate set, far to the side, a bit bigger than the house looks: that is the joke)
WX=(3.2,9.0); WZ_=(4.0,9.0); DX=(4.6,8.4); LOGM=wood('logs','#8a5a34','#5c3820'); b=B(); R.seed(3); O_=lambda x,y,z:(RX+x,y,z)
for i in range(30): b.box(O_(-15+i*1.03+.5,0,-.15),(1.0,23,.3),TIML,(0,0,0))
for zi in range(12):
    z=.5+zi*.95
    for y,holes in((11.5,[(WX,WZ_)]),(-11.5,[(DX,(0,6.7))])):
        segs=[(-15.5,15.5)]
        for (x0,x1),(z0,z1) in holes:
            if z+.45>z0 and z-.45<z1: segs=[(-15.5,x0),(x1,15.5)]
        for a_,e_ in segs: b.box(O_((a_+e_)/2,y,z),(e_-a_,.95,1.08),LOGM,(0,0,0),.12)
    for sx in(-1,1): b.box(O_(sx*15.4,0,z),(.95,23,1.08),LOGM,(0,0,0),.12)
b.box(O_(0,0,11.9),(32,24,.4),TIMB); [b.box(O_(0,-9+i*4.5,11.2),(31,.9,1.0),TIMB) for i in range(5)]
for (x0,x1),(z0,z1),y in((WX,WZ_,11.0),(DX,(0,6.7),-11.0)):
    for x_ in(x0,x1): b.box(O_(x_,y,(z0+z1)/2),(.45,1.4,z1-z0+.5),TIMB)
    b.box(O_((x0+x1)/2,y,z1),(x1-x0+.9,1.5,.5),TIMB); b.box(O_((x0+x1)/2,y,z0),(x1-x0+.9,1.7,.4),TIMB) if z0>1 else None
for x_ in((WX[0]+WX[1])/2,): b.box(O_(x_,11.2,(WZ_[0]+WZ_[1])/2),(.20,.2,5),TIMB); b.box(O_(x_,11.2,(WZ_[0]+WZ_[1])/2+.6),(5.8,.2,.20),TIMB)
b.blob(O_(6.1,11.9,4.1),(3.0,.5,.35),SNOWM,3,.3); FPX=-5.0
for zi in range(20):                                                              # the fireplace
    for i in range(9):
        x_=FPX-4+i+.5*(zi%2); z=.35+zi*.58
        if abs(x_-FPX)<2.3 and z<4.6: continue
        if z>5.6 and abs(x_-FPX)>2.9: continue
        b.blob(O_(x_,10.5+R.uniform(-.1,.1),z),(.58,.62,.36),ROCK,2,.35,1.4)
b.box(O_(FPX,9.9,5.35),(9.6,1.9,.42),TIMB); b.box(O_(FPX,10.95,2.4),(5.2,.3,5),IRON); [b.box(O_(FPX-.9+i*.9,10.1,.55+.35*(i%2)),(.45,2.4,.45),TIMB,(0,0,.3*(i-1))) for i in range(4)]
for i,(c,h_) in enumerate((('#c9372c',.9),('#e6b04a',1.2),('#3f7d5a',.8),('#e9e2d2',1.1),('#c9372c',1.0),('#5b7fb0',.8))): b.cone(O_(FPX-4+i*1.55,9.8,5.56),.30,h_,mat('jar%d'%i,c,.35)[0],14,r2=.25)
b.box(O_(-3.5,1.5,.03),(12,10,.08),mat('rug','#8c2f2a',.95)[0]); b.box(O_(-3.5,1.5,.05),(10.8,8.8,.08),mat('rug2','#e0c9a0',.95)[0]); b.box(O_(-3.5,1.5,.07),(9.8,7.8,.08),mat('rug3','#2f5a4b',.95)[0])
for sx in(-1,1): [b.box(O_(sx*14.6,y,z),(.9,5.5,.2),TIML) for y in(-4,4) for z in(5.2,7.4)]; [b.cone(O_(sx*14.5,y+k*.8-2,z+.1),.24,.5,mat('mg%d'%(k%4),('#d3221a','#f2ead8','#3f7d5a','#e6b04a')[k%4],.35)[0],12,r2=.24) for y in(-4,4) for z in(5.2,7.4) for k in range(6)]
BUL=glow('rbulb','#ffc46a',26)
for y in(-6.7,-2.2,2.3,6.8):
    for i in range(30): u=i/29; x_=-14.5+29*u; z=10.4-1.1*abs(math.sin(u*math.pi*4)); b.blob(O_(x_,y,z),(.11,.11,.15),BUL,1,0)
mk(b,'room'); X,Y=np.meshgrid(np.linspace(RX-60,RX+60,40),np.linspace(-90,-12.3,20),indexing='ij'); grid('out1',X,Y,0*X-.12,SNOWG); X,Y=np.meshgrid(np.linspace(RX-60,RX+60,40),np.linspace(12.3,90,20),indexing='ij'); grid('out2',X,Y,0*X-.12,SNOWG)
FLM=glow('fire','#ff8a2a',30); FLM2=glow('fire2','#ffd36a',55); b=B(); b.cone((0,0,0),.42,1.5,FLM,9,r2=.02); FL1=b.obj('fl1'); b=B(); b.cone((0,0,0),.24,.9,FLM2,9,r2=.02); FL2=b.obj('fl2'); FIRE=[(put(FL1 if i%3 else FL2,(0,0,0))[0],RX+FPX-1.3+i*.29,9.7+.25*(i%3),i*1.7) for i in range(10)]; HIDE+=[q[0] for q in FIRE]
RL=[lamp('AREA',O_(FPX,8.6,2.4),'#ff8f3c',900,3.6,O_(FPX+1,-4,2)),lamp('AREA',O_(0,-1,10.8),'#ffdcb8',1500,18,O_(0,0,0)),lamp('AREA',O_(-9,-9,9.6),'#ffe2c4',900,6,O_(0,4,3))]; HIDE+=RL
def room(f,main=1.0):
    r=light('room'); [setattr(o,'hide_render',False) for o in RL]; q=1+.10*math.sin(f*.7)+.07*math.sin(f*1.31+1); RL[0].data.energy=1500*q; RL[1].data.energy=1500*main; RL[2].data.energy=950*main
    for o,x_,y,ph in FIRE: h_=1+.35*math.sin(f*.61+ph)+.2*math.sin(f*1.13+ph*2); place4(o,fr_(ry(.12*math.sin(f*.4+ph)),(x_,y,.75))@np.diag([1.,1.,h_,1.]))
    r['focus']=10; return r
# ---- things: armchair, mugs, the enormous scarf
CHM=mat('chair','#3f5e43',.95)[0]; b=B(); b.box((0,-.05,.85),(3.0,2.5,.9),CHM,(0,0,0),.2); b.box((0,1.25,2.9),(3.2,.8,4.6),CHM,(-.10,0,0),.25); [b.box((sx*1.78,-.1,1.35),(.62,2.7,2.2),CHM,(0,0,0),.22) for sx in(-1,1)]; [b.box((sx*1.4,y,.15),(.3,.3,.4),TIMB) for sx in(-1,1) for y in(-1,1)]; CHAIR=mk(b,'armchair'); HIDE.append(CHAIR); STOOL=CHAIR; GL_=A([RX+FPX+.6,5.2,.02])
exec(compile(tcut("b=B(); b.cone((0,0,-.35),.045",'WATER=')+'\n'+tcut('WATER=','CRY=['),'knit','exec')); WATER.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.07; KNL=Sheet(190,13,knitmat('knitl','#e5281c','#981710',12,560),'longscarf'); HIDE.append(KNL.o)
def scarfpath(top,pull=0.0): return A([[0,0,0]])
def grandpa_(f,face,p=None,look=None,active=1.0):
    place4(CHAIR,fr_(I3,(GL_[0],GL_[1]+.35,0))); p=p or sit(breath(f,4,.6)); p=lookat(p,tuple(GL_-A([0,0,.4])),0,look,1) if look is not None else head(p,0,12); top=knitting(f,GL_,0,active,face=face,p=p); KNT.o.hide_render=True; c=A([GL_[0]-2.2,GL_[1]-3.4,.62]); ball(c,f*.08,(1,.4,0)); u=np.linspace(0,1,60)[:,None]; YR.set(lerp(A(top)-A([.3,0,.1]),c,u)-A([0,0,1.])*(4*u*(1-u))*.9+A([1.,0,0])*np.sin(u*9+f*.2)*.06)
    t=f/30; P=A([[0,-2.46,3.2],[0,-2.56,2.9],[.02,-2.7,2.3],[.05,-2.85,1.3],[.1,-3.05,.5],[.2,-3.6,.20],[.7,-5.0,.20],[2.2,-6.3,.22],[3.0,-7.6,.22],[1.4,-8.9,.24],[-1.2,-9.4,.22],[-2.9,-10.6,.22],[-1.8,-12.2,.24],[1.0,-12.7,.22],[3.6,-13.4,.22],[5.2,-15.6,.22]]); P=P+GL_*[1,1,0]; P[0]=top; w=[.62,.63,.66,.72,.85,1.0,1.2,1.35,1.45,1.5,1.5,1.5,1.5,1.5,1.5,1.45]
    s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; from scipy.interpolate import PchipInterpolator as PI_; q=np.linspace(0,s_[-1],190); C=PI_(s_,P)(q); C[:,2]+=.05*np.sin(q*2.3)*(q>5); T=np.gradient(C,axis=0); Wd=np.cross(np.where(np.abs(T[:,2:3])>.75*np.linalg.norm(T,axis=1,keepdims=True),A([[0,1.,0]]),A([[0,0,1.]])),T); ok=np.linalg.norm(Wd,axis=1,keepdims=True); Wd=Wd/np.maximum(ok,1e-6); Wd[q<6.2]=A([1,0,0]); sm=lambda M:np.stack([np.convolve(np.pad(M[:,i],6,'edge'),np.ones(13)/13,'valid') for i in range(3)],1); Wd=sm(Wd); Wd/=np.maximum(np.linalg.norm(Wd,axis=1,keepdims=True),1e-6); KNL.set(C,Wd*np.interp(q,s_,w)[:,None],.09); return top
MGR=mat('mug2','#d3221a',.3)[0]; MGW=mat('mugw','#f4ecdc',.4)[0]; b=B(); b.cone((0,0,-.45),.40,.86,MGR,20,r2=.42); b.cone((0,0,.36),.37,.03,COCO,20,r2=.37); [b.blob((x_,y_,.42),(.11,.11,.08),MGW,1,.1) for x_,y_ in((-.1,.06),(.12,-.05),(.02,.17))]; [b.box((.52+.10*math.cos(a),0,.16*math.sin(a)*1.6),(.10,.14,.12),MGR) for a in np.linspace(-1.5,1.5,6)]; MG2=b.obj('mug2'); R.seed(21); FOLK=[]
def arr(k):                                                                       # where the forty stand: 0 = the whole room full, 1 = round the fire
    R.seed(60+k); out=[]
    if k==0:
        for i in range(40): row=i//8; out.append((-12.6+(i%8)*3.45+(row%2)*1.2+R.uniform(-.3,.3),-1.4+row*2.25+R.uniform(-.25,.25),R.uniform(-.45,.45)))
    else:
        L_=[(-14.0+c*2.5,8.0-r_*2.7) for r_ in range(6) for c in range(2)]+[(.6+c*2.45,8.6-r_*2.6) for r_ in range(3) for c in range(6)]+[(10.6+c*2.3,.8-r_*2.6) for r_ in range(3) for c in range(2)]+[(-13.0+c*2.6,-8.4) for c in range(4)]
        for x_,y in L_[:40]: x_+=R.uniform(-.2,.2); y+=R.uniform(-.2,.2); d=A([FPX+.6-x_,3.0-y]); out.append((x_,y,math.atan2(d[1],d[0])+math.pi/2))
    return out
ARR=[arr(0),arr(1)]
for i in range(40): n=NAMES[i%10]; FOLK.append((Copy(CP[n],(0,0,0),0,kid(n,R.uniform(.94,1.05)),2000+i),put(MG2,(0,0,0))[0]))
CROWD+=[q[0] for q in FOLK]; HIDE+=[q[1] for q in FOLK]
def folk(f,k,look=None,lift=0.0,skip=None,bounce=0.0):
    for i,(q,m) in enumerate(FOLK):
        x_,y,yw=ARR[k][i]
        if skip and skip(x_,y): q.show(False); m.hide_render=True; continue
        q.loc=A([RX+x_,y,0]); q.yaw=yw; g=math.sin(f*.13+i*2.1); sip=max(0,math.sin(f*.09+i*1.7))**6; u=max(sip*.5,lift if (i*7)%5 else lift*.8); p=lean(rest(),1.5*g,2.0*math.sin(f*.21+i)); p=arm(p,'R',(.05,-.95,lerp(-.12,.42,u))); p=head(p,10*math.sin(f*.05+i*2),-9*u); p=lookat(p,(RX+x_,y,0),yw,look,.85) if look is not None else p; q.pose(p,(0,0,0),0,bounce*.18*abs(math.sin(f*.33+i)),z=0.0); H=q.hand('R'); place4(m,fr_(rz(q.yaw)@rx(-.35*u),H+rz(q.yaw)@A([0,-.42*q.k,.42*q.k]))@np.diag([q.k]*3+[1.]))
# ================================================================ at the very end of the world
def together(f,L_,k=2.9,soft=1.0,x=11.5,back=1.0,stop=0.0,look=None,ph=None):      # Klerk and Winter hand in hand, walking towards +Y
    m=A(L_)+A([1.75,-.25,3.05]); W_=A([L_[0]+x,L_[1]-back,0]); W_[2]=gh(*W_[:2]); WI.pose(f,stride(f*.10 if ph is None else ph,STAND),W_,math.pi,look if look is not None else (0,L_[1]+40,9),k,soft=soft,tips=m,side='L',finger=1,worldhand=dict(L=dict(w=m+A([4.2,-.4,5.6]),z=nrm(A([-.58,.04,-.80])),y=nrm(A([-.80,-.10,-.58])),curl=(.35,.10,.45,.6,.35),spread=.9,el=m+A([9,-6,9])))); return m
def klerkwalk(f,L_,m,still=0.0,face='happyArcs__',look=None):
    p=mix(walkloop('walk',f/30*1.0)[0],breath(f),still); p=arm(p,'L',(.14,-.70,-.55)); q,_=K.reach(p,'R',m,L_,math.pi); q=lookat(q,L_,math.pi,look,.8) if look is not None else q; act(K,L_,math.pi,q,face); lantern(tuple(K.hand('L')),math.pi,(.08*math.sin(f*.3),0),.9*flick(f),500,(0,1.0,0))
WLK=lambda f:-52+4.55*(f-2161)/30; PH1=Patch(-5,5,-70,-34,.12,SNOWG); PH1.marks=[(-1,-1.6+(.5 if i%2 else -.5),-70+i*1.15,.44,.60,.30,math.pi) for i in range(13)]+[(2161+int((y+52)/4.55*30)+2,-1.6+(.5 if i%2 else -.5),y,.44,.60,.30,math.pi) for i,y in enumerate(np.arange(-54.5,-36,1.15))]; HIDE.append(PH1.o)
def trailstring(L_,h=None,y0=-120): h=K.hand('L')+A([0,-.3,.1]) if h is None else A(h); Y=np.linspace(L_[1]-1.6,y0,196); X=L_[0]-1.2+.5*np.sin((Y+50)*.35)*np.clip((L_[1]-Y)/6,0,1); G_=np.stack([X,Y,[gh(a,c)+.09 for a,c in zip(X,Y)]],1); STRG.set(np.r_[[h,h*.7+G_[0]*.3-A([0,0,.5]),h*.35+G_[0]*.65-A([0,0,.6]),h*.1+G_[0]*.9-A([0,0,.2])],G_])
@shot(2161,2221)
class HA:
    def act(s,f): r=light('calm'); windows(0); PH1.set(f); L_=A([-1.6,WLK(f),0]); L_[2]=gh(*L_[:2])-.08; m=together(f,L_); klerkwalk(f,L_,m,look=(0,0,6) if f>2196 else None); trailstring(L_); flk(f,(0,L_[1],8),s.cam(f)[0],amount=.45); r['vols']=[seaofclouds(f)]; r['focus']=18; r['grade']['glow']=.6; return r
    def cam(s,f): y=WLK(f); return ck(f,[(2161,(-4.0,y-29,4.0),(4.6,y,8.6),56),(2186,(-9.5,y-25,10.5),(3.6,y+10,9.0),56),(2221,(-13.5,y-2,15.0),(1.0,0,8.6),54)])
@shot(2221,2274)
class HB:
    def act(s,f):
        r=light('calm'); windows(f); L_=A([-3.6,-27+4.2*min(f-2221,30)/30,0]); L_[2]=gh(*L_[:2])-.06; st=ramp(f,2246,2252); m=A(L_)+A([1.0,-.2,2.2]); klerkwalk(f,L_,m,st,'shock__' if f<2252 else 'happyArcs__',look=(0,-6,8)); r['vols']=chimney(f,.8*ramp(f,2225,2240)); flk(f,(0,-20,8),s.cam(f)[0],amount=.45); r['focus']=22; r['grade']['glow']=.8; return r
    def cam(s,f): return ck(f,[(2221,(-1.4,-48,5.6),(-1.0,-6,9.6),54),(2274,(-1.9,-40.5,4.2),(-1.0,-6,9.2),54)])
@shot(2274,2333)
class HC:
    def act(s,f): r=room(f,1.0); ch=ramp(f,2316,2323)-.0*ramp(f,2328,2333); folk(f,0,lift=ch,bounce=1.0); faces({'*':'happyArcs_bigD_' if f<2320 else 'happyArcs__','may1':'laugh__','dad':'happyArcs__'}); place4(CHAIR,fr_(I3,(GL_[0],GL_[1]+.35,0)),False); return r
    def cam(s,f): return ck(f,[(2274,(RX+7.0,-10.4,7.4),(RX+5.0,2,4.6),58),(2300,(RX+1.0,-10.4,7.6),(RX-.2,2,4.7),58),(2333,(RX-4.0,-9.6,6.6),(RX-4.0,3,4.7),54)])
@shot(2333,2412)
class HD:
    def act(s,f): r=room(f,.85); grandpa_(f,'happyArcs__' if f<2385 else 'happyArcs_smileU_' if 'happyArcs_smileU_' in HAVE else 'happyArcs__'); folk(f,1,look=(GL_[0],GL_[1]-2,3.0)); faces('happyArcs__'); r['focus']=9; return r
    def cam(s,f): x,y=GL_[0],GL_[1]; return ck(f,[(2333,(x+4.6,y-14.0,1.5),(x+2.0,y-9,.4),50),(2349,(x+3.6,y-12.6,2.4),(x+1.0,y-4,1.8),48),(2374,(x+1.6,y-10.6,4.0),(x+.1,y,3.4),44),(2412,(x+.6,y-8.6,4.3),(x,y,3.9),42)])
KD=A([RX+6.4,-8.2,0.0])
@shot(2412,2465)
class HE:
    def act(s,f):
        r=room(f,.8); p=lean(breath(f),2-3*ramp(f,2422,2432)); p=arm(arm(p,'L',(.16,-.25,-.95)),'R',lerp((.10,-.2,-1),(.30,-.35,-.55),ramp(f,2420,2428)-ramp(f,2438,2448))); g=.35; p=lookat(p,KD,math.pi-.25,(GL_[0],GL_[1],3.6),.9); act(K,KD,math.pi-.25,p,say(f,'worried') if f<2446 else 'worried__t' if 'worried__t' in HAVE else 'worried__'); lantern(tuple(K.hand('L')),math.pi,(.06*math.sin(f*.25),0),flick(f),160,(0,.9,0)); keylight((RX+2.5,-1.5,7),tuple(KD+A([0,0,4])),260,'#ffcf9c',3); SN.set((RX+6.4,-17,4),A([.4,1.6,-2.2])*f/30,(.4,1.6,-2.2),(RX+5,-1,4),amount=.8)
        for i,(x_,y) in enumerate(((1.6,-6.4),(11.0,-6.8),(12.8,-4.6))): q,m=FOLK[i*3+2]; q.loc=A([RX+x_,y,0]); q.yaw=math.pi*.8*(1 if x_<6 else -1); q.pose(lookat(rest(),q.loc,q.yaw,tuple(KD+A([0,0,4.3]))),(0,0,0),0,0,z=0.0)
        faces('worried__'); r['focus']=8; r['vols']=[]; return r
    def cam(s,f): return ck(f,[(2412,(RX+4.6,.4,4.6),(KD[0],KD[1],4.1),46),(2465,(RX+5.0,-1.6,4.7),(KD[0],KD[1],4.35),42)])
@shot(2465,2496)
class HF:
    def act(s,f): r=room(f,.85); k_=ramp(f,2466,2472); grandpa_(f,say(f,'worried'),look=(KD[0],KD[1],4.6),active=1-k_); folk(f,1,look=(GL_[0],GL_[1]-2,3.0),skip=lambda x_,y:y<-2); faces('worried__'); r['focus']=6; return r
    def cam(s,f): x,y=GL_[0],GL_[1]; return ck(f,[(2465,(x+2.2,y-7.6,4.3),(x+.1,y,4.0),42),(2496,(x+1.6,y-6.6,4.5),(x+.1,y,4.15),40)])
R.seed(4); b=B(); b.blob((0,0,0),(.55,.55,.80),WATER,3,.05); BTR=[put(b.obj('bigtear'),(0,0,0))[0] for _ in range(1)]+[None]; TME=BTR[0].data; BTR=[BTR[0]]+[put(TME,(0,0,0))[0] for _ in range(7)]; HIDE+=BTR
@shot(2496,2555)
class HG:
    def act(s,f):
        WI.GI.sad=1.0; r=room(f,.62); w=(RX+6.1,17.2,6.3); up=ramp(f,2498,2516); ps,lc=facepose((w[0]-.4,w[1]+2.5*(1-up),w[2]-1.0+.6*up),0,back=7.0,up=1.6,k=2.05); WI.pose(f,ps,lc,0,(RX+2.5,-6,4.0),2.05,soft=1.0,gaze=(0,-.10),roll=.10+.05*math.sin(f*.1)); keylight((RX+2,14.2,12.5),w,900,'#a9c8ff',4); keylight((RX+5,9.0,8.6),w,160,'#ffc48a',3,KEY2); MH=WI.GI.MH
        for j,t0 in enumerate((2526,2538)): u=clamp((f-t0)/26); e=(MH@A([(-.42,.42)[j],-.98-.03*math.sin(u*3),-.10-.72*u*u,1]))[:3]; place4(BTR[j],fr_(I3*.62*min(1,(f-t0)/4+.01),e),t0<=f<t0+26)
        [(q.show(False),m_.__setattr__('hide_render',True)) for q,m_ in FOLK]; [(lambda q,x_,y,yw:(setattr(q,'loc',A([RX+x_,y,0])),setattr(q,'yaw',yw),q.pose(lookat(lean(rest(),1.5*math.sin(f*.1+x_)),q.loc,yw,(RX+6.1,13,6.6),.9),(0,0,0),0,0,z=0.0)))(FOLK[i][0],x_,y,yw) for i,x_,y,yw in((3,5.7,8.0,math.pi-.1),(4,8.6,7.6,math.pi+.25),(10,3.4,8.0,math.pi-.3))]; faces('worried__'); r['focus']=12; return r
    def cam(s,f): return ck(f,[(2496,(RX+1.8,-5.2,5.4),(RX+5.6,11,5.3),52),(2555,(RX+4.2,-1.0,5.6),(RX+6.0,12,5.7),46)])
# ================================================================ when he cries, it snows, and the road is gone
ROAD=Patch(-8,8,-46,-13,.12,SNOWG); R.seed(9)
for i in range(16):
    lane=(i%8-3.5)*1.7+R.uniform(-.15,.15); y=-45+R.uniform(0,2); k=0
    while y<(-14 if i<8 else -26): ROAD.marks.append((-1,lane+(.40 if k%2 else -.40),y,.31,.47,.38,R.uniform(-.12,.12))); y+=1.6; k+=1
HIDE.append(ROAD.o); X,Y=np.meshgrid(np.arange(-9,9.1,.3),np.arange(-47,-12,.3),indexing='ij'); FILL=grid('fill',X,Y,ground_h(X,Y)-.55*(1-np.clip(np.minimum(np.minimum(X+9,9-X),np.minimum(Y+47,-12.2-Y))/1.5,0,1)),SNOWG); HIDE.append(FILL); GRP=[]; R.seed(18)
for i in range(16): n=NAMES[i%10]; GRP.append((Copy(CP[n],(-6.4+(i%8)*1.85+R.uniform(-.2,.2),-15.2+(i//8)*2.5+R.uniform(-.3,.3),0),R.uniform(-.2,.2),kid(n,R.uniform(.94,1.05)),2100+i),put(LANM2,(0,0,0))[0]))
CROWD+=[q[0] for q in GRP]; HIDE+=[q[1] for q in GRP]; WC=A([14.5,-15.0,0]); WC[2]=gh(WC[0],WC[1])
def group(f,look,sad=1.0,cheer=0.0,dy=0.0):
    for i,(q,o) in enumerate(GRP): g=math.sin(f*.55+i); p=lean(rest(),4*sad+1.5*math.sin(f*.11+i)); p=arm(p,'R',(.12,-.80,-.25)); p=arm(p,'L',(.35+.15*g,-.15,1),cheer*(i%3!=1)); q.pose(lookat(p,q.loc,q.yaw,look,.85),(0,dy,0),0,cheer*.5*abs(math.sin(f*.34+i))); place4(o,fr_(rz(q.yaw)@rx(.10*math.sin(f*.21+i)),q.hand('R')))
@shot(2555,2619)
class HH:
    def act(s,f):
        WI.GI.sad=1.0; w=ramp(f,2560,2590); r=light('calm','crying',w); windows(9999); ROAD.set(f); FILL.hide_render=False; FILL.location=(0,0,lerp(-.42,.10,ramp(f,2572,2612))); hd=WC+A([-3.5,-1,13.0]); sob=.5+.5*math.sin((f-2555)*.32); ps,lc=facepose(hd-A([0,0,.8*sob]),-.35,back=6.2,up=2.0,k=2.5); WI.pose(f,ps,lc,-.35,(-3,-44,2.0),2.5,soft=1.0,gaze=(0,-.25),roll=.12*math.sin(f*.12),shake=.25); MH=WI.GI.MH; vols=[]
        for j,o in enumerate(BTR):
            t0=2556+j*7; u=(f-t0)/30; e=(MH@A([(-.42,.42)[j%2],-1.05,-.15,1]))[:3]; zz=e[2]-1.2*u-11*u*u; g=gh(e[0],e[1]); place4(o,fr_(I3*1.15*min(1,u*8+.01),(e[0]-.6*u,e[1]-1.0*u,zz)),u>0 and zz>g); tl=t0+int(30*math.sqrt(max(0,(e[2]-g)/11.8))); vols+=puff(f,tl,20,(e[0]-.8,e[1]-1,g),3.0,lit=(.55,.62,.8),shade=(.2,.25,.36))
        group(f,tuple(hd),1.0); faces('worried__' if f<2585 else 'shock__'); W2_=(1.4,-2.2-5*w,-4-3*w); SN.set((0,-34,7),A([1.4,-4,-5])*f/30,(1.4,-4,-5),s.cam(f)[0],1.0+.5*w,amount=.25+.75*w); SF.set((0,-20,16),A([1.4,-4,-5])*f/30*1.2,W2_,s.cam(f)[0],near=20,amount=.2+.8*w); r['vols']=vols[-3:]+[dict(kind='wall',y=-60,h=9,len=400,z0=0,lo=(-30,-46,0),hi=(30,-6,13),t=f/30,move=(.3,1.5,-.05),scale=9,amount=.75*w,k=.030,steps=22,lit=(.40,.47,.60),shade=(.13,.18,.27),sd=3,rag=2)]; r['focus']=22; return r
    def cam(s,f): return ck(f,[(2555,(-4.5,-51,9.5),(6.0,-16,9.2),50),(2588,(-3.8,-48,10.5),(4.0,-19,7.0),52),(2619,(-2.6,-45,11.0),(.8,-27,1.2),52)])
KG=A([-.6,-17.8,0]); KG[2]=gh(KG[0],KG[1])-.05
def redroad(f,h,t0=2684,y1=-120):                                                 # the string jumps out of the snow, first at his hand, then further and further away
    Y=np.linspace(KG[1]-1.8,y1,192); X=KG[0]-.4+.8*np.sin((Y-KG[1])*.30)*np.clip((KG[1]-Y)/7,0,1); D=KG[1]-Y; u=np.clip((max(0,f-t0)*2.0-D)/6,0,1); hop=1.1*np.sin(np.pi*u)*(u<1); Z=np.array([gh(a,c) for a,c in zip(X,Y)])+lerp(-.35,.16,np.clip(u*3,0,1))+hop; h=A(h); g0=A([X[0],Y[0],Z[0]]); STRG.set(np.r_[[h,h*.66+g0*.34-A([0,0,.25]),h*.33+g0*.67-A([0,0,.3])],np.stack([X,Y,Z],1)],f>=t0-14); fr_t=(f-t0)*2.0; return [puff(f,t0+int(d/2)+1,14,(float(np.interp(d,D,X)),KG[1]-d,float(np.interp(d,D,Z))-.2),1.1,lit=(.7,.7,.85),shade=(.3,.33,.45)) for d in(2,6,11,17) ]
@shot(2619,2684)
class HI:
    def act(s,f):
        r=light('crying','calm',.45*ramp(f,2645,2680)); windows(9999); FILL.hide_render=False; FILL.location=(0,0,.10); sad=1-ramp(f,2650,2658); dn=ramp(f,2656,2668); L_=KG; p=lean(breath(f),4*sad+9*dn); p=arm(p,'L',(.14,-.60,-.65)); tg=KG+A([-.95,-1.9,lerp(1.7,.9,ramp(f,2664,2672)-.5*ramp(f,2674,2684))]); q,_=K.reach(p,'R',tg,L_,0); p=mix(p,q,dn); p=lookat(lookat(p,L_,0,(3,KG[1]-20,2),lerp(.9,.55,dn)),L_,0,(KG[0]-.6,KG[1]-5.0,1.0),lerp(.9,.55,dn)*ramp(f,2646,2656)); act(K,L_,0,p,'worried__' if f<2648 else 'shock__d' if f<2672 else 'happyArcs_o_' if 'happyArcs_o_' in HAVE else 'happyArcs__'); lantern(tuple(K.hand('L')),0,(.06*math.sin(f*.25),0),flick(f),420,(0,-1,.1)); vv=redroad(f,K.hand('R')+A([0,-.2,-.2])); group(f,(KG[0],KG[1]-3,3),1.0); faces('worried__' if f<2660 else 'shock__'); keylight((-5,KG[1]-9,8),tuple(KG+A([0,0,3.6])),520,'#cfe0ff',4); flk(f,(0,KG[1]-3,6),s.cam(f)[0],(1.0,-1.6,-3),.8-.4*ramp(f,2645,2680)); r['vols']=puff(f,2671,18,(tg[0],tg[1],KG[2]),1.2,lit=(.7,.75,.95),shade=(.3,.35,.5)); r['focus']=9; return r
    def cam(s,f): return ck(f,[(2619,(.8,KG[1]-13.0,4.6),(-.4,KG[1],4.6),46),(2650,(.4,KG[1]-10.4,3.8),(-.5,KG[1],3.7),46),(2684,(-.2,KG[1]-9.4,2.3),(-.8,KG[1]-.6,2.8),46)])
@shot(2684,2718)
class HJ:
    def act(s,f):
        w=ramp(f,2690,2718); r=light('calm','predawn',w); windows(9999); FILL.hide_render=False; FILL.location=(0,0,.10); up=ramp(f,2685,2692); p=lean(breath(f),8-14*up); p=arm(p,'R',lerp((.05,-.85,-.5),(.10,-.45,1),up)); p=arm(p,'L',(.14,-.70,-.55)); act(K,KG,0,p,'happyArcs_bigD_'); lantern(tuple(K.hand('L')),0,(.1*math.sin(f*.3),0),flick(f),500,(0,-1,.1)); vv=redroad(f,(K.J['armR']@A([-.5,0,-1.45,1]))[:3]); group(f,(-1,KG[1]-24,2),0,ramp(f,2692,2700)); faces('happyArcs_bigD_'); ps,lc=facepose(WC+A([-2.5,0,14]),-.2,back=6.2,up=1.6,k=2.5); WI.pose(f,ps,lc,-.2,(-2,-60,2),2.5,soft=1.0,gaze=(0,-.2)); flk(f,(0,KG[1]-6,7),s.cam(f)[0],(.4,-.6,-2.0),.35); r['vols']=sum(vv,[]); r['focus']=16; return r
    def cam(s,f): return ck(f,[(2684,(-4.4,KG[1]+6.4,9.0),(-.6,KG[1]-3,3.4),58),(2700,(-3.4,KG[1]+6.0,10.5),(-.5,KG[1]-8,2.6),58),(2718,(-2.0,KG[1]+2.0,11.0),(-.6,KG[1]-20,1.0),58)])
