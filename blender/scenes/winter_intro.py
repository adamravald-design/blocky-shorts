# The first 8 seconds of "Somebody Has To Walk Winter Home". Told the way the "two kingdoms" short opens (style/reference_kingdoms_intro.md): whip to a bored face, one second of flight out over the whole
# world, the landmark acts on the word, the storm fills the glass, cut back to the same bored face. Pictures 0-239, 30 a second. Words: projects/winter/words.json.
KP=(0.0,-197.0); G['spot']=(*KP,4.6); G['frost']=(-58,14); G.setdefault('exp',.55); G.setdefault('fur',9000)
CUT=131                                                                           # picture where we are back with Klerk
# ==== world
src_=open(HERE+'/stills/winter_A.py',encoding='utf-8').read(); cut_=lambda a,b:src_[src_.index(a):src_.index(b)]
exec(compile(cut_('FAST=',"names=['dad'").replace("b=B(); b.v=list(map(tuple,q))","sel=np.hypot(px-KP[0],py-KP[1]).repeat(L_)>4.3; q=q[sel]; n=len(q)//L_; b=B(); b.v=list(map(tuple,q))"),'world','exec')); exec(compile(cut_('# ---- light: a hard','cam=bpy.data.cameras.new'),'light','exec'))
A=np.array; lerp=lambda a,b,u:np.asarray(a,float)*(1-u)+np.asarray(b,float)*u; NT=sc.world.node_tree; SKYR=[n for n in NT.nodes if n.bl_idname=='ShaderNodeValToRGB'][0]; SKYB=[n for n in NT.nodes if n.bl_idname=='ShaderNodeBackground']; SUNL=[o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='SUN'][0]
k0=gh(*KP); LEAVES=bpy.data.objects['leaves']
f_=open(HERE+'/film.py',encoding='utf-8').read(); A3=lambda *v:np.array(v,float); GD=dict(mouth=0.,soft=0.,gaze=(0,0),roll=0.,wind=.35); exec(compile('def gmix'+f_.split('def gmix')[1].split('\ndef ')[0],'gmix','exec'))
def noise1(t,s=0.0): return math.sin(t*1.7+s)*.5+math.sin(t*2.9+s*2.3+1)*.3+math.sin(t*4.7+s*1.1+2)*.2
def punch(f,a,n): u=(f-a)/n; return 0.0 if u<=0 or u>=1 else math.sin(math.pi*u**.6)**1.0
# ---- Klerk: a mug of cocoa with a striped straw, snow on his hair and shoulders
K=Person('kit',1.0,'KLERK'); MUGR=mat('mugr','#c23a2a',.35)[0]; MUGW=mat('mugw','#f4efe4',.4)[0]; COCO=mat('coco','#4a2413',.3)[0]; ICEM=mat('icem','#cfe6f8',.12)[0]; SNOWM,_n,_b=mat('snowm','#f2f6fc',.7); _b.inputs['Subsurface Weight'].default_value=.25; _b.inputs['Subsurface Radius'].default_value=(.2,.25,.35)
def mk(b,name,**k): return put(b.obj(name,**k),(0,0,0))[0]
def mug():
    b=B(); n=28; r=.46; h=.92
    for (z0,z1,ra,rb,m) in((0,.06,r*.92,r,MUGR),(.06,h-.1,r,r,MUGR),(h-.1,h,r,r*1.03,MUGW)): b.add([(math.cos(i*2*math.pi/n)*ra,math.sin(i*2*math.pi/n)*ra,z0) for i in range(n)]+[(math.cos(i*2*math.pi/n)*rb,math.sin(i*2*math.pi/n)*rb,z1) for i in range(n)],[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)],m)
    b.add([(math.cos(i*2*math.pi/n)*r*1.03,math.sin(i*2*math.pi/n)*r*1.03,h) for i in range(n)]+[(math.cos(i*2*math.pi/n)*r*.86,math.sin(i*2*math.pi/n)*r*.86,h) for i in range(n)]+[(math.cos(i*2*math.pi/n)*r*.86,math.sin(i*2*math.pi/n)*r*.86,.1) for i in range(n)],[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)]+[[n+i,n+(i+1)%n,2*n+(i+1)%n,2*n+i] for i in range(n)],MUGW); b.add([(math.cos(i*2*math.pi/n)*r*.92,math.sin(i*2*math.pi/n)*r*.92,0) for i in range(n)],[list(range(n))[::-1]],MUGR)
    for k in range(12): a=-1.35+k*2.7/11; b.box((-r-.02-math.cos(a)*.27,0,.46+math.sin(a)*.27),(.11,.15,.10),MUGR,(0,a,0))                                   # handle
    for k in range(3): b.box((0,-r-.005,.42),(.07,.03,.42),MUGW,(0,k*math.pi/3,0))                                                                       # a white star
    return mk(b,'mug')
