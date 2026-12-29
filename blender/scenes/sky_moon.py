# "How High Is The Sky?", pictures 1064-1403: the Moon, the boot prints, the photo, one of mine, and off home.
G['world']='world_sky.py'; G.setdefault('exp',.25); G.setdefault('sat',1.14)
# ==== world
for n_ in('sky_lib','sky_ground'): exec(compile(open(HERE+'/scenes/%s.py'%n_,encoding='utf-8').read(),n_,'exec'))
cam.clip_end=4e5; EB=Earth(40000.,105.,20.,0.,real=True,val=1.7,sat=1.12); MB=Earth(20000.,G.get('mla',96.),G.get('mlo',-8.),0.,file='moon.jpg',cloud=0,val=G.get('mv',2.1),sat=.55,p=1.0,relief='moon_height.png'); ST=Stars(); MO=Moon(0.,1.5,12.); AS=suit(Person('dad',1.0,'ASTRO')); PEOPLE.append(AS); DU=Puffs(1100); DU3=Puffs(200,'mdust3',seed=11)
MOM=Person('c6',1.0,'MOM'); DAD=Person('tobias',1.04,'DAD'); B1=Person('c3',.72,'BOY1'); B2=Person('c1',.62,'BOY2'); FAM=[MOM,DAD,B1,B2]; PEOPLE+=FAM
PF=flatpic('phf',SPACE+'photo_family.jpg',1.9,1.55); PS=flatpic('phs',SPACE+'photo_selfie.jpg',1.9,1.55); HIDE.append(lambda f:[setattr(o,'hide_render',True) for o in PF+PS])
SUNM=(-.74,-.34,.40); SK=lambda fill=.07:black(1,6.4,SUNM,fill); MZ=MO.h; feet=lambda x,y:A([x,y,MZ(x,y)])
PXY=A([1.7,4.3]); PYAW=math.pi+.10                                                         # where the family photo lies, and how it is turned
# the prints of the first visitor: from the left, past the place where Klerk lands, to the photo
LINE=[(-9.6,-1.9),(-6.2,-1.55),(-3.0,-.75),(-.4,.75),(.95,2.35)]; _d=np.cumsum([0]+[math.dist(a,b) for a,b in zip(LINE,LINE[1:])]); FR=[]
for i in range(11):
    s_=.3+i*1.17
    if s_>_d[-1]: break
    x,y=np.interp(s_,_d,[p[0] for p in LINE]),np.interp(s_,_d,[p[1] for p in LINE]); x2,y2=np.interp(s_+.3,_d,[p[0] for p in LINE]),np.interp(s_+.3,_d,[p[1] for p in LINE]); a=math.atan2(y2-y,x2-x) if s_+.3<_d[-1] else a; sd=.52*(1 if i%2 else -1); FR.append((x-math.sin(a)*sd,y+math.cos(a)*sd,a-math.pi/2)); PR.append((FR[-1][0],FR[-1][1],a-math.pi/2,-1,.13,.66))
def photo(P_,xy,yaw,z=None,Rm=None,off=.05):
    M=fr_((rz(yaw) if Rm is None else Rm),A([xy[0],xy[1],(MZ(*xy)+off) if z is None else z])); [(setattr(o,'matrix_world',m4x(M)),setattr(o,'hide_render',False)) for o in P_]; return M
def earth(at=(26,150,74),r=11.): EB.pose(A(at,float)+A([0,0,r]),r/40000.)
def stand(P,f,x,y,yaw,p,face,z=0.,k=1.0): P.k=k; P.solve(p,(x,y,MZ(x,y)+z),yaw); P.apply(); P.show(True); face and P.setface(face)
def pack0(f): fire(f,0,0); [setattr(q[1],'hide_render',True) for q in _FI]
# ---- there it is
@shot(1064,1084)
class Big:
    def act(s,f):
        SK(.05); u=max(0,f-1064)/20.; r=20*math.exp(.80*u**1.25); MB.pose((1.5*(1-u),64,-3-2.5*u+r*.92),r/20000.); ST.pose((0,-14,3)); p=alive(LOOSEB,f,1.0); p=head(p,0,-12); fly(f,p,A([0,.0,-2.4])+bob(f),rz(math.pi+.10*math.sin(f*.09))@rx(.10),'shock__',.95,1.0); keylight((-8,-9,7),(0,0,1),900,'#fff4e6',6); return dict(focus=17,haze=NOHAZE)
    def cam(s,f): return ck(f,[(1064,(.6,-15.6,2.6),(0,10,1.6),56),(1085,(-.4,-13.6,1.6),(0,10,1.8),58)],.5,s=21)
