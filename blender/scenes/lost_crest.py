# Pictures 494-570: it walks through the night, looking for anything that should not be there. And 1116-1210: the same round, now that we know him.
G['world']='world_lost.py'; G.setdefault('exp',.45); G.setdefault('sites',['crest'])
# ==== world
exec(compile(open(HERE+'/scenes/lost_lib.py',encoding='utf-8').read(),'lost_lib','exec'))
W_=newq('dog','WILD',1.75,wild=1.,seed=4,shag=.62); CX,CY=CREST[0],CREST[1]
PWK=QWalk(W_,[(470,(CX+.6,CY-2)),(532,(CX-.4,CY-15.5))],'prowl',ground=G0,soft=.0); PPR=Prints(CX-5,CX+5,CY-22,CY+2,.04); [PPR.paw(f,x,y,yw,W_.k,.16) for f,x,y,_,_,_,yw in PWK.marks()]; PMK=[(f,x,y,G0(x,y)) for f,x,y,*_ in PWK.marks()]
@shot(494,525)
class Paws:                                                                        # huge paws come down in the dust, close to us
    def act(s,f):
        hz=night(1.0,nrm((.70,-.55,.38)),6.5,2.0); b=PWK.at(f); W_.pose(b,neck=(8,0),head=(b['nod'],0,0),f=f,tail=(0,8*math.sin(f*.1),6),jaw=6); W_.shine(20); PPR.set(f); c=PWK.pos[0]; stars((CX,CY,0),.8); return dict(focus=6,haze=hz,vols=DUST.vols(f,PMK,r=.62,amt=.42,life=22,lit=.30,limit=6))
    def cam(s,f): y=b_=PWK.at(f)['C'][1]; return ck(f,[(494,(CX+3.4,PWK.at(494)['C'][1]-6.8,G0(CX,CY-12)+.75),(CX-.2,PWK.at(494)['C'][1]-.4,G0(CX,CY-12)+1.5),46),(526,(CX+2.6,PWK.at(526)['C'][1]-5.0,G0(CX,CY-16)+.62),(CX-.2,PWK.at(526)['C'][1]-.2,G0(CX,CY-16)+1.35),46)],.8,shake=max([0]+[.006*math.exp(-(f-q[0])/3) for q in PMK if q[0]<=f]),s=8)
RW=QWalk(W_,[(500,(CX+9,CY+30)),(552,(CX+.6,CY+29.0))],'prowl',ground=G0,soft=.45); MO=nrm((-.02,.95,.31))
@shot(525,570)
class Watch:                                                                       # against the moon: it stops, sweeps the land with its eyes, and then it looks at us
    def act(s,f):
        hz=night(1.0,nrm((.45,.80,.40)),4.2,1.5); e=s.cam(f)[0]; stars(e,1.); moon(e,s.md(f),9.0,.62); b=RW.at(f); a=b['amp']; sn=ramp(f,555,564); sw=keyf(f,[(525,[0.]),(540,[24.]),(553,[-26.])])[0]; W_.pose(b,neck=(-2+4*math.sin(f*.12),sw*.4*(1-sn)),head=(b['nod']+4,sw*.6*(1-sn),0),look=e+A([0,0,.6]) if sn>0 else None,lw=sn,f=f,tail=(4,6*math.sin(f*.1),8),jaw=3+14*sn); W_.shine(3+13*sn); return dict(focus=26,haze=dict(hz,d=420))
    def md(s,f): z=G0(CX+.6,CY+29); return nrm(A([CX-.6,CY+29,z+8.6])-A([CX+1.0,CY-8,z-.0]))
    def cam(s,f): z=G0(CX+.6,CY+29); return ck(f,[(525,(CX+3.4,CY-9,z-1.8),(CX+2.2,CY+29,z+5.0),36),(552,(CX+1.5,CY-6.5,z-1.8),(CX+.4,CY+29,z+4.9),34),(571,(CX+1.0,CY+3.0,z-1.2),(CX+.0,CY+29,z+4.9),34)],.7,s=9)

