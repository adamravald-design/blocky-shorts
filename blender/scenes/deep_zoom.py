# "How Deep Can You Go?", pictures 72-1071 and 1288-1315: one camera, no cuts. The surface always stands at the top and Klerk stays as big as he is; the picture zooms out while he sinks, so everything he passes gets smaller and moves up towards the surface (owner's wish).
G['world']='world_deep.py'; G.setdefault('exp',.25); G.setdefault('sat',1.12); G.setdefault('towerlit',.35)
# ==== world
G0_=dict(G); G['check']=0; G['wall']=0; exec(compile(open(HERE+'/scenes/deep_intro.py',encoding='utf-8').read(),'deep_intro','exec')); G['check']=G0_.get('check')
import runpy; DP_=runpy.run_path(HERE+'/../projects/deep/depth.py'); depth,line_,YS,surf,scale_,size_=[DP_[k_] for k_ in('depth','line','YS','surf','scale','size')]
Z0,Z1,Z2,Z3=TI,1072,1288,1316
# ==== the camera that never moves: straight from the side. sx, sy: places in the picture, 0..1 from the top left
CD=93.0; FOV=math.radians(40); VH=2*CD*math.tan(FOV/2); VW=VH*9/16; CX=float(hs(C3)[0])+.6; CZF=lambda f:-(.5-surf(f))*VH; CR=rot_(A([0,0,0.]),A([0,1.,0]),0); CAMF=lambda f:(A([CX,Y0-CD,CZF(f)]),CR,FOV)
def pos(sx,sy,f,y=0.0): q=(CD+y)/CD; return A([CX+(sx-.5)*VW*q,Y0+y,CZF(f)+(.5-sy)*VH*q])     # the place y behind him that is seen there on picture f
def big(y): return (CD+y)/CD
sy_=DP_['ypos']
def mu_(f): return scale_(f)*VH                                      # units for a meter
M0=mu_(C3); XM=.215                                                               # things he has passed gather in a row beside the measuring line
def mark(m,x0,f,y): s=size_(m,f); return pos(XM+(x0-XM)*min(1.,s),sy_(m,f),f,y),s*big(y)
hs0=hs; HX_=float(pos(.52,.565,C3)[0]); HZ_=float(pos(.52,.565,C3)[2])
def hs(f):                                                                        # under water he is slowed down softly and comes to rest where the camera wants him
    if f<=TI: return hs0(f)
    a=hs0(TI); vz=VS-GS*TA; u=(f-TI)/30; L_=a[2]-HZ_; return A([a[0]+(HX_-a[0])*(1-math.exp(-u/.2)),Y0,a[2]-L_*(1-math.exp(vz*u/L_))])