MUG=mug(); MS=.84; b=B(); b.cone((0,0,0),.395,.02,COCO,28,r2=.395); COC=mk(b,'cocoa'); b=B(); [b.cone((0,0,k*.09),.055,.091,(MUGR,MUGW)[k%2],12,r2=.055) for k in range(22)]; STRAW=mk(b,'straw')
R.seed(77); b=B(); b.cone((0,0,.70),.40,.30,ICEM,14,r2=.33); [b.cone((math.cos(a)*.44,math.sin(a)*.44,.93),.05+.03*R.random(),-R.uniform(.25,.8),ICEM,7,r2=.006) for a in [i*.45+R.uniform(-.1,.1) for i in range(14)]]; [b.blob((math.cos(a)*.42,math.sin(a)*.42,.93),(.13,.13,.09),SNOWM,2,.3) for a in [i*.6 for i in range(11)]]; FROZEN=mk(b,'frozen')
def cap(seed,rx_,ry_,h,drop=.42):                                                    # a soft pile of snow, round, hanging a little over the edge
    r=np.linspace(0,1,22); a=np.linspace(0,2*math.pi,49); Rr,Aa=np.meshgrid(r,a,indexing='ij'); e=1-.05*np.sin(Aa*2+seed)-.025*np.sin(Aa*5+seed*2); X,Y=Rr*np.cos(Aa)*e,Rr*np.sin(Aa)*e; q=fbm(X*2.2+seed+9,Y*2.2+9,4,seed)-.5; q2=fbm(X*6+seed,Y*6+3,3,seed+4)-.5; Zz=h*np.sqrt(np.clip(1-Rr**2.6,0,1))*(1+1.1*q)+.10*q2*(1-Rr**4)-drop*np.clip((Rr-.6)/.4,0,1)**1.6*(1+1.2*q); return grid('cap%d'%seed,X*rx_,Y*ry_,Zz,SNOWM)
ex=lambda x,y,z,s=1:(lambda M:(M.__setitem__((slice(0,3),3),(x,y,z)),M)[1])(np.diag([s,s,s,1.0]))
HT=max((o.matrix_world@V(c)).z for o in K.obs for c in o.bound_box) if K.obs else 6.0
CAPH=cap(3,.94,.94,.47,.36); CAPL=cap(5,.52,.54,.17,.10); CAPR=cap(8,.52,.54,.19,.10); b=B(); b.blob((0,0,0),(1,1,.8),SNOWM,2,.5); CLM=b.obj('clump'); CLUMP=[(put(CLM,(0,0,0))[0],R.uniform(0,6.28),R.uniform(.5,1.1),R.uniform(.09,.24),R.uniform(1.5,3.6)) for _ in range(22)]
HEADTOP=G.get('headtop',1.42)
K.add('head',CAPH,ex(0,.05,HEADTOP)); K.add('armL',CAPL,ex(.5,0,.0)); K.add('armR',CAPR,ex(-.5,0,.0))
EXTRA0={id(e[1]):e[2].copy() for e in K.extra}
# ---- the town: everybody is a copy of one of seven people; each has their own small life
names=['dad','dadout','mom','girl','tobias','may1','may2']; PEOPLE=[]; CP={}
class Extra_:
    def __init__(s,P,loc,yaw,k,i): s.P,s.loc,s.yaw,s.k,s.i=P,np.array(loc,float),yaw,k,i; s.parts=[(j,o.copy()) for j,L in P.parts.items() for o in L]; [col.objects.link(o) for _,o in s.parts]; s.ph=(i*2.399)%6.283; s.rz=(i*.618)%1
    def pose(s,p,dloc=(0,0,0),dyaw=0.0,up=0.0):
        s.P.k=s.k; l=s.loc+np.array(dloc,float); l[2]=gh(l[0],l[1])-.04+up; J=s.P.solve(p,l,s.yaw+dyaw)
        for j,o in s.parts: o.matrix_world=mu.Matrix(J[j].tolist())
    def show(s,v): [setattr(o,'hide_render',not v) for _,o in s.parts]
