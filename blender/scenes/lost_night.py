# "40 People Couldn't Find Him", pictures 0-229: the boy in front of the rock wall, the shadow, Klerk, the forty lamps. Also 626-698 (they search all night) and the loop at the end.
G['world']='world_lost.py'; G.setdefault('exp',.35); G.setdefault('sites',['night','wall','ridge'])
# ==== world
exec(compile(open(HERE+'/scenes/lost_lib.py',encoding='utf-8').read(),'lost_lib','exec'))
BOY=theboy(); PEOPLE+=[BOY]; WILD=shadowonly(newq('dog','WILD',3.5,wild=1.,seed=4,shag=.34)); BUF=newq('dog','BUF',1.12,fine=2.5); collar=mkcollar(BUF); KT=Torch(0)
# ---- the boy walks along the wall; what walks behind us throws its shadow over him
BW=Walk([(-1.2,(-3.0,7.8,0)),(3.95,(1.0,1.4,0))],'stroll',.52,soft=.05); BPR=Prints(-7,5,-2,12,.05); [BPR.foot(*q) for q in printsof(BOY,BW,-34,117)]
WX=lambda f:keyf(f,[(0,[-19.]),(24,[-15.]),(70,[-4.5]),(96,[-1.0]),(125,[.6])])[0]
WQ=QWalk(WILD,[(-40,(-34.5,-17.)),(6,(-28.3,-17.)),(56,(-24.4,-17.)),(94,(-22.8,-17.))],'prowl',ground=lambda x,y:6.0,soft=.35)
def wildshadow(f,look=None,jaw=0): b=WQ.at(f); u=ramp(f,74,96); WILD.pose(b,neck=(26+5*math.sin(f*.07)+16*u,0),head=(b['nod']-24+16*u,0,0),jaw=16+4*math.sin(f*.12)-10*ramp(f,58,72)+30*ramp(f,82,94)-4*ramp(f,98,112),tail=(10,4*math.sin(f*.1),8),f=f,ears=.2)
@shot(0,117)
class Hook:
    def act(s,f):
        hz=night(1.0,MOOND,2.9,1.5); stars((0,0,2),.9); p,l,y=BW.at(f/30); y=BW.yaw[0]*0+y; g=.5+.5*math.sin(f*.11); lk=ramp(f,62,72)*(1-ramp(f,92,100)); p=alive(p,f,1); p=lean(p,5); p=arm(arm(p,'L',(.60,-.45,-.80),.7),'R',(.50,-.55,-.75),.7); bk=ramp(f,86,97); p=head(p,(-24*math.sin(f*.075)*(1-lk)-20*lk)*(1-bk)-62*bk,(4-6*lk)*(1-bk)-16*bk); stand(BOY,f,l[0],l[1],y,p,'shock__' if f>=90 else 'worried__' if not blink(f/30,3) else 'worried__b'); BPR.set(f); wildshadow(f); keylight((l[0]-3,l[1]-10,6),(l[0],l[1],1.6),110,'#bcd2ff',5); return dict(focus=9,haze=hz,vols=DUST.vols(f,[(a,x,y_,G0(x,y_)) for a,x,y_,w in BP_ if a<=f],r=.30,amt=.30,lit=.10,limit=3))
    def cam(s,f): return ck(f,[(0,(2.6,-3.6,1.9),(-1.9,8,3.9),57),(40,(2.3,-5.0,1.6),(-1.0,8,4.3),57),(84,(1.9,-6.2,1.4),(.1,7,4.9),58),(118,(1.6,-6.6,1.3),(.8,6,4.9),59)],.8,s=1)
