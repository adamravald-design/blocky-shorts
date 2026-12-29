# Pictures 774-1116 and 1283-1412: the rancher looks up; the boy; what stands beside him; four short answers; string cheese, a steak, and back to work.
G['world']='world_lost.py'; G.setdefault('exp',.25); G.setdefault('sites',['ranch'])
# ==== world
exec(compile(open(HERE+'/scenes/lost_lib.py',encoding='utf-8').read(),'lost_lib','exec'))
BOY=theboy(); RA=therancher(); PEOPLE+=[BOY,RA]; BUF=newq('dog','BUF',1.12,fine=4.); SUND=nrm((.42,.86,.17)); MORN=lambda f,u=.84:dawn(u,SUND); HIDE.append(lambda f:(lit_windows(0),setattr(MILL,'rotation_euler',(0,f*.09,0))))
collar=mkcollar(BUF)
dogp=lambda f,jaw=10,t=.75:dict(jaw=jaw+5*math.sin(f*.75),tongue=t,tail=(46,0,14),wag=1.0,f=f)
# ---- he looks up from his coffee
MG=mat('mug','#2f6fa8',.35,Coat_Weight=.5)[0]; CF=mat('coffee','#2a1408',.1,Coat_Weight=1.0)[0]; b=B(); b.cone((0,0,-.38),.30,.70,MG,24,r2=.32); b.cone((0,0,.26),.27,.03,CF,20,r2=.27); [b.box((.30+.17*math.sin(q),0,-.03+.20*math.cos(q)),(.09,.10,.13),MG,(0,q+1.57,0)) for q in np.linspace(.25,2.9,7)]; MUG=mk(b,'mug'); XT.append(MUG); HIDE.append(lambda f:setattr(MUG,'hide_render',True)); RX_,RY_=2.6,-985.; RYAW=math.pi-.12
@shot(774,806)
class LookUp:
    def act(s,f):
        hz=MORN(f,.88); u=ramp(f,783,791); dr=max(0,f-793); p=alive(rest(),f,2,.8); p=lean(p,7*(1-u)-4*u); p=head(p,-3*(1-u)+4*u,24*(1-u)-6*u+3*math.exp(-((f-793)/3.)**2)); p=arm(p,'L',(.12,-.10-.35*u,-1)); p=arm(p,'R',(-.52,-.82,-.20-.25*ramp(f,791,799))); x,y=RX_,RY_; stand(RA,f,x,y,RYAW,p,'blank__d' if f<784 else 'worried__' if f<790 else 'shock__'); h=RA.hand('R'); q=rz(RYAW); M=fr_(q@rz(.5),h+q@A([0,-.10,.42]))
        if dr>0: T=dr/30.; z0=s.rel(); v=1.0; zz=max(G0(x,y)+.36,z0[2]-.5*40*T*T); la=zz<=G0(x,y)+.37; tl=math.sqrt(2*(z0[2]-G0(x,y)-.36)/40.)*30; r_=min(1.0,dr/tl); M=fr_(q@rz(.5)@rx(1.5*r_),A([z0[0],z0[1]+.9*min(T,tl/30.+.15),zz]))
        MUG.hide_render=False; MUG.matrix_world=m4x(M); keylight((x-2,y+8,7),(x,y,4.6),160,'#ffd9a8',5); return dict(focus=8,haze=hz)
    def rel(s): 
        if not hasattr(s,'q'): p=RA.J; q=rz(RYAW); s.q=RA.hand('R')+q@A([0,-.10,.42])
        return s.q
    def cam(s,f): z=G0(RX_,RY_); return ck(f,[(774,(RX_-1.7,RY_+9.0,z+4.4),(RX_+.1,RY_,z+4.2),49),(788,(RX_-1.2,RY_+7.4,z+4.7),(RX_+.05,RY_,z+4.65),46),(807,(RX_-.8,RY_+6.2,z+4.8),(RX_,RY_,z+4.95),42)],.8,s=21)
