# Pictures 570-626: the boy lies down under a tree and the shadow comes. And 1210-1283: what really came that night, and how it brought him home.
G['world']='world_lost.py'; G.setdefault('exp',.40); G.setdefault('sites',['tree'])
# ==== world
exec(compile(open(HERE+'/scenes/lost_lib.py',encoding='utf-8').read(),'lost_lib','exec'))
BOY=theboy(); PEOPLE+=[BOY]; WILD=newq('dog','WILD',1.5,wild=1.,seed=4,shag=.62); BUF=newq('dog','BUF',1.12,fine=2.5); collar=mkcollar(BUF); TX,TY=60.4,-63.6; g0=G0(TX,TY); BY=math.pi/2
def lay(f,x,y,yaw,sit,lie,face,look=(0,0),brth=0.,k=.52):                           # sit: 0 stands - 1 sits; lie: 0 upright - 1 on his back, the head a little up
    s_,l=smooth(sit),smooth(lie); p=dict(rest()); a=(92*s_)*D2; p['lL']=_limb(a,.06); p['lR']=_limb(a-.05*s_,-.06); p=lean(p,-70*l+16*math.sin(math.pi*min(1,sit))*(1-l)+6*s_*(1-l)+brth); q=math.sin(math.pi*clamp(sit)); 
    p=arm(p,'L',(.20+.35*q,-.45*s_+.75*q*0,-.9),max(s_,.01)); p=arm(p,'R',(.20+.35*q,-.45*s_,-.9),max(s_,.01))
    if l>0: p=arm(p,'L',(-.16,-.86,-.52),l); p=arm(p,'R',(-.12,-.92,-.44),l)
    p=head(p,look[0],look[1]+24*l); z=G0(x,y); h=(2.0*(1-s_)+.53*s_)*k; whole(BOY,p,A([x,y,z+h+.02]),rz(yaw),k); BOY.setface(face); TRACK.setdefault('BOY',[]).append((NOW[0],A([x,y,0]),yaw))
WB_=Walk([(552/30,(TX-4.2,TY-3.4,0)),(584/30,(TX+.10,TY,0))],'stroll',.52,soft=.4,turn1=BY)
WQ=QWalk(WILD,[(570,(TX-17.,TY+8.5)),(619,(TX-7.2,TY+6.2))],'prowl',ground=G0,soft=.35)
@shot(570,626)
class Lay:
    def act(s,f):
        hz=night(1.0,MOOND,3.0,1.6); stars(s.cam(f)[0],.9)
        if f<584: walkp(BOY,WB_,f,'worried__',fn=lambda p,w=1-ramp(f,571,583):head(lean(arm(arm(p,'L',(.5,-.3,-.8),.6*w),'R',(.5,-.3,-.8),.6*w),5*w),9*math.sin(f*.2)*w,10*w))
        else: lay(f,TX+.10,TY,BY,(f-583)/11.,(f-592)/14.,'worried__' if f<604 else 'worried__d' if f<610 else 'blank__b',(-40*ramp(f,596,606),4),1.2*math.sin(f*.15))
        b=WQ.at(f); u=ramp(f,606,616); WILD.pose(b,neck=(10*(1-u),0),head=(b['nod'],0,0),look=A([TX-.2,TY,g0+.8]),lw=u,jaw=4+8*u,f=f,tail=(6,0,8)); WILD.shine(12*ramp(f,599,603)); keylight((TX-3,TY-9,6),(TX,TY,1),80*(1-ramp(f,606,620)),'#bcd2ff',5); return dict(focus=9,haze=hz,vols=DUST.vols(f,[(593,TX,TY-.5,g0)],r=.5,amt=.3,lit=.25))
    def cam(s,f): return ck(f,[(570,(TX-1.6,TY-11.5,g0+4.6),(TX-.6,TY+1.5,g0+3.0),52),(594,(TX-.4,TY-11.0,g0+3.4),(TX-1.4,TY+1.0,g0+2.6),51),(610,(TX+.4,TY-11.0,g0+3.2),(TX-2.2,TY+1.0,g0+2.6),51),(627,(TX+.6,TY-10.2,g0+3.1),(TX-2.3,TY+1.0,g0+2.6),50)],.8,s=11)
