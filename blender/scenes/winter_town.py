# The town in the winter film: the rules, Mr. Pine, Grandpa, the string on the gate, and the ending. Pictures 240-1003, 1838-1878 and 2771-3190.
KP=(0.0,-197.0); G['frost']=(-900,-800); G.setdefault('exp',.55); G.setdefault('fur',9000); G['spot']=(0,-900,3); G['headtop']=1.42
# ==== world
src_=open(HERE+'/stills/winter_A.py',encoding='utf-8').read(); cut_=lambda a,b:src_[src_.index(a):src_.index(b)]
exec(compile(cut_('FAST=',"# leaves on the ground of our side"),'world','exec')); exec(compile(cut_('# ---- light: a hard','cam=bpy.data.cameras.new'),'light','exec'))
exec(compile(open(HERE+'/scenes/winter_lib.py',encoding='utf-8').read(),'lib','exec')); k0=gh(*KP)
exec(compile(part('# ---- Klerk: a mug','# ---- the town'),'mug','exec')); K.extra=[]; exec(compile(open(HERE+'/scenes/winter_cast.py',encoding='utf-8').read(),'cast','exec'))
HIDE+=[MUG,COC,STRAW,FROZEN,CAPH,CAPL,CAPR,LAN,LANL]+[c[0] for c in CLUMP]
SKYR=[n for n in sc.world.node_tree.nodes if n.bl_idname=='ShaderNodeValToRGB'][0]; SUNL=[o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='SUN'][0]; RID=sorted(range(3),key=lambda i:SKYR.color_ramp.elements[i].position); BG0=[n for n in sc.world.node_tree.nodes if n.bl_idname=='ShaderNodeBackground'][0]; BG1=[n for n in sc.world.node_tree.nodes if n.bl_idname=='ShaderNodeBackground'][1]
LIGHTS=dict(grey=dict(sky=[(.62,.68,.76),(.42,.50,.61),(.25,.32,.43)],e=3.4,c='#e4ecfa',a=6,d=(.50,.62,-.62),env=1.0,haze=(.60,.68,.79),hd=950,exp=.5,sat=1.04),
 dusk=dict(sky=[(.30,.36,.50),(.16,.22,.36),(.06,.09,.19)],e=1.1,c='#9fb6e6',a=6,d=(.50,.62,-.62),env=.42,haze=(.20,.27,.40),hd=520,exp=.62,sat=1.0),
 past=dict(sky=[(.70,.62,.58),(.48,.44,.48),(.24,.26,.34)],e=3.6,c='#ffd9b0',a=4,d=(.42,.66,-.52),env=1.15,haze=(.66,.58,.54),hd=900,exp=.88,sat=.84),
 past2=dict(sky=[(.70,.62,.58),(.48,.44,.48),(.24,.26,.34)],e=4.2,c='#ffd9b0',a=4,d=(-.45,-.66,-.52),env=1.15,haze=(.66,.58,.54),hd=900,exp=.80,sat=.84),
 gold=dict(sky=[(.95,.66,.42),(.40,.50,.66),(.09,.20,.42)],e=6.6,c='#ffcf96',a=1.2,d=(.46,.62,-.58),env=1.15,haze=(.82,.68,.56),hd=1500,exp=.55,sat=1.05))
CURL=[None]
def light(n):
    q=LIGHTS[n]
    if CURL[0]!=n:
        for i,j in enumerate(RID): SKYR.color_ramp.elements[j].color=(*q['sky'][i],1)
        SUNL.data.energy=q['e']; SUNL.data.color=srgb(q['c'])[:3]; SUNL.data.angle=q['a']*D2; SUNL.rotation_euler=V(q['d']).to_track_quat('-Z','Y').to_euler(); BG0.inputs[1].default_value=q['env']; CURL[0]=n
    return dict(haze=dict(c=q['haze'],d=q['hd'],h=160,skyk=.55),grade=dict(exp=q['exp'],sat=q['sat']),vols=[],focus=8)
protos(); GP_=grandpa(); PI=Person('pine',1.0,'PINE'); PEOPLE_+=[K,GP_,PI]; FZ=frostable(PI.obs); WI=Winter(4.2); SCF=Scarf(); SN=Snow(2600,(46,46,26)); SF=Snow(1500,(150,150,90),(.10,.26),8); HIDE+=[SN.o,SF.o]
hq=lambda f,o:o.__setattr__('hide_render',False)
def flk(f,c,eye,wind=(1.2,.4,-4.6),amount=.8,far=None):
    t=f/30; SN.set(c,A(wind)*t,wind,eye,amount=amount)
    if far is not None: SF.set(far,A(wind)*t*1.4,A(wind)*1.4,eye,near=22,amount=amount)
def fog(y,h=26,amount=1.0,**k): return dict(dict(kind='wall',y=y,h=h,len=120,z0=-1,lo=(-60,y-24,-3),hi=(60,min(y+90,120),h*1.9),t=NOW[0]/30,move=(0,.55,-.12),scale=15,amount=amount,k=.11,steps=40,lit=(1.05,1.08,1.12),shade=(.46,.54,.66),sd=5),**k)
def puff(f,f0,n,c,r,**k):                                                          # a small cloud of snow where something lands
    if not f0<=f<f0+n: return []
    u=(f-f0)/n; e=1-(1-u)**2.6; q=r*(.3+.9*e); return [dict(dict(kind='puff',c=(c[0],c[1],c[2]+q*.3),r=(q*1.25,q,q*.7),lo=(c[0]-q*1.3,c[1]-q,c[2]-.2),hi=(c[0]+q*1.3,c[1]+q,c[2]+q*1.2),t=f/30,move=(0,0,-.3),scale=max(.5,r*.55),amount=k.pop('amount',1)*(1-u**1.5),soft=1.6,rag=3.0,k=3.2/max(.5,r),steps=20,lit=(1.1,1.1,1.1),shade=(.5,.56,.66)),**k)]
# the crowd along the road
R.seed(12); BGC=[]
for sd in(-1,1):
    for row in range(4):
        y=-216+R.uniform(0,3)
        while y<-14: n=R.choice(NAMES); BGC.append(Copy(CP[n],(sd*(12+row*3.8+R.uniform(-1.2,1.2)),y,0),-sd*(.9+R.uniform(-.4,.4)),kid(n,R.uniform(.92,1.08)),len(BGC))); y+=R.uniform(3.0,6.5)
CROWD+=BGC
def people(f,y0,y1,mode,tgt=(0,0,20),rows=30.0,skip=None,t0=0):
    for q in BGC:
        x,y,_=q.loc
        if not(y0<=y<=y1 and abs(x)<rows) or (skip and skip(x,y)): q.show(False); continue
        s_=math.sin(f/30*1.8+q.ph); z=gh(x,y); p=lean(rest(),1.5+s_*1.2,s_*1.5); d=0; up=0; yw=math.atan2(tgt[0]-x,-(tgt[1]-y))
        if mode=='worry': p=arm(arm(p,'L',(-.15,-.75,.15+.08*s_)),'R',(-.15,-.75,.15-.08*s_)); p=lean(p,-5)
        if mode=='cry': g=math.sin(f*.75+q.ph); p=arm(arm(lean(p,13+3*g),'L',(-.35,-.55,.85)),'R',(-.35,-.55,.85)); up=.05*abs(g)
        if mode=='cheer': g=abs(math.sin(f/30*6.2+q.ph)); p=arm(arm(p,'L',(.42,-.2,1)),'R',(.42,-.25,1)); up=.75*g*clamp((f-t0-q.rz*8)/6); p=lean(p,-6)
        if mode=='lean': p=lean(p,-11); p=arm(arm(p,'L',(.3,-.6,.2)),'R',(.3,-.6,.2))
        p=lookat(p,(x,y,z),yw,tgt,1 if mode!='cry' else .3); q.pose(p,(0,0,0),yw-q.yaw,up)
def holdmug(f,cocoa=False,tip=0.0):
    H=K.hand('R'); yw=math.atan2(K.M[1,0],K.M[0,0]); fw=rz(yw)@A([0,-1.,0]); c=H+fw*.30+A([0,0,-.52]); pv=fr_(I3,(0,0,.46)); T=fr_(rz(yw+.25),c)@pv@fr_(ry(-tip),(0,0,0))@np.linalg.inv(pv)@np.diag([MS,MS,MS,1.]); place4(MUG,T); place4(COC,T@fr_(I3,(0,0,.74)),cocoa); place4(FROZEN,T,not cocoa); place4(STRAW,T@fr_(ry(.32)@rx(-.12),(.02,.03,.35))@np.diag([1,1,.72,1.])); return H
def caps(head_=False): K.extra=[[ 'armL',CAPL,ex(.5,0,0)],['armR',CAPR,ex(-.5,0,0)]]+([['head',CAPH,ex(0,.05,HEADTOP)]] if head_ else [])
bare=lambda:setattr(K,'extra',[])
# ================================================================ nobody who walks him home ever comes back
WL=[Copy(CP[n],(x,y,0),math.pi,kid(n),900+i) for i,(n,x,y) in enumerate((('may1',1.2,-6),('woman1',-1.4,-13),('dad',1.0,-20),('man1',-1.2,-27),('mom',.3,-35)))]; CROWD+=WL; WLL=[put(LANM2,(0,0,0))[0] for _ in WL]; HIDE+=WLL
@shot(240,302)
class S1:
    def act(s,f):
        r=light('grey'); y=float(keyf(f,[(240,16),(256,2),(300,-37)],'l')); people(f,-90,-14,'worry',(0,-10,8)); st=ramp(f,268,274)
        faces({'*':'worried__','mom':'worried__' if f<276 else 'hollowShock__'})
        for i,(q,o) in enumerate(zip(WL,WLL)):
            p,_,_=walkloop('walk',f/30*1.12+i*.37); last=i==4; w=1-st if last else 1; p=mix(breath(f,i),p,w); p=arm(p,'R',(.12,-.80,-.25)); 
            if last: p=lookat(p,(0,-35,gh(0,-35)),math.pi+.9*st,(1.5,-70,gh(0,-60)+5),st)
            d=4.6*(min(f,271)-240)/30 if last else 4.6*(f-240)/30; q.pose(p,(0,d,0),.9*st if last else 0); M=fr_(rz(q.yaw)@rx(.12*math.sin(f*.21+i)),q.hand('R')); place4(o,M,q.at[1]<y+3)
            if q.at[1]>y+16: q.show(False)
        SF.set((0,-10,40),A([1,-9,-7.])*f/30,(1,-9,-7),(0,-70,9),near=30); r['vols']=[fog(y,30)]; r['focus']=26; return r
    def cam(s,f): return ck(f,[(240,(9,-86,23),(0,8,64),60),(262,(5,-71,8.5),(0,0,24),56),(302,(2.4,-52.5,5.6),(.2,-28,7.6),50)])
