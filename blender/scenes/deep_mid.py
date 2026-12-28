# "How Deep Can You Go?", pictures 204-749: the sign of the deepest scuba dive, the tower upside down, the dark at 1,000 meters, somebody who swims next to him, the whale.
G['world']='world_deep.py'; G.setdefault('exp',.25); G.setdefault('sat',1.12)
# ==== world
for _n in('deep_lib','deep_things'): exec(compile(open(HERE+'/scenes/%s.py'%_n,encoding='utf-8').read(),_n,'exec'))
M1,M2_,M3,M4,M5,M6=204,296,424,527,614,750
INT=(M2_,M3); BK=Bubbles(60,1.6,3.0,1); FISH=School(22 if FAST else 40,5); PLK=Glow(110 if FAST else 230,3)
HIDE+=[lambda f:FISH.show(False),lambda f:PLK.show(False),lambda f:[setattr(o,'hide_render',True) for o in BK.o],lambda f:[setattr(q[0],'hide_render',True) for q in SNOW],lambda f:[setattr(o,'hide_render',True) for o in K.tor[:3]]]
# ---- the rope with the sign
_o=set(bpy.data.objects); ROPEM=mat('rope','#f0e2b8',.8)[0]; LN=Rope(2,.07,ROPEM,'line'); LN.set([(1.25,-2.3,-900),(1.25,-2.3,400)]); SGZ=-60.0; b=B(); YS=mat('sgn','#ffd21f',.45,Coat_Weight=.3)[0]; BS=mat('sgnb','#14181d',.5)[0]; b.box((0,0,0),(4.9,.16,2.9),BS); b.box((0,-.04,0),(4.62,.16,2.62),YS); [b.cone((x,-.1,z),.10,.14,mat('scr','#c9ccd2',.2,Metallic=1.0)[0],10,ax=mu.Matrix.Rotation(math.pi/2,4,'X')) for x in(-2.12,2.12) for z in(-1.1,1.1)]; b.box((0,.10,1.62),(.5,.3,.42),BS); SGN=mk(b,'sign'); TXT=[(letters('332 m',1.55,BS,.03),(0,-.15,-.42)),(letters('DEEPEST SCUBA DIVE',.44,BS,.03),(0,-.15,.80))]
def sign(f): t=f/30; M=fr_(rz(.10*math.sin(t*1.7)-.05)@ry(.05*math.sin(t*2.1))*.74,(.95,-2.6,SGZ)); SGN.matrix_world=m4x(M); [setattr(o,'matrix_world',m4x(M@fr_(rx(math.pi/2),p))) for o,p in TXT]
for z in np.arange(-150,60,9.0): b=B(); b.cone((1.25,-2.3,z),.16,.42,mat('tag','#ff5a2a',.5)[0],12); mk(b,'tag')
SETS['line']=[o for o in bpy.data.objects if o not in _o]; _o=set(bpy.data.objects)
# ---- the tower, hanging from the surface like a stone in a cave; and a measuring line beside it
TK=.55; TW=burj(); TW=TW if hasattr(TW,'location') and TW.name in col.objects else put(TW,(0,0,0))[0]; TW.rotation_euler=(math.pi,0,.35); TW.scale=(TK,)*3; TW.location=(38,60,0); TIP=A([38,60,-828*TK]); UNDER=undermat(); UC=sea(UNDER,900,-26,3000,0,.8); UC.visible_shadow=False; LIPM=mat('lip','#dff8ff',.15)[0]; b=B(); [b.cone((p,-26.5,.7*math.sin(p*.12)+.4*math.sin(p*.31)),.9,2.2,LIPM,8,ax=mu.Matrix.Rotation(math.pi/2,4,'Y')) for p in np.arange(-420,420,2.0)]; mk1(b,'lip')
WH=glowmat('ruler','#ffffff',1.6)[0]; b=B(); RX=-74.0; b.box((RX,-30,-414*TK),(1.5,1.0,828*TK),WH); [b.box((RX+(3.4 if q%2==0 else 2),-30,-q*103.5*TK),(6.8 if q%2==0 else 4,1.0,1.5),WH) for q in range(9)]; RUL=mk(b,'ruler'); RT=[]
for s_,z in(('0 m',0),('828 m',-828*TK)): o=letters(s_,17,WH,.1); o.rotation_euler=(math.pi/2,0,0); o.location=(RX+(24 if z==0 else 31),-31,z-(9 if z==0 else -9)); RT.append(o)
SETS['tower']=[o for o in bpy.data.objects if o not in _o]; _o=set(bpy.data.objects)
WL=Whale(26.0)
def wv(f,fade=1e6): UNDER.node_tree.nodes['time'].outputs[0].default_value=f/30*4.5; UNDER.node_tree.nodes['fade'].outputs[0].default_value=fade
# ==== "At 332 meters, I passed the deepest scuba dive ever."
def wayA(f): return A([-1.9+.2*math.sin(f*.04),0,SGZ-.335*(surge(f,.30)-surge(272,.30))])
def dirA(f): return rx(-.06+.05*math.sin(f*.09))@ry(2.72+.08*math.sin(f*.05+1))@rz(.42-.10*math.sin(f*.07))
@shot(M1,M2_)
class Sign:
    def act(s,f):
        sets('line'); wv(f); deep(.62); sign(f); h=wayA(f); see=ramp(f,250,262)-ramp(f,284,292); p=stroke(f,.30); p=head(p,-6+34*see,-22+8*see); whole(K,p,h,dirA(f)); K.setface('smug__b' if f>=262 and blink(f/30,4) else 'smug__' if f>=262 else nerv(f,'d')); torchlight(-1); e=s.cam(f)[0]; keylight(e+A([-4,1.5,5]),h+A([1,0,-1.5]),2700,'#f2fdff',4); keylight(A([1.5,-9,h[2]+5]),A([1.5,0,h[2]-2]),1500,'#e8faff',4,KEY2); specks(h+A([0,4,0]))
        BK.pose(f,lambda f0:wayA(f0)+dirA(f0)@A([0,-.7,2.4]),lambda f0:(f0%46)<15); FISH.pose(f,(9-.20*(f-M1)+3,17,-56+.05*(f-M1)),math.pi/2-.15)
        return dict(focus=12,haze=dict(AIRH,d=1e6,sea=sea_((.05,.70,1.12),(.0,.003,.012),34,95,-10.0)))
    def cam(s,f):
        c=.5*wayA(f-3)+.5*wayA(f+3); g=ramp(f,M1,250); q=ramp(f,268,M2_+10); o=lerp(lerp((-3.8,-11.6,1.8),(1.0,-13.4,-3.0),g),(2.2,-11.8,-4.4),q); t=lerp(lerp((.8,0,-1.4),(1.35,0,-1.0),g),(1.5,0,.3),q); return camto(c+o,c+t,60,f,1)