# ---- there he was
GW=Walk([(790/30,(-.2,-893,0)),(905/30,(-.9,-916,0))],'stroll',.52,soft=.0); GQ=QWalk(BUF,[(780,(1.9,-884)),(905,(1.6,-914.6))],'walk',ground=G0,soft=.0)
@shot(806,846)
class There:                                                                       # over the shoulder of the rancher: a very small person in the gate
    def act(s,f):
        hz=MORN(f); p=alive(rest(),f,2); stand(RA,f,RX_,RY_+24,RYAW,lean(p,4),'shock__'); q,l,y=GW.at(f/30); stand(BOY,f,l[0],l[1],y,head(lean(arm(arm(q,'L',(.5,-.3,-.8),.6),'R',(.5,-.3,-.8),.6),4),5*math.sin(f*.1),4),'worried__'); return dict(focus=30,haze=dict(hz,d=1100),vols=DUST.vols(f,[(q_[0],q_[1],q_[2],G0(q_[1],q_[2])) for q_ in GP_ if q_[0]<=f],r=.35,amt=.25,life=18,lit=.8,limit=3))
    def cam(s,f): z=G0(0,-950); return ck(f,[(806,(RX_-2.2,RY_+15.0,z+5.4),(-.2,-899,z+3.6),40),(828,(RX_-3.0,RY_+22.5,z+3.6),(-.4,-901,z+2.8),29),(847,(RX_-3.4,RY_+30,z+2.6),(-.5,-903,z+2.4),20)],.8,s=22)
GP_=printsof(BOY,GW,780,905)
SX,SY=.0,-944.
@shot(846,874)
class Alone:                                                                       # two shadows come over the ground to his boots: a tiny one, and one that is not tiny at all
    def act(s,f):
        hz=dawn(.80,nrm((.42,.86,.33))); u=(f-846)/28.; x,y=SX-2.5,SY-2.3; p=rest(); stand(RA,f,x,y,RYAW,p,'shock__'); w=Walk([(820/30,(SX+4.6,SY+11.6,0)),(890/30,(SX+2.0,SY+7.4,0))],'stroll',.52,soft=.0); q,l,yw=w.at(f/30); stand(BOY,f,l[0],l[1],yw,q,'worried__'); return dict(focus=9,haze=hz)
    def cam(s,f): z=G0(SX,SY); return ck(f,[(846,(SX+.9,SY-6.6,z+9.2),(SX+.6,SY+.9,z),42),(875,(SX+.6,SY-6.2,z+8.6),(SX+.7,SY+1.0,z),42)],.8,s=23)
ASH=QWalk(BUF,[(800,(SX+17.5,SY+10.0)),(856,(SX+8.6,SY+9.8)),(890,(SX+5.0,SY+9.6))],'walk',ground=G0,soft=.0); _oa=Alone.act
def _al(s,f): r=_oa(s,f); BUF.pose(ASH.at(f),f=f,neck=(-4,0),tail=(44,0,12),wag=.0); [setattr(o,'visible_camera',False) for _,o in BUF.o]; return r
Alone.act=_al; HIDE.append(lambda f:[setattr(o,'visible_camera',True) for _,o in BUF.o])
# ---- next to him stood the rancher's dog
NX,NY=0.,-950.; BXY=(NX-1.15,NY+.10); DXY=(NX+.95,NY+1.1)
def pair(f,bp=None,bf='worried__',by=0.,dog=None,look=None,lw=0.,hug=0.,neck=(0,0),hd=(0,0,0),lids=0.,ears=0.):
    z=G0(NX,NY); br=math.sin(f/30*3.0); b=BUF.stand((*DXY,G0(*DXY)),.0,ch=2.0+.015*br,hh=2.02+.02*br); BUF.pose(b,neck=neck,head=hd,look=look,lw=lw,lids=lids,ears=ears,**(dog or dogp(f))); p=bp or alive(rest(),f,1); at=b['C']+b['RC']@A([-.80,-.10,.0])*1.12; l=A([*BXY,G0(*BXY)]); p,_=BOY.reach(p,'L',at,l,by,.9 if hug==0 else 1.); stand(BOY,f,*BXY,by,p,bf); return b