R.seed(9)
for n in names: CP[n]=Person(n); CP[n].setface('worried__')
S1=[]; S2=[]
for sd in(-1,1):
    for row in range(4):
        y=-168+R.uniform(0,3)
        while y<-30: x=sd*(11+row*3.9+R.uniform(-1.5,1.5)+2.2*math.sin(y*.09+row)); n=R.choice(names); s=R.uniform(.9,1.08)*(.72 if n=='girl' else 1); S1.append(Extra_(CP[n],(x,y,0),math.pi+sd*.55*(1 if R.random()<.8 else 2.2)+R.uniform(-.3,.3),s,len(S1))); y+=R.uniform(3.1,7.5)
    for row in range(3):
        y=-191+row*2.2+R.uniform(0,1)
        while y<-132: n=R.choice(names); s=R.uniform(.92,1.08)*(.72 if n=='girl' else 1); S2.append(Extra_(CP[n],(sd*(5.4+(y+191)*.11+row*3.5+R.uniform(-.7,.7)),y,0),-sd*(.35+.3*R.random()),s,500+len(S2))); y+=R.uniform(3.2,5.2)
for n in names: CP[n].show(False)
# ---- Winter
GK=4.2; GI=winter_giant(GK); g1=gh(4,46)
def gp(foot,sh,hd,look,L_,R_,**k): return dict(foot=A(foot,float),shoulder=A(sh,float),headp=A(hd,float),look=A(look,float),hands={'L':L_,'R':R_},**k)
hnd=lambda w,z,y,c,el=None,**k:dict(w=A(w,float),z=A(z,float),y=A(y,float),curl=c,**({'el':A(el,float)} if el is not None else {}),**k)
GRIP=(24.5,-13.5,44)
P0=gp((44,66,g1-6),(43,58,28),(41,52,32),(0,-150,20),hnd((60,50,10),(0,-.3,-1),(-.9,0,0),'claw'),hnd((38,34,42),(-.6,-.6,.3),(0,.9,.2),'relax',(60,60,20)))
P1=gp((42,60,g1-4),(38,50,36),(33,42,41),(0,-150,22),hnd((58,44,14),(0,-.3,-1),(-.9,0,0),'claw'),hnd((26,10,45),(-.35,-.9,.1),(.9,-.1,.1),(.5,.6,.6,.6,.3),(34,36,30)))
P2=gp((20,48,g1-1),(16,40,g1+10.2*GK),(8,30,g1+11.0*GK),(0,-190,8),hnd((38,34,20),(0,-.4,-.9),(-.9,-.1,0),'claw'),hnd((12,6,36),(-.2,-.9,-.1),(.6,-.2,-.5),(.3,.35,.35,.4,.2),(10,36,20)))
P3=gp((9,40,g1),(6,27,g1+10.6*GK),(2,12,g1+11.0*GK),(0,-197,6),hnd((30,16,24),(-.1,-.7,-.7),(0,-.5,.85),'relax'),hnd((-6,-10,52),(-.1,-.8,.5),(0,-.6,-.7),(.1,.1,.1,.15,.1),(-26,30,40),spread=1.25))
P4=gp((8,30,g1),(4,12,g1+9.2*GK),(1,-6,g1+8.9*GK),(0,-197,6),hnd((26,2,22),(-.1,-.8,-.6),(0,-.5,.85),'relax'),hnd((-9,-32,6.5),(-.12,-.97,-.18),(0,-.15,-.98),(.05,.02,.02,.05,.1),(-30,10,34),spread=1.35))
P5=gp((8,28,g1),(4,9,g1+9.4*GK),(1,-10,g1+9.4*GK),(0,-197,6),hnd((26,0,23),(-.1,-.8,-.6),(0,-.5,.85),'relax'),hnd((-9,-32,6.3),(-.12,-.97,-.18),(0,-.15,-.98),(.2,.2,.2,.2,.15),(-30,10,34),spread=1.2))
K1=[(30,P0),(47,P1),(68,P2),(82,P3),(90,P4),(96,P4),(131,P5)]
sx,sy=4.0,-116.0; g2=gh(sx,sy)
def low(y,z,look,hand,curl,**k): return gp((sx+2,sy+12,g2-1),(sx+4,sy-23,g2+z+4),(sx-12.5,sy+y+8,g2+z),look,hnd(hand,(-.40,-.42,-.82),(-.30,-.75,.55),curl,(hand[0]+16,hand[1]+26,hand[2]+20),size=.8),hnd((sx-27,sy-10,g2+13),(.1,-.25,-1),(.9,-.1,0),'claw'),**k)
FACE=(KP[0],KP[1]-2,k0+7)
Q0=low(-26,74,FACE,(28,-160,40),'relax',roll=.16); Q1=low(-34,38,FACE,(24,-166,34),'relax',roll=.10); Q2=low(-37,33.5,FACE,(12,-182,33),'point',roll=.04); Q3=low(-38,32.5,FACE,(8.5,-187,g2+25),'point',roll=-.03); Q4=low(-39,32,FACE,(7.4,-187.5,g2+23.3),'point',roll=-.05); Q5=low(-38.5,32.6,FACE,(15.5,-184,g2+25.5),'point',roll=-.10)
K2=[(131,Q0),(146,Q0),(172,Q1),(186,Q2),(200,Q3),(205,Q4),(207,Q4),(221,Q5),(240,Q5)]
def ease(u,kind='s'): u=clamp(u); return u*u*(3-2*u) if kind=='s' else u*u if kind=='in' else 1-(1-u)**3
def gkeys(f,KS,kinds={}):
    if f<=KS[0][0]: return KS[0][1]
    for (a,p),(b,q) in zip(KS,KS[1:]):
        if f<=b: return gmix({**GD,**p},{**GD,**q},ease((f-a)/(b-a),kinds.get(b,'s')))
    return KS[-1][1]
