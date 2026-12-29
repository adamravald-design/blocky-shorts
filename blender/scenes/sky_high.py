# "How High Is The Sky?", pictures 269-533: the top of Everest, alone above the clouds, the vulture, the plane.
G['world']='world_sky.py'; G.setdefault('exp',.25); G.setdefault('sat',1.14)
# ==== world
for n_ in('sky_lib','sky_bird','sky_air'): exec(compile(open(HERE+'/scenes/%s.py'%n_,encoding='utf-8').read(),n_,'exec'))
cam.clip_end=1e6; HAZE9=dict(c=(.50,.70,.98),d=16000,h=900,skyk=.10,far=20000)
SU=summit(); FLG=flags(); FO=[FLG[0],FLG[1],FLG[3].o]+FLG[2]; CLM=Person('man1',1.0,'CLIMBER'); PEOPLE.append(CLM); VU=Vulture(); PL=plane(); LF=Loose(); DK=Deck(H=230.,sc=.0030)
HIDE.append(lambda f:[setattr(o,'hide_render',True) for o in SU+FO+PL])
PZ=lambda x,y:float(PKZ(x,y))
CP0=A([-1.1,.1,PZ(-1.1,.1)-.12]); UPP=arm(arm(lean(rest(),-3),'L',(.45,-.25,1)),'R',(.45,-.25,1)); WOW=arm(arm(lean(rest(),-5),'L',(.55,-.75,-.30)),'R',(.55,-.75,-.30))
@shot(269,322)
class Top:                                                                         # the climber cheers; then somebody flies past, higher
    def h(s,f): u=ramp(f,276,322); return A([2.55+.25*math.sin(f*.09),-4.2+.4*u,-13.5+0*f])+A([0,0,1])*float(keyf(f,[(269,(0,)),(284,(5.5,)),(300,(15.8,)),(322,(22.5,))],'s' if 0 else 'l')[0]) if 0 else A([2.55+.25*math.sin(f*.09),-4.2+.4*u,s.z(f)])
    def z(s,f): return float(np.interp(f,s.F,s.Z))
    F=np.arange(260,331); Z=np.convolve(np.pad(np.interp(np.arange(260,331),[260,276,290,300,322,331],[-22,-15,-3.0,1.6,6.2,7.2]),6,'reflect',reflect_type='odd'),np.hanning(15)[1:-1]/np.hanning(15).sum(),'valid')
    def act(s,f):
        day(1.75,5.2,(-.50,-.62,.62)); [setattr(o,'hide_render',False) for o in SU+FO]; flagpose(FLG,f,(1.15,1.2,PZ(1.15,1.2)),(-17,6,PZ(-17,6)+1.2)); h=s.h(f); t=f/30
        p=alive(HOV,f,1.0); p=mix(p,arm(HOV,'R',(.75,-.35,.95)),ramp(f,292,302)); p['aR']=ry(.22*math.sin(t*15)*ramp(f,298,304))@p['aR']; p=lean(p,-6+6*ramp(f,290,308)); p=head(p,-26*ramp(f,290,300),14*ramp(f,290,300)); fly(f,p,h,rz(-.16)@ry(.06*math.sin(t*3)),'bigHappy__' if f<300 else ('smug__d'),1.0-.25*ramp(f,298,316),.8)
        q=mix(UPP,WOW,ramp(f,287,298)); q['aL']=ry(.16*math.sin(t*14)*(1-ramp(f,284,292)))@q['aL']; q['aR']=ry(-.16*math.sin(t*14+.4)*(1-ramp(f,284,292)))@q['aR']; c=CP0+A([0,0,.30*abs(math.sin(t*7.5))*(1-ramp(f,280,288))]); q=lookat(q,c,0,h+A([0,0,3]),ramp(f,284,293)); act(CLM,c,0,q,'happyArcs__' if f<288 else ('shock__' if f<299 else 'shock__u'))
        keylight(A([-7,-15,8]),A([.5,0,3]),1500,'#fff2e0',6)
        return dict(focus=15,haze=HAZE9)
    def cam(s,f): return ck(f,[(269,(-1.2,-15.5,1.2),(-.2,0,2.6),50),(286,(-.6,-15.0,.6),(.2,0,3.0),50),(303,(.4,-14.6,.2),(.9,-1.0,4.6),52),(323,(1.0,-14.2,.0),(1.4,-1.6,6.3),53)],.6)
