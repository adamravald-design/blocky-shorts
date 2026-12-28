# "The School Bus Had Legs", pictures 330-703 and 776-806: the road ends in the air; the valley; the legs come closer; it bends down and honks; the windows; it walks over the valley in the sunrise.
# He runs towards -Y. The road breaks off at y=0. Valley from there to y=-205.
G['world']='world_bus.py'; G['winopen']=1; G.setdefault('exp',.35); G.setdefault('sat',1.08)
# ==== world
exec(compile(open(HERE+'/scenes/bus_lib.py',encoding='utf-8').read(),'bus_lib','exec'))
from scipy.interpolate import PchipInterpolator as PCH
S5,S5c,S6,S7,S7b,S8,S8b,S8e,S10,S10e=330,368,432,503,549,607,646,703,776,806         # the cuts
road_x=lambda y:0*np.asarray(y,float)
_u=np.random.default_rng(4); JX=np.linspace(-11,11,23); JY=_u.uniform(-1.3,1.5,23); JY[10:13]=(-.15,-.05,-.25)
er=lambda x:np.interp(x,JX,JY)                                                     # where the asphalt is torn off
def edge(x): x=np.asarray(x,float); return np.where(np.abs(x)<12,1.9,1.9+9*(fbm(x*.045,x*0+2.0,5,3)-.42)*np.clip((np.abs(x)-12)/14,0,1))
PD=PCH([-1,0,2.5,8,16,40,80,115,140,160,180,192,206,420],[0,0,-11,-23,-29,-37,-47,-50,-46,-36,-19,-6,0,2])
def ground_h(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float); r=x; d=np.maximum(0,edge(x)-y); h=.55*(fbm(x*.10,y*.10,5,3)-.5)*2+.25*(fbm(x*.6,y*.6,3,8)-.5); rd=np.exp(-(r/12.6)**8); sd=np.clip((np.abs(r)-19)/40,0,1); hi=np.where(r>0,sd**1.3*30,sd**1.2*16); far=np.clip((d-140)/50,0,1); inn=np.clip(d/12,0,1)*(1-far)
    return (h*(1-rd)+hi*(1-rd))*(np.exp(-d/14)+far)-.35*(1-rd)*np.exp(-((np.abs(r)-14)/2.0)**2)*(d<=0)+PD(d)+inn*(11*np.clip(np.abs(x)/40,.25,1)*(fbm(x*.03,y*.03,4,11)-.5)*2+3.6*(fbm(x*.12,y*.12,5,5)-.5)*2)
onroad=lambda px,py: abs(px)<10.4 and py>float(er(px))-.05
fl=lambda px,py: .13 if onroad(px,py) else gh(px,py)
SCAR=scan('scar','rock_face_03',26,'#a79f92',.95,.55,.9,snow=0,dirt=.6,k2=('brown_mud_dry',19),rv=None)
def slab(b,n,rx_,ry_,th,M,line=True):                                              # a torn piece of road
    a=np.sort(_u.uniform(0,2*math.pi,n)); P=[(rx_*math.copysign(abs(math.cos(q))**.6,math.cos(q))*_u.uniform(.85,1),ry_*math.copysign(abs(math.sin(q))**.6,math.sin(q))*_u.uniform(.8,1)) for q in a]; v=[(x,y,0) for x,y in P]+[(x*.97,y*.97,-th) for x,y in P]
    b.add(v,[list(range(n))],ASPH,M); b.add(v,[[(i+1)%n,i,n+i,n+(i+1)%n] for i in range(n)]+[list(range(n,2*n))[::-1]],ROCK,M)
    if line: b.box((0,0,.05),(.62,min(3.4,ry_),.08),LINEM,M=M)