@shot(874,936)
class Dog:
    def act(s,f):
        hz=MORN(f); u=ramp(f,913,921); pair(f,bf='worried__' if f<925 else 'happyArcs_smileU_',dog=dict(jaw=4+18*u+4*math.sin(f*.75)*u,tongue=.85*u,tail=(46,0,14),wag=.4+.6*u,f=f),hd=(0,0,10*math.sin(math.pi*clamp((f-922)/16.))),ears=.35*ramp(f,914,919)); collar(f,math.pi); z=G0(NX,NY); keylight((NX-3,NY-9,z+6),(NX+.3,NY,z+2.6),420,'#ffe0b4',6); return dict(focus=8,haze=hz)
    def cam(s,f): z=G0(NX,NY); return ck(f,[(874,(NX-.9,NY-7.2,z+.9),(NX+.1,NY,z+.65),30),(894,(NX-.6,NY-7.0,z+1.0),(NX+.3,NY,z+.75),30),(908,(NX-.2,NY-7.4,z+1.9),(NX+.5,NY,z+2.0),36),(921,(NX+.1,NY-8.2,z+3.3),(NX+.55,NY,z+3.5),41),(937,(NX+.1,NY-8.4,z+3.4),(NX+.45,NY,z+3.3),43)],.6,s=24)
# ---- question and answer
RQ=(NX-.55,NY-5.6)
def bend(f,talk,a=26,point=0.): p=alive(rest(),f,4,.8); p=lean(p,a+2*math.sin(f*.2)*talk); p=head(p,4*math.sin(f*.11),-a*.55+3*math.sin(f*.33)*talk); p=arm(p,'L',(.10,-.45,-.90)); return arm(p,'R',(.10,-.45,-.90))
@shot(936,978)
class Q1:
    def act(s,f): hz=MORN(f); pair(f,look=A([*RQ,G0(*RQ)+4.3]),lw=1.,bp=head(alive(rest(),f,1),0,-20)); stand(RA,f,*RQ,math.pi+.05,bend(f,1),sayk(f,'worried',talk=938<f<977)); z=G0(NX,NY); keylight((NX-3.5,NY+2.5,z+5.5),(RQ[0],RQ[1],z+4),200,'#ffdcae',5); return dict(focus=5,haze=hz)
    def cam(s,f): z=G0(NX,NY); return ck(f,[(936,(NX-2.5,NY+1.55,z+2.75),(RQ[0]+.1,RQ[1],z+4.35),46),(979,(NX-2.4,NY+1.0,z+2.85),(RQ[0]+.05,RQ[1],z+4.40),43)],.7,s=25)
@shot(978,1030)
class A1:
    def act(s,f):
        hz=MORN(f); sh=19*math.sin((f-980)*.62)*ramp(f,979,982)*(1-ramp(f,992,998)); p=head(alive(rest(),f,1,.6),sh,-12+3*math.sin(f*.3)); tr=ramp(f,1007,1016)*(1-ramp(f,1023,1034)); p=arm(p,'R',(.35,-.55,.75),tr); pair(f,bp=p,bf=sayk(f,'happyArcs' if f>996 else 'neutralTalk',talk=True),look=None if f<1000 else BOY.J['head'][:3,3]+A([0,0,.4]),lw=ramp(f,1000,1010)*.8); collar(f,math.pi); z=G0(NX,NY); keylight((NX-3,NY-8,z+5),(BXY[0],BXY[1],z+2),320,'#ffe0b4',5); return dict(focus=4.5,haze=hz)
    def cam(s,f): z=G0(NX,NY); return ck(f,[(978,(BXY[0]-.2,NY-4.9,z+2.35),(BXY[0]+.45,NY,z+2.25),40),(1031,(BXY[0]+.0,NY-4.4,z+2.3),(BXY[0]+.40,NY,z+2.25),39)],.7,s=26)
@shot(1030,1064)
class Q2:
    def act(s,f): hz=MORN(f); pair(f,look=A([*RQ,G0(*RQ)+4.3]),lw=1.,bp=head(alive(rest(),f,1),0,-20),hd=(0,0,8*math.sin(f*.1))); p=bend(f,1,20); pt=ramp(f,1033,1039); p=arm(p,'L',(-.10,-.95,-.42),pt); stand(RA,f,*RQ,math.pi+.05,p,sayk(f,'worried' if f<1036 else 'happyArcs',talk=1032<f<1060)); z=G0(NX,NY); keylight((NX-3.5,NY+2.5,z+5.5),(RQ[0],RQ[1],z+4),200,'#ffdcae',5); return dict(focus=5,haze=hz)
    def cam(s,f): z=G0(NX,NY); return ck(f,[(1030,(NX-2.9,NY+1.5,z+3.0),(RQ[0]+.35,RQ[1],z+4.25),47),(1065,(NX-2.7,NY+1.0,z+3.1),(RQ[0]+.3,RQ[1],z+4.3),45)],.7,s=27)