def walkloop(name,t): P,D,sec=gait(name); u=(t/sec)%1; i=int(u*96); return mix(P[i%96],P[(i+1)%96],u*96-i),D,sec
# ================================================================ three rules, three boards
BRD=[mk_ for mk_ in (put(board(k),(0,0,0))[0] for k in range(3))]; b=B(); b.box((0,0,4.2),(.42,.42,9.4),TIMB); b.box((0,0,8.95),(.62,.62,.22),TIMB); b.blob((0,0,9.12),(.36,.36,.20),SNOWM,3,.3); POST=mk(b,'post'); HIDE+=BRD+[POST]; PXY=(2.15,-195.4); BZ=(7.35,5.2,3.05); BT=(311,317,323)
def boards(f,T=BT): 
    place4(POST,fr_(I3,(*PXY,k0-.2)))
    for i,(o,t0) in enumerate(zip(BRD,T)):
        u=clamp((f-t0+7)/7); g=f-t0; w=math.exp(-g/5)*math.sin(g*1.3)*.10 if g>0 else 0; sx=1 if i%2==0 else -1; e=1-u**2.2; place4(o,fr_(ry(sx*(1.6*e)+w+(.03,-.04,.02)[i])@rz(.4*e),(PXY[0]+sx*7*e,PXY[1]-.36-4*e,k0+BZ[i]+5*e)),f>=t0-7)
@shot(302,344)
class S2:
    def act(s,f):
        r=light('grey'); caps(); g=max([0]+[math.exp(-(f-t0)/4) for t0 in BT if f>=t0]); j=sum(f>=t0 for t0 in BT); p=breath(f); p=arm(p,'R',(.04,-.93,-.22)); p=lean(p,-3*g); L_=(-1.05,-196.6,gh(-1.05,-196.6)); eye=(PXY[0],PXY[1],k0+BZ[max(0,min(2,j-1))]); w=ramp(f,305,310)*(1-ramp(f,329,335)); p=lookat(p,L_,.05,eye,w*.8,lim=50); act(K,L_,.05,p,say(f,'deadpan') if f>=329 else 'mouthSmall__r' if f>=309 else say(f,'deadpan'),.10*g); holdmug(f); boards(f); people(f,-185,-120,'worry',(0,-190,9)); faces('worried__')
        r['vols']=sum([puff(f,t0,14,(PXY[0],PXY[1]-.5,k0+BZ[i]),1.5) for i,t0 in enumerate(BT)],[]); flk(f,(0,-196,8),(1,-208,k0+5)); return r
    def cam(s,f): return ck(f,[(302,(1.2,-212.6,k0+5.4),(.35,-196,k0+5.3),50),(344,(.7,-210.2,k0+5.0),(.45,-196,k0+5.2),50)],shake=sum(hit(f,t0,.011,4) for t0 in BT))
# ================================================================ never touch him
b=B(); ring(b,(0,0,.55),1.02,.16,IRON,'z',22); ring(b,(0,0,2.1),1.02,.16,IRON,'z',22); [b.box((math.cos(a)*.93*1,math.sin(a)*.93,1.32),(.16,.30,2.64),TIMB,(0,0,a)) for a in [i*2*math.pi/20 for i in range(20)]]; b.cone((0,0,2.40),.92,.06,TIML,20,r2=.92); BARR=mk(b,'barrel'); PUM=mat('pumpkin','#e8741c',.45)[0]; STEM=mat('stem','#5a6b2c',.7)[0]; PSEG=[]
for i in range(8):
    b=B(); a=(i+.5)*math.pi/4; vs=[]; n,m_=9,7
    for q in range(n):
        for w in range(m_): th=math.pi*q/(n-1); ph=(w/(m_-1)-.5)*math.pi/4; r_=1.02*(1-.10*(abs(ph)/(math.pi/8))**2.2)*(1-.12*math.cos(th)**8); vs.append((math.sin(th)*math.cos(a+ph)*r_,math.sin(th)*math.sin(a+ph)*r_,math.cos(th)*.78*r_))
    fs=[[q*m_+w,(q+1)*m_+w,(q+1)*m_+w+1,q*m_+w+1] for q in range(n-1) for w in range(m_-1)]; o=len(vs); vs.append((0,0,0)); fs+=[[o,(q+1)*m_,q*m_] for q in range(n-1)]+[[o,q*m_+m_-1,(q+1)*m_+m_-1] for q in range(n-1)]; b.add(vs,fs,PUM); PSEG.append((mk(b,'pseg%d'%i),a))
b=B(); b.cone((0,0,.70),.16,.42,STEM,8,r2=.10,ax=mu.Matrix.Rotation(.3,4,'Y')); STM=mk(b,'stem'); PZ=frostable([o for o,_ in PSEG]+[STM]); BF=frostable([BARR]); HIDE+=[BARR,STM]+[o for o,_ in PSEG]
FACEDN=lambda dx=0:GPOSE((1.0,-7.6,8.6),(-.4,-10.2,7.3))
def fingerdown(f,tip,loc,yaw,look,k=4.2,soft=0,side='L',sh=(1.0,-6.6,9.2),hd=(-1.2,-9.0,8.4),**kw):                     # Winter leans down and one fingertip comes to a place in the world
    tip=A(tip); m=1 if side=='L' else -1; Q=lambda x,y,z:rz(yaw)@A([x*m,y,z]); return WI.pose(f,GPOSE(sh,hd),loc,yaw,look,k,soft,tips=tip,side=side,worldhand={side:dict(w=tip+Q(4.5,8,9),z=nrm(Q(-.40,-.42,-.82)),y=Q(-.30,-.75,.55),curl='point',el=tip+Q(16,34,16),size=.8)},**kw)
def facepose(head,yaw,back=9.0,up=1.7,L_=None,R_=None,k=4.2,**kw):                  # his face exactly at a place; the body stands behind it. Returns pose and place
    head=A(head); fw=rz(yaw)@A([0,-1.,0]); loc=head-fw*back*k; loc[2]=gh(loc[0],loc[1]); h=(head[2]-loc[2])/k; return GPOSE((.3,-back+4.2,h+up),(0,-back,h),L_,R_,**kw),loc
@shot(344,372)
class S3:
    P0=(1.7,-196.2)
    def act(s,f):
        r=light('grey'); caps(); x,y=s.P0; z=gh(x,y); hitf=356; u=(f-364)/30; c=(x,y,z+2.46+.72); PZ(z+2.2+3.2*ramp(f,hitf,hitf+6) if f>=hitf else -99); BF(z-.5+3.6*ramp(f,hitf+3,hitf+11) if f>=hitf+3 else -99); place4(BARR,fr_(I3,(x,y,z)))
        for i,(o,a) in enumerate(PSEG):
            if u<=0: place4(o,fr_(I3,c)); continue
            v=(2.2+1.0*(i*.37%1)); zz=c[2]+(2.0+2*(i*.61%1))*u-14*u*u; place4(o,fr_(axang(nrm(A([-math.sin(a),math.cos(a),.3])),u*(4+i%3)),(c[0]+math.cos(a)*v*u,c[1]+math.sin(a)*v*u,max(z+.35,zz))))
        place4(STM,fr_(ry(max(0,u)*5),(c[0],c[1],c[2]+max(0,3*u-14*u*u))))
        tip=keyf(f,[(344,(x+2.6,y+1.5,z+8.5)),(hitf,(x+.05,y-.05,z+4.06)),(361,(x+.05,y-.05,z+4.02)),(372,(x+1.5,y+1.2,z+6.2))]); fingerdown(f,tip,(10,-142,g_(10,-142)),0,(x,y-3,z+4)); 
        L_=(-1.75,-196.2,gh(-1.75,-196.2)); back=ramp(f,353,360); p=breath(f); q=arm(lean(p,9),'L',(-.10,-.95,-.12)); p=mix(q,arm(arm(lean(p,-12),'L',(.25,-.5,.35)),'R',(.35,-.4,.2)),back); p=lookat(p,L_,.55,(x,y,z+4.2)); act(K,(L_[0]-.7*back,L_[1]-.2*back,L_[2]),.55,p,'worried__l' if f<hitf else 'shock__l',.25*punch(f,hitf,8)); people(f,-188,-120,'lean',(x,y,z+5)); faces('worried__' if f<hitf else 'shock__'); flk(f,(0,-196,8),(0,-205,k0+5)); r['vols']=puff(f,hitf,8,(x,y,z+4.0),.55)+puff(f,364,16,(x,y,z+2.6),1.3,amount=.7); return r
    def cam(s,f): return ck(f,[(344,(.9,-210.2,k0+6.4),(.05,-196,k0+4.9),50),(372,(.5,-207.6,k0+4.8),(.15,-196,k0+4.3),50)],shake=hit(f,356,.008,4)+hit(f,364,.010,4))