# ---- now we know him: the same hill, a clear night, and he trots his round
B2=newq('dog','BUF',1.12,fine=2.5); collar=mkcollar(B2); COY=[newq('coyote','C%d'%i,1.0,seed=5+i,fine=2.) for i in range(3)]
TR=QWalk(B2,[(1085,(CX+18,CY+26)),(1146,(CX-1.0,CY+22.5)),(1158,(CX-3.2,CY+21.0))],'trot',ground=G0,soft=.30)
CP_=[((CX-10.5,CY+5.0),(CX-22,CY-14),1174),((CX-7.2,CY+2.0),(CX-13,CY-22),1171),((CX-12.8,CY+9.0),(CX-32,CY-4),1177)]; CR=[QWalk(COY[i],[(f0,a),(f0+11,tuple(A(a)+(A(b)-a)*.10)),(f0+53,b)],'gallop',ground=G0,soft=.0) for i,(a,b,f0) in enumerate(CP_)]
CSN=[QWalk(COY[i],[(1108,tuple(A(a)+A([-3.3,-.5+i*.5]))),(1152,a)],'walk',ground=G0,soft=.3) for i,(a,b,f0) in enumerate(CP_)]
MP=nrm((.10,.93,.36)); BK_=[(1161,1167),(1172,1178)]
bark=lambda f:max([0]+[math.sin(math.pi*clamp((f-a)/(b-a))) for a,b in BK_])
def buf(f,d=(.35,-.62,.55)):
    hz=night(1.0,nrm(d),3.4,1.6); b=TR.at(f); k=bark(f); a=b['amp']; b=dict(b); b['C']=b['C']+A([0,0,.10*k]); tgt=A([CX-10,CY+4,G0(CX-10,CY+4)+1.5]); lk=ramp(f,1146,1156); B2.pose(b,neck=(-4-12*k,0),head=(b['nod'],0,0),look=tgt if lk>0 else None,lw=lk,jaw=6+40*k,tongue=.5*(1-lk),tail=(48,14*math.sin(f*.5)*(1-lk),14),f=f); collar(f); return hz
def coys(f):
    for i,Q in enumerate(COY):
        a,b,f0=CP_[i]
        if f<f0-10: q=CSN[i].at(f); Q.pose(q,neck=(14,0),head=(q['nod'],0,0),f=f,tail=(-20,6,0),lids=.1); Q.shine(5)
        elif f<f0+1: q=bmix(CSN[i].at(f),CR[i].at(f0),ramp(f,f0-10,f0+1),.5); Q.pose(q,neck=(-8,0),f=f,tail=(-30,0,-6),ears=-.6,jaw=8); Q.shine(5*(1-ramp(f,f0-5,f0)))
        else: q=CR[i].at(f); Q.pose(q,neck=(2,0),head=(q['nod'],0,0),f=f,tail=(-34,0,-10),ears=-.9,jaw=10); Q.shine(0)
@shot(1116,1151)
class Round:
    def act(s,f): hz=buf(f); e=s.cam(f)[0]; stars(e,1.); moon(e,MP,3.4,.85); return dict(focus=14,haze=hz,vols=DUST.vols(f,[(q[0],q[1],q[2],G0(q[1],q[2])) for q in TR.marks() if q[0]<=f],r=.34,amt=.24,life=16,lit=.30,limit=4))
    def cam(s,f): p=TR.at(f)['C']; q=lambda f0:TR.at(f0)['C']; return ck(f,[(1116,q(1116)+A([-4.0,-15.5,.6]),q(1116)+A([-.6,0,1.1]),44),(1134,q(1134)+A([-4.6,-14.0,.3]),q(1134)+A([-.7,0,1.3]),44),(1152,q(1152)+A([-4.0,-12.5,.3]),q(1152)+A([-.8,0,1.5]),43)],.7,s=31)
@shot(1151,1210)
class Bark:                                                                        # one bark, and the coyotes are gone
    def act(s,f): hz=buf(f,(-.72,-.30,.55)); coys(f); e=s.cam(f)[0]; stars(e,1.); moon(e,(.17,.93,.40),3.4,.85); M=[(q[0],q[1],q[2],G0(q[1],q[2])) for w in CR for q in w.marks() if q[0]<=f]; return dict(focus=18,haze=hz,vols=DUST.vols(f,M[-14:],r=.42,amt=.34,life=18,lit=.30,limit=7))
    def cam(s,f): z=G0(CX-3.2,CY+21); g=lambda x,y:G0(CX+x,CY+y); return ck(f,[(1151,(CX-14.6,CY-7.0,g(-14.6,-7.0)+2.3),(CX-5.6,CY+18,z+2.6),36),(1168,(CX-14.0,CY-5.4,g(-14.0,-5.4)+2.2),(CX-5.2,CY+18,z+2.6),34),(1190,(CX-12.4,CY-1.0,g(-12.4,-1.0)+2.2),(CX-3.8,CY+20,z+2.6),32),(1211,(CX-10.2,CY+4.4,g(-10.2,4.4)+2.2),(CX-3.3,CY+21,z+2.7),32)],.7,shake=.004*bark(f),s=32)
if G.get('check'): check(*G['range'])