def cliffworld():
    s=2 if FAST else 1; x=np.r_[np.linspace(-170,-34,70//s),np.linspace(-33,33,150//s),np.linspace(34,170,70//s)]; t=np.linspace(0,1,260//s)**1.8; X,T=np.meshgrid(x,t,indexing='ij'); Y=edge(X)+T*230; grid('ground',X,Y,ground_h(X,Y),MOSS)
    d=np.r_[np.linspace(0,16,110//s),np.linspace(16.4,205,230//s)]; X,Dd=np.meshgrid(x,d,indexing='ij'); Y=edge(X)-Dd; Z=ground_h(X,Y); st=np.exp(-((Dd-5)/5)**2); Xq=X+0; Yq=Y+st*3.2*(fbm(X*.22,Z*.22,5,9)-.5)*2*np.clip(Dd/2,0,1); grid('valley',Xq,Yq,Z,SCAR)
    d=np.linspace(204,420,60); X,Dd=np.meshgrid(x,d,indexing='ij'); Y=edge(X)-Dd; grid('farside',X,Y,ground_h(X,Y),MOSS)
    # the road, torn off, .9 thick; and where it goes on, on the other side
    x=np.linspace(-10.6,10.6,90//s); t=np.r_[0,np.linspace(0,1,300//s)**1.6]; X,T=np.meshgrid(x,t,indexing='ij'); Y=er(X)+.35*(fbm(X*1.7,X*0,3,2)-.5)+T*220; Z=.16-.16*np.abs(X/10.6)**6+.05*(fbm(X*.3,Y*.3,3,2)-.5); grid('road',X,Y,Z,ASPH)
    q=np.linspace(0,1,7); X,Q=np.meshgrid(x,q,indexing='ij'); Y=er(X)+.35*(fbm(X*1.7,X*0,3,2)-.5)+.34*(fbm(X*1.3,Q*3,3,6)-.35)*np.sin(Q*2.6)+np.where(Q>.99,2.2,0); Z=.16-.16*np.abs(X/10.6)**6+.05*(fbm(X*.3,Y*.3,3,2)-.5)-1.15*Q; grid('torn',X,Y,Z,TORN)
    X,Y=np.meshgrid(x,np.linspace(-420,-207,40),indexing='ij'); grid('road2',X,Y,ground_h(X,Y)*0+2.2+.0*Y,ASPH)
    b=B(); R.seed(2)
    for k in range(34): b.box((0,4.1+k*6.6,.225),(.62,3.4,.07),LINEM)
    for k in range(12): b.box((0,-215-k*6.6,2.27),(.62,3.4,.07),LINEM)
    put(b.obj('lines'),(0,0,0))
    # what is left of the road, down on the slope
    b=B()
    for x_,y_,rx_,ry_,a,c,e in((-3,-7,9,6,-1.0,.12,.1),(5,-16,9,7,-.5,-.25,.35),(-3,-27,10,7,.30,.25,-.2),(4,-38,9,7,-.35,.15,.3),(-2,-50,10,8,.18,-.2,.12),(6,-62,9,7,-.28,-.2,-.35),(-3,-74,10,8,.25,.1,.25),(3,-87,10,8,-.2,.2,-.1),(-4,-101,10,8,.2,-.2,.2),(4,-116,10,8,-.22,.15,.1),(-2,-131,10,8,.3,-.1,-.15)):
        M=mu.Matrix.Translation((x_,y_,gh(x_,y_)+2.2))@mu.Euler((a,c,e)).to_matrix().to_4x4(); slab(b,15,rx_,ry_,1.2,M)
    for k in range(150 if not FAST else 60):
        y_=-_u.uniform(5,120); x_=_u.normal(0,13); r_=_u.uniform(.7,2.6); M=mu.Matrix.Translation((x_,y_,gh(x_,y_)+.3))@mu.Euler(tuple(_u.uniform(-.8,.8,3))).to_matrix().to_4x4(); slab(b,7,r_,r_*_u.uniform(.6,1),_u.uniform(.5,1.0),M,False)
    put(b.obj('ruins'),(0,0,0))
    # guard rails, torn off too: the last pieces hang over the edge
    b=B()
    for sd in(-1,1):
        x_=sd*11.6
        for k in range(24): y_=5+k*7; b.box((x_,y_,1.0),(.42,.42,3.4),POLE); b.box((x_-sd*.32,y_+3.5,2.05),(.20,7.05,.42),POLE); b.box((x_-sd*.42,y_+3.5,2.42),(.16,7.05,.22),POLE); b.box((x_-sd*.42,y_+3.5,1.68),(.16,7.05,.22),POLE)
        p=V((x_-sd*.32,5,2.05)); 
        for k,(a,c) in enumerate(((.10,.03),(.42,.10),(.95,.2),(1.30,.1))):
            D_=V((-sd*math.sin(c),-math.cos(a),-math.sin(a))).normalized(); L_=2.6 if k<3 else 3.6; Q=D_.to_track_quat('Y','Z').to_matrix().to_4x4(); M=mu.Matrix.Translation(p)@Q; b.box((0,L_/2,0),(.20,L_+.12,.42),POLE,M=M); b.box((0,L_/2,.37),(.24,L_+.12,.20),POLE,M=M); b.box((0,L_/2,-.37),(.24,L_+.12,.20),POLE,M=M); p=p+D_*L_
    put(b.obj('rails'),(0,0,0)); o=put(stopsign(),(-9,-29,gh(-9,-29)+.5),(1.15,.2,.6))
    FR=firs(3 if FAST else 6); R.seed(9)
    def tree(x0,y0,q=None): 
        q=q or (R.uniform(-.04,.04),R.uniform(-.04,.04),R.uniform(0,6)); s_=R.uniform(.75,1.4); z=gh(x0,y0)-.5; o=put(R.choice(FR),(x0,y0,z),q,s_)[0]; 
        if y0>0 and abs(q[0])<.1: TREES.append((x0,y0,max(o.dimensions.x,o.dimensions.y)/2,o.dimensions.z)); SHAKY.append((o,None,(x0,y0,z),q,s_,.012))
    for k in range(260 if not FAST else 150):
        sd=R.choice((-1,1)); y0=R.uniform(4,200); r_=sd*R.uniform(27,95)
        if y0>float(edge(r_))+5 and all(math.hypot(r_-a,y0-c)>14 for a,c in KEEP): tree(r_,y0)
    for k in range(150 if not FAST else 80):                                       # the slopes left and right of the slide, and the other side
        x0=R.choice((-1,1))*R.uniform(34,120); y0=R.uniform(-150,-14); tree(x0,y0)
    for k in range(90 if not FAST else 40): x0=R.choice((-1,1))*R.uniform(15,120); tree(x0,R.uniform(-290,-206))
    for k in range(20): x0=R.choice((-1,1))*R.uniform(15,34); y0=R.uniform(-110,-22); tree(x0,y0,(R.uniform(1.2,1.75)*R.choice((-1,1)),R.uniform(-.3,.3),R.uniform(0,6)))      # snapped and thrown about
    BO=[model(a) for a in('boulder_01','namaqualand_boulder_05')]; FE=model('fern_02')
    for k in range(120): x0=R.uniform(-45,45); y0=R.uniform(-110,-7); s_=R.uniform(.8,3.4); put(R.choice(BO),(x0,y0,gh(x0,y0)-.4*s_),(R.uniform(-.4,.4),R.uniform(-.4,.4),R.uniform(0,6.3)),s_*2)
    for k in range(60 if not FAST else 25):
        sd=R.choice((-1,1)); x0=sd*R.uniform(20.5,27); y0=R.uniform(5,60); q=(0,0,R.uniform(0,6.3)); s_=R.uniform(2.5,4.5); o=put(FE,(x0,y0,gh(x0,y0)-.1),q,s_)[0]; SHAKY.append((o,None,(x0,y0,gh(x0,y0)-.1),q,s_,.05))
KEEP=[(-22,4),(22,4),(-28,14),(28,14),(-32,12),(32,12),(-19,28),(-26,14),(26,14),(-15,44),(15,44)]
TORN=scan('torn','worn_asphalt',9,'#6d6a68',.8,.4,.9,snow=0,dirt=.5,k2=('rock_face_03',12),rv=None,rough=.95)
cliffworld(); SOLIDS[:]=[]
# ==== how the bus comes: the way of its body, and every foot
BY=PCH([300,330,368,432,470,494,512,534,575,610,900],[138,122,104,76,54,41,34,24.6,24.6,25.4,25.4]); by=lambda f:float(BY(f)); X0=.5
OFF=[(-8.5,-20),(8.5,-20),(-13.6,-2),(13.6,-2),(-13.6,17),(13.6,17)]
W=Walker(plan([[340,376,412,(449,-7.5,25,24),(485,-6.4,6),(518,-23,1.5,19)],[358,394,430,(472,8.2,13,26),(524,23,1.5,21)],[352,388,424,461,(497,-19,28),(530,-27,14,17)],[334,370,406,443,479,(510,27,14,20)],[345,381,417,455,490,(526,-14.5,46)],[364,400,436,467,(503,14.5,44)]],17,by,OFF,X0))
P0=A3(.5,.62,.13); RUN=Walk([(318/30,(1.4,24.5,.13)),(353/30,tuple(P0))],'run',soft=.42,turn1=0.0)
klerkpos=lambda f: P0 if f>353 else RUN.at(f/30)[1]
IM=Impacts(W,klerkpos)
def body(f):
    z=keyf(f,[(330,[24]),(470,[24]),(500,[23]),(514,[20.5]),(537,[11.3]),(588,[11.0]),(640,[19.0]),(672,[19.5]),(703,[19.2])])[0]; pt=keyf(f,[(440,[.14]),(480,[.30]),(512,[.40]),(537,[.50]),(588,[.49]),(638,[.06])])[0]; pt+=.05*math.sin(math.pi*clamp((f-539)/9)); return A([X0,by(f),z]),.0,pt,.0
# small stones that he kicks over the edge
PEB=[(put(R.choice(CH[:4]),(0,0,0))[0],R.uniform(-1.4,1.6),R.uniform(1.5,4.5),R.uniform(2,6),R.uniform(.10,.26),R.uniform(3,9),R.uniform(0,9)) for _ in range(16)]
def pebbles(f):
    for o,x,vy,vz,s_,w,d in PEB:
        t=(f-350-d)/30; o.hide_render=t<0; o.scale=(s_,)*3
        if t>=0: o.location=(P0[0]+x*(1+t*.3),float(er(P0[0]+x))-.2-vy*t,.25+vz*t-19.5*t*t); o.rotation_euler=(w*t,w*t*.7,d)
# ==== Klerk
TURN=(488,11); HOPS=((488,11,.7),)
def klerk(f,face,tgt,lk=1.0):
    t=f/30; loc=np.array(klerkpos(f)); yaw=0.0
    if f<=353: p,loc,yaw=RUN.at(t); w_=ramp(f,343,352); p=mix(p,teeter(f),w_,('aL','aR')); act(K,loc,yaw,p,face); return loc
    up=sum(hop(f,*h) for h in HOPS); land=sum(punch(f,h[0]+h[1],8) for h in HOPS); yaw=math.pi*ramp(f,TURN[0],TURN[0]+TURN[1])
    p=teeter(f); q=lean(rest(),-2+1.2*math.sin(t*2.1)+9*land,1.1*math.sin(t*1.2)); br=.03*math.sin(t*2.4); q=arm(arm(q,'L',(.28+br,-.18,-.9)),'R',(.24+br,-.2,-.9)); p=mix(p,q,ramp(f,372,396))
    sc_=max(ramp(f,472,476)-ramp(f,486,490),ramp(f,488,492)-ramp(f,502,512)); tr=.025*math.sin(f*2.3); p=mix(p,arm(arm(lean(p,-5),'L',(.9,-.25,.35+tr)),'R',(.9,-.25,.25-tr)),clamp(sc_))
    g=ramp(f,510,522)-ramp(f,537,555); hk=punch(f,540,14); p=mix(p,arm(arm(lean(p,-9+7*hk),'L',(.10,-1,.52+tr)),'R',(.10,-1,.44-tr)),clamp(g))
    if up>0: k_=max((math.sin(math.pi*u)**.8*(1-smooth(clamp((u-.55)/.38))) for u in((f-h[0])/h[1] for h in HOPS) if 0<u<1),default=0.0); p['lL']=rx(.25*k_)@p['lL']; p['lR']=rx(-.18*k_)@p['lR']
    p=lookat(p,loc,yaw,tgt,lk); bag(.08*up-.10*land,.08*up); act(K,loc,yaw,p,face,up); return loc
def teeter(f):                                                                     # arms swing like wheels, he tips over the edge and gets back
    u=(f-350)/30; k=math.exp(-max(0,u)*1.5)*ramp(f,346,352); a=u*2*math.pi*1.7; p=lean(rest(),(11*math.exp(-((f-355)/4.5)**2)-9*math.exp(-((f-366)/6)**2))*1.0,3*k*math.sin(a*.5)); c,s_=math.cos(a),math.sin(a); w=clamp(k*1.25)
    return arm(arm(p,'L',lerp((.28,-.18,-.9),(.75,-c,s_*.95+.1),w)),'R',lerp((.24,-.2,-.9),(.75,c,-s_*.95+.1),w))    # the way of the arm is blended, not its turn: it can never flip over
def look_at_lamps(M): return A(M@V((0,-18.4,3.0)))
VALY=[o for o in bpy.data.objects if o.name.split('.')[0] in('valley','farside')]
def common(f,aim,front=1.0,rim=1.0):
    [setattr(o,'hide_render',S7b<=f<S8) for o in VALY]                          # behind his face there is only mist: no far edge of the hills
    kb,ke=ramp(f,497,514)*(f<S8b),ramp(f,592,640); BU.kn=[tuple(lerp(lerp((1.25,1,0),(1.25,.2,0),ke),q,kb)) for q in((2.5,0,-1),(5,0,0),(1.25,1,0))]; p,yw,pt,rl=body(f); M=bus(f,W,p,yw,pt,rl,aim); buslight(p,52000*front,45000*rim); IM.pose(f); IM.shiver(f); pebbles(f); return p,M
def sh(R_,e,f,a=.010): return R_@rx(W.shake(e,f,a)*math.sin(f*2.4))@ry(W.shake(e,f,a)*.7*math.sin(f*1.9+1))
# ==== his class behind the windows: only their upper halves are ever seen (the floor of the bus is solid)
KN=['c1','c2','c3','c4','c5','c6']; KP=[Person(n) for n in KN]; [p.setface('happyArcs_smileU_') for p in KP]; [p.show(False) for p in KP]
CL=[]
for i in range(7):
    for sd in(-1,1): j=(i*2+(sd>0)*3+i//3)%6; CL.append((Copy(KP[j],(0,0,0),0,.80,len(CL)),sd,-10.65+(i+1.5)*3.0375,j))
def children(M,f,show=True,wave=1.0):
    t=f/30
    for n,(c,sd,y,j) in enumerate(CL):
        if not show or (sd>0 and not G.get('both')): c.show(False); continue
        s=-1 if sd<0 else 1; ph=n*1.9; w=math.sin(t*(8.4+.5*math.sin(ph))+ph); near='L' if (n//2)%2 else 'R'; oth='R' if near=='L' else 'L'; b=.10*abs(math.sin(t*5+ph))
        p=lean(rest(),4+3*math.sin(t*3+ph),5*w*.5); p=arm(p,near,(.42+.30*w,-.10,.95)); p=arm(p,oth,(.45-.2*w,-.14,.85)) if n%3==0 else arm(p,oth,(.10,-.45,-.88)); p=head(p,8*math.sin(t*2+ph),2,6*w*.6)
        yw=s*math.pi/2+.25*math.sin(ph); J=c.P.solve; c.P.k=c.k; c.J=c.P.solve(p,(0,0,0),yw,feet=False); L=M@mu.Matrix.Translation((sd*2.45,y,2.75+b)); [setattr(o,'matrix_world',L@m4x(c.J[j_])) for j_,o in c.parts]; c.show(True)
_p=PANE.node_tree.nodes['Principled BSDF']; _p.inputs['Alpha'].default_value=.12; INS=[q[0] for q in BU.stiff if q[0].type=='LIGHT']
def inside(e): [setattr(o.data,'energy',e) for o in INS]
WARM=lamp('POINT',(0,0,0),'#ffc27a',1,.8)
def dusk(k):                                                                       # 0: grey fog, 1: the first sun
    rp.color_ramp.elements[0].color=(*lerp((.42,.50,.54),(1.15,.62,.34),k),1); rp.color_ramp.elements[1].color=(*lerp((.10,.17,.26),(.20,.27,.45),k),1); HZ['c']=tuple(lerp((.34,.42,.47),(.62,.47,.38),k))
def fog(f,z=-26,amp=5,k=.05,lit=(.52,.60,.64),shade=(.30,.38,.44)): return dict(kind='sea',z=z,amp=amp,lo=(-600,-800,-60),hi=(600,-3,z+amp+8),t=f/30,scale=22,amount=1.0,k=k,steps=30,lit=lit,shade=shade,sd=6,move=(.1,.25,0))
@shot(S5,S5c)
class End:                                                                         # "until the road just ended"
    def act(s,f):
        dusk(0); HZ['d']=120; c=klerkpos(f); p,M=common(f,(0,by(f)-75,3)); children(M,f,False); lamps(1.0,.8); klerk(f,'worried__' if f<340 else 'shock__d' if f>=350 else 'worried__d',(P0[0]-.2,-14,-9) if f>338 else (0,-20,4),ramp(f,338,348)); keylight((-9,-15,9),(.5,2,3.6),9000+3000*ramp(f,330,350),'#e6eef6',7); keylight((9,6,12),(.5,1,4),5000,'#ffe0b8',5,KEY2); return dict(vols=[],focus=10)
    def cam(s,f): e,R_,a=ck(f,[(S5,(6.6,-9.5,1.6),(1.1,8,3.3),58),(352,(5.8,-8.8,1.2),(1.0,1.5,2.7),57),(S5c,(5.2,-8.0,.9),(.9,1.0,2.5),56)],hand=1.3); return e,sh(R_,e,f),a
@shot(S5c,S6)
class Valley:                                                                      # "In the night, the whole thing had fallen into the valley."
    def act(s,f):
        dusk(.15); HZ['d']=330; c=klerkpos(f); common(f,(0,by(f)-75,3)); lamps(.02,0); children(None,f,False); klerk(f,'shock__',(0,-40,-35)); keylight((-60,-10,70),(0,-50,-45),900000,'#f2ead8',34); keylight((-10,14,20),(.5,.6,3),9000,'#dbe7f2',8,KEY2); return dict(vols=[fog(f,-40,9,.035)],focus=25)
    def cam(s,f): e,R_,a=ck(f,[(S5c,(3.6,10.5,7.0),(-.4,-14,-2.0),58),(392,(3.4,2.5,12.5),(-.4,-34,-11),62),(S6,(1.0,-14,12.5),(0,-80,-9.5),66)],hand=1.0,s=2); return e,sh(R_,e,f,.006),a
@shot(S6,S7)
class Closer:                                                                      # "And behind me, the legs came closer."
    def act(s,f):
        dusk(.05); HZ['d']=120; c=P0; p,M=common(f,(0,by(f)-60 if f<470 else -14,3 if f<470 else 1)); children(M,f,False); lamps(1.0,.55); LF_.data.energy=24000; fc='shock__' if f<449 else 'worried__l' if f<458 else 'worried__' if f<472 else 'scream__' if f<488 else 'shock__'; back=ramp(f,450,462)-ramp(f,472,480); tg=lerp((0,-30,-6),(-14,14,6),back) if f<486 else look_at_lamps(M); klerk(f,fc,tg,1.0); keylight((-5,-13,9),(.5,.6,4),5200,'#e6eef6',6); return dict(vols=IM.dust(f,8),focus=10)
    def cam(s,f): e,R_,a=ck(f,[(S6,(6.8,-11.6,3.4),(2.5,6,6.6),62),(472,(5.2,-11.2,2.4),(1.9,6,7.2),64),(488,(4.4,-11.0,2.1),(.2,6,7.6),66),(S7,(3.8,-10.8,1.9),(-.2,6,7.9),67)],hand=1.3,s=3); return e,sh(R_,e,f,.014),a
@shot(S7,S7b)
class Bend:                                                                        # "It bent down, and it honked."
    def act(s,f):
        dusk(.15); HZ['d']=130; p,M=common(f,(P0[0],P0[1],3.4)); children(M,f,False); hb=math.sin(math.pi*clamp((f-540)/9)); lamps(1.0-.45*ramp(f,526,540)+.35*hb,.8*(1-ramp(f,515,532)),1-.95*ramp(f,512,532)); klerk(f,'shock__',look_at_lamps(M)); keylight((-14,-12,12),(.5,3,5),6500,'#e6eef6',8); return dict(vols=IM.dust(f,6),focus=13)
    def cam(s,f): e,R_,a=ck(f,[(S7,(-5.8,-12.5,2.6),(-.3,7,8.8),64),(534,(-5.2,-12.0,3.0),(-.2,4,5.8),60),(S7b,(-4.8,-11.0,3.2),(-.1,4,5.4),58)],hand=1.1,s=4); return e,sh(R_,e,f),a
@shot(S7b,S8)
class Softly:                                                                      # "Really, really softly."
    def act(s,f):
        dusk(.30); HZ['d']=80; p,M=common(f,(P0[0],P0[1],3.4)); children(M,f,False); u=.5+.5*math.sin((f-549)/30*3.0); lamps(.40+.10*u,.0,.004); fc='worried__' if f<566 else 'worried_o_' if f<572 else 'mouthSmall__' if f<596 else 'mouthSmall__u'; tg=look_at_lamps(M); klerk(f,fc,tg); keylight((2.5,8,6.4),(.5,.6,4.4),1500+300*u,'#ffd9a6',5); return dict(vols=[fog(f,-20,5,.04)],focus=6,haze=dict(HZ,skyk=1.0))
    def cam(s,f): return ck(f,[(S7b,(-4.6,5.6,4.7),(.4,.4,4.1),56),(585,(-4.1,5.2,4.5),(.4,.5,4.2),52),(S8,(-3.8,5.0,4.4),(.4,.5,4.3),51)],hand=1.0,s=5)
@shot(S8,S8b)
class Windows:                                                                     # "Then I saw the windows."
    def act(s,f):
        dusk(.45); HZ['d']=170; p,M=common(f,(P0[0],-20,3.4)); inside(5000); children(M,f); lamps(.45,.0,.02); klerk(f,'shock__',A(M@V((-4.4,0,6.4))) if f>612 else lerp(look_at_lamps(M),A(M@V((-4.4,0,6.4))),ramp(f,603,612))); keylight((-24,-12,22),(-2,14,14),9000,'#ffd9a6',10); keylight((-6,-10,8),(.5,.6,4.4),2600,'#ffe6c4',5,KEY2); return dict(vols=[],focus=12,haze=dict(HZ,skyk=1.0))
    def cam(s,f): return ck(f,[(S8,(-12.5,12.5,8.0),(-3.4,16.5,16.5),68),(S8b,(-15.5,15.0,26.4),(-4.2,19.6,24.9),62)],hand=1.0,s=6)
@shot(S8b,S8e)
class Class:                                                                       # "My whole class was up there, waving."
    def act(s,f):
        dusk(.6); HZ['d']=200; p,M=common(f,(P0[0],-20,3.4)); inside(3500); LR_.data.energy=9000; children(M,f); lamps(.45,.0,.02); klerk(f,'shock__',(-14,18,16)); keylight(tuple(M@V((-16,1,9))),tuple(M@V((-3,4.5,6))),6500,'#ffe2ba',7); return dict(vols=[],focus=9)
    def cam(s,f):
        M=BU.M; q=keyf(f,[(S8b,[-16.4,3.6,5.6]),(S8e,[-13.6,5.4,6.5])],'l'); t_=keyf(f,[(S8b,[-3,4.2,6.7]),(S8e,[-3,4.9,6.5])],'l'); w=noise1(f/30,5)*.05; return cam_(A(M@V((q[0],q[1]+w,q[2]+w))),A(M@V(tuple(t_))),56)
# ==== it walks over the valley in the first sun; its feet are down in the fog
_fl=fl; fl=lambda x,y:-20.5 if NOW[0]>=S10 else _fl(x,y)
BY2=lambda f:-52-.50*(f-S10); OF2=[(-9,-17),(9,-17),(-14,-1),(14,-1),(-13,16),(13,16)]; NOW[0]=S10; W2=Walker(plan([[782,810],[768,796,824],[766,794,822],[780,808],[785,813],[771,799,827]],15,BY2,OF2,0,7)); NOW[0]=0
SUNB=lamp('SUN',(0,0,0),'#ffb46a',.0001,2,(.55,.62,-.24)); b=B(); b.blob((0,0,0),(30,30,30),glow('sunball','#ffd08a',26),4,0); SUNO=put(b.obj('sunball'),(-360,-400,92))[0]; SUNO.hide_render=True
@shot(S10,S10e)
class Sunrise:                                                                     # "It was never late."
    def act(s,f):
        [setattr(o,'hide_render',False) for o in VALY]; dusk(1.0); HZ['d']=420; SUNO.hide_render=False; SUNB.data.energy=5; [setattr(o,'hide_render',True) for o in PEBO]; y=BY2(f); BU.kn=None; BU.ku=.8; q=(f-S10)/30; pz=17+.5*math.sin(q*6.2); M=bus(f,W2,(0,y,pz),.0,.03+.015*math.sin(q*6.2+1),.03*math.sin(q*3.1),(0,y-90,0)); G['both']=1; inside(7000); children(M,f); G['both']=0; lamps(.6,.15,.1); KEY_.hide_render=True; keylight((60,-20,40),(0,y,18),60000,'#b8c4ea',30,LF_); LR_.data.energy=1; K.solve(rest(),(0,60,0),0); K.show(False); return dict(vols=[fog(f,-13,7,.10,(1.25,.80,.50),(.50,.36,.42))],focus=60)
    def cam(s,f): return ck(f,[(S10,(49,-10,20),(-3,-60,13),58),(S10e,(45,-17,17.5),(-4,-73,14),57)],hand=1.0,s=8)
PEBO=[o for o,*_ in PEB]
EYEA.node_tree.nodes['Principled BSDF']; INLIT.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.6
if G.get('range',(0,))[0]>=S10: G['walker']=W2
if G.get('check'): check(*G.get('range',(S5,S8e)))
