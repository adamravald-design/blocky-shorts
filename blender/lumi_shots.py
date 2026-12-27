# "Never Take Your Hand Off The Window": every shot, word by word. Runs after film.py.
cut=lambda i:W(i)-.07                                                          # a cut falls just before the word
def tw(t,K):                                                                  # a value that moves between places, soft at both ends of every move
    if t<=K[0][0]: return np.asarray(K[0][1],float)*1.0
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<b: w=smooth((t-a)/(b-a)); return np.asarray(x,float)*(1-w)+np.asarray(y,float)*w
    return np.asarray(K[-1][1],float)*1.0
def seq(t,K):                                                                 # the last entry whose time has come
    r=K[0][1]
    for a,v in K:
        if t>=a: r=v
    return r
def life(t,k=.6,name='Idle_Loop',base=None,seed=0):                           # breathing and small sways, feet planted
    q=move(name,t+seed*1.7); r=dict(base) if base else rest(); 
    for j in('T','H','aL','aR'): r[j]=slerp(r[j],q[j],k) if base is None else r[j]@slerp(I3,move(name,0)[j].T@q[j],k)
    r['T']=rx(.010*math.sin(t*2.1+seed))@r['T']; return r
def look(p,n,loc,yaw,tg,w=1.0,ymax=78,pmax=38,roll=0):                         # turn the head (from the neck) to a place in the world
    a=who(n); J=a.solve(p,loc,yaw); T=J['torso'][:3,:3]/a.k; h=(J['head']@np.array([0,0,.6,1]))[:3]; d=T.T@(np.asarray(tg,float)-h); y=clamp(math.atan2(d[0],-d[1])/D2,-ymax,ymax); q=clamp(math.atan2(-d[2],math.hypot(d[0],d[1]))/D2,-pmax,pmax); return head(p,y,q,roll,w)
LOCS={}
def spot(key,n,side,tg,loc,yaw,slide=(0,1,0),base=None):                       # where to stand so that the palm lies exactly on a place; worked out once, feet stay there
    if key not in LOCS: LOCS[key]=who(n).reach(base or rest(),side,tg,loc,yaw,slide=slide)[1]
    return LOCS[key]
def touch(p,n,side,tg,loc,yaw,w=1.0): return who(n).reach(p,side,tg,loc,yaw,w)[0]
def cam(): return CAM['p']
def gw(t,x,z,size=1.0,on=0.0,off=1e9,down=False,back=2.2,el=None,curl='flat',fan=None,wall=.06,y=0.0,tilt=.05,stag=.045,side=1):
    """A giant hand on the window glass: comes in, the fingers land one after another from t=on; lifts from t=off. x,z: the wrist."""
    s=-1 if down else 1; a=ramp(t,on-.28,on+.02)*(1-ramp(t,off+.12,off+.55)); o=(1-a)*back; pw=[clamp((t-on-stag*k)/.09)*(1-clamp((t-off-stag*.6*(4-k))/.12)) for k in(3,2,1,0,4)]
    h=dict(w=(x,y-.95*size-o,z-s*(1-a)*.6),z=(0,tilt-.18*(1-a),s),y=(0,1,0),curl=curl,spread=1.0,fan=fan,size=size,press=((0,-1,0),wall-y),pressw=pw)
    if el is not None: h['el']=el
    return h
REST=lambda sd,p,sh=None:dict(w=p,z=(0,-.25,-1),y=(-1 if sd=='L' else 1,0,0),curl='relax')
Kx=0.0
# How far the picture moves up, so that no mouth sits behind the spoken word (words stand at .61-.68 of the height). Measured with film_check.py.
DRIFT.update({'21':.35,'8':.3})
FRAME.update({'27':[(65.0,0),(65.7,-.03),(66.5,-.09),(67.0,-.08),(67.5,0)],'2':[(4.6,0),(5.3,.05),(6.4,.055)],'4':[(9.0,.02),(9.7,.085),(10.7,.11),(11.05,.175),(11.8,.18)],'10':[(24.6,0),(25.1,.20),(25.8,.26),(26.0,.18),(26.15,.12),(27.6,.15)],'11':[(28.3,0),(29.8,.13),(30.3,.10),(31.0,.06)],'13':[(33.4,.11),(33.9,.12),(34.3,.15),(34.9,.19)],
  '14':[(34.8,0),(35.3,.03),(35.6,.12),(36.3,.16),(36.7,.20),(37.0,.20),(37.6,.08),(38.2,.08)],'16':[(43.2,0),(43.6,.06),(44.2,.06)],'19':[(47.7,0),(48.3,.02),(49.2,.01),(49.6,.09),(50.1,.11)],'31':[(77.4,0),(77.9,.03),(78.3,.04),(78.6,.03),(78.95,.07)],'33':[(85.0,0),(85.55,.08),(87.25,.125)],
  '36a':[(95.7,.02),(97.6,.035),(98.4,.08)],'40':[(105.1,.01),(105.6,.045),(106.2,.045),(106.6,.02),(107.5,.02),(108.1,.15),(108.5,.16)],'45a':[(123.6,.02),(124.2,.075),(124.4,.08)],'49a':[(133.4,0),(134.05,.25),(134.85,.30),(135.1,.18),(136.2,.18),(136.5,.035),(138.4,.04)]})
# ---------------------------------------------------------------- 1. from his face, along the arm, to the thing that owns it
def s1(t):
    fly(t,[(0,(.12,-5.7,4.75),(-.05,0,4.6),38),(1.15,(.05,-4.75,4.8),(-.05,0,4.65),38),(1.65,(1.2,-9.6,5.0),(1.4,0,5.2),44),(2.75,(-5.6,-25.5,3.6),(4.0,0,8.3),50),(3.8,(-6.3,-27.2,3.3),(4.3,0,8.7),50)])
    yaw=0; tg=(-2.05,.13,4.5); L=spot('s1','kit','R',tg,(-.02,1.4,0),0); p=life(t,.3); p=lean(p,-5,0,0); p=arm(p,'L',(.75,.25,-.55)); p=head(p,2*math.sin(t*9),-4); put('kit',touch(p,'kit','R',tg,L,0),L,0,'scream__')
    giant_at(t,dict(foot=(9.3,-6.4,0),shoulder=(8.4,-7.2,10.6),headp=(5.4,-9.6,11.4),look=(-3.5,-22,6.5),mouth=.8,roll=.12,hands={'R':gw(t,-.02,.15,1.35,on=-1,el=(6,-9,3.5),fan=(-44,-17+.8*math.sin(t*3),17,44)),'L':dict(w=(12.4,-10.5,4.6),z=(-.1,-.4,-1),y=(-1,0,0),curl='claw')}))
    frost('K',warm=[(-2.05,4.5,.8),(.0,4.7,1.5)]); light('key',(-7,-11,10),(0,0,4.6),620,'#a9ccff',4); light('rim',(14,-2,17),(8,-6,10),2600,'#3dffb0',7); light('fill',(-14,-26,20),(6,-6,9),3200,'#a9ccff',8)
    snowfall(t,keep=OUT)
shot('1 his face',0,cut(17),['ground','back','aurora','street','tobias','house','kroom','lroom','hall'],exp=.05)(s1)
# ---------------------------------------------------------------- 2. inside: the hand lands, the face comes out of the dark
def s2(t):
    a,b=cut(17),cut(26); fly(t,[(a,(8.4,4.5,4.7),(-.1,1.75,4.55),50),(W(21)-.1,(8.1,4.45,4.75),(-.2,1.7,4.6),50),(W(24),(6.9,4.3,4.9),(-.2,1.55,4.85),52),(b,(6.6,4.25,4.9),(-.2,1.55,4.85),52)],shake=.25*math.exp(-6*abs(t-W(21)-.1)) if t>W(21) else 0)
    yw=104*D2; tg=(-.35,.13,3.9); L=spot('s2','kit','R',tg,(.2,3.12,0),yw,slide=(0,1,0)); p=life(t,.4); p=touch(p,'kit','R',tg,L,yw); w=ramp(t,W(21)-.05,W(21)+.14); c=ramp(t,W(24),W(24)+.2); p=look(p,'kit',L,yw,(-1.2,-1,5.5),1-c); p=look(p,'kit',L,yw,cam(),c); p=lean(p,-6*w,0,0); p=touch(p,'kit','R',tg,L,yw)
    put('kit',p,L,yw,seq(t,[(0,facekey('worried',t)),(W(21)+.04,facekey('shock',t)),(W(24)+.05,'scream__')]))
    h=tw(t,[(W(21)+.15,(-6.6,-11.5,3.8)),(W(25)+.1,(-4.6,-3.1,6.5))]); s_=h+A3(-.7,-4.2,-2.2); giant_at(t,dict(foot=(-4,-18,-1),shoulder=s_,headp=h,look=(1.8,4.5,4.6),mouth=float(tw(t,[(W(24),.05),(W(25)+.35,.85)])),roll=.12,hands={'R':gw(t,.30,-.1,1.0,on=W(21)+.02,el=(4,-7,-2)),'L':dict(w=(-7.5,-2.2,1.5),z=(0,.3,1),y=(0,1,0),curl='claw')}))
    frost('K',warm=[(-.35,3.9,1.0),(-1.6,5.6,1.5*ramp(t,W(24)-.2,W(25)+.3))],amount=.85); light('key',(6.5,8.5,8.5),(.2,3,4.6),430,'#ffffff',2.5); light('rim',(-9,-4.0,10),(-3,-5.5,6.5),420,'#9fcaff',4); light('fill',(4.4,-4.5,11),(-3,-5.5,6.5),260,'#3dffb0',4); snowfall(t,box=16,center=(0,-9.5,5),keep=OUT)
shot('2 the other side',cut(17),cut(26),['ground','back','aurora','house','kroom'],sky='inside')(s2)
# ---------------------------------------------------------------- 3. the ice melts, it leaves; out through the window after it
def s3(t):
    a,b=cut(26),cut(39); m=ramp(t,W(28),W(32)+.3); off=W(33)-.05
    fly(t,[(a,(-1.75,-4.6,4.55),(.12,.4,4.35),40),(W(31),(-1.6,-3.9,4.5),(.08,.4,4.3),40),(W(33)-.02,(-1.5,-3.6,4.5),(.05,.4,4.25),40),(W(34)+.02,(3.4,-5.0,5.4),(-2.0,-4,5.5),48),(W(35),(8.0,-13.0,7.0),(-6,-9,7.0),52),(W(37)+.1,(-9.0,-24.5,5.0),(-23.5,-5,6.6),50),(b,(-10.4,-24.8,4.8),(-24.2,-5,6.6),50)])
    tg=(-.75,.13,4.05); L=spot('s3','kit','R',tg,(.45,2.0,0),0); p=life(t,.4); p=look(p,'kit',L,0,(-.6,-2,4.6) if t<off else (-9,-9,6)); put('kit',touch(p,'kit','R',tg,L,0),L,0,seq(t,[(0,facekey('nervous',t)),(W(29)+.1,facekey('shock',t))]))
    q=ramp(t,off+.1,W(37)+.3); x0,x1=-2.0,-19.8; body=A3(x0+(x1-x0)*q,-10.5+.5*q,0); yw=float(tw(t,[(off,math.pi),(off+.5,1.5*math.pi),(W(36)+.1,1.5*math.pi),(W(38),2*math.pi-.35)])); f_=A3(math.sin(yw),-math.cos(yw),0); hd=body+f_*3.3+A3(0,0,8.6+.35*math.sin(q*9)*(1-q)); lk=hd+f_*12+A3(0,0,-2.5); on2=W(38)+.05
    r=gw(t,-.75,.2,1.0,on=-1,off=off,el=(5,-9,1),fan=(-40,-17,17,40)); c_=dict(w=tuple(body+A3(-1.5,4.6,4.2)),z=(-.5,.1,-1),y=(0,-1,0),curl='relax',size=1.0)
    G2=gw(t,-28.2,1.2,1.0,on=on2,el=(-22,-9,3)); H=lambda x:dict(hands={'R':x,'L':x})
    if t>off+.28: r=gmix(H(r),H(c_),ramp(t,off+.28,W(36)))['hands']['R']
    if t>W(37)-.15: r=gmix(H(c_),H(G2),ramp(t,W(37)-.15,W(38)-.05))['hands']['R']
    sd=rz(yw)@A3(1,0,0); l=dict(w=tuple(body+sd*4.6+f_*1.6+A3(0,0,3.8+.5*math.sin(q*9))),z=(0,-.15,-1),y=tuple(-sd),curl='relax')
    giant_at(t,dict(foot=body-f_*1.0,shoulder=body+f_*.9+A3(0,0,9.4),headp=hd,look=lk,mouth=.25+.5*ramp(t,W(38)-.1,W(38)+.2),roll=.1*math.sin(t*5)*q*(1-q)*3,hands={'R':r,'L':l},wind=.35+.8*q*(1-q)*2,yaw=yw))
    put('girl',touch(life(t,.4,seed=3),'girl','R',(-28.9,.13,4.0),spot('g28','girl','R',(-28.9,.13,4.0),(-28,1.8,0),0),0),LOCS['g28'],0,facekey('shock' if t>on2-.3 else 'worried',t,seed=3))
    frost('K',warm=[(-.75,4.05,.55+1.6*m),(.15,4.75,.9)],drip=1.6*ramp(t,W(29),W(33)+.2)); light('key',(-3.4,-5.5,8),(-.2,1,4),300*(1-ramp(t,W(33),W(35))),'#bcd6ff',2.5); light('rim',(-10,-16,16),(-14,-8,6),2400*ramp(t,W(33),W(35)),'#a9ccff',7); light('fill',(-34,-4,17),(-22,-8,8),1700,'#3dffb0',6); snowfall(t,keep=OUT)
shot('3 the next house',cut(26),cut(39),['ground','back','aurora','street','tobias','house','kroom'])(s3)
# ---------------------------------------------------------------- 4. never, ever
def s4(t):
    a,b=cut(39),cut(48); fly(t,[(a,(5.3,6.9,4.6),(.3,1.6,4.4),42),(W(41)-.05,(5.1,6.6,4.65),(.4,1.7,4.45),42),(W(42)+.1,(3.9,5.4,4.75),(.6,2.0,4.55),38),(W(45)+.05,(3.75,5.3,4.75),(.5,2.0,4.45),38),(W(47),(3.35,4.95,4.8),(.6,2.05,4.4),36),(b,(3.3,4.9,4.8),(.6,2.05,4.4),36)])
    yw=118*D2; tg=(-.9,.13,3.95); L=spot('s4','kit','R',tg,(.4,2.6,0),yw); p=life(t,.45); p=look(p,'kit',L,yw,cam()); sh=math.sin((t-W(41))*13)*ramp(t,W(41),W(41)+.1)*(1-ramp(t,W(43),W(43)+.2)); p=head(p,0,0,0,0); p['H']=p['H']@rz(.20*sh); p=lean(p,7*ramp(t,W(45),W(47)),0,0); q=ramp(t,W(43)-.05,W(43)+.15)*(1-ramp(t,W(47)+.5,W(47)+.8)); p=arm(p,'L',(.22,-.62,.55),q)
    put('kit',touch(p,'kit','R',tg,L,yw),L,yw,facekey('angryTalk' if W(41)<=t<W(44) else 'worried',t,True))
    giant_at(t,dict(foot=(-5,-17,0),shoulder=(-4.6,-10.5,6.5),headp=(-3.6,-7.6,7.9),look=(1,4,4),mouth=.1,roll=-.08,hands={'R':gw(t,-.15,.0,1.0,on=-1,el=(4,-8,-2)),'L':dict(w=(-9,-4,2),z=(0,.2,1),y=(0,1,0),curl='claw')}))
    frost('K',warm=[(-.9,3.95,.75)]); light('key',(6.0,5.5,8.2),L+A3(0,0,4.5),420,'#fff0dc',2.5); light('rim',(-7,-5,10),(-3,-8,7),420,'#9fcaff',4); snowfall(t,box=16,center=(0,-9.5,5),keep=OUT)
shot('4 never',cut(39),cut(48),['ground','back','aurora','house','kroom'],sky='inside')(s4)
# ---------------------------------------------------------------- 5. Tobias did
def s5(t):
    a,b=cut(48),cut(55); up=2.9*ramp(t,W(52),W(54)+.15); O_['T_sash'].location.z=up; hk=W(50)-.1
    fly(t,[(a,(TX+.7,-8.6,4.9),(TX-.1,.2,4.4),44),(W(49)+.25,(TX+.55,-8.0,4.9),(TX-.1,.2,4.4),44),(W(51),(TX+.25,-6.8,4.3),(TX+.0,.3,4.0),48),(b,(TX+.05,-4.4,4.6),(TX,.8,4.5),50)])
    pull=ramp(t,W(49),W(49)+.18); tg=(TX-1.35,.13,4.1); L=spot('s5','tobias','R',tg,(TX+.1,1.9,0),0); p=life(t,.4,seed=2); p=arm(p,'R',(.15,-.55,.5)); q=touch(p,'tobias','R',tg,L,0); p=mix(q,p,pull); sc_=ramp(t,W(52),W(52)+.2); p=arm(p,'L',(.5,-.2,.85),sc_); p=arm(p,'R',(.5,-.2,.85),sc_); p=lean(p,-9*sc_,0,0); p=look(p,'tobias',L,0,(TX+.3,-3,2.2 if t<W(53) else 4.6),pull)
    Lb=L+A3(0,.9*ramp(t,W(52),W(53)),0); put('tobias',p,L,0,seq(t,[(0,facekey('smug',t,seed=2)),(W(50)-.1,facekey('hollowShock',t,seed=2)),(W(52)+.1,'scream__')]))
    g=ramp(t,hk-.25,hk+.1); 
    def lift(x,sd): return dict(w=(TX+x,-1.75-.0*up,-1.4+1.35*g+up),z=(0,.42,1),y=(0,1,0),curl=((.0,.35,.75),)*4+((.3,.3,.4),),spread=.8,size=.85,thumb=12,el=(TX+x*7,-7,2.5))
    giant_at(t,dict(foot=(TX,-18,0),shoulder=(TX,-13.0,7.0),headp=(TX,-14.2,10.6),look=(TX,1,4),mouth=.5,hands={'R':lift(2.35,'R'),'L':lift(-2.35,'L')})); GI.show(True)
    light('key',(TX+7,-8,9),(TX,0,4.5),520,'#a9ccff',3); light('fill',(TX-7,-6,8),(TX,-1,4),260,'#4dffc0',3); light('rim',(TX+2.4,1.0,9.0),(TX,2,4.6),130,'#ffe2c0',1.5); snowfall(t,keep=OUT); bursts(t,[(W(52)+.02,(TX+x,-.6,2.1),40,3.2,.8) for x in(-2,0,2)])