BP_=printsof(BOY,BW,-34,117)
# ---- Klerk: this really happened; and then everybody who went out
KP=(0.,150.); PRO=[vest(Person(n,1.,'P'+n)) for n in('dad','woman1','man1','woman2','tobias','mom')]; [q.setface('worried__') for q in PRO]; [q.show(False) for q in PRO]
class Man:
    def __init__(s,i,x,y,x1,y1,f0,f1,k=1.0): s.c=Copy(PRO[i%6],(x,y,0),0,k,i); s.w=Walk([(f0/30,(x,y,0)),(f1/30,(x1,y1,0))],'stroll',k,soft=.0,phase=(i*.37)%1); s.i=i; s.k=k; l=bpy.data.lights.new('m%d'%i,'SPOT'); l.color=srgb('#ffe9bd')[:3]; l.spot_size=26*D2R; l.spot_blend=.6; l.shadow_soft_size=.2; s.l=bpy.data.objects.new('m%d'%i,l); col.objects.link(s.l); s.t=put(TORCH,(0,0,0))[0]; s.hide()
    def hide(s): s.c.show(False); s.l.hide_render=s.t.hide_render=True
    def pose(s,f,t=None,fast=1.0,e=7000):
        t=f/30 if t is None else t; p,l,y=s.w.at(t); i=s.i; a,b_=16*math.sin(t*1.3*fast+i*1.9)+8*math.sin(t*2.3*fast+i),6*math.sin(t*1.7*fast+i*.7); p=arm(p,'R',(.05+a*.012,-1,-.30+b_*.02),1.); p=arm(p,'L',(.30,-.25,-1),.6); p=head(p,a*.9,4+b_*.6); c=s.c; c.P.k=s.k; J=c.P.solve(p,(l[0],l[1],G0(l[0],l[1])-.03),y); [setattr(o,'matrix_world',m4x(J[j])) for j,o in c.parts]; c.J=J; c.show(True); h=c.hand('R'); d=nrm(rz(y)@A([a*.022,-1,-.30+b_*.02])); s.t.hide_render=s.l.hide_render=False; s.t.matrix_world=m4x(fr_(np.array(V(tuple(d)).to_track_quat('Z','Y').to_matrix())*1.3,h)); q=h+d*1.1; s.l.location=tuple(q); s.l.rotation_euler=V(tuple(d)).to_track_quat('-Z','Y').to_euler(); s.l.data.energy=e; return dict(p=tuple(q),d=tuple(d),a=.17,L=16.,e=.22,r=.35,c=(1.,.88,.64))
rg_=random.Random(8); MEN=[]
for i in range(43):
    if i<9: x=(i-4)*8.2+rg_.uniform(-1.5,1.5); x+=4.5*(1 if x>=0 else -1); y=RIDGE-46+rg_.uniform(-6,6)
    elif i<23: x=(i-15.5)*8.4+rg_.uniform(-2,2); y=RIDGE-22+rg_.uniform(-5,5)
    else: x=(i-32.5)*8.6+rg_.uniform(-2,2); y=RIDGE-2+rg_.uniform(-3,3)
    a=rg_.uniform(-.12,.12); MEN.append(Man(i,x,y,x+18*math.sin(a),y-18*math.cos(a),130,262,rg_.uniform(.96,1.06)))
HIDE.append(lambda f:[m.hide() for m in MEN])
MOONB=nrm((.42,.86,.30))
@shot(117,229)
class Really:
    def act(s,f):
        hz=night(1.0,MOONB,1.6,1.2); e=s.cam(f)[0]; stars(e,1.0); moon(e,(-.13,.97,.27),2.6); u=ramp(f,168,184); wv=ramp(f,118,126); p=alive(rest(),f,1); p=lean(p,5*(1-u)); p=head(p,5*math.sin(f*.09)*(1-u)+0*u,(-2+4*math.exp(-((f-141)/5.)**2)+3*math.exp(-((f-129)/4.)**2))*(1-u)); p=arm(p,'R',(.35,-.85,-.62)); p=arm(p,'L',(.16,-.12,-1)); yaw=.10+(math.pi-.30)*ramp(f,163,190)
        stand(K,f,*KP,yaw,p,sayk(f,'worried',talk=f<160)); d=rz(yaw)@A([-.18,-1,-.42]); B_=[KT.set(K.hand('R'),d,e=5000,air_=.10)]; B_+=[m.pose(f) for m in MEN]; keylight((KP[0]-4.5,KP[1]-7,6.5),(KP[0],KP[1],4.4),260*(1-u)+60,'#ffdcae',4); keylight((KP[0]+5,KP[1]+5,8),(KP[0],KP[1],4),420,'#9fc0ff',4,KEY2); return dict(focus=7 if f<168 else 40,haze=dict(hz,beams=B_))
    def cam(s,f): x,y=KP; z=G0(x,y); return ck(f,[(117,(x-.7,y-6.6,z+4.5),(x+.05,y,z+4.30),36),(140,(x-.45,y-5.9,z+4.45),(x+.03,y,z+4.32),36),(164,(x-.2,y-5.6,z+4.5),(x,y,z+4.36),37),(182,(x+2.6,y-9.5,z+7.6),(x+.6,y+16,z+6.0),48),(206,(x+4.5,y-15,z+13.5),(x,y+44,z+8.5),56),(230,(x+4.0,y-17,z+16.0),(x-2,y+50,z+9.0),57)],.7,s=2)

