# "How High Is The Sky?", pictures 534-1063: spit that boils, the man who jumped, space, the Space Station, the long dark.
G['world']='world_sky.py'; G.setdefault('exp',.25); G.setdefault('sat',1.14)
# ==== world
for n_ in('sky_lib','sky_air','sky_orbit'): exec(compile(open(HERE+'/scenes/%s.py'%n_,encoding='utf-8').read(),n_,'exec')) if n_!='sky_air' else exec(compile((lambda s:s[s.index('class Deck:'):])(open(HERE+'/scenes/sky_air.py',encoding='utf-8').read()),n_,'exec'))
cam.clip_end=4e5; RR=40000.; EN=Earth(RR,30.,-20.,.4,cs=1.6); EA=Earth(RR,38.,14.,.5,real=True,val=1.7,sat=1.12); EB=Earth(RR,107.,16.,0.,real=True,val=1.7,sat=1.12); ST=Stars(); DK=Deck(size=16000.,H=300.,sc=.0022,R=60000.); BL=balloon(); CH=Chute(); SS=station(); CB=cabin(); SP=Spit(); STR=[Rope(6,.045,mat('bstr','#d8dde3',.6)[0],'strap') for _ in range(2)]
MAN=suit(Person('dad',1.0,'MAN'),c2='#2f6fd0',pack=True); PEOPLE.append(MAN); AS=Person('c4',1.0,'ASTRO'); PEOPLE.append(AS)
HIDE.append(lambda f:[setattr(o,'hide_render',True) for o in BL+[SS]+CB+[q.o for q in STR]])
km=lambda h,k=1.0:(EA if h>300 else EN).pose((0,0,-h/6371*RR*k),k)
EYEF=lambda:K.J['head']
STIFF=arm(arm(lean(rest(),-2),'L',(.55,-.55,-.75)),'R',(.60,-.50,-.70)); STIFF['lL']=_limb(.10,.08); STIFF['lR']=_limb(-.01,-.08)
LOOSE=arm(arm(lean(rest(),4),'L',(.62,-.75,.18)),'R',(.70,-.62,-.05)); LOOSE['lL']=_limb(.34,.10); LOOSE['lR']=_limb(.10,-.14)
MOUTH=arm(arm(lean(rest(),6),'L',(.75,-.25,-.75)),'R',(-.80,-1.05,.10)); MOUTH['lL']=_limb(.14,.08); MOUTH['lR']=_limb(.0,-.08)
SKY=lambda k,sun=5.6,fill=.05:black(k,sun,(-.55,-.50,.62),fill)
@shot(534,656)
class Boil:                                                                        # nineteen kilometres up: the spit in his mouth boils, so he shuts it
    def act(s,f):
        SKY(.50+.12*(f-534)/122); DK.pose(f,-1150,2.0); ST.pose((0,-9,3),0); t=f/30; shut=ramp(f,612,624); sm=ramp(f,540,552)*(1-ramp(f,574,584)); pn=ramp(f,582,592)*(1-shut)
        p=mix(alive(STIFF,f,.8),alive(arm(arm(lean(rest(),-4),'L',(.62,-.85,.55)),'R',(.62,-.85,.55)),f,1.6),pn); p=mix(p,alive(MOUTH,f,.4),shut); p=head(p,10*math.sin(t*2.2)*(1-pn)*(1-shut)+7*math.sin(t*15)*pn,(-3+7*sm-6*pn+3*shut),4*math.sin(t*1.8)*(1-shut)+5*math.sin(t*11)*pn)
        fc='nervous__' if f<556 else 'nervous__l' if f<566 else 'shock__d' if f<586 else 'shock__' if f<594 else 'howl__' if f<616 else 'shock__' if f<638 else 'nervous__r' if f<646 else 'nervous__l'
        h=bob(f,0,.8); fly(f,p,h,rz(.10*math.sin(t*1.3)),fc,.62,.6); M=EYEF().copy(); SP.pose(f,lambda q:M,566,617,596)
        keylight(A([-5,-10,6]),A([0,0,3.6]),780,'#fff2e2',5); return dict(focus=9,haze=dict(c=(.45,.62,.92),d=26000,h=2400,skyk=0,far=60000))
    def cam(s,f): return ck(f,[(534,(1.6,-10.8,3.5),(.1,0,2.75),40),(566,(.9,-9.2,3.5),(.05,0,2.80),37),(596,(.3,-8.2,3.5),(0,0,2.95),36),(622,(-.4,-8.4,3.4),(0,0,2.80),37),(657,(-1.1,-9.0,3.3),(0,0,2.75),38)],.6,s=9)
