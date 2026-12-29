# Shared by all shots of "40 People Couldn't Find Him": night, dawn and day skies, the boy in his pajamas, the rancher, Buford, the searchers with their lamps, the helicopter.
exec(compile(open(HERE+'/scenes/deep_lib.py',encoding='utf-8').read(),'deep_lib','exec')); exec(compile(open(HERE+'/quad.py',encoding='utf-8').read(),'quad','exec')); from scipy.interpolate import PchipInterpolator as PI_
WORDS[:]=json.load(open(HERE+'/../projects/lost/words.json'))['words']; cam.clip_end=400000; G['sat']=1.12
_s=open(HERE+'/scenes/sky_lib.py',encoding='utf-8').read(); exec(compile('def glowmat'+open(HERE+'/scenes/deep_things.py',encoding='utf-8').read().split('def glowmat')[1].split('\nclass Glow')[0],'gm','exec')); exec(compile(_s[_s.index('class Stars:'):_s.index('NOHAZE=')],'stars','exec')); exec(compile(_s[_s.index('def smoke('):],'smoke','exec'))
ground_h=gz; gh=G0; exec(compile(lib('class Patch','# ---- frost'),'patch','exec')); exec(compile(lib('class Copy','NAMES=['),'copy','exec'))
XT=[]; _trk=tracked
def tracked(): return _trk()+[o for o in XT if not o.hide_render]
# ==== the sky: three colours one above the other, a glow where the sun or the moon stands
_g=sc.world.node_tree; _tc=node(_g,'ShaderNodeTexCoord'); _sp=node(_g,'ShaderNodeSeparateXYZ'); _g.links.new(_tc.outputs['Generated'],_sp.inputs[0]); SR=node(_g,'ShaderNodeValToRGB'); _e=SR.color_ramp.elements; _e[0].position=.0; _e[1].position=.60; _e.new(.16); _g.links.new(M2(_g,'MULTIPLY_ADD',_sp.outputs[2],1.0,.02),SR.inputs[0])
_dv=node(_g,'ShaderNodeVectorMath',operation='DOT_PRODUCT'); _g.links.new(_tc.outputs['Generated'],_dv.inputs[0]); _pw=M2(_g,'POWER',M2(_g,'MAXIMUM',_dv.outputs['Value'],0.0),9.0); GLP=_pw.node; _sg=node(_g,'ShaderNodeMix',data_type='RGBA'); _g.links.new(_pw,_sg.inputs[0]); _sg.inputs[6].default_value=(0,0,0,1); _sg.inputs[7].default_value=(1,.6,.3,1); _ad=mixc(_g,1.0,SR.outputs[0],_sg.outputs[2],'ADD'); _g.links.new(_ad,_mx.inputs[7])
def skyset(hor,mid,top,gain,gc='#000000',gd=(0,1,.1),gk=0.,p=9.,mixd=1.0):          # hor, mid, top: colours from the horizon up; gc, gd, gk, p: colour, direction, strength and narrowness of the glow
    for e_,c in zip(SR.color_ramp.elements,(hor,mid,top)): e_.color=srgb(c) if isinstance(c,str) else (*c,1)
    g=A(srgb(gc)[:3] if isinstance(gc,str) else gc)*gk; _sg.inputs[7].default_value=(*g,1); _dv.inputs[1].default_value=tuple(nrm(A(gd,float))); GLP.inputs[1].default_value=p; _mx.inputs[0].default_value=mixd; WB.inputs[1].default_value=gain
def sunset_(d,e,c,ang=.6): SUNO.data.energy=e; SUNO.data.color=srgb(c)[:3] if isinstance(c,str) else c; SUNO.data.angle=ang*D2R; SUNO.rotation_euler=V(tuple(-nrm(A(d,float)))).to_track_quat('-Z','Y').to_euler()
MOOND=nrm((-.34,-.90,.26))
NHZ=dict(c=(.030,.050,.092),d=1500,h=130,skyk=.55)
def night(k=1.0,d=MOOND,e=1.15,amb=1.0):                                            # moonlight; k: brightness of the whole
    skyset((.040,.068,.125),(.016,.032,.078),(.005,.011,.034),1.0*k*amb,'#8fb0e8',d,.05,30.); sunset_(d,e*k,(.52,.70,1.0),.45); return dict(NHZ,c=tuple(A(NHZ['c'])*k))