BIN=QWalk(BUF,[(1190,(TX-13.0,TY-2.2)),(1225,(TX-5.9,TY-1.0))],'trot',ground=G0,soft=.25)
@shot(1210,1243)
class Found:                                                                       # the same shadow, the same tree: it was him all the time
    def act(s,f):
        hz=night(1.0,MOOND,3.0,1.7); stars(s.cam(f)[0],.9); b=BIN.at(min(f,BIN.end)); dn=ramp(f,1220,1230); wk=ramp(f,1230,1236); 
        if f>1225: q=BUF.stand((b['C']+b['H'])/2*A([1,1,0])+A([0,0,G0(TX-5.9,TY-1.0)]),b['yaw'],ch=1.12+.02*math.sin(f*.12),hh=1.02,cp=3,feet=[(.42,-2.0),(-.42,-2.0),(.74,1.0),(-.74,1.0)]); b=bmix(b,q,ramp(f,1225,1236),.22)
        hd=A([TX-1.3,TY-1.2,g0+1.0]); lk=ramp(f,1214,1224); BUF.pose(b,neck=(8*dn,0),head=(b.get('nod',0)*(1-dn),0,0),look=hd,lw=lk*.8,jaw=8+4*math.sin(f*.8)*dn,tongue=.75*dn,tail=(44,0,12),wag=ramp(f,1222,1230),f=f); collar(f)
        lay(f,TX+.10,TY,BY,1,1-.42*wk,'blank__b' if f<1231 else 'happyArcs_smileU_' if f>1236 else 'shock__l' if 'shock__l' in HAVE else 'shock__',(-40+0*wk,4),1.2*math.sin(f*.15)); keylight((TX-3,TY-9,6),(TX-1,TY,1),170,'#ffe2ba',5); return dict(focus=8,haze=hz)
    def cam(s,f): return ck(f,[(1210,(TX-2.0,TY-13.0,g0+3.4),(TX-3.2,TY+.0,g0+2.2),50),(1228,(TX-1.4,TY-11.0,g0+2.8),(TX-2.1,TY+.0,g0+1.8),49),(1244,(TX-1.0,TY-9.8,g0+2.5),(TX-1.8,TY+.0,g0+1.6),48)],.8,s=12)
# ---- side by side into the morning
HX,HY=TX-6.,TY-24.; SBW=Walk([(1225/30,(HX-7.2,HY-1.50,0)),(1300/30,(HX+5.4,HY-1.50,0))],'walk',.52,soft=.0); SQW=QWalk(BUF,[(1225,(HX-7.4,HY+.62)),(1300,(HX+5.2,HY+.62))],'walk',ground=G0,soft=.0); HPR=Prints(HX-9,HX+7,HY-3.5,HY+3,.05); [HPR.foot(*q) for q in printsof(BOY,SBW,1225,1299)]; [HPR.paw(f,x,y,yw,1.12) for f,x,y,_,_,_,yw in SQW.marks()]
@shot(1243,1283)
class Home:
    def act(s,f):
        hz=dawn(.84+.06*ramp(f,1243,1283),(.70,-.60,.24)); HPR.set(f); b=SQW.at(f); q=(b['C']+b['H'])/2; sh=b['C']+b['RC']@A([-.55*0+.75,.25,.55])*1.12; p,l,y=SBW.at(f/30); p=head(lean(p,3),34+6*math.sin(f*.12),-16); l=A([l[0],l[1],G0(l[0],l[1])]); p,_=BOY.reach(p,'L',b['C']+b['RC']@A([.86,.30,.30])*1.12,l,y,.95); stand(BOY,f,l[0],l[1],y,p,'happyArcs_smileU_'); BUF.pose(b,neck=(2,-10),head=(b['nod'],-14-6*math.sin(f*.12),0),jaw=12,tongue=.7,tail=(46,0,14),wag=.8,f=f); collar(f); return dict(focus=9,haze=hz,vols=DUST.vols(f,[(a,x,y_,G0(x,y_)) for a,x,y_,*_ in SQW.marks() if a<=f],r=.30,amt=.22,life=16,lit=.9,limit=4))
    def cam(s,f): X=lambda f0:HX-7.3+(f0-1225)*.168; z=G0(HX,HY); return ck(f,[(1243,(X(1243)+7.0,HY-11.2,z+2.2),(X(1243)+1.6,HY,z+2.1),46),(1264,(X(1264)+6.2,HY-12.0,z+2.4),(X(1264)+1.5,HY,z+2.3),47),(1284,(X(1284)+5.0,HY-13.6,z+3.0),(X(1284)+1.4,HY,z+2.7),49)],.8,s=13)
if G.get('check'): check(*G['range'])