# ==== forty-one kilometres: somebody hangs under a balloon, lets go and falls
MP=A([4.2,7.0,4.6]); DROP=698.
def fell(f): t=max(0,f-DROP)/30; return A([1.5*t,6.5*t,-24*t*t]) if t<.95 else A([1.5*t,6.5*t,-21.66-34*(t-.95)])
HANG=arm(arm(rest(),'L',(.42,-.10,1)),'R',(.42,-.10,1)); DIVE=arm(arm(lean(rest(),0),'L',(1,.0,.45)),'R',(1,.0,.45)); DIVE['lL']=_limb(-.30,.22); DIVE['lR']=_limb(-.30,-.22)
GAWK=arm(arm(lean(rest(),16),'L',(.70,-.60,-.35)),'R',(.70,-.60,-.35)); GAWK['lL']=_limb(-.25,.10); GAWK['lR']=_limb(-.05,-.10)
KJ=A([-3.0,.6,.2])
def jumpset(f):
    SKY(.86,5.8); km(41); t=f/30; up=max(0,f-DROP-1)*.10; sw=.05*math.sin(t*1.4)*(1-ramp(f,DROP-3,DROP)); p=mix(alive(HANG,f,.4),DIVE,ramp(f,DROP-2,DROP+12)); pr=ramp(f,DROP+2,DROP+26)*(1-ramp(f,718,737)); d=fell(f); pos=MP+d+A([math.sin(sw)*-4,0,0]); Rm=ry(sw)@rx(-1.45*pr)@ry(.35*math.sin((f-DROP)*.11)*pr)
    if f>=722: p=mix(p,HANG,ramp(f,722,735))
    p=head(p,(-26 if 0 else 18)*ramp(f,668,680)*(1-ramp(f,692,698)),8); whole(MAN,p,pos,Rm); top=MP+A([0,0,6.9+up*(1+up*.3)])
    for o in BL: o.location=tuple(top); o.hide_render=False; o.rotation_euler=(0,sw*.5,f*.002)
    for q,sg in zip(STR,(1,-1)):
        e=MAN.J['arm'+('L' if sg>0 else 'R')]@np.array([0,-.0,-2.02,1.]); a=ramp(f,DROP-1,DROP+7); b_=top+A([sg*1.1+.35*math.sin(f*.5+sg)*a,0,-3.2-1.3*a]); e=e[:3]*(1-a)+b_*a if a<1 else b_; u=np.linspace(0,1,6)[:,None]; q.set((top+A([0,0,-.5]))*(1-u)+e*u); q.o.hide_render=False
    if f>=721: J_=MAN.J['torso']@np.array([0,.3,4.0,1.]); a=ramp(f,722,732); c=J_[:3]; CH.pose(f,c+A([0,1.2*(1-a),3.0+5.5*a]),c,ramp(f,724,736)*1.0)
@shot(656,698)
class Hang:
    def act(s,f):
        jumpset(f); ST.pose((0,-14,3),.55); t=f/30; p=mix(alive(LOOSE,f,.8),alive(GAWK,f,.6),ramp(f,690,697)*0); p=head(p,-40*ramp(f,662,674),-12*ramp(f,662,674)); fly(f,p,KJ+A([0,0,-1.2*(1-ramp(f,650,676))])+bob(f,1),rz(-.38),'nervous__' if f<668 else 'nervous__r' if f<684 else 'shock__',.65,.8); keylight(A([-5,-12,8]),A([1,2,4]),1500,'#fff2e2',6); return dict(focus=17,haze=NOHAZE)
    def cam(s,f): return ck(f,[(656,(-.6,-15.5,.8),(.3,0,6.2),62),(678,(-.2,-15.3,1.0),(.6,0,6.0),61),(699,(.2,-14.6,1.4),(.8,0,5.6),60)],.5,s=11)
@shot(698,738)
class Fall:                                                                        # seen from above: he falls towards the whole world, and a small parachute opens
    def act(s,f):
        jumpset(f); ST.pose((0,-14,3),0); p=head(alive(GAWK,f,.7),-20,24); fly(f,p,KJ+bob(f,1)+A([.2,0,.3]),rz(-.75),'shock__d' if f<726 else 'happyArcs_o_',.65,.8); keylight(A([-6,-10,12]),A([0,2,4]),1500,'#fff2e2',6); return dict(focus=16,haze=NOHAZE)
    def cam(s,f): return ck(f,[(698,(-3.4,-6.8,12.6),(1.6,4.6,2.4),62),(714,(-3.3,-6.4,12.9),(2.0,6.0,-1.5),60),(739,(-3.1,-6.0,13.2),(2.3,7.2,-3.4),56)],.5,s=11)
