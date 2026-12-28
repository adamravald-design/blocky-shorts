# "How Deep Can You Go?", pictures 0-203 (30 a second): he runs at us and leaps off the cliff on "jumped", the black hole under him, the sea cut open when he goes in, the first strokes, the diver who turns around at 40 meters.
G['world']='world_deep.py'; G.setdefault('exp',.25); G.setdefault('sat',1.12)
# ==== world
exec(compile(open(HERE+'/scenes/deep_lib.py',encoding='utf-8').read(),'deep_lib','exec'))
C1,C2,C3,C4=34,62,99,204; TO=24; VX=15.0; VZ=15.0                                  # cuts; the picture where he leaves the ground; how fast he runs and jumps
_o=set(bpy.data.objects)
cliff(CT); R.seed(4); exec(compile(firs_(),'firs','exec')); FR=firs(3 if FAST else 6); GRASSM=model('grass_medium_01'); SWAY=[]
def land_z(x,y): return CT+float(((fbm(A([x*.06]),A([y*.06]),5,3)-.5)*3.0*np.clip(A([(y+1)/150*6]),0,1)*np.clip(np.abs(A([x]))/9-.3,0,1))[0])
for k in range(90 if FAST else 150):
    x,y=R.uniform(-75,75),R.uniform(28,145)
    if abs(x)<7+.05*y: continue
    put(R.choice(FR),(x,y,land_z(x,y)-.5),(R.uniform(-.04,.04),R.uniform(-.04,.04),R.uniform(0,6)),R.uniform(.55,1.0))
for k in range(420 if FAST else 1500):
    x,y=R.gauss(0,9),R.uniform(.6,42)
    if abs(x)<1.9 or y<edge(np.array([x]))[0]+7.5: continue
    o=put(R.choice(GRASSM),(x,y,land_z(x,y)-.06),(0,0,R.uniform(0,6.3)),R.uniform(2.2,4.6))[0]; SWAY.append((o,R.uniform(0,6.3)))
BO=[model(a) for a in('boulder_01','namaqualand_boulder_05')]
for k in range(26):
    x,y=R.choice((-1,1))*R.uniform(4.5,30),R.uniform(3,60); s_=R.uniform(.5,1.6); put(R.choice(BO),(x,y,land_z(x,y)-.35*s_),(R.uniform(-.3,.3),R.uniform(-.3,.3),R.uniform(0,6.3)),s_*1.6)