FSN=[o for o in bpy.data.objects if o.name.startswith('G_f') and 'snow' in o.name]   # the snow on his fingers is flat below: hidden when we look up at them
NECK=[o for n,o in GI.o.items() if n.startswith('neck')]
def giant(f):
    p=dict(gkeys(f,K1,{90:'in',96:'s'}) if f<CUT else gkeys(f,K2,{205:'in',172:'s'})); t=f/30
    for k,a in(('shoulder',.5),('headp',.8)): p[k]=np.asarray(p[k],float)+A([noise1(t*.8,1),noise1(t*.7,4),noise1(t*1.1,7)])*a
    if f>=CUT: p['look']=np.asarray(p['look'],float)
    for o in FSN: o.hide_render=f>=CUT
    GI.pose(**p,t=t)
    if f>=186:                                                                    # the tip of his finger goes exactly where it should
        T_=[(186,(6,-193.5,k0+18)),(200,(1.3,-196.4,k0+8.6)),(205,(.25,-196.9,k0+6.0)),(207,(.25,-196.9,k0+5.85)),(214,(3.2,-195,k0+9.5)),(222,(5.2,-193,k0+11.5)),(241,(5.5,-192.8,k0+11.9))]; i=max(0,min(len(T_)-2,sum(f>=q[0] for q in T_)-1)); (a_,u_),(b_,v_)=T_[i],T_[i+1]; tgt=lerp(u_,v_,ease((f-a_)/(b_-a_),'in' if b_==205 else 's')); w_=ramp(f,186,199); h=dict(p['hands']); l=dict(h['L'])
        for _ in range(3): l['w']=np.asarray(l['w'],float)+(tgt-GI.J['L']['tips'][3])*w_; h['L']=l; p['hands']=h; GI.pose(**p,t=t)
        if G.get('say'): tell('%d finger misses by %.2f, wrist %.2f'%(f,np.linalg.norm(GI.J['L']['tips'][3]-tgt),GI.J['L']['miss']))
    SHO,HD=np.asarray(p['shoulder'],float),np.asarray(p['headp'],float)
    for o in NECK: o.matrix_world=mu.Matrix.Translation(V(tuple(SHO*.55+HD*.45)))@mu.Matrix.Scale(GK*.85,4)