g_=lambda x,y:gh(x,y)
# ================================================================ never talk to him
ICEB=mat('iceb','#d8ecff',.12,Transmission_Weight=.35,IOR=1.31)[0]; b=B(); b.box((0,0,0),(2.1,.42,1.15),ICEB); b.box((-.62,0,-.62),(.36,.36,.62),ICEB,(0,.55,0)); [b.box((x,-.24,.02),(.26,.12,.26),BLK) for x in(-.55,0,.55)]; [b.cone((x,0,-.55),.07,-R.uniform(.25,.6),ICE,6,r2=.01) for x in(-.1,.15,.45,.75,.92)]; b.blob((0,0,.60),(.95,.24,.12),SNOWM,3,.35); BUB=mk(b,'bubble'); HIDE.append(BUB); R.seed(4); b=B(); b.box((0,0,0),(.5,.34,.42),ICEB,(.4,.3,0)); SHM=b.obj('icebit'); SHR=[(put(SHM,(0,0,0))[0],R.uniform(0,6.28),R.uniform(1.5,4.5),R.uniform(1.5,5),R.uniform(.35,1.1)) for _ in range(16)]; HIDE+=[q[0] for q in SHR]
TB=Copy(CP['tobias'],(-.05,-196.3,0),0,1.0,77); CROWD.append(TB)
@shot(372,403)
class S4:
    def act(s,f):
        r=light('grey'); caps(); q=TB; L1=(-.05,-196.3,gh(-.05,-196.3)); sh=ramp(f,374,379)*(1-ramp(f,390,393)); p=breath(f,3); p=arm(arm(lean(p,-7*sh),'L',(.45,-.35,-.75),sh),'R',(.45,-.35,-.75),sh); p=lookat(lookat(p,L1,.62,(9,-212,k0+13),1),L1,.62,(2.6,-198,k0+1.5),ramp(f,386,395)); CP['tobias'].setface('shock__' if f>=390 else 'angryTalk_bigD_' if f>=376 else 'angryTalk_o_'); q.pose(p,(0,0,0),.62)
        c0=A([L1[0]+.75,L1[1]-.8,L1[2]+4.7]); g=ramp(f,376,384); c=A([L1[0]+2.15,L1[1]-1.2,L1[2]+5.9]); u=(f-383)/30; z=c[2]-26*u*u if u>0 else c[2]; land=z<=L1[2]+.75; place4(BUB,fr_(rz(.25)@ry(.10*math.sin(f*.8)*(u>0)),lerp(c0,A([c[0],c[1],max(z,L1[2]+.7)]),g if u<0 else 1))@np.diag([max(.05,g)]*3+[1.]),not land and g>.03)
        tl=383+30*math.sqrt((c[2]-L1[2]-.75)/26); v=(f-tl)/30
        for o,a,sp,vz,s_ in SHR:
            place4(o,fr_(axang(nrm(A([math.cos(a),math.sin(a),.4])),v*9),(c[0]+math.cos(a)*sp*v,c[1]+math.sin(a)*sp*v,max(L1[2]+.15,L1[2]+.6+vz*v-14*v*v)))@np.diag([s_]*3+[1.]),v>0)
        L_=(-2.35,-196.0,gh(-2.35,-196.0)); w=ramp(f,379,384); p=lean(breath(f),4*w-6*ramp(f,int(tl),int(tl)+4),0); p=lookat(lookat(p,L_,.4,(c[0],c[1],max(z,L1[2])),1),L_,.4,(.6,-206,k0+5),ramp(f,392,401)); act(K,L_,.4-.3*ramp(f,392,400),p,'worried__l' if f<389 else 'shock__d' if f<395 else 'deadpan__',.12*punch(f,int(tl),6)); people(f,-188,-120,'worry',(L1[0],L1[1],8)); faces({'*':'worried__' if f<390 else 'shock__','tobias':CP['tobias'].facekey}); flk(f,(0,-196,8),(0,-205,k0+5)); r['vols']=puff(f,int(tl),16,(c[0],c[1],L1[2]+.2),1.6); s.tl=tl; return r
    def cam(s,f): return ck(f,[(372,(-.2,-209.8,k0+4.2),(.3,-196,k0+5.0),50),(388,(.3,-209.4,k0+4.3),(.45,-196,k0+4.9),50),(403,(.4,-208.6,k0+3.9),(.3,-196,k0+4.1),50)],shake=hit(f,getattr(s,'tl',395),.009,4))
# ================================================================ and never let your lantern go out
@shot(403,454)
class S5:
    def act(s,f):
        r=light('dusk'); caps(); L_=(-1.0,-196.8,gh(-1,-196.8)); up=ramp(f,403,413); g=(ramp(f,428,433)-ramp(f,441,447)); fl=flick(f)*(1-.86*g*(.75+.25*math.sin(f*2.1))); p=breath(f); p=arm(p,'L',lerp((.1,-.55,-.8),(.30,-.92,.36),up)); p=lean(p,-4*g); p=lookat(p,L_,.05,(1.2,-199.0,k0+5.4),.65+.35*g); act(K,L_,.05,p,('nervous__' if g>.3 else say(f,'worried','l'))); H=K.hand('L'); sw=.10*math.sin(f*.24)+.22*g*math.sin(f*.8); lantern(tuple(grip(K,'L')),.05,(.05,sw),fl,900,(-.2,-1.1,0)); people(f,-186,-130,'lean',(0,-180,20)); faces('hollowShock__')
        near=ramp(f,412,440); hp=lerp((3.5,-168,k0+27),(2.2,-176.5,k0+15.0),near); ps,lc=facepose(hp,0,k=3.4); WI.pose(f,ps,lc,0,(.8,-200,k0+5.5),3.4,roll=.12*near); flk(f,(0,-196,8),(0,-206,k0+5),(-3*g-1,-6*g,-4.6)); return r
    def cam(s,f): return ck(f,[(403,(.2,-208.6,k0+3.4),(.15,-196,k0+6.6),56),(454,(.5,-206.4,k0+3.2),(.35,-196,k0+7.4),58)],shake=.0025*ramp(f,425,435))
# ================================================================ Mr. Pine
PX=(-3.0,-150.0); COATS=[put(coat_mesh(70+i,*c),(0,0,0))[0] for i,c in enumerate(COATC)]; HIDE+=COATS; b=B(); R.seed(6); [b.cone((math.cos(a)*r_,math.sin(a)*r_,0),.05+.03*R.random(),-R.uniform(.2,.7),ICE,6,r2=.005) for a,r_ in [(i*.52,.05) for i in range(3)]]; ICIC=b.obj('icic'); PIC=[put(ICIC,(0,0,0))[0] for _ in range(6)]; HIDE+=PIC
def pinepose(f): p=lean(rest(),7); p=arm(p,'R',(.02,-.98,.16)); p=arm(p,'L',(.98,-.10,.10)); return p
def pinefrozen(f,coats=8,level=99,face='shock__',extra=True):
    z=gh(*PX); L_=(PX[0],PX[1],z); FZ(z+level); act(PI,L_,.35,head(pinepose(f),0,-12),face); PI.setface(face)
    for i,o in enumerate(PIC): J=PI.J['armL' if i<3 else 'armR']; q=(J@A([(.5 if i<3 else -.5),0,-.5-.62*(i%3),1]))[:3]-A([0,0,.46]); place4(o,fr_(rz(i),q),extra and level>6)
    return z
def coat_on(i,arm_,at,sway=0.0,turn=0.0): J=PI.J['arm'+arm_]; q=(J@A([(.5 if arm_=='L' else -.5),0,-at,1]))[:3]+A([0,0,.50]); d=J[:3,:3]@A([0,0,-1.]); return fr_(rz(math.atan2(d[1],d[0])+math.pi/2+turn-(.62 if arm_=='L' else -.62))@rx(sway),q)
@shot(454,508)
class S6:
    def act(s,f):
        r=light('grey'); z=gh(*PX); L_=(PX[0],PX[1],z); t0=469; p=breath(f,2); p=mix(lean(p,-4),pinepose(f),ramp(f,456,467)); lvl=-99 if f<t0+1 else -.5+8.4*ramp(f,t0+1,t0+17); stiff=ramp(f,t0,t0+3); p=mix(p,pinepose(f),stiff); FZ(z+lvl); p=head(p,0,-12*ramp(f,456,464)); act(PI,L_,.35,p,'smug__' if f<462 else 'happyArcs_o_' if f<t0 else 'shock__',.12*punch(f,t0,6)); Hh=PI.hand('R')
        for i,o in enumerate(PIC): J=PI.J['armL' if i<3 else 'armR']; q=(J@A([(.5 if i<3 else -.5),0,-.5-.62*(i%3),1]))[:3]-A([0,0,.46]); g=ramp(f,t0+14+i,t0+20+i); place4(o,fr_(rz(i),q)@np.diag([1,1,max(.01,g),1.]),g>0)
        if f<t0: s.H=Hh
        q=arm(pinepose(f),'R',(.02,-.98,.16)); PI.solve(head(pinepose(f),0,-12),L_,.35); hp=PI.hand('R')+rz(.35)@A([0,-.18,0]); act(PI,L_,.35,p,None,.12*punch(f,t0,6))
        tip=keyf(f,[(454,hp+A([-1.0,-2.2,3.6])),(t0-3,hp+A([-.2,-.5,.6])),(t0,hp),(t0+4,hp),(t0+22,hp+A([-2.5,-4,9]))]); fingerdown(f,tip,(12,-204,g_(12,-204)),math.pi,(PX[0],PX[1],z+5)); people(f,-146,-110,'lean',(PX[0],PX[1],8)); faces('worried__' if f<t0 else 'scream__'); flk(f,(-3,-150,8),(0,-160,k0+5)); r['vols']=puff(f,t0,12,tuple(hp),.9)+puff(f,t0+14,16,(PX[0],PX[1],z+4.5),1.8); return r
    def cam(s,f): z=k0; return ck(f,[(454,(3.4,-162.2,z+5.0),(-2.6,-150.6,z+4.9),50),(476,(2.2,-162.0,z+4.6),(-2.7,-150.6,z+4.7),50),(508,(-1.0,-161.4,z+4.6),(-2.9,-150,z+4.1),50)],shake=hit(f,469,.008,4))