# ==== alone ... and not alone: one take
KB=A([-1.7,0,0]); BIRD=A([3.3,4.4,1.65])
def birdat(f,at=BIRD): t=f/30; return at+A([.18*math.sin(t*1.1),.12*math.sin(t*.8),.26*math.sin(t*1.35+1)])
def flapof(f,s=0,a=1.0): w=f/30*2*math.pi*.62+s; return .16+a*.20*math.sin(w),.10+a*.22*math.sin(w-1.0)     # slow, heavy strokes
def below(f): DK.pose(f,-300)
HAZEC=dict(c=(.66,.80,1.0),d=5200,h=1600,skyk=.0,far=60000)
RLX=arm(arm(lean(rest(),-9),'L',(1,.05,.12)),'R',(1,.05,.12)); RLX['lL']=_limb(.30,.12); RLX['lR']=_limb(.12,-.12)
STIFF=arm(arm(lean(rest(),-2),'L',(.55,-.55,-.75)),'R',(.60,-.50,-.70)); STIFF['lL']=_limb(.10,.08); STIFF['lR']=_limb(-.01,-.08)
HEADV=lambda f:VU.headat()
@shot(322,425)
class Alone:
    def act(s,f):
        day(1.75,5.2,(-.50,-.62,.62)); below(f); t=f/30; come=ramp(f,340,372); at=birdat(f,BIRD+A([9.5,3.0,2.8])*(1-come)); fl,bn=flapof(f)
        VU.pose(at,rz(-.30-.25*(1-come))@ry(-.10*(1-come)),1.12,fl,bn,look=(-.10-.62*ramp(f,392,404),.06+.10*ramp(f,392,404)),lid=.44+.5*max(0,1-abs(f-386)/3.),eye=(-.25*ramp(f,390,398),0),tail=.2*math.sin(t*2))
        p=mix(alive(RLX,f,.6),alive(STIFF,f,.7),ramp(f,362,374)); h=KB+bob(f); y=.10+.30*ramp(f,384,402); p=head(p,(6*math.sin(t*1.7)*(1-ramp(f,356,364)))+40*ramp(f,384,400),(-9)*(1-ramp(f,360,368))+2*ramp(f,384,400),5*math.sin(t*1.9)*(1-ramp(f,356,364)))
        fc='happyArcs__' if f<361 else 'deadpan__' if f<370 else 'deadpan__b' if f<373 else 'nervous__' if f<379 else 'nervous__l' if f<398 else 'shock__l' if f<405 else 'howl__'
        fly(f,p,h,rz(y)@rx(-.06*(1-ramp(f,362,374))),fc,.62,.7); keylight(KB+A([-7,-13,6]),KB+A([1,0,2]),1300,'#fff0dc',6)
        return dict(focus=13,haze=HAZEC)
    def cam(s,f): return ck(f,[(322,(-3.4,-12.6,1.0),(-1.6,0,1.75),41),(352,(-2.6,-12.8,1.2),(-1.2,0,1.8),41),(378,(-.6,-14.2,1.7),(.25,.4,1.9),44),(406,(.1,-14.2,1.9),(.42,.6,2.0),45),(426,(.2,-13.8,1.9),(.44,.6,2.05),44.5)],.7,s=3)