shot('5 Tobias did',cut(48),cut(55),['ground','back','aurora','street','tobias','house'])(s5)
# ---------------------------------------------------------------- 6. solid ice, homework still inside
P6=Walk([(cut(55)-.6,(TX+14.5,-13.5,0)),(W(59)+.1,(TX+6.6,-6.6,0))],'walk')
def s6(t):
    a,b=cut(55),cut(68); fly(t,[(a,(TX+15,-27,9.5),(TX+1,0,7.2),46),(W(57),(TX+13.5,-25,8.6),(TX+1,0,7.0),46),(W(60),(TX+3.4,-13.5,5.4),(TX,-.5,6.2),48),(W(62)+.05,(TX+2.9,-12.6,5.2),(TX,-.5,6.0),48),(W(65)+.05,(TX+1.0,-6.0,4.7),(TX+.12,1.5,4.6),42),(b,(TX+1.0,-2.9,4.7),(TX+.12,1.5,4.6),42)])
    p,l,y=P6.at(t,life(t,.5)); p=look(p,'kit',l,y,(TX,-1,8),ramp(t,W(57),W(58))); z=.0; l[2]=s6P.z(l[0],l[1])-.02; put('kit',p,l,y,facekey('shock',t))
    light('key',(TX-20,-26,17),(TX,0,5),5200,'#ffc48a',6); light('fill',(TX+1.8,-5.5,8.0),(TX,1.8,4.5),160,'#ffffff',2); light('rim',(TX+9,6,20),(TX,2,9),1500,'#8fd0ff',5); snowfall(t,n=500,keep=OUT)
s6P=None
def p6():
    global s6P; s6P=Patch(TX+3.5,TX+16,-15.5,-4.5,ground=lambda x,y:gz(x,y)-.13); return s6P
shot('6 solid ice',cut(55),cut(68),['ground','back','street','tobias','tobice','house'],sky='morning',patch=p6,setup=lambda:steps_of(P6,1.0),prints=lambda t,D:pressed(D,t))(lambda t,D=None:s6(t))
# ---------------------------------------------------------------- 7. the school gym
def s7(t):
    a,b=cut(68),cut(75); fly(t,[(a,(6.4,-411.5,5.6),(.2,-402.0,2.0),46),(W(69)+.1,(5.9,-410.6,5.2),(.2,-401.9,1.9),46),(W(72)+.1,(2.5,-404.0,5.6),(0,-400.2,1.4),42),(b,(1.9,-403.2,5.3),(0,-400.0,1.4),40)])
    br=math.sin(t*2.4); p=rest(); p['aL']=limb((.30,.1,-1),1); p['aR']=limb((-.30,.1,-1),-1); op=t>W(74); p=head(p,16*ramp(t,W(74)-.1,W(74)+.1),-4+1.5*br); LYING('tobias',p,(0,-404.35,.98+.04*br),facekey('deadpan',t,seed=1) if op else facekey('eyesClosedTalk',t,closed='smallD' if br>0 else ''))
def LYING(n,p,loc,face): return rigid(n,p,at(*loc,rx(-90*D2)),face)            # on the back, head towards +Y, looking up
def rigid(n,p,M,face):                                                         # a person carried by something: M puts the point between the feet
    a=who(n); a.setface(face); a.solve(p,(0,0,0),0,feet=False); a.J={k:M@v for k,v in a.J.items()}; a.apply(); USED.add(n); a.show(True); return a
shot('7 the gym',cut(68),cut(75),['gym'],sky='inside',exp=.25)(s7)
# ---------------------------------------------------------------- 8-9. down the whole street, everybody has a trick
def atw(t,n,wx,side,px,pz,ex,seed=0,y=1.8,talk=False):
    tg=(wx+px,.13,pz); L=spot('w'+n+str(wx),n,side,tg,(wx-.15*(1 if px>0 else -1),y,0),0); p=life(t,.5,seed=seed); p=arm(p,'L' if side=='R' else 'R',(.35,-.2,-.9)); p=head(p,6*math.sin(t*1.7+seed),0); return put(n,touch(p,n,side,tg,L,0),L,0,facekey(ex,t,talk,seed=seed))
def s8(t):
    a,b=cut(75),cut(86); X=TX; fly(t,[(a,(-17.5,-13.5,5.4),(-27,0,4.8),52),(W(76)+.05,(-19.5,-13.2,5.4),(-29,0,4.8),52),(W(80)-.05,(-92,-12.6,5.2),(-102,0,4.8),52),(W(81)+.25,(-105.2,-9.0,4.9),(-108,.6,4.5),44),(W(84),(-107.6,-7.2,4.6),(-107.95,1,4.3),48),(b,(-107.8,-6.9,4.6),(-107.95,1,4.3),48)])
    atw(t,'girl',-28,'R',-.95,4.0,'worried',3); atw(t,'kid',-68,'L',1.1,4.1,'nervous',4); atw(t,'girl2',-88,'R',-1.0,3.9,'worried',5)
    for n,x,sd,px in(('may1',-109.62,1,-1),('may2',-106.48,-1,1)):
        q=pop(t,W(83)-.08+.08*(sd<0)); p=life(t,.5,seed=5+sd); d=(.05,-.80,-.62+.36*q); p=arm(p,'L',d); p=arm(p,'R',d); p=lean(p,-3*q,0,sd*6); L=A3(x,2.5,0); y=sd*.12; a_=put(n,p,L,y,facekey('smug' if q>.5 else 'bigHappy',t,seed=6+sd)); c=(a_.hand('L')+a_.hand('R'))/2; f=A3(math.sin(y),-math.cos(y),0); prop('Potato1' if sd>0 else 'Potato2',at(*(c+f*.12+A3(0,0,.30)),rz(y)),s=1.05)
        for k in range(4): u=((t*.8+k/4+sd*.1)%1); PUFF(c+f*.3+A3(.16*math.sin(t*3+k*2),0,.5+1.4*u),.10+.24*u,.5*(1-u)*min(1,u*5))
    for i,x in enumerate(STREET): frost(f'S{i}' if x!=TX else 'S1',warm=[(-1.0,4.0,.8)] if i!=4 else [(0,4.6,2.4)]) if x!=TX else None
    light('key',(-103,-9,10),(-108,2,4.5),620,'#ffe0bc',3); light('fill',(-50,-20,18),(-60,0,5),2200,'#a9ccff',10); light('rim',(-108,1.0,9.2),(-108,2.6,4.4),220,'#ffd9ae',2); snowfall(t,keep=OUT)