@shot(508,557)
class S7:
    def act(s,f):
        r=light('grey'); caps(); z=pinefrozen(f); L_=(PX[0]+4.6,PX[1]-1.3,gh(PX[0]+4.6,PX[1]-1.3)); 
        T_=[(-1,'L',1.75),(517,'L',1.15),(-1,'R',1.7),(524,'R',1.1),(-1,'L',.55),(532,'R',.5)]                                   # when a coat lands, on which arm, how far out
        thr=(517,); 
        for i,(t0,a_,at) in enumerate(T_):
            M=coat_on(i,a_,at,.05*math.sin(f*.12+i)); 
            if t0>0:
                u=clamp((f-t0+9)/9); e=1-u; g=f-t0; M=coat_on(i,a_,at,(.35*math.exp(-g/6)*math.sin(g*.55) if g>0 else -1.1*e)); src=A([PX[0]+(7 if a_=='L' else -7),PX[1]-4,z+4.2]); M=M.copy(); M[:3,3]=lerp(src,M[:3,3],u)+A([0,0,3.0*4*u*(1-u)*.5]); place4(COATS[i],M,f>=t0-9)
            else: place4(COATS[i],M)
        p=breath(f); th=ramp(f,508,512)*(1-ramp(f,516,522)); p=arm(p,'R',(.1,-.85,.45),th); turn=ramp(f,526,535); yw=lerp(-1.0,-.12,turn); p=lookat(p,L_,float(yw),lerp((PX[0],PX[1],z+5),(-1,-163,z+5),turn),1); act(K,L_,float(yw),p,'deadpan__' if f<520 else say(f,'deadpan')); 
        people(f,-146,-110,'worry',(PX[0],PX[1],8)); faces('deadpan__'); flk(f,(-3,-150,8),(0,-162,k0+5)); r['vols']=puff(f,517,10,(PX[0]+1.6,PX[1],z+3.6),.9)+puff(f,524,10,(PX[0]-1,PX[1]-1.4,z+3.6),.9); return r
    def cam(s,f): z=k0; return ck(f,[(508,(-2.4,-160.4,z+4.7),(-1.6,-150,z+4.1),52),(557,(-.6,-164.2,z+4.9),(-.7,-150,z+4.3),50)])
# ================================================================ Grandpa, last year
GX=(0.4,-112.0); b=B(); b.cone((0,0,1.22),.95,.26,TIML,20,r2=.95); [b.box((math.cos(a)*.62,math.sin(a)*.62,.6),(.18,.18,1.3),TIMB,(.12*math.sin(a),-.12*math.cos(a),0)) for a in(.8,2.4,3.9,5.5)]; STOOL=mk(b,'stool'); b=B(); b.cone((0,0,-.35),.045,2.15,NEED2,10,r2=.03); b.blob((0,0,-.38),(.10,.10,.10),RDP,2,0); NDM=b.obj('needle'); NDL=[put(NDM,(0,0,0))[0] for _ in(0,1)]; KNT=Sheet(40,9,KNITG,'knitting'); YB=yarnball(); YR=Rope(60,.032,REDY,'yarn'); HIDE+=[STOOL,KNT.o,YR.o]+NDL+YB
WATER=mat('tearw','#a9d8ff',.05,Transmission_Weight=.6,IOR=1.33)[0]; WATER.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=srgb('#7fc4ff'); WATER.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.25; b=B(); b.blob((0,0,0),(.8,.8,1),WATER,2,0); TRM=b.obj('tear'); TRS=[put(TRM,(0,0,0))[0] for _ in range(48)]; HIDE+=TRS
def ball(c,turn=0.0,ax=(1,0,0),k=1.0): M=fr_(axang(nrm(ax),turn)*k,c); [place4(o,M) for o in YB]
def knitting(f,loc,yaw,active=1.0,P=None,face=None,p=None,stand=0.0,floor=True,long_=4.2):
    P=P or GP_; t=f/30; p=p or sit(breath(f,4,.6)); R_=rz(yaw); T=lambda x,y,z:A(loc)+R_@A([x,y,z]); a=math.sin(t*15)*active; b_=math.sin(t*15+1.6)*active
    p,_=P.reach(p,'L',T(.60+.05*a,-1.72,3.35+.12*b_),loc,yaw) if False else (p,0)
    for sd,x,dz in(('L',.60,.13*a),('R',-.60,-.13*a)): p=reachp(P,p,sd,T(x,-1.72,2.86+dz),loc,yaw)
    act(P,loc,yaw,p,face,feet=False); hL,hR=P.hand('L'),P.hand('R')
    for o,h,sg,d in((NDL[0],hL,1,.10*b_),(NDL[1],hR,-1,-.10*b_)): place4(o,fr_(R_@ry(-sg*(1.12+d))@rx(.46+.12*a*sg)@np.diag([.8,.8,.80]),h+R_@A([-sg*.20,-.60,.12])))
    top=(hL+hR)/2+R_@A([0,-.74,.30]); loc=A(loc); pts=A([[0,-2.46,3.2],[0,-2.56,2.9],[.02,-2.64,2.4],[.05,-2.72,1.4],[.1,-2.85,.5],[.2,-3.2,.12],[.5,-3.9,.10],[.9,-4.7,.16],[1.0,-5.3,.10]][:9 if floor else 5]); C=np.stack([np.interp(np.linspace(0,1,40),np.linspace(0,1,len(pts)),pts[:,i]) for i in range(3)],1); C[:,0]+=.05*np.sin(np.linspace(0,7,40)+t*2); C[0]=(R_.T@(top-loc)); C=C@R_.T+loc
    KNT.set(C,np.tile(R_@A([.64,0,0]),(40,1))+np.outer(np.sin(np.linspace(0,5,40)),R_@A([0,.12,0])),.07); return top
def reachp(P,p,sd,target,loc,yaw):                                                # like reach, for somebody who sits
    s_=P.solve; P.solve=lambda q,l,y,ground=None,feet=True:s_(q,l,y,ground,False); q,_=P.reach(p,sd,target,loc,yaw); del P.solve; return q
def tears(f,heads,n=6):                                                           # heads: (place of the face, the way it looks, right hand direction)
    i=0
    for hi,(c,fw,sd) in enumerate(heads):
        for j in range(n):
            if i>=len(TRS): return
            per=15.0; q=(f+hi*4.1+j*per*2/n)%per/30; sg=1 if j%2 else -1; v=sd*sg*(2.2+.9*(j%3))+fw*1.6+A([0,0,3.4+(j%3)*.6]); place4(TRS[i],fr_(I3*(.055+.018*(j%3)),c+sd*sg*.28+v*q-A([0,0,14*q*q])),True); i+=1
def headof(o,P=None): J=o.J['head']; k=np.linalg.norm(J[:3,0]); return (J@A([0,-.66,.72,1]))[:3],-J[:3,1]/k,J[:3,0]/k
CRY=[Copy(CP[n],(x,y,0),yw,kid(n),700+i) for i,(n,x,y,yw) in enumerate((('mom',-6.6,-116.5,.75),('may1',-8.4,-113.2,.8),('woman2',-5.2,-109.0,.3),('girl',-4.4,-114.6,.8),('dad',5.4,-108.6,-.4),('man1',7.6,-112.0,-.7),('woman1',9.2,-115.2,-.9),('dadout',-10.4,-117.5,1.0),('tobias',2.9,-106.3,-.1),('may2',-1.8,-105.8,.05)))]; CROWD+=CRY
def cryers(f,tgt,only=None,loud=1.0):
    H=[]
    for i,q in enumerate(CRY):
        if only and i not in only: q.show(False); continue
        g=math.sin(f*.62+i*1.9); p=lean(rest(),6+4*g*loud,3*math.sin(f*.3+i)); p=arm(arm(p,'L',(.16,-.70,-.30+.12*g)),'R',(.16,-.70,-.30-.12*g)); p=lookat(p,(q.loc[0],q.loc[1],gh(*q.loc[:2])),q.yaw,tgt,.7); q.pose(p,(0,0,0),0,.06*abs(g)); H.append(headof(q))
    return H
def grandscene(f,face,look=None,p=None): z=gh(*GX); L_=(GX[0],GX[1],z); place4(STOOL,fr_(I3,L_)); p=p or sit(breath(f,4,.7)); p=lookat(p,(L_[0],L_[1],z-.4),0,look,1) if look is not None else head(p,0,16); top=knitting(f,L_,0,1.0,face=face,p=p); c=(GX[0]-1.9,GX[1]-3.6,z+.60); ball(c,f*.10,(1,.4,0)); u=np.linspace(0,1,60)[:,None]; YR.set(lerp(A(top)-A([.3,0,.1]),c,u)-A([0,0,1.])*(4*u*(1-u))*.9+A([1.,0,0])*np.sin(u*9+f*.2)*.06); return z
@shot(557,606)
class S8:
    def act(s,f):
        r=light('past'); bare(); z=grandscene(f,'happyArcs__' if f<585 else 'neutralTalk__u',None if f<580 else lerp((GX[0],-118,z_(GX)+3),(GX[0],-114.2,z_(GX)+9),ramp(f,580,589))); tipz=keyf(f,[(557,16),(583,6.6),(586,6.35),(606,6.5)]); fingerdown(f,(GX[0]+.05,GX[1]-.1,z+float(tipz)),(12,-62,g_(12,-62)),0,(GX[0],GX[1]-3,z+4),sh=(1.0,-6.0,9.4),hd=(-1.6,-8.6,8.6)); L_=(-3.1,-112.6,gh(-3.1,-112.6)); st=ramp(f,583,590); p=lean(breath(f),-8*st); p=arm(p,'L',(.2,-.75,.1),st); p=lookat(lookat(p,L_,.35,(GX[0],GX[1],z+3)),L_,.35,(GX[0],GX[1],z+8),ramp(f,566,575)); act(K,(L_[0]-.5*st,L_[1],L_[2]),.35,p,'worried__u' if f<583 else 'shock__l',.2*punch(f,584,7)); people(f,-190,-85,'lean',(0,-100,20),skip=lambda x,y:abs(x)<11.5 and -121<y<-101); faces('hollowShock__'); cryers(f,(0,-100,20),(0,2,4,5)); flk(f,(0,-112,8),(0,-122,5)); return r
    def cam(s,f): z=z_(GX); return ck(f,[(557,(-.5,-124.5,z+3.0),(-.6,-111,z+5.2),54),(606,(.1,-122.6,z+2.6),(-.5,-111,z+5.6),56)],shake=hit(f,584,.006,5))