LOOSEB=arm(arm(lean(rest(),-4),'L',(.75,-.40,-.10)),'R',(.75,-.40,-.10)); LOOSEB['lL']=_limb(.20,.10); LOOSEB['lR']=_limb(-.05,-.10)
# ---- he lands; and sees that somebody has been here
LX,LY=1.5,-1.9; LANDF=1098.
CROUCH=arm(arm(lean(rest(),14),'L',(.75,-.35,-.55)),'R',(.75,-.35,-.55))
PRK=[]
@shot(1084,1123)
class Land:
    def act(s,f):
        SK(); MO.pose(f); ST.pose((0,-14,3)); t=f/30; h0=7.6; u=clamp((f-1081)/(LANDF-1081)); z=h0*(1-u)**2+.0; lit=1-ramp(f,LANDF-3,LANDF+3)
        if f<LANDF: p=mix(alive(LOOSEB,f,.8),CROUCH,ramp(f,LANDF-7,LANDF)*.6); g=feet(LX,LY); fly(f,p,g+A([0,0,HIPZ+z]),rz(-.55),'shock__d' if f<1094 else 'nervous__d',.8*lit+.02,1.0)
        else:
            sq=math.exp(-(f-LANDF)/5.)*math.sin(min(math.pi,(f-LANDF)*.42+.25)); p=mix(CROUCH,rest(),ramp(f,LANDF,LANDF+10)); lk=ramp(f,1101,1117); p=lean(p,8+10*lk,0,0); p=head(p,(-42)*lk,(14)*lk+4,0); p=arm(p,'L',(.45,-.25,-1),.8); p=arm(p,'R',(.45,-.25,-1),.8); p=mix(mix(alive(LOOSEB,LANDF,.8),CROUCH,.6),p,ramp(f,LANDF-1,LANDF+11)); pack0(f); stand(K,f,LX,LY,-.55-.35*lk,p,'nervous__d' if f<1103 else 'nervous__' if f<1107 else 'shock__d' if f<1118 else 'hollowShock__d',-.45*max(0,sq)); 
        DU.pose(f,A([LX,LY,MZ(LX,LY)+.05]),1089,every=.02,v=7.5,up=2.4,gr=5.5,z0=MZ(LX,LY),size=.034); keylight((-7,-12,5),(0,-1,2),520,'#fff4e6',6); return dict(focus=11,haze=NOHAZE)
    def cam(s,f): return ck(f,[(1084,(-2.6,-13.0,2.2),(.75,-1.0,3.9),56),(1099,(-2.6,-12.2,3.0),(.65,-1.0,2.35),53),(1124,(-2.4,-10.8,3.6),(.45,-1.0,1.95),51)],.5,s=22)
# ---- he follows them
WALKF=(1123,1166); WAY=[(-6.4,-3.3),(-3.0,-2.4),(.1,-.6),(1.3,1.55)]
@shot(1123,1175)
class Follow:                                                                      # one take along the prints; what they lead to comes into the picture last
    def build(s): s.w=None
    def act(s,f):
        SK(); photo(PF,PXY,PYAW); ST.pose((0,-14,3)); earth()
        x,y,yaw,p,z=stepper(f); lk=ramp(f,1140,1150); st=ramp(f,1163,1171); p=head(p,14*(1-lk)-10*st,16+10*st,0); p=lean(p,4+12*st); MO.pose(f); pack0(f); stand(K,f,x,y,yaw,p,'nervous__d' if f<1142 else 'nervous__' if f<1150 else 'shock__d' if f<1168 else 'mouthSmall__d',z); keylight((x+1.0,y+11,6),(x,y,2.4),1500,'#fff2e4',5); return dict(focus=10,haze=NOHAZE)
    def cam(s,f): return ck(f,[(1123,(.6,2.6,2.5),(-4.6,-2.2,2.5),57),(1145,(3.3,6.6,3.3),(-1.0,-.3,2.35),56),(1162,(4.0,9.6,4.0),(1.3,1.9,2.05),54),(1176,(3.7,10.2,4.3),(1.45,2.4,1.95),52)],.8,s=23)
