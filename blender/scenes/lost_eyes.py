# Pictures 360-414: something else is out there too.
G['world']='world_lost.py'; G.setdefault('exp',.45); G.setdefault('sites',['eyes'])
# ==== world
exec(compile(open(HERE+'/scenes/lost_lib.py',encoding='utf-8').read(),'lost_lib','exec'))
W_=newq('dog','WILD',1.75,wild=1.,seed=4,shag=.62); EX,EY=-46.,84.; MO=nrm((-.10,.93,.24))
@shot(360,414)
class Else:
    def act(s,f):
        hz=night(1.0,nrm((.25,.90,.42)),1.6,.9); e=s.cam(f)[0]; stars(e,1.); moon(e,MO,5.2,.42); z=G0(EX,EY); u=ramp(f,364,392); w=ramp(f,396,412); t=f/30
        lie=W_.stand((EX,EY,z),.0,ch=.95,hh=.95,cp=6,feet=[(.42,-2.0),(-.42,-2.0),(.72,1.0),(-.72,1.0)]); up=W_.stand((EX,EY-.4*w,z),.0,ch=1.98,hh=2.02,cp=0); b=bmix(lie,up,u); br_=.05*math.sin(t*3.2); b['C'][2]+=br_; W_.pose(b,neck=(30-34*u+18*w,0),head=(18-22*u-10*w,10*math.sin(t*1.6)*(1-w),5*w),lids=1-ramp(f,397,401)*(1-.0*w),jaw=2+12*w,ears=.3,f=f,tail=(4,0,6)); W_.shine(14*ramp(f,397,401)); return dict(focus=20,haze=dict(hz,d=700))
    def cam(s,f): return ck(f,[(360,(EX+.6,EY-37,2.6),(EX+.2,EY,6.6),52),(384,(EX+.3,EY-32,2.5),(EX+.1,EY,6.4),49),(415,(EX+.0,EY-23,2.7),(EX,EY,6.0),44)],.7,s=6)
if G.get('check'): check(*G['range'])