# ---- all night they search: the stars wheel, the lamps hurry over the hills, the sky turns grey
@shot(626,664)
class AllNight:
    def act(s,f):
        u=clamp((f-626)/38.); hz=night(1.0,nrm((.42-.9*u,.86,.30)),1.6,1.2); e=s.cam(f)[0]; g=ramp(f,648,664); a=1-.75*g
        if g>0: h2=dawn(.16*g); w=g; hz=dict(hz,c=tuple(A(hz['c'])*(1-w)+A(h2['c'])*w)); SUNO.data.energy=1.2
        stars(e,a,u*1.15+.0); moon(e,(-.40+1.0*u,.92,.42-.22*u),2.6); B_=[m.pose(f,(138+(f-626)*3.1)/30,.42) for m in MEN]; return dict(focus=45,haze=dict(hz,beams=B_))
    def cam(s,f): z=G0(0,150); return ck(f,[(626,(-14,146,z+16),(4,204,z+13),58),(645,(-4,144,z+18),(3,204,z+14),58),(665,(8,143,z+19),(1,204,z+14.5),57)],.7,s=41)
@shot(664,698)
class Nothing:                                                                     # nothing: his lamp goes out, his shoulders sink
    def act(s,f):
        hz=dawn(.20+.05*ramp(f,664,698)); x,y=KP; e=s.cam(f)[0]; stars(e,.22); dn=ramp(f,679,691); t=f/30; br=math.sin(t*2.6); p=lean(rest(),4+1.2*br+9*dn); p=arm(p,'R',(.30-.10*dn,-.85+.60*dn,-.62-.35*dn)); p=arm(p,'L',(.16,-.12,-1)); p=head(p,keyf(f,[(664,[26.]),(676,[-14.]),(686,[0.])])[0],2+16*dn+1.5*br); on=0 if f>=684 else (1.0 if f<674 else [.25,1,.9,.15,.05,.8,.3,.0,.5,.12][int(f-674)%10])
        stand(K,f,x,y,.10,p,sayk(f,'worried','d' if f>688 else '',talk=664<f<697)); d=rz(.10)@A([-.18+.5*math.sin(t*2)*(1-dn),-1+.6*dn,-.42-.5*dn]); b=KT.set(K.hand('R'),d,on=on,e=5000,air_=.10); LENS[1].inputs[1].default_value=14*on+.02; far=[m.pose(f,(200+(f-664)*.6)/30) for m in MEN[23:]]; keylight((x-4.5,y-7,7),(x,y,4.4),280,'#c9d6f0',5); return dict(focus=6.5,haze=dict(hz,beams=[b]+far),vols=smoke(([A([x-.05,y-.75-.5*q,G0(x,y)+4.35+.10*q]) for q in ((f-685)/30.,)],[.16+.45*max(0,f-685)/20.]),[.55*max(0,1-(f-685)/13.)*(f>=685)],f) if f>=685 else [])
    def cam(s,f): x,y=KP; z=G0(x,y); return ck(f,[(664,(x+.9,y-6.6,z+4.6),(x+.05,y,z+4.15),38),(682,(x+.5,y-6.0,z+4.4),(x+.02,y,z+4.10),37),(699,(x+.3,y-5.7,z+4.2),(x,y,z+3.95),37)],.8,s=42)
HIDE.append(lambda f:LENS[1].inputs[1].__setattr__('default_value',14.))

# ---- back to work: he trots by, and his shadow is the one from the first picture
LQ=QWalk(BUF,[(1395,(-2.6,4.2)),(1455,(10.4,3.4))],'trot',ground=G0,soft=.0)
@shot(1412,1436)
class Loop:
    def act(s,f): hz=night(1.0,MOOND,2.9,1.5); stars((0,0,2),.9); BPR.P.set(f,[]); wildshadow(f-1436); b=LQ.at(f); BUF.pose(b,neck=(0,0),head=(b['nod'],-14,0),jaw=12,tongue=.7,tail=(46,6*math.sin(f*.4),14),f=f); collar(f); keylight((b['C'][0]-3,b['C'][1]-10,6),tuple(b['C']),110,'#bcd2ff',5); return dict(focus=9,haze=hz,vols=DUST.vols(f,[(q[0],q[1],q[2],G0(q[1],q[2])) for q in LQ.marks() if q[0]<=f],r=.34,amt=.24,life=14,lit=.2,limit=4))
    def cam(s,f): e,R_,a=Hook.cam(s,f-1436); return e,R_,a
if G.get('check'): check(*G['range'])