def pop(t,a,d=.16): return snap(t,a,d,.14)
PUFFS=[]; PMAT=None
def PUFF(c,r,k):                                                              # a soft little cloud (breath, steam); k = how thick
    global PMAT
    if PMAT is None:
        PMAT=bpy.data.materials.new('puff'); PMAT.use_nodes=True; nt=PMAT.node_tree; L=nt.links; o=nt.nodes['Material Output']; [nt.nodes.remove(n) for n in list(nt.nodes) if n!=o]; tr=node(nt,'ShaderNodeBsdfTransparent'); em=node(nt,'ShaderNodeEmission'); em.inputs[0].default_value=srgb('#dfeaf8'); em.inputs[1].default_value=.55; lw=node(nt,'ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; oi=node(nt,'ShaderNodeObjectInfo'); f=node(nt,'ShaderNodeMath',operation='SUBTRACT'); f.inputs[0].default_value=1; L.new(lw.outputs['Facing'],f.inputs[1]); g=node(nt,'ShaderNodeMath',operation='POWER'); L.new(f.outputs[0],g.inputs[0]); g.inputs[1].default_value=2.2; m=node(nt,'ShaderNodeMath',operation='MULTIPLY'); L.new(g.outputs[0],m.inputs[0]); L.new(oi.outputs['Alpha'],m.inputs[1]); x=node(nt,'ShaderNodeMixShader'); L.new(m.outputs[0],x.inputs[0]); L.new(tr.outputs[0],x.inputs[1]); L.new(em.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0])
    i=PUFFS_USED[0]; PUFFS_USED[0]+=1
    if i>=len(PUFFS):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1); me=bpy.data.meshes.new('puff'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(PMAT); o=bpy.data.objects.new(f'puff{i}',me); sc.collection.objects.link(o); o.visible_shadow=False; PUFFS.append(o)
    o=PUFFS[i]; o.hide_render=k<=.01; o.location=c; o.scale=(r,)*3; o.color=(1,1,1,clamp(k))
PUFFS_USED=[0]
shot('8 a trick',cut(75),cut(86),['ground','back','aurora','street','tobias','tobice','house'])(s8)

# ---------------------------------------------------------------- 10. Mom rubs their hands by the stove
FL_=FZ
def pair(t,rub=1.0,kx=47.0,ky=14.2):                                            # Mom on her knees in front of him, his hands between hers
    y0=math.pi/2; ym=-math.pi/2; Lk=A3(kx,ky,FL_); Lm=A3(kx+4.1,ky,FL_); s_=math.sin(t*22)*rub
    p=life(t,.4); q=life(t+3,.4); mid=A3(kx+1.95,ky,FL_+3.0)
    pk=dict(p); pm=lean(q,7,0,0); pm=KNEEL(pm)
    ck=who('kit'); cm=who('mom')
    for sd in 'LR':
        sg=1 if sd=='L' else -1; pk=ck.reach(pk,sd,mid+A3(-.05,sg*.42,0),Lk,y0)[0]                                      # his: facing +X, left hand towards +Y
        pm=cm.reach(pm,sd,mid+A3(.12+.10*s_*sg,-sg*1.02,.05),Lm,ym)[0]
    return pk,pm,Lk,Lm,y0,ym,mid
def KNEEL(p): o=dict(p); o['lL']=limb((.08,.95,-.30),1); o['lR']=limb((-.08,.95,-.30),-1); o['dL']=o['dR']=.0; return o
KIT_=['hall']
def s10(t):
    a,b=cut(86),cut(104); pk,pm,Lk,Lm,yk,ym,mid=pair(t,ramp(t,W(88)-.1,W(88)+.1)*(1-ramp(t,W(93)+.2,W(94))))
    fly(t,[(a,(51.5,4.4,-.6),(48.9,14.2,-2.0),50),(W(87),(51.2,5.2,-.8),(48.9,14.2,-2.1),50),(W(90),(49.3,10.6,.6),(48.95,14.0,-2.5),42),(W(93)+.3,(49.2,10.8,.5),(48.95,14.0,-2.5),42),(W(97)-.05,(46.9,10.2,-.2),(50.6,14.1,-1.0),42),(W(98)+.25,(46.8,10.4,-.2),(50.6,14.1,-.95),42),(W(101)+.1,(50.9,10.6,-.5),(47.2,14.2,-1.2),40),(b,(50.7,10.8,-.5),(47.2,14.2,-1.15),40)])
    kf=W(100)<=t; mf=W(96)<=t<W(99); pk=look(pk,'kit',Lk,yk,(Lm+A3(-.6,0,5.4)) if t>W(93) else mid,.9); pk=look(pk,'kit',Lk,yk,cam(),.75*ramp(t,W(100),W(100)+.2)) if kf else pk; pm=look(pm,'mom',Lm,ym,Lk+A3(0,0,4.6) if t>W(94) else mid,.95)
    put('kit',pk,Lk,yk,facekey('happyArcs' if t<W(93) and W(90)<t else 'bigHappy' if kf else 'neutralTalk',t,kf)); put('mom',pm,Lm,ym,facekey('happyArcs' if t<W(94) else 'neutralTalk',t,mf,closed='smileU',seed=4))
    L=A3(43.7,15.4,FL_); p=life(t,.5,seed=6); p=arm(p,'L',(.0,-.7,-.55)); p=arm(p,'R',(.0,-.7,-.55)); p=look(p,'lumi',L,65*D2,mid); put('lumi',p,L,65*D2,facekey('worried',t,seed=5))
    if W(90)<t<W(94): [PUFF(mid+A3(0,.2*math.sin(k*2.4),.5+.9*((t*1.6+k/3)%1)),.08+.16*((t*1.6+k/3)%1),.35*(1-(t*1.6+k/3)%1)) for k in range(3)]
    light('key',(50,8.5,2.2),(48.5,14.2,-2),900,'#ffd9ae',3); light('rim',(45,20,2),(48,14,-1.5),650,'#ff9a50',3)
shot('10 warm hands',cut(86),cut(104),KIT_,sky='inside')(s10)
# ---------------------------------------------------------------- 11. Lumi can't say it
def s11(t):
    a,b=cut(104),cut(120); L=A3(51.3,15.2,FL_); yw=1.10; c=L+A3(math.sin(yw),-math.cos(yw),0)*1.45+A3(0,0,1.75)
    fly(t,[(a,(47.6,11.0,-.9),(46.6,14.6,-1.6),42),(W(105)-.05,(47.7,10.9,-.9),(46.8,14.6,-1.6),42),(W(108)+.05,(55.2,11.5,-1.7),(51.4,15.0,-2.55),42),(W(111)+.2,(54.9,11.9,-1.75),(51.4,15.0,-2.55),42),(W(113),(54.0,12.5,-2.0),(51.55,14.9,-2.45),40),(W(117)-.1,(53.9,12.6,-2.0),(51.55,14.9,-2.45),40),(W(119),(54.2,12.6,-1.6),(52.0,14.7,-3.1),42),(b,(54.1,12.7,-1.6),(52.0,14.7,-3.05),42)])
    pk,pm,Lk,Lm,yk,ym,mid=pair(t,0,46.0,14.6); pk=look(pk,'kit',Lk,yk,L+A3(0,0,3.4)); 
    if t<W(108): put('kit',pk,Lk,yk,facekey('worried',t)); pm=look(pm,'mom',Lm,ym,L+A3(0,0,3.4)); put('mom',pm,Lm,ym,facekey('worried',t,seed=4))
    p=life(t,.5,seed=6); a_=who('lumi'); up=ramp(t,W(110),W(110)+.3)*.12
    for sd in 'LR': p=a_.reach(p,sd,c+A3(0,0,up)+(rz(yw)@A3(.36 if sd=='L' else -.36,0,0)),L,yw)[0]
    h=seq(t,[(0,0),(W(108)-.1,1)]); g=ramp(t,W(112),W(112)+.2)*(1-ramp(t,W(117),W(117)+.2)); p=look(p,'lumi',L,yw,c+A3(0,0,.9)); p=look(p,'lumi',L,yw,cam(),g); put('lumi',p,L,yw,facekey('worried' if t<W(112) else 'neutralTalk',t,seed=5,closed='frown'))
    for k in range(5): u=(t*.55+k/5)%1; PUFF(c+A3(.22*math.sin(k*2.1+t),.15*math.cos(k*3),.25-.7*u),.09+.13*u,.45*(1-u)*min(1,6*u))
    light('key',(55.5,11.5,1.5),L+A3(0,0,3),520,'#cfe6ff',2.5); light('rim',(54,18.5,-1),L+A3(0,0,3),420,'#ff8a40',2); light('fill',(47,9,2),(47.5,14.5,-2),420*(t<W(108)),'#ffd9ae',3)
shot('11 cannot say it',cut(104),cut(120),KIT_,sky='inside')(s11)
# ---------------------------------------------------------------- 12. ice cubes in her soup
def s12(t):
    a,b=cut(120),cut(127); T_=A3(50.6,7.4,FL_+2.49); L=A3(50.6,10.75,FL_); bowl=T_+A3(0,1.0,0)
    fly(t,[(a,(52.6,3.0,-.9),(50.6,9.6,-2.6),42),(W(121)-.05,(52.3,3.4,-1.0),(50.6,9.5,-2.65),42),(W(122)+.15,(52.4,5.3,-1.1),(50.55,9.3,-2.75),40),(W(126),(52.3,5.5,-1.1),(50.55,9.3,-2.7),40),(b,(52.2,5.6,-1.1),(50.55,9.3,-2.65),40)])
    prop('Bowl',at(*bowl)); D_=[W(122)+.02,W(123)+.05,W(124)+.12]; q=max([0]+[1-abs(t-(d-.10))/.12 for d in D_]); p=life(t,.4,seed=6); a_=who('lumi'); hp=bowl+A3(-.62,.42,1.55+.28*q); p=a_.reach(p,'R',hp,L,0)[0]; p=arm(p,'L',(.25,-.9,-.35)); p=look(p,'lumi',L,0,bowl+A3(0,0,.4) if t<W(126) else cam()); put('lumi',p,L,0,facekey('bigHappy' if t<W(126)-.05 else 'happyArcs',t,seed=5,closed='smileU'))
    for k,d in enumerate(D_):
        z0=hp[2]-bowl[2]-.45; u=t-d; s0=A3(-.25+.34*math.cos(k*2.1),.12+.30*math.sin(k*2.1),0); zf=.56+.05*math.sin(max(0,u)*9+k)*math.exp(-2*max(0,u))
        if u<-.16: continue
        z=z0 if u<0 else max(zf+.12,z0-.5*32*u*u); pos=bowl+s0*(1 if u>=0 else 1)+A3(0,0,z); prop(f'Cube{k}',at(*pos,rx(.5*k+min(.4,max(0,u))*3)@ry(.4+min(.4,max(0,u))*2)),s=.9)
    pass
    light('key',(53.5,3.0,1.5),(50.6,9,-2.6),620,'#ffe2c0',2.5); light('rim',(48,14.5,1),(50.6,10.5,-2.5),420,'#8fc8ff',2.5)
shot('12 ice in soup',cut(120),cut(127),KIT_,sky='inside')(s12)
# ---------------------------------------------------------------- 13. snow does not melt on her nose
def flake(M,s): prop('Clip',M,s=s)
def s13(t):
    a,b=cut(127),cut(133); L=A3(6.2,-8.6,GZ(6.2,-8.6)); yw=.25; LK=A3(9.2,-7.7,GZ(9.2,-7.7)); fly(t,[(a,(7.6,-17.6,4.6),(7.4,-8.6,4.1),40),(W(128),(7.4,-16.8,4.5),(7.3,-8.6,4.0),40),(W(130)+.05,(5.9,-13.0,3.75),(6.35,-8.7,3.35),36),(b,(5.9,-12.7,3.7),(6.35,-8.7,3.35),36)])
    p=life(t,.5,seed=6); ld=W(130); p=head(p,4*math.sin(t*2),-16*(1-ramp(t,ld,ld+.2))+2); a_=put('lumi',p,L,yw,facekey('bigHappy' if t<ld else 'laugh' if t>W(132) else 'shock',t,seed=5)); H=a_.J['head']; H0=H.copy(); H0[:3,:3]/=a_.k; nose=(H@np.array([0,-.72,.60,1]))[:3]; u=clamp((t-a)/(ld-a)); pos=nose+A3(1.1*(1-u)*math.sin(u*7),-.5*(1-u),2.6*(1-u)); Rn=H0[:3,:3]@ry(.3)@rz(.0) if u>=1 else H0[:3,:3]@ry(.3+5*(1-u))@rz(2.5*(1-u)); flake(at(*pos,Rn),1.25-.60*u)
    pk=life(t,.5); pk=look(pk,'kit',LK,-.2,L+A3(0,-.6,3.4)); put('kit',pk,LK,-.2,facekey('shock' if t>ld else 'neutralTalk',t))
    br=(t*.9)%1; PUFF(nose+A3(.05,-.25-.8*br,-.25+.2*br),.08+.25*br,.0); hk=(who('kit').J['head']@np.array([0,-.9-.9*br,.15+.3*br,1]))[:3]; PUFF(hk,.10+.32*br,.42*(1-br)*min(1,br*6))
    light('key',(3,-16,9),(6.5,-8.6,3.4),620,'#dcebff',3); light('rim',(11,-3,9),(7,-8.6,3.6),520,'#ffb060',3); light('fill',(-2,-7,5),(6.2,-8.6,3.3),200,'#5fd0ff',3); snowfall(t,fall=2.6)
def GZ(x,y): return gz(x,y)-.16
shot('13 snow on her nose',cut(127),cut(133),['ground','back','aurora','house','street','kroom','lroom'],sky='night')(s13)
# ---------------------------------------------------------------- 14. one tiny mitten
def mitt(n,a,side,s=1.0,tip=True):                                               # sits on the end of a stiff arm, its opening on the palm
    M=a.J['arm'+side]; sg=.5 if side=='L' else -.5; T=(M@np.array([sg,0,-2.0,1]))[:3]; Rm=M[:3,:3]/a.k; return prop(n,at(*(T),Rm@rx(math.pi)),s=s)
def s14(t):
    a,b=cut(133),cut(149); yw=math.pi-.35; L=A3(LX+.4,6.2,0); fly(t,[(a,(LX+4.6,14.8,4.8),(LX+.3,5.6,3.5),46),(W(135)+.05,(LX+4.0,14.0,4.7),(LX+.3,5.6,3.6),46),(W(138)-.05,(LX+.9,11.0,4.7),(LX-.25,6.6,4.05),40),(W(139)+.2,(LX+.7,10.8,4.7),(LX-.3,6.6,4.05),40),(W(142),(LX-.2,10.6,4.7),(LX-.1,7.0,4.3),36),(W(143)+.05,(LX-.2,10.5,4.7),(LX-.1,7.0,4.25),36),(W(145),(LX-1.6,11.4,4.5),(LX+.1,6.3,3.6),42),(b,(LX-1.7,11.2,4.5),(LX+.1,6.3,3.6),42)])
    p=life(t,.5,seed=6); up=ramp(t,W(135),W(138)-.1); dn=ramp(t,W(143),W(144)+.1); p=arm(p,'L',(.12,-.62,.72),up); p=arm(p,'L',(-.05,-.95,-.12),dn); p=arm(p,'R',(-.15,-.95,-.25),dn); a_=who('lumi'); a_.solve(p,L,yw); tg=a_.hand('L')+A3(0,0,.4); p=look(p,'lumi',L,yw,tg,.9*up); wig=.18*math.sin(t*10)*ramp(t,W(139),W(139)+.2)*(1-ramp(t,W(143),W(143)+.2)); p['aL']=ry(wig)@p['aL']; put('lumi',p,L,yw,facekey('happyArcs' if t>W(138) else 'neutralTalk',t,seed=5,closed='smileU')); mitt('MittenA',a_,'L',.95)
    frost('L'); light('key',(LX-3.5,12.5,8.5),L+A3(0,0,3.3),620,'#fff0dc',2.5); light('rim',(LX+4,2.5,8),L+A3(0,0,3.3),420,'#8fc8ff',2.5)
    snowfall(t,box=16,center=(LX,-9.5,5),keep=OUT)
shot('14 the mitten',cut(133),cut(149),['ground','back','aurora','house','lroom'],sky='inside')(s14)

# ---------------------------------------------------------------- 15. his window, then hers
W15a=Walk([(W(156)-.05,(-.02,2.1,0)),(cut(159)+.10,(4.4,13.5,0))],'run',turn0=0.0); W15b=Walk([(cut(159),(15.7,12.4,0)),(W(162)+.12,(LX-.35,3.1,0))],'run',soft=.3)
def s15a(t):
    a,b=cut(149),cut(159); fly(t,[(a,(4.9,13.2,6.0),(-.2,.6,4.6),48),(W(151),(4.5,12.2,5.9),(-.2,.6,4.6),48),(W(154)-.1,(3.4,8.2,5.4),(-.3,.4,4.6),46),(W(156),(3.5,8.6,5.4),(-.2,.5,4.5),46),(b,(6.6,14.8,5.2),(2.3,8.8,3.9),50)])
    tg=(-1.0,.13,4.1); off=W(155)+.05; 
    if t<W15a.t0: p=life(t,.4); p=look(p,'kit',W15a.pos[0],0,(-.6,-2,5) if t<off+.1 else (4,12,5),1); p,l,y=touch(p,'kit','R',tg,W15a.pos[0],0,1-ramp(t,off+.12,W15a.t0)),W15a.pos[0],0
    else: p,l,y=W15a.at(t)
    put('kit',p,l,y,facekey('worried' if t<off else 'bigHappy' if t<W15a.t0+.1 else 'nervous',t)); q=ramp(t,off+.2,off+.9)
    giant_at(t,dict(foot=(-2-9*q,-16,0),shoulder=(-2-9*q,-11,7.5),headp=(-1.6-9*q,-8.4,8.3),look=(-.3-22*q,3,4.4),mouth=.2,hands={'R':gw(t,-.9,.2,1.0,on=-1,off=off,el=(5,-9,1),fan=(-40,-17,17,40)),'L':REST('L',(-7-9*q,-12,3.5))}))
    frost('K',warm=[(-1.0,4.1,.8),(.4,5.2,1.1)]); light('key',(5.5,9,8.6),(0,2,4.5),520,'#ffe8cc',3); light('rim',(-6,-6,10),(-1.6,-8,7),420,'#9fcaff',4); snowfall(t,box=16,center=(0,-9.5,5),keep=OUT)
shot('15a my window',cut(149),cut(159),['ground','back','aurora','house','kroom','corr'],sky='inside')(s15a)
LT=(LX-.35,.13,3.35)                                                             # where Lumi's palm belongs on her window
def lumiwin(t,w=1.0,ex='neutralTalk',eyes=None,closed='',tears=False):
    L=spot('lumiwin','lumi','R',LT,(LX+.42,1.7,0),0); p=life(t,.45,seed=6); p=look(p,'lumi',L,0,eyes if eyes is not None else (LX-.3,-2,4.2)); return put('lumi',touch(p,'lumi','R',LT,L,0,w),L,0,facekey(ex,t,seed=5,closed=closed))
def s15b(t):
    a,b=cut(159),cut(167); fly(t,[(a,(16.6,1.9,5.3),(16.0,11.5,4.2),52),(W(160),(16.3,2.0,5.2),(17.0,9.0,4.1),52),(W(162)+.05,(14.0,4.2,5.0),(19.6,2.2,4.25),50),(W(163)+.1,(13.3,4.9,4.95),(20.0,1.5,4.25),50),(W(165)+.1,(13.6,4.8,4.85),(20.0,1.45,4.25),49),(b,(13.8,4.7,4.85),(20.0,1.45,4.25),49)])
    Y2=-100*D2; tg=(LX-1.0,.13,4.3); up=ramp(t,W(163)+.05,W(165)+.02); L=W15b.pos[-1]; Ls=spot('s15b','kit','L',tg,(LX-.55,3.0,0),Y2); W2=Walk([(W(162)+.12,L),(W(163)+.3,Ls)],'walk',turn0=float(W15b.yaw[-1]),turn1=Y2) if 'w2' not in LOCS else LOCS['w2']; LOCS['w2']=W2
    p,l,y=(W15b if t<W2.t0 else W2).at(t,life(t,.4)); p=mix(p,touch(p,'kit','L',tg,Ls,Y2),up) if t>=W2.t0 else p; p=look(p,'kit',l,y,(LX-1,-2,5) if t<W(165)+.1 else (12,5,4.4),ramp(t,W(163),W(163)+.15)); put('kit',p,l,y,facekey('nervous' if t<W(161) else 'worried',t))
    Ll=A3(LX+2.7,3.7,0); q=life(t,.5,seed=6); q=look(q,'lumi',Ll,-1.2,l+A3(0,0,4.6)); put('lumi',q,Ll,-1.2,facekey('neutralTalk' if t<W(165) else 'worried',t,seed=5,closed='smileU' if t<W(165) else 'frown'))
    frost('L',warm=[(tg[0]-LX,tg[2],.75*ramp(t,W(165),W(166)+.3))]); light('key',(15.5,5.5,8.4),(LX,2,4.3),560,'#fff0dc',2.5); light('rim',(LX+4.5,-4,10),(LX,1,4),420,'#9fcaff',4); snowfall(t,box=16,center=(LX,-9.5,5),keep=OUT)
shot('15b hers',cut(159),cut(167),['ground','back','aurora','house','lroom','corr'],sky='inside')(s15b)
# ---------------------------------------------------------------- 16. Dad looks at the floor
def s16(t):
    a,b=cut(167),cut(174); fly(t,[(a,(20.6,7.2,4.6),(15.6,16.6,5.0),48),(W(168)+.05,(20.2,7.9,4.7),(15.5,16.6,5.0),48),(W(170),(16.6,11.9,5.0),(15.05,18.3,5.35),40),(W(173),(16.45,12.2,4.8),(15.05,18.3,5.2),40),(b,(16.4,12.4,4.75),(15.05,18.3,5.15),40)])
    L=A3(15.0,18.5,0); d=ramp(t,W(170),W(171)+.25); p=life(t,.5,'Idle_Loop',seed=3); p=look(p,'dad',L,0,(20.5,3,4),1-d); p=head(p,8,30*d); p=lean(p,5*d,0,0); put('dad',p,L,0,facekey('worried',t,look='d' if d>.6 else '',seed=7,closed='frown'))
    light('key',(18.8,11.5,8.6),L+A3(0,0,5),520,'#ffdcb4',2.2); light('rim',(11.5,21.5,7.5),L+A3(0,0,5),420,'#ffae60',2)
shot('16 Dad',cut(167),cut(174),['lroom','corr','house'],sky='inside')(s16)
# ---------------------------------------------------------------- 17. as big as a door
def s17(t):
    a,b=cut(174),cut(185); on=W(179)+.16; hit=math.exp(-7*(t-on)) if t>on else 0
    fly(t,[(a,(6.6,5.4,3.4),(.0,2.05,4.9),54),(W(177),(6.4,5.3,3.3),(.0,1.95,5.0),54),(W(180),(6.9,5.8,3.0),(.0,1.9,5.1),58),(b,(6.6,5.5,3.0),(.0,1.9,5.1),58)],shake=1.2*hit)
    yw=100*D2; tg=(-1.15,.13,4.1); L=spot('s17','kit','R',tg,(-.35,3.1,0),yw); p=life(t,.4); f=ramp(t,on-.1,on+.15); p=lean(p,-7*f*(1-ramp(t,W(183),W(184))),0,0); p=look(p,'kit',L,yw,(-.6,-2,5) if t<W(176) else (-.3,-2,8) if t<on+.22 else cam() if t<W(184) else (-1.1,-.3,4.1) if t<W(187)+.1 else cam()); put('kit',touch(p,'kit','R',tg,L,yw),L,yw,facekey('worried',t) if t<W(177) else 'scream__' if on<t<W(185) else facekey('hollowShock',t))
    giant_at(t,dict(foot=(4,-17,0),shoulder=(2.5,-12.0,17),headp=(1.0,-9.6,19),look=(0,3,4),mouth=.6,hands={'R':gw(t,-.35,10.0,1.5,on=on,down=True,back=5,el=(6,-10,18),stag=.02,fan=(-26,-8,8,26)),'L':REST('L',(-7,-12,9))}))
    m=ramp(t,W(186)-.05,W(187)+.45); frost('K',warm=[(-1.15,4.1,.6+4.6*m)],drip=2.6*m); light('key',(4.6,8.6,8.4),(0,2,4.5),520-200*f,'#ffe8cc',2.5); light('rim',(-5,-7,12),(0,-1.5,6),900,'#9fcaff',4); light('fill',(5,-6,4),(0,-1.5,6),420,'#3dffb0',3); snowfall(t,box=16,center=(0,-9.5,5),keep=OUT); bursts(t,[(on,(x,.25,8.0),14,1.5,.8) for x in(-2,0,2)])
shot('17 as big as a door',cut(174),cut(185),['ground','back','aurora','house','kroom'],sky='inside')(s17)
def s17b(t):
    a,b=cut(185),cut(188); m=ramp(t,W(186)-.05,W(187)+.35); fly(t,[(a,(-.75,-4.6,4.4),(-.32,.4,4.15),42),(W(186),(-.72,-4.4,4.4),(-.32,.4,4.15),42),(b,(-.3,-3.5,4.5),(.0,.4,4.3),40)]); tg=(-1.0,.13,4.05); L=spot('s17b','kit','R',tg,(.15,1.9,0),0); p=life(t,.4); p=look(p,'kit',L,0,(-1,-.5,4) if t<W(187) else (0,-5,5)); put('kit',touch(p,'kit','R',tg,L,0),L,0,facekey('shock' if t<W(187) else 'hollowShock',t))
    giant_at(t,dict(foot=(4,-17,0),shoulder=(2.5,-12.0,17),headp=(1.0,-9.6,19),look=(0,3,4),mouth=.6,hands={'R':gw(t,-.35,10.0,1.5,on=-1,down=True,back=5,el=(6,-10,18),fan=(-36,-19,19,36)),'L':REST('L',(-7,-12,9))}))
    frost('K',warm=[(-1.0,4.05,.6+4.6*m),(.2,4.8,.9)],drip=2.6*m); light('key',(-3.0,-5.0,5.5),(-.2,1,4),620,'#cfe0ff',2.0); snowfall(t,keep=OUT)
shot('17b melted',cut(185),cut(188),['ground','back','house','kroom'],sky='inside')(s17b)
# ---------------------------------------------------------------- 19. he runs, then he remembers
W19=Walk([(cut(188)-.12,(4.0,20.4,0)),(W(192)+.12,(13.3,20.2,0)),(W(194),(15.0,17.6,0)),(W(194)+.22,(15.05,16.3,0))],'run',soft=.3,turn1=.1)
def s19(t):
    a,b=cut(188),cut(198); fly(t,[(a,(15.3,20.7,4.9),(5.0,20.3,3.6),50),(W(191),(15.9,20.0,5.0),(9.0,20.3,3.7),50),(W(193),(16.0,14.4,5.1),(14.2,19.8,3.9),48),(W(194)+.25,(16.1,9.8,5.1),(15.05,16.3,4.3),42),(W(196),(15.9,10.8,5.0),(15.05,16.3,4.55),36),(b,(15.7,11.6,4.95),(15.05,16.3,4.6),34)])
    p,l,y=W19.at(t,life(t,.5)); st=ramp(t,W(194)+.2,W(194)+.4); p=look(p,'kit',l,y,cam(),st); f=ramp(t,W(196),W(196)+.2); p=lean(p,-4*f,0,0); put('kit',p,l,y,facekey('nervous' if t<W(194) else 'worried' if t<W(196) else 'hollowShock',t,True))
    light('key',(18.8,10.5,8.6),(15,16.3,4.6),560,'#cfe6ff',2.4); light('fill',(9,21.5,7.8),(8,20.3,3),260,'#ffae60',2)
shot('19 but I forgot',cut(188),cut(198),['lroom','corr','house','kroom'],sky='inside')(s19)
# ---------------------------------------------------------------- 20. it has two hands
def both(t,mouth=.5,look_=(9.9,-40,7),head_=(9.9,-11.4,10.8),**k): return giant_at(t,dict(foot=(9.9,-7.4,-.5),shoulder=(9.9,-8.4,10.0),headp=head_,look=look_,mouth=mouth,hands={'R':gw(t,-.2,.9,1.2,on=-1,el=(2,-12,3)),'L':gw(t,LX+.1,.9,1.2,on=-1,el=(18,-12,3),fan=(-42,-16,16,42))},**k))
def s20(t):
    a,b=cut(198),cut(202); fly(t,[(a,(-2.2,-13.5,4.6),(.6,0,4.6),46),(W(199)+.05,(-1.6,-14.0,4.7),(.8,0,4.6),46),(W(201)+.05,(9.9,-44,7.5),(9.9,-2,6.6),52),(b,(9.9,-42.5,7.3),(9.9,-2,6.6),52)])
    both(t,.35+.55*ramp(t,W(201),W(201)+.3),roll=.10); lumiwin(t); frost('L',warm=[(.5,4.6,1.2)]); frost('K',warm=[(-1,4,2.4)])
    light('key',(-12,-34,22),(9.9,-8,8),5200,'#a9ccff',8); light('rim',(26,2,24),(9.9,-8,10),5200,'#3dffb0',8); light('fill',(LX+5,-9,9),(LX,0,4),420,'#ffd9ae',3); snowfall(t,box=34,size=1.2,keep=OUT)
shot('20 two hands',cut(198),cut(202),['ground','back','aurora','street','tobias','house','kroom','lroom','hall'])(s20)
# ---------------------------------------------------------------- 21-22. her hand is already up; the ice grows
def lhand(t,**k): return giant_at(t,dict(foot=(9.9,-9.4,-.5),shoulder=(10.5,-7.6,9.0),headp=k.pop('head_',(9.5,-10,11.5)),look=k.pop('look_',(LX,2,3.5)),mouth=k.pop('mouth',.2),hands={'R':REST('R',(6,-13,4)),'L':gw(t,LX+.35,.25,1.15,on=-1,el=(13,-4,-2),fan=(-40,-17,17,40))},**k))
def s21(t):
    a,b=cut(202),cut(215); fly(t,[(a,(13.6,15.4,5.9),(19.4,1.0,4.3),50),(W(204),(13.9,14.6,5.8),(19.4,1.0,4.3),50),(W(207),(16.9,8.4,5.0),(19.75,.8,4.0),46),(W(210),(17.1,8.0,4.9),(19.75,.8,4.0),46),(W(210)+.3,(20.6,6.4,5.0),(19.9,.9,3.8),46),(W(211),(LX+3.6,2.2,4.4),(LX+.2,.95,3.5),46),(W(212)+.15,(LX+2.35,.62,3.9),(LX-.15,1.3,3.45),58),(b,(LX+2.25,.58,3.9),(LX-.15,1.3,3.45),58)])
    lumiwin(t,ex='neutralTalk'); lhand(t); frost('L',bloom=0.0); light('key',(15.6,5.6,7.6),(LX,1.6,3.2),420,'#dcebff',2.5); light('rim',(LX+5,-6,9),(LX,-1,4),620,'#7fc8ff',4); snowfall(t,box=16,center=(LX,-9.5,5),keep=OUT)
shot('21 already on her window',cut(202),cut(215),['ground','back','aurora','house','lroom','corr'],sky='inside')(s21)
def s22(t):
    a,b=cut(215),cut(221); g=1.85*ramp(t,W(218)-.1,W(220)+.45)**1.2; fly(t,[(a,(LX+1.7,-4.4,5.0),(LX+.35,1.0,3.5),38),(W(217),(LX+1.7,-4.2,4.95),(LX+.35,1.0,3.5),38),(W(218)+.1,(LX+1.6,-3.7,4.7),(LX+.35,1.0,3.5),38),(W(219),(LX+1.62,-3.75,4.72),(LX+.35,1.0,3.5),38),(W(220),(LX+1.8,-5.0,5.2),(LX+.15,1.0,3.65),42),(b,(LX+1.82,-5.15,5.25),(LX+.15,1.0,3.68),42)])
    lumiwin(t,ex='neutralTalk' if t<W(217) else 'shock',eyes=(LX-.35,-.6,3.3) if t<W(219) else (LX-.3,-5,5.5)); lhand(t); frost('L',bloom=g); light('key',(LX-3.6,-5.0,7.5),(LX,.5,3.3),300,'#bcd6ff',2.5); light('rim',(LX+2.2,1.2,8.6),(LX,1.6,3),160,'#ffe2c0',1.5); snowfall(t,box=16,center=(LX,-9.5,5),keep=OUT)
shot('22 it grew',cut(215),cut(221),['ground','back','aurora','house','lroom'],sky='inside')(s22)
# ---------------------------------------------------------------- 23. two eyes come down
def s23(t):
    a,b=cut(221),cut(231); fly(t,[(a,(21.5,8.4,2.3),(19.4,0,4.9),50),(W(223)-.05,(21.4,8.0,2.3),(19.4,0,5.1),50),(W(226),(21.2,7.0,2.6),(19.3,0,5.5),48),(b,(20.9,6.0,2.7),(19.3,0,5.4),46)])
    dn=ramp(t,W(222)+.35,W(229)); lumiwin(t,ex='shock',eyes=(LX-.5,-3,5+3*(1-dn))); hd=A3(LX-.7,-6.0+2.5*dn,15.5-8.9*dn)
    giant_at(t,dict(foot=(12,-16,-.5),shoulder=hd+A3(-2.6,-4.4,.6),headp=hd,look=(LX,3.0,2.4+1.5*(1-dn)),mouth=.12,roll=.14*dn,hands={'R':REST('R',(8,-13,4)),'L':gw(t,LX+.35,.25,1.15,on=-1,el=(17,-10,0),fan=(-40,-17,17,40))}))
    frost('L',bloom=2.25,warm=[(-.6,6.7,2.1*dn)]); light('key',(16,5.6,7.6),(LX,1.6,3.2),260,'#dcebff',2.5); light('rim',(LX-6,-3.6,9.5),(LX-.7,-4.5,6.8),560*dn,'#9fcaff',3); light('fill',(LX+5.5,-3.0,9),(LX-.7,-4,6.8),360*dn,'#3dffb0',3); snowfall(t,box=16,center=(LX,-11.5,5),keep=lambda p:p[:,1]<-6)
shot('23 two eyes',cut(221),cut(231),['ground','back','aurora','house','lroom'],sky='inside',exp=.1)(s23)
# ---------------------------------------------------------------- 24. I grabbed her
BACK=at(0,1.66,1.62,rx(4*D2))                                                     # Lumi's place on his back, in the space of his chest
def pigpose(t,ph=0.): p=rest(); s_=math.sin(ph); p['aL']=limb((.02,-1,.05),1); p['aR']=limb((-.02,-1,.05),-1); p['lL']=limb((.10,.42+.10*s_,-1),1); p['lR']=limb((-.10,.42-.10*s_,-1),-1); return p
def pig(t,kit,ex,lookto=None,w=1.0,frm=None):
    T=kit.J['torso'].copy(); T[:3,:3]/=kit.k; M=T@BACK; p=pigpose(t,t*12); p=head(p,14*math.sin(t*3),-6)
    if w<1: M0=frm; Rm=slerp(M0[:3,:3],M[:3,:3],w); M=at(*(M0[:3,3]*(1-w)+M[:3,3]*w+A3(0,0,1.3*w*(1-w))),Rm); p=mix(rest(),p,w)
    return rigid('lumi',p,M,ex)
W24a=Walk([(cut(231)-.1,(16.4,9.2,0)),(W(233)+.02,(18.6,3.9,0))],'run',soft=.3); W24b=Walk([(W(234)+.02,(18.6,3.9,0)),(cut(237)+.08,(15.3,14.2,0))],'run',soft=.3,turn0=float(W24a.yaw[-1]))
def s24(t):
    a,b=cut(231),cut(237); fly(t,[(a,(22.4,.95,4.9),(17.3,6.6,4.0),52),(W(232),(22.4,1.0,4.9),(17.8,5.6,3.9),52),(W(234),(22.3,1.2,4.8),(18.3,4.6,3.8),50),(b,(20.8,3.6,4.7),(16.0,11.5,4.0),48)])
    p,l,y=(W24a if t<W24b.t0 else W24b).at(t); g=ramp(t,W(232)+.02,W(233)+.1); r=ramp(t,W(233)+.06,W(234)+.10); g*=1-ramp(t,W(233)+.2,W(234)+.1); p=arm(p,'L',(.0,-.95,-.25),g); p=arm(p,'R',(.0,-.95,-.25),g); k=put('kit',p,l,y,'scream__' if t<W(233) else facekey('nervous',t)); L0=LOCS.get('lumiwin'); L0=L0 if L0 is not None else spot('lumiwin','lumi','R',LT,(LX+.42,1.7,0),0)
    if r<=0: lumiwin(t,1-ramp(t,W(232),W(233)),ex='shock',eyes=(18.6,3.9,4.6) if t>W(232) else None)
    else: pig(t,k,facekey('worried',t,seed=5),w=r,frm=at(*L0))
    hd=A3(LX-.7,-3.5,6.6); giant_at(t,dict(foot=(12,-16,-.5),shoulder=hd+A3(-2.6,-4.4,.6),headp=hd,look=l+A3(0,0,3),mouth=.1+.9*ramp(t,W(233),W(235)),roll=.14,hands={'R':REST('R',(8,-13,4)),'L':gw(t,LX+.35,.25,1.15,on=-1,el=(17,-10,0),fan=(-40,-17,17,40))}))
    frost('L',bloom=2.25,warm=[(-.6,6.7,2.1)]); light('key',(15.5,8.6,8.4),(17.5,6,3.5),460,'#ffe8cc',2.5); light('rim',(LX-6,-3.6,9.5),(LX-.7,-4.5,6.8),560,'#9fcaff',3); snowfall(t,box=16,center=(LX,-11.5,5),keep=lambda p:p[:,1]<-6)
shot('24 I grabbed her',cut(231),cut(237),['ground','back','aurora','house','lroom','corr'],sky='inside')(s24)
# ---------------------------------------------------------------- 25. the stairs turn white behind us
W25=Walk([(cut(237)-.12,(27.4,20.3,0)),(W(238)-.02,(29.7,20.3,0)),(cut(243)+.12,(41.6,20.3,-6.0))],'run',soft=.0)
def s25(t):
    a,b=cut(237),cut(243); p,l,y=W25.at(t); fly(t,[(a,(35.6,15.4,3.6),(28.6,20.2,2.0),52),(W(238)+.05,(36.8,15.0,3.0),(29.8,20.2,1.2),52),(W(240)+.1,(42.4,14.2,.0),(34.6,20.1,-1.0),52),(b,(47.2,14.6,-1.6),(40.0,20.0,-3.4),52)],shake=.10)
    k=put('kit',p,l,y,'scream__' if t<W(241) else facekey('nervous',t)); pig(t,k,facekey('shock',t,seed=5)); c=A3(20,20.3,2); spread(0,c,max(0,np.linalg.norm(l-c)-2.9)); [spread(i,A3(24+i*2.5,20.3,1),max(0,np.linalg.norm(l-A3(24+i*2.5,20.3,1))-2.8)) for i in(1,2)]
    x=l[0]-3.4; bursts(t,[(W(239)+.12*i,(30.5+i*1.15,18.4+3.6*((i*.37)%1),-.6*i-.5),26,3.0,.8) for i in range(8)]); light('key',(47,16.5,3.5),l+A3(0,0,3),900,'#ffe0bc',3); light('rim',(27.5,21.5,7.5),l+A3(-3,0,2),1100,'#8fd0ff',3)
shot('25 the stairs',cut(237),cut(243),['hall','corr'],sky='inside')(s25)

# ---------------------------------------------------------------- 26. the front door cracks down the middle
def doors(open_=0.,crack=0.): O_['DoorL'].rotation_euler=(0,.012*crack,(open_*66+1.6*crack)*D2); O_['DoorR'].rotation_euler=(0,-.010*crack,-(open_*66+1.6*crack)*D2)
def s26(t):
    a,b=cut(243),cut(250); c0,c1=W(246)-.02,W(249)+.1; u=clamp((t-c0)/(c1-c0)); k=.25*snap(t,c0,.08)+.35*snap(t,c0+.25,.08)+.4*snap(t,c1-.1,.08); hit=sum(math.exp(-9*(t-q)) for q in(c0,c0+.25,c1-.1) if t>=q)
    fly(t,[(a,(42.6,15.5,-1.4),(38.2,0,-2.4),50),(W(244),(42.0,14.6,-1.5),(38.2,0,-2.4),50),(W(246)-.05,(38.7,8.6,-2.2),(38.0,0,-2.3),46),(W(248)+.1,(38.6,8.2,-2.3),(38.0,0,-2.4),46),(b,(38.4,7.2,-2.3),(38.0,0,-2.4),46)],shake=.9*hit)
    doors(0,k); spread(0,(38,0,1.0),6.2*ramp(t,a,W(247))-1.5); spread(1,(38,0,-5.6),5.5*ramp(t,W(246),b)-2)
    zc=1.2-6.8*u; bursts(t,[(c0+(c1-c0)*q/6,(38.0+.25*math.sin(q*2.3),.35,1.2-6.8*q/6),16,2.6,.8) for q in range(7)])
    light('rim',(38,-3.2,-1),(38,4,-3),900*k,'#8fd0ff',2.0); light('key',(41.5,9,3.5),(38,0,-2),520,'#dcebff',3)
    giant_at(t,dict(foot=(38,-13,GH),shoulder=(38,-9.5,1.5),headp=(38.2,-6.5,.6),look=(38,2,-2),mouth=.4,hands={'R':REST('R',(35,-5,-3)),'L':REST('L',(41,-5,-3))}))
shot('26 the door cracks',cut(243),cut(250),['ground','house','hall'],sky='inside')(s26)
# ---------------------------------------------------------------- 27. Dad and the shaking shovel
DD=A3(38.0,8.6,FZ)
def dadshovel(t,L=DD,yaw=0.,shake=1.,ex='nervous',eyes=(38,-2,-1),low=0.,talk=False,tears=False,hold=1.):
    a=who('dad'); tr=shake*(.045*math.sin(t*41)+.03*math.sin(t*57+1)); p=life(t,.4,seed=7); p=lean(p,5,0,0); p=look(p,'dad',L,yaw,eyes); f=rz(yaw); C=L+f@A3(.0,-2.35,2.95-low*.6)+A3(tr*.6,0,tr); Rm=f@ry((52+tr*60)*D2); M=at(*C,Rm)
    if hold>0:
        for sd,z in(('R',.95),('L',-1.15)): p=a.reach(p,sd,(M@np.array([0,.30,z if sd=='R' else z,1]))[:3],L,yaw,hold)[0]
    put('dad',p,L,yaw,facekey(ex,t,talk,seed=7,tears=tears)); return M
def kids(t,ek,el,eyes,lk=A3(35.9,12.2,FZ),ll=A3(40.0,12.0,FZ),talk=False,yk=.1,yl=-.1,closed='frown'):
    p=life(t,.5); p=look(p,'kit',lk,yk,eyes); a=put('kit',p,lk,yk,ek if ek.endswith('_') else facekey(ek,t,talk)); q=life(t,.5,seed=6); q=look(q,'lumi',ll,yl,eyes); b=put('lumi',q,ll,yl,facekey(el,t,seed=5,closed=closed)); return a,b
def s27(t):
    a,b=cut(250),cut(264); fly(t,[(a,(39.7,1.6,-3.4),(37.9,9.2,-1.4),54),(W(251)+.1,(39.6,2.0,-3.4),(37.9,9.2,-1.4),54),(W(255),(38.9,1.7,-2.0),(37.9,9.6,-2.0),52),(W(258)-.1,(38.8,1.9,-2.0),(37.9,9.6,-2.0),52),(W(260)+.1,(38.9,3.0,-1.5),(37.9,7.2,-1.6),40),(W(262),(38.8,3.2,-1.5),(37.95,7.2,-1.5),40),(b,(38.4,2.4,-.1),(38.0,8.2,-.75),40)])
    prop('Shovel',dadshovel(t,shake=.5+1.1*ramp(t,W(259),W(262)))); kids(t,'nervous','worried',(38,-2,-2)); spread(0,(38,0,1.0),4.7); spread(1,(38,0,-5.6),3.5); doors(0,1)
    light('key',(41.5,.8,2.6),DD+A3(0,0,4.5),620,'#cfe6ff',2.5); light('rim',(33,14,3.5),DD+A3(0,0,5),700,'#ffb070',3); light('fill',(35,1.5,-3),DD+A3(0,0,3),160,'#7fc8ff',2)
shot('27 Dad and the shovel',cut(250),cut(264),['hall','house'],sky='inside')(s27)
# ---------------------------------------------------------------- 28-30. one long finger, two tiny mittens
def finger(t,tip,size=1.5,face=.0,mouth=.25,soft=0.,wig=0.,mitten=True,look_=None,head_=(38.9,-10.5,.4),gaze=(0,0)):
    """The giant lies outside the door and puts one finger in; `tip` is where the end of the finger is."""
    tip=np.asarray(tip,float); a0=nrm(A3(.0,1,-.03)); L_=(3.2+3.7+1.6)*.66*size; w=tip-a0*L_+A3(1.2*.66*size*1.45,0,0)
    for _ in range(3):
        giant_at(t,dict(foot=(38,-19,GH-3),shoulder=(38.5,-15.5,2.5),headp=head_,look=look_ if look_ is not None else tip+A3(0,1.5,.6),mouth=mouth,soft=soft,gaze=gaze,roll=.10,hands={'R':dict(w=w,z=a0+A3(0,0,wig),y=(0,0,-1),curl='point',size=size,el=(30,-10,1)),'L':dict(w=(44,-11,-4),z=(-.3,.6,-.3),y=(0,0,-1),curl='relax')}),life=.5); e=tip-GI.J['R']['tips'][3]; w=w+e
        if np.linalg.norm(e)<.02: break
    J=GI.J['R']['joints'][11]; d=nrm(GI.J['R']['tips'][3]-J); x=nrm(np.cross(A3(0,0,1),d)); T=np.stack([x,np.cross(d,x),d],1)
    if mitten: prop('MittenB',at(*(GI.J['R']['tips'][3]-d*.62),T@rz(math.pi/2)),s=1.25)
    return d
def s28(t):
    a,b=cut(264),cut(273); o=ramp(t,W(265)-.05,W(268)); doors(o,1); tip=tw(t,[(W(265)+.1,(38.0,-1.5,-2.3)),(W(267),(38.0,.9,-2.3)),(W(271),(38.0,3.4,-2.4)),(b,(38.0,3.9,-2.4))])
    fly(t,[(a,(35.7,8.8,-3.9),(38.1,.2,-2.2),52),(W(265)+.05,(35.8,8.6,-3.9),(38.1,.2,-2.2),52),(W(267)+.1,(41.4,8.4,-2.9),(38.0,.4,-2.1),52),(W(270),(42.0,8.6,-2.4),(37.9,1.0,-2.0),54),(b,(42.1,8.2,-2.3),(37.9,1.7,-2.0),54)])
    finger(t,tip,wig=.03*math.sin(t*5),head_=(34.6,-7.0,.2)); spread(0,(38,0,1.0),4.7); spread(1,(38,0,-5.8),3.2+3.0*ramp(t,W(266),b)); light('rim',(38.5,-4.5,2.0),(38,2,-3),1500*o+200,'#8fd0ff',3); light('key',(42.0,7,2.5),(38,1.5,-2.3),420,'#ffe0c0',2.5); bursts(t,[(W(265)+.05,(38,.5,-5.9),40,2.6,1.2)])
    snowfall(t,box=12,n=900,center=(38,-4,-1),keep=lambda p:p[:,1]<1.5)
shot('28 one long finger',cut(264),cut(273),['ground','house','hall'],sky='inside',exp=.1)(s28)
TIP=A3(38.0,5.0,-2.35)
def s29(t):
    a,b=cut(273),cut(284); tip=TIP+A3(0,-1.1+1.1*ramp(t,a,W(276)),.03*math.sin(t*4)); doors(1,1)
    fly(t,[(a,(44.0,8.0,-1.0),(38.1,3.2,-2.2),50),(W(274)-.05,(43.9,7.6,-1.05),(38.1,3.5,-2.2),50),(W(276)+.12,(43.0,5.2,-1.7),(38.1,5.1,-2.3),42),(W(279),(42.9,5.2,-1.7),(38.1,5.1,-2.3),42),(W(281),(42.3,5.5,-1.95),(38.05,4.95,-2.3),36),(b,(42.1,5.5,-1.95),(38.05,4.95,-2.3),36)])
    finger(t,tip); spread(0,(38,0,1.0),4.9); spread(1,(38,0,-5.8),6.2); M=dadshovel(t,L=DD+A3(-1.6,2.6,0),shake=.7,ex='shock' if t>W(276) else 'nervous',eyes=TIP); prop('Shovel',M); kids(t,'shock' if t>W(276) else 'worried','shock' if t>W(276) else 'worried',TIP,lk=A3(40.1,10.6,FZ),ll=A3(38.4,9.8,FZ),closed='')
    light('key',(41.5,3.0,1.2),TIP,300,'#ffffff',1.8); light('rim',(37,-3.5,2),TIP,700,'#8fd0ff',2.5); light('fill',(35,7,2),DD+A3(0,1.5,4),420,'#ffc890',3)
shot('29 on the tip',cut(273),cut(284),['ground','house','hall'],sky='inside')(s29)
def s30(t):
    a,b=cut(284),cut(290); tip=TIP+A3(0,0,.03*math.sin(t*4)); doors(1,1); finger(t,tip); LL=A3(38.55,8.05,FZ); up=ramp(t,W(285),W(286)+.12); wk=Walk([(a-.1,(38.4,9.8,0)),(W(285)+.1,(38.55,8.05,0))],'stroll',.76,turn1=0.0) if 'w30' not in LOCS else LOCS['w30']; LOCS['w30']=wk
    p,l,y=wk.at(t,life(t,.4,seed=6)); l=l+A3(0,0,FZ); a_=who('lumi'); tg=TIP+A3(.35,1.55,-.95); p=touch(p,'lumi','L',tg,l,y,up); p=look(p,'lumi',l,y,TIP+A3(.2,0,.2)); a_=put('lumi',p,l,y,facekey('neutralTalk' if t<W(289) else 'shock',t,seed=5,closed='smallD' if t>W(289) else '')); M=a_.J['armL']; T=a_.hand('L'); prop('MittenA',at(*(T-A3(0,.05,.02)),rz(math.pi/2)),s=1.25*up) if up>.05 else None
    fly(t,[(a,(45.0,6.6,-1.7),(38.4,7.5,-2.6),50),(W(285),(44.9,6.6,-1.7),(38.4,7.4,-2.6),50),(W(287),(44.8,3.3,-1.6),(38.2,6.35,-2.6),50),(W(288),(44.7,3.3,-1.6),(38.2,6.35,-2.6),50),(W(289)+.1,(43.3,3.2,-1.75),(38.2,6.55,-2.45),48),(b,(43.2,3.2,-1.75),(38.2,6.55,-2.45),48)])
    prop('Shovel',dadshovel(t,L=DD+A3(-1.9,3.0,0),shake=.4,ex='shock',eyes=TIP)); q=life(t,.4); lk=A3(39.9,11.2,FZ); q=look(q,'kit',lk,-.1,TIP); put('kit',q,lk,-.1,facekey('shock',t)); spread(0,(38,0,1.0),4.9); spread(1,(38,0,-5.8),6.2)
    light('key',(41.6,3.0,1.2),TIP+A3(0,1,0),320,'#ffffff',1.8); light('rim',(37,-3.5,2),TIP,700,'#8fd0ff',2.5); light('fill',(35,8,2),(38.4,9,-2.5),420,'#ffc890',3)
shot('30 they matched',cut(284),cut(290),['ground','house','hall'],sky='inside')(s30)
# ---------------------------------------------------------------- 31. "Dad? You told us you found her."
KD=A3(40.4,9.6,FZ); DK=A3(35.7,11.4,FZ)
def s31(t):
    a,b=cut(290),cut(299); fly(t,[(a,(35.4,7.6,-1.2),(40.3,9.6,-1.7),40),(W(292),(35.5,7.7,-1.2),(40.3,9.6,-1.7),40),(W(293)+.05,(35.9,8.3,-1.2),(40.35,9.65,-1.55),36),(W(296),(36.0,8.35,-1.2),(40.35,9.65,-1.55),36),(W(297)+.2,(40.4,7.4,-.7),(35.8,11.2,-.7),42),(b,(40.2,7.5,-.7),(35.8,11.2,-.7),42)])
    yk=-1.75; yd=1.45; p=life(t,.5); p=look(p,'kit',KD,yk,DK+A3(0,0,5.9)); q=ramp(t,W(293),W(294)); p=arm(p,'R',(.05,-.95,-.12),q); put('kit',p,KD,yk,facekey('worried',t,True)); prop('Shovel',dadshovel(t,L=DK,yaw=yd,shake=.6,ex='nervous' if t<W(297) else 'worried',eyes=KD+A3(0,0,4.5) if t<W(298)+.1 else (39.5,9.6,-2.0),low=2.6)); lumiL=A3(38.55,7.6,FZ); r=life(t,.4,seed=6); r=look(r,'lumi',lumiL,.4,KD+A3(0,0,4)); put('lumi',r,lumiL,.4,facekey('worried',t,seed=5)); doors(1,1); finger(t,TIP+A3(0,-.9,0)); spread(0,(38,0,1.0),4.9); spread(1,(38,0,-5.8),6.2)
    light('key',(36.5,5.5,2.5),KD+A3(0,0,4.4),420,'#fff0dc',2.2); light('fill',(40.5,6.6,2.5),DK+A3(0,0,5.4),420,'#fff0dc',2.2); light('rim',(38,-3.5,2),(38,8,-2),900,'#8fd0ff',2.5)
shot('31 you told us',cut(290),cut(299),['ground','house','hall'],sky='inside')(s31)
# ---------------------------------------------------------------- 32. the storm, seven winters ago
SX,SY=-400.,-400.
def sgz(x,y): x-=SX; y-=SY; return (.9*N.noise(V((x*.05,y*.05,9)))+.18*N.noise(V((x*.4,y*.4,3))))*min(1,math.hypot(x,y+2)/14)
def onsnow(P,l,sink=.05): l=np.array(l,float); l[2]=P.z(l[0],l[1])-sink; return l
W32a=Walk([(cut(299)-.5,(SX-1.5,SY+13.5,0)),(cut(305)+.3,(SX+.8,SY+4.0,0))],'walk',1.28,soft=0.); W32c=Walk([(cut(312)-.05,(SX+.6,SY+3.0,0)),(cut(319)+.10,(SX-3.0,SY-15.5,0))],'run',1.28,soft=.15)
BABY=A3(SX+.5,SY-2.2,3.6)
def storm(t,n=2600,c=None): snowfall(t,box=26,fall=6,wind=(15,-3),n=n,size=1.15,center=c)
def cradle(t,mouth=0.,look_=None,up=0.): b=BABY+A3(.10*math.sin(t*1.6),0,.12*math.sin(t*1.6)+up); giant_at(t,dict(foot=(SX+.5,SY+6.5,-1.5),shoulder=(SX+.5,SY+3.2,8.2),headp=(SX+.5+.2*math.sin(t*1.6),SY-.2,8.4),look=look_ if look_ is not None else b-A3(0,2.4,.2),mouth=mouth,soft=.0,roll=.16*math.sin(t*1.6),hands={'L':dict(w=b+A3(2.6,.9,-1.35),z=(-1,-.25,.12),y=(-.12,0,1),curl=.34 and 'relax',size=.95),'R':dict(w=b+A3(-2.6,.4,-1.75),z=(1,-.25,.12),y=(.12,0,1),curl='relax',size=.95)},wind=1.0),life=.4); return b
def s32a(t):
    P=CURP[0]; a,b=cut(299),cut(305); p,l,y=W32a.at(t); l=onsnow(P,l); fly(t,[(a,(SX+4.0,SY-6.5,2.2),(SX-.8,SY+11,4.6),50),(W(301),(SX+3.7,SY-6.0,2.4),(SX-.7,SY+10,4.6),50),(W(302)+.35,(SX+2.6,SY-3.0,4.4),(SX+.0,SY+6.6,5.2),44),(b,(SX+2.5,SY-2.9,4.4),(SX+.3,SY+5.2,5.2),44)])
    p=lean(p,14,0,0); p=arm(p,'R',(-.30,-.75,.62)); p=arm(p,'L',(.10,-.35,-.9),.6); p=look(p,'dadout',l,y,(SX+1,SY-8,4)); put('dadout',p,l,y,facekey('nervous',t,seed=8)); storm(t); light('key',(SX+7,SY-6,9),l+A3(0,0,5),620,'#dcebff',3); light('rim',(SX-7,SY+16,10),l+A3(0,0,5),900,'#8fd0ff',4); bursts(t,[(q[0],(q[1],q[2],P.z(q[1],q[2])),14,2.4,.8) for q in D32[0]])
CURP=[None,None]; D32=[None,None]
def p32a(): P=Patch(SX-6,SX+6,SY-1,SY+15,res=.12,ground=sgz,base='s'); CURP[0]=P; D32[0]=steps_of(lambda t:W32a.at(t),1.28,(W32a.t0,W32a.t1)); return P
shot('32a a storm',cut(299),cut(305),['storm'],sky='storm',patch=p32a,setup=lambda:D32[0],prints=lambda t,D:pressed(D,t))(lambda t,D=None:s32a(t))
def s32b(t):
    a,b=cut(305),cut(312); fly(t,[(a,(SX+2.2,SY-18.5,5.2),(SX-1.0,SY-2,5.9),48),(W(306)+.05,(SX+2.2,SY-18.0,5.2),(SX-.9,SY-2,5.9),48),(W(309),(SX+2.4,SY-9.8,5.6),(SX+.5,SY-1.4,5.3),44),(W(310),(SX+2.3,SY-9.5,5.6),(SX+.5,SY-1.4,5.3),44),(W(311)+.1,(SX+.45,SY-6.7,7.0),(SX+.45,SY-1.9,4.5),40),(b,(SX+.45,SY-6.5,7.0),(SX+.45,SY-1.9,4.5),40)])
    bb=cradle(t); prop('Baby',at(*(bb+A3(0,-.2,.15)),rx(-.45)@rz(.06*math.sin(t*1.6))),s=1.0); L=A3(SX-3.3,SY-9.2,sgz(SX-3.3,SY-9.2)-.1); 
    if t<W(308): p=life(t,.5,seed=8); p=lean(p,8,0,0); yw=math.pi-.35; p=look(p,'dadout',L,yw,bb); put('dadout',p,L,yw,facekey('shock',t,seed=8))
    storm(t,2000); light('key',(SX+5,SY-10,11),bb,900,'#e4f0ff',3); light('fill',(SX-5,SY-9,4),bb,420,'#9fd0ff',3); light('rim',(SX+1,SY+3,15),(SX,SY,8),1500,'#8fd0ff',4)
shot('32b holding a baby',cut(305),cut(312),['storm'],sky='storm')(s32b)
def s32c(t):
    P=CURP[1]; a,b=cut(312),cut(319); p,l,y=W32c.at(t); l=onsnow(P,l); f=A3(math.sin(y),-math.cos(y),0); drop=W(315)
    fly(t,[(a,(SX+3.4,SY-10.2,3.4),(SX+.2,SY+1,5.2),50),(W(313),(SX+3.2,SY-10.8,3.3),(SX+.1,SY,5.0),50),(W(315)+.1,(SX+1.6,SY-18.6,2.6),(SX-.9,SY-6,4.6),50),(W(317),(SX+1.0,SY-20.6,2.0),(SX-1.4,SY-9,4.4),50),(b,(SX+1.0,SY-23.8,2.0),(SX-2.0,SY-12,4.4),50)])
    p=lean(p,8,0,0); p=arm(p,'L',(-.42,-.85,-.30)); p=arm(p,'R',(-.42,-.85,-.30)); p=look(p,'dadout',l,y,cam()); d=put('dadout',p,l,y,facekey('nervous',t,seed=8)); c=(d.hand('L')+d.hand('R'))/2; prop('Baby',at(*(c+f*.05+A3(0,0,1.0)),rz(y)@rx(-.2)),s=.95)
    r=ramp(t,a,W(316)); giant_at(t,dict(foot=(SX+.5,SY+6.5,-1.5),shoulder=(SX+.5,SY+3.6-1.5*r,7.6),headp=(SX+.2,SY-.6-1.6*r,8.2),look=l+A3(0,0,3),mouth=.9*r,hands={'L':dict(w=(SX+4.2,SY-2.2,3.4),z=(-.1,-.8,-.5),y=(0,-.4,-.8),curl='relax'),'R':dict(w=tw(t,[(a,(SX-2.0,SY-2.4,2.6)),(W(316),(SX-1.8,SY-6.2,5.3))]),z=tw(t,[(a,(.8,-.5,.1)),(W(316),(0,-1,.12))]),y=(.1,.1,-1) if t>W(314) else (.12,0,1),curl='relax' if t<W(315) else (.10,.05,.08,.12,.10))},wind=1.0))
    u=t-drop; m0=c+A3(.6,0,.4); g=P.z(SX+.7,SY-13.4); 
    if t>=W(316): u=t-W(316); z=max(g+.25,m0[2]*0+4.0-.5*22*u*u); prop('MittenB',at(SX-.1,SY-14.2+0,z,rx(1.35 if z<=g+.3 else 1.35*min(1,u*2.5))@ry(.5)),s=1.25)
    storm(t); light('key',(SX+7,SY-16,9),l+A3(0,0,5),900,'#dcebff',3); light('rim',(SX-6,SY+8,14),(SX,SY-3,7),1800,'#8fd0ff',4); bursts(t,[(q[0],(q[1],q[2],P.z(q[1],q[2])),18,3.4,.9) for q in D32[1]])
def p32c(): P=Patch(SX-8,SX+7,SY-19,SY+4.5,res=.12,ground=sgz,base='s'); CURP[1]=P; D32[1]=steps_of(lambda t:W32c.at(t),1.28,(W32c.t0,W32c.t1)); return P
shot('32c so I ran',cut(312),cut(319),['storm'],sky='storm',patch=p32c,setup=lambda:D32[1],prints=lambda t,D:pressed(D,t))(lambda t,D=None:s32c(t))
# ---------------------------------------------------------------- 33. he puts the shovel down
def s33(t):
    a,b=cut(319),cut(330); fly(t,[(a,(39.8,6.0,-2.4),(35.9,11.3,-2.0),48),(W(320),(39.7,6.1,-2.4),(35.9,11.3,-2.0),48),(W(323)+.1,(39.9,6.2,-1.9),(36.1,11.0,-2.1),54),(W(325),(39.4,7.6,-.9),(35.95,11.3,-.75),42),(b,(39.0,8.1,-.85),(35.95,11.3,-.75),41)])
    d=W(323)-.12; r=ramp(t,W(320)-.1,d); M=dadshovel(t,L=DK,yaw=.75,shake=.4*(1-r),ex='worried',eyes=(38.2,8.5,-4.5) if t<W(325) else (38.6,8.6,-2.2),low=.7+1.3*r,talk=t>W(324),tears=t>W(326),hold=1-ramp(t,d,d+.25))
    F=at(37.7,8.6,FZ+.17,rz(.75+math.pi/2)@ry(math.pi/2)); u=clamp((t-d)/.22)**2
    if t>=d: M0=np.array(M); M=at(*(M0[:3,3]*(1-u)+F[:3,3]*u),slerp(M0[:3,:3],F[:3,:3],u))
    prop('Shovel',M); lumiL=A3(38.55,7.0,FZ); r=life(t,.4,seed=6); yl=math.pi-.6; r=look(r,'lumi',A3(40.6,8.2,FZ),-2.1,DK+A3(0,0,5)); put('lumi',r,A3(40.8,8.0,FZ),-2.1,facekey('worried',t,seed=5)); doors(1,1); spread(0,(38,0,1.0),4.9); spread(1,(38,0,-5.8),6.2)
    light('key',(39.5,6.2,2.6),DK+A3(0,0,5.2),460,'#fff0dc',2.2); light('rim',(38,-3.5,2),(38,8,-2),900,'#8fd0ff',2.5); light('fill',(33.5,14,3),DK+A3(0,0,5),420,'#ffb070',2)
shot('33 he put it down',cut(319),cut(330),['ground','house','hall'],sky='inside')(s33)

# ---------------------------------------------------------------- 34. seven winters, every window
WG=lambda t,a,b,x0,x1:x0+(x1-x0)*ramp(t,a,b)
def wander(t,x,y,yw,hz=9.0,soft=0.,**k):
    f=A3(math.sin(yw),-math.cos(yw),0); sd=A3(math.cos(yw),math.sin(yw),0); bd=A3(x,y,-.3); bob=.25*math.sin(t*4.2); h=dict(foot=bd-f*1.5,shoulder=bd+f*.8+A3(0,0,9.6+bob*.5),headp=bd+f*3.6+A3(0,0,hz+bob),look=bd+f*16+A3(0,0,hz-6),mouth=.1,soft=soft,roll=.05*math.sin(t*2.1),yaw=yw,hands={q:dict(w=tuple(bd+sd*4.5*sg+f*(1.2+1.4*sg*math.sin(t*2.1))+A3(0,0,3.6)),z=(0,-.1,-1),y=tuple(-sd*sg),curl='relax') for q,sg in(('L',1),('R',-1))}); h.update(k); return giant_at(t,h)
def s34a(t):
    a,b=cut(330),cut(332); x=-34-7.5*(t-a+.6); wander(t,x,-13.5,-math.pi/2+.35,8.2); fly(t,[(a,(-62,-33,9.5),(-39,-10,5.2),46),(b,(-61,-31.5,9.0),(-42.5,-10,5.2),46)]); light('key',(-60,-34,20),(-42,-12,7),4200,'#a9ccff',7); light('rim',(-30,2,24),(-42,-12,9),4200,'#3dffb0',7); snowfall(t,box=34,keep=OUT); trail(t,a-.6,-34,-7.5)
P34=[None]
def p34(): P34[0]=Patch(-56,-24,-20,-6.5,res=.25,depth=.9); return P34[0]
def trail(t,t0,x0,v): pass
shot('34a seven winters',cut(330),cut(332),['ground','back','aurora','street','tobias'],patch=p34,setup=lambda:[(cut(330)-.6+k*.13,-32.5-7.5*k*.13,-13.6,0,1.9,1.9) for k in range(-9,16)],prints=lambda t,D:[('path',[(-20,-13.7),(-34-7.5*(t-cut(330)+.6)+1.2,-13.4)],2.6)])(lambda t,D=None:s34a(t))
def s34b(t):
    a,b=cut(332),cut(336); q=(t-a)/(b-a); x=-22-50*q; fly(t,[(a,(-15,-14.5,5.4),(-28,-1,5.2),52),(W(333),(-25.5,-14.3,5.2),(-38,-1,5.2),52),(W(335),(-54.5,-13.4,5.0),(-67,-.5,5.0),50),(b,(-61.4,-10.2,4.9),(-68,.2,4.7),46)])
    atw(t,'girl',-28,'R',-.95,4.0,'worried',3); atw(t,'tobias',TX,'R',-1.0,4.0,'worried',2) ; atw(t,'kid',-68,'L',1.1,4.1,'shock' if t>W(335) else 'nervous',4); on=W(335)-.05
    [frost(n,warm=[(o,4.0,.9)]) for n,o in(('S0',-.95),('S1',-1.0),('S2',1.1))]; giant_at(t,dict(foot=(-77,-9,0),shoulder=(-76,-9.6,10.2),headp=(-73.8,-10.4,9.6),look=(-66,-3,4.5),mouth=.3,roll=-.1,hands={'L':gw(t,-68.5,1.1,1.1,on=on,el=(-72,-11,3)),'R':REST('R',(-81,-11,4))})); light('key',(-62,-13,10),(-68,0,5),700,'#a9ccff',3.5); light('rim',(-84,-6,20),(-74,-9,9),2400,'#3dffb0',5); snowfall(t,keep=OUT)
shot('34b every window',cut(332),cut(336),['ground','back','aurora','street','tobias'])(s34b)
def s34c(t):
    a,b=cut(336),cut(344); hd=A3(-38,-13.2,8.4+.12*math.sin(t*1.3)); pm=A3(-38.3,-18.3,4.55+.1*math.sin(t*1.3+.6)); fly(t,[(a,(-33.2,-31.0,6.6),(-38,-12,7.4),46),(W(337),(-33.4,-30.4,6.6),(-38,-12,7.4),46),(W(340),(-36.6,-25.4,6.9),(-38,-14,7.6),42),(W(341),(-36.7,-25.1,6.9),(-38,-14,7.5),42),(W(343),(-39.4,-24.9,6.9),(-39.4,-16.5,6.1),40),(b,(-39.4,-24.6,6.9),(-39.4,-16.5,6.1),40)])
    giant_at(t,dict(foot=(-38,-8.5,-1.2),shoulder=(-38,-11.0,7.6),headp=hd,look=(-38.2,-19.5,3.2),mouth=0.,soft=0.,roll=.14,hands={'R':dict(w=pm+A3(-2.6,1.3,-1.0),z=(.86,-.45,.18),y=(-.15,.1,1),curl=((-.05,.10,.15),)*4+((.1,.2,.2),),size=1.0,el=(-46,-12,2)),'L':dict(w=pm+A3(3.4,2.4,-1.6),z=(-.86,-.2,.25),y=(.2,.1,1),curl='relax',size=1.0,el=(-30,-12,2))})); c=GI.J['R']['palm']+A3(1.9,-.8,.9); prop('MittenB',at(*(GI.J['R']['M']@np.array([0,.62,3.4,1]))[:3],rz(.15+.08*math.sin(t))),s=1.7)
    light('key',(-44,-24,12),hd,900,'#a9ccff',4); light('fill',(-35.5,-22.5,6.5),pm+A3(0,0,1),160,'#ffe2c0',1.5); light('rim',(-31,-6,17),hd,1700,'#3dffb0',4); snowfall(t,fall=2.2)
shot('34c only one hand',cut(336),cut(344),['ground','back','aurora','street','tobias'])(s34c)
# ---------------------------------------------------------------- 35. it touches the wall, it touches the lamp
def reachin(t,tip,dir_,size=1.0,**k):
    tip=np.asarray(tip,float); d=nrm(dir_); L_=(3.2+3.7+1.6)*.66*size; sd=nrm(np.cross(A3(0,0,1),d)); w=tip-d*L_-sd*1.0*size
    for _ in range(3):
        giant_at(t,dict(foot=k.get('ft_',(41,-14,GH-2)),shoulder=k.get('sh_',(41,-9.0,1.4)),headp=k.get('head_',(40.2,-6.0,-.2)),look=k.get('look_',tip),mouth=k.get('mouth',.15),soft=k.get('soft',0.),gaze=k.get('gaze',(0,0)),roll=-.1,hands={'R':dict(w=w,z=d,y=(0,0,-1),curl='point',size=size,el=k.get('el',(38,-3,-4))),'L':dict(w=k.get('lw_',(46.5,-6,-4)),z=(0,-.2,-1),y=(-1,0,0),curl='relax')}),life=.3); e=tip-GI.J['R']['tips'][3]; w=w+e
        if np.linalg.norm(e)<.02: break
def s35(t):
    a,b=cut(344),cut(360); w1=A3(34.4,.42,-1.7); l1=A3(41.25,3.0,-.55); q=ramp(t,W(351)+.35,W(353)+.12); out=ramp(t,W(359),b); doors(1.3,1)
    tip=w1*(1-q)+l1*q+A3(.0,2.2*math.sin(math.pi*q),.5*math.sin(math.pi*q))+A3(1.2,1.5,.2)*(1-ramp(t,a,W(345)+.05))+A3(-.5,.6,.1)*out; dr=nrm(A3(-.74,-.66,-.05)*(1-q)+A3(.94,-.30,.05)*q+A3(0,.35,0)*math.sin(math.pi*q)); reachin(t,tip,dr)
    fly(t,[(a,(37.6,10.8,-1.1),(35.6,.6,-1.7),52),(W(346),(37.4,10.3,-1.1),(35.5,.6,-1.7),52),(W(349),(36.6,9.0,-1.2),(34.8,.4,-1.4),50),(W(352),(36.7,9.2,-1.2),(35.0,.4,-1.4),50),(W(354)+.1,(40.4,10.6,-.9),(40.7,2.6,-1.3),56),(W(357),(40.4,10.3,-.9),(40.8,2.6,-1.3),56),(b,(40.3,8.9,-.8),(41.4,2.6,-1.1),50)])
    spread(0,(38,0,1.0),4.9); spread(1,(38,0,-5.8),6.2); spread(2,w1,8.2*ramp(t,W(347)-.1,W(351)+.15)-.2 if t>W(347)-.1 else -50); on=W(357)-.12; k=ramp(t,on,on+.35); spread(3,l1+A3(.9,0,-1),4.6*k if k>0 else -50); fl=1-k*(1 if t>on+.3 else .5+.5*math.sin(t*70)); O_['HLampLight'].data.energy=800*max(0,fl); O_['HLampLight'].data.color=srgb('#ffb060')[:3] if k<.9 else srgb('#8fd0ff')[:3]
    if k>=.9: O_['HLampLight'].data.energy=160
    bursts(t,[(W(347)-.05,tuple(w1),40,3.5,.9),(on,tuple(l1+A3(.3,0,0)),40,3.0,.9)]); light('key',(34,9,3.2),(36,0,-1.5),420,'#dcebff',3); light('rim',(38,-3.5,2),(38,8,-2),700,'#8fd0ff',2.5)
shot('35 wall and lamp',cut(344),cut(360),['ground','house','hall'],sky='inside',exp=.1)(s35)
# ---------------------------------------------------------------- 36. it touches Lumi
L36=A3(38.3,9.0,FZ)
def s36(t):
    a,b=cut(360),W(365)-.05; on=W(362)+.05; nose=L36+A3(0,-.62,3.40); tip=nose+A3(0,-.05,.0)+A3(0,-2.6,.5)*(1-ramp(t,a-.1,on))+A3(-.35,-.9,-.75)*ramp(t,W(363)+.1,W(364)-.05); doors(1.3,1); reachin(t,tip,(.02,1,-.06),el=(38,-3,-4))
    g=t>W(364)-.12; p=life(t,.4,seed=6); p=head(p,0,-3-5*ramp(t,W(364),W(364)+.2)+(3*math.sin(t*24) if g else 0)); p=lean(p,0,0,0); f='nervous' if t<on else 'shock' if t<on+.55 else 'neutralTalk' if not g else 'laugh'; put('lumi',p,L36,0,facekey(f,t,seed=5,closed='smallD' if f=='neutralTalk' else 'bigD' if g else ''))
    fly(t,[(a,(44.3,4.2,-1.4),(38.1,8.0,-2.45),50),(W(361),(44.0,4.2,-1.4),(38.1,8.0,-2.45),50),(W(362),(41.2,5.3,-1.9),(38.35,8.5,-2.5),44),(W(363)+.1,(41.0,5.2,-1.9),(38.35,8.5,-2.5),44),(W(364)+.1,(40.0,5.3,-2.1),(38.4,8.9,-2.55),38),(b,(39.95,5.35,-2.1),(38.4,8.9,-2.55),38)])
    lk=A3(36.4,12.6,FZ); q=life(t,.4); q=look(q,'kit',lk,.2,nose); q=arm(q,"L",(-.1,-.9,-.5),ramp(t,W(361),W(361)+.15)); put('kit',q,lk,.2,'scream__' if t<W(364) else facekey('shock',t)); spread(0,(38,0,1.0),6.9); spread(1,(38,0,-5.8),6.2); O_['HLampLight'].data.energy=100
    light('key',(42.0,6.2,1.5),L36+A3(0,0,3.3),420,'#fff0dc',2); light('rim',(38,-3.5,2),(38,8,-2),900,'#8fd0ff',2.5); light('fill',(34,8,2),L36+A3(0,2,3),420,'#ffc890',3)
    if on<t<on+1.2: bursts(t,[(on,tuple(nose),18,1.4,.8)],g=2.5)
shot('36a it touched Lumi',cut(360),W(365)-.05,['ground','house','hall'],sky='inside',exp=.1)(s36)
def s36b(t):
    a,b=W(365)-.05,W(367)-.04; q=ramp(t,a+.10,a+.62); doors(1.3,1); hd=A3(38.1,-5.2,-1.6+.10*math.sin(t*3)); giant_at(t,dict(foot=(38,-14,GH-3),shoulder=(38,-10.2,.4),headp=hd,look=(38.3,6,-3.0),mouth=.12*(1-q),soft=q,gaze=(0,-.12),roll=.10*(1-q)-.10*q,hands={'R':dict(w=(35.2,-3.4,-6.4),z=(.1,.5,.5),y=(0,1,.2),curl='relax'),'L':dict(w=(41.4,-3.4,-6.4),z=(-.1,.5,.5),y=(0,1,.2),curl='relax')}),life=.5)
    fly(t,[(a,(38.6,5.6,-2.9),(38.1,-4,-1.5),50),(b,(38.5,3.9,-2.7),(38.1,-4,-1.45),48)]); spread(0,(38,0,1.0),6.9); spread(1,(38,0,-5.8),6.2); light('key',(39.6,1.2,1.4),hd,120+200*q,'#e8f0ff',1.6); light('rim',(43,-9,4),hd,800,'#8fd0ff',2.5); light('fill',(33,-7,2),hd,420,'#3dffb0' if q<.5 else '#ffc890',2.5); snowfall(t,box=14,center=(38,-8,-1),keep=lambda p:p[:,1]<-1.2)
shot('36b real eyes',W(365)-.05,W(367)-.04,['ground','back','house','hall'],sky='inside',exp=.15)(s36b)

# ---------------------------------------------------------------- 37-42. outside on the steps: it takes her, he holds on, it lets go first
PALM=A3(40.30,-5.45,-4.85); HOLD=A3(39.80,-4.22,-2.80); KP=A3(38.35,-1.95,FZ-.02); KY=.18
def sitting(p): o=dict(p); o['lL']=limb((.10,-1,-.18),1); o['lR']=limb((-.10,-1,-.18),-1); return o
def big(t,palm,look_,soft=1.,gaze=(0,0),hd=A3(41.3,-13.4,4.6),sh=A3(42.3,-13.8,1.6),ft=A3(44.5,-17.5,GH-1),open_=0.,mouth=0.,size=1.25,yaw=None,other=None,roll=0.,z=(-.85,.50,.06),life_=.6,**k):
    """The giant kneels in the snow with one palm up. `palm`: the middle of the open hand."""
    z=nrm(z); y=A3(0,0,1)-z*z[2]; w=np.asarray(palm,float)-z*1.9*.66*size-nrm(y)*.30*size; cu=((-.12,-.10,-.05),)*4+((.1,.1,.1),) if open_>.5 else ((.10+.0*open_,.42*(1-open_),.50*(1-open_)),)*4+((.25,.35,.3),)
    H={'R':dict(w=w,z=z,y=y,curl=cu,size=size,el=sh+A3(-7,2,-8)),'L':other or dict(w=sh+A3(5.2,2.6,-6.4),z=(-.1,.3,-1),y=(-1,0,0),curl='relax')}
    return giant_at(t,dict(foot=ft,shoulder=sh,headp=hd,look=look_,mouth=mouth,soft=soft,gaze=gaze,roll=roll,yaw=yaw,hands=H,**k),life=life_)
def onpalm(t,palm,yw,ex,armto=None,eyes=None,seed=5,wave=0.):                      # Lumi sits on the hand
    p=sitting(life(t,.4,seed=6)); base=np.asarray(palm,float)+A3(0,0,.10-1.14); M=at(*base,rz(yw)); a=who('lumi')
    for sd in 'LR':
        p=arm(p,sd,(.30,-.35,-.9))
        if wave and sd=='R': p=arm(p,sd,(.4,-.3,.9),wave)
    if eyes is not None: 
        a.solve(p,(0,0,0),0,feet=False); h=(M@a.J['head']@np.array([0,0,.6,1]))[:3]; d=rz(yw).T@(np.asarray(eyes,float)-h); p=head(p,clamp(math.atan2(d[0],-d[1])/D2,-75,75),clamp(math.atan2(-d[2],math.hypot(d[0],d[1]))/D2,-35,35))
    if armto is not None:
        side,tg,w=armto; sg=1 if side=='L' else -1; T=(rz(yw)@p['T']); a.solve(p,(0,0,0),0,feet=False); S_=(M@a.J['arm'+side][:,3])[:3]; q=a.k; d=T.T@(np.asarray(tg,float)-S_)/q; R_=limb(d,sg)
        for _ in range(5): m=R_@A3(sg*.5,0,-2.); R_=orth(axang(*_arc(nrm(m),nrm(d))))@R_
        p['a'+side]=slerp(p['a'+side],R_,w)
    return rigid('lumi',p,M,ex)
def outlight(c,warm=1.0,k=1.0): light('key',c+A3(5,-8,7),c,760*k,'#eaf2ff',3.5); light('fill',c+A3(6,-3,1.5),c,260*k*warm,'#e4e8f4',3); light('rim',c+A3(3,7,9),c,1100*k,'#8fd0ff',4)
SETO=['ground','back','aurora','house','hall','lroom']
def s37(t):
    a,b=cut(367)+.03,cut(378); up=ramp(t,W(369)-.05,W(370)+.45); tn=ramp(t,W(372)+.05,W(374)+.2); pm=A3(38.6,-4.6,-5.25)*(1-up)+A3(39.9,-7.4,-1.9)*up; pm=pm*(1-tn)+A3(41.6,-9.0,-2.4)*tn; hd=A3(38.4,-12.6,3.2)*(1-tn)+A3(42.0,-14.6,4.8)*tn; lk=(pm+A3(0,0,2))*(1-tn)+A3(47,-34,1)*tn
    big(t,pm,lk,hd=hd,sh=hd+A3(1.2*tn,-.8+1.4*tn,-3.0),ft=A3(42,-17.5,GH-1),yaw=float(math.pi*(1-tn)+.25*tn+0*t),z=(0,1,.05) if tn<=0 else nrm(A3(0,1,.05)*(1-tn)+A3(-.75,.55,.06)*tn),mouth=.15*(1-tn))
    onpalm(t,pm,.0*(1-tn)+math.pi*.9*(1-tn)+2.6*tn,facekey('bigHappy' if t<W(372) else 'worried',t,seed=5),eyes=hd if t<W(373) else KP+A3(0,0,4.6)); doors(1.3,1)
    fly(t,[(a,(38.5,3.4,-2.5),(38.5,-5.0,-3.4),52),(W(369)-.05,(38.4,2.6,-2.4),(38.6,-5.4,-3.0),52),(W(370)+.3,(39.2,-1.6,-1.7),(39.5,-9.8,.0),58),(W(372),(39.3,-1.7,-1.7),(39.6,-9.9,.1),58),(W(375),(46.6,-3.4,-.4),(41.0,-11.4,.6),58),(b,(46.8,-3.5,-.4),(41.0,-11.4,.5),58)]); outlight(A3(39.5,-8.5,-1)); snowfall(t,keep=OUT)
shot('37 it picked her up',cut(367)+.03,cut(378),SETO,sky='night')(s37)
def icearm(a,side,t,T_):                                                          # ice climbs from the hand to the shoulder; T_: when each ring comes, or (time it breaks)
    for q in range(6):
        g=snap(t,T_[q],.14,.18); prop(f'IceArm{q}',a.J['arm'+side],s=g*(1.0)) if g>0 else None
def tug(t,look_,ex='grittedAngry',exl='worried',eyes=None,ice=None,soft=1.,gaze=(0,0),hd=A3(41.3,-13.4,4.6),talk=False,grab=1.,open_=0.,headto=None,pull=1.,down=0.,roll=0.,lumieyes=None,face=None):
    tr=.025*math.sin(t*37)*pull; H=HOLD+A3(.05*math.sin(t*2.3)*pull+tr,-.06*math.sin(t*2.3)*pull,0); p=life(t,.3); p=lean(p,7*pull*grab,0,0); p=look(p,'kit',KP,KY,eyes if eyes is not None else hd); a=who('kit'); p=a.reach(p,'L',H,KP,KY,grab)[0]; p=arm(p,'R',(.55,.45,-.75),grab); a=put('kit',p,KP,KY,face or facekey(ex,t,talk)); pm=PALM+A3(0,0,-1.0*down)
    big(t,pm,look_,soft=soft,gaze=gaze,hd=hd,sh=hd+A3(1.4,-.5,-2.9),open_=open_,roll=roll); onpalm(t,pm,2.75,facekey(exl,t,seed=5),armto=('R',H,grab),eyes=lumieyes if lumieyes is not None else KP+A3(0,0,4.5)); doors(1.3,1); spread(0,(38,0,1.0),4.0)
    if ice: icearm(a,'L',t,ice)
    return a,H
def s38(t):
    a,b=cut(378),cut(383); g=ramp(t,W(380)-.08,W(380)+.14); fly(t,[(a,(47.6,-5.4,.2),(39.5,-4.0,-2.2),52),(W(379)+.05,(47.4,-5.4,.1),(39.5,-4.0,-2.2),52),(W(381),(45.6,-6.6,.1),(39.6,-4.0,-2.3),48),(b,(45.4,-6.6,.1),(39.6,-4.0,-2.3),48)])
    tug(t,A3(47,-34,1),ex='shock' if t<W(380) else 'grittedAngry',grab=g,pull=ramp(t,W(381),W(382)),eyes=HOLD+A3(.8,-1.5,.8)); outlight(HOLD); snowfall(t,keep=OUT)
shot('38 I grabbed her hand',cut(378),cut(383),SETO)(s38)
ICET=[W(387),W(389)-.03,W(391)+.05,W(392)+.02,W(392)+.30,W(392)+.55]
def s39(t):
    a,b=cut(383),cut(393); fly(t,[(a,(44.4,-6.8,-.2),(39.6,-4.0,-2.3),44),(W(385),(44.2,-6.8,-.2),(39.6,-4.0,-2.3),44),(W(388),(42.9,-6.6,-.6),(39.6,-3.9,-2.4),42),(W(390),(42.8,-6.5,-.6),(39.6,-3.8,-2.35),42),(W(392),(42.9,-7.0,.7),(38.9,-2.7,-1.8),44),(b,(42.8,-7.0,.7),(38.9,-2.6,-1.75),44)])
    a_,H=tug(t,A3(47,-34,1),ex='shock' if W(387)<t<W(389)+.2 else 'grittedAngry' if t<W(391) else 'nervous',ice=ICET,eyes=HOLD+A3(.4,-.5,.6) if W(386)<t<W(391) else None); bursts(t,[(q,tuple(H+(KP+A3(1,0,4)-H)*(i/6)),12,2.0,.6) for i,q in enumerate(ICET)]); outlight(HOLD); snowfall(t,keep=OUT)
shot('39 the ice came up',cut(383),cut(393),SETO)(s39)
def s40(t):
    a,b=cut(393),cut(405); L=A3(37.0,3.4,FZ); r=ramp(t,a,a+.2); fly(t,[(a,(35.0,-4.6,-1.0),(37.0,3.2,-.6),46),(W(394)+.1,(35.2,-3.9,-.9),(37.0,3.2,-.55),42),(W(395)+.2,(35.2,-3.7,-.9),(37.0,3.2,-.55),42),(W(397)+.1,(36.3,-6.9,-1.3),(38.6,-2.1,-1.7),42),(W(402),(36.4,-6.7,-1.3),(38.6,-2.1,-1.7),42),(W(404)+.1,(36.9,-5.4,-1.35),(38.45,-2.1,-1.6),38),(b,(36.95,-5.3,-1.35),(38.45,-2.1,-1.6),38)])
    if t<W(397)+.3: p=life(t,.6,seed=7); p=lean(p,10*r,0,0); p=arm(p,'R',(.15,-.85,.45),r); p=arm(p,'L',(.5,-.6,.5),r); p=look(p,'dad',L,.15,HOLD); put('dad',p,L,.15,'scream__' if t<W(395) else facekey('nervous',t,seed=7))
    tug(t,A3(47,-34,1),ex='worried' if t>W(397) else 'grittedAngry',ice=[0]*6,talk=t>W(397),eyes=None if t<W(397) else cam()); outlight(A3(38.3,-2,-1.5)); light('fill',(34.5,-3.4,2.5),(37,3.0,-1),420,'#fff0dc',2); snowfall(t,keep=OUT)
shot('40 let go',cut(393),cut(405),SETO)(s40)
def s41(t):
    a,b=cut(405),cut(416); q=ramp(t,W(405)-.1,W(407)+.25); m=ramp(t,W(410)-.05,W(411)+.15); hd=A3(41.3,-13.4,4.6)*(1-q)+A3(40.9,-10.6,2.2)*q; lk=A3(47,-34,1)*(1-q)+((KP+A3(0,0,4.6))*(1-.8*m)+(HOLD+A3(-.5,1,.2))*.8*m)*q
    fly(t,[(a,(35.5,-1.5,-.8),(40.3,-8.6,.4),54),(W(406)+.05,(35.7,-1.6,-.8),(40.4,-8.8,.5),54),(W(408)+.1,(37.0,-2.6,-.15),(40.9,-10.0,1.7),46),(W(411),(37.1,-2.9,-.1),(40.9,-10.0,1.6),46),(W(414)-.1,(43.3,-7.2,.7),(38.9,-2.8,-1.9),44),(W(415)+.35,(43.2,-7.1,.7),(38.9,-2.8,-1.9),44),(b,(42.6,-6.8,.6),(38.8,-2.6,-1.7),42)])
    tug(t,lk,ice=[0]*6,hd=hd,gaze=(.12*(1-m)-.30*m,-.10-.20*m),roll=-.10*m,ex='worried' if t<W(414) else 'nervous',eyes=hd if t<W(413) else None); light('key',(37.4,-6.0,4.5),hd,420,'#e8f0ff',2.2); light('rim',(45,-6,8),hd,900,'#8fd0ff',3); light('fill',(45.5,-7,1.8),HOLD,420,'#dcebff',2.5); snowfall(t,keep=OUT)
shot('41 it looked at my arm',cut(405),cut(416),SETO)(s41)
def s42(t):
    a,b=cut(416),cut(426); o=W(423)-.02; op=t>o; hd=A3(40.9,-10.6,2.2)+A3(0,-1.0,.3)*ramp(t,o,W(425)+.4); fly(t,[(a,(47.6,-5.6,.2),(39.8,-3.8,-2.2),54),(W(418),(47.4,-5.6,.1),(39.8,-3.8,-2.2),54),(W(420)+.05,(44.15,-7.9,-1.4),(39.8,-2.8,-2.4),52),(W(423),(44.0,-7.8,-1.4),(39.8,-2.8,-2.4),52),(W(425)+.05,(43.9,-7.6,-1.35),(39.7,-2.7,-2.3),52),(W(425)+.4,(43.2,-6.6,-1.3),(38.8,-2.2,-1.9),46),(b,(43.1,-6.5,-1.3),(38.8,-2.2,-1.9),46)])
    d=ramp(t,o,W(424)+.2); br=W(424)+.12; a_,H=tug(t,(PALM+A3(-.6,1.5,.6)),hd=hd,ice=[0]*6 if t<br else None,open_=1. if op else 0.,down=d*1.15,pull=1-d,grab=1-ramp(t,br+.15,br+.5),ex='nervous' if t<o else 'shock',eyes=None,exl='worried' if t<o else 'shock',gaze=(-.15,-.25),lumieyes=None if t<W(422) else PALM+A3(-1.5,2.0,.1)); S_=KP+A3(1.0,0,4.0)
    if t>=br: bursts(t,[(br,tuple(H+(S_-H)*i/6),26,3.2,.9) for i in range(7)])
    outlight(PALM+A3(-.5,1.5,1.5)); snowfall(t,keep=OUT)
shot('42 it let go first',cut(416),cut(426),SETO)(s42)
# ---------------------------------------------------------------- 43. down on our steps, the other mitten, alone into the snow
LS=A3(40.45,-3.2,FZ-.02)
def s43a(t):
    a,b=cut(426),cut(433); q=ramp(t,W(427)-.1,W(429)+.25); of=ramp(t,W(430)-.05,W(432)); pm=A3(40.6,-6.6,-3.6)*(1-q)+A3(40.2,-4.55,FZ+.0)*q; pm=pm+A3(.9,-3.2,-.9)*of; hd=A3(40.9,-11.2,2.2); st=ramp(t,W(429)+.2,W(430)+.15)
    big(t,pm,LS+A3(0,-.5,2.6),hd=hd,sh=hd+A3(1.4,-1.5,-2.6),open_=1.,z=(-.25,.95,-.05+.0*q)); p0=A3(40.2,-4.55,FZ); 
    if st<=0: onpalm(t,pm,2.75,facekey('happyArcs',t,seed=5,closed='smileU'),eyes=KP+A3(0,0,4))
    else:
        w=Walk([(W(429)+.2,(40.15,-3.45,0)),(W(431)+.1,tuple(LS*A3(1,1,0)))],'stroll',.76,turn0=2.75,turn1=.25) if 'w43' not in LOCS else LOCS['w43']; LOCS['w43']=w; p,l,y=w.at(t,life(t,.4,seed=6)); u=ramp(t,W(429)+.12,W(429)+.34); z=FZ-.02+.55*(1-u); put('lumi',look(p,'lumi',l+A3(0,0,z),y,hd,ramp(t,W(431),W(432))),l+A3(0,0,z),y,facekey('happyArcs',t,seed=5,closed='smileU'))
    p=life(t,.4); p=look(p,'kit',KP,.5,LS+A3(0,0,2.8) if t>W(429) else pm+A3(0,0,2)); put('kit',p,KP,.5,facekey('shock' if t<W(429) else 'worried',t)); doors(1.3,1); L=A3(37.0,2.6,FZ); q_=life(t,.4,seed=7); q_=look(q_,'dad',L,.2,LS+A3(0,0,3)); put('dad',q_,L,.2,facekey('worried',t,seed=7))
    fly(t,[(a,(47.0,-6.2,-1.0),(39.6,-4.4,-2.4),54),(W(427),(46.8,-6.2,-1.0),(39.6,-4.4,-2.5),54),(W(430)+.1,(44.6,-7.2,-2.2),(39.1,-2.6,-2.9),48),(b,(44.4,-7.2,-2.2),(39.1,-2.6,-2.9),48)]); outlight(LS+A3(0,-1,3)); snowfall(t,keep=OUT)
shot('43a down on the steps',cut(426),cut(433),SETO)(s43a)
def s43b(t):
    a,b=cut(433),W(438)+.02; hd=A3(40.9,-11.0,1.6); tg=LS+A3(.36,-1.55,2.42); tip=tg+A3(0,-.62,.55)+A3(.4,-1.6,.9)*(1-ramp(t,a-.1,W(436)-.05))+A3(.2,-1.4,.7)*ramp(t,W(437)+.02,b+.1); d=nrm(A3(-.10,.95,-.42)); w=tip-d*(8.5*.66)
    for _ in range(3):
        giant_at(t,dict(foot=(44,-17.5,GH-1),shoulder=hd+A3(1.4,-1.5,-1.6),headp=hd,look=LS+A3(0,0,2.6),soft=1.,gaze=(-.1,-.2),hands={'R':dict(w=w,z=d,y=(0,-.42,-.9),curl='point',size=1.0,el=(33,-14,-6)),'L':dict(w=(46,-10,-5),z=(0,.4,-1),y=(-1,0,0),curl='relax')})); e=tip-GI.J['R']['tips'][3]; w=w+e
    p=life(t,.4,seed=6); a_=who('lumi'); p=a_.reach(p,'L',tg+A3(0,.25,-.35),LS,.0,ramp(t,a-.1,W(435)))[0]; p=look(p,'lumi',LS,0,tg if t<W(437)+.1 else hd); a_=put('lumi',p,LS,0,facekey('neutralTalk' if t<W(436) else 'bigHappy',t,seed=5,closed='smallD' if t<W(436) else '')); on=t>=W(436)+.06; T=a_.hand('L'); TI=GI.J['R']['tips'][3]
    Mr=a_.J['armL'][:3,:3]/a_.k; prop('MittenB',at(*(T+Mr@A3(0,0,.05)),Mr@rx(math.pi)@rz(math.pi)) if on else at(*(TI-d*.5),np.stack([nrm(np.cross(A3(0,0,1),d)),np.cross(d,nrm(np.cross(A3(0,0,1),d))),d],1)@rz(math.pi)),s=1.2)
    q=life(t,.4); q=look(q,'kit',KP,.7,tg); put('kit',q,KP,.7,facekey('worried',t)); doors(1.3,1); fly(t,[(a,(46.6,-7.6,-1.8),(40.55,-4.8,-3.2),46),(W(435),(46.4,-7.6,-1.8),(40.55,-4.8,-3.2),46),(b,(45.6,-7.6,-2.0),(40.6,-4.5,-3.15),42)]); outlight(LS+A3(0,-1,3)); snowfall(t,keep=OUT)
shot('43b the other mitten',cut(433),W(438)+.02,SETO)(s43b)
GO=(W(438)-.2,42.5,-15.0); 
def gopos(t): d=max(0,t-GO[0]); return GO[1]-1.1*d,GO[2]-7.4*d
def s43c(t):
    a,b=W(438)+.02,cut(446); x,y=gopos(t); wander(t,x,y+0,-.12,8.6,soft=1.,look=A3(x-3,y-16,-4+GH+6)) if False else walkaway(t,x,y)
    fly(t,[(a,(36.5,4.6,-1.3),(40.6,-9,-1.8),54),(W(439),(36.5,4.2,-1.3),(40.6,-9,-1.8),54),(W(440)+.1,(36.4,-.2,-.6),(40.6,-14,-2.0),54),(W(442),(36.0,-3.6,1.6),(40.0,-20,-2.6),50),(W(444),(36.0,-3.9,1.9),(39.8,-21,-2.8),50),(b,(36.0,-4.2,2.1),(39.6,-22,-3.0),50)])
    for n,l,yw,ex,sd in(('kit',KP,.2,'worried',0),('lumi',LS,-.1,'worried',6)): p=life(t,.4,seed=sd); p=look(p,n,l,yw,(x,y,GH+7)); a_=put(n,p,l,yw,facekey(ex,t,seed=sd))
    Mr=who('lumi').J['armL'][:3,:3]/.76; prop('MittenB',at(*who('lumi').hand('L'),Mr@rx(math.pi)@rz(math.pi)),s=1.2); doors(1.3,1); light('key',(30,-20,10),(x,y,GH+6),1500,'#a9ccff',5); light('rim',(48,-34,14),(x,y,GH+6),2600,'#8fd0ff',6); snowfall(t,box=30,keep=OUT)
def walkaway(t,x,y,turn=0.,soft=1.,sad=1.,nod=0.):
    yw=-.10+turn*3.2; f=A3(math.sin(-.10),-math.cos(-.10),0); sd=A3(math.cos(-.10),math.sin(-.10),0); bd=A3(x,y,GH-.4); bob=.22*math.sin(t*3.6); hf=A3(math.sin(yw),-math.cos(yw),0); hd=bd+f*(2.6*(1-turn))+hf*2.2*turn+A3(0,0,8.3+1.0*turn+bob); return giant_at(t,dict(foot=bd-f*1.3,shoulder=bd+f*.8+A3(0,0,8.8+bob*.5),headp=hd,look=hd+hf*12+A3(0,0,-6*(1-turn)-3.4*turn-3*nod),soft=soft,roll=.05*math.sin(t*1.8),yaw=-.10+turn*1.0,hands={q:dict(w=tuple(bd+sd*4.4*g+f*(1.0+1.2*g*math.sin(t*1.8))+A3(0,0,3.2)),z=(0,-.1,-1),y=tuple(-sd*g),curl='relax') for q,g in(('L',1),('R',-1))}))
P43=[None]
def p43b(): return Patch(29,50,-46,-12.4,res=.25,depth=.95)
def p43(): P43[0]=Patch(29,50,-46,-12.4,res=.25,depth=.95); return P43[0]
def trail43(t,end): x,y=end; return [('path',[(GO[1]+.4,GO[2]+2.2),(x+.2,y+1.6)],2.3)]
shot('43c all alone',W(438)+.02,cut(446),SETO,patch=p43,setup=lambda:1,prints=lambda t,D:trail43(t,gopos(t)))(lambda t,D=None:s43c(t))

# ---------------------------------------------------------------- 44. "Wait. Are you coming tomorrow?"
def s44(t):
    a,b=cut(446),cut(453); st=W(446)+.35; d0=max(0,min(t,st)-GO[0]); q=t-st; ex=(.30*(1-math.exp(-q/.30)) if q>0 else 0); d=d0+ex; x,y=GO[1]-1.1*d,GO[2]-7.4*d; tn=ramp(t,W(447)+.05,W(449)+.1); nod=.9*math.sin(clamp((t-W(452)-.30)/.55)*2*math.pi)*(1 if W(452)+.30<t<W(452)+.85 else 0)
    walkaway(t,x,y,turn=tn,nod=nod)
    fly(t,[(a,(43.4,-6.9,-2.5),(39.8,-2.2,-2.9),42),(W(448)+.05,(43.0,-6.7,-2.6),(39.8,-2.2,-2.9),42),(W(450)+.05,(39.6,-21.0,-1.6),(38.9,-36,1.6),46),(W(452),(39.5,-22.0,-1.5),(38.9,-36,1.8),46),(b,(39.4,-23.2,-1.3),(38.9,-36,1.9),44)])
    if t<W(450): 
        for n,l,yw,e,sd,c in(('kit',KP,.2,'worried',0,'frown'),('lumi',LS,-.1,'neutralTalk',6,'smallD')): p=life(t,.4,seed=sd); p=arm(p,'R',(-.55,-.35,.85),ramp(t,a-.05,a+.15)) if n=='lumi' else p; p=look(p,n,l,yw,(x,y,GH+7)); put(n,p,l,yw,facekey(e,t,n=='lumi' and (t<W(446)+.45),seed=sd,closed=c if n!='lumi' else 'smileU'))
        Mr=who('lumi').J['armL'][:3,:3]/.76; prop('MittenB',at(*who('lumi').hand('L'),Mr@rx(math.pi)@rz(math.pi)),s=1.2)
    doors(1.3,1); hd=A3(38.6,-34,2.0)
    if t<W(449): light('key',(45.5,-9,2.5),LS+A3(0,0,3),520,'#fff0dc',2.5); light('rim',(36,-8,3),LS+A3(0,0,3),420,'#8fd0ff',3)
    else: light('key',(33,-24,6),hd,900,'#ffe8d0',3)
    if t>=W(449): light('rim',(46,-42,9),hd,1500,'#8fd0ff',5)
    light('fill',(43,-25,1),hd,420,'#cfe0ff',3); snowfall(t,box=30,keep=OUT)
shot('44 wait',cut(446),cut(453),SETO,patch=p43b,setup=lambda:1,prints=lambda t,D:trail43(t,(41.2-1.1*0-1.1*(min(t,W(446)+.35)-GO[0])+1.3,GO[2]-7.4*(min(t,W(446)+.35)-GO[0]))))(lambda t,D=None:s44(t))
# ---------------------------------------------------------------- 45. now it comes every time it snows
def s45a(t):
    a,b=cut(453),cut(456); fly(t,[(a,(7.2,4.4,4.9),(-.5,1.3,4.8),50),(W(454),(6.9,4.4,4.9),(-.5,1.3,4.8),50),(b,(6.2,4.3,4.9),(-.5,1.3,4.85),50)])
    yw=100*D2; tg=(-.35,.13,3.9); L=spot('s45a','kit','R',tg,(.35,3.1,0),yw,slide=(0,1,0)); p=life(t,.4); h=A3(-2.4,-3.6,5.6+.1*math.sin(t*2)); p=look(p,'kit',L,yw,h if t<W(455) else cam()); put('kit',touch(p,'kit','R',tg,L,yw),L,yw,facekey('bigHappy',t))
    giant_at(t,dict(foot=(-3,-17,-1),shoulder=h+A3(-.6,-4.4,-2.2),headp=h,look=(1.6,3.0,4.6),mouth=0.,soft=1.,roll=.10,hands={'R':gw(t,.30,-.1,1.0,on=-1,el=(4,-7,-2)),'L':dict(w=(-8.5,-5.0,1.0),z=(0,.3,1),y=(0,1,0),curl='relax')}))
    frost('K',warm=[(-.35,3.9,1.2),(-1.7,5.4,1.9)],amount=.85); light('key',(6.5,8.5,8.5),(.2,3,4.6),430,'#ffeedd',2.5); light('rim',(-1.5,1.0,9.0),h,320,'#ffe6cc',2); light('fill',(3.4,-4.5,9),h,420,'#ffdcb8',3); snowfall(t,box=16,center=(0,-9.5,5),keep=OUT)
shot('45a a friend',cut(453),cut(456),['ground','back','aurora','house','kroom'],sky='happy')(s45a)
def s45(t):
    a,b=cut(456),cut(460); fly(t,[(a,(6.2,-20.5,6.2),(9.3,-8,8.8),52),(W(457),(6.0,-21.0,6.1),(9.3,-8,8.7),52),(b,(3.2,-30.5,5.2),(9.6,-4,6.8),58)])
    giant_at(t,dict(foot=(9.9,-9.6,-.5),shoulder=(9.9,-8.6,9.6),headp=A3(9.4,-10.2,10.8),look=(4,-24,6),soft=1.,gaze=(0,-.1),hands={'R':gw(t,-.6,.9,1.2,on=-1,el=(2,-12,3)),'L':gw(t,LX+.1,.9,1.2,on=-1,el=(18,-12,3),fan=(-42,-16,16,42))}))
    tg=(-.75,.13,4.1); L=spot('s45','kit','R',tg,(.75,1.8,0),0); p=life(t,.4); p=look(p,'kit',L,0,(2.5,-8,6)); put('kit',touch(p,'kit','R',tg,L,0),L,0,facekey('bigHappy',t)); lumiwin(t,1,'bigHappy',eyes=(LX-3,-5,6))
    frost('K',warm=[(-.75,4.1,1.5),(.7,4.9,1.9)]); frost('L',warm=[(-.35,3.35,1.3),(.5,3.6,1.3)]); light('key',(2,-22,13),(9.4,-9,9.6),2600,'#ffe2c0',4); light('rim',(24,-3,17),(10,-7,10),2600,'#3dffb0',7); light('fill',(-10,-26,18),(8,-6,9),2600,'#bcd6ff',8); snowfall(t,keep=OUT)
shot('45 every time it snows',cut(456),cut(460),['ground','back','aurora','street','tobias','house','kroom','lroom','hall'],sky='happy')(s45)
# ---------------------------------------------------------------- 46. Tobias has his house back, with a slide
SLP=np.array(WLD['slide'],float); SLL=np.r_[0,np.cumsum(np.linalg.norm(np.diff(SLP,axis=0),axis=1))]
def onslide(u):
    l=clamp(u)*SLL[-1]; P_=A3(*[np.interp(l,SLL,SLP[:,i]) for i in range(3)]); Q_=A3(*[np.interp(min(l+.8,SLL[-1]),SLL,SLP[:,i]) for i in range(3)])-A3(*[np.interp(max(l-.8,0),SLL,SLP[:,i]) for i in range(3)]); f=nrm(Q_); x=nrm(np.cross(-f,A3(0,0,1))); return P_,np.stack([x,-f,np.cross(x,-f)],1)
def s46(t):
    a,b=cut(460),cut(468); go=W(464)+.12; q=clamp((t-go)/(W(467)+.06-go)); u=.13+.80*(q**1.5); P_,R_=onslide(u); k=who('tobias').k; p=sitting(life(t,.4,seed=2)); w=ramp(t,W(465)-.1,W(465)+.1); wv=math.sin(t*11)*.25
    p=arm(p,'R',(-.45+wv*(1-w),-.10,.9)); p=arm(p,'L',(.5,-.45,.1)); p=arm(p,'L',(.55,.0,.95),w); p=lean(p,-6*w,0,0); M=np.eye(4); M[:3,:3]=R_; M[:3,3]=P_+R_[:,2]*(.18-1.5*k); rigid('tobias',p,M,facekey('bigHappy' if t<W(465) else 'laugh',t,seed=2)); O_['T_sash'].location.z=O_['S1'].location.z=2.9
    fly(t,[(a,(-38.6,-15.0,6.4),(-47.6,-.6,4.6),50),(W(463),(-39.4,-14.2,6.0),(-47.6,-.6,4.5),48),(W(465),(-39.6,-15.5,4.4),(-47.4,-2.6,3.9),48),(W(467)+.06,(-37.2,-19.6,2.6),tuple(onslide(.93)[0]+A3(0,.3,1.9)),46),(b,(-37.0,-19.8,2.6),tuple(onslide(.93)[0]+A3(0,.3,1.9)),45)])
    if q>0: bursts(t,[(go+(W(467)-go)*i/7,tuple(onslide(.02+.9*((i/7)**1.5))[0]),14,2.6,.9) for i in range(1,8)]+[(W(467)+.06,tuple(onslide(.97)[0]),60,4.6,1.0)])
    light('key',(-37,-16,11),(-47,-2,4),900,'#ffe2b8',4); light('rim',(-58,-5,12),(-47,-3,4),900,'#9fcaff',5); snowfall(t,n=900,fall=1.6,keep=OUT)
shot('46 with a slide',cut(460),cut(468),['ground','back','street','tobias','slide'],sky='morning')(s46)
# ---------------------------------------------------------------- 47. Dad says sorry, and shakes a hand that is much too cold
def s47(t):
    a,b=cut(468),cut(476); L=KP+A3(-.2,.1,0); yw=.12; up=ramp(t,W(472)-.05,W(473)); sh=.34*math.sin((t-W(473))*2*math.pi*2.4)*ramp(t,W(473),W(473)+.1)*(1-.0*t); H=L+A3(-.95,-3.0,3.25+sh); p=life(t,.4,seed=7); a_=who('dad'); p=lean(p,8*(1-up)+4,0,0); p=a_.reach(p,'R',H,L,yw,up)[0]; p=arm(p,'L',(.18,-.1,-1)); hd=A3(40.8,-10.6,1.3); p=look(p,'dad',L,yw,hd if t<W(473) or t>W(474) else H)
    a_=put('dad',p,L,yw,facekey('worried' if t<W(472) else 'happyArcs' if t<W(474)+.05 else 'nervous',t,W(469)<t<W(472),seed=7,closed='smileU')); T=a_.hand('R'); T=T if up>.5 else H
    reachin(t,(T if up>=.98 else H)+A3(-.02,-.42,-.05)+A3(-.3,-1.9,-.3)*(1-ramp(t,W(471),W(473)-.05)),(.30,.93,.12),size=1.15,head_=tuple(hd),look_=L+A3(0,0,5.2),soft=1.,mouth=0.,el=(33,-13,-5),sh_=(41.8,-12.4,-1.4),ft_=(43.5,-16.5,GH-1),lw_=(47.0,-11,-5.4))
    for q in range(4):
        g=snap(t,W(474)+.02+q*.13,.12,.16); 
        if g>0: prop(f'IceArm{q}',a_.J['armR']@np.diag([-1.,1,1,1]),s=g)
    bursts(t,[(W(474)+.02+q*.13,tuple(T+(L+A3(-1.9,0,5.0)-T)*q/4),12,2.0,.6) for q in range(4)]); doors(1.3,1)
    fly(t,[(a,(45.6,-7.6,-.3),(38.8,-3.4,-1.0),50),(W(469),(45.4,-7.5,-.3),(38.7,-3.4,-1.0),50),(W(470),(43.0,-7.0,-.2),(38.4,-2.2,-.5),44),(W(471)+.1,(42.8,-6.9,-.2),(38.4,-2.2,-.5),44),(W(473)+.05,(58.6,-7.4,.1),(39.6,-6.9,-.9),58),(b,(58.0,-7.3,.1),(39.6,-6.8,-.9),57)])
    light('key',(44.5,-10,5),L+A3(0,0,5),520,'#ffe8cc',3); light('fill',(34.8,-9,3),L+A3(0,0,4),260,'#bcd6ff',3); snowfall(t,n=900,fall=1.6,keep=OUT)
shot('47 sorry',cut(468),cut(476),['ground','back','house','hall','lroom'],sky='morning')(s47)
# ---------------------------------------------------------------- 48. by the stove until Thursday
def s48(t):
    a,b=cut(476),cut(483); C=A3(50.9,15.4,FZ); yw=38*D2; Rm=rz(yw); f=Rm@A3(0,-1,0); k=who('dad').k; prop('Armchair',at(*C,Rm)); prop('Tub',at(*(C+f*3.55),I3)); sv=.035*math.sin(t*47)+.02*math.sin(t*61); p=life(t,.3,seed=7); p=dict(p); p['lL']=limb((.10,-.72,-.69),1); p['lR']=limb((-.10,-.72,-.69),-1); p=arm(p,'L',(.0,-.12,-1)); p=arm(p,'R',(.0,-.12,-1)); p=lean(p,3+sv*30,0,sv*40); base=C+f*.55+Rm@A3(sv*.6,0,0)+A3(0,0,1.28-1.5*k); M=at(*base,Rm)
    cl=W(481); a_=who('dad'); hx=clamp((t-cl+.15)/.2); p=head(p,(-16+sv*60)*(1-hx)+38*hx,-2); a_=rigid('dad',p,M,facekey('nervous' if t<W(480) else 'deadpan',t,seed=7)); J=a_.J['torso']; prop('Blanket',J@fr(np.diag([1.05,1.22,1.0]),(0,.0,3.78)),s=1.0)
    H_=a_.J['head']; m=(H_@np.array([0,-.8,.35,1]))[:3]
    for i in range(3): u=((t*1.3+i/3)%1); PUFF(m+f*(.2+1.0*u)+A3(0,0,.5*u),.10+.26*u,.6*(1-u)*min(1,u*5))
    for i in range(4): u=((t*.7+i/4)%1); PUFF(C+f*3.55+A3(.5*math.sin(i*2.3),.4*math.cos(i*3.1),1.3+1.5*u),.14+.3*u,.35*(1-u)*min(1,u*5))
    prop('CalendarBoard',at(51.6,22.95,1.5),s=1.3); prop('Calendar',at(51.6,22.90,1.05,rx(math.pi/2)),s=1.35); n=clamp((t-W(481))/.12)
    fly(t,[(a,(55.2,5.6,.3),(52.0,14.9,-2.5),50),(W(479),(55.0,6.0,.2),(52.0,14.9,-2.5),50),(W(481),(54.2,9.2,.4),(50.9,18.6,0),54),(W(482),(54.1,9.3,.4),(50.9,18.6,0),54),(b,(53.9,9.7,.4),(50.9,18.6,.05),54)])
    light('key',(54.5,9.0,3.0),C+A3(0,0,3.6),620,'#dcebff',2.5); light('rim',(56.0,14.6,-3.4),C+f*1.2+A3(0,0,2.6),520,'#ff8a40',1.6); light('fill',(52.0,18.5,4.2),(51.6,22.9,1.3),160,'#fff0dc',1.5)
shot('48 until Thursday',cut(476),cut(483),KIT_,sky='inside')(s48)
# ---------------------------------------------------------------- 49. warm hands, cold hands, and one more pair at the window
END=141.0; K49=A3(47.0,12.55,FZ); L49=A3(47.35,16.0,FZ); M49=A3(51.1,14.3,FZ); MID=A3(48.95,14.3,FZ+2.85)
def s49a(t):
    a,b=cut(483),cut(500); rub=ramp(t,W(486),W(487))*(1-ramp(t,W(489)+.25,W(490))); s_=math.sin(t*22)*rub; yk=math.pi/2-.10; yl=math.pi/2+.22; ym=-math.pi/2; ck,cm,cl=who('kit'),who('mom'),who('lumi'); p=life(t,.4); q=life(t+3,.4); r=life(t,.4,seed=6); q=KNEEL(lean(q,7,0,0))
    hk=MID+A3(-.05,-.50,.0); hl=MID+A3(-.05,.46,-.0); p=ck.reach(p,'L',hk,K49,yk)[0]; r=cl.reach(r,'R',hl,L49,yl)[0]; q=cm.reach(q,'L',hk+A3(.12+.13*s_,-.98,.02),M49,ym)[0]; q=cm.reach(q,'R',hl+A3(.12-.13*s_,.92,.02),M49,ym)[0]
    e=ramp(t,W(489)+.2,W(490)); kf=W(492)-.05<=t<W(496)-.1; lf=t>=W(496)-.1; fm=M49+A3(-.6,0,5.2); fk=K49+A3(0,0,4.8); fl=L49+A3(0,0,3.5)
    p=look(p,'kit',K49,yk,MID*(1-e)+((cam()+A3(0,.6,0)) if kf else fl if lf else fm)*e); r=look(r,'lumi',L49,yl,MID*(1-e)+fm*e); q=look(q,'mom',M49,ym,MID*(1-e)+(fl if lf else fk)*e,.95)
    put('kit',p,K49,yk,facekey('happyArcs' if t<W(489) else 'bigHappy',t,W(492)<=t<W(493)+.4,closed='smileU')); put('mom',q,M49,ym,facekey('happyArcs' if t<W(490) else 'neutralTalk',t,W(490)<=t<W(491)+.4,closed='smileU',seed=4)); put('lumi',r,L49,yl,facekey('happyArcs' if t<W(489) else 'bigHappy' if lf else 'neutralTalk',t,W(496)<=t<W(497)+.4,seed=5,closed='smileU'))
    if W(487)<t<W(490): [PUFF(MID+A3(0,.3*math.sin(k*2.4),.6+.9*((t*1.6+k/3)%1)),.08+.16*((t*1.6+k/3)%1),.35*(1-(t*1.6+k/3)%1)) for k in range(3)]
    fly(t,[(a,(44.4,20.6,.6),(49.0,14.4,-2.2),54),(W(485),(44.8,20.4,.5),(49.0,14.4,-2.2),54),(W(487)+.05,(49.3,18.2,.7),(48.95,14.3,-2.9),46),(W(489)+.1,(49.2,18.0,.6),(48.95,14.3,-2.9),46),(W(490)+.05,(45.3,14.6,.3),(50.9,14.3,-.9),42),(W(491)+.3,(45.4,14.6,.3),(50.9,14.3,-.9),42),(W(492)+.05,(51.0,11.2,-.3),(47.1,12.6,-1.15),42),(W(494),(50.9,11.2,-.3),(47.1,12.6,-1.15),42),(W(496)-.05,(51.0,11.6,-.1),(47.5,15.7,-2.25),40),(b,(50.8,11.7,-.2),(47.5,15.7,-2.25),39)])
    light('key',(50.4,7.6,2.4),(48.4,14.2,-2),620,'#fff0dc',3); light('rim',(50,20.5,2.6),(48.6,14,-1.5),620,'#ffe2c4',3)
shot('49a warm hands',cut(483),cut(500),KIT_,sky='inside')(s49a)
def s49b(t):
    a,b=cut(500),END; op=ramp(t,W(502)-.02,W(504)+.12); up=3.15*op+2.3*ramp(t,W(504)+.02,W(504)+.35); O_['N_sash'].location.z=FZ+up; O_['N'].location.z=FZ+up; zb=FZ+WZ0+.30+up; Lm=A3(47.35,2.75,FZ); ym=.30; cm=who('mom'); q=life(t,.4,seed=4)
    inn=ramp(t,W(504)+.12,W(504)+.50); tip=A3(49.95,2.95,FZ+WZ0+.62)+A3(.9,-4.6,.9)*(1-inn); gr=ramp(t,W(504)+.50,W(504)+.72); s_=math.sin(t*22)*ramp(t,W(504)+.72,W(504)+.85)
    bar=A3(48.95,.62,min(zb,FZ+WZ0+2.9)); hL=bar*(1-gr)+(tip+A3(-.05,-.75+.13*s_,.62))*gr; q=cm.reach(q,'L',hL,Lm,ym)[0]; hR=A3(47.3,.62,min(zb,FZ+WZ0+2.9))*(1-gr)+(tip+A3(-.75,-.35-.13*s_,-.05))*gr; q=cm.reach(q,'R',hR,Lm,ym)[0]; hd=A3(51.3,-4.3,-.75+.06*math.sin(t*2)); q=look(q,'mom',Lm,ym,hd if t>W(504) else bar); put('mom',q,Lm,ym,facekey('happyArcs' if t>W(504)+.1 else 'neutralTalk',t,seed=4,closed='smileU'))
    reachin(t,tip,(-.13,.98,-.04),size=1.1,head_=tuple(hd),look_=(49.6,7,-1.2) if gr<.5 else (49.7,3.4,-1.9),soft=1.,mouth=0.,gaze=(-.05,-.05),el=(46.5,-8,-4),sh_=(51.6,-9.4,.0),ft_=(52,-14,GH-3),lw_=(55.4,-4.6,-5.6))
    for n,l,y,sd in(('lumi',A3(52.55,4.5,FZ),-.2,6),('kit',A3(53.0,2.6,FZ),-.5,0)): p=life(t,.45,seed=sd); p=look(p,n,l,y,cam() if n=='kit' and t>W(504)+.95 else hd,1,ymax=110); w=ramp(t,W(504)+.05,W(504)+.3); p=arm(p,'L',(.55,-.2+.2*math.sin(t*12)*0,.85),w*(.9+.1*math.sin(t*13))); put(n,p,l,y,facekey('bigHappy',t,seed=sd))
    fly(t,[(a,(51.4,13.6,.2),(50.4,2.0,-1.8),54),(W(501),(51.3,13.2,.2),(50.4,2.0,-1.8),54),(W(503),(51.2,11.4,.0),(50.6,.5,-1.7),54),(W(504)+.2,(51.1,11.0,.0),(50.6,.2,-1.7),54),(W(504)+.75,(51.0,10.6,.2),(51.3,-.2,-1.75),58),(b,(51.0,10.2,.2),(51.3,-.2,-1.75),57)])
    frost('N',warm=[(0,4.6,1.2)]); light('key',(51.8,8.0,2.6),(50.6,2,-1.8),520,'#ffd9ae',2.5); light('fill',(48.6,-1.4,1.2),hd,260,'#ffe2c0',1.5); light('rim',(56,-9,4),hd,900,'#8fd0ff',3); snowfall(t,box=14,center=(50.6,-6,-1),keep=lambda p:p[:,1]<-.9)
shot('49b the window',cut(500),END,['ground','back','aurora','hall','house'],sky='happy')(s49b)