SEAM=seamat(tuple(HC),HR); sea(SEAM); SETS['above']=[o for o in bpy.data.objects if o not in _o]; _o=set(bpy.data.objects)
# the sea cut open: the hole he jumped into, seen from the side. Nothing that comes later may be seen here (owner): only rock that goes down into the dark
SK=5.6; CUTM=ownmat('cutrock','rock_face_03',26,'#7d7a78',1.0,.5,.85,bump=1.6,dirt=.5); SANDM=ownmat('cutsand','brown_mud_dry',18,'#d9d0b0',1.5,.35,.9,bump=.6,dirt=.1); HR2=36.0; HX=2.0
CZ=104.0; XC=-33.0
CLM=ownmat('cliffrock','rock_face_03',62,'#b7a68f',1.25,.7,.85,bump=2.2,dirt=.35)
def tallcliff():                                                                   # a real cliff with a corner: one face to us, one to the sea; ledges, cracks, an overhanging lip, wider at the foot
    k=2 if FAST else 1; rc=14.0; L1,L2,L3=150.0,rc*math.pi/2,170.0; s_=np.r_[np.linspace(0,L1,300//k,False),np.linspace(L1,L1+L2,60//k,False),np.linspace(L1+L2,L1+L2+L3,300//k)]; F0=-3.0; x0=XC-rc-L1
    q=np.clip((s_-L1)/L2,0,1)*math.pi/2; nx,ny=np.sin(q),-np.cos(q); px=np.where(s_<L1,x0+s_,XC-rc+rc*np.sin(q)); py=np.where(s_<L1,F0,np.where(s_<L1+L2,F0+rc-rc*np.cos(q),F0+rc+(s_-L1-L2)))
    z=CZ-(CZ+300)*np.linspace(0,1,520//k)**1.35; S_,Z=np.meshgrid(s_,z,indexing='ij'); dn=CZ-Z; big=(fbm(S_*.030,Z*.022,6,5)-.5)*26; ribs=(np.abs(fbm(S_*.075,Z*.012,5,11)-.5)*2)**.7*7-3.5; st=(fbm(S_*.012+4,Z*.17,4,8)-.5)*9; st=np.round(st/1.6)*1.6*.6+st*.4; d=(big*.55+ribs+st)*np.clip(dn/22,0,1)+2.5*np.exp(-(dn/5)**2)-4.5*np.clip(dn/16,0,1)*np.exp(-dn/60)+np.clip(dn,0,130)*.045
    front=np.clip(-ny,0,1)[:,None]; d=d*(1-front)+(np.abs(d-2.0)*.75-1.0)*front; grid('cliff',px[:,None]+nx[:,None]*d,py[:,None]+ny[:,None]*d,Z,CLM)
    u=np.linspace(0,1,200//k)**1.5; T=np.stack([px+nx*d[:,0],py+ny*d[:,0]],1); C_=A([-120.0,85.0]); X=T[:,0][:,None]*(1-u)+C_[0]*u; Y=T[:,1][:,None]*(1-u)+C_[1]*u; Zt=CZ+(fbm(X*.05,Y*.05,5,3)-.5)*1.4*np.clip(u*8,0,1)-.9*np.exp(-u*160); grid('clifftop',X,Y,Zt,GRASS)
tallcliff()
def half():
    k=2 if FAST else 1; th=np.linspace(0,math.pi,300//k); z=-9-321*np.linspace(0,1,460//k)**1.25; T,Z=np.meshgrid(th,z,indexing='ij'); X0,Y0=np.cos(T),np.sin(T); r=HR2+(fbm(X0*2.4+3,Z*.030+Y0*2.4,6,5)-.5)*17+(fbm(X0*1.3+Y0,Z*.32,4,9)-.5)*4.5+3.5*np.exp((Z+9)/5.); r0=r[:,0]
    grid('halfhole',HX+X0*r,1.4+Y0*r,Z,CUTM); u=np.linspace(0,1,160//k)**1.6; T,U=np.meshgrid(th,u,indexing='ij'); R_=r0[:,None]+U*420; X=HX+np.cos(T)*R_; Y=1.4+np.sin(T)*R_; grid('shelf',X,Y,-9+(fbm(X*.07,Y*.07,5,4)-.5)*3.2*np.clip(U*30,0,1)-1.2*np.clip(1-U*60,0,1),SANDM)
    q=np.linspace(0,1,90//k)**1.4
    for sg,r_ in((1,r[0]),(-1,r[-1])): Q,Z=np.meshgrid(q,z,indexing='ij'); X=HX+sg*(r_[None,:]+Q*70); grid('cutface%d'%sg,X if sg>0 else X[::-1],X*0+1.3,Z,CUTM)
half(); UNDER=undermat(); UC=sea(UNDER,900,2,3000,0,.5); UC.visible_shadow=False; LIPM,_ln,_lb=mat('lip','#e6f8fb',.35); _lb.inputs['Emission Color'].default_value=(.80,.95,1,1); _lb.inputs['Emission Strength'].default_value=.30
def lipline():                                                                    # the edge of the water: one smooth soft line, a little thicker on the tops (it was built of small pieces before, and looked like a rope up close)
    x=np.linspace(-70,150,900); a=np.linspace(0,2*np.pi,17); h=.13*np.sin(x*.35)+.06*np.sin(x*.9)+.03*np.sin(x*1.9+1); r=.26+.05*np.sin(x*.35)+.035*np.sin(x*.77+2)+.02*np.sin(x*2.3); X,T=np.meshgrid(x,a,indexing='ij'); return grid('lip',X,1.5+.30*np.cos(T),h[:,None]+r[:,None]*np.sin(T),LIPM)
lipline(); [R.random() for _ in range(428)]                                       # the old line drew this many random numbers: kept, so that every tree and stone after it stands where it stood
for k in range(26 if FAST else 44): x,y=R.uniform(-180,-52),R.uniform(34,125); put(R.choice(FR),(x,y,CZ-1),(0,0,R.uniform(0,6)),R.uniform(1.0,1.9))
for k in range(90 if FAST else 260): x,y=R.uniform(-150,-44),R.uniform(3,70); abs(y-14)>7 and put(R.choice(GRASSM),(x,y,CZ-.4),(0,0,R.uniform(0,6.3)),R.uniform(9,17))
for k in range(16): x,y=R.uniform(-28,-14),R.uniform(28,150); s_=R.uniform(3,8); put(R.choice(BO),(x-3+.02*y,y,-1.0),(R.uniform(-.5,.5),R.uniform(-.5,.5),R.uniform(0,6.3)),s_)
SETS['cut']=[o for o in bpy.data.objects if o not in _o]; _o=set(bpy.data.objects)
shaft(); US=sea(UNDER,500,-600,500,0,.5); US.visible_shadow=False; SETS['shaft']=[o for o in bpy.data.objects if o not in _o]
DV=scuba(Person('man1',1.0,'DIVER')); PEOPLE.append(DV); FISH=School(26 if FAST else 46); BK=Bubbles(60,1.6,3.2,1); BD=Bubbles(40,1.1,2.6,7,size=(.06,.24)); HIDE+=[lambda f:FISH.show(False),lambda f:[setattr(o,'hide_render',True) for B_ in(BK,BD) for o in B_.o],lambda f:setattr(DV.hose.o,'hide_render',True),lambda f:[setattr(q[0],'hide_render',True) for q in DROPS]]
# water that flies up when he goes in
R.seed(9); _w=B(); _w.blob((0,0,0),(1,1,1),mat('drop','#e8fbff',.05,Transmission_Weight=.6,IOR=1.33)[0],2,.12); DROPM=_w.obj('drop'); DROPS=[]
for k in range(330):
    a=R.uniform(0,6.283); v=R.uniform(14,62); vz=R.uniform(35,135)*(1-.35*v/62); DROPS.append((put(DROPM,(0,0,0))[0],math.cos(a)*v,math.sin(a)*v*.55,vz,R.uniform(.14,.62),R.uniform(0,2.6)))
# time in the materials: waves and the net of light move
def waves(f,fade=1e6,big=1.0):
    t=f/30
    for n in SEAM.node_tree.nodes:
        if n.bl_idname=='ShaderNodeTexNoise' and abs(n.inputs['Scale'].default_value-.35)<.01: n.noise_dimensions='4D'; n.inputs['W'].default_value=t*.55
    UNDER.node_tree.nodes['time'].outputs[0].default_value=t*4.5; UNDER.node_tree.nodes['fade'].outputs[0].default_value=fade; UNDER.node_tree.nodes['size'].inputs['Scale'].default_value=big
    for o,ph in SWAY: o.rotation_euler[0]=.05*math.sin(t*2.6+ph+o.location.x*.2)
# ==== the run and the leap: one way for the hips, from the last step on the edge to the fall
RUN=Walk([(-30/30,(0,-.6+VX*(TO+30)/30,CT)),(TO/30,(0,-.6,CT))],'run',soft=0.0,phase=G.get('phase',.0))
def runpose(f): p,l,y=RUN.at(f/30); p=dict(p); p['T']=slerp(p['T'],I3,.35); p['H']=slerp(p['H'],I3,.45); return p,l
tell('run: hurry %.2f, natural speed %.1f'%(RUN.hurry,RUN.speed)); _p,_l=runpose(TO); K.solve(_p,_l,0); HIP0=hipof(K).copy()
def fall(f): t=(f-TO)/30; return HIP0+A([.0,-VX*t,VZ*t-.5*GR*t*t])
LEAP=arm(arm(lean(rest(),-6),'L',(1,.05,.38)),'R',(1,-.10,.16)); LEAP['lL']=_limb(.78,.10); LEAP['lR']=_limb(-.75,-.10); LEAP=head(LEAP,0,-6)
WIDE=arm(arm(lean(rest(),4),'L',(1,-.15,.35)),'R',(1,-.20,.30)); WIDE['lL']=_limb(-.10,.22); WIDE['lR']=_limb(.30,-.22); DIVE=arm(arm(lean(rest(),2),'L',(.24,-.10,1)),'R',(.24,-.10,1)); DIVE['lL']=_limb(-.06,.05); DIVE['lR']=_limb(.08,-.05)
def airpose(f):
    p,_=runpose(min(f,TO)); p=mix(p,LEAP,ramp(f,TO-3,TO+7)); p=mix(p,WIDE,ramp(f,TO+13,TO+25)); p=mix(p,DIVE,ramp(f,TO+26,TO+40)); fl_=.10*math.sin(f*1.1)*(ramp(f,TO+4,TO+9)-ramp(f,TO+28,TO+36)); return lean(p,0,fl_*20)
def jumper(f):
    if f<=TO: p,l=runpose(f); p=mix(p,LEAP,ramp(f,TO-3,TO+7)); act(K,l,0,p); return hipof(K)
    h=fall(f); whole(K,airpose(f),h,rx(ramp(f,TO+16,TO+48)*2.55)); return h
@shot(-1,C1)
class Leap:                                                                        # "I jumped off this cliff"
    def act(s,f):
        sets('above'); day(1.25,6.0); waves(f); h=jumper(f); K.setface('bigHappy__' if f<TO-3 else 'laugh__' if f<TO+3 else 'scream__'); e=s.cam(f)[0]; keylight(e+A([2.5,-1,4]),h+A([0,0,1.5]),900,'#fff2e0',4); return dict(focus=8)
    def cam(s,f):
        y=keyf(f,[(-2,[5.4]),(TO,[-9.0])],'l')[0]-(0 if f<TO else (f-TO)*.555); z=lerp([CT+2.8],[CT+2.9],ramp(f,0,TO))[0]+2.6*ramp(f,TO-4,C1+4); h=fall(f) if f>TO else A([0,-.6+VX*(TO-f)/30,CT+2]); e=A([1.5-.5*ramp(f,0,30),y,z]); t=A([.1,h[1],lerp([CT+3.3],[h[2]+1.0],ramp(f,TO-4,TO+9))[0]]); return e,rot_(e,t,.03*math.sin(f*.2)),math.radians(57)
@shot(C1,C2)
class Over:                                                                        # "to see how deep"
    def act(s,f): sets('above'); day(); waves(f); jumper(f); K.setface('scream__'); h=fall(f); e=s.cam(f)[0]; keylight(e+A([-3,1,5]),h,2600,'#fff0dc',5); return dict(focus=14)
    def cam(s,f): h=fall(f); e,R_,a=ck(f,[(C1,(3.2,3.6,74.5),(.0,-16.5,60),66),(48,(2.4,-5.5,74.0),(-.4,-25,46),64),(C2,(1.2,-16.5,67.5),(-1.0,-37,24),62)],hand=1.2); c_=-R_[:,2]; d=nrm(h+A([0,0,1.0])-e); g=.62*ramp(f,C1,58); t=nrm(c_*(1-g)+d*g); return e,rot_(e,e+t*20,.03*math.sin(f*.13)),a
HB=lambda f: A([-10+.12*(f-C2),6,78-11.5*(f-C2)]) if f<IN else A([-10+.12*(f-C2)+5*(1-math.exp(-(f-IN)/16)),6,Z_IN-46*(1-math.exp(-(f-IN)*11.5/46/1.05))-.42*(f-IN)])
IN=69; Z_IN=78-11.5*(IN-C2)
@shot(C2,C3)
class Cut:                                                                         # "the ocean really goes."
    def act(s,f):
        sets('cut'); day(1.6,4.5,(-.35,-.75,.6)); waves(f); h=HB(f); p=DIVE if f<IN+6 else mix(DIVE,stroke(f),ramp(f,IN+8,IN+20)); whole(K,p,h,rx(-.10)@ry(2.62+.10*ramp(f,IN,IN+20))@rz(.35),SK); K.setface('scream__' if f<IN else 'nervous__'); keylight((h[0]-25,-70,h[2]+20),h,160000 if h[2]>0 else 90000,'#fff0dc',30)
        t=(f-(IN-2))/30; W_=[]
        for o,vx,vy,vz,r,d in DROPS:
            tt=t-d/30; z=vz*tt-135*tt*tt; on=tt>0 and z>-1; o.hide_render=not on
            if on: o.location=(-9.3+vx*tt,3+vy*tt,z); o.scale=(r*(1-.35*min(1,tt*1.4)),)*3
        g=f-(IN-1)
        if 0<=g<44:
            u=g/44; e=1-(1-u)**3; A_=1-u
            if g<26: v=g/26; hh=4+30*math.sin(math.pi*min(1,v*.75+.12)); W_+=[dict(kind='puff',c=(-9.3,4,hh*.42),r=(9+13*v,8,hh*.62),lo=(-36,-6,0),hi=(18,14,46),t=f/30,move=(0,0,-1.4),scale=9,amount=(1-v)**.8,soft=1.5,rag=3.4,k=.30,steps=30,lit=(1.0,1.02,1.04),shade=(.60,.72,.80))]
            W_+=[dict(kind='puff',c=(h[0]-3,5,h[2]*.5),r=(7+9*u,8,max(6,-h[2]*.62)),lo=(-40,2,-90),hi=(22,16,-.4),t=f/30,move=(0,0,-.9),scale=7,amount=.85*A_,soft=1.3,rag=3.6,k=.16,steps=34,lit=(.62,.95,1.0),shade=(.10,.42,.55))]
        return dict(focus=150,vols=W_,haze=dict(AIRH,d=5000,sea=dict(top=(.03,.42,.62),deep=(.001,.006,.020),dz=40,ds=130,rays=.9,rw=26,rz=70,y=0.,dim=.42,k=(.004,.001,.0005))))
    def cam(s,f): z=keyf(f,[(C2,[8]),(IN-1,[4]),(C3,[-66])])[0]; z-=.12*(f-C2); e=A([0,-150,z]); q=hit(f,IN,.012,5); return e,rot_(e,A([0,0,z]),q*math.sin(f*1.7))@rx(q*math.sin(f*2.3)),math.radians(62)
# ==== the same start as one picture cut open from the side, like a game in 2D with depth: he runs along the cliff, leaps, falls, goes under, and we follow him in one take
if G.get('side',1):
    # one and the same open sea from the splash to the sign at 332 m (owner: it must not change place): no rock around him, the same colours; this shot is 4 times bigger than the next one, so its light and its shafts are too
    SEAS=dict(top=(.09,1.25,1.7),deep=(.0,.004,.014),dz=112,ds=300,rays=1.8,rw=88,rz=360,y=0.,dim=.42,k=(.0025,.0007,.0003)); ROCKS=[o for o in SETS['cut']+SETS['shaft'] if o.name.split('.')[0] in('halfhole','shelf','cutface1','cutface-1','shaft')]; tell('hidden rock: %s'%[o.name for o in ROCKS])
    SETS['cut']=[o for o in SETS['cut'] if o not in ROCKS]; SETS['shaft']=[o for o in SETS['shaft'] if o not in ROCKS]; [setattr(o,'hide_render',True) for o in ROCKS]
    _c=[o for o in SETS['cut'] if o.name.split('.')[0]=='cliff'][0]; CLIFF2=bpy.data.objects.new('cliffsmall',_c.data); col.objects.link(CLIFF2); SETS['shaft'].append(CLIFF2); tell('cliff copy of %s'%_c.name)
    SHOTS[:]=[]; SS=4.0; Y0=14.0; XE=-37.0; TI=72; RUNS=Walk([(-1.0,(XE-10*SS*(TO/30+1),Y0,CZ)),(TO/30,(XE,Y0,CZ))],'jog',k=SS,soft=0.0)
    def rs(f): p,l,y=RUNS.at(f/30); p=dict(p); p['T']=slerp(p['T'],I3,.35); p['H']=slerp(p['H'],I3,.45); p=head(p,-40,0,0,.8); p['aR']=slerp(p['aR'],limb((-.42,-.05,-1),-1),.62); return p,l,y
    tell('side run: hurry %.2f'%RUNS.hurry); K.k=SS; _p,_l,_y=rs(TO); K.solve(_p,_l,_y); HS0=hipof(K).copy(); K.k=1.0; TA=(TI-TO)/30; VS=36.0; GS=2*(HS0[2]-4+VS*TA)/TA**2; XV=30.0
    def hs(f):
        if f<=TO: return None
        t=(f-TO)/30
        if f<=TI: return A([HS0[0]+XV*t,Y0,HS0[2]+VS*t-.5*GS*t*t])
        a=hs(TI); vz=VS-GS*TA; u=(f-TI)/30; return a+A([XV*.16*(1-math.exp(-u/.16)),0,(vz+13)*.36*(1-math.exp(-u/.36))-13*u])
    DP=rx(-.10)@ry(2.62)@rz(.35)
    def turned(f): q=rz(math.pi/2-.45*ramp(f,TO,TO+14))@rx(2.75*ramp(f,TO+16,TI-1)); return slerp(q,face_dir(f),ramp(f,TI-6,TI+22))
    def spose(f):
        p,_,_=rs(min(f,TO)); p=mix(p,LEAPS,ramp(f,TO-4,TO+8)); p=mix(p,FLY,ramp(f,TO+7,TO+18)); p=mix(p,DIVE,ramp(f,TI-15,TI+2)); q=stroke(f,.30); q=head(q,(-10+8*math.sin(f*.05))*ramp(f,TI+19,C3-1),-20); return mix(p,q,ramp(f,TI+7,TI+17))
    LEAPS=head(LEAP,-38,-4); FLY=arm(arm(lean(rest(),-8),'L',(.95,-.20,.45)),'R',(.92,-.15,.05)); FLY['lL']=_limb(-.30,.22); FLY['lR']=_limb(.25,-.22); FLY=head(FLY,-34,-14)
    def at_(f): return hs(f) if f>TO else rs(f)[1]+A([0,0,HIPZ*SS])
    def dusk(u):                                                                   # from the light of day to the light under water, a little at a time
        g=lambda:(_mx.inputs[0].default_value,WB.inputs[1].default_value,SUNO.data.energy,tuple(SUNO.data.color),SUNO.data.angle,SUNO.rotation_euler.to_quaternion())
        if u<=0: return
        a=g(); deep(1.0); b=g(); L=lambda i:a[i]*(1-u)+b[i]*u; _mx.inputs[0].default_value=L(0); WB.inputs[1].default_value=L(1); SUNO.data.energy=L(2); SUNO.data.color=[x*(1-u)+y*u for x,y in zip(a[3],b[3])]; SUNO.data.angle=L(4); SUNO.rotation_euler=a[5].slerp(b[5],u).to_euler()
    @shot(-1,C3)
    class Side:
        def act(s,f):
            sets('cut'); day(1.35,5.2,(.35,-.75,.62)); waves(f); under=ramp(f,TI+7,C3-1); dusk(under); waves(f,330/math.sqrt(max(under,1e-9)))
            if f<=TO: p,l,y=rs(f); p=mix(p,LEAPS,ramp(f,TO-4,TO+8)); K.k=SS; act(K,l,y,p); h=hipof(K)
            else: h=hs(f); whole(K,spose(f),h,turned(f),SS)
            K.setface('bigHappy__' if f<TO-3 else 'laugh__' if f<TO+3 else 'scream__' if f<TI else 'nervous__'); e=s.cam(f)[0]; keylight(h+A([18,-60,26]),h,90000,'#fff0dc',26)
            t=(f-(TI-2))/30; W_=[]; x0=hs(TI)[0]
            for o,vx,vy,vz,r,d in DROPS:
                tt=t-d/30; z=vz*.8*tt-110*tt*tt; on=tt>0 and z>-1; o.hide_render=not on
                if on: o.location=(x0+vx*.7*tt,12+vy*.6*tt,z); o.scale=(r*.9*(1-.35*min(1,tt*1.4)),)*3
            g=f-(TI-1)
            if 0<=g<44:
                u=g/44
                if g<26: v=g/26; hh=4+24*math.sin(math.pi*min(1,v*.75+.12)); W_+=[dict(kind='puff',c=(x0,12,hh*.42),r=(8+11*v,8,hh*.62),lo=(x0-30,1,0),hi=(x0+30,23,40),t=f/30,move=(0,0,-1.4),scale=8,amount=(1-v)**.8,soft=1.5,rag=3.4,k=.30,steps=30,lit=(1.0,1.02,1.04),shade=(.60,.72,.80))]
                W_+=[dict(kind='puff',c=(h[0]-3,13,h[2]*.5),r=(6+7*u,8,max(5,-h[2]*.62)),lo=(x0-30,5,-110),hi=(x0+34,24,-.4),t=f/30,move=(0,0,-.9),scale=6,amount=.85*(1-u)*(1-ramp(f,TI+10,C3)),soft=1.3,rag=3.6,k=.16,steps=34,lit=(.62,.95,1.0),shade=(.10,.42,.55))]
            return dict(focus=100,vols=W_,haze=dict(AIRH,d=4000,sea=dict(SEAS,y=-38.*under)))
        def cam(s,f):
            h=at_(f); yw=keyf(f,[(-2,[30]),(TO,[27]),(TI,[14]),(C3,[6])])[0]*D2; el=keyf(f,[(-2,[15]),(TO,[15]),(TO+22,[10]),(TI,[6]),(C3,[5])])[0]*D2; ds=keyf(f,[(-2,[88]),(TO-4,[96]),(TO+22,[232]),(TI+2,[150]),(C3,[93])])[0]; off=keyf(f,[(-2,[13,0,-4]),(TO-4,[11,0,-5]),(TO+22,[4,0,-46]),(TI,[3,0,-14]),(C3,[.6,0,-5.5])])
            sm=np.mean([at_(f+d) for d in range(-5,6)],0); t=lerp(h,sm,.8)+off; e=t+ds*A([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)]); q=hit(f,TI,.010,5); return e,rot_(e,t,q*math.sin(f*1.7)),math.radians(40)
    # ---- the end that is the start again: out of the sea with the bag, over the edge, into the bin with it, and he runs
    exec(compile(open(HERE+'/scenes/deep_things.py',encoding='utf-8').read(),'deep_things','exec')); K.extra[:]=[e_ for e_ in K.extra if e_[1] not in K.tor[:2]]; [setattr(o,'hide_render',True) for o in K.tor[:3]]; HIDE.append(lambda f:[setattr(q[0],'hide_render',True) for q in SNOW]); BAG=Bag(); HIDE.append(lambda f:BAG.show(False))
    E1,E2,E3=1316,1337,1359; BIN=A([-57.0,29.0,CZ-.4]); b=B(); BM_=mat('bin','#2f6b4a',.42,Metallic=.2,Coat_Weight=.4)[0]; BD_=mat('bin2','#1d2422',.5)[0]; b.cone(tuple(BIN),4.6,13,BM_,28,r2=5.6); b.cone(tuple(BIN+A([0,0,12.4])),6.1,1.5,BM_,28,r2=6.1); b.cone(tuple(BIN+A([0,0,13.5])),5.2,.5,BD_,28,r2=5.2); [b.cone(tuple(BIN+A([0,0,z])),r_,.8,BM_,28,r2=r_) for z,r_ in((4,5.15),(8.6,5.5))]; b.cone(tuple(BIN+A([0,0,-1.2])),5.0,1.8,BD_,28,r2=5.0); SETS['cut'].append(mk(b,'bin'))
    from scipy.interpolate import PchipInterpolator as PI
    _hx=PI([1312,1317,1322,1326,1330,1334,1339],[-3,-3,-6,-19,-42,-58,-66]); _hz=PI([1308,1316,1319,1325,1329,1334,1339],[-96,-30,8,118,142,CZ+HIPZ*SS,CZ+HIPZ*SS]); hu=lambda f:np.mean([A([float(_hx(f+d)),Y0,float(_hz(f+d))]) for d in(-2,-1,0,1,2)],0)
    UPB=arm(arm(lean(rest(),-4),'L',(.40,-.10,1)),'R',(.75,-.15,-1)); UPB['lL']=_limb(.05,.06); UPB['lR']=_limb(-.12,-.06); OVER=arm(arm(lean(rest(),4),'L',(.75,-.30,.85)),'R',(1,-.2,.25)); OVER['lL']=_limb(.55,.12); OVER['lR']=_limb(-.25,-.12)
    movers=lambda:[o for L in K.parts.values() for o in L]+[BAG.o]+[q[0] for q in BAG.h]
    def splash(f,f0,x0,k=1.0):
        t=(f-f0)/30
        for o,vx,vy,vz,r,d in DROPS:
            tt=t-d/30*.4; z=vz*k*tt-110*tt*tt; on=tt>0 and z>-1; o.hide_render=not on
            if on: o.location=(x0+vx*.7*tt,12+vy*.6*tt,z); o.scale=(r*.9*(1-.35*min(1,tt*1.4)),)*3
        g=f-f0
        if not 0<=g<30: return []
        v=g/30; hh=4+30*math.sin(math.pi*min(1,v*.75+.12)); return [dict(kind='puff',c=(x0,12,hh*.42),r=(7+10*v,8,hh*.62),lo=(x0-30,1,0),hi=(x0+30,23,44),t=f/30,move=(0,0,-1.4),scale=8,amount=(1-v)**.8,soft=1.5,rag=3.4,k=.30,steps=30,lit=(1.0,1.02,1.04),shade=(.60,.72,.80))]
    SEAH=lambda:dict(AIRH,d=4000,sea=SEAS)
    @shot(E1,E2)
    class Out:
        def act(s,f):
            sets('cut'); day(1.35,5.2,(.35,-.75,.62)); waves(f); h=hu(f); g=ramp(f,1323,1331); r=ramp(f,1327,1337); k_=.30*math.sin(f*.8)*(1-g); p=mix(UPB,OVER,g); p['lL']=p['lL']@_limb(k_,0); p['lR']=p['lR']@_limb(-k_,0); p=mix(p,lean(arm(arm(rest(),'L',(.8,-.3,.3)),'R',(.9,-.2,-.3)),16),r); p['lL']=p['lL']@_limb(.25*r,.06*r); p['lR']=p['lR']@_limb(-.15*r,-.06*r); p=head(p,14*g,-14*(1-g)); whole(K,p,h-A([0,0,.35*SS*r]),rz(.18-.75*g)@rx(-.10*(1-g)+.10*g),SS); K.setface('bigHappy__'); keylight(h+A([18,-60,26]),h,90000,'#fff0dc',26); hb=(K.J['armL']@A([.5,0,-2.05,1]))[:3]; v=hu(f+.5)-hu(f-.5); BAG.pose(f*2,hb,slerp(rz(.4),rz(.4)@ry(-.7),g*(1-r)),4.4,full=.5,sq=.85)
            return dict(focus=100,vols=splash(f,1318,-4),haze=SEAH(),move=(movers(),v))
        def cam(s,f): h=hu(f); sm=np.mean([hu(f+d) for d in range(-4,5)],0); g=ramp(f,E1,E2); yw=lerp(.12,.40,g); el=lerp(.02,.22,g); t=lerp(h,sm,.7)+lerp((3,0,10),(6,0,-6),g); ds=lerp(150,140,g); e=t+ds*A([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)]); return e,rot_(e,t),math.radians(40)
    TOSS=1346
    @shot(E2,E3)
    class Again:                                                                   # the very same run and the very same camera as the first picture
        def act(s,f):
            q=f-E3; sets('cut'); day(1.35,5.2,(.35,-.75,.62)); waves(q); p,l,y=rs(q); hold=1-ramp(f,TOSS-1,TOSS+9); th=ramp(f,TOSS-7,TOSS-2)-ramp(f,TOSS-1,TOSS+3); p=arm(p,'L',(.85,-.25+.5*th,-.35),hold*.85); p=arm(p,'L',(.75,-.95,.30),.9*(ramp(f,TOSS-5,TOSS+3)-ramp(f,TOSS+3,TOSS+13))); K.k=SS; act(K,l,y,p); K.setface('bigHappy__'); h=hipof(K); keylight(h+A([18,-60,26]),h,90000,'#fff0dc',26); hb=(K.J['armL']@A([.5,0,-2.05,1]))[:3]
            if f<TOSS: BAG.pose(f*2,hb,rz(y)@rx(-.45),4.4,full=.45,sq=.85); s.last=(f,hb)
            else:
                pp,ll,yy=rs(TOSS-E3); a=s.tossfrom(); t_=f-TOSS; z0=a[2]-BIN[2]; g9=((30-z0)/7-(10.5-z0)/12)/5; v9=(30-z0)/7+7*g9; u=float(PI([0,4,8,10],[0,.56,.98,1])(min(t_,10))); P=lerp(a,BIN,u); P[2]=a[2]+v9*t_-g9*t_*t_; g_=ease(clamp(t_/7))   # a lob: high over the rim, then straight down into the bin
                BAG.pose(TOSS*2,P,slerp(rz(yy)@rx(-.45),rz(.5),g_),4.4,full=.45,sq=.85)
            return dict(focus=100,vols=[],haze=SEAH())
        def tossfrom(s):
            if not hasattr(s,'ta'): J_,M_=K.J,K.M; f=TOSS; p,l,y=rs(f-E3); p=arm(p,'L',(.85,-.25,-.35),.85); p=arm(p,'L',(.75,-.95,.30),.9*ramp(f,TOSS-5,TOSS+3)); K.k=SS; K.solve(p,l,y); s.ta=(K.J['armL']@A([.5,0,-2.05,1]))[:3]; K.J,K.M=J_,M_
            return s.ta
        def cam(s,f): return [q for q in SHOTS if q.a==-1][0].cam(f-E3)
# ==== swimming down
S0=C3-6
def way(f): d=surge(f,.30)-surge(S0,.30); return A([HC[0]+1.6-1.0*ramp(f,S0,175),HC[1]+.4*math.sin(f*.03),-15-.335*d])       # his hips: always down, faster after every pull
def face_dir(f): return rx(-.10+.05*math.sin(f*.09))@ry(2.60+.10*math.sin(f*.05+1)-.12*ramp(f,165,200))@rz(.50-.12*math.sin(f*.07))
DVP=A([HC[0]-3.4,HC[1]+3.6,-39.5])
def diver(f):
    """comes up from the deep, sees Klerk go past, stops, shakes his head, points up and turns around"""
    t=f/30; u=ramp(f,104,138); up=ramp(f,166,176); z=lerp([-6.5],[0],u)[0]+.35*math.sin(t*2.2)+ .5*max(0,f-164)**2/(max(0,f-164)+26)*.62; k=.30*math.sin(f*.42)*(1-.45*ramp(f,130,142)+.45*up)
    p=lean(rest(),6); p=arm(arm(p,'L',(.55,-.75,-.25+.10*math.sin(t*3))),'R',(.55,-.75,-.30+.10*math.sin(t*3+1))); q=arm(p,'R',(.32,-.30,1.0+.0*t)); q=lean(q,-3); p=mix(p,q,ramp(f,140,150)-.35*(ramp(f,176,190))); w=DVP+A([-1.2*up*0,0,z]); p['lL']=_limb(k+.12,.05); p['lR']=_limb(-k+.12,-.05); yw=.75-.45*ramp(f,118,132); h=way(f); p=lookat(p,w-A([0,0,HIPZ]),yw,h+A([0,0,-1.5]),.9*ramp(f,112,124)*(1-ramp(f,160,170))); s_=12*math.sin((f-146)*.50)*(ramp(f,144,149)-ramp(f,162,167)); p=head(p,0,0) if False else p; p=dict(p); p['H']=p['H']@rz(s_*D2)
    whole(DV,p,w,rz(yw)@rx(.14*math.sin(t*1.3)-.10*up)); DV.setface('worried__'); hose(DV); return w
def seaD(f):                                                                       # starts as the sea he fell into, ends as the sea at the sign (deep_mid, class Sign)
    u=ramp(f,C3+4,C4); d0,d1=-way(C3)[2],-way(C4)[2]; a0=math.log(1.25)-0; dz=lerp([28.],[34.],u)[0]; T0=A([.09,1.25,1.7]); T1=A([.05,.70,1.12])*math.exp((d1-SIGND)/34.); return dict(top=tuple(np.exp(np.log(T0)*(1-u)+np.log(T1)*u)),deep=tuple(lerp((.0,.004,.014),(.0,.003,.012),u)),dz=dz,ds=120-25*u,rays=1.8-.2*u,rw=22,rz=90,dim=.15,k=(.010,.0025,.001))
SIGND=G.get('signd',30.0)
@shot(C3,C4)
class Down:                                                                        # "At 40 meters, normal divers turn around. I kept swimming."
    def act(s,f):
        sets('shaft'); deep(1-.25*ramp(f,C3,C4)); waves(f,46.,SS); h=way(f); CLIFF2.scale=(1/SS,)*3; CLIFF2.location=tuple(way(C3)-hs(C3)/SS-A([.012*(f-C3)**2+.03*(f-C3),0,0])); CLIFF2.hide_render=f>C3+34; p=stroke(f,.30); p=head(p,-10+8*math.sin(f*.05)-20*(ramp(f,122,136)-ramp(f,150,164)),-20); whole(K,p,h,face_dir(f)); K.setface('nervous__b' if blink(f/30,3) else 'nervous__'+('r' if 124<f<156 else 'd' if f>172 else ''))
        w=diver(f); e=s.cam(f)[0]; keylight(e+A([-4,1.5,4]),h+A([0,0,-1.5]),2600*(1-.15*ramp(f,C3,C4)),'#f2fdff',4); keylight(w+A([-4,-9,5]),w,5200,'#d9f6ff',4,KEY2)
        BK.pose(f,lambda f0:way(f0)+face_dir(f0)@A([0,-.7,2.4]),lambda f0:f0>S0 and (f0%46)<15); BD.pose(f,lambda f0:DVP+A([.2,-.9,2.6+(0 if f0<164 else .5*(f0-164)**2/(f0-138)*.62)]),lambda f0:(f0%40)<13)
        FISH.pose(f,HC.tolist()+[-33] if False else (HC[0]+15-.16*(f-C3),HC[1]+15,-31+.02*(f-C3)),-math.pi/2+.1)
        return dict(focus=12,haze=dict(AIRH,d=1e6,sea=seaD(f)))
    def cam(s,f):
        h=way(f); g=ramp(f,166,C4); o=lerp(lerp((1.2,-13.2,-2.6),(.4,-13.4,-1.4),ramp(f,C3,140)),(1.0,-8.6,-2.7),g); t=lerp(lerp((.3,0,-.6),(-.25,0,-.2),ramp(f,C3,130)),(.5,0,-1.7),g); b_=way(f-3)*.5+way(f+3)*.5; e=b_+o; e[2]+=lerp([5],[0],ramp(f,C3-8,C3+22))[0]*0; tt=b_+t; t_=f/30; e=e+A([noise1(t_,5),0,noise1(t_,8)])*.10; return e,rot_(e,tt,.02*noise1(t_,2)+.05*g),math.radians(62)
LABELS[:]=[]
if G.get('wall'):                                                                   # how much air there is between him and the rock while he falls
    from mathutils.bvhtree import BVHTree; T_=[BVHTree.FromPolygons([v.co[:] for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons]) for o in bpy.data.objects if o.name.split('.')[0] in('cliff','halfhole','cutface1','cutface-1','shelf')]; W_=[]
    for f in range(TO+3,C3):
        frame(f); X=np.concatenate([(K.J[j]@np.c_[np.array([v.co[:] for v in o.data.vertices])[::7],np.ones(len(o.data.vertices[:][::7]))].T).T[:,:3] for j,L in K.parts.items() for o in L]); X=X[::max(1,len(X)//300)]; W_.append((round(min(t.find_nearest(V(tuple(x)))[3] for t in T_ for x in X),1),f))
    tell('closest to the rock: '+str(sorted(W_)[:6])+' at each tenth '+str(W_[::10]))
if G.get('steps'): q_=[rs(f/4)[0].get('air',0) for f in range(-8,TO*4+1)]; tell('feet land at '+','.join('%.1f'%((i-8)/4) for i in range(1,len(q_)) if q_[i]==0 and q_[i-1]>0))
if G.get('labels'): labels(0,C4,G['labels'])
if G.get('check'): check(*G.get('range',(0,C4)))