# ---- Klerk's acting
def klerk(f):
    t=f/30; p=rest(); wide=f<CUT; fc='mouthSmall__'; b_=lambda a:a<=f<a+4
    br=math.sin(t*2.2)*.8
    if wide:                                                                      # sips, slowly, not impressed
        sip=.5+.5*math.sin(t*4.2-1); p=lean(p,2+br+1.5*sip); p=arm(p,'R',(.02,-.93,-.22+.05*sip)); p=arm(p,'L',(.10,-.06+.03*br,-1)); p=head(p,0,4+3*sip+(0 if f>4 else 5*(1-f/4))); fc='mouthSmall_'+'_'+('b' if b_(9) else ''); straw=1.0; tip=0.0
    else:
        g=f-CUT; dn=ramp(f,134,142)-ramp(f,170,178); q=ramp(f,146,154); back=ramp(f,166,173); tip=(q-back)*3.0+punch(f,154,5)*.12*(1 if f<160 else 0); hit=punch(f,205,9); lookup=ramp(f,177,184)-ramp(f,196,201)
        shk=math.sin(f*2.6)*.03*(ramp(f,154,156)-ramp(f,163,165)); p=lean(p,2+br-3*lookup+7*hit); p=arm(p,'R',(.06,-.93,-.20+shk*2.5+.20*tip/2.75-.35*back)); p=arm(p,'L',(.10,-.05,-1)); p=head(p,-10*dn+8*lookup,17*dn-15*lookup+15*hit); p['up']=-.16*hit; straw=0.0
        fc=('neutralTalk__d' if f<150 else 'mouthSmall__d' if f<170 else 'mouthSmall__' if f<177 else 'shock__u' if f<197 else 'shock__' if f<205 else 'holdTight__' if f<213 else 'smug__'); fc=fc if not(b_(173) or b_(222)) else (fc.rstrip('ud')+'b' if not fc.startswith(('holdTight','smug')) else 'deadpan__')
    K.setface(fc); loc=(KP[0],KP[1],k0-.05); yaw=.10; K.solve(p,loc,yaw); K.apply(); J=K.J
    H=K.hand('R'); fw=rz(yaw)@A([0,-1.,0]); c=H+fw*.30+A([0,0,-.52]); T=fr_(rz(yaw+.25)@rx(0),c); pv=fr_(I3,(0,0,.46)); T=T@pv@fr_(ry(-tip),(0,0,0))@np.linalg.inv(pv)@np.diag([MS,MS,MS,1.]); m=lambda M:mu.Matrix(M.tolist()); MUG.matrix_world=m(T); COC.matrix_world=m(T@fr_(I3,(0,0,.74))); COC.hide_render=not wide; FROZEN.matrix_world=m(T); FROZEN.hide_render=wide
    MH=J['head']; mouth_=(MH@A([0,-.70,G.get('mouthz',.34),1]))[:3]; a_=(T@A([.05,.05,.2,1]))[:3]; d=mouth_-a_; Ls=np.linalg.norm(d)
    if wide: STRAW.matrix_world=mu.Matrix.Translation(V(tuple(a_)))@V(tuple(d)).to_track_quat('Z','Y').to_matrix().to_4x4()@mu.Matrix.Diagonal((1,1,Ls/1.98,1))
    else: STRAW.matrix_world=m(T@fr_(ry(.32)@rx(-.12),(.02,.03,.35))@np.diag([1,1,.72,1.]))
    CAPH.hide_render=f>=205; top=(J['head']@A([0,0,HEADTOP+.15,1]))[:3]                       # the tap knocks the snow off his hair
    for o,a_,v_,s_,up in CLUMP:
        u=(f-204.5)/30; o.hide_render=not(0<u<1.2)
        if o.hide_render: continue
        z=top[2]+up*u-9.8*1.5*u*u; gz=k0+.05; o.location=(top[0]+math.cos(a_)*(.35+v_*2.6*u),top[1]+math.sin(a_)*(.35+v_*2.6*u),max(gz,z)); o.scale=(s_,)*3; o.rotation_euler=(u*5*v_,u*4,a_)
    return H