# a light, slow Moon walk: every step is a small hop; the foot that stands stays where it is
STEPS=[]; 
def _mk():
    d=np.cumsum([0]+[math.dist(a,b) for a,b in zip(WAY,WAY[1:])]); n=5; T=np.linspace(WALKF[0]-8,WALKF[1],n*1+1)
    from scipy.interpolate import PchipInterpolator as PI_
    px,py=PI_(d,[p[0] for p in WAY]),PI_(d,[p[1] for p in WAY]); S_=np.linspace(0,d[-1],n+1); return px,py,S_,T,d[-1]
_px,_py,_S,_T,_D=_mk(); _yaw=lambda s_:math.atan2(float(_py(min(s_+.25,_D)))-float(_py(max(s_-.25,0))),float(_px(min(s_+.25,_D)))-float(_px(max(s_-.25,0))))+math.pi/2
def footat(i): s_=_S[clampi(i)]; a=_yaw(s_); sg=1 if i%2 else -1; return A([float(_px(s_))+math.cos(a)*.46*sg,float(_py(s_))+math.sin(a)*.46*sg]),a
clampi=lambda i:max(0,min(len(_S)-1,i))
def stepper(f):
    i=int(np.searchsorted(_T,f,'right'))-1; i=max(0,min(len(_T)-2,i)); u=clamp((f-_T[i])/(_T[i+1]-_T[i])); e=u*u*(3-2*u); s_=_S[i]*(1-e)+_S[i+1]*e; x,y=float(_px(s_)),float(_py(s_)); a=_yaw(s_); hop=.55*4*u*(1-u) if f<_T[-1] else 0; hop-=.10*math.exp(-((u-.0)/.10)**2)*(1 if f<_T[-1] else 0); sw=math.sin(math.pi*u) if f<_T[-1] else 0; sg=1 if (i+1)%2 else -1; p=lean(rest(),5+4*sw); q=dict(p); amt=.62*sw; lead,tr=('lL','lR') if sg>0 else('lR','lL'); q[lead]=_limb(amt,0); q[tr]=_limb(-amt*.75,0); q=arm(arm(q,'L',(.55,-.30+(-.45 if sg<0 else .5)*sw,-.75)),'R',(.55,-.30+(-.45 if sg>0 else .5)*sw,-.75)); return x,y,a,q,max(-.12,hop)
for i in range(1,len(_S)):
    s_=_S[i]; a=_yaw(s_)
    for sg in(1,-1): x,y=float(_px(s_)),float(_py(s_)); PR.append((x+math.cos(a)*.47*sg,y+math.sin(a)*.47*sg,a,_T[i]+(1 if i<len(_S)-1 else 0),.09,.60)) if sg==(1 if i%2 else -1) or i==len(_S)-1 else None
for sg in(1,-1): PR.append((LX+math.cos(-.75)*.47*sg,LY+math.sin(-.75)*.47*sg,-.75,1124,.09,.60))
# ---- the photo, close; and then the one who looks at it
PM=lambda:fr_(rz(PYAW),feet(*PXY)); onp=lambda u,v,h:(PM()@np.array([u,v,h,1.]))[:3]
@shot(1175,1236)
class Pic:
    def act(s,f):
        SK(.10); MO.pose(f); photo(PF,PXY,PYAW); ST.pose((0,-14,3),0); K.show(False); pack0(f); keylight(onp(-2.0,-2.5,3.4),onp(0,0,0),150,'#fff2e2',2.5); return dict(focus=2.6,haze=NOHAZE)
    def cam(s,f): q=lambda f0,u,v,d,l:(f0,onp(u+.10,v-.55*d,d),onp(u,v,.05),l); return ck(f,[q(1175,-.30,.36,1.55,40),q(1187,-.30,.36,1.42,40),q(1198,.32,.36,1.42,40),q(1205,.32,.33,1.42,40),q(1217,.05,-.10,1.62,42),q(1237,.0,.0,2.55,50)],.85,s=24)