z_=lambda p:gh(*p)
@shot(606,674)
class S9:
    def act(s,f):
        r=light('past'); z=grandscene(f,'happyArcs__'); H=cryers(f,(GX[0],GX[1],z+4)); tears(f,H[:4]+H[4:7]+H[7:8]); faces('worried__t'); [CP[n].setface('laugh__t' if False else 'worried_bigD_t' if n in('mom','dadout') and 'worried_bigD_t' in HAVE else 'worried_smallD_t') for n in('mom','girl','dadout','tobias')]; L_=(3.6,-111.4,gh(3.6,-111.4)); g=math.sin(f*.7); p=arm(lean(breath(f),9+3*g),'R',(.05,-.8,.2)); p=lookat(p,L_,-.5,(GX[0],GX[1],z+4)); act(K,L_,-.5,p,'worried__t'); people(f,-190,-85,'worry',(0,-112,6),skip=lambda x,y:abs(x)<13 and -124<y<-101); flk(f,(0,-114,8),(0,-122,5)); return r
    def cam(s,f): z=z_(GX); return ck(f,[(606,(-3.2,-128.0,z+4.9),(-6.0,-114,z+4.3),50),(626,(-2.6,-127.0,z+4.6),(-4.9,-114,z+4.2),50),(643,(-.4,-123.4,z+4.2),(.2,-112,z+3.7),50),(674,(.5,-120.2,z+4.3),(.4,-112,z+3.6),50)],s=1)
@shot(674,722)
class S10:
    def act(s,f):
        r=light('past'); up=ramp(f,677,687); z=grandscene(f,'happyArcs__' if f<680 else 'neutralTalk__u' if f<707 else say(f,'neutralTalk','u'),lerp((GX[0],-119,z_(GX)+3),(GX[0]+.6,-114.6,z_(GX)+13),up)); near=ramp(f,674,706); ps,lc=facepose(lerp((1.6,-98,z+20),(1.2,-103.5,z+14.6),near),0,k=2.9); WI.pose(f,ps,lc,0,(GX[0],-119,z+4.5),2.9,roll=.10*ramp(f,690,722)); people(f,-190,-85,'lean',(0,-100,20),skip=lambda x,y:abs(x)<13 and -124<y<-101); faces('worried__'); flk(f,(0,-114,8),(0,-122,5)); return r
    def cam(s,f): z=z_(GX); return ck(f,[(674,(.4,-120.6,z+3.6),(.4,-112,z+4.2),54),(692,(.2,-124.4,z+2.8),(.5,-111,z+7.8),56),(722,(-.2,-123.9,z+2.8),(.5,-111,z+8.0),56)])
@shot(722,762)
class S10b:
    def act(s,f):
        r=light('past'); z=z_(GX); L_=A([GX[0],GX[1]-1.4,z]); up=ramp(f,718,730); p=breath(f,4); p=arm(arm(p,'L',(.12,-.55,-.85)),'R',lerp((.1,-.3,-1),(.10,-.85,.15),ramp(f,730,742))); p=lookat(p,L_,.18,(1.2,-121,z+12.5)); act(GP_,L_,.18,p,say(f,'happyArcs')); KNT.o.hide_render=True; H=cryers(f,(GX[0],GX[1],z+4),(1,2,4,5,8,9),.5); faces('worried__t'); place4(STOOL,fr_(I3,(GX[0],GX[1]+.4,z))); L2=(-2.9,-110.9,gh(-2.9,-110.9)); q=lookat(breath(f),L2,.4,(GX[0],GX[1]-1,z+4.6)); act(K,L2,.4,q,'worried__t'); people(f,-190,-85,'worry',(0,-112,6),skip=lambda x,y:abs(x)<13 and -124<y<-101); flk(f,(0,-114,8),(0,-122,5)); return r
    def cam(s,f): z=z_(GX); return ck(f,[(722,(1.9,-122.2,z+4.2),(.2,-113,z+4.5),46),(762,(1.4,-120.8,z+4.4),(.25,-113,z+4.6),46)])
@shot(762,786)
class S10c:
    def act(s,f):
        r=light('past'); z=z_(GX); ps,lc=facepose((1.2,-100,z+20),0,k=4.2); tl=ramp(f,766,778); WI.pose(f,ps,lc,0,(.6,-125,z+6),4.2,soft=.0,roll=.26*tl); flk(f,(0,-112,18),(0,-124,z+9),amount=.9); people(f,-190,-85,'lean',(0,-100,20),skip=lambda x,y:abs(x)<13 and -124<y<-101); return r
    def cam(s,f): z=z_(GX); return ck(f,[(762,(.4,-142,z+8),(1.0,-100,z+20),50),(786,(.6,-137,z+9),(1.0,-100,z+20),50)])
def stride(ph,base=HUNCH,amp=1.0,g=1.0):                                          # a giant's walk: slow, he sways and his arms swing against his legs
    s_,c_=math.sin(ph),math.cos(ph); p=dict(base); p['foot']=base['foot']+A([.35*s_,.25*c_*c_,.0])*amp; p['shoulder']=base['shoulder']+A([.75*s_,0,-.30*abs(c_)])*amp; p['headp']=base['headp']+A([1.0*s_,-.25*abs(c_),-.40*abs(c_)])*amp; h={k:dict(v) for k,v in base['hands'].items()}; h['L']['w']=h['L']['w']+A([.5*s_,-2.2*s_,.5*abs(s_)])*amp; h['R']['w']=h['R']['w']+A([.5*s_,2.2*s_,.5*abs(s_)])*amp; p['hands']=h; p['roll']=.07*s_*amp; return p
@shot(786,825)
class S11:
    def act(s,f):
        r=light('past'); bare(); t=(f-786)/30; q=walkloop('walk',t*1.05)[0]; q=arm(q,'R',(.10,-.35,.92)); L_=A([-.4,-30+4.7*t*1.1,0]); L_[2]=gh(L_[0],L_[1]); y=float(keyf(f,[(786,22),(800,2),(820,-38),(825,-41)],'l')); act(GP_,L_,math.pi,q,'happyArcs__'); GP_.show(L_[1]<y+9); W_=A([9,-13+13*t,0]); W_[2]=g_(W_[0],W_[1]); WI.pose(f,stride(f*.10),W_,math.pi,(-20,60,20),4.2)
        z=gh(-1,-50); run=ramp(f,790,797)*(1-ramp(f,806,814)); L2=A([-1.0,-52+4*clamp((f-790)/22),0]); L2[2]=gh(*L2[:2]); p=mix(lean(breath(f),4),walkloop('jog',t)[0],run); p=arm(p,'R',(.05,-.98,.25),ramp(f,796,804)); act(K,L2,math.pi,p,'worried__t'); people(f,-46,-14,'cry',(0,0,20),rows=22); faces('worried__t'); SF.set((0,-20,30),A([1,-12,-6.])*f/30,(1,-14,-6),(0,-66,8),near=26); r['vols']=[fog(y,34)]; r['focus']=18; return r
    def cam(s,f): z=k0; return ck(f,[(786,(1.6,-66,z+7.5),(1.5,-20,z+15),58),(825,(1.0,-62.5,z+6.0),(-.4,-30,z+8.5),56)],shake=.003*ramp(f,800,812))
YP=(-.35,-49.2)
@shot(825,895)
class S12:
    def act(s,f):
        r=light('past2'); z=gh(-.8,-50.3); u=clamp((f-825)/38); e=1-(1-u)**2.0; y=lerp(-33,YP[1]+1.72,e); x=lerp(.9,YP[0],e)+.25*math.sin(e*5); gz=gh(float(x),float(y)); ball((float(x),float(y),gz+.60),-(float(y)+33)/.62,(1,0,0)); n=60; q=np.linspace(0,1,n)*e; Y=lerp(-24,-33,1)*0+(-33+(YP[1]+1.72+33)*q); X=lerp(.9,YP[0],q)+.25*np.sin(q*5); P=np.stack([X,Y,[gh(a,b_)+.10 for a,b_ in zip(X,Y)]],1); P=np.r_[[[1.4,-20,gh(1.4,-20)+.1]],P]; YR.set(P)
        dn=ramp(f,846,856)*(1-ramp(f,880,890)); L_=(-.35,-49.6,gh(-.35,-49.6)); g=math.sin(f*.55); p=lean(breath(f),4+3*dn+1.5*g*ramp(f,870,880)); p=head(p,0,30*dn+4) if dn>.02 else lookat(p,L_,math.pi,(1,-38,z+5)); act(K,L_,math.pi,p,'worried__d' if dn>.5 else 'worried__t' if f>=884 else 'hollowShock__' if f<846 else 'worried__'); 
        keylight((7,-33,z+13),(-.3,-49.6,z+3),2600,'#ffdcb8',9)
        if f>=884: tears(f,[headof(K)],4)
        people(f,-110,-54,'cry',(0,-40,5),rows=26); faces('worried__t'); flk(f,(0,-46,6),(1,-36,z+3)); r['focus']=9; return r
    def cam(s,f): z=k0; return ck(f,[(825,(1.8,-36.2,z+1.3),(.3,-44,z+.9),50),(850,(1.5,-37.0,z+1.4),(-.1,-49,z+1.2),50),(866,(1.3,-38.4,z+2.4),(-.2,-49.6,z+2.3),48),(895,(.8,-41.6,z+4.5),(-.3,-49.6,z+4.55),46)])