@shot(1064,1086)
class Yep:
    def act(s,f): hz=MORN(f); nod=20*math.sin(math.pi*clamp((f-1067)/8.)); hd=BOY.J['head'][:3,3]; lk=ramp(f,1069,1079); pair(f,bp=head(alive(rest(),f,1,.6),8*lk,-10+nod,6*lk),bf=sayk(f,'happyArcs',talk=True) if f<1078 else 'happyArcs_smileU_',look=A([BXY[0]+.2,BXY[1]-.6,G0(*BXY)+2.2]),lw=lk,neck=(14*lk,0)); collar(f,math.pi); z=G0(NX,NY); keylight((NX-3,NY-8,z+5),(BXY[0],BXY[1],z+2.6),340,'#ffe0b4',5); return dict(focus=5,haze=hz)
    def cam(s,f): z=G0(NX,NY); return ck(f,[(1064,(NX-1.1,NY-6.4,z+2.7),(NX-.30,NY,z+2.75),44),(1087,(NX-1.0,NY-5.8,z+2.7),(NX-.25,NY,z+2.75),43)],.7,s=28)
@shot(1086,1116)
class Name:                                                                        # his name is Buford
    def act(s,f): hz=MORN(f); w=ramp(f,1098,1104); pair(f,bf='happyArcs_smileU_',look=A([NX-.1,NY-9,G0(NX,NY)+3.6]),lw=1.,hd=(0,0,-9+18*ramp(f,1096,1105))); collar(f,math.pi*(1-ramp(f,1095,1104))); z=G0(NX,NY); keylight((NX-3,NY-8,z+6),(DXY[0],DXY[1]-2,z+3),420,'#ffe0b4',5); return dict(focus=5,haze=hz)
    def cam(s,f): z=G0(NX,NY); return ck(f,[(1086,(NX+.3,NY-8.6,z+2.9),(DXY[0]-.02,NY-1,z+3.62),40),(1117,(NX+.7,NY-7.8,z+3.0),(DXY[0]+.0,NY-1,z+3.50),39)],.7,s=29)
# ---- string cheese on the steps
HYY=HOUSE[1]; PYY=HYY-6+11.0; HZ_=G0(HOUSE[0],HOUSE[1]-8); STEP=HZ_+DECK-.65; CH_=mat('cheese','#fff2cc',.45,Coat_Weight=.2)[0]
b=B(); b.cone((0,0,-.05),.11,1.0,CH_,14,r2=.11); CHE=mk(b,'cheese'); PLB=Rope(16,.035,CH_,'cstr'); XT.append(CHE); HIDE.append(lambda f:(setattr(CHE,'hide_render',True),setattr(PLB.o,'hide_render',True)))
def seated(P,f,x,y,z,yaw,p,face): P.solve(sit(p,1.40),(x,y,z-1.5*P.k),yaw,feet=False); P.apply(); P.show(True); P.setface(face); TRACK.setdefault(P.name,[]).append((NOW[0],A([x,y,0.]),yaw))
@shot(1283,1318)
class Cheese:
    def act(s,f):
        hz=noon(4.4,nrm((.50,.70,.50))); x,y=-.75,PYY+.35; pull=ramp(f,1289,1301); bite=ramp(f,1304,1309); ch=math.sin((f-1308)*.9)*(f>1309); p=alive(rest(),f,1,.5); p=arm(p,'R',(.28-.46*bite,-.80,-.45+.82*bite)); p=arm(p,'L',(-.10+.45*pull*(1-bite),-.85,-.35+.20*pull)); p=head(p,-3,8-10*bite+2.5*ch); seated(BOY,f,x,y,HZ_+DECK+.05,math.pi+.10,p,'happyArcs_smileU_' if f<1303 else 'happyArcs_o_' if f<1309 else 'happyArcs_dash_' if ch>0 else 'happyArcs_smileU_'); h=BOY.hand('R'); h2=BOY.hand('L'); R_=BOY.J['armR'][:3,:3]/BOY.k; mt=(BOY.J['head']@A([0,-.60,.36,1]))[:3]; d=nrm((mt-h)*1.0+A([0,.0,.35])) ; d=nrm(A([0,.25,1.])*(1-bite)+nrm(mt-h)*bite); CHE.hide_render=False; CHE.matrix_world=m4x(fr_(np.array(V(tuple(d)).to_track_quat('Z','Y').to_matrix())*A([1,1,1-.28*ramp(f,1308,1311)]),h+d*.10)); top=h+d*1.02
        if pull>0 and bite<.6: a=h+d*.55; m_=(a+top)/2+A([0,.05,.0]); u=np.linspace(0,1,16)[:,None]; q=h2+A([0,.12,.25]); PLB.set((1-u)**2*a+2*u*(1-u)*(top*(1-pull)+(a*.5+q*.5+A([0,.25,-.12]))*pull)+u**2*(q*pull+top*(1-pull)))
        seated(RA,f,x+3.7,y-.1,HZ_+DECK+.05,math.pi-.18,head(lean(alive(rest(),f,3),3),-34,12),'happyArcs__'); keylight((x-1,y+8,HZ_+7),(x+.5,y,HZ_+4),260,'#fff0d8',5); return dict(focus=6,haze=hz)
    def cam(s,f): z=HZ_+DECK; return ck(f,[(1283,(-1.6,PYY+11.6,z+3.0),(1.05,PYY,z+2.1),48),(1302,(-2.0,PYY+9.4,z+2.5),(-.05,PYY,z+1.8),43),(1319,(-2.2,PYY+7.4,z+2.2),(-.55,PYY,z+1.6),41)],.7,s=30)