# ==== one hundred kilometres: space
UPW=arm(arm(lean(rest(),-8),'L',(.55,.12,-1)),'R',(.55,.12,-1))
@shot(738,798)
class Edge:                                                                        # he comes up through the thin blue line; then there is only black, and silence
    def act(s,f):
        u=ramp(f,734,768); SKY(.90+.10*ramp(f,738,756),5.8); km(58+42*u+.14*max(0,f-768)); ST.pose((0,-20,3),.35+.65*ramp(f,738,760)); t=f/30; p=mix(alive(UPW,f,.6),alive(LOOSE,f,.9),ramp(f,752,772)); p=head(p,34*math.sin((f-770)*.055)*ramp(f,768,780),-14*(1-ramp(f,752,766))-6)
        fly(f,p,A([0,0,-3.2+3.4*ramp(f,734,764)])+bob(f,2,.8),rz(.25*ramp(f,760,796))@rx(-.10*(1-ramp(f,748,764))),'nervous__' if f<760 else 'shock__u' if f<784 else 'hollowShock__u',.95-.35*ramp(f,752,768),.8); keylight(A([-7,-12,7]),A([0,0,3]),1300,'#fff4e6',6); return dict(focus=16,haze=NOHAZE)
    def cam(s,f): return ck(f,[(738,(.8,-12.0,-.6),(0,0,3.6),58),(762,(.3,-14.5,2.6),(0,0,2.7),56),(799,(-1.2,-19.0,4.6),(0,0,2.0),56)],.35,s=12)
@shot(798,837)
class Mute:                                                                        # he shouts as loud as he can. Nothing.
    def act(s,f):
        SKY(1,5.8); km(104); ST.pose((0,-9,3)); t=f/30; a=ramp(f,800,807)*(1-ramp(f,820,828)); b=ramp(f,820,829); shout=arm(arm(lean(rest(),-7),'L',(.62,-.95,.42)),'R',(.62,-.95,.42)); ear=arm(lean(rest(),3),'L',(.62,-.30,1.0)); p=mix(mix(alive(LOOSE,f,.8),alive(shout,f,1.2),a),alive(ear,f,.5),b); p=head(p,6*math.sin(t*22)*a-14*b,-12*a+4*b,-9*b); fly(f,p,bob(f,2,.7),rz(.05),'nervous__' if f<801 else 'howl__' if f<821 else 'deadpan__b' if f<824 else 'nervous__l',.6,.7); keylight(A([-5,-10,6]),A([0,0,3.4]),1300,'#fff4e6',5); return dict(focus=9.5,haze=NOHAZE)
    def cam(s,f): return ck(f,[(798,(-.9,-10.6,3.7),(0,0,2.95),42),(838,(.5,-9.7,3.8),(0,0,3.0),40)],.6,s=13)
# ==== four hundred kilometres: the Space Station, and somebody in the window
@shot(837,908)
class Stat:
    def act(s,f):
        SKY(1,6.0); km(400); ST.pose((0,-20,3)); t=f/30; u=(f-837)/71.; SS.hide_render=False; SS.location=(2.0,86-5*u,52-19*ramp(f,832,900)); SS.rotation_euler=(.42,.16+.03*u,-.42+.10*u)
        p=mix(alive(LOOSE,f,.8),alive(arm(lean(rest(),-10),'L',(.70,-.70,.20)),f,.7),ramp(f,856,868)); p=head(p,0,-6-20*ramp(f,846,860)); fly(f,p,A([-.9,0,-2.2])+bob(f,3),rz(-.12+math.pi*0),'nervous__' if f<850 else 'shock__u' if f<878 else 'hollowShock__u',.62,.7); keylight(A([-7,-12,4]),A([0,0,1]),1300,'#fff4e6',6); return dict(focus=18,haze=NOHAZE)
    def cam(s,f): return ck(f,[(837,(1.6,-15.5,-2.6),(.2,0,3.4),60),(870,(1.2,-15.8,-2.9),(.3,0,3.9),61),(909,(.6,-15.6,-2.9),(.4,0,3.9),60)],.5,s=14)
@shot(908,959)
class Window:                                                                      # people live in there; one of them waves
    def act(s,f):
        SKY(1,5.4); km(400); ST.pose((0,-20,3)); t=f/30; [setattr(o,'hide_render',False) for o in CB]; w=arm(rest(),'R',(.42,-.30,1.0)); w['aR']=ry(.30*math.sin(t*13))@w['aR']; q=alive(w,f,.6); q=head(q,-8,2,5*math.sin(t*6)); whole(AS,q,(.55,3.6,-2.75+.10*math.sin(t*2)),rz(-.14)@ry(.05*math.sin(t*1.7)),1.0); AS.setface('happyArcs__' if f<930 else 'happyArcs__b' if f<934 else 'happyArcs__')
        g=ramp(f,922,932); v=arm(lean(rest(),2),'R',(.50,-.30,1.0)); v['aR']=ry(.30*math.sin(t*13)*ramp(f,928,934))@v['aR']; p=mix(alive(LOOSE,f,.7),alive(v,f,.4),g); p=head(p,34,2); fly(f,p,A([-3.9,-5.6,-4.3])+bob(f,4,.8),rz(1.95),'shock__' if f<924 else 'bigHappy__',.5,.5)
        keylight(A([-7,-14,5]),A([-2,-4,0]),1000,'#fff4e6',5); return dict(focus=14,haze=NOHAZE)
    def cam(s,f): return ck(f,[(908,(-4.6,-17.5,1.4),(-1.0,0,-.3),44),(934,(-3.6,-16.2,1.2),(-1.0,0,-.1),43),(960,(-2.8,-15.2,1.0),(-1.0,0,.0),42)],.5,s=15)