# ==== "828. That's the whole Burj Khalifa, upside down."
KB=4.0
def wayB(f): d=surge(f,.1)-surge(M2_,.1); return A([10+.0*f,0,-828*TK+60-1.18*d if f<330 else 0]) if f<330 else A([10,0,-828*TK+60-1.18*(surge(330,.1)-surge(M2_,.1))-1.18*22*(1-math.exp(-(f-330)/22))-.10*(f-330)])
def dirB(f): return rx(-.10)@ry(2.70-.55*ramp(f,336,362))@rz(-.55-.35*ramp(f,330,356))
@shot(M2_,M3)
class Tower:
    def act(s,f):
        sets('tower'); day(1.0+.8*ramp(f,338,390),3.6,(-.30,-.62,.72)); wv(f,4000); h=wayB(f); st=ramp(f,332,352); p=stroke(f if f<340 else 340+(f-340)*.55,.1); q=stroke(f*.5,.2,.6); p=mix(p,q,st*.0); u=ramp(f,300,318)-ramp(f,350,366)*.35; p=head(p,34*u,-16-14*st); p=roomy(p,'R',.7); whole(K,p,h,dirB(f),KB); torchlight(-1); K.setface('shock__b' if blink(f/30,5) else 'shock__' if f>306 else nerv(f)); e=s.cam(f)[0]; keylight(h+A([-30,-60,30]),h,150000,'#f2fdff',26); g=ramp(f,338,400); keylight(TIP+A([-90,-150,90]),TIP+A([0,0,60]),420000*(1-.3*g),'#dff4ff',60,KEY2)
        for o in RT+[RUL]: o.hide_render=f<344
        WH.node_tree.nodes['Emission'].inputs[1].default_value=1.6*ramp(f,346,360)
        BK.pose(f,lambda f0:A([999,0,0]),lambda f0:False)
        return dict(focus=100,haze=dict(AIRH,d=6000,sea=sea_((.03,.52,.82),(.0,.012,.040),260+60*g,300+900*g,0,y=-26.,rw=60,rz=420,rays=1.1,k=(.0022,.0006,.0002),far=4000,dim=.35)))
    def cam(s,f):
        h=.5*wayB(f-4)+.5*wayB(f+4); g=ease(clamp((f-334)/66)); a=h+A([12,0,-4+.0*f]); mid=A([0,0,-200]); dd=math.exp(lerp(math.log(78-.12*(f-M2_)),math.log(536),g)); t=lerp(a,mid,g**.75 if g>0 else 0); yw=lerp(.30,.0,ramp(f,M2_,392)); e=t+dd*A([-math.sin(yw),-math.cos(yw),.05*(1-g)]); return camto(e,t,62,f,3,.2)