def dawn(u,d=(-.80,-.36,.13)):                                                     # u: 0 = first grey, .5 = pink, 1 = the sun stands over the hills
    q=lambda *K_:tuple(np.array([np.interp(u,(0,.5,1),[c[i] for c in K_]) for i in range(3)])); skyset(q((.10,.13,.20),(.62,.36,.30),(.98,.66,.42)),q((.05,.08,.15),(.24,.26,.42),(.42,.52,.70)),q((.018,.034,.082),(.07,.12,.28),(.13,.26,.52)),1.0,'#ff9a50',(d[0],d[1],.03),.15+.75*u,7.); sunset_(d,.25+5.2*u**1.3,q((.62,.74,1.),(1,.62,.44),(1,.72,.46)),1.2); return dict(c=q((.10,.14,.21),(.46,.32,.32),(.80,.60,.46)),d=1500,h=140,skyk=.5)
DAYD=(.42,.62,.60)
def noon(e=4.6,d=DAYD): day(.95,e,d); return dict(c=(.66,.74,.84),d=3400,h=200,skyk=.30)
def dusk(u,d=(.86,.38,.10)):                                                       # u: 0 = golden, .5 = red, 1 = dark blue
    q=lambda *K_:tuple(np.array([np.interp(u,(0,.5,1),[c[i] for c in K_]) for i in range(3)])); skyset(q((1.0,.62,.34),(.66,.26,.20),(.050,.078,.14)),q((.46,.48,.60),(.24,.17,.32),(.018,.034,.080)),q((.12,.22,.46),(.05,.08,.22),(.005,.012,.036)),1.0,'#ff7a30',(d[0],d[1],.02),1.0*(1-u)**.8+.02,6.); sunset_(d,5.0*max(0,1-u*1.6)**1.4+.02,q((1,.66,.38),(1,.42,.22),(.6,.7,1.)),1.4); return dict(c=q((.78,.52,.36),(.34,.18,.20),(.032,.052,.095)),d=1500,h=140,skyk=.5)
ST=Stars()
def moonball():
    m=bpy.data.materials.new('moonm'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); t=node(n,'ShaderNodeTexEnvironment'); t.image=bpy.data.images.load(G['dir']+'/space/moon.jpg',check_existing=True); tc=node(n,'ShaderNodeTexCoord'); n.links.new(tc.outputs['Object'],t.inputs[0]); em=node(n,'ShaderNodeEmission',i_Strength=2.6); n.links.new(mixc(n,1.0,t.outputs[0],srgb('#fff3da'),'MULTIPLY'),em.inputs[0]); n.links.new(em.outputs[0],node(n,'ShaderNodeOutputMaterial').inputs[0]); m.cycles.emission_sampling='NONE'; b=B(); b.blob((0,0,0),(1,1,1),m,4,0); o=mk(b,'moon'); o.visible_shadow=o.visible_diffuse=o.visible_glossy=False; o.hide_render=True; HIDE.append(lambda f:setattr(o,'hide_render',True)); return o,em