@shot(425,453)
class Face:                                                                        # it looks at him. It is not impressed.
    def act(s,f):
        day(1.75,5.2,(-.50,-.62,.62)); below(f); t=f/30; fl,bn=flapof(f); VU.pose(birdat(f),rz(-.30),1.12,fl,bn,look=(-.10-.34,.02),lid=clamp(.42+.62*max(0,1-abs(f-439)/3.6)),eye=(-.10*0,0),roll=.10*ramp(f,442,451)); h=birdat(f)
        keylight(h+A([-7,-9,5]),h+A([-1,-2,1]),900,'#fff0dc',5); fly(f,alive(STIFF,f,.7),KB+bob(f),rz(.40),'howl__',.62,.7); return dict(focus=5,haze=HAZEC)
    def cam(s,f): h=birdat(439); return ck(f,[(425,h+A([-4.7,-8.0,1.5]),h+A([-1.05,-2.2,.95]),23),(454,h+A([-4.3,-7.1,1.35]),h+A([-1.05,-2.2,1.0]),21)],.4,s=5)
PLT=484; PLY=lambda f:-(f-PLT)*17.0+14; PLP=lambda f:A([-3.5,PLY(f),25.5])
@shot(453,534)
class Plane:                                                                       # a plane with one bad engine; brown feathers come sailing down; somebody looks away
    def act(s,f):
        day(1.75,5.2,(-.50,-.62,.62)); below(f); t=f/30; fl,bn=flapof(f); duck=ramp(f,474,482)*(1-ramp(f,488,498)); aw=ramp(f,509,521)
        VU.pose(birdat(f)-A([0,0,.45])*duck,rz(-.30),1.12,fl-.2*duck,bn,look=(-.30*(1-aw)+.80*aw,.05+.30*duck-.34*aw),lid=.44-.30*ramp(f,474,479)*(1-ramp(f,490,497))+.10*aw,eye=(.30*aw,-.25*aw),neck=-.5*duck+.4*aw)
        p=alive(STIFF,f,.8); p=lean(p,14*duck); lk=ramp(f,486,502)*(1-ramp(f,502,518)); p=head(p,(-20*lk+22*ramp(f,502,520)),(26*duck-28*lk),0); fc='shock__' if f<474 else 'holdTight__' if f<489 else 'shock__u' if f<503 else 'nervous__l' if f<514 else 'deadpan__' 
        fly(f,p,KB+bob(f)-A([0,0,.5])*duck,rz(.12+.26*ramp(f,503,516)),fc,.62,.7); keylight(KB+A([-6,-13,3]),KB+A([1,0,3]),1400,'#fff0dc',6)
        c=PLP(f); on=PLY(f)<760 and PLY(f)>-190; vols=[]
        for o in PL: o.hide_render=not on; o.location=tuple(c); o.rotation_euler=(.02,.03*math.sin(t*2),0)
        en=c+A([14.5,2.2,-3.6]); q=[(en+A([0,14+i*26.,1.5+i*1.2]),4.2+3.2*i,(.95-.09*i)) for i in range(9)]
        if on: vols=smoke(([a for a,_,_ in q],[a for _,a,_ in q]),[a for _,_,a in q],f,lit=(.60,.58,.56),shade=(.20,.21,.24),k=2.0)
        if f>PLT-3: LF.pose(f,lambda i:(A([2.6+2.6*math.sin(i*2.3),1.5+1.6*math.cos(i*1.7),9.3+1.1*(i%4)]),max(0,(f-PLT-2-1.2*i)/30)),(0,-.6,-2.6))
        return dict(focus=14,haze=HAZEC,vols=vols)
    def cam(s,f): sh=.012*math.exp(-abs(f-PLT)/7.); e,R_,a=ck(f,[(453,(1.1,-14.2,-1.6),(.40,.6,3.6),52),(484,(.7,-14.2,-1.9),(.40,.6,4.4),55),(506,(.4,-13.9,-.9),(.42,.6,3.2),51),(535,(.3,-13.5,.2),(.44,.6,2.6),48)],.7,s=7); return e,R_@rx(sh*math.sin(f*2.2))@ry(sh*math.sin(f*1.7)),a
XT+=PL