# ==== "At a thousand, the sun gave up. No light ever gets this far."
_c=np.cumsum([.335*(surge(q+1,.45)-surge(q,.45))*(1-ramp(q,426,462))+.018 for q in range(M3-60,M4+60)]); wayC=lambda f: A([0,0,-float(np.interp(f,range(M3-59,M4+61),_c))+_c[59]])
OFF=lambda f: clamp(1-ramp(f,436,468))*(1-.55*(ramp(f,451,453)-ramp(f,453,456)))*(1-.7*(ramp(f,459,460)-ramp(f,461,463)))
def dirC(f): g=ramp(f,428,466); return slerp(rx(-.10+.04*math.sin(f*.09))@ry(2.75)@rz(.35-.10*math.sin(f*.07)),rz(.30-.12*math.sin(f*.05))@rx(.06*math.sin(f*.08))@ry(.05*math.sin(f*.06)),g)
def lit(f): return 0 if f<484 else [1,.15,.9,.35][int(f-484)] if f<488 else 1.0
@shot(M3,M4)
class Dark:
    def act(s,f):
        sets(); o_=OFF(f); deep(max(.02,.45*o_)); h=wayC(f); w=ramp(f,432,462); p=stroke(min(f,440)+.6*max(0,f-440),.45); q=mix(TREAD,HOLD,ramp(f,474,486)); sw=ramp(f,488,500); q=arm(q,'L',(.80,-.50-.12*math.sin(f*.24),-.35+.14*math.cos(f*.24))); q=arm(q,'R',lerp((.42,-.40,-1),(.80,-.60,-.38),(.5-.5*math.cos((f-488)*.13))*sw)) if f>=486 else q; k_=.22*math.sin(f*.28); q['lL']=_limb(k_,.08); q['lR']=_limb(-k_,-.08); p=mix(p,q,w); up=ramp(f,440,452)-ramp(f,466,478); hd=ramp(f,474,484); p=mix(p,PULL,ramp(f,466,476)*(1-hd)); p=head(p,-8*(1-w)+(18*math.sin((f-484)*.10))*hd,-14*(1-w)-30*up+2*w); whole(K,p,h,dirC(f)); L_=lit(f); torchlight(L_ if f>=484 else (-1 if f<475 else 0),e=5200); K.setface('shock__u' if 442<=f<468 else ('shock__b' if blink(f/30,2) else 'shock__') if f>=488 else nerv(f,'')); e=s.cam(f)[0]; bounce=L_*.8
        keylight(e+A([-3,2,6]),h+A([0,0,-1.5]),2100*o_+1900*bounce+30,'#f2fdff' if o_>.1 else '#ffe9c4',4); keylight(h+A([5,7,3]),h,90+500*o_,'#59b8ff',4,KEY2); specks(h); PLK.pose(f,h+A([0,7,0]),lambda g_:ramp(f,490+g_*5,502+g_*5)*.8)
        BK.pose(f,lambda f0:wayC(f0)+dirC(f0)@A([0,-.7,2.4]),lambda f0:(f0%46)<15)
        return dict(focus=12,haze=dict(AIRH,d=1e6,sea=sea_(tuple(A([.013,.23,.50])*o_),(.0004,.0022,.0075),60,60,14.0,rays=2.2),beams=list(BEAM)))
    def cam(s,f):
        c=.5*wayC(f-3)+.5*wayC(f+3); g=ramp(f,M3,470); q=ramp(f,474,M4+8); o=lerp(lerp((.8,-11.0,-7.4),(-.6,-10.0,-4.6),g),(1.2,-9.4,.8),q); t=lerp(lerp((.0,0,.6),(0,0,1.9),g),(-.2,0,1.0),q); return camto(c+o,c+t,62,f,4)
