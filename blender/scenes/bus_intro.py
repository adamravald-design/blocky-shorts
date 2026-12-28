# "The School Bus Had Legs", pictures 0-257, 288-329 and 830-849 (30 a second): A behind him, a claw slams down on "late"; we look up; his face when the next leg lands on "legs"; from the side the legs come out of the fog one by one and the bus stops.
G['world']='world_bus.py'; G.setdefault('exp',.35); G.setdefault('sat',1.08)
# ==== world
exec(compile(open(HERE+'/scenes/bus_lib.py',encoding='utf-8').read(),'bus_lib','exec'))
C1,C2,C3,C4,C5,C6,C7,C8=88,129,234,258,288,330,830,850; END=C6                                                               # the cuts
def keep(x,y,r):
    if r<3 and r!=1.6 and math.hypot(x+32.5,y+38.5)<26: return False
    if r<3: return not(-21<x<17 and -38<y<100) and all(math.hypot(x-a,y-b)>5+r for a,b in((10,-12),(-32.5,-38.5)))
    if -38<y<100 and -21-r<x<(20 if y<16 else 17)+r: return False                          # the way of the bus, the stop
    for (cx,cy),(tx,ty),L in(((10.2,-12.5),(4.5,20),60),((-32.5,-38.5),(3,8),64)):
        d=nrm(A([tx-cx,ty-cy])); u=(x-cx)*d[0]+(y-cy)*d[1]; w=abs((x-cx)*d[1]-(y-cy)*d[0])
        if math.hypot(x-cx,y-cy)<7+r*.6 or (0<u<L and w<r*.9+2+.36*u): return False
    return True
world(keep)
W=Walker([[(None,0,-14,20),(60,78,-15,11),(138,156,-14,1),(180,196,-13,-10),(298,313,-13,-25)],
          [(None,0,8.6,16.5),(-30,27,2.7,9.6,7.6),(80,100,4.1,-1.2,10),(167,184,5.6,-14,9),(309,325,2.5,-22,4.5)],
          [(None,0,-18,44),(32,50,-18,37),(150,168,-18,20),(190,206,-17,7),(306,321,-17,-6)],
          [(None,0,14,39),(44,63,15,32,4.5),(126,144,9,21),(186,202,7.0,11.5),(293,308,9.0,-1)],
          [(None,0,-15,62),(70,90,-15,53),(158,176,-15,38),(197,213,-15,27),(315,329,-15,14)],
          [(None,0,13,59),(94,113,12,50),(172,190,10,37),(204,219,9.5,28),(301,316,10,14)]])
W.own={1:(27,[(-9,[7.5,15,6.7]),(0,[7.5,15,7.0]),(9,[6.4,13.4,8.3]),(19,[3.0,9.9,7.0])])}       # the first claw starts exactly as in the picture the owner chose, swings over and comes down
RUN=Walk([(278/30,(11,-3.8,.13)),(304/30,(11.6,-18,.13)),(334/30,(7.0,-34.5,.13))],'run',soft=.12)
def klerkpos(f):                                                                   # he only moves while he is in the air
    P=[(-90,(9.0,0.0)),(28,(9.0,0.0)),(37,(9.15,-1.15)),(101,(9.15,-1.15)),(110,(9.5,-2.2)),(145,(9.5,-2.2)),(153,(10.3,-2.9)),(185,(10.3,-2.9)),(193,(11.0,-3.8)),(400,(11.0,-3.8))]
    if f>=278: return tuple(RUN.at(f/30)[1][:2])
    for (a,p),(b_,q) in zip(P,P[1:]):
        if a<=f<=b_: return lerp(p,q,(f-a)/(b_-a))
IM=Impacts(W,klerkpos,[RUN.at(f/30)[1] for f in range(278,334)])
def body(f):                                                                       # where the bus is: place, yaw, pitch, roll
    y=keyf(f,[(-10,[42.6]),(40,[41]),(88,[37]),(129,[32.5])],'s')[0] if f<129 else 32.5-23.5*(lambda u:u*u*(3-2*u)*.55+u*.45 if False else (1-(1-u)**1.8)*.35+.65*u*u*(3-2*u))(clamp((f-126)/92)); y=y if f<129 else min(32.5,y)
    d=max(0,f-292); y-=.34*d*d/(d+9); x=keyf(f,[(60,[-1]),(205,[-4]),(292,[-4]),(330,[-2])])[0]; z=keyf(f,[(20,[25]),(84,[21.5]),(130,[24]),(160,[25]),(200,[24.5]),(222,[23]),(234,[23]),(251,[17.5]),(284,[17.5]),(304,[23.5]),(330,[23])])[0]; pt=keyf(f,[(24,[.26]),(80,[.36]),(130,[.24]),(196,[.14]),(214,[.05]),(228,[.10]),(250,[.02]),(290,[.05]),(312,[.22])])[0]
    return A([x,y,z]),keyf(f,[(0,[-.10]),(130,[-.02]),(215,[.03])])[0],pt,keyf(f,[(0,[.05]),(120,[0.0]),(234,[0.]),(251,[.07]),(284,[.07]),(302,[0.])])[0]