# ================================================================ one end on the gate
GT=(-4.2,-14.0); b=B(); b.cone((0,0,-.4),.62,4.4,WALLS,12,r2=.52); b.cone((0,0,4.0),.74,.40,STONE_W,12,r2=.60); ring(b,(0,-.60,2.9),.30,.10,IRON,'y',16); b.blob((0,0,4.45),(.60,.60,.26),SNOWM,3,.3); GPO=mk(b,'gatepost'); LGP=(GT[0]+3.6,GT[1]-.9); HIDE.append(GPO); TIE=Rope(150,.06,REDY,'tie'); HIDE.append(TIE.o); LANR=Rope(90,.055,REDY,'trail'); HIDE.append(LANR.o)
def tied(f,hand,t0=899,t1=918,tight=1.0):                                          # three turns round the stone, then to a hand
    z=gh(*GT); n=clamp((f-t0)/(t1-t0))*3.25+.02; a=np.linspace(0,n*2*math.pi,110)-1.2; r=.64+.10*(1-tight); P=np.stack([GT[0]+np.cos(a)*r,GT[1]+np.sin(a)*r,z+2.15+a*.028],1); e=P[-1]; h=A(hand); u=np.linspace(0,1,40)[1:,None]; T=lerp(e,h,u)-A([0,0,1.])*(4*u*(1-u))*(.55*(1-tight)+.06); TIE.set(np.r_[P,T]); return a[-1]
@shot(895,936)
class S13:
    def act(s,f):
        r=light('grey'); caps(); z=gh(*GT); place4(GPO,fr_(I3,(*GT,z))); L_=(GT[0]+.1,GT[1]-2.35,gh(GT[0]+.1,GT[1]-2.35)); L_=(GT[0]+1.75,GT[1]+1.35,gh(GT[0]+1.75,GT[1]+1.35)); yw=-.30; w=clamp((f-899)/19); a=w*3.25*2*math.pi-1.2; tug=punch(f,924,9); c=A([GT[0]+.92,GT[1]-.35,z+2.65]); tg=c+A([.22*math.cos(a),.34*math.sin(a),.12*math.sin(a*2)])*(1-ramp(f,917,921))+A([.45,-.25,.35])*(ramp(f,917,922)+.35*tug); p=lean(breath(f),8-12*tug); p=lookat(p,L_,yw,(GT[0],GT[1],z+2.6)); p,_=K.reach(p,'R',tg,L_,yw); act(K,L_,yw,p,'holdTight__' if 917<f<931 else 'mouthSmall__d'); H=K.hand('R'); tied(f,H,tight=ramp(f,917,923)); J=K.J['torso']; bp=(J@A([-.0,-.0,0,1]))[:3]; q=arm(p,'L',(.10,-.55,-.80)); act(K,L_,yw,q,None); hb=K.hand('L')+A([0,0,-.10]); ball(tuple(hb+rz(yw)@A([0,-.35,-.55])),.3); u=np.linspace(0,1,60)[:,None]; YR.set(lerp(H,hb+rz(yw)@A([0,-.35,-.1]),u)-A([0,0,1.])*(4*u*(1-u))*.7); lantern((*LGP,gh(*LGP)+2.2),.5,(0,0),.9*flick(f),300,(0,-.9,0)); s.w=WI.pose(f,HUNCH,(16,34,g_(16,34)),.05,(GT[0]+2,GT[1],z+4),4.2); r['vols']=[fog(12,30)]; flk(f,(-3,-16,6),(-3,-24,z+4)); return r
    def cam(s,f): z=gh(*GT); return ck(f,[(895,(GT[0]-1.0,GT[1]-8.6,z+3.9),(GT[0]+.95,GT[1],z+3.4),46),(936,(GT[0]+.2,GT[1]-9.6,z+4.0),(GT[0]+1.15,GT[1],z+3.6),46)],shake=hit(f,924,.004,4))
@shot(936,966)
class S14:
    def act(s,f):
        r=light('grey'); caps(); z=gh(*GT); place4(GPO,fr_(I3,(*GT,z))); hook=A([*LGP,gh(*LGP)+2.2]); L_=(LGP[0]+.75,LGP[1]+1.0,gh(LGP[0]+.75,LGP[1]+1.0)); yw=.18; g=ramp(f,937,944); lift=ramp(f,947,961); p=lean(breath(f),13*g*(1-lift)-3*lift); tg=lerp(hook+A([0,0,-.15]),A([LGP[0]-.35,LGP[1]-.75,hook[2]+2.55]),lift); q2,_=K.reach(p,'R',tg,L_,yw); p=mix(p,q2,g); p=lookat(p,L_,yw,lerp(tg-A([0,0,1.3]),A([LGP[0]+.5,-28,z+4.9]),ramp(f,949,958))); act(K,L_,yw,p,'mouthSmall__d' if f<951 else 'neutralTalk__'); w=ramp(f,944,947); pos=lerp(hook,grip(K,'R'),w); pos[2]=max(pos[2],hook[2]); lantern(tuple(pos),.5*(1-w)+.1,(.03*w,.16*math.sin((f-946)*.5)*math.exp(-max(0,f-946)/14)*(f>=946)),lerp(.9,1.25,lift)*flick(f),420,(.1,-1.0,.1)); tied(999,(GT[0]+1.9,GT[1]+3.4,gh(GT[0]+1.9,GT[1]+3.4)+.1)); WI.pose(f,HUNCH,(16,34,g_(16,34)),.05,(GT[0]+2,GT[1],z+4),4.2); r['vols']=[fog(12,30)]; flk(f,(-3,-16,6),(-3,-24,z+4)); return r
    def cam(s,f): z=gh(*GT); return ck(f,[(936,(LGP[0]-1.2,LGP[1]-8.4,z+2.6),(LGP[0]+.30,LGP[1],z+2.75),46),(949,(LGP[0]-.6,LGP[1]-8.2,z+3.2),(LGP[0]+.32,LGP[1],z+2.95),46),(966,(LGP[0]+.5,LGP[1]-7.6,z+4.7),(LGP[0]+.35,LGP[1],z+4.6),46)])
PT=Patch(-9,9,-30,6,.16,SNOWM if False else SOIL); HIDE.append(PT.o)
KW=Walk([(960/30,(-.6,-22,0)),(1010/30,(-.2,-14.6,0))],'walk',soft=.0); PT.marks=steps_of(K,KW,960,1008,.40)
@shot(966,1004)
class S14b:
    def act(s,f):
        r=light('grey'); caps(); z=gh(*GT); place4(GPO,fr_(I3,(*GT,z))); p,l,y=KW.at(f/30); l=A([l[0],l[1],gh(l[0],l[1])]); p=arm(p,'L',(.16,-.80,-.20)); act(K,l,y,p,'mouthSmall__'); lantern(tuple(K.hand('L')),y,(.08*math.sin(f*.3),.05),flick(f),520,(0,.9,0)); h=K.hand('R'); u=np.linspace(0,1,70)[:,None]; g0=A([GT[0]+.6,GT[1]-.3,z+2.2]); path=[g0,A([GT[0]+1.6,GT[1]-1.6,gh(GT[0]+1.6,GT[1]-1.6)+.12])]+[A([l[0]*.6-.9+.25*math.sin(q),lerp(GT[1]-3,l[1]-1.2,q/6),0]) for q in range(0)]+[h+A([-.7,-1.3,-1.3]),h]; LANR.set(np.stack([np.interp(np.linspace(0,1,90),np.linspace(0,1,len(path)),A(path)[:,i]) for i in range(3)],1)); tied(999,g0); PT.set(f); t=(f-966)/30; W_=A([11,14+12*t,0]); W_[2]=g_(*W_[:2]); WI.pose(f,stride(f*.10+1),W_,math.pi*.98,(-10,130,26),4.2); people(f,-46,-16,'lean',(0,0,20),rows=20); faces('worried__'); r['vols']=[fog(44-8*t,30)]; SF.set((0,-10,35),A([1,-8,-6.])*f/30,(1,-8,-6),(0,-40,9),near=24); flk(f,(0,-22,8),(0,-36,z+6),(1,-5,-4)); r['focus']=14; return r
    def cam(s,f): z=gh(*GT); return ck(f,[(966,(.8,-34.5,z+4.4),(1.0,-14,z+8.5),58),(1004,(1.4,-48.0,z+9.0),(3.0,0,z+21.5),60)])
# ================================================================ so I broke every rule we had
def halves(o,k):
    out=[]
    for sg in(-1,1): bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(.15*(k-1),0,0),plane_no=(sg,0,sg*(.45,-.38,.3)[k]),clear_outer=True); bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary]); me=bpy.data.meshes.new('half'); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in o.data.materials]; out.append(put(me,(0,0,0))[0])
    return out
HALF=[halves(o,k) for k,o in enumerate(BRD)]; HIDE+=[o for h in HALF for o in h]; SBT=(1840,1846,1854); R.seed(31); b=B(); b.box((0,0,0),(.42,.08,.10),TIML,(.3,.2,.5)); CHIP=b.obj('chip'); CHP=[(put(CHIP,(0,0,0))[0],R.uniform(0,6.28),R.uniform(2,6),R.uniform(1,6),i%3) for i in range(30)]; HIDE+=[c[0] for c in CHP]
@shot(1838,1880)
class S25:
    def act(s,f):
        r=light('dusk'); boards(f,(-99,-99,-99)); 
        for i,t0 in enumerate(SBT):
            u=(f-t0)/30
            if u<0: continue
            BRD[i].hide_render=True; c=A([PXY[0],PXY[1]-.36,k0+BZ[i]])
            for sg,o in zip((-1,1),HALF[i]): zz=c[2]+2.2*u-13*u*u; lie=zz<k0+.25; uu=min(u,.80) if lie else u; place4(o,fr_(ry(sg*3.0*u*(1+.2*i))@rx(-2.0*u),(c[0]-sg*(3.4*u+.02),c[1]-3.2*u,max(k0+.3,zz))))
        for o,a,v,vz,i in CHP: u=(f-SBT[i])/30; place4(o,fr_(axang(nrm(A([math.cos(a),1,math.sin(a)])),u*14),(PXY[0]+math.cos(a)*v*u,PXY[1]-.7-abs(math.sin(a))*v*.7*u,max(k0+.1,k0+BZ[i]+vz*u-13*u*u))),0<u<1.4)
        r['vols']=sum([puff(f,t0,12,(PXY[0],PXY[1]-.7,k0+BZ[i]),1.0,amount=.6) for i,t0 in enumerate(SBT)],[]); r['grade']['exp']=1.0; flk(f,(0,-196,8),(1,-208,k0+5),(2,-1,-5)); return r
    def cam(s,f): return ck(f,[(1838,(2.6,-207.6,k0+7.2),(2.15,-196,k0+6.9),48),(1852,(2.2,-206.4,k0+5.0),(2.15,-196,k0+5.0),48),(1880,(1.7,-205.6,k0+3.4),(2.15,-196,k0+3.2),50)],shake=sum(hit(f,t0,.014,4) for t0 in SBT))