IL=[]
def lampin():
    L=bpy.data.lights.new('cabl','AREA'); L.size=4; L.energy=900; L.color=srgb('#ffe6c4')[:3]; o=bpy.data.objects.new('cabl',L); col.objects.link(o); o.matrix_world=mu.Matrix.Translation((0,3.2,5.0)); IL.append(o); L2=bpy.data.lights.new('cabl2','AREA'); L2.size=3; L2.energy=260; L2.color=(1,.95,.88); o2=bpy.data.objects.new('cabl2',L2); col.objects.link(o2); o2.matrix_world=mu.Matrix.Translation((0,1.0,3.0))@mu.Matrix.Rotation(-.9,4,'X'); IL.append(o2); HIDE.append(lambda f:[setattr(q,'hide_render',not 908<=f<959) for q in IL])
lampin()
# ==== after that, nothing: the world shrinks to a marble
BORED=arm(arm(lean(rest(),10),'L',(.55,-.95,-.55)),'R',(.45,-1.0,.62)); BACK=arm(arm(lean(rest(),-6),'L',(1,.05,.30)),'R',(1,.05,.30)); BACK['lL']=_limb(.55,.10); BACK['lR']=_limb(.20,-.16)
EARTHAT=lambda f:A([8.5,92,17.5]) 
def esize(f): return math.exp(float(keyf(f,[(955,(math.log(66),)),(985,(math.log(24),)),(1020,(math.log(6.0),)),(1050,(math.log(2.7),)),(1068,(math.log(2.2),))],.7)[0]))
@shot(959,1064)
class Lone:
    def act(s,f):
        SKY(1,5.8,.045); r=esize(f); k=r/RR; c=EARTHAT(f)+A([-3,0,-24])*ramp(-f,-1000,-955); EB.pose(c+A([0,0,r]),k); ST.pose((0,-14,3)); t=f/30; a=ramp(f,985,998); b=ramp(f,1016,1030); w=ramp(f,1045,1059)
        p=mix(mix(alive(LOOSE,f,.8),alive(BORED,f,.3),a),alive(BACK,f,.4),b); p=mix(p,alive(LOOSE,f,.9),w); p=head(p,30*ramp(f,964,974)*(1-ramp(f,984,994))+10*b*(1-w),8*a*(1-b)-8*b*(1-w)-6*w,-10*a*(1-b)); R_=rz(.50*ramp(f,961,973)*(1-ramp(f,984,996)))@rx(-.42*b*(1-w))@ry(.12*math.sin(t*.9)*b)
        fc='nervous__l' if f<986 else 'deadpan__' if f<1004 else 'deadpan__b' if f<1008 else 'nervous__l' if f<1020 else 'nervous__u' if f<1034 else 'deadpan__b' if f<1038 else 'deadpan__u' if f<1050 else 'shock__' if f<1064 else 'shock__'
        fly(f,p,A([-.6,0,-.6+.7*b*(1-w)])+bob(f,5,1.2),R_,fc,.55,.7); keylight(A([-6,-12,5]),A([0,0,2.6]),1150,'#fff4e6',6)
        mo=ramp(f,1046,1063); KB_=G.get('mkl',1.0); MOONL.energy=5200*mo*KB_; MOONO.hide_render=mo<=0; return dict(focus=14,haze=NOHAZE)
    def cam(s,f): return ck(f,[(959,(-1.2,-14.6,1.0),(.45,0,3.2),50),(1000,(-.6,-13.2,1.6),(.45,0,3.0),50),(1036,(.0,-12.2,2.4),(.30,0,2.9),50),(1065,(.3,-10.6,3.0),(.05,0,3.1),48)],.7,s=16)
MOONL=bpy.data.lights.new('moonl','AREA'); MOONL.size=9; MOONL.color=(.93,.96,1.0); MOONO=bpy.data.objects.new('moonl',MOONL); col.objects.link(MOONO); MOONO.matrix_world=mu.Matrix.Translation((7,-16,-3))@V((7,-16,-6)).to_track_quat('Z','Y').to_matrix().to_4x4(); HIDE.append(lambda f:setattr(MOONO,'hide_render',True)); MOONO.hide_render=True
XT+=[o for o in BL]