def fr_(R_,t): o=np.eye(4); o[:3,:3]=R_; o[:3,3]=t; return o
# ---- everybody else
def crowd_(f):
    t=f/30; one=f<CUT
    if crowd_.last!=one: [q.show(one) for q in S1]; [q.show(not one) for q in S2]; crowd_.last=one
    if one:
        fk='worried__' if f<54 else 'shock__' if f<92 else 'scream__'
        for n in names: CP[n].setface(fk)
        for q in S1:
            sd=1 if q.loc[0]>0 else -1; dl=q.rz*7; a=ramp(f,54+dl,60+dl); b_=ramp(f,91+dl*.5+(q.loc[1]*-.05),99+dl*.5+(q.loc[1]*-.05)); p=rest(); s_=math.sin(t*1.6+q.ph); p=lean(p,-6*a+9*b_+s_*1.0,s_*1.6,s_*3); p=head(p,s_*7*(1-a),-7*a); p=arm(p,'L',(.12,-.1+.1*s_,-1)); p=arm(p,'R',(-.12*-1,-.1-.1*s_,-1))
            if b_>0: w=ramp(f,91+dl*.5+q.loc[1]*-.05,95+dl*.5+q.loc[1]*-.05); p=arm(p,'L',(.45,-.35,.9),w); p=arm(p,'R',(.45,-.35,.9),w)
            hop=punch(f,54+dl,9)*.55+punch(f,91+dl*.5+q.loc[1]*-.05,10)*.8; q.pose(p,(sd*4.5*b_,-2.2*a-7*b_,0),0,hop)
    else:
        fk='worried__' if f<150 else 'shock__' if f<190 else 'hollowShock__'
        for n in names: CP[n].setface(fk)
        for q in S2:
            sd=1 if q.loc[0]>0 else -1; near=math.exp(-((q.loc[1]+191)/26)**2); dl=q.rz*4; g=0; hop=0; st=0
            for a0 in(135,142,149): u=ramp(f,a0+dl*.5,a0+5+dl*.5); g+=u/3; hop+=punch(f,a0+dl*.5,5)*.16; st+=punch(f,a0+dl*.5,5)*(1 if a0!=142 else -1)
            s_=math.sin(t*9+q.ph)*.6; p=rest(); a=ramp(f,150,158); p=lean(p,-4-7*a,s_*(1+a)); p['lL']=rx(.32*st); p['lR']=rx(-.32*st); p=arm(p,'L',(.25,-.75,.25+.1*s_),.35+.65*a); p=arm(p,'R',(.25,-.75,.3-.1*s_),.35+.65*a); p=head(p,sd*-8*(1-a),-12*a); q.pose(p,(sd*5.6*g*(.35+.65*near),3.0*g*near,0),0,hop)