MOONO,MOONE=moonball()
def moon(eye,d,size=1.6,k=1.0,R0=60000.): MOONO.hide_render=False; MOONO.location=tuple(A(eye,float)+nrm(A(d,float))*R0); MOONO.scale=(R0*math.tan(size*D2R),)*3; MOONE.inputs[1].default_value=2.6*k       # size: half the angle in degrees; bigger than the real one, as in every film
def stars(eye,a=1.0,turn=0.0): ST.pose(eye,a); ST.o.rotation_euler=(turn*.6,0,turn)
# ==== people
def bodymat(name,c,c2=None,kind='plain'):                                          # cloth; kind 'plaid' or 'plain'
    m,nt,b=mat(name,c,.9); L=nt.links; b.inputs['Sheen Weight'].default_value=.12; tc=node(nt,'ShaderNodeTexCoord'); s=node(nt,'ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],s.inputs[0]); n=node(nt,'ShaderNodeTexNoise',i_Scale=26,i_Detail=3); L.new(tc.outputs['Object'],n.inputs['Vector']); bp=node(nt,'ShaderNodeBump',i_Strength=.25,i_Distance=.03); L.new(n.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
    if kind=='plaid':
        st=lambda x,w,k=2.6,o=0.0:M2(nt,'LESS_THAN',M2(nt,'FRACT',M2(nt,'MULTIPLY_ADD',x,k,o)),w); xy=M2(nt,'ADD',s.outputs[0],s.outputs[1]); a=M2(nt,'MULTIPLY',M2(nt,'ADD',st(xy,.45),st(s.outputs[2],.45)),.5); th=M2(nt,'MAXIMUM',st(xy,.05,2.6,.25),st(s.outputs[2],.05,2.6,.25)); L.new(mixc(nt,M2(nt,'MULTIPLY',th,.55),mixc(nt,a,srgb(c),srgb(c2)),srgb('#f3e3c4')),b.inputs['Base Color'])
    return m
def star5(b,c,r,m,ax='-y',turn=0.0,th=.03):                                        # a sewn star
    P=[]; 
    for i in range(10): a=math.pi/2+i*math.pi/5+turn; q=r*(1 if i%2==0 else .46); P.append((q*math.cos(a),q*math.sin(a)))
    R_={'-y':lambda x,z,h:(x,-h,z),'+y':lambda x,z,h:(-x,h,z),'+x':lambda x,z,h:(h,x,z),'-x':lambda x,z,h:(-h,-x,z)}[ax]; vs=[tuple(A(c)+A(R_(x,z,h))) for h in(0,th) for x,z in P]+[tuple(A(c)+A(R_(0,0,th*1.6)))]; b.add(vs,[[i,(i+1)%10,10+(i+1)%10,10+i] for i in range(10)]+[[10+i,10+(i+1)%10,20] for i in range(10)],m)
class Kid(Person):                                                                 # a two-year-old has a head that is big for his body
    HK=1.30
    def solve(s,*a,**k): J=Person.solve(s,*a,**k); M=J['head'].copy(); M[:3,:3]*=s.HK; J['head']=M; s.J=J; return J
def swap(P,j,mats):
    for o in P.parts[j]:
        if o.name.split('__')[1][-1:].isdigit() or True:
            o.data=o.data.copy()
            for i,m in enumerate(mats):
                if m is not None and i<len(o.data.materials): o.data.materials[i]=m
def theboy():
    P=Kid('c1',.52,'BOY'); PJ=bodymat('pj','#b9d6ee'); CU=bodymat('pjc','#f3f6f8'); SK_=mat('kidskin','#eebd97',.6)[0]; Y_=mat('pjstar','#f6c945',.7)[0]
    swap(P,'torso',(PJ,CU,PJ)); [swap(P,j,(PJ,CU,SK_)) for j in('armL','armR')]; [swap(P,j,(PJ,CU,SK_)) for j in('legL','legR')]; slim(P); rg=random.Random(3); br=[o for o in P.parts['head'] if o.name.startswith('BOY_') and max(v.co.x for v in o.data.vertices)>.70]; [(P.parts['head'].remove(o),P.obs.remove(o),bpy.data.objects.remove(o)) for o in br]
    b=B(); [star5(b,(x,-.505,z),r,Y_,'-y',t) for x,z,r,t in((-.52,3.42,.17,.2),(.50,3.58,.13,-.3),(.12,3.02,.19,.1),(-.62,2.62,.13,.4),(.62,2.55,.16,-.1),(-.12,2.42,.11,.6),(-.05,3.72,.10,.1))]; [star5(b,(x,.505,z),r,Y_,'+y',t) for x,z,r,t in((-.5,3.5,.17,.2),(.48,3.2,.15,-.3),(-.2,2.75,.18,.1),(.6,2.45,.12,.3),(.1,3.72,.11,.2))]; b.box((0,-.52,3.05),(.05,.03,1.7),CU) if 0 else None; P.add('torso',mk(b,'pjstars'))
    for sd,sg in(('L',1),('R',-1)):
        b=B(); [star5(b,(sg*1.005,y,z),r,Y_,'+x' if sg>0 else '-x',t) for y,z,r,t in((.1,-.62,.15,.2),(-.18,-1.08,.12,-.3))]; [star5(b,(sg*.52,-.505,z),r,Y_,'-y',t) for z,r,t in((-.78,.13,.1),)]; P.add('arm'+sd,mk(b,'pjsa'+sd))
        b=B(); [star5(b,(x,-.505,z),r,Y_,'-y',t) for x,z,r,t in((sg*.16,-.55,.14,.2),(-sg*.2,-1.02,.12,-.2))]; [star5(b,(x,.505,z),r,Y_,'+y',t) for x,z,r,t in((-sg*.14,-.6,.14,.2),(sg*.2,-1.1,.12,-.2))]; P.add('leg'+sd,mk(b,'pjsl'+sd))
    return P
def therancher():
    P=Person('grandpa',1.06,'RANCHER')
    for o in P.parts['torso'][1:]: P.obs.remove(o); bpy.data.objects.remove(o)
    P.parts['torso']=P.parts['torso'][:1]; PL=bodymat('plaid','#b23a2a','#5d1712','plaid'); JE=bodymat('jean','#3c5578'); BO=mat('boot','#5a3620',.6)[0]; LE=mat('leath','#4b2c18',.55)[0]; BK=mat('buckle','#d8b04a',.25,Metallic=1.0)[0]; HM=bodymat('hatm','#cdb084'); HB=mat('hatband','#4a2a18',.6)[0]; MS=mat('stache','#ece7dc',.8)[0]
    swap(P,'torso',(PL,PL,PL)); [swap(P,j,(PL,PL,None)) for j in('armL','armR')]; [swap(P,j,(JE,JE,BO)) for j in('legL','legR')]; b=B(); b.box((0,0,2.14),(2.05,1.05,.24),LE); b.box((0,-.54,2.14),(.40,.06,.30),BK); b.box((0,-.51,3.1),(.10,.03,1.7),mat('plk','#7d241a',.9)[0]); [b.blob((0,-.54,2.5+i*.38),(.05,.03,.05),mat('btn','#f1e4c8',.4)[0],1,0) for i in range(4)]; P.add('torso',mk(b,'belt'))
    b=B(); n=40; q=[]; rr=(.70,1.0,1.22,1.36,1.40); hz=lambda a,r:1.02+.30*max(0,(r-.7)/.7)**1.3*abs(math.cos(a))**1.6-.05*max(0,(r-.7)/.7)*abs(math.sin(a))**2; V1=[(r*math.cos(a)*.98,r*math.sin(a)*1.06,hz(a,r)+dz) for dz in(0,.06) for r in rr for a in np.linspace(0,2*math.pi,n,endpoint=False)]; m_=len(rr); id_=lambda s_,i,j:s_*m_*n+i*n+j%n; F=[[id_(1,i,j),id_(1,i+1,j),id_(1,i+1,j+1),id_(1,i,j+1)] for i in range(m_-1) for j in range(n)]+[[id_(0,i,j),id_(0,i,j+1),id_(0,i+1,j+1),id_(0,i+1,j)] for i in range(m_-1) for j in range(n)]+[[id_(0,m_-1,j),id_(0,m_-1,j+1),id_(1,m_-1,j+1),id_(1,m_-1,j)] for j in range(n)]; b.add(V1,F,HM)
    zz=((1.02,.78),(1.18,.77),(1.45,.72),(1.70,.66),(1.82,.55),(1.80,.28),(1.74,.02)); V1=[(r*math.cos(a)*(1-.10*(z>1.5)*(math.sin(a)<0)),r*math.sin(a)*1.05,z-(.16*max(0,1-abs(math.cos(a)*r)/.30) if z>1.6 else 0)) for z,r in zz for a in np.linspace(0,2*math.pi,n,endpoint=False)]; F=[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(len(zz)-1) for j in range(n)]; b.add(V1,F,HM); V1=[(r*math.cos(a),r*math.sin(a)*1.05,z) for z,r in((1.06,.795),(1.22,.785)) for a in np.linspace(0,2*math.pi,n,endpoint=False)]; b.add(V1,[[j,(j+1)%n,n+(j+1)%n,n+j] for j in range(n)],HB); P.add('head',mk(b,'hat'))
    b=B(); [b.blob((s*(.09+.095*i),-.615+.020*i*i,.40-.020*i*i),(.115-.022*i,.065,.070-.012*i),MS,2,.05,3) for s in(-1,1) for i in range(3)]; P.add('head',mk(b,'stache')); return P
def vest(P):                                                                       # orange vest with bright strips; joined to the body so that copies wear it too
    O=mat('vestm','#ff6a13',.8)[0]; S_=glow('vests','#f4f7d8',.10); b=B()
    for s in(-1,1): b.box((s*.62,-.52,3.05),(.72,.07,1.86),O); b.box((s*.62,-.565,3.05),(.13,.03,1.86),S_); b.box((s*.62,.565,3.05),(.13,.03,1.86),S_)
    b.box((0,.52,3.05),(1.96,.07,1.86),O); [b.box((s*1.0,0,2.72),(.07,1.04,1.2),O) for s in(-1,1)] if 0 else None; [b.box((0,sy*.57,2.62),(1.96 if sy>0 else .0001,.03,.14),S_) for sy in(1,)]; [b.box((s*.62,-.57,2.62),(.72,.03,.14),S_) for s in(-1,1)]; [b.box((s*.55,0,4.02),(.62,1.06,.06),O) for s in(-1,1)]; o=mk(b,P.name+'_vest'); P.parts['torso'].append(o); P.obs.append(o); return P
def torchmesh(): b=B(); bk=mat('torchb','#23262b',.45)[0]; b.cone((0,0,-.55),.13,1.0,bk,16,r2=.13); b.cone((0,0,.42),.13,.28,bk,16,r2=.24); b.cone((0,0,.69),.215,.03,LENS[0],16,r2=.215); return b.obj('torch')
LENS=glowmat('lens','#fff2cf',14.); TORCH=torchmesh()                                   # points along +Z
class Torch:                                                                       # a flashlight in a hand: it lights what it points at and leaves a beam in the dusty air
    def __init__(s,n): s.o=put(TORCH,(0,0,0))[0]; l=bpy.data.lights.new('torch%d'%n,'SPOT'); l.color=srgb('#ffe9bd')[:3]; l.spot_size=24*D2R; l.spot_blend=.6; l.shadow_soft_size=.12; s.l=bpy.data.objects.new('torch%d'%n,l); col.objects.link(s.l); s.hide(); HIDE.append(lambda f:s.hide())
    def hide(s): s.o.hide_render=s.l.hide_render=True
    def set(s,p,d,on=1.0,e=9000,L=14.,air_=.10,a=.20,k=1.0):                       # p: middle of the fist; d: where it points
        d=nrm(d); q=V(tuple(d)).to_track_quat('Z','Y').to_matrix(); s.o.hide_render=False; s.o.matrix_world=m4x(fr_(np.array(q)*k,p)); t=A(p)+d*.75*k; s.l.hide_render=on<.01; s.l.location=tuple(t); s.l.rotation_euler=V(tuple(d)).to_track_quat('-Z','Y').to_euler(); s.l.data.energy=e*on; s.l.data.spot_size=2.4*a; return dict(p=tuple(t),d=tuple(d),a=a,L=L,e=air_*on,r=.20*k,c=(1.,.90,.68))
def heli():
    b=B(); W=mat('hbody','#e9edf0',.3,Coat_Weight=.5)[0]; O=mat('hband','#1f4f9c',.35)[0]; GL=mat('hglass','#0d1820',.05,Coat_Weight=1.0)[0]; D=mat('hdark','#1a1c1f',.5)[0]; X,F,n=softbox((4.6,8.4,4.4),2.7,4,tapers(1,.82,1.0)); b.add((X+[0,0,0]).tolist(),F.tolist(),W); X,F,n=softbox((4.35,3.4,3.3),2.6,4); b.add((X+[0,-2.75,.35]).tolist(),F.tolist(),GL); b.box((0,.6,-.65),(4.72,6.2,.55),O); [b.box((s*2.24,.9,.75),(.10,2.6,1.5),GL) for s in(-1,1)]
    b.cone((0,3.6,.7),1.05,9.2,W,16,ax=mu.Matrix.Rotation(-math.pi/2,4,'X'),r2=.34); b.box((0,12.6,1.9),(.22,1.6,3.4),O); b.box((0,11.4,.9),(3.4,.9,.16),W); b.box((0,.3,2.45),(1.5,2.8,.9),W); b.cone((0,.3,2.7),.20,1.3,D,10,r2=.16); b.blob((0,.3,4.0),(.42,.42,.22),D,2,0)
    for s in(-1,1): b.box((s*2.0,-.1,-3.1),(.20,8.2,.20),D); [b.box((s*1.75,y,-2.35),(.16,.16,1.5),D,(0,s*.32,0)) for y in(-1.9,1.9)]
    b.blob((0,-2.9,-2.45),(.62,.62,.55),D,3,0); body=mk(b,'heli'); r=B(); [r.box((math.cos(a)*5.2,math.sin(a)*5.2,0),(9.8,.52,.07),D,(0,0,a)) for a in(0,math.pi)]; ro=mk(r,'rotor'); t=B(); [t.box((0,math.cos(a)*.85,math.sin(a)*.85),(.06,1.6,.22),D,(a,0,0)) for a in(0,math.pi)]; tr=mk(t,'tailrotor'); nav=[glowmat('nav%d'%i,c,0.) for i,c in enumerate(('#ff3020','#30ff60','#ffffff'))]; NL=[]
    for (m,e),p in zip(nav,((2.35,1.2,.0),(-2.35,1.2,.0),(0,13.2,2.2))): q=B(); q.blob((0,0,0),(.15,.15,.15),m,2,0); NL.append((mk(q,'navl'),A(p),e))
    lens=glowmat('hlens','#fffbe8',30.); q=B(); q.cone((0,0,0),.40,.05,lens[0],20,r2=.40); LE=mk(q,'hlens'); l=bpy.data.lights.new('search','SPOT'); l.color=srgb('#f4f6ff')[:3]; l.spot_size=19.5*D2R; l.spot_blend=.25; l.shadow_soft_size=.30; lo=bpy.data.objects.new('search',l); col.objects.link(lo); L=[body,ro,tr,LE,lo]+[q[0] for q in NL]; HIDE.append(lambda f:[setattr(o,'hide_render',True) for o in L]); [XT.append(o) for o in(body,LE)]
    def pose(f,p,yaw,pitch=0.,roll=0.,aim=None,e=9e5,on=1.0,air_=.075,Lb=26.):
        M=fr_(rz(yaw)@rx(pitch)@ry(roll),p); [setattr(o,'hide_render',False) for o in L]; body.matrix_world=m4x(M); ro.matrix_world=m4x(M@fr_(rz(f*2.15),(0,.3,3.95))); tr.matrix_world=m4x(M@fr_(rx(f*2.6),(.45,12.7,2.2)))
        for i,(o,q,en) in enumerate(NL): o.matrix_world=m4x(M@fr_(I3,q)); en.inputs[1].default_value=26.*(1 if i<2 else (1 if f%24<4 else .02))
        s=(M@A([0,-2.9,-3.0,1]))[:3]
        if aim is None or on<.01: LE.hide_render=lo.hide_render=True; return None
        d=nrm(A(aim)-s); LE.matrix_world=m4x(fr_(np.array(V(tuple(d)).to_track_quat('Z','Y').to_matrix()),s+d*.30)); lo.location=tuple(s+d*.6); lo.rotation_euler=V(tuple(d)).to_track_quat('-Z','Y').to_euler(); l.energy=e*on; return dict(p=tuple(s+d*.5),d=tuple(d),a=.17,n=100,L=Lb,e=air_*on,r=.45,c=(.86,.92,1.))
    return pose
class Dusty:                                                                       # dust that a foot or a paw kicks up: soft little clouds that grow and thin out
    def __init__(s,c=(.80,.56,.38)): s.c=A(c)
    def vols(s,f,M,k=1.0,r=.5,amt=.5,life=20,lit=1.0,limit=7):
        out=[]
        for q in M:
            t=f-q[0]
            if 0<=t<life and len(out)<limit: u=t/life; R_=r*(.45+1.3*u**.6); p=(q[1]+.5*u,q[2]+.2*u,q[3]+R_*.42); out.append(dict(kind='puff',c=p,r=(R_*1.2,R_*1.2,R_*.75),lo=tuple(A(p)-R_*1.8),hi=tuple(A(p)+R_*1.8),t=f/30+q[1],move=(0,0,-.2),scale=R_*1.2,amount=amt*(1-u)**1.4*min(1,(t+1)/3),soft=1.4,rag=2.4,k=1.6/R_,steps=12,lit=tuple(s.c*1.25*lit),shade=tuple(s.c*.45*lit)))
        return out
DUST=Dusty()
class Prints:                                                                      # small dents for bare feet and big ones with toes for paws, in a fine piece of ground
    def __init__(s,x0,x1,y0,y1,cell=.05): s.P=Patch(x0,x1,y0,y1,cell*(2 if FAST else 1),DES,base=gz,lift=.02); HIDE.append(lambda f:setattr(s.P.o,'hide_render',True)); s.M=[]
    def foot(s,f,x,y,yaw,k=.52,d=.10): s.M.append((f,x,y,.40*k,.50*k,d,yaw))
    def paw(s,f,x,y,yaw,k=1.0,d=.12):                                              # (x,y): under the heel of the paw
        c,n=math.cos(yaw),math.sin(yaw); w=lambda a,b_:(x+a*c-b_*n,y+a*n+b_*c); s.M.append((f,*w(0,-.02*k),.25*k,.20*k,d,yaw)); [s.M.append((f,*w(a*k,b_*k),.095*k,.13*k,d*.85,yaw)) for a,b_ in((-.29,-.33),(-.10,-.47),(.10,-.47),(.29,-.33))]
    def set(s,f): s.M.sort(key=lambda q:q[0]); s.P.set(f,s.M)
def printsof(P,W_,f0,f1): return [(f,x,y,yw) for f,x,y,_,_,_,yw in steps_of(P,W_,f0,f1,k=P.k)]
def tag():                                                                         # his collar with the plate that says who he is
    b=B(); RD=mat('collar','#c0221c',.5)[0]; GO=mat('gold','#f2c65c',.36,Metallic=1.0)[0]; b.cone((0,0,-.07),.36,.05,GO,24,ax=mu.Matrix.Rotation(math.pi/2,4,'X')) if 0 else None; X=[]; n=28; tx,tf,_=softbox((1.34,.11,.56),9,5); b.add(tx.tolist(),tf.tolist(),GO); o=mk(b,'tag'); t=put(text('BUFORD',.27,mat('tagt','#3a2208',.5)[0],.02),(0,0,0))[0]; c=B(); [c.box((.0,0,0),(.001,.001,.001),RD)]; r=Rope(40,.085,RD,'collar'); return o,t,r
def sit(p,a=1.36): p=dict(p); p['lL']=_limb(a,.05); p['lR']=_limb(a-.06,-.05); return p
def sayk(f,ex,look='',seed=0,talk=True):                                           # a face that really exists
    k=facekey(ex,f/30,talk,look,seed)
    for q in(k,k.rsplit('_',1)[0]+'_',f'{ex}__{look}',f'{ex}__'):
        if q in HAVE: return q
    return 'blank__'
def alive(p,f,seed=0,amt=1.0): t=f/30; s_=math.sin(t*2.1+seed*1.7); return lean(head(p,2.2*math.sin(t*1.1+seed)*amt,1.6*math.sin(t*1.7+seed*2)*amt),(.9+.8*s_)*amt,.9*math.sin(t*.9+seed)*amt)
def stand(P,f,x,y,yaw,p,face=None,z=0.,k=None):
    if k: P.k=k
    P.solve(p,(x,y,G0(x,y)+z),yaw); P.apply(); P.show(True); face and P.setface(face); TRACK.setdefault(P.name,[]).append((NOW[0],A([x,y,0.]),yaw))
def walkp(P,W_,f,face=None,idle=None,fn=None):
    p,l,y=W_.at(f/30,idle); p=fn(p) if fn else p; stand(P,f,l[0],l[1],y,p,face); return l,y
QUADS=[]
def quads(f): [q.show(False) for q in QUADS]
HIDE.append(quads); _t2=tracked
def tracked(): return _t2()+[o for q in QUADS for _,o in q.o if not o.hide_render and o.type=='MESH' and o.visible_camera]
def newq(*a,**k): q=Quad(*a,**k); QUADS.append(q); return q
def shadowonly(q): [setattr(o,'visible_camera',False) for _,o in q.o]; [(setattr(o,'visible_diffuse',False),setattr(o,'visible_glossy',False)) for _,o in q.o]; return q
def sway(f,s=0,a=1.0): return (3*math.sin(f/30*1.9+s)*a,4*math.sin(f/30*1.1+s*2)*a)
def mkcollar(Q):                                                                   # Buford's collar: lies in the fur of his neck; the plate hangs in front and swings a little
    TG_,TT_,CO_=tag(); XT.extend([TG_,TT_]); HIDE.append(lambda f:[setattr(o,'hide_render',True) for o in(TG_,TT_,CO_.o)])
    def collar(f=0,flip=0.):                                                        # lies in the fur of his neck; the plate hangs in front and swings a little
        N=Q.J['neck']; k=Q.k; a=np.linspace(0,2*math.pi,40); C=[(N@A([.92*math.cos(q),.92*math.sin(q)*1.02-.05,.30-.22*math.sin(q)*-1*0-.16*(1-math.sin(q))*.5,1]))[:3] for q in a]; CO_.set(C); R_=Q.J['chest'][:3,:3]/k; c=(Q.J['chest']@A([0,-1.42,.52,1]))[:3]; C=[p_*(1-w_)+c*w_ for p_,w_ in zip(C,[max(0,-math.sin(q))**3 for q in a])]; CO_.set(C); Rt=rz(math.atan2((R_@A([0,-1.,0]))[0],-(R_@A([0,-1.,0]))[1]))@rx(-.10+.10*math.sin(f*.22))@ry(.07*math.sin(f*.31))@rx(flip); p=c+R_@A([0,-.26,-.62])*k; [setattr(o,'hide_render',False) for o in(TG_,TT_)]; TG_.matrix_world=m4x(fr_(Rt*k*.60,p)); TT_.matrix_world=m4x(fr_(Rt@rx(math.pi/2)*k*.60,p+Rt@A([0,-.041,-.0])*k)); return p
    return collar
# ---- the checker also looks at the animals: stretched legs, paws that slide, heads that turn too fast, people inside fur, bodies under the ground
if G.get('check'):
    _fr,_tl,QB,QL=frame_,tell,{},{}
    def qnote(k,f,v): QB.setdefault(k,[]).append((round(float(v),2),f))
    def frame_(f):
        r=_fr(f); s=frame.cur
        for Q in QUADS:
            if Q.o[0][1].hide_render: QL.pop(Q.name,None); continue
            m=getattr(Q,'miss',0); Q.miss=0; m>.16*Q.k and qnote(Q.name+' leg stretched',f,m); J=Q.J; o=QL.get(Q.name)
            for j in('chest','hip','head'):
                z=J[j][2,3]-G0(J[j][0,3],J[j][1,3]); z<.25*Q.k and qnote('%s %s in the ground'%(Q.name,j),f,z)
                if o and o[0]==f-1 and o[1] is s:
                    a=o[2][j][:3,:3]; b=J[j][:3,:3]; ang=math.degrees(math.acos(clamp((np.trace(b@a.T)/(Q.k*Q.k*(Q.sp.get('hs',1)**2 if j=='head' else 1))-1)/2,-1,1))); ang>(16 if j=='head' else 9) and qnote('%s %s turns fast'%(Q.name,j),f,ang); d=np.linalg.norm(J[j][:3,3]-o[2][j][:3,3]); d>.62*Q.k and qnote('%s %s jumps'%(Q.name,j),f,d)
            if o and o[0]==f-1 and o[1] is s:
                for p in('fpL','fpR','hpL','hpR'):
                    a,b=o[2][p][:3,3],J[p][:3,3]; low=max(a[2]-G0(a[0],a[1]),b[2]-G0(b[0],b[1]))<Q.sp['paw']*Q.k*1.12; d=np.linalg.norm((a-b)[:2]); low and d>.10*Q.k and qnote('%s paw %s slides'%(Q.name,p),f,d)
            QL[Q.name]=(f,s,{k:v.copy() for k,v in J.items()})
            for P in PEOPLE:
                if P.obs[0].hide_render: continue
                for j,lo,hi in(('torso',(-1,-.5,2),(1,.5,4)),('head',(-.6,-.6,0),(.6,.6,1.2)),('armL',*ARM('L')),('armR',*ARM('R')),('legL',(-.5,-.5,-2),(.5,.5,0)),('legR',(-.5,-.5,-2),(.5,.5,0))):
                    X=boxpts(P,j,lo,hi)
                    for t in Q.sp['parts']:
                        if t[0] not in J: continue
                        q=(np.linalg.inv(J[t[0]])@np.c_[X,np.ones(len(X))].T).T[:,:3]-A(t[1]); n=int((((q/(A(t[2])*.46))**2).sum(1)<1).sum()); n>4 and qnote('%s %s in %s %s'%(P.name,j,Q.name,t[0]),f,n)
        return r
    def tell(x):
        if x.startswith('check done'): [_tl('BAD %s: %d pictures, worst %s, %s'%(k,len(v),max(v)[0],','.join(str(q[1]) for q in v[:12]))) for k,v in QB.items()]
        _tl(x)