# ==== things on the way
_o=set(bpy.data.objects); LOW=open(HERE+'/scenes/deep_low.py',encoding='utf-8').read(); MID=open(HERE+'/scenes/deep_mid.py',encoding='utf-8').read(); cut_=lambda T,a,b:T[T.index(a):T.index(b)]; NS=dict(globals())
exec(compile(cut_(LOW,'FLOORM=','floor(\'sand1\''),'low1','exec'),NS); SHIP=[o for o in bpy.data.objects if o not in _o]; _o=set(bpy.data.objects)
exec(compile((cut_(LOW,'PM=560/','floor(\'sand2\'')).replace("P=g.outputs['Position']","P=node(nt,'ShaderNodeTexCoord').outputs['Object']"),'low2','exec'),NS); EV=NS['EV']; PKZ=NS['PKZ']; EVP=NS['EVP']
b=B(); b.cone((EVP[0],EVP[1]-.5,PKZ-17),.9,19,mat('pole','#e8e8e8',.4)[0],8,r2=.9); mk(b,'pole'); _x,_z=np.meshgrid(np.linspace(0,18,24),np.linspace(0,11,10),indexing='ij'); grid('flag',EVP[0]+.5+_x,EVP[1]-.5+1.6*np.sin(_x*.55),PKZ-18+_z,mat('flagred','#e5382c',.6)[0]); EVER=[o for o in bpy.data.objects if o not in _o]; _o=set(bpy.data.objects)
TW=burj(); TW=TW if hasattr(TW,'location') and TW.name in col.objects else put(TW,(0,0,0))[0]; TWS=[TW]; _o=set(bpy.data.objects)
b=B(); YS_=mat('sgn','#ffd21f',.45,Coat_Weight=.3)[0]; BS=mat('sgnb','#14181d',.5)[0]; b.box((0,0,0),(4.9,.16,2.9),BS); b.box((0,-.04,0),(4.62,.16,2.62),YS_); [b.cone((x,-.1,z),.10,.14,mat('scr','#c9ccd2',.2,Metallic=1.0)[0],10,ax=mu.Matrix.Rotation(math.pi/2,4,'X')) for x in(-2.12,2.12) for z in(-1.1,1.1)]; b.box((0,.10,1.62),(.5,.3,.42),BS); mk(b,'sign')
for s_,z_,h_ in(('332 m',1.55,-.42),('DEEPEST SCUBA DIVE',.44,.80)): o=letters(s_,z_,BS,.03); o.rotation_euler=(math.pi/2,0,0); o.location=(0,-.15,h_)
SIGN=[o for o in bpy.data.objects if o not in _o]; LN=Rope(2,.12,mat('rope','#f0e2b8',.8)[0],'line'); _o=set(bpy.data.objects)
def ledge():                                                                      # a shelf of rock that comes out of the left side; the ship stands on it. Its top is z=0, the ship's bow at x=BOW
    k=2 if FAST else 1; x=np.linspace(-60,232,300//k); v=np.linspace(0,1,160//k); X,Q=np.meshgrid(x,v,indexing='ij'); end=np.clip((232-X)/60,0,1)**.5; th=(26+34*np.clip(1-X/232,0,1))*end+2; a=(Q-.22)/.78; dn=np.where(Q<.22,0,a)*th; yy=np.where(Q<.22,70-(Q/.22)*110,-40+70*np.clip(a,0,1)**2); Y=yy*np.maximum(end,.08)-(fbm(X*.05,Q*7,5,3)-.5)*20*np.clip(a*6,0,1); Z=-dn+(fbm(X*.06,yy*.06,5,6)-.5)*np.where(Q<.22,3.,10.); return grid('ledge',X,Y,Z,ownmat('ledgerock','rock_face_03',46,'#8d8780',1.15,.5,.85,bump=1.6,dirt=.4))
LG=ledge(); BOW=40.0; SHIPG=bpy.data.objects.new('shipg',None); col.objects.link(SHIPG); SHR=bpy.data.objects.new('shipr',None); col.objects.link(SHR); SHR.parent=SHIPG; SHR.location=(BOW,-14,0); SHR.rotation_euler=(0,0,-1.12); LG.parent=SHIPG; LEDZ=-76.0; LG.location=(0,0,LEDZ); SHR.location[2]=LEDZ-2
for o in SHIP: o.parent=SHR
def group(L,n): e=bpy.data.objects.new(n,None); col.objects.link(e); [setattr(o,'parent',e) for o in L if o.parent is None]; return e
EVG=group(EVER,'everg'); SGG=group(SIGN,'signg')
# the deepest floor, cut open like the sea
FLM=ownmat('abyss2','brown_mud_dry',26,'#b9ab8e',1.3,.35,.95,bump=.9,dirt=.12); CTM=ownmat('cutrock2','rock_face_03',44,'#7d7a78',1.0,.5,.85,bump=1.6,dirt=.5); _n=260//(2 if FAST else 1); X,Y=np.meshgrid(np.linspace(-90,90,_n),np.linspace(0,1,_n)**1.6*260-9,indexing='ij'); FLZ=(fbm(X*.05,Y*.05,5,3)-.5)*2.4+(fbm(X*.4,Y*.4,4,8)-.5)*.3; FLZ-=float(FLZ[_n//2,np.argmin(np.abs(Y[0]))]); FL1=grid('floor',X,Y,FLZ,FLM); _q=np.linspace(0,1,60)[None,:]; FL2=grid('floorcut',np.repeat(X[:,:1],60,1),0*_q-9+0*X[:,:1]-(fbm(X[:,:1]*.1,_q*6,4,3)-.5)*1.5*np.clip(_q*8,0,1),FLZ[:,:1]-60*_q,CTM); FLG_=group([FL1,FL2],'floorg'); FLO=[FL1,FL2]
exec(compile(open(HERE+'/scenes/deep_animals.py',encoding='utf-8').read(),'deep_animals','exec')); HIDE+=[lambda f:[b_.show(False) for b_ in BEASTS.values()]]
WL=Whale(26.0); [K.extra.append(('armR',o_,np.eye(4))) for o_ in K.tor[:2]]; PLK=Glow(110 if FAST else 230,3,box=(34,26,44),size=(.16,.46)); BZ=Bubbles(60,1.6,2.6,5,rise=26.0,size=(.2,.85),spread=1.2); rg=random.Random(8)
DUST=[(put(_me,(0,0,0))[0],rg.random(),rg.random(),rg.random(),rg.uniform(.05,.15)) for _ in range(150 if FAST else 280)]
def clipz(m):                                                                     # nothing of what hangs in the sea is seen over the water
    n=m.node_tree; out=[q for q in n.nodes if q.bl_idname=='ShaderNodeOutputMaterial'][0]; src=out.inputs[0].links[0].from_socket; g=node(n,'ShaderNodeNewGeometry'); s=node(n,'ShaderNodeSeparateXYZ'); n.links.new(g.outputs['Position'],s.inputs[0]); mx=node(n,'ShaderNodeMixShader'); n.links.new(M2(n,'GREATER_THAN',s.outputs[2],-.05),mx.inputs[0]); n.links.new(src,mx.inputs[1]); n.links.new(node(n,'ShaderNodeBsdfTransparent').outputs[0],mx.inputs[2]); n.links.new(mx.outputs[0],out.inputs[0])
[clipz(m) for m in {m for o in EVER+TWS+[WL.body] for m in o.data.materials}]
SETS['marks']=EVER+TWS+SIGN+[LN.o]+SHIP+[LG]+FLO; NOWZ=lambda:frame.cur.__class__.__name__ in('Zoom','Rise')
HIDE+=[lambda f:WL.show(False),lambda f:PLK.show(False),lambda f:[setattr(o,'hide_render',True) for o in BZ.o],lambda f:[setattr(q[0],'hide_render',True) for q in DUST],lambda f:sets_marks_off()]
def sets_marks_off(): [setattr(o,'hide_render',True) for o in SETS['marks']]; camsky(None); [setattr(l,'hide_render',True) for l in SUNS.values()]; SUNO.light_linking.receiver_collection=None
# ---- the cliff he jumped from gets smaller too: it hangs on an empty at the left side of the picture
CUTS=[o for o in SETS['cut'] if o is not UC and o.name.split('.')[0]!='lip']; LIPO=[o for o in SETS['cut'] if o.name.split('.')[0]=='lip'][0]; EDGE=float(pos(0,0,C3)[0]); CL=bpy.data.objects.new('cliffg',None); col.objects.link(CL); CL.location=(EDGE,Y0,0); bpy.context.view_layer.update()
for o in CUTS: o.parent=CL; o.matrix_parent_inverse=mu.Matrix.Translation((-EDGE,-Y0,0))
def front(u,f=None): UC.location[1]=8.5*u; LIPO.location=(0 if f is None else -.9*max(0,f-C3)/30,8.5*u,-G.get('lipz',.12)*u)                        # the glass wall of the sea moves up to him
# ---- light: the sky stays a day, but where he is it gets dark. Every kind of thing has a sun of its own
_lp=node(_nt,'ShaderNodeLightPath'); _st=node(_nt,'ShaderNodeMix'); _nt.links.new(_lp.outputs['Is Camera Ray'],_st.inputs[0]); _fc=node(_nt,'ShaderNodeMath',operation='SUBTRACT'); _fc.inputs[0].default_value=1; _nt.links.new(_lp.outputs['Is Camera Ray'],_fc.inputs[1])
def camsky(amb,gain=1.35):
    a,c=WB.inputs[1],_mx.inputs[0]
    if amb is None: [_nt.links.remove(l) for q in(a,c) for l in list(q.links)]; return
    _st.inputs[2].default_value=amb; _st.inputs[3].default_value=gain; _nt.links.new(_st.outputs[0],a); _nt.links.new(_fc.outputs[0],c)
def coll(n,L): c=bpy.data.collections.new(n); [c.objects.link(o) for o in dict.fromkeys(L)]; return c
KOB=[o for L in K.parts.values() for o in L]+[e[1] for e in K.extra]+[BAG.o]+[q[0] for q in BAG.h]+list(K.tor[:2]); SUNS={}
for n_,L_ in(('klerk',KOB),('whale',WL.all),('zoo',[o for b_ in BEASTS.values() for o in b_.all if o.type!='LIGHT']),('ship',SHIP+[LG]),('floor',FLO),('ever',EVER),('marks',[q[0] for q in DUST]+list(FISH.o)+TWS+SIGN+[LN.o]+[o for L in DV.parts.values() for o in L]+[e[1] for e in DV.extra]+[DV.hose.o]),('land',CUTS+[LIPO])): SUNS[n_]=sun((-.42,-.80,.42) if n_!='land' else (.35,-.75,.62),0,'#f2fbff',2.0); SUNS[n_].light_linking.receiver_collection=coll('sun_'+n_,L_)
NONE_=coll('none',[]); 
def suns(**e): SUNO.data.energy=0; [(setattr(l,'hide_render',e.get(n,0)<=.001),setattr(l.data,'energy',e.get(n,0))) for n,l in SUNS.items()]
def lg(D,P): return float(np.interp(math.log(D),[math.log(a) for a,_ in P],[b for _,b in P]))
def off(f): return ramp(f,434,472)*(1-.55*(ramp(f,451,453)-ramp(f,453,456))) if f<1200 else 1-ramp(f,1299,1307)      # "the sun gave up": the light draws back up to the surface
def seaz(f):
    D=depth(f); m=mu_(f); g=off(f); dz=lg(D,[(14,50),(40,95),(332,360),(900,620),(3000,900)])*(1-g)+230*g; b_=lg(D,[(40,0),(332,.6),(900,1)]); top=np.exp(np.log(A(SEAS['top']))*(1-b_)+np.log(A([.02,.62,1.25]))*b_)
    return dict(top=tuple(top),deep=tuple(lerp((.0,.004,.014),(.0004,.0022,.0070),g)),dz=dz*m,ds=lg(D,[(14,300),(40,170),(332,62),(900,46)]),rays=1.8,rw=60,rz=max(3.,lg(D,[(14,170),(332,160),(3000,170)])*m),y=10.5,dim=lg(D,[(14,.42),(100,.40),(332,.30),(900,.22)])*(1-g)+.02*g*float(D<2500),k=(.0025,.0007,.0003))
# ==== everything that is not Klerk, on its place
def grow(f,a,b): return ease(clamp((f-a)/(b-a)))
def tipE(f): return min(8849.,depth(f)*grow(f,848,902)) if f<1200 else 8849.*(1-ramp(f,1291,1300))
def tipB(f): return min(828.,depth(f)*grow(f,296,320)) if f<1200 else 828.*(1-ramp(f,1303,1310))
def hang(f):                                                                      # returns nothing; puts all marks where they belong on picture f
    D=depth(f); m=mu_(f); t=f/30; s=m/M0; CL.scale=(s,)*3; [setattr(o,'hide_render',bool(s<.02)) for o in CUTS]
    # the diver at 40 m
    on=D<2500 and (f<1000 or D<600)
    if on: P,k=mark(40,.20,f,9.5); w=diver(min(f,186)); q=np.eye(4); q[:3,:3]*=k*SS*.86; q[:3,3]=P-w*k*SS*.86+A([0,0,(.45*max(0,f-164)**2/(max(0,f-164)+26)*.3 if f<400 else 0)*k*0]); DV.J={n:q@j for n,j in DV.J.items()}; DV.M=q@DV.M; DV.apply(); hose(DV); DV.hose.o.hide_render=False; DV.hose.c.bevel_depth=.055*k*SS*.86; DV.setface('worried__')
    else: DV.show(False); DV.hose.o.hide_render=True
    # the sign at 332 m and its rope
    P,k=mark(332,.862,f,5); P=P+A([7.0*max(0,k-1.1),0,0]); [setattr(o,'hide_render',k<.03 or k>9) for o in SIGN]; SGG.matrix_world=m4x(fr_(rz(.06*math.sin(t*1.7))@ry(.05*math.sin(t*2.1))*1.74*k,P)); LN.o.hide_render=k<.03 or k>9; LN.set([tuple(P+A([0,.2,3.2*k])),(P[0],P[1],-.1)]); LN.c.bevel_depth=.22*min(k,1.5)
    # the tower at 828 m
    T=tipB(f); P,k=mark(828,.80,f,8); u=mu_(f)*big(8); TW.hide_render=T<=1 or u>1.6; TW.scale=(u,)*3; TW.rotation_euler=(math.pi,0,.35); TW.location=(P[0],P[1],(828-T)*u+pos(0,surf(f),f,8)[2])
    # the mountain at 8,849 m
    T=tipE(f); P,k=mark(8849,.775,f,13); u=mu_(f)*big(13); q=u*8849/-PKZ; [setattr(o,'hide_render',T<=1 or k>6) for o in EVER]; EVG.scale=(q,)*3; EVG.location=(P[0]-EVP[0]*q,P[1]-EVP[1]*q,(8849-T)*u+pos(0,surf(f),f,13)[2])
    # the Titanic at 3,800 m
    k=size_(3800,f); q=KSH*k*(1-.66*ramp(f,846,884)); [setattr(o,'hide_render',k>2.2 or f<560) for o in SHIP+[LG]]; SHIPG.scale=(q,)*3; e_=pos(0,sy_(3800,f),f); SHIPG.location=(e_[0],Y0+14*KSH+20*ramp(f,846,872),e_[2]-FEET-10.*q)
    # the bottom at 10,935 m
    k=size_(10935,f); [setattr(o,'hide_render',k>2.6) for o in FLO]; FLG_.scale=(k,)*3; e_=pos(.5,sy_(10935,f),f); FLG_.location=tuple(e_)
def school(f):                                                                     # small fish at 62 meters, they stay there
    P,k=mark(62,.80,f,22); 
    if not .05<k<2.2: return
    FISH.pose(f,(0,0,0),-math.pi/2+.1)
    for o in FISH.o: o.location=P+A(o.location)*k*2.6+A([-.05*(f-140)*k,0,0]); o.scale=A(o.scale)*k*1.7; o.hide_render=bool(o.location[2]>-1)
KSH=.40; FEET=0.0
# ---- animals that live just there. Each one hangs at its true depth like everything else, and swims past while he is at that depth: (who, meters, picture they belong to, units long, y behind him, where to, [(picture, x)])
ZOO=[('turtle',17,116,11.5,12,(-1,-.38,.05),[(118,1.28),(160,.86),(206,.52)]),('sword',190,240,15.5,11,(1,-.14,-.03),[(230,-.35),(294,1.35)]),('squid',560,340,18,14,(-1,-.16,.02),[(336,1.38),(436,-.45)]),
     ('angler',890,480,13,12,(-1,-.55,0),[(454,1.30),(490,.90),(516,.72),(556,-.45)]),('dumbo',1650,800,9.5,10,(0,0,1),[(772,1.25),(804,.82),(824,.83),(852,1.30)]),('snail',7950,940,7.6,7,(-1,-.34,-.02),[(938,1.22),(1064,-.35)]),('snail2',7500,940,6.2,8,(-1,-.34,.02),[(944,1.36),(1071,-.25)])]
def zoo(f):
    for n,m,f0,k,y,h,X in ZOO:
        if not X[0][0]<=f<X[-1][0]: continue
        s=scale_(f)/scale_(f0); x=float(_PI([a for a,_ in X],[b_ for _,b_ in X])(f)); p=pos(XM+(x-XM)*min(1.,s),sy_(m,f)+.004*math.sin(f*.07+m),f,y); BEASTS[n].pose(f,p,h,k*s*big(y))
def bowtip(f): q=SHIPG.scale[0]; c,s_=math.cos(-1.12),math.sin(-1.12); l=A([0,G.get('bow',18.),NS['deckz'](A([G.get('bow',18.)+3]))[0]+.4]); return A(SHIPG.location)+q*A([BOW+c*l[0]-s_*l[1],-14+s_*l[0]+c*l[1],LEDZ-2+l[2]])
# ---- the whale: it comes up beside him as big as it really is beside him, then swims away to its own place at 2,992 m and stays there
WK=4.0
def whale(f,h):
    if not(528<=f<3000) : return
    a=ramp(f,604,640); g=ease(clamp((f-664)/74)); r1=DD*lerp(-24,6.2,ramp(f,530,596)*.35+.65*ease(clamp((f-530)/70)))+A([0,6.6-1.1*ramp(f,560,600),0])+WU*(2.5+.2*math.sin(f*.05)); r2=D3*(6.4+.4*math.sin(f*.03))+A([0,7.2,0])+W3*(3.3+.3*math.sin(f*.05)); near=h+(r1*(1-a)+r2*a)*K.k
    P,k=mark(2992,.80,f,12); k9=.62*k; P=P+A([.6*math.sin(f*.03),0,.4*math.sin(f*.05)])*k; p=near*(1-g)+P*g; kk=math.exp(math.log(WK)*(1-g)+math.log(k9)*g); d=nrm(DD*(1-a)+D3*a); d=nrm(d*(1-g)+nrm(A([.95,-.25,-.10]))*g); wk=ramp(f,640,645)-ramp(f,652,657); lid=1-ramp(f,594,602) if f<604 else max(wk,ramp(f,690,693)-ramp(f,695,699))
    if kk<.03 or f>=1297: return
    WL.pose(f,p,d,lid=lid,smile=ramp(f,626,644),beat=1.1,k=kk)
DD=nrm(A([.96,-.22,-.13])); DB=nrm(A([.97,-.18,.02])); WU=nrm(np.cross(np.cross(DD,[0,0,1.]),DD)); D3=nrm(A([.92,-.20,-.30])); W3=nrm(np.cross(np.cross(D3,[0,0,1.]),D3))
# ==== Klerk: always there, always as big; how he is turned, what he does
KING=arm(arm(lean(rest(),-4),'L',(1,-.12,.18)),'R',(1,-.12,.18)); KING['lL']=_limb(-.05,.05); KING['lR']=_limb(.10,-.05)
def path(f):                                                                      # where his hips are in the picture
    x=keyf(f,[(99,[.52]),(180,[.52]),(220,[.365]),(296,[.365]),(332,[.42]),(424,[.45]),(470,[.52]),(527,[.50]),(560,[.40]),(690,[.40]),(735,[.44]),(758,[.40]),(790,[.40]),(842,[.40]),(864,[.435]),(892,[.375]),(1000,[.42]),(1044,[.45]),(1072,[.45])])[0]; k=kk_(f); st=.5*VH**-1*0
    y=keyf(f,[(99,[.565]),(424,[.565]),(470,[.60]),(527,[.60]),(560,[.585]),(735,[.585]),(757,[.50]),(842,[.50]),(885,[.565]),(945,[.565]),(975,[.50]),(1010,[.50])])[0]; p=pos(x,y,f); stand=lambda sy: pos(x,sy,f)[2]+HIPZ*k-.05*k
    a=ramp(f,758,774)-ramp(f,842,862); a=a if 758<f<862 else 0; bt=bowtip(f) if a else p; p=p*(1-a)+a*A([bt[0],bt[1],bt[2]+HIPZ*k-.05*k]); j_=clamp((f-842)/26); p=p+A([-.8*math.sin(math.pi*j_),-13*math.sin(math.pi*clamp((f-842)/44)),4.5*math.sin(math.pi*clamp((f-842)/20))]); b_=ramp(f,985,1030) ; zb=stand(sy_(10935,f))+(TLZ(f)); p[2]=p[2]*(1-b_)+b_*zb if f<1044 else stand(sy_(10935,f)); fl=(1-a)*(1-ramp(f,1000,1040)); return p+A([.35*math.sin(f*.045),0,.45*math.sin(f*.083)+1.1*math.sin(2*math.pi*(f/SW+.30-.18))*.45])*fl
def TLZ(f): u=max(0,1044-f)/30; return 9.0*u*u+3.0*u
DECK=.0
def kk_(f): return SS*(1-.12*(ramp(f,196,222)-ramp(f,424,460))-.10*(ramp(f,752,785))-.10*ramp(f,850,890)+.20*ramp(f,1000,1040))
def hipz(f):
    g=ramp(f,C3-12,C3+14); return hs(f)*(1-g)+path(max(f,99))*g if f<C3+14 else path(f)
def dn(f): return face_dir(f)
def up_(f): return rz(.30-.12*math.sin(f*.05))@rx(.06*math.sin(f*.08))@ry(.05*math.sin(f*.06))
def side_(f): return orient(DB+A([0,-.04*math.sin(f*.1),-.10*ramp(f,604,640)]),(-.20,-.97,-.14))@rx(.05*math.sin(f*.16))
def stnd(f): return rz(.24)@rx(.03*math.sin(f*.1))
def sunk(f): return rz(.12)@rx(.05*math.sin(f*.12)*(1-ramp(f,1030,1044)))
def turnz(f):
    R_=dn(f)
    for a,b_,fn in((428,466,up_),(527,551,side_),(740,764,stnd),(846,882,dn),(946,974,sunk)):
        if f>a: R_=slerp(R_,fn(f),ramp(f,a,b_))
    return R_
def lit(f): return 0 if f<484 else [1,.15,.9,.35][int(f-484)] if f<488 else 1.0
SINK=lambda f:NSsink(f)
def NSsink(f): k_=.26*math.sin(f*.30)*(1-ramp(f,1032,1041)); p=arm(arm(lean(rest(),4),'R',(.55,-.62,-.90+.10*math.sin(f*.11))),'L',(.95,-.25,.25+.15*math.sin(f*.16))); p['lL']=_limb(k_+.05,.08); p['lR']=_limb(-k_+.05,-.08); return p
STANDZ=arm(arm(lean(rest(),1),'R',(.42,-.55,-1)),'L',(.30,-.10,-1)); STANDZ['lL']=_limb(.0,.07); STANDZ['lR']=_limb(.0,-.07)
def posez(f):
    p=stroke(f,.30)
    if f<424: p=head(p,-10+8*math.sin(f*.05)-20*(ramp(f,122,136)-ramp(f,150,164))+34*(ramp(f,250,262)-ramp(f,284,292))+30*(ramp(f,322,336)-.4*ramp(f,372,386)),-20-10*ramp(f,322,336)); w=ramp(f,236,250); return roomy(p,'R',.9,w) if w>0 else p
    if f<545:
        w=ramp(f,432,462); q=mix(TREAD,HOLD,ramp(f,474,486)); sw=ramp(f,488,500); q=arm(q,'L',(.80,-.50-.12*math.sin(f*.24),-.35+.14*math.cos(f*.24))); q=arm(q,'R',lerp((.42,-.40,-1),(.80,-.60,-.38),(.5-.5*math.cos((f-488)*.13))*sw)) if f>=486 else q; k_=.22*math.sin(f*.28); q['lL']=_limb(k_,.08); q['lR']=_limb(-k_,-.08); hd=ramp(f,474,484); p0=roomy(head(p,18*(1-ramp(f,424,444)),-16),'R',.9); p=mix(p0,q,w); up=ramp(f,440,452)-ramp(f,466,478); p=mix(p,PULL,ramp(f,466,476)*(1-hd)); p=head(p,10*(1-w)+(18*math.sin((f-484)*.10))*hd,-30*(1-w)-30*up*w+2*w)
    if f>=527:
        lk=ramp(f,592,601)-ramp(f,662,676)+ramp(f,700,710); q=stroke(f*1.5-.5*0,.0,1.0,.42) if f<700 else stroke(f*1.5,.0,1.0,.42); q=mix(q,AHEAD,.9*(ramp(f,574,592)-ramp(f,640,660))); wv_=ramp(f,708,722)-ramp(f,738,750); q=mix(q,arm(q,'L',(.75,-.45,.95+.35*math.sin(f*.55))),wv_); q=head(q,-6,-5-6*lk,TILT*(1-ramp(f,738,752))*(1-.2*lk)); q=roomy(q); p=mix(p,q,ramp(f,527,545)) if f<545 else q
    if f>746: q=lean(KING,0,3*math.sin(f*.13)); q=head(q,4,-8,4*math.sin(f*.13)); r0=mix(STANDZ,q,ramp(f,800,814)); p=mix(p,r0,ramp(f,748,772))
    if f>838: q=stroke(f,.30); q=head(q,24*(ramp(f,862,880)),-14); q=roomy(q,'R',.8); q=roomy(q,'L',.8); p=mix(p,q,ramp(f,843,866))
    if f>944: p=mix(p,NSsink(f),ramp(f,946,970))
    if f>1040: r=ramp(f,1042,1047)-ramp(f,1049,1062); p=mix(p,STANDZ,ramp(f,1050,1068)); p=lean(p,14*r); p=dict(p); p['lL']=p['lL']@_limb(.30*r,.10*r); p['lR']=p['lR']@_limb(-.22*r,-.10*r); la=ramp(f,1056,1066); p=head(p,-26*la*math.sin((f-1054)*.10),6*(1-la)+8*r-4*la)
    return p
def facez(f):
    B_=blink(f/30,3)
    if f<204: return 'nervous__b' if B_ else 'nervous__'+('l' if 124<f<156 else 'd' if f>172 else '')
    if f<262: return nerv(f,'d')
    if f<296: return 'smug__b' if B_ else 'smug__'
    if f<424: return nerv(f) if f<306 else 'shock__b' if B_ else 'shock__'
    if f<527: return 'shock__u' if 442<=f<468 else ('shock__b' if B_ else 'shock__') if f>=488 else nerv(f,'')
    if f<622: return 'hollowShock__' if f>=604 else ('nervous__b' if B_ else 'nervous__l' if f<594 else 'nervous__u') if f>=576 else nerv(f)
    if f<750: return ('bigHappy__b' if B_ else 'bigHappy__l' if f<646 else 'bigHappy__') if f<668 or f>=708 else 'happyArcs__'
    if f<842: return nerv(f,'d') if f<778 else ('shock__b' if B_ else 'shock__d') if f<806 else 'happyArcs__' if f<826 else 'bigHappy__'
    if f<1000: return nerv(f,'d') if f<856 else 'shock__b' if B_ else 'shock__'
    return 'nervous__d' if f<1041 else 'shock__' if f<1058 else 'neutralTalk__b' if B_ else 'neutralTalk__'
_fl=[0.0]
for q_ in range(C3,Z1+2): _fl.append(_fl[-1]+.34+.55*math.log(depth(q_+1)/depth(q_))*12)
FLOW=lambda f:float(np.interp(f,range(C3,C3+len(_fl)),_fl))
def dust(f,c,box=(24,20,40),up=0.0):                                              # small things in the water that stream up past him while he sinks
    for o,u,v,w,r in DUST: q=[cc-b_+((x*2*b_+fl-cc)%(2*b_)) for x,cc,b_,fl in zip((u,v,w),c,box,(0,0,up))]; e=max(abs(a-cc)/b_ for a,cc,b_ in zip(q,c,box)); o.hide_render=bool(q[2]>-1.0 or q[1]<12); o.location=q; o.scale=(max(1e-4,r*clamp((1-e)*6)),)*3
def wetlight(f):
    """how much daylight still reaches him, 0..1"""
    return lg(depth(f),[(20,1),(332,.80),(1000,.50)])*(1-off(f))
SHOTS[:]=[q for q in SHOTS if q.a in(-1,E1,E2)]; [setattr(q,'b',Z0) for q in SHOTS if q.a==-1]; SIDE=[q for q in SHOTS if q.a==-1][0]
def sidecam(f): return type(SIDE).cam(SIDE,f)
@shot(Z0,C3)
class Under:                                                                      # he goes in, and the camera comes to rest straight from the side
    def act(s,f): r=type(SIDE).act(SIDE,f); u=ramp(f,TI+4,C3); front(u); a=ramp(f,TI+4,C3-1); camsky(1.35*(1-a)+.62*a,1.35+.95*a); K_=hipz(f); T=np.eye(4); T[:3,3]=K_-hipof(K); K.J={n:T@j for n,j in K.J.items()}; K.M=T@K.M; K.apply(); torchlight(-1); r['haze']=dict(AIRH,d=4000,sea=dict(SEAS,y=10.5*u)); return r
    def cam(s,f): a=sidecam(f); g=ramp(f,TI,C3); return a[0]*(1-g)+CAMF(C3)[0]*g,slerp(a[1],CR,g),FOV
@shot(C3,Z1)
class Zoom:
    def act(s,f):
        sc.cycles.transparent_max_bounces=64; sets('cut','marks'); day(1.35,5.2,(.35,-.75,.62)); waves(f,lg(depth(f),[(14,330),(332,260),(1000,170),(4000,112),(10935,94)]),min(7.,(M0/mu_(f))**.5)); front(1.0,f); D=depth(f); l=wetlight(f); camsky(max(.012,.62*l),2.3); hang(f); h=hipz(f); K.k=1.0; k=kk_(f); p=posez(f)
        whole(K,p,h,turnz(f),k); L_=lit(f)
        if f>=475: torchlight(L_ if f>=484 else 0,e=5200*16,L=15*4); K.tor[2].data.shadow_soft_size=1.2; [b_.update(e=b_['e']/4,r=1.2) for b_ in BEAM]
        else: torchlight(-1)
        K.setface(facez(f)); whale(f,h)
        rv=ramp(f,585,606); sh=ramp(f,764,800); fl=ramp(f,918,950); suns(klerk=4.2*l,land=5.2,marks=4.6,zoo=4.6*l if f<445 else .55 if f<600 else 3.2,whale=2.6*rv,ever=9.0,ship=3.8*sh,floor=2.2*fl); bnc=L_*.75
        keylight(h+A([14,-60,28]),h,90000*l+62000*bnc+500,'#f2fdff' if l>.12 else '#ffe9c4',26); keylight(h+A([26,30,16]),h,7000*(1-l)+(26000 if 545<f<750 else 0)*rv,'#59b8ff',16,KEY2)
        dust(f,h+A([0,8,4]),up=FLOW(f)); gl=ramp(f,490,515)
        if 0<gl and f<1008: PLK.pose(f,h+A([0,14,0]),lambda g_:ramp(f,490+g_*5,502+g_*5)*.7*(1-ramp(f,980,1010)),push=lambda q_:q_ if q_[2]<-17 else A([0,0,-9999.]),flow=(0,0,9))
        BZ.pose(f,lambda f0:hipz(f0)+turnz(f0)@A([0,-.7,2.4])*4+A([4.6,3.0,1.0]),lambda f0:f0>C3-6 and (f0%46)<15 and not 790<f0<842); [setattr(o,'hide_render',True) for o in BZ.o if o.location[2]>-1.5]
        school(f); zoo(f)
        return dict(focus=93,vols=siltz(f,1044,h),haze=dict(AIRH,d=4000,sea=seaz(f),beams=list(BEAM)))
    def cam(s,f): return CAMF(f)
def siltz(f,f0,h):
    g=f-f0
    if not 0<=g<110: return []
    u=g/110; z=pos(.5,sy_(10935,f),f)[2]; return [dict(kind='puff',c=(h[0],Y0-1,z+2.6+6*u),r=(5.6+18*(1-math.exp(-g/12)),5+12*(1-math.exp(-g/12)),2.8+6.8*(1-math.exp(-g/16))),lo=(h[0]-30,Y0-16,z-.5),hi=(h[0]+30,Y0+16,z+26),t=f/30,move=(0,0,-1.2),scale=8,amount=.8*(1-u)**2.6*min(1,g/3+.3),soft=1.3,rag=3.0,k=.14,steps=26,lit=(.50,.44,.34),shade=(.10,.10,.10))]
# ==== "So I took it all the way back up": the same picture backwards, very fast. Everything he passed grows again and falls away under him
UPP=arm(arm(lean(rest(),-2),'L',(.42,-.10,1)),'R',(.75,-.15,-1))
def hipu(f): return pos(.50,keyf(f,[(Z2,[.603]),(Z2+12,[.575]),(Z3,[.50])])[0],f)
@shot(Z2,Z3)
class Rise:
    def act(s,f):
        sc.cycles.transparent_max_bounces=64; sets('cut','marks'); day(1.35,5.2,(.35,-.75,.62)); waves(f,lg(depth(f),[(14,330),(332,260),(1000,170),(4000,112),(10935,94)]),min(7.,(M0/mu_(f))**.5)); front(1.0,f); l=wetlight(f); camsky(max(.05,.62*l),2.3); hang(f); h=hipu(f); k_=.40*math.sin(f*.80); p=dict(UPP); p['lL']=_limb(k_,.05); p['lR']=_limb(-k_,-.05); p=head(p,-10,-20); whole(K,p,h,rz(.30)@rx(.08*math.sin(f*.3))@ry(.06*math.sin(f*.5)),SS); torchlight(-1); K.setface('bigHappy__b' if blink(f/30,2) else 'bigHappy__'); BAG.dim(1.0); hb=(K.J['armL']@A([.5,0,-2.05,1]))[:3]; BAG.pose(f*2,hb,rz(.4)@rx(.12*math.sin(f*.5)),4.4,full=.45,sq=.85); whale(f,h)
        suns(klerk=4.2*l,land=5.2,marks=4.6,whale=2.6,ever=9.0,ship=3.8,floor=2.2); keylight(h+A([14,-60,28]),h,90000*max(l,.7),'#f2fdff',26); keylight(h+A([26,30,16]),h,7000*(1-l),'#59b8ff',16,KEY2); dust(f,h+A([0,8,4]),up=-FLOW(Z1)*0-5.0*(f-Z2)); BZ.pose(f,lambda f0:hipu(f0)+A([0,.8,-6]),lambda f0:f0>=Z2-8); [setattr(o,'hide_render',True) for o in BZ.o if o.location[2]>-1.5]
        return dict(focus=93,haze=dict(AIRH,d=4000,sea=seaz(f)))
    def cam(s,f): return CAMF(f)
_old=[(q,type(q).act) for q in SHOTS if q.a in(-1,E1,E2)]
for q_,a_ in _old: type(q_).act=(lambda a_:lambda s,f:(front(0.0),setattr(CL,'scale',(1,)*3),a_(s,f))[-1])(a_)
tell('zoom: %.2f units a meter at the start, he is %.1f deep there, the camera wants %.1f'%(M0,hs(C3)[2],pos(.5,.565,C3)[2]))
if G.get('check'): check(*G.get('range',(Z0,Z1)))