# ================================================================ all the way home
R.seed(44); HM=[]
for i in range(38):
    n=R.choice(NAMES); row=i//5; HM.append(Copy(CP[n],((i%5-2)*2.9+R.uniform(-.6,.6)+(0 if row else 0),11+row*4.6+R.uniform(-.8,.8),0),0,kid(n,R.uniform(.94,1.05)),1200+i))
CROWD+=HM; HML=[put(LANM2,(0,0,0))[0] for _ in HM]; HIDE+=HML; STRG=Rope(120,.06,REDY,'string'); HIDE.append(STRG.o)
def ground_string(f,pts,o=None,n=120,lift=.10): pts=A(pts); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; q=np.linspace(0,L[-1],n); X=np.interp(q,L,pts[:,0])+.35*np.sin(q*.55); Y=np.interp(q,L,pts[:,1]); P=np.stack([X,Y,[gh(a,b_)+lift for a,b_ in zip(X,Y)]],1); (o or STRG).set(P); return P
def follow(q,o,f,i,d,yaw0=0.0,wave=False,yaw=None):
    p=walkloop('walk',f/30*1.12+i*.37)[0]; p=arm(p,'R',(.12,-.80,-.25)); g=math.sin(f*.55+i)
    if wave: p=arm(p,'L',(.35+.15*g,-.15,1))
    q.pose(p,d,yaw0); place4(o,fr_(rz(q.yaw+yaw0)@rx(.12*math.sin(f*.21+i)),q.hand('R')))
@shot(2771,2820)
class E1:
    def act(s,f):
        r=light('gold'); caps(); z=gh(*GT); place4(GPO,fr_(I3,(*GT,z))); d=4.6*(f-2771)/30*1.12; tied(999,(GT[0]+.9,GT[1]+1.5,gh(GT[0]+.9,GT[1]+1.5)+.15)); ground_string(f,[(GT[0]+.9,GT[1]+1.5),(-1.8,-6),(-1.2,14),(.5,60)])
        for i,(q,o) in enumerate(zip(HM,HML)): follow(q,o,f,i,(0,-d,0),0,i%3==0 and f>2782)
        for P,x,k_,fc in((K,1.3,0,say(f,'happyArcs')),(GP_,-1.7,3,'happyArcs__')):
            L_=A([x,5-d,0]); L_[2]=gh(*L_[:2]); p=walkloop('walk',f/30*1.12+k_*.21)[0]; run=ramp(f,2784,2788); p=arm(p,'L' if P is K else 'R',(.38,-.15+.15*math.sin(f*.6),1),run); act(P,L_,0,p,fc,.5*abs(math.sin(f*.35))*run*(P is K))
        lantern(tuple(K.hand('R')),0,(.1*math.sin(f*.3),0),flick(f),300,(0,-.9,0)); people(f,-46,-13,'cheer',(0,0,6),rows=24,t0=2780); faces({'*':'happyArcs_bigD_','girl':'laugh__' if 'laugh__' in HAVE else 'happyArcs_bigD_'}); keylight((-14,-34,26),(0,2,4),9000,'#ffd9a8',14); W_=A([10,66-9*(f-2771)/30,0]); W_[2]=g_(*W_[:2]); WI.pose(f,stride(f*.10),W_,0,(0,-60,12),4.2,soft=1.0); r['vols']=[fog(60,20,.5)]; flk(f,(0,-20,8),(0,-36,z+6),(.6,.2,-2.6),.6); r['focus']=16; return r
    def cam(s,f): z=gh(*GT); return ck(f,[(2771,(-.4,-20.5,z+3.0),(-1.0,-4,z+3.6),56),(2790,(1.0,-27.0,z+5.2),(.4,-6,z+8.0),58),(2820,(1.8,-33.5,z+7.8),(1.4,0,z+15.5),60)])
@shot(2820,2867)
class E2:
    def act(s,f):
        r=light('gold'); caps(); z=gh(*PX); L_=(PX[0],PX[1],z); t0=2836; lvl=lerp(8.5,-1.2,ramp(f,t0,t0+12)); FZ(z+float(lvl)); g=f-t0-8; sh=math.sin(f*1.25)*.05*(ramp(f,2829,2835)-ramp(f,2846,2856)); p=lean(pinepose(f),0,60*sh*.6); dn=ramp(f,2851,2861); p=mix(p,lean(arm(arm(breath(f),'L',(.75,-.25,-.35)),'R',(.75,-.25,-.35)),-3),dn); p=head(p,(26*math.sin((f-2846)*.4)*(ramp(f,2848,2851)-ramp(f,2860,2866))),-12*(1-ramp(f,2844,2850))); act(PI,L_,.35-.2*dn,p,'shock__' if f<2852 else 'happyArcs_o_' if f<2856 else 'happyArcs__',.45*punch(f,2848,9))
        for i in range(6): t_=(1,-1,1,-1,1,-1)[i]; a_='LR'[i%2]; at=(1.75,1.7,1.15,1.1,.55,.5)[i]; place4(COATS[i],coat_on(i,a_,at,.05*math.sin(f*.12+i)+sh*3))
        for i,(o,a,sp,vz,s_) in enumerate(SHR+[None]*0): zz=lerp(7.5,1,(i%8)/8); t1=t0+12*(8.5-zz)/9.7; v=(f-t1)/30; place4(o,fr_(axang(nrm(A([math.cos(a),math.sin(a),.4])),v*9),(PX[0]+math.cos(a)*(.8+sp*.8*v),PX[1]+math.sin(a)*(.8+sp*.8*v),max(z+.12,z+zz+vz*.5*v-14*v*v)))@np.diag([s_*.8]*3+[1.]),0<v<1.6)
        for P,x,y,fc in((K,9.6,-151.4,'smug__' if f>2850 else 'shock__l'),(GP_,12.0,-150.2,'happyArcs__')): l=(x,y,gh(x,y)); p=lookat(breath(f,x),l,-.55,(PX[0],PX[1],z+4.7)); act(P,l,-.55,p,fc)
        people(f,-146,-110,'worry' if f<2850 else 'cheer',(PX[0],PX[1],6),t0=2848); faces('shock__' if f<2848 else 'happyArcs_bigD_'); r['vols']=puff(f,t0+2,26,(PX[0],PX[1],z+5),2.4,amount=.6,move=(0,0,-.9)); flk(f,(-3,-150,8),(0,-164,z+5),(.6,.2,-2.6),.55); return r
    def cam(s,f): z=z_(PX); return ck(f,[(2820,(-.4,-166.0,z+4.6),(-1.5,-150,z+4.2),50),(2867,(-1.6,-163.8,z+4.6),(-2.2,-150,z+4.3),50)],shake=hit(f,2837,.005,5))
@shot(2867,2910)
class E3:
    def act(s,f):
        r=light('gold'); caps(); z=gh(*PX); L_=(PX[0]+.6,PX[1]-1.0,z); FZ(-99); away=ramp(f,2884,2892); q=lean(breath(f),-4); q=arm(arm(q,'L',(.93,-.25,.12)),'R',(.93,-.25,.12)); q=lookat(q,L_,-.05-.5*away,(3.5,-153,z+4) if 2880<f<2892 else (0,-165,z+4.8)); act(PI,A(L_)+A([-.7*away,0,0]),-.05-.5*away,q,'smug__' if f<2880 else 'deadpan__' if f<2893 else 'smug__')
        for i in range(6): a_='LR'[i%2]; at=(1.75,1.7,1.15,1.1,.55,.5)[i]; place4(COATS[i],coat_on(i,a_,at,.07*math.sin(f*.2+i)+.35*punch(f,2886,14)))
        D_=CRY[4]; D_.P=CP['dad']; l=(3.6,-152.4,gh(3.6,-152.4)); re=ramp(f,2874,2882)-ramp(f,2888,2896); p=lean(breath(f,2),10*re); p=arm(p,'R',(-.05,-.97,.22),re); p=lookat(p,l,-1.15,(PX[0]+1.5,-150.5,z+4.2)); D_.pose(p,A(l)-D_.loc,-1.15-D_.yaw); faces({'*':'happyArcs__','dad':'neutralTalk__' if f<2886 else 'shock__'}); people(f,-146,-110,'worry',(PX[0],PX[1],6)); flk(f,(-3,-150,8),(0,-164,z+5),(.6,.2,-2.6),.55); return r
    def cam(s,f): z=z_(PX); return ck(f,[(2867,(-1.4,-166.6,z+4.8),(-1.7,-151,z+4.3),50),(2910,(-2.0,-163.6,z+4.9),(-2.5,-151,z+4.4),50)])