KNEEL=arm(arm(lean(rest(),16),'L',(.45,-.55,-.70)),'R',(.45,-.55,-.70))
KX,KY=1.55,2.05
@shot(1236,1268)
class Real:                                                                        # and that part is real
    def act(s,f):
        SK(.10); MO.pose(f); photo(PF,PXY,PYAW); ST.pose((0,-14,3)); t=f/30; up=ramp(f,1241,1252); p=lean(alive(KNEEL,f,.15),16-9*up); p=head(p,4*math.sin(t*1.5)*up,20-30*up,3*up); pack0(f); stand(K,f,KX,KY,math.pi+.06,p,'mouthSmall__d' if f<1245 else 'mouthSmall__' if f<1253 else 'mouthSmall__b' if f<1256 else 'happyArcs__'); keylight((-3.8,9.6,3.2),(1.5,2,3.4),560,'#fff2e2',4); return dict(focus=6.5,haze=NOHAZE)
    def cam(s,f): return ck(f,[(1236,(2.15,10.6,1.35),(1.60,2.1,3.05),42),(1269,(1.95,9.6,1.60),(1.58,2.1,3.45),39)],.5,s=25)
# ---- then: an astronaut bends down and lays it there
AX,AY=2.35,1.75
@shot(1268,1298)
class Lay:
    def act(s,f):
        SK(.09); MO.pose(1100); ST.pose((0,-14,3)); K.show(False); pack0(f); earth((-34,150,66)); dn=ramp(f,1262,1281); rel=ramp(f,1284,1295); b=dn-.55*rel; p=lean(rest(),12+26*b); p=arm(p,'R',(.12,-.80+.42*b,-.62-.30*b)); p=arm(p,'L',(.45,-.35,-.85)); p=head(p,-5,2+12*b*(1-.6*rel)); p['lL']=_limb(-1.30,.06); p['lR']=_limb(-1.30,-.06); whole(AS,p,feet(AX,AY)+A([0,0,.62]),rz(math.pi+.12)); g=PM()
        H_=AS.J['armR'] if 0 else AS.J['armR']; hd=(H_@np.array([-.45,-.55,-1.95,1.]))[:3]; a=ramp(f,1271,1282); tilt=A(rz(PYAW))@rx(.70*(1-a)); pos=(hd+A([-.05,.80,-.05]))*(1-a)+(g[:3,3]+A([0,0,.05]))*a; pos[2]=max(pos[2],MZ(*PXY)+.05); photo(PF,(pos[0],pos[1]),0,z=pos[2],Rm=tilt); DU3.pose(f,A([PXY[0],PXY[1],MZ(*PXY)+.02]),1281,v=2.4,up=.9,gr=2.2,z0=MZ(*PXY),size=.018,rim=1.03,yaw=PYAW); keylight((-4.5,8.6,4),(1.5,2.5,2),620,'#fff2e2',4); return dict(focus=8,haze=NOHAZE)
    def cam(s,f): return ck(f,[(1268,(-2.6,11.0,2.8),(2.85,2.7,1.85),48),(1299,(-1.9,10.2,2.7),(2.40,2.9,1.65),45)],.5,s=26)
# ---- his whole family on the Moon
@shot(1298,1352)
class Family:
    def act(s,f):
        SK(.10); MO.pose(1100); photo(PF,(PXY[0]-1.1,PXY[1]-6.3),.12); ST.pose((0,-14,3)); K.show(False); pack0(f); earth((3,150,52),20.); t=f/30; base=1.9
        L=[(MOM,-2.12,2.4,1.0,0),(DAD,2.18,2.5,1.04,.6),(B1,-1.18,.1,.72,1.3),(B2,1.62,-.15,.62,2.1)]
        for P,x,y,k,ph in L:
            p=rest(); w=.05*math.sin(t*2.6+ph); hop=0.
            if P is MOM: p=head(p,-24*ramp(f,1322,1334)*(1-ramp(f,1342,1352)),-12)
            if P is DAD: p=head(p,24*ramp(f,1316,1328)*(1-ramp(f,1338,1350)),-12)
            if P is B1: u=((f-1303)%17)/17.; hop=.42*4*u*(1-u) if f>=1303 else 0; q=arm(arm(rest(),'L',(.40,-.15,1)),'R',(.40,-.15,1)); q['aL']=ry(.16*math.sin(t*15))@q['aL']; q['aR']=ry(-.16*math.sin(t*15))@q['aR']; p=mix(p,q,ramp(f,1294,1304)); p=head(p,0,-14)
            if P is B2: p=mix(p,arm(rest(),'R',(.16,-1,.72+.10*math.sin(t*6))),ramp(f,1306,1316)); p=head(p,0,-18,-3*math.sin(t*3.3))
            p=lean(p,-3+20*w,30*w); stand(P,f,x,y,math.pi,p,'happyArcs__',hop,k)
        keylight((-7,-10,6),(0,1.5,2.5),620,'#fff0dc',6); return dict(focus=13,haze=NOHAZE)
    def cam(s,f): return ck(f,[(1298,(-.6,-10.2,4.6),(.1,3,2.9),55),(1353,(.5,-13.4,6.4),(.2,3,4.5),54)],.35,s=27)