crowd_.last=None
# ---- snow and leaves in the air
b=B(); rg=np.random.default_rng(3); SH=130.0
for i in range(1900): x,y,z=rg.uniform(-70,70),rg.uniform(-6,190),rg.uniform(0,SH); r_=rg.uniform(.10,.26); b.blob((x,y,z),(r_,r_,r_),FLAKE,1,.3)
me=b.obj('far flakes'); FARF=[put(me,(0,0,0))[0] for _ in(0,1)]; b=B(); NH=26.0
for i in range(2300): x,y,z=rg.uniform(-16,16),rg.uniform(-204.0,-166),rg.uniform(0,NH); r_=rg.uniform(.022,.06); b.blob((x,y,z),(r_,r_,r_),FLAKE,1,.3)
me=b.obj('near flakes'); NEARF=[put(me,(0,0,0))[0] for _ in range(4)]; b=B(); b.blob((0,0,0),(1,1,1),FLAKE,1,.3); fm_=b.obj('one flake'); OWN=[(put(fm_,(0,0,0))[0],rg.uniform(0,1),rg.uniform(0,6.28),rg.uniform(0,1)**.5*2.2,rg.uniform(.03,.062),rg.uniform(.8,1.2)) for _ in range(150)]
AIR=[]
for m_ in LEAF: b=B(); b.add([(q_[0],q_[1]*.9,.18*q_[0]**2) for q_ in MAPLE],[list(range(len(MAPLE)))],m_); AIR.append(b.obj('air'+m_.name))
LV=[(put(AIR[i%3],(0,0,0))[0],rg.uniform(-1,1),rg.uniform(0,1),rg.uniform(0,1),rg.uniform(0,6.28,3),rg.uniform(.7,1.4)) for i in range(170)]
CB=k0+7.7                                                                         # underside of his own cloud
def air_(f):
    t=f/30; one=f<CUT
    for k,o in enumerate(FARF): o.location=(3*math.sin(t*.7),-2*t,(-7*t)%SH-SH*k); o.hide_render=not one
    for k,o in enumerate(NEARF): sp=(5.2,6.6)[k//2]; o.location=((2.0,-1.3)[k//2]*math.sin(t*1.1+k//2),(0,3.1)[k//2]-.25*t,(-sp*t)%NH-NH*(k%2)+k0-1); o.hide_render=one
    for o,u,a,r_,s,v in OWN:
        z=(u-t*.42*v)%1; o.hide_render=not one; o.location=(KP[0]+math.cos(a+t*.5)*r_+.15*math.sin(t*3+a),KP[1]+math.sin(a+t*.5)*r_,k0+z*(CB-k0)); o.scale=(s,)*3
    gust=ramp(f,92,112)
    for o,x,u,v_,ph,s in LV:
        o.hide_render=not one; z=(v_*34-t*2.2*s-0)%34; y=-268+u*230-gust*(f-92)*1.7; d=max(3,y+275); o.location=(x*(5+d*.42)+1.6*math.sin(t*1.3+ph[0])+gust*4*math.sin(ph[1]),y,k0+z+gust*6*math.sin(t*3+ph[2])); o.rotation_euler=(ph[0]+t*2.1*s,ph[1]+t*1.4,ph[2]+t*.8); o.scale=(.20*s,)*3
        if abs(o.location[0]-KP[0])<3.4 and abs(o.location[1]-KP[1])<14 and f<60: o.hide_render=True
# ---- the camera
def rot_(eye,tgt,roll=0.0): return np.array((V(tuple(np.asarray(tgt,float)-np.asarray(eye,float))).to_track_quat('-Z','Y').to_matrix()@mu.Matrix.Rotation(roll,3,'Z')))
def camera(f):
    t=f/30
    if f<CUT-.5:
        s=clamp((f-13.5)/35); u=(1-(1-s)**3.2)*smooth(clamp((f-13.5)/7)) if f>13.5 else 0.0
        D=math.exp(math.log(6.9)*(1-u)+math.log(70)*u)*(1-.012*min(f,14)/14); el=math.radians(-3.5+22.5*u**.8); az=math.radians(-7*(1-u)+2.2*u); c=A([KP[0],KP[1],k0+4.35]); eye=c+D*A([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])
        R0=rot_(eye,A([-.15,-197,k0+5.0])); R1=rot_(A([3,-262,24]),A([0,0,57])); Rm=slerp(R0,R1,u); dip=math.radians(-7.0)*math.sin(math.pi*clamp(u)); Rm=Rm@rx(dip)
        w=ease((f-52)/76,'s'); eye=eye+A([-2.0,66,9])*w; Rm=slerp(Rm,rot_(eye,A([2.5,0,47])),w*.95)
        if f<4: q=(1-f/4)**2; Rm=Rm@ry(-.62*q)@rz(.34*q)@rx(.10*q)
        q=math.exp(-(f-90)/7) if f>=90 else 0; sh=.012*q+.0035*ramp(f,96,128); Rm=Rm@rx(sh*math.sin(f*2.3))@ry(sh*math.sin(f*1.9+1))@rz(sh*.6*math.sin(f*2.7+2)); return eye+A([.05*noise1(t),0,.05*noise1(t,3)]),Rm,math.radians(60)
    g=f-CUT; w=ease(g/40,'out')*.6+g/109*.4; eye=lerp((1.5,-206.2,k0+3.7),(.75,-209.6,k0+3.35),ramp(f,140,196)); tg=lerp((-.55,-197,k0+4.9),(-.6,-170,k0+13.4),ramp(f,140,196)); eye=lerp(eye,(.5,-206.9,k0+3.7),ramp(f,206,250)*.8); q=punch(f,205,10)*.010; Rm=rot_(eye,tg,.012*noise1(t,2))@rx(q*math.sin(f*2.6))
    if f<CUT+4: q=(1-g/4)**2 if g>0 else 1; Rm=Rm@ry(.22*q)
    return eye+A([.05*noise1(t,5),0,.04*noise1(t,8)]),Rm,math.radians(56)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); cam.sensor_fit='VERTICAL'; cam.clip_end=6000; cam.clip_start=.12; sc.camera=co