# ---- and a steak for Buford
ME=mat('meat','#7c2a1c',.45,Coat_Weight=.35)[0]; FA=mat('fat','#f0d9b8',.5)[0]; BO_=mat('bone','#f3ead6',.5)[0]; GR_=mat('grill','#2a120c',.6)[0]; b=B(); X,F,n=softbox((1.7,.42,1.15),2.6,4,tapers(0,.7,1.05)); b.add(X.tolist(),F.tolist(),FA); X,F,n=softbox((1.52,.46,.98),2.6,4,tapers(0,.7,1.05)); b.add((X+[.02,0,-.02]).tolist(),F.tolist(),ME); b.box((-1.25,0,.12),(1.3,.20,.22),BO_); b.blob((-1.92,0,.2),(.17,.14,.17),BO_,2,.05); b.blob((-1.92,0,.02),(.17,.14,.17),BO_,2,.05); [b.box((-.35+i*.32,-.225,0),(.07,.03,.80),GR_,(0,.5,0)) for i in range(4)]; [b.box((-.35+i*.32,.225,0),(.07,.03,.80),GR_,(0,.5,0)) for i in range(4)]; STK=mk(b,'steak'); XT.append(STK); HIDE.append(lambda f:setattr(STK,'hide_render',True))
KS=(-2.7,PYY+9.5); DS=(4.45,PYY+9.6)
@shot(1318,1354)
class Steak:
    def act(s,f):
        hz=noon(4.4,nrm((.50,.70,.50))); z=G0(*KS); yk=math.pi/2+.15; gr=1330; u=ramp(f,1322,1329); tk=ramp(f,1330,1336); k=1-ramp(f,1333,1341); b=BUF.stand((*DS,G0(*DS)),-math.pi/2-.10,ch=1.98-.10*u*(1-tk),hh=2.02,cp=0); jw=6+22*ramp(f,1322,1327)*(1-ramp(f,1329,1331))+ (7*max(0,math.sin((f-1338)*.75)) if f>1338 else 0); hy=6*math.sin((f-1334)*.8)*ramp(f,1333,1337)*(1-ramp(f,1346,1352))
        p=lean(alive(rest(),f,1,.6),10*u*(1-tk)); p=arm(p,'R',(-.05,-.95,-.20*u-.05),1.); p=arm(p,'L',(.12,-.10,-1),1.); wv=ramp(f,1337,1343); p=arm(p,'R',(.45,-.35,-.9),ramp(f,1332,1340)); stand(K,f,*KS,yk,head(p,16,2),'happyArcs__' if f<1326 else 'happyArcs_o_' if f<1334 else 'happyArcs_smileU_'); h=K.hand('R'); hold=h+rz(yk)@A([0,-1.30,.0]); tgt=hold+A([.35,0,.1])
        BUF.pose(b,neck=(8*u*(1-tk),0),head=(-8*tk,hy,0),look=hold if tk<1 else None,lw=u*(1-tk),jaw=jw,tail=(46,0,14),wag=1.0,f=f); M1=fr_(rz(math.pi/2-.05)@rz(math.pi/2)@ry(.0),hold); JW=BUF.J['head']@fr_(rz(0)@I3,(0,-1.76,-.46)); 
        STK.hide_render=False; R1=rz(yk-math.pi/2); R2=(BUF.J['head'][:3,:3]/np.linalg.norm(BUF.J['head'][:3,0])); w=ramp(f,1329,1332); STK.matrix_world=m4x(fr_(slerp(R1@rz(0),R2@rz(math.pi/2),w)*.72,hold*(1-w)+JW[:3,3]*w)); collar(f); keylight((-4,PYY+18,z+7),(0,PYY+9,z+3.4),420,'#fff0d8',6); return dict(focus=10,haze=hz)
    def cam(s,f): z=G0(*KS); return ck(f,[(1318,(-6.6,PYY+24.0,z+4.0),(.2,PYY+9.3,z+3.1),48),(1334,(-5.8,PYY+22.6,z+3.7),(.30,PYY+9.3,z+3.1),51),(1355,(-4.6,PYY+22.0,z+3.5),(.40,PYY+9.3,z+3.1),52)],.7,s=33)