def blinkl(f,f0,n=9): u=(f-f0)/n; return 1-math.sin(math.pi*u)**.7 if 0<u<1 else 1.0   # the lamps close and open like eyes
HOPS=((28,9,.75),(101,9,1.0),(145,8,.55),(185,8,.6))
def klerk(f,face,tgt,yaw=math.pi+.25,lk=1.0):
    t=f/30; p=rest(); up=sum(hop(f,*h) for h in HOPS); land=sum(punch(f,h[0]+h[1],7) for h in HOPS); fear=max(ramp(f,28,33)-.55*ramp(f,46,64)-.40*ramp(f,72,86),ramp(f,101,105)-.45*ramp(f,120,150),.9*(ramp(f,145,149)-ramp(f,160,172)),.9*(ramp(f,185,189)-.7*ramp(f,200,214))); tr=.02*math.sin(f*2.3)*(1 if f>40 else 0)
    p=lean(p,-7-5*fear+9*land+1.0*math.sin(t*2.1),1.2*math.sin(t*1.1)); q=arm(p,'L',(.35,-.35,-.8)); q=arm(q,'R',(.3,-.3,-.8)); w=arm(arm(p,'L',(.95,-.22,.55+tr*3)),'R',(.95,-.22,.45-tr*3)); p=mix(q,w,clamp(fear))
    if up>0: k_=max((math.sin(math.pi*u)**.8*(1-smooth(clamp((u-.55)/.38))) for u in((f-h[0])/h[1] for h in HOPS) if 0<u<1),default=0.0);   # the legs are straight again before he lands
    if up>0: p['lL']=rx(.30*k_)@p['lL']; p['lR']=rx(-.22*k_)@p['lR']
    c=klerkpos(f); loc=A([c[0],c[1],fl(c[0],c[1])]); p=lookat(p,loc,yaw,tgt,lk); bag(.10*up-.10*land,.10*up); act(K,loc,yaw,p,face,up); return loc
def look_at_lamps(M): return A(M@V((0,-18.4,3.0)))
def common(f,aim,fear=1.0):
    p,yw,pt,rl=body(f); M=bus(f,W,p,yw,pt,rl,aim); buslight(p); IM.pose(f); IM.shiver(f); return p,M
@shot(-2,C1)
class Behind:                                                                      # "My school bus was late. Then I saw why."
    def act(s,f):
        c=klerkpos(f); lp=(c[0]-3+2.0*ramp(f,50,70),c[1]-6+4*ramp(f,50,70),2.0+2*ramp(f,50,70)); p,M=common(f,lp); lamps(blinkl(f,52,10)*(1+.35*ramp(f,64,84)),1-.25*ramp(f,60,84)); klerk(f,'shock__',look_at_lamps(M)); keylight((17,-16,12),(9,0,4.2),900,'#cfe0ee',6); return dict(vols=IM.dust(f,8),focus=12)
    def cam(s,f):
        e,R_,a=ck(f,[(-2,(10.2,-12.5,4.6),(4.5,20,13.2),64),(27,(10.0,-12.0,4.6),(4.3,20,13.6),63),(50,(9.8,-11.4,3.9),(2.8,20,14.6),62),(88,(9.0,-9.8,2.4),(1.9,19,17.2),61)],hand=1.0); return e,R_@rx(W.shake(e,f)*math.sin(f*2.4))@ry(W.shake(e,f)*.7*math.sin(f*1.9+1)),a
@shot(C1,C2)
class Face:                                                                        # "It had legs."
    def act(s,f):
        c=klerkpos(f); p,M=common(f,(c[0],c[1],4.4)); lamps(.08,.0); fc='shock__' if f<101 else 'scream__' if f<118 else 'shock__'; klerk(f,fc,look_at_lamps(M),math.pi-.10,.62); keylight((3,14,10),(9,-1,4.4),5200,'#fff0e2',6); return dict(vols=IM.dust(f,8,(0,-1,9)),focus=9)
    def cam(s,f):
        e,R_,a=ck(f,[(C1,(7.4,10.0,2.5),(7.6,-1.4,4.9),53),(101,(7.5,9.4,2.5),(7.35,-1.4,4.7),54),(C2,(7.8,8.4,2.7),(7.8,-2,4.6),52)],hand=1.2,s=3); return e,R_@rx(W.shake(e,f,.016)*math.sin(f*2.4))@ry(W.shake(e,f,.016)*.7*math.sin(f*1.9+1)),a