# ---- one picture
SKY1=[(.50,.62,.74),(.235,.36,.56),(.060,.135,.30)]; SKY2=[(.62,.68,.76),(.42,.50,.61),(.25,.32,.43)]
def frame(f):
    t=f/30; one=f<CUT; giant(f); GI.show(True) if one or f>144 else GI.show(True); giant(f); H=klerk(f); crowd_(f); air_(f)
    st=ramp(f,92,128) if one else 1.0; fy=lerp(-22,-238,clamp((f-90)/40)**.9) if f>90 else -22; a=min(-58,fy-26) if f>90 else -58; b_=min(14,fy+10) if f>90 else 14
    if not one: a,b_=-900,-800
    front_at(a,b_); LEAVES.hide_render=not one
    for i,k in enumerate(sorted(range(3),key=lambda i:SKYR.color_ramp.elements[i].position)): SKYR.color_ramp.elements[k].color=(*lerp(SKY1[i],SKY2[i],st*(.75 if one else 1)),1)
    SUNL.data.energy=lerp(6.5,3.4,st*(.6 if one else 1)); SUNL.data.color=tuple(lerp(srgb('#ffdcb0')[:3],srgb('#e4ecfa')[:3],st)); SUNL.data.angle=lerp(.6,6,st)*D2; V_=[]
    if one:
        c=(KP[0]+.12*math.sin(t*1.3),KP[1],CB+.55); ball=[((c[0]+x,c[1]+y,c[2]+z+.05*math.sin(t*2+i)),r_) for i,(x,y,z,r_) in enumerate(((0,0,.1,1.45),(-1.45,.1,-.05,1.05),(1.5,-.1,0,1.1),(.65,.2,.65,1.05),(-.7,-.1,.55,1.0),(2.35,0,-.2,.65),(-2.3,.1,-.2,.6)))]
        V_.append(dict(kind='many',balls=ball,lo=(c[0]-3.6,c[1]-2.0,c[2]-1.7),hi=(c[0]+3.6,c[1]+2.0,c[2]+2.4),t=t,move=(.0,.0,-.12),scale=2.3,amount=1.0,soft=2.1,rag=1.5,k=3.4,steps=26,lit=(1.25,1.15,1.02),shade=(.36,.43,.55),sd=.5,dark=1.7))
        if f<60: V_.append(dict(kind='column',c=(H[0],H[1]-.3,H[2]+.35),H=1.7,r=.34,wind=(.35,.1),lo=(H[0]-.7,H[1]-1,H[2]+.3),hi=(H[0]+1.1,H[1]+.6,H[2]+2.1),t=t,move=(0,0,-1.6),scale=.75,amount=.9,k=1.5,steps=16,lit=(1.1,1.02,.95),shade=(.6,.62,.66)))
        for f0,c,r_,n in((42,(29,-12,43),9,20),(90,(-10,-42,5),26,60)):
            if f0<=f<f0+n: u=(f-f0)/n; e=1-(1-u)**2.6; R_=r_*(.25+.9*e); V_.append(dict(kind='puff',c=(c[0],c[1]-4*e,c[2]+R_*.35),r=(R_*1.25,R_,R_*.72),lo=(c[0]-R_*1.3,c[1]-4-R_,max(c[2]-R_*.5,-2)),hi=(c[0]+R_*1.3,c[1]+R_,c[2]+R_*1.25),t=t,move=(0,0,-.35),scale=r_*.55,amount=1-u**1.5,soft=1.6,rag=3.0,k=.34,steps=30,lit=(1.2,1.12,1.02),shade=(.40,.48,.60)))
        if f>90: V_.append(dict(kind='wall',y=fy,h=lerp(16,30,clamp((f-90)/30)),len=120,z0=-1,lo=(-75,-300,-3),hi=(75,-24,46),t=t,move=(0,.55,-.12),scale=17,amount=1.0,k=.11,steps=44,lit=(1.12,1.10,1.08),shade=(.44,.53,.67),sd=5))
    else: V_.append(dict(kind='wall',y=-190,h=9,len=260,z0=-1,lo=(-45,-186,-1),hi=(45,-90,9),t=t,move=(0,.4,-.05),scale=13,amount=.5,k=.028,steps=26,lit=(.95,.98,1.04),shade=(.5,.58,.70),sd=4))
    hz=dict(c=tuple(lerp((.60,.70,.82),(.60,.68,.79),st)),d=float(lerp(2300,900 if one else 950,st)),h=160,skyk=.55); lens=ramp(f,120,130) if one else 1-ramp(f,CUT,CUT+9); return dict(haze=hz,vols=V_,focus=8 if f<16 or not one else 30,grade=dict(lens=lens*(1.0 if one else .75) if lens>0 else 0,exp=.55 if one else .5,sat=.92 if one else 1.04))