# ==== "So I swam faster, because something was swimming next to me."  He swims to the right and down; the giant comes up on the far side
DD=nrm(A([.90,-.22,-.42])); DB=nrm(A([.97,-.18,.02]))
def fast(f): return (f-M4)*1.12+3.0*math.sin((f-M4)*2*math.pi/22-.5)*.35
def wayD(f): return DD*(.40*fast(f))
def dirD(f): return orient(DB+A([0,-.04*math.sin(f*.1),0]),(-.20,-.97,-.14))@rx(.05*math.sin(f*.2))
WU=nrm(np.cross(np.cross(DD,[0,0,1.]),DD))
def whaleD(f): return wayD(f)+DD*lerp(-20,6.2,ramp(f,M4+2,596)*.35+.65*ease(clamp((f-M4)/72)))+A([0,6.6-1.1*ramp(f,560,600),0])+WU*(2.5+.2*math.sin(f*.05))
def strokeF(f): p=stroke(f*1.5,.0,1.0,.42); return p
@shot(M4,M5)
class Next:
    def act(s,f):
        sets(); deep(.012); h=wayD(f); lk=ramp(f,592,601); p=strokeF(f); p=mix(p,AHEAD,.9*ramp(f,574,592)); p=head(p,-6,-4,TILT*(1-.25*lk)); p=roomy(p); whole(K,p,h,dirD(f)); torchlight(1.0,e=6500); K.setface('hollowShock__' if f>=604 else ('nervous__b' if blink(f/30,2) else 'nervous__l' if f<594 else 'nervous__u') if f>=576 else nerv(f)); e=s.cam(f)[0]; keylight(e+A([1,2,5]),h+DD*3,1500,'#ffe9c4',4); w=whaleD(f); lid=1-ramp(f,594,602); WL.pose(f,w,DD,lid=lid,beat=1.15); keylight(w+A([-6,9,9])+DD*2,w-DD*6,900+700*ramp(f,585,605),'#4aa8ff',9,KEY2)
        specks(h); PLK.pose(f,h+A([0,8,0]),lambda g_:1.0,push=lambda p_:p_+(lambda d,r:d/max(r,.1)*max(0,3.4-r))(*(lambda d:(d-DD*(d@DD),np.linalg.norm(d-DD*(d@DD))))(p_-w)))
        return dict(focus=11,haze=dict(AIRH,d=1e6,sea=sea_((0,0,0),(.0005,.0026,.0085),60,46,0,rays=0),beams=list(BEAM)))
    def cam(s,f): c=.5*wayD(f-3)+.5*wayD(f+3); g=ramp(f,M4,M5); o=lerp((3.6,-12.0,1.4),(2.4,-9.0,.9),g); t=lerp((.6,0,.2),(1.9,0,.3),g); return camto(c+o,c+t,62,f,6)
