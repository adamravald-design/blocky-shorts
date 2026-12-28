# "How Deep Can You Go?", pictures 750-1315: the Titanic, Mount Everest under the sea, the bottom of the world, the plastic bag, the way back up.
G['world']='world_deep.py'; G.setdefault('exp',.25); G.setdefault('sat',1.12)
# ==== world
for _n in('deep_lib','deep_things'): exec(compile(open(HERE+'/scenes/%s.py'%_n,encoding='utf-8').read(),_n,'exec'))
L0,L1,L2,L3,L4,L5,L6,L7,L8,L9=750,806,840,980,1072,1129,1180,1243,1288,1316
BK=Bubbles(70,1.2,2.6,1); BAG=Bag()
FLOORM=ownmat('abyss','brown_mud_dry',22,'#b9ab8e',1.3,.35,.95,bump=.9,dirt=.12)
def floor(name,x,y0,y1,z,amp=1.0,m=None,n=260):
    s=2 if FAST else 1; X,Y=np.meshgrid(np.linspace(-x,x,n//s),np.linspace(y0,y1,n//s),indexing='ij'); return grid(name,X,Y,z+((fbm(X*.02,Y*.02,5,3)-.5)*9+(fbm(X*.15,Y*.15,4,8)-.5)*1.2)*amp,m or FLOORM)
# ---- the bow of the Titanic as it stands on the sea floor; it points towards -Y
_o=set(bpy.data.objects); HULLM=ownmat('hull','rusty_metal_02',34,'#a8633c',1.25,.5,.8,bump=1.4,dirt=.45); DECKM=ownmat('deck','brown_planks_09',16,'#8f8672',1.0,.5,.9,bump=1.0,dirt=.4); RUSTM=ownmat('rust','rusty_metal_02',9,'#c26a35',1.3,.4,.8,bump=1.0,dirt=.3); DARKM=mat('hole','#040507',.6)[0]
HL,HH=190.0,74.0
def beam_(s,v): a=1-np.exp(-np.clip(s,0,None)/46.); q=np.exp(-s/60.); return 57*a**.92*((1-q)+q*(.30+.70*np.clip(v,0,1)**.75))
def hully(s,v): return s+7*(1-v)**2-3.0*v**3                                        # the stem leans a little
def deckz(s): return HH+7*np.exp(-s/70.)
def hull():
    k=2 if FAST else 1; s=HL*np.linspace(0,1,300//k)**1.5; v=np.linspace(-.12,1,130//k); S_,V_=np.meshgrid(s,v,indexing='ij'); P=(fbm(S_*.05,V_*4,5,4)-.5)*1.6; seam=.35*(np.abs(((V_*HH)/8.2)%1-.5)>.46)
    for sg in(1,-1): X=sg*(beam_(S_,V_)+(P+seam)*np.clip(S_/8,0,1)); Y=hully(S_,V_); Z=V_*deckz(S_); grid('hull%d'%sg,X if sg>0 else X[::-1],Y if sg>0 else Y[::-1],Z if sg>0 else Z[::-1],HULLM)
    s=np.linspace(1.2,HL,120//k); w=np.linspace(-1,1,60//k); S_,W=np.meshgrid(s,w,indexing='ij'); grid('deck',W*(beam_(S_,1.)-.8),hully(S_,1.0),deckz(S_)-3.0+.8*(1-W*W),DECKM)
    top=lambda s,sg,dz=0.,in_=0.: np.stack([sg*(beam_(s,1.)-in_),hully(s,1.0),deckz(s)+dz],-1)
    ss=np.linspace(0,130,90)**1.0; ss[0]=0
    for sg in(1,-1):
        for dz,r in((0,.65),(3.2,.20),(5.6,.20),(8.0,.30)): q=Rope(90,r,RUSTM,'rail'); q.set(top(ss,sg,dz,.0 if dz==0 else .4))
    b=B(); rg=random.Random(3); sm=[0.0]
    while sm[-1]<128: sm.append(sm[-1]+3.6)
    for sg in(1,-1):
        for s_ in sm[1:]: p=top(A([s_]),sg,0,.4)[0]; b.cone((p[0],p[1],p[2]),.24,8.0,RUSTM,8,r2=.24)
    p=top(A([0.]),1,0,0)[0]; b.cone((0,p[1]+.4,p[2]),.34,8.4,RUSTM,8,r2=.34)
    for k_ in range(520 if FAST else 900):                                           # rusticles: long icicles of rust
        sg=rg.choice((1,-1)); s_=HL*rg.random()**1.7; v_=rg.choice((1.0,1.0,1.0,.89,.78,.67)); l=rg.uniform(2,13)*(1 if v_==1 else .6); x=sg*(beam_(A([s_]),v_-.02)[0]+.25); z=v_*deckz(s_); b.cone((x,hully(s_,v_),z),rg.uniform(.25,.7),l,RUSTM,6,r2=.05,ax=mu.Matrix.Rotation(math.pi,4,'X'))
    mk(b,'rusticles'); b=B()
    for sg in(1,-1):
        for v_,a,n_ in((.80,14,15),(.66,20,13)):
            for i in range(n_): s_=a+i*7.2; x=sg*(beam_(A([s_]),v_)[0]+.3); e=.5; d=(beam_(A([s_+e]),v_)-beam_(A([s_-e]),v_))[0]/(2*e); yaw=math.atan2(1.0,d)*sg; ax=mu.Matrix.Rotation(-(math.pi/2-math.atan(d))*sg*0,4,'Z')@mu.Matrix.Rotation(math.pi/2,4,'Y'); b.cone((x,hully(s_,v_),v_*deckz(s_)),1.25,1.3,DARKM,16,r2=1.25,ax=ax); b.cone((x-sg*.05,hully(s_,v_),v_*deckz(s_)),1.7,.9,RUSTM,16,r2=1.7,ax=ax)
        # the anchor in its place
        s_=24; v_=.60; x=sg*(beam_(A([s_]),v_)[0]+1.2); y,z=hully(s_,v_),v_*deckz(s_); b.box((x,y,z),(1.6,1.6,11),RUSTM); b.box((x,y,z-5),(1.8,9,2.2),RUSTM); b.box((x,y-4.4,z-3.2),(1.8,1.8,5),RUSTM); b.box((x,y+4.4,z-3.2),(1.8,1.8,5),RUSTM)
    for x,y in((-9,34),(9,34),(-16,58),(16,58)): b.cone((x,y,HH-3),2.0,8,RUSTM,14,r2=2.0); b.cone((x,y,HH+5),2.7,1.2,RUSTM,14,r2=2.7)
    b.box((0,22,HH+7),(2.2,14,2.0),RUSTM); b.cone((0,24,HH-3),2.4,10,RUSTM,14,r2=2.4); b.cone((0,96,HH-4),2.3,84,RUSTM,14,r2=1.3,ax=mu.Matrix.Rotation(-.95,4,'X')); mk(b,'fittings')
    LM=mat('ltr','#d9c9a0',.7)[0]
    for i,c in enumerate('TITANIC'):                                               # its name, on the side that we see
        sg=1; s_=15+i*4.6; v_=.905; x=sg*(beam_(A([s_]),v_)[0]+.75); d=(beam_(A([s_+1]),v_)-beam_(A([s_-1]),v_))[0]/2; t_=nrm(A([d,1,0.])); n_=nrm(A([1,-d,0.])); o=letters(c,5.6,LM,.12); o.matrix_world=m4x(fr_(np.stack([t_,np.cross(n_,t_)*1.0,n_],1),(x,hully(s_,v_),v_*deckz(s_))))
hull(); floor('sand1',420,-330,420,3,1.0)
b=B(); rg=random.Random(6)
for k in range(60): x,y=rg.uniform(-120,120),rg.uniform(-60,80); s_=rg.uniform(.6,3.2); abs(x)>beam_(A([max(0,y)]),0)[0]+6 and b.box((x,y,3+s_*.3),(s_*rg.uniform(.6,3),s_,s_*.7),RUSTM,rot=(rg.uniform(-.4,.4),0,rg.uniform(0,3)))
mk(b,'bits'); SETS['ship']=[o for o in bpy.data.objects if o not in _o]; _o=set(bpy.data.objects)
# ---- Mount Everest hanging upside down from the surface (owner), in the deepest hole of the sea, cut open from the side. 1 unit is 19.5 meters: the bottom is 560 down, the top 453. PKZ stands a little lower, so that it lines up with the measuring line in front of it
PM=560/10935.; FZ=-560.0; TOPZ=-8849*PM; PKZ=-468.0; EVP=(16.0,50.0)
def evmat():                                                                       # snow lies where the slope is not too steep, thinner further down; bands of rock like on the real one
    m,nt,b=mat('evmat','#777777',.8); L=nt.links; g=node(nt,'ShaderNodeNewGeometry'); P=g.outputs['Position']; pz=node(nt,'ShaderNodeSeparateXYZ'); L.new(P,pz.inputs[0]); sp=node(nt,'ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],sp.inputs[0]); nz=node(nt,'ShaderNodeTexNoise',i_Scale=.09,i_Detail=9,i_Roughness=.62); L.new(P,nz.inputs['Vector']); st=node(nt,'ShaderNodeTexNoise',i_Scale=1.0,i_Detail=5); mp=node(nt,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.030,.030,.075); L.new(P,mp.inputs[0]); L.new(mp.outputs[0],st.inputs['Vector']); alt=M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',pz.outputs[2],PKZ),1/900.); q=M2(nt,'SUBTRACT',M2(nt,'ADD',M2(nt,'MULTIPLY',sp.outputs[2],-1.0),M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',nz.outputs[0],.5),.9)),alt); f=ramp2(nt,q,.03,.13); c=mixc(nt,f,mixc(nt,ramp2(nt,st.outputs[0],.38,.62),srgb('#3a3533'),srgb('#75695e')),srgb('#f4f9ff')); L.new(c,b.inputs['Base Color']); bp=node(nt,'ShaderNodeBump',i_Strength=.9,i_Distance=4.0); L.new(nz.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
def bigmountain():
    from scipy.ndimage import map_coordinates as mc,gaussian_filter as gf
    d=np.load(PH+'_dem/everest.npz'); h=d['h'].astype(float); mp=float(d['mpp']); r0,c0=np.unravel_index(h.argmax(),h.shape); n=300 if FAST else 620; W=250.0; u=np.linspace(-1,1,n); u=np.sign(u)*np.abs(u)**1.25*W; X,Y=np.meshgrid(u,u,indexing='ij'); sc=.62*PM; rr,cc=r0+Y/sc/mp,c0+X/sc/mp; tell('everest: %s, %.1f m a pixel, needs %d of them each way'%(h.shape,mp,W/sc/mp)); H=mc(h,[rr,cc],order=3,mode='nearest'); drop=(h.max()-H)*PM; R_=np.hypot(X,Y); D=drop*1.45; q=R_/190.; D=D+np.clip(q,0,2)**1.15*150; D+=(fbm(X*.045,Y*.045,7,4)-.5)*26*np.clip(D/60,0,1)+(np.abs(fbm(X*.02+9,Y*.02,5,6)-.5)*2-.4)*30*np.clip(D/90,0,1); D=np.clip(D-0,0,None); D=D-D.min(); Zz=np.minimum(PKZ+D,2.0); Yw=Y*.43+EVP[1]; j=int(np.argmax(Yw[0]>=-25)); k=np.linspace(0,1,j,endpoint=False)[None,:]; Zz[:,:j]=2.0*(1-k)+Zz[:,j:j+1]*k; Yw[:,:j]=-25.0; o=grid('everest',X+EVP[0],Yw,Zz,evmat()); me=o.data; me.materials.append(ownmat('evin','rock_face_03',60,'#6b6664',1.0,.5,.85,bump=1.4,dirt=.5)); n=len(me.polygons); c=np.zeros(n*3,np.float32); me.polygons.foreach_get('center',c); me.polygons.foreach_set('material_index',(c.reshape(-1,3)[:,1]<-24.6).astype(np.int32)); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[f_ for f_ in bm.faces if min(v.co.z for v in f_.verts)>1.5],context='FACES'); bm.normal_update(); bm.to_mesh(me); bm.free(); return o
EV=bigmountain()
floor('sand2',520,-26,700,FZ+2,1.6); CUTM=ownmat('cutrock','rock_face_03',70,'#7d7a78',1.0,.5,.85,bump=1.6,dirt=.5)
_X,_Z=np.meshgrid(np.linspace(-520,520,200),np.linspace(FZ+8,FZ-160,40),indexing='ij'); grid('fcut',_X,0*_X-25.5,np.minimum(_Z,FZ+2+0*_X),CUTM)
def trench():
    k=2 if FAST else 1; z=np.linspace(-34,FZ-60,300//k); y=np.linspace(0,1,80//k)
    for sg in(1,-1):
        Yq,Z=np.meshgrid(y,z,indexing='ij'); X=sg*(176+40*np.exp((Z+34)/40.)-(fbm(Z*.02+sg,Yq*3,6,4)-.5)*46-(fbm(Z*.10,Yq*9,4,7)-.5)*14); grid('tw%d'%sg,X if sg>0 else X[::-1],-24+Yq*600,Z,CUTM); q=np.linspace(0,1,60//k); Q,Z=np.meshgrid(q,z,indexing='ij'); x0=(176+40*np.exp((z+34)/40.)-(fbm(z*.02+sg,0*z,6,4)-.5)*46-(fbm(z*.10,0*z,4,7)-.5)*14)[None,:]; X=sg*(x0+Q*260); grid('tc%d'%sg,X if sg>0 else X[::-1],0*X-24.5,Z,CUTM)
trench(); UNDER=undermat(); UC=sea(UNDER,900,-26,3000,0,.8); UC.visible_shadow=False; LIPM=mat('lip','#dff8ff',.15)[0]; b=B(); [b.cone((p,-26.5,.7*math.sin(p*.12)+.4*math.sin(p*.31)),1.0,2.2,LIPM,8,ax=mu.Matrix.Rotation(math.pi/2,4,'Y')) for p in np.arange(-420,420,2.0)]; mk1(b,'lip')
WH=glowmat('ruler','#ffffff',1.6)[0]; RX=16.0; b=B(); H_=TOPZ-FZ; MZ=(TOPZ+FZ)/2; b.box((RX,-29,MZ),(1.7,1.0,H_-20),WH); [b.box((RX,-29,z),(16,1.0,1.7),WH) for z in(TOPZ-8,FZ+4)]
for z,sg in((TOPZ-9,1),(FZ+5,-1)): b.add([(RX-5.5,-29.4,z-sg*9),(RX+5.5,-29.4,z-sg*9),(RX,-29.4,z)],[[0,1,2],[2,1,0]],WH)
RUL=mk(b,'arrow'); RT=letters('2 km',25,WH,.1); RT.rotation_euler=(math.pi/2,0,0); RT.location=(RX+42,-30,MZ)
b=B(); FR_=mat('flagred','#e5382c',.6)[0]; b.cone((16,49.5,PKZ-17),.55,19,mat('pole','#e8e8e8',.4)[0],8,r2=.55); mk(b,'pole'); _x,_z=np.meshgrid(np.linspace(0,14,24),np.linspace(0,8.5,10),indexing='ij'); FLG=grid('flag',16.5+_x,49.5+1.6*np.sin(_x*.55),PKZ-16.4+_z,FR_)
SETS['trench']=[o for o in bpy.data.objects if o not in _o]; _o=set(bpy.data.objects)
# ---- the bottom: pale soft mud, small lumps, a few pale stones
BZ=0.0
def gz(x,y): return float(((fbm(A([x*.05]),A([y*.05]),5,3)-.5)*3.2+(fbm(A([x*.4]),A([y*.4]),4,8)-.5)*.35)[0])
def bottom():
    s=2 if FAST else 1
    for nm,x,n in(('near',26,360),('far',170,260)): X,Y=np.meshgrid(np.linspace(-x,x,n//s),np.linspace(-x*.7,x*1.3,n//s),indexing='ij'); Z=(fbm(X*.05,Y*.05,5,3)-.5)*3.2+(fbm(X*.4,Y*.4,4,8)-.5)*.35; hole=(np.abs(X)<25)&(Y>-17.2)&(Y<32.8); grid(nm,X,Y,Z-(.6*hole if nm=='far' else 0),MUDM)
MUDM=ownmat('mud','brown_mud_dry',9,'#cdbf9f',1.35,.35,.95,bump=1.1,dirt=.08); bottom(); BO=[model(a) for a in('boulder_01','namaqualand_boulder_05')]; rg=random.Random(12)
for k in range(34):
    x,y=rg.uniform(-24,24),rg.uniform(-4,34); s_=rg.uniform(.3,1.7)
    if abs(x)<6 and y<8: continue
    put(rg.choice(BO),(x,y,gz(x,y)-.3*s_),(rg.uniform(-.3,.3),rg.uniform(-.3,.3),rg.uniform(0,6.3)),s_)
SETS['bottom']=[o for o in bpy.data.objects if o not in _o]
NOTK=bpy.data.collections.new('notk'); [NOTK.objects.link(o) for n_ in('ship','trench') for o in SETS[n_]]
HIDE+=[lambda f:setattr(KEY2.light_linking,'receiver_collection',NOTK if L0<=f<L3 else None),lambda f:BAG.show(False),lambda f:[setattr(o,'hide_render',True) for o in BK.o],lambda f:[setattr(q[0],'hide_render',True) for q in SNOW],lambda f:[setattr(o,'hide_render',True) for o in K.tor[:3]]]
def wv(f,fade=1e6): UNDER.node_tree.nodes['time'].outputs[0].default_value=f/30*4.5; UNDER.node_tree.nodes['fade'].outputs[0].default_value=fade
# ==== "3,800." He swims down along the beam of his lamp; the ship comes out of the dark
FWD=arm(arm(lean(rest(),-3),'R',(.80,-.42,.92)),'L',(.85,-.45,.10)); FWD['lL']=_limb(.12,.06); FWD['lR']=_limb(-.12,-.06)
D1=nrm(A([.34,.62,-.70])); P1=A([-2,-66,99.])
def wayT(f): return P1+D1*.33*(surge(f,.6)-surge(L0,.6))
def dirT(f): return orient(A([.62,.10,.10+.04*math.sin(f*.1)]),(-.05,-1.,-.05))
@shot(L0,L1)
class Ship1:
    def act(s,f):
        sets('ship'); deep(.02); h=wayT(f); p=stroke(f,.6); u=ramp(f,770,786); p=roomy(p); p=mix(p,FWD,u); p=head(p,-6,-6,TILT); whole(K,p,h,dirT(f)); torchlight(1.0,None if f<L0-9 else A([14,8,70.]) if False else None,e=9000,L=26); K.setface(nerv(f) if f<778 else ('shock__b' if blink(f/30,6) else 'shock__l' if f<792 else 'shock__')); e=s.cam(f)[0]; keylight(e+A([1,2,6]),h+A([1,0,0]),1900,'#ffe9c4',4); on=ramp(f,768,800); keylight(A([95,-120,150]),A([0,30,60]),1500000*on+30000,'#7fc8ff',50,KEY2); specks(h)
        return dict(focus=16,haze=dict(AIRH,d=1e6,sea=sea_((0,0,0),(.0012,.0070,.0190),60,110+60*on,0,rays=0),beams=list(BEAM)))
    def cam(s,f): c=.5*wayT(f-3)+.5*wayT(f+3); g=ramp(f,L0,L1+4); return camto(c+lerp((2.8,-13.5,1.6),(5.5,-21.5,3.4),g),c+lerp((1.6,0,.6),(5.0,6,-2.4),g),62,f,11)
# ==== "The Titanic." On the very tip, arms wide
PRZ=81.0+8.6
def wayN(f): return A([0,-1.2,PRZ+2.4+.25*math.sin(f*.11)-1.5*(1-ramp(f,L1-6,L1+14))])
KING=arm(arm(lean(rest(),-4),'L',(1,-.12,.18)),'R',(1,-.12,.18)); KING['lL']=_limb(-.05,.05); KING['lR']=_limb(.10,-.05)
@shot(L1,L2)
class Ship2:
    def act(s,f):
        sets('ship'); deep(.02); h=wayN(f); p=lean(KING,0,3*math.sin(f*.13)); p=head(p,4,-8,4*math.sin(f*.13)); whole(K,p,h,rz(.22)@rx(.05*math.sin(f*.1))); torchlight(1.0,e=5200,L=22); K.setface('happyArcs__' if f<826 else 'bigHappy__'); keylight(h+A([9,-26,8]),h,21000,'#fff0d2',8); keylight(A([95,-140,130]),A([0,30,55]),2300000,'#8fd0ff',50,KEY2); specks(h+A([0,-6,0]))
        return dict(focus=50,haze=dict(AIRH,d=1e6,sea=sea_((0,0,0),(.0014,.0085,.0230),60,190,0,rays=0),beams=list(BEAM)))
    def cam(s,f): g=ramp(f,L1-4,L2+10); return camto(lerp((5.0,-17,87.0),(30,-70,61.0),g),lerp((.4,0,93.0),(4.6,6,72.),g),62,f,12)
# ==== "Mount Everest? The whole mountain fits in here, and its top is still two kilometers under water."
KE=5.0
def wayV(f): u=clamp((f-L2)/(L3-L2)); return A([-60+26*ramp(f,L2+20,930),-6-30*ramp(f,L2+8,L2+30),keyf(f,[(L2-10,[-196]),(L2+30,[-250]),(918,[TOPZ+6]),(L3+8,[-532])])[0]])
def dirV(f): return orient(A([.25*math.cos(f*.07),-.05,-1.]),(.45,-.9,0))
@shot(L2,L3)
class Everest_:
    def act(s,f):
        sets('trench'); day(1.5,3.6,(-.42,-.88,.12)); wv(f,900); h=wayV(f); p=stroke(f*1.3,.1); p=head(p,30,-10); p=roomy(p,'R',.8); p=roomy(p,'L',.8); whole(K,p,h,dirV(f),KE); torchlight(-1); K.setface('shock__'); g=ramp(f,L2+10,896); keylight(h+A([-30,-90,40]),h,260000,'#f2fdff',30); keylight(A([-190,-260,-420]),A([20,60,-250]),5600000,'#cfeeff',110,KEY2); on=ramp(f,925,935)
        for o in(RUL,RT): o.hide_render=on<=.01
        WH.node_tree.nodes['Emission'].inputs[1].default_value=1.8*on
        return dict(focus=100,haze=dict(AIRH,d=9000,sea=sea_((.03,.50,.80),(.002,.024,.070),330,1500,0,y=-26.,rw=70,rz=420,rays=1.0,k=(.0014,.0004,.0001),far=5000,dim=.22)))
    def cam(s,f):
        g=ease(clamp((f-(L2+8))/56)); h=wayV(min(f,L2+30)); dd=math.exp(lerp(math.log(105),math.log(610),g))-.10*(f-L2); t=lerp(A([-56,40,-214]),A([2,40,-236]),g); q=ramp(f,893,943); dd=lerp(dd,440-.6*(f-893),q); t=lerp(t,A([6,40,-470]),q); yw=lerp(-.22,.0,ramp(f,L2,930)); e=A([t[0],0,t[2]])+dd*A([-math.sin(yw),-math.cos(yw),.03*(1-g)]); return camto(e,t,62,f,13,.2)
# ==== "Almost eleven thousand meters. The bottom of the world." He sinks feet first out of the dark and lands
TL=1044; HX,HY=0.0,0.0; G0=gz(0,0)
def wayL(f):
    z=G0+HIPZ-.05; 
    if f<TL: u=(TL-f)/30; return A([HX-.6*u,HY,z+7.2*u+1.6*u*u])
    return A([HX,HY,z])
SIT=arm(arm(lean(rest(),12),'R',(.45,-.55,-1)),'L',(.55,-.5,-1))
def sinkpose(f):
    k_=.26*math.sin(f*.30)*(1-ramp(f,TL-12,TL-3)); p=arm(arm(lean(rest(),4),'R',(.55,-.62,-.90+.10*math.sin(f*.11))),'L',(.95,-.25,.25+.15*math.sin(f*.16))); p['lL']=_limb(k_+.05,.08); p['lR']=_limb(-k_+.05,-.08); return p
STAND=arm(arm(lean(rest(),1),'R',(.42,-.55,-1)),'L',(.30,-.10,-1)); STAND['lL']=_limb(.0,.07); STAND['lR']=_limb(.0,-.07)
def silt(f,f0,x,y,z,k=1.0):                                                        # the soft mud goes up around his shoes and hangs there
    g=f-f0
    if not 0<=g<110: return []
    u=g/110; return [dict(kind='puff',c=(x,y,z+.7+1.5*u),r=((1.4+4.6*(1-math.exp(-g/12)))*k,(1.2+3.8*(1-math.exp(-g/12)))*k,(.7+1.7*(1-math.exp(-g/16)))*k),lo=(x-9,y-8,z-.2),hi=(x+9,y+8,z+7),t=f/30,move=(0,0,-.35),scale=2.2*k,amount=.80*(1-u)**2.6*min(1,g/3+.3),soft=1.3,rag=3.0,k=.55,steps=26,lit=(.50,.44,.34),shade=(.10,.10,.10))]
def bothaze(ds=52,**k): return dict(AIRH,d=1e6,sea=sea_((0,0,0),(.0010,.0050,.0135),60,ds,60.,rays=0),beams=list(BEAM),**k)
@shot(L3,L4)
class Land:
    def act(s,f):
        sets('bottom'); deep(.015); h=wayL(f); r=ramp(f,TL-2,TL+3)-ramp(f,TL+5,TL+18); p=mix(sinkpose(f),STAND,ramp(f,TL+6,TL+24)); p=lean(p,14*r); la=ramp(f,TL+12,TL+22); p=head(p,-26*la*math.sin((f-TL-10)*.10),6*(1-la)+8*r-4*la); 
        if f<TL: whole(K,p,h,rz(.12)@rx(.05*math.sin(f*.12)))
        else: p=dict(p); act(K,(HX,HY,G0-.05-.42*r),.12,p) if False else whole(K,squat(p,r),h-A([0,0,.40*r]),rz(.12))
        torchlight(1.0,e=6000,L=17); K.setface('nervous__d' if f<TL-3 else 'shock__' if f<TL+14 else 'neutralTalk__' if blink(f/30,2)==0 else 'neutralTalk__b'); e=s.cam(f)[0]; kl=ramp(f,1010,TL); keylight(lerp(h+A([-4.5,-9,2.0]),h+A([-3.5,-9,7]),kl),h+A([0,0,2]),2600-1000*kl,'#ffe9c4',4); keylight(A([14,24,16]),A([0,4,1]),5200,'#5fb0ff',10,KEY2); specks(h+A([0,2,3]))
        BK.pose(f,lambda f0:wayL(f0)+A([0,-.8,3.0]),lambda f0:(f0%46)<12)
        return dict(focus=12,vols=silt(f,TL,HX,HY,G0),haze=bothaze())
    def cam(s,f): g=ramp(f,L3,TL-6); q=ramp(f,TL-4,L4+10); h=wayL(f); e=lerp(lerp((-4.2,-12.0,G0+1.0),(-1.6,-11.8,G0+1.6),g),(1.4,-9.8,G0+3.0),q); t=lerp(lerp((-.4,0,h[2]*.72+1.0),(0,0,h[2]*.75+1.2),g),(0,0,G0+3.6),q); e,R_,a=camto(e,t,62,f,14); q_=hit(f,TL,.010,5); return e,R_@rx(q_*math.sin(f*2.1)),a
def squat(p,r): o=dict(p); o['lL']=o['lL']@_limb(.30*r,.10*r); o['lR']=o['lR']@_limb(-.22*r,-.10*r); return o
# ==== "I thought I was the first one here." Proud; and behind him something pale comes closer
BG0=A([3.25,1.25,G0+6.35])
def bagway(f): return keyf(f,[(L4,[8.5,19,10.2]),(L5,[6.2,8.0,9.0]),(1150,BG0),(1154,BG0+A([-.12,-.05,-.12]))])+A([.22*math.sin(f*.07),0,.16*math.sin(f*.09)])*(1-.9*ramp(f,1140,1150))
def standing(f,p): whole(K,p,A([HX,HY,G0+HIPZ-.05]),rz(.12))
PROUD=arm(arm(lean(rest(),-5),'R',(.50,-.70,-.90)),'L',(.95,-.10,-.35))
@shot(L4,L5)
class Proud:
    def act(s,f):
        sets('bottom'); deep(.015); p=mix(STAND,PROUD,ramp(f,L4,L4+14)); br=.8*math.sin(f*.16); p=lean(p,br*.8); p=arm(p,'R',(.50+.25*math.sin(f*.06),-.70,-.90)); p=head(p,20*math.sin((f-L4)*.095),-6); standing(f,p); torchlight(1.0,e=5200,L=17); K.setface('smug__b' if blink(f/30,3) else 'smug__'); h=hipof(K); keylight(h+A([-3.5,-9,6]),h+A([0,0,2]),1500,'#ffe9c4',4); bw=bagway(f); BAG.dim(.14); keylight(bw+A([5,9,7]),bw,1900,'#7fc4ff',4,KEY2); BAG.pose(f,bw,rz(.5+f*.012)@rx(.18),.92); specks(h+A([0,2,3])); BK.pose(f,lambda f0:A([0,-1.7,G0+5.0]),lambda f0:(f0%46)<12)
        return dict(focus=10,vols=silt(f,TL,HX,HY,G0),haze=bothaze(46))
    def cam(s,f): g=ramp(f,L4,L5+20); return camto(lerp((-1.6,-10.4,G0+4.0),(-1.0,-8.6,G0+4.4),g),lerp((.5,0,G0+3.7),(.7,0,G0+4.0),g),60,f,15)
# ==== "Then something touched my hand."  The hand hangs out to the side; the pale thing lays itself on it
TT=1150
L5_=0; OUT=arm(arm(lean(rest(),-1),'R',(.42,-.60,-.95)),'L',(1,-.28,-.10)); OUT['lL']=_limb(.0,.07); OUT['lR']=_limb(.0,-.07)
JUMPB=arm(arm(lean(rest(),-14),'R',(.90,-.30,.55)),'L',(.95,-.35,.65)); JUMPB['lL']=_limb(.35,.20); JUMPB['lR']=_limb(-.15,-.22)
def handpt(P,sd='L',z=-2.0): return (P.J['arm'+sd]@A([.5 if sd=='L' else -.5,0,z,1]))[:3]
def jp(f): u=(f-1163)/30; return max(0,9.0*u-13*u*u) if f>1163 else 0.0
@shot(L5,L6)
class Touch:
    def act(s,f):
        sets('bottom'); deep(.015); a=ramp(f,L5-8,L5+6); fr=ramp(f,TT,TT+2); sc_=ramp(f,1160,1169); p=mix(PROUD,OUT,a); p=lean(p,.7*math.sin(f*.16)*(1-fr)); p=head(p,(10-14*fr)*(1-sc_),(-6+8*fr)*(1-sc_)-8*sc_); p=mix(p,JUMPB,sc_); shk=sc_*math.sin(f*2.2)*.02; back=.9*ramp(f,1163,1174); whole(K,p,A([HX-back+shk,HY-.2*back,G0+HIPZ-.05+jp(f)]),rz(.12+.10*sc_)); torchlight(1.0,e=5200,L=17); K.setface('smug__' if f<TT-1 else 'mouthSmall__' if f<TT+5 else ('nervous__l' if f<1161 else 'scream__')); h=A([HX,HY,G0+HIPZ]); keylight(h+A([-3.5,-9,6]),h+A([0,0,2]),1500,'#ffe9c4',4)
        bw=bagway(f)+A([1.1,.5,-.3])*ramp(f,1163,L6); BAG.dim(.14); keylight(bw+A([5,8,7]),bw,2100,'#7fc4ff',4,KEY2); BAG.pose(f,bw,rz(.5+f*.012)@rx(.18)@ry(.22*ramp(f,TT-4,TT+6)),.92); specks(h+A([0,2,3])); BK.pose(f,lambda f0:A([0,-1.7,G0+5.0]),lambda f0:1163<f0<1176)
        return dict(focus=10,vols=silt(f,1163,HX-.2,HY,G0,.7),haze=bothaze(46))
    def cam(s,f): g=ramp(f,L5,TT); q=ramp(f,1160,1168); e=lerp(lerp((1.2,-9.0,G0+4.6),(1.5,-8.0,G0+4.7),g),(1.2,-9.6,G0+4.2),q); t=lerp(lerp((1.0,0,G0+3.9),(1.35,0,G0+3.3),g),(.5,0,G0+4.3),q); e,R_,a_=camto(e,t,60,f,16); q_=hit(f,1163,.012,6); return e,R_@rz(q_*math.sin(f*2.6)),a_
# ==== "A plastic bag. And that part is real."  He holds it up in the light of his lamp and looks at us
def heldbag(f,sq=.75,sway_=.0): BAG.dim(1.0); h=handpt(K,'L',-2.05); BAG.pose(f,h+A([0,0,.10]),rz(.35+.12*math.sin(f*.05))@rx(.10*math.sin(f*.08))@ry(.10*math.sin(f*.065)+sway_),1.12,full=.75,sq=sq); return h
SHOW=arm(arm(lean(rest(),1),'L',(.62,-.75,.62)),'R',(.55,-.85,-.05)); SHOW['lL']=_limb(.0,.07); SHOW['lR']=_limb(.0,-.07)
@shot(L6,L7)
class ABag:
    def act(s,f):
        sets('bottom'); deep(.015); p=lean(SHOW,.7*math.sin(f*.16)); a=ramp(f,1206,1216); p=head(p,32*(1-a)-2*a,-16*(1-a)+4*a,-6*a); q=ramp(f,1221,1226)-ramp(f,1230,1235); p=head(p,0,9*q,0,.0) if False else p; p['H']=p['H']@rx(10*D2*q); standing(f,p); h=heldbag(f); b_=h+A([.1,0,-1.6]); torchlight(1.0,b_,e=2600,L=15,cone=.6); K.setface('deadpan__b' if blink(f/30,1) else 'mouthSmall__' if f<1206 else 'deadpan__'); H_=A([HX,HY,G0+HIPZ]); keylight(H_+A([-3.0,-9,6]),H_+A([.6,0,2.4]),1500,'#ffe9c4',4); keylight(b_+A([4,7,6]),b_,1700,'#9fd4ff',4,KEY2); specks(H_+A([0,2,3])); BK.pose(f,lambda f0:A([0,-1.7,G0+5.0]),lambda f0:(f0%46)<12)
        return dict(focus=9,haze=bothaze(46))
    def cam(s,f): g=ramp(f,L6-4,1212); q=ramp(f,1210,L7+8); return camto(lerp(lerp((2.0,-8.6,G0+4.0),(1.6,-8.0,G0+4.4),g),(.8,-6.9,G0+4.9),q),lerp(lerp((1.2,0,G0+4.2),(1.0,0,G0+4.4),g),(.55,0,G0+4.8),q),58,f,17)
# ==== "A camera filmed one down here."  Seen by that camera itself: it stands on the mud, he comes close and looks into the lens
@shot(L7,L8)
class Rov:
    def act(s,f):
        sets('bottom'); deep(.015); c=ramp(f,1252,1270); p=arm(lean(SHOW,16*c+.6*math.sin(f*.16)),'L',(.42,-.95,.50)); wv_=ramp(f,1270,1277); p=arm(p,'R',(.8,-.45,.75+.45*math.sin(f*.75)*wv_),wv_); p=head(p,-10*(1-c)+7*math.sin(f*.14)*c,-2-15*c,5*math.sin(f*.11)); st=1.3*c; k_=.30*math.sin((f-1252)*.52)*(c*(1-c)*4); p['lL']=_limb(k_-.25*c,.07); p['lR']=_limb(-k_-.25*c,-.07); whole(K,p,A([HX+.2*c,HY-st,G0+HIPZ-.05]),rz(.04)); h=heldbag(f); torchlight(1.0,e=1500,L=9,cone=.4) if False else torchlight(.35,e=1500,L=9,cone=.35); K.setface('neutralTalk__d' if f<1258 else 'bigHappy__' if f>=1268 else 'shock__'); e=s.cam(f)[0]; keylight(e+A([-1.4,.4,1.3]),A([0,0,G0+3.6]),1750,'#eef8ff',.7); keylight(e+A([1.6,.4,1.3]),A([0,0,G0+3.6]),1750,'#eef8ff',.7,KEY2); specks(A([0,1,G0+5]))
        return dict(focus=9,grade=dict(sat=.62,grain=5.0,vig=.75),haze=bothaze(34))
    def cam(s,f): return camto((.7,-9.6,G0+2.5),(.55,0,G0+3.6),64,0,18,0)
# ==== "So I took it all the way back up."  Straight up with the bag, out of the dark into the light
def wayU(f): u=f-L8; return A([0,0,-200+.62*u+.085*u*u])
UPP=arm(arm(lean(rest(),-2),'L',(.42,-.10,1)),'R',(.75,-.15,-1))
@shot(L8,L9)
class Up:
    def act(s,f):
        g=ramp(f,L8,L9); sets(); deep(.05+.6*g); h=wayU(f); k_=.42*math.sin(f*.82); p=dict(UPP); p['lL']=_limb(k_,.05); p['lR']=_limb(-k_,-.05); p=head(p,-10,-20); whole(K,p,h,rz(.30)@rx(.08*math.sin(f*.3))@ry(.06*math.sin(f*.5))); hb=handpt(K,'L',-2.05); BAG.pose(f*2,hb,rz(.4)@rx(.12*math.sin(f*.5)),1.12,full=.45,sq=.85); torchlight(-1); K.setface('bigHappy__' if not blink(f/30,2) else 'bigHappy__b'); e=s.cam(f)[0]; keylight(e+A([-4,1,6]),h+A([0,0,2]),2300,'#f2fdff',4); specks(h+A([0,3,0]),(13,14,20)); BK.pose(f,lambda f0:wayU(f0)+A([0,.2,-1.5]))
        return dict(move=([o for L in K.parts.values() for o in L]+[BAG.o]+[q[0] for q in BAG.h],wayU(f+.5)-wayU(f-.5)),focus=12,haze=dict(AIRH,d=1e6,sea=sea_(tuple(A([.06,.85,1.3])*g**1.6),(.0005+.0*g,.003+.02*g,.010+.05*g),60,70,-200+60+40*g,rays=2.0)))
    def cam(s,f): h=wayU(f); g=ramp(f,L8,L9+4); return camto(h+lerp((-1.8,-11.5,5.0),(1.6,-11.8,-5.4),g),h+lerp((.2,0,1.0),(.2,0,1.6),g),62,f,19)
if G.get('hand'): whole(K,OUT,A([HX,HY,G0+HIPZ-.05]),rz(.12)); tell('hand '+str((handpt(K)-A([0,0,G0])).round(2)))
if G.get('check'): check(*G.get('range',(L0,L9)))