@shot(C2,C3)
class Side:                                                                        # "They came out of the fog, one by one, and stopped right at my stop."
    def act(s,f):
        c=klerkpos(f); y_=body(f)[0][1]-18.5; p,M=common(f,(lerp([c[0]-1],[1.0],ramp(f,165,205))[0],min(c[1]-1,y_-17),2.0)); lamps(1.0,1.0); klerk(f,'shock__',look_at_lamps(M)); keylight((-6,-22,12),(9,0,4.2),2200,'#cfe0ee',6); t=f/30
        return dict(vols=IM.dust(f,12)+[dict(kind='wall',y=G.get('wy',26),h=46,len=150,z0=-2,lo=(-70,6,-6),hi=(60,95,44),t=t,move=(.12,.35,-.05),scale=20,amount=1.0,k=G.get('wk',.065),steps=34,lit=(.52,.60,.64),shade=(.36,.44,.49),sd=5)],focus=40)
    def cam(s,f):
        e,R_,a=ck(f,[(C2,(-34,-38,5.6),(3.4,12,14.5),60),(180,(-32.5,-38.5,5.0),(3.0,8,14.6),61),(250,(-31,-39,4.4),(2.4,4,14.8),62)],hand=1.0,s=7); return e,R_@rx(W.shake(e,f,.012)*math.sin(f*2.4))@ry(W.shake(e,f,.012)*.7*math.sin(f*1.9+1)),a
# ==== the door opens: warm light falls down on him
_sp=bpy.data.lights.new('door','SPOT'); _sp.color=srgb('#ffc079')[:3]; _sp.energy=1; _sp.spot_size=math.radians(36); _sp.spot_blend=.8; _sp.shadow_soft_size=1.2; DSP=bpy.data.objects.new('door',_sp); col.objects.link(DSP); DSP.visible_camera=False
@shot(C3,C4)
class Door:                                                                        # "The door opened,"
    def act(s,f):
        c=klerkpos(f); y_=body(f)[0][1]-18.5; o_=ramp(f,238,247); BU.open=o_+.10*math.sin((f-247)*.55)*math.exp(-max(0,f-247)/6)*(f>247); p,M=common(f,(1.0,min(c[1]-1,y_-17),2.0)); lamps(1.0,.6); klerk(f,'shock__',A(M@V((4.4,-9,5)))); d=M@V((3.6,-9.1,6.8)); DSP.location=d; DSP.rotation_euler=(V((c[0]-.5,c[1],3))-d).to_track_quat('-Z','Y').to_euler(); _sp.energy=1+90000*o_; keylight((20,-16,10),(11,-4,4),1500,'#cfe0ee',6); return dict(vols=IM.dust(f,6),focus=12)
    def cam(s,f): e,R_,a=ck(f,[(C3,(19.3,-6.4,1.7),(6.0,-1.2,12.6),66),(C4,(18.4,-6.1,1.9),(5.2,-1.0,12.4),62)],hand=1.1,s=9); return e,sh(R_,e,f),a
def sh(R_,e,f,a=.010): return R_@rx(W.shake(e,f,a)*math.sin(f*2.4))@ry(W.shake(e,f,a)*.7*math.sin(f*1.9+1))
@shot(C5,C6)
class Run:                                                                         # "so I ran."
    def act(s,f):
        t=f/30; p_,loc,yaw=RUN.at(t); BU.open=1-ramp(f,288,300); p,M=common(f,(loc[0],loc[1]-2,1.0)); lamps(1.0,.30,.16); bag(.14*abs(math.sin(t*12)),.10+.08*math.sin(t*12)); back=ramp(f,306,313)-ramp(f,319,326); p_=head(p_,58*back,-10*back); act(K,loc,yaw,p_,'scream__' if f<306 else 'worried__l' if f<320 else 'scream__'); keylight((loc[0]-6,loc[1]-14,9),(loc[0],loc[1],3.6),8000,'#e6eef6',7); return dict(vols=IM.dust(f,8),focus=10)
    def cam(s,f):
        c=RUN.at(f/30)[1]; g=(f-C5)/(C6-C5); e=A([c[0]-1.8+1.0*g,c[1]-10.6-.8*g,1.9+.10*math.sin(f*.55)]); return e,sh(rot_(e,A([c[0]-2.7+.5*g,c[1]+4,7.0+.4*g]),.02*math.sin(f*.3)),e,f,.014),math.radians(68)
# ==== the next stop, the next child: the last picture runs straight into the first one
GIRL=Person('c4',.84,'GIRL'); b=B(); b.box((0,0,0),(1.7,.85,2.0),mat('bagr','#c8362e',.8)[0]); b.box((0,.5,-.35),(1.3,.35,1.0),mat('bagr2','#f0b63c',.8)[0]); GIRL.extra=[['torso',mk(b,'bagr'),BAGM]]; GIRL.show(False); KL=K
@shot(C7,C8)
class Next:                                                                        # ... and the story starts again
    def act(s,f):
        global K; g=f-C8; K=GIRL; KL.show(False)
        try: r=[q for q in SHOTS if type(q).__name__=='Behind'][0].act(g)
        finally: K=KL
        return r
    def cam(s,f): return [q for q in SHOTS if type(q).__name__=='Behind'][0].cam(f-C8)
if G.get('check'): check(*G.get('range',(0,END)))