KIDS=[Copy(CP[n],(x,y,0),math.pi+a,kid(n)*(.80 if n!='girl' else 1),1300+i) for i,(n,x,y,a) in enumerate((('girl',-3.4,-52,.1),('tobias',-.9,-50.5,0),('girl',1.8,-51.4,-.1),('woman2',4.4,-53,-.2)))]; CROWD+=KIDS
@shot(2910,2968)
class E4:
    def act(s,f):
        r=light('gold'); pk_=ramp(f,2914,2930); ps,lc=facepose(lerp((17,16,8),(3.5,13,36),pk_),0,back=6.5,up=1.0,k=4.2); wv=math.sin((f-2932)*.42)*ramp(f,2928,2936); R1=H_((-6.0+.9*wv,-7.0,9.4),(-.12+.35*wv,.10,1),(0,-1,.1),(.05,.02,.02,.05,.1),(-7.5,-2,5),spread=1.3); ps['hands']['R']=gmixl(STAND,{**STAND,'hands':{**STAND['hands'],'R':R1}},ramp(f,2920,2934))['hands']['R']; WI.pose(f,ps,lc,0,(0,-60,12),4.2,soft=1.0,roll=.12*math.sin((f-2920)*.16)*pk_)
        for i,q in enumerate(KIDS): h=abs(math.sin(f*.36+i*1.3))*ramp(f,2924,2930); p=arm(arm(lean(breath(f,i),-7),'L',(.38+.12*math.sin(f*.6+i),-.1,1),ramp(f,2922+i,2928+i)),'R',(.3,-.1,1),ramp(f,2925+i,2931+i)*(i%2)); q.pose(head(p,0,-14),(0,0,0),0,h*.9)
        people(f,-60,-14,'cheer',(0,10,40),rows=26,t0=2922); faces('happyArcs_bigD_'); r['vols']=[fog(30,16,.45)]; flk(f,(0,-52,8),(0,-68,k0+6),(.6,.2,-2.6),.6); r['focus']=20; return r
    def cam(s,f): z=z_((0,-52)); return ck(f,[(2910,(-1.2,-69,z+4.6),(1.5,0,z+22),58),(2968,(.8,-64.5,z+5.6),(2.6,0,z+28),58)])
@shot(2968,3017)
class E5:
    def act(s,f):
        r=light('gold'); caps(); ps,lc=facepose((2.0,-96,z_(GX)+17.5),0,back=7.0,up=1.2,k=3.0); gr=ramp(f,2972,2992); sm=ramp(f,2990,2998); q=WI.pose(f,ps,lc,0,(0,-126,z_(GX)+7),3.0,soft=1.0,roll=.10*math.sin(f*.12)*sm,gaze=(0,-.15)); z=z_(GX)
        for P,x,y,fc,yw in((GP_,-3.4,-111.5,say(f,'happyArcs',talk=False),2.6),(K,-.6,-112.2,'smug__' if f<2995 else 'happyArcs__',2.9)): l=(x,y,gh(x,y)); w=ramp(f,2994,3009); y_=lerp(yw,yw-2.7+.1,w); p=lookat(breath(f,x),l,float(y_),lerp((2,-98,z+17),(0,-126,z+5),w)); sd='L' if P is GP_ else 'R'; up=ramp(f,2973,2981); p=arm(p,sd,lerp((.22,-.90,.10),(.25,-.35,.9),up),1-w); act(P,l,float(y_),p,fc,.30*punch(f,2978,9))
        SCF.set(f,q,3.0,0,1.0,.7,held=(GP_.hand('L'),K.hand('R')),t0=2979)
        people(f,-110,-80,'cheer',(0,-96,14),t0=2990,skip=lambda x,y:abs(x)<14); faces('happyArcs_bigD_'); flk(f,(0,-112,8),(0,-126,z+6),(.6,.2,-2.6),.6); return r
    def cam(s,f): z=z_(GX); return ck(f,[(2968,(.4,-130.5,z+5.0),(.2,-104,z+11.4),54),(3017,(-.4,-127.5,z+5.2),(-.2,-104,z+11.0),54)])
@shot(3017,3083)
class E6:
    def act(s,f):
        r=light('gold'); caps(True); t0=3052; z=k0; ps,lc=facepose((5.3,-169.2,z+16.4),.10,back=7.4,up=1.2,k=2.9); L_=(KP[0],KP[1],k0-.05); hitp=punch(f,t0,9); tip=keyf(f,[(3017,(4.6,-192.5,z+13)),(t0-8,(1.4,-195.8,z+8.4)),(t0,(.25,-196.9,z+6.05)),(t0+3,(.25,-196.9,z+5.9)),(t0+16,(4.6,-193.2,z+11.5)),(3083,(5.2,-193,z+12.5))]); m=A(tip); q=WI.pose(f,{**ps},lc,.10,(KP[0]+.4,KP[1]-6,k0+5),2.9,soft=1.0,tips=m,side='L',roll=-.10,worldhand=dict(L=dict(w=m+A([4.5,8,9]),z=nrm(A([-.40,-.42,-.82])),y=A([-.30,-.75,.55]),curl='point',el=m+A([14,26,10]),size=.72))); SCF.set(f,q,2.9,.10,1.0,.6)
        sip=.5+.5*math.sin(f/30*4.2-1); w=ramp(f,3058,3066); p=lean(breath(f),1.5*sip+7*hitp); p=arm(p,'R',(.02,-.93,-.22+.05*sip)); p=head(p,0,4+3*sip*(1-w)+15*hitp-8*w); act(K,L_,.10,p,say(f,'deadpan',talk=False) if f<t0 else 'holdTight__' if f<t0+7 else 'happyArcs__',-.14*hitp); holdmug(f,True); CAPH.hide_render=bool(f>=t0+2); r['vols']=puff(f,t0,11,tuple((K.J['head']@A([0,0,HEADTOP+.25,1]))[:3]),1.35); top=(K.J['head']@A([0,0,HEADTOP+.15,1]))[:3]
        for o,a_,v_,s_,up in CLUMP:
            u=(f-t0+.5)/30; o.hide_render=not(0<u<1.2)
            if not o.hide_render: zz=top[2]+up*u-14.7*u*u; o.location=(top[0]+math.cos(a_)*(.35+v_*2.6*u),top[1]+math.sin(a_)*(.35+v_*2.6*u),max(k0+.05,zz)); o.scale=(s_,)*3; o.rotation_euler=(u*5*v_,u*4,a_)
        people(f,-188,-120,'cheer',(0,-190,6),t0=3000); faces('happyArcs__'); flk(f,(0,-196,8),(0,-205,k0+5),(.6,.2,-2.6),.6); r['vols']+=[dict(kind='column',c=tuple(K.hand('R')+A([0,-.3,.35])),H=1.7,r=.34,wind=(.35,.1),lo=tuple(K.hand('R')+A([-.7,-1,.3])),hi=tuple(K.hand('R')+A([1.1,.6,2.1])),t=f/30,move=(0,0,-1.6),scale=.75,amount=.9,k=1.5,steps=16,lit=(1.1,1.02,.95),shade=(.7,.64,.58))]; return r
    def cam(s,f): return ck(f,[(3017,(.5,-208.2,k0+4.0),(.10,-197,k0+6.1),54),(3083,(.1,-206.3,k0+4.2),(.05,-197,k0+5.9),54)],shake=hit(f,3052,.004,5))
R.seed(52); ALL=[]
for i in range(96): n=R.choice(NAMES); row=i//8; x=(i%8-3.5)*3.3+R.uniform(-.7,.7); ALL.append(Copy(CP[n],(x,-72-row*4.4+R.uniform(-.9,.9),0),math.pi,kid(n,R.uniform(.94,1.05)),1500+i))
CROWD+=ALL; ALLL=[put(LANM2,(0,0,0))[0] for _ in ALL]; HIDE+=ALLL
@shot(3083,3191)
class E7:
    def act(s,f):
        r=light('gold'); caps(); d=4.6*(f-3083)/30*1.12; W_=A([8.5,-98+d,0]); W_[2]=g_(*W_[:2]); KL=A([1.2,-60+d,0]); KL[2]=gh(*KL[:2]); GL=A([-2.2,-60.8+d,0]); GL[2]=gh(*GL[:2]); PL=A([-5.6,-62.5+d,0]); PL[2]=gh(*PL[:2]); wv=ramp(f,3096,3104)
        for P,L_,i in((K,KL,0),(GP_,GL,2),(PI,PL,5)):
            p=walkloop('walk',f/30*1.12+i*.21)[0]; sd='R' if P is not K else 'L'; p=arm(p,'R' if P is K else 'L',(.12,-.80,-.25)); p=arm(p,'L' if P is K else 'R',(.38,-.12+.15*math.sin(f*.6+i),1),wv) if P is not PI else arm(arm(p,'L',(.93,-.25,.12)),'R',(.93,-.25,.12)); act(P,L_,math.pi,p,(say(f,'happyArcs') if P is K else 'happyArcs__' if P is GP_ else 'smug__'),.35*abs(math.sin(f*.33))*wv*(P is K))
        FZ(-99); [place4(COATS[i],coat_on(i,'LR'[i%2],(1.75,1.7,1.15,1.1,.55,.5)[i],.08*math.sin(f*.3+i))) for i in range(6)]
        lantern(tuple(K.hand('R')),math.pi,(.1*math.sin(f*.3),0),flick(f),300,(0,.9,0))
        for i,(q,o) in enumerate(zip(ALL,ALLL)):
            if abs(q.loc[0]-W_[0])<5.5 and abs(q.loc[1]+d-W_[1])<9: q.show(False); o.hide_render=True; continue
            follow(q,o,f,i,(0,d,0),0,i%3==0 and f>3096)
        faces({'*':'happyArcs_bigD_','may1':'happyArcs__','mom':'happyArcs__'}); q=WI.pose(f,stride(f*.10,STAND),W_,math.pi,(-3,20,14),4.2,soft=1.0,roll=.05*math.sin(f*.1)); SCF.set(f,q,4.2,math.pi,1.0,1.0); flk(f,(0,-44+d,10),(0,-40+d,8),(.6,.2,-2.6),.6,(0,-30,30)); SF.set((0,-30,40),A([.6,.2,-3.4])*f/30,(.6,.2,-3.4),(0,0,20),near=30,amount=.6); r['focus']=20; keylight((-12,-22+d,22),(0,-62+d,4),12000,'#ffd9a8',14); return r
    def cam(s,f): z=z_((0,-50)); return ck(f,[(3083,(.2,-50.5,z+4.6),(.0,-62,z+5.4),54),(3108,(-1.0,-34,z+8.5),(1.8,-72,z+17),58),(3148,(-1.5,20,z+28),(1.8,-66,z+31),60),(3191,(-.6,92,z+52),(.4,-6,z+60),60)],hand=.7)