# ---- so I left one of mine
P2=A([PXY[0]+2.12,PXY[1]-.12]); P2Y=math.pi-.13
@shot(1352,1386)
class Mine:
    def act(s,f):
        SK(.10); MO.pose(f); photo(PF,PXY,PYAW); ST.pose((0,-14,3)); t0=1359.; T_=19.; x,y=2.75,1.35; rel=ramp(f,1356,1361); p=lean(rest(),10); p=arm(p,'L',(.10,-1.0,-.42)); p=arm(p,'R',(.45,-.25,-.95)); p=head(p,-4,17-7*ramp(f,1366,1382)); pack0(f); stand(K,f,x,y,math.pi-.10,p,'mouthSmall__d' if f<1366 else 'happyArcs__'); hd=(K.J['armL']@np.array([.05,-.45,-2.0,1.]))[:3]; g=feet(*P2)+A([0,0,.05]); st=hd+A([-.02,.72,.05]); u=clamp((f-t0)/T_); pos=st*(1-u)+g*u; pos[2]=st[2]+(g[2]-st[2])*u**1.7; sw=(1-u)*ramp(f,t0,t0+5); photo(PS,(pos[0]+.22*sw*math.sin(u*9),pos[1]),0,z=max(pos[2],g[2]),Rm=A(rz(P2Y))@rx(.80*(1-ramp(f,t0+1,t0+13))+.12*sw*math.sin(u*8))@ry(.22*sw*math.sin(u*9+.6))); DU3.pose(f,g,t0+T_,v=2.6,up=1.0,gr=2.2,z0=g[2]-.05,size=.018,rim=1.03,yaw=P2Y); keylight((.2,9.6,3.2),(2.75,1.6,2.9),620,'#fff2e2',4); return dict(focus=6.5,haze=NOHAZE)
    def cam(s,f): return ck(f,[(1352,(1.7,12.0,4.6),(2.70,2.4,2.55),45),(1366,(2.1,12.0,5.0),(2.74,2.8,1.9),46),(1387,(2.5,12.0,5.6),(2.80,3.1,1.55),47)],.7,s=28)
# ---- and flew home
@shot(1386,1404)
class Home:
    def act(s,f):
        SK(.09); MO.pose(1380); photo(PF,PXY,PYAW); photo(PS,P2,P2Y); ST.pose((0,-14,3)); earth((4,150,78),15.); u=max(0,f-1388)/15.; z=15.5*u**2.0; x,y=2.6,.2; g=feet(x,y); p=mix(CROUCH,arm(arm(lean(rest(),-4),'L',(.30,.05,-1)),'R',(.42,-.10,1)),ramp(f,1385,1398)); p=head(p,0,-26); fly(f,p,g+A([0,1.2*u,HIPZ-.35*(1-ramp(f,1386,1390))+z]),rz(math.pi-.2),'bigHappy__',.35+.65*ramp(f,1384,1389),1.0); DU.pose(f,g+A([0,0,.05]),1386,every=.012,v=9.5,up=3.,gr=5.,z0=g[2],size=.036); keylight((-6,-8,6),(2,1,3),520,'#fff4e6',6); return dict(focus=9,haze=NOHAZE)
    def cam(s,f): return ck(f,[(1386,(3.9,-11.0,2.6),(2.7,2.6,3.0),58),(1392,(3.8,-11.2,2.4),(2.7,2.6,3.9),60),(1405,(3.5,-11.6,1.9),(2.7,3.6,11.2),64)],.6,s=29)