# ---- dark again, and back to work
OUTQ=QWalk(BUF,[(1382,(-1.2,-985.5)),(1418,(1.0,-977.2))],'trot',ground=G0,soft=.25)
@shot(1354,1412)
class Work:
    def act(s,f):
        u=clamp((f-1354)/26.); hz=dusk(.18+.82*smooth(u),nrm((.86,.30,.10))); e=s.cam(f)[0]; nk=ramp(u,.7,1.); stars(e,nk); SUNO.data.energy=max(SUNO.data.energy*(1-nk),0)+2.6*nk
        if nk>0: sunset_(nrm((-.45,-.40,.62)),2.8*nk+SUNO.data.energy*0,(.52,.70,1.0)) if nk>.5 else None
        lit_windows(6*ramp(f,1366,1372)); up=ramp(f,1368,1381); L0=(-1.2,-985.5,G0(-1.2,-985.5)); lie=BUF.stand(L0,math.pi-.05,ch=.98,hh=.95,cp=4,feet=[(.42,-2.0),(-.42,-2.0),(.72,1.0),(-.72,1.0)]); st=OUTQ.at(1382)
        b=bmix(lie,st,(f-1366)/15.,.35) if f<1382 else OUTQ.at(f); BUF.pose(b,neck=(16-20*up,0),head=(b.get('nod',0)-4*up,14*math.sin(f*.12)*(1-ramp(f,1384,1392)),0),ears=.5*math.exp(-((f-1367)/3.)**2),jaw=3+9*ramp(f,1384,1390),tongue=.6*ramp(f,1386,1392),tail=(-16+62*up,20*(1-up),2+12*up),wag=.8*up*(f<1396),f=f); collar(f); 
        p=alive(rest(),f,1); wv=ramp(f,1381,1393); p=arm(p,'R',(.60+.22*math.sin(f*.55),-.15,.85),wv); stand(K,f,-5.6,-987.5,math.pi-.25,head(p,-16*(1-wv),6-6*wv),'happyArcs_smileU_'); keylight(tuple(b['C']*A([1,1,0])+A([2.5,10,8.5])),tuple(b['C']*A([1,1,0])+A([-1.2*(1-nk),0,2.6])),200*(1-u)+230,'#ffd9a8' if u<.7 else '#cfe0ff',6); return dict(focus=12,haze=hz,vols=DUST.vols(f,[(q[0],q[1],q[2],G0(q[1],q[2])) for q in OUTQ.marks() if q[0]<=f],r=.36,amt=.26,life=16,lit=.35,limit=4))
    def cam(s,f): z=G0(0,-985); return ck(f,[(1354,(2.6,-972.5,z+2.6),(-2.2,-986,z+2.9),48),(1380,(3.4,-971.5,z+2.9),(-2.0,-986,z+3.4),50),(1396,(4.4,-969.0,z+3.0),(-1.0,-984,z+3.4),51),(1413,(5.6,-967.0,z+3.2),(.2,-981,z+3.4),52)],.7,s=34)
if G.get('check'): check(*G['range'])