# ==== "A whale. The deepest one ever went almost three thousand meters, on one breath."
D3=nrm(A([.72,-.20,-.66])); W3=nrm(np.cross(np.cross(D3,[0,0,1.]),D3))
def wayE(f): return D3*(.34*(surge(f,.0)-surge(M5,.0)))
def whaleE(f): u=ramp(f,712,775); return wayE(f)*1.0+D3*(6.4+.5*math.sin(f*.03))+A([0,7.2,0])+W3*(3.3+.3*math.sin(f*.05))+A([3.,5,-16])*u*u
def dirE(f): return orient(DB+A([0,-.05*math.sin(f*.1),-.10]),(-.20,-.97,-.14))@rx(.05*math.sin(f*.12))
@shot(M5,M6)
class WhaleS:
    def act(s,f):
        sets(); deep(.015); h=wayE(f); w=whaleE(f); lk=(1-ramp(f,662,676))+ramp(f,706,716)-ramp(f,742,756)*.0; p=stroke(f,.0); p=mix(p,AHEAD,(1-ramp(f,630,652))*.9); wave_=ramp(f,716,726); q=arm(p,'L',(.75,-.45,.95+.35*math.sin(f*.55))); p=mix(p,q,wave_); p=head(p,-6,-6-10*lk,TILT*(.8+.2*lk)); p=roomy(p); whole(K,p,h,dirE(f)); torchlight(1.0,e=5200,cone=.8)
        K.setface('hollowShock__' if f<622 else ('bigHappy__b' if blink(f/30,2) else 'bigHappy__l' if f<646 else 'bigHappy__') if f<668 or f>=708 else ('happyArcs__')); e=s.cam(f)[0]; keylight(e+A([0,2,6]),h+DB*3,2100,'#ffe9c4',4); keylight(w+A([-4,-13,11]),w-D3*7,5200*ramp(f,M5-6,632),'#d8ecff',8,KEY2)
        wk=ramp(f,726,730)-ramp(f,736,741); bl=ramp(f,650,653)-ramp(f,655,659)+ramp(f,690,693)-ramp(f,695,699); WL.pose(f,w,nrm(D3+A([.1,.25,-.6])*ramp(f,712,770)),lid=max(wk,bl),smile=ramp(f,626,644),beat=1.0,yawb=0); specks(h); PLK.pose(f,h+A([0,9,0]),lambda g_:.9,push=lambda p_:p_+(lambda d,r:d/max(r,.1)*max(0,3.6-r))(*(lambda d:(d-D3*(d@D3),np.linalg.norm(d-D3*(d@D3))))(p_-w)))
        return dict(focus=16,haze=dict(AIRH,d=1e6,sea=sea_((0,0,0),(.0010,.0058,.0185),60,95,0,rays=0),beams=list(BEAM)))
    def cam(s,f): c=.5*wayE(f-3)+.5*wayE(f+3); g=ramp(f,632,690); q=ramp(f,694,M6+8); o=lerp(lerp((2.8,-12.0,1.4),(-2.2,-29.0,5.6),g),(3.0,-17.0,1.6),q); t=lerp(lerp((2.0,0,.9),(-3.4,3,4.6),g),(1.6,2,1.4),q); return camto(c+o,c+t,62,f,8)
WL_AT=lambda w: w+A([-3,-1,-.5])
HIDE+=[lambda f:WL.show(False),lambda f:setattr(UC,'hide_render',True)]
if G.get('check'): check(*G.get('range',(M1,M6)))
