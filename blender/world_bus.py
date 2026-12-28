# The world of "The School Bus Had Legs": a yellow school bus on six long jointed legs, a mountain road in the fog, a bus stop. After kit.py and realkit.py.
# Everything that moves has its textures in its own space (Object), so nothing swims when the bus walks. The bus looks to -Y; its middle, at floor height, is (0,0,0); 1 unit is 1/5 of a child.
D2R=math.pi/180
FROST=(9000,9100)                                                                   # no snow here
def ownmat(name,a,scale,tint,gain=1.0,sat=1.0,rough=.6,metal=0.0,bump=.25,wear=None,dirt=.55,coat=0.0):
    """a scan in the object's own space, tinted; wear=(colour picture, how much): scratched edges that show another metal"""
    m,nt,b=mat(name,'#888888',rough); L=nt.links; P=node(nt,'ShaderNodeTexCoord').outputs['Object']; g=node(nt,'ShaderNodeNewGeometry')
    c=ptex(nt,a,'Diffuse',scale,True,P); hs=node(nt,'ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=sat; hs.inputs['Value'].default_value=gain; L.new(c,hs.inputs['Color']); c=mixc(nt,1.0,hs.outputs[0],srgb(tint),'MULTIPLY'); met=metal; ro=rough
    if wear:
        nz=node(nt,'ShaderNodeTexNoise',i_Scale=.9,i_Detail=9,i_Roughness=.72); L.new(P,nz.inputs['Vector']); e=ramp2(nt,g.outputs['Pointiness'],.502,.56); f=ramp2(nt,M2(nt,'ADD',nz.outputs[0],M2(nt,'MULTIPLY',e,.05)),*wear[1]); c=mixc(nt,f,c,ptex(nt,wear[0],'Diffuse',5,True,P)); ro=node(nt,'ShaderNodeMix'); L.new(f,ro.inputs[0]); ro.inputs[2].default_value=rough; ro.inputs[3].default_value=.85; L.new(ro.outputs[0],b.inputs['Roughness'])
    if dirt: ao=node(nt,'ShaderNodeAmbientOcclusion',samples=4); ao.inputs['Distance'].default_value=2.2; d=ramp2(nt,ao.outputs['AO'],.25,.85); c=mixc(nt,M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',1.0,d),dirt),c,srgb('#16110c'))
    L.new(c,b.inputs['Base Color']); b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.18
    bp=node(nt,'ShaderNodeBump',i_Strength=.6,i_Distance=bump); L.new(ptex(nt,a,'Displacement',scale,False,P),bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
PAINT=ownmat('paint','plastered_wall_04',7,'#ffb100',2.0,.0,.34,bump=.03,wear=('rusty_metal_02',(.635,.70)),coat=.5)
BLACK=ownmat('busblack','plastered_wall_04',5,'#17171a',1.0,.0,.5,bump=.04,wear=('rusty_metal_02',(.70,.80)))
STEEL=ownmat('steel','rusty_metal_02',5,'#8f8d92',.9,.45,.42,metal=.75,bump=.10)
RUBBER=ownmat('rubber','plastered_wall_04',3,'#0f0f11',.8,.0,.85,bump=.08)
CHROME,_,_=mat('chrome','#c9ccd2',.16,Metallic=1.0)
SEAT=mat('seat','#6b3b22',.6)[0]
PANE,_,_=mat('pane','#1a2228',.06,Transmission_Weight=.75,IOR=1.1,Alpha=.55)
EYE=glow('eye','#ffd9a0',38); EYER=glow('eyered','#ff2a14',14); EYEA=glow('eyeamber','#ff9a1c',10); INLIT=glow('inlit','#ffc070',5.5)
def text(s_,size,m,depth=.04):
    c=bpy.data.curves.new('t','FONT'); c.body=s_; c.font=bpy.data.fonts.load(HERE+'/../public/fonts/Poppins-Bold.ttf',check_existing=True); c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=depth; o=bpy.data.objects.new('t',c); col.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(m); return me
def bus_body(lit=True):
    """one mesh for everything that is stiff: shell with real window holes, hood, grille, lamps, seats, wheels' axles"""
    R.seed(5); b=B(); W,L0,L1=8.8,-11.0,14.0; mid=(L0+L1)/2; ln=L1-L0; wz0,wz1=5.0,7.9
    dy=-7.72; b.box((0,(dy+L1)/2,2.5),(W,L1-dy,5.0),PAINT); b.box((-1.6,(L0+dy)/2,2.5),(5.6,dy-L0+.4,5.0),PAINT); b.box((W/2-1.5,L0+.33,2.5),(3.0,.66,5.0),PAINT); b.box((W/2-1.5,(L0+dy)/2,.35),(3.0,dy-L0,.9),BLACK); b.box((2.05,(L0+dy)/2,1.6),(1.7,dy-L0-.7,1.7),STEEL); b.box((1.35,(L0+dy)/2,3.2),(.5,dy-L0-.7,1.6),STEEL); b.box((0,mid,8.75),(W,ln,1.9),PAINT); b.box((0,mid,9.75),(W-1.5,ln-.9,.9),PAINT); b.box((0,mid,.15),(W-.6,ln-.4,.9),BLACK)
    for sd in(-1,1):                                                                 # window posts and frames
        n=8
        for i in range(n+1): y=L0+.35+i*(ln-.7)/n; b.box((sd*(W/2-.22),y,6.45),(.5,.62,3.2),PAINT)
        for i in range(n if sd<0 else n):
            if sd>0 and i==0: continue                                                # the door is here
            y=L0+.35+(i+.5)*(ln-.7)/n; w_=(ln-.7)/n-.55; b.box((sd*(W/2-.2),y,6.45),(.10,w_,2.9),PANE); b.box((sd*(W/2-.12),y,5.35 if G.get('winopen') else 6.62),(.22,w_,.16),BLACK); [b.box((sd*(W/2-.1),y,z),(.26,w_+.1,.16),BLACK) for z in(wz0+.06,wz1-.06)]; [b.box((sd*(W/2-.1),y+s*w_/2,6.45),(.26,.16,2.9),BLACK) for s in(-1,1)]
        for z in(1.2,2.9,4.5): b.box((sd*(W/2+.05),mid if sd<0 else (dy+L1)/2,z),(.26,ln-.5 if sd<0 else L1-dy-.3,.34),BLACK)
        for y in range(int(L0)+1 if sd<0 else int(dy)+1,int(L1)): b.box((sd*(W/2+.03),y,3.7),(.10,.10,1.1),PAINT)                                                                  # rivet lines
    b.box((0,L1-.2,6.45),(W-1,.4,3.2),PAINT); b.box((0,mid,8.05),(W-.5,ln-.5,.12),SEAT)
    b.box((0,mid,7.86),(1.1,ln-2.5,.10),INLIT) if lit else None
    for i in range(7):
        y=L0+3.6+i*3.0
        for sd in(-1,1): b.box((sd*2.6,y,5.1),(2.9,.5,2.0),SEAT); b.box((sd*2.6,y-.9,4.4),(2.9,1.9,.5),SEAT)
    # front: windscreen, sign, hood, grille, bumper, lamps
    y=L0; [b.box((s*(W/2-.35),y+.15,6.5),(.7,.6,3.2),PAINT) for s in(-1,1)]; b.box((0,y+.12,6.5),(.26,.34,3.1),BLACK); b.box((0,y+.12,6.5),(W-1.0,.10,3.0),PANE); [b.box((0,y-.05,z),(W-.9,.36,.22),BLACK) for z in(5.0,7.95)]
    for s in(-1,1): b.box((s*1.9,y-.12,5.75),(.10,.10,1.9),BLACK,(0,s*.75,0))                                                                           # wipers
    b.box((0,y-.15,8.85),(5.6,.5,1.35),PAINT); b.box((0,y-.42,8.85),(5.0,.12,1.0),BLACK)
    for s in(-1,1): [b.cone((s*x_,y-.05,8.9),.46,.42,BLACK,16,ax=mu.Matrix.Rotation(math.pi/2,4,'X')) or b.cone((s*x_,y-.30,8.9),.36,.28,m_,16,ax=mu.Matrix.Rotation(math.pi/2,4,'X')) for x_,m_ in((3.35,EYEA),(4.05,EYER))]
    b.box((0,y-3.3,2.7),(6.6,6.8,4.0),PAINT); b.box((0,y-3.1,4.75),(5.6,6.4,.7),PAINT); [b.box((s*3.55,y-3.6,1.9),(1.9,6.2,2.7),PAINT) for s in(-1,1)]
    b.box((0,y-6.75,2.95),(4.5,.4,3.1),BLACK); [b.box((x_,y-6.98,2.95),(.17,.16,2.8),CHROME) for x_ in np.linspace(-1.95,1.95,11)]; [b.box((0,y-7.0,z),(4.6,.2,.24),CHROME) for z in(1.42,4.48)]
    b.box((0,y-7.35,.55),(9.0,.75,1.15),BLACK); [b.box((s*2.5,y-7.0,-.2),(.5,.8,.5),STEEL) for s in(-1,1)]
    X_=mu.Matrix.Rotation(math.pi/2,4,'X')
    for s in(-1,1): b.cone((s*3.5,y-6.55,2.9),1.12,.55,BLACK,24,ax=X_); b.cone((s*3.5,y-7.0,2.9),1.02,.18,CHROME,24,ax=X_,r2=.92); b.cone((s*3.5,y-7.05,2.9),.84,.16,EYE,24,ax=X_,r2=.7); b.box((s*3.5,y-6.9,1.62),(1.2,.3,.42),EYEA)
    for s in(-1,1): b.box((s*5.05,y-4.9,5.2),(.16,.16,2.4),BLACK,(0,s*.20,0)); b.box((s*4.0,y-4.9,4.12),(1.95,.18,.18),BLACK); b.box((s*4.2,y-4.4,5.95),(2.0,.14,.14),BLACK,(0,0,-s*.42)); b.box((s*5.55,y-5.0,6.3),(1.15,.24,1.6),BLACK); b.box((s*5.55,y-4.86,6.3),(.95,.06,1.4),CHROME)         # mirrors
    # belly: beams, pipe, tank
    [b.box((s*2.1,mid-2,-.55),(.6,ln+5,.8),STEEL) for s in(-1,1)]; [b.box((0,q,-.6),(5.4,.4,.5),STEEL) for q in np.linspace(L0-4,L1-1.5,8)]; b.cone((3.3,L1+.2,-.9),.28,15,STEEL,10,ax=X_); b.box((-3.4,3,-.8),(1.8,4.2,1.5),BLACK)
    for q in(L0-3.7,8.2): b.cone((-4.6,q,-1.1),.32,9.2,STEEL,10,ax=mu.Matrix.Rotation(math.pi/2,4,'Y')); [b.box((s*3.0,q,-1.1),(.7,.9,.9),STEEL) for s in(-1,1)]
    return b.obj('busbody')
def bus_wheel():
    b=B(); Y_=mu.Matrix.Rotation(math.pi/2,4,'Y'); b.cone((-.55,0,0),1.75,1.1,RUBBER,28,ax=Y_); [b.box((0,1.74*math.cos(a),1.74*math.sin(a)),(1.05,.30,.22),RUBBER,(a-math.pi/2,0,0)) for a in np.arange(26)*2*math.pi/26]; b.cone((-.62,0,0),1.0,1.24,CHROME,20,ax=Y_); b.cone((-.68,0,0),.42,1.36,BLACK,12,ax=Y_); [b.cone((-.70,.70*math.cos(a),.70*math.sin(a)),.10,1.40,BLACK,6,ax=Y_) for a in np.arange(8)*math.pi/4]; return b.obj('buswheel')
def door_leaf(): b=B(); b.box((.0,.72,4.1),(.16,1.42,6.9),BLACK); b.box((.06,.72,4.6),(.12,1.02,4.9),PANE); b.box((.0,.72,1.2),(.24,1.1,.5),PAINT); b.box((.1,.72,4.1),(.10,.08,6.5),BLACK); return b.obj('busdoor')     # hinge at 0, reaches 1.44 along +Y
# ---- one leg: hip ball, thigh with a piston, knee, shin that gets thinner, ankle, three claws. Lengths are fixed: the leg is bent, never stretched
LT,LS=13.5,29.0
def bone(b,Ln,r0,r1,rings,m=STEEL):                                                  # a beam along -Z from 0 to -Ln
    X_=mu.Matrix.Rotation(math.pi,4,'X'); b.cone((0,0,0),r0,Ln,m,8,ax=X_,r2=r1); [b.cone((0,0,-Ln*u),(r0+(r1-r0)*u)*1.32,.34,BLACK,8,ax=X_) for u in rings]
def leg_parts():
    X_=mu.Matrix.Rotation(math.pi,4,'X'); t=B(); bone(t,LT,.95,.62,(.12,.3,.86)); t.blob((0,0,0),(1.35,1.35,1.35),BLACK,3,.02); t.cone((0,.95,-1.4),.30,LT*.62,CHROME,10,ax=X_); t.cone((0,.95,-1.0),.44,LT*.36,PAINT,10,ax=X_)
    s=B(); s.blob((0,0,0),(1.15,1.15,1.15),STEEL,3,.02); [s.cone((q,0,0),.62,.35,BLACK,14,ax=mu.Matrix.Rotation(math.pi/2,4,'Y')) for q in(-1.25,.9)]; bone(s,LS,.70,.27,(.06,.22,.5,.78)); s.cone((0,.62,-1.5),.22,LS*.34,CHROME,8,ax=X_); s.box((0,-.55,-2.8),(.8,.5,3.6),PAINT)
    f=B(); f.blob((0,0,0),(.55,.55,.55),BLACK,2,.02)
    for k in range(3): a=(k-1)*.72; d=V((math.sin(a),-math.cos(a),0)); q=d.to_track_quat('Z','Y').to_matrix().to_4x4(); f.cone(tuple(d*.2+V((0,0,-.15))),.34,1.5,STEEL,6,ax=q@mu.Matrix.Rotation(.45,4,'X') if False else q,r2=.24); p=d*1.65+V((0,0,-.12)); q2=(d*.75+V((0,0,-1))).to_track_quat('Z','Y').to_matrix().to_4x4(); f.blob(tuple(p),(.30,.30,.30),BLACK,2,.02); f.cone(tuple(p),.27,1.05,CHROME,6,ax=q2,r2=.03)
    q=V((0,1,-.5)).to_track_quat('Z','Y').to_matrix().to_4x4(); f.cone((0,.1,0),.26,1.1,STEEL,6,ax=q,r2=.05); return t.obj('thigh'),s.obj('shin'),f.obj('claw')
def zto(p,q,up=(0,1,0)):                                                             # a place whose -Z points from p to q
    z=-(V(q)-V(p)).normalized(); y=V(up); y=(y-z*y.dot(z)); y=y.normalized() if y.length>1e-4 else V((0,1,0)); x=y.cross(z); M=mu.Matrix((x,y,z)).transposed().to_4x4(); M.translation=V(p); return M
def knee(h,f,out):                                                                   # the knee's place: lengths kept, bent outwards and up
    h,f,out=V(h),V(f),V(out); d=f-h; L=min(d.length,LT+LS-.05); u=d.normalized(); a=(LT*LT-LS*LS+L*L)/(2*L); r=math.sqrt(max(0,LT*LT-a*a)); o=out-u*out.dot(u); return h+u*a+o.normalized()*r
class Bus:
    HIPS=[(sd*3.9,y,-.3) for y in(-13.2,-1.6,10.6) for sd in(-1,1)]
    def __init__(s):
        W_=bus_wheel(); s.body=put(bus_body(),(0,0,0))[0]; s.open=0.0; s.ku=1.0; s.kn=None; DL=door_leaf(); s.doors=[(put(DL,(0,0,0))[0],y_,sg) for y_,sg in((-10.55,1),(-7.67,-1))]; s.inl=lamp('POINT',(0,0,0),'#ffb66a',1,.5); s.wh=[(put(W_,(0,0,0))[0],mu.Matrix.Translation((sd*4.4,y,-1.1))) for y in(-14.7,8.2) for sd in(-1,1)]; T=leg_parts(); s.legs=[[put(m,(0,0,0))[0] for m in T] for _ in s.HIPS]; s.stiff=[]
        for t_,z,yy,sz in(('SCHOOL BUS',8.85,-11.50,.92),):
            o=put(text(t_,sz,EYEA if False else mat('sign','#fff3d0',.4,)[0]),(0,0,0))[0]; s.stiff.append((o,mu.Matrix.Translation((0,yy,z))@mu.Matrix.Rotation(math.pi/2,4,'X')))
        for sd in(-1,1): o=put(text('SCHOOL BUS',1.25,BLACK),(0,0,0))[0]; s.stiff.append((o,mu.Matrix.Translation((sd*4.46,3,3.72))@mu.Matrix.Rotation(sd*math.pi/2,4,'Z')@mu.Matrix.Rotation(math.pi/2,4,'X')))
        s.lamps=[]
        for sd in(-1,1):
            L=bpy.data.lights.new('head','SPOT'); L.color=srgb('#ffcf8f')[:3]; L.energy=G.get('beam',90000); L.spot_size=math.radians(44); L.spot_blend=.6; L.shadow_soft_size=.5; o=bpy.data.objects.new('head',L); col.objects.link(o); s.lamps.append((o,V((sd*3.5,-18.7,2.9)))); c=put(beam_mesh(),(0,0,0))[0]; s.stiff.append((c,None,V((sd*3.5,-18.25,2.9))))
        for z_ in(-6,3,10): L=lamp('POINT',(0,0,0),'#ffb060',G.get('inside',2600),.8); L.visible_camera=not G.get('winopen'); s.stiff.append((L,mu.Matrix.Translation((0,z_,7.2))))
    def pose(s,M,feet,aim,spin=0.0):
        """M: the bus's place (matrix); feet: six places on the ground (x,y,z) with the way each claw looks; aim: where the lamps look"""
        s.body.matrix_world=M; s.M=M.copy()
        for o,y_,sg in s.doors: o.matrix_world=M@mu.Matrix.Translation((4.42,y_,0))@mu.Matrix.Rotation(-sg*1.75*s.open,4,'Z')@mu.Matrix.Scale(sg,4,(0,1,0))
        s.inl.location=M@V((2.9,-9.1,6.6)); s.inl.data.energy=1+9000*s.open
        for o,m in s.wh: o.matrix_world=M@m@mu.Matrix.Rotation(spin,4,'X')
        for q in s.stiff:
            if q[1] is not None: q[0].matrix_world=M@q[1]
            else: p=M@q[2]; q[0].matrix_world=zto(p,V(aim))
        for o,p in s.lamps: p=M@p; o.matrix_world=mu.Matrix.Translation(p)@(V(aim)-p).to_track_quat('-Z','Y').to_matrix().to_4x4()
        s.seg=[]
        for i_,((t,sh,c),h,q_) in enumerate(zip(s.legs,s.HIPS,feet)):
            f,yw=q_[:2]; pt=q_[2] if len(q_)>2 else 0.0
            H=M@V(h); f=V(f)+V((0,0,.95)); ko,ku,kf=s.kn[i_//2] if s.kn else(G.get('kneeout',1.25),s.ku,0.0); out=M.to_3x3()@V((math.copysign(ko,h[0]),kf,.95*ku)); K_=knee(H,f,out); t.matrix_world=zto(H,K_,out); sh.matrix_world=zto(K_,f,out); c.matrix_world=mu.Matrix.Translation(f)@mu.Matrix.Rotation(yw,4,'Z')@mu.Matrix.Rotation(pt,4,'X'); s.seg.append((H.copy(),K_.copy(),f.copy()))
def beam_mesh(Ln=95,r=20):                                                           # light that shows in the fog: a soft cone, seen from its side, weaker further out
    if 'beam' in bpy.data.meshes: return bpy.data.meshes['beam']
    m=bpy.data.materials.new('beam'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links; o=node(nt,'ShaderNodeOutputMaterial'); tr=node(nt,'ShaderNodeBsdfTransparent'); em=node(nt,'ShaderNodeEmission'); em.inputs[0].default_value=srgb('#ffc98a'); ad=node(nt,'ShaderNodeAddShader'); tc=node(nt,'ShaderNodeTexCoord'); sp=node(nt,'ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sp.inputs[0])
    u=M2(nt,'DIVIDE',sp.outputs[2],-Ln); fall=M2(nt,'POWER',M2(nt,'MAXIMUM',M2(nt,'SUBTRACT',1.0,u),0.0),2.2); lw=node(nt,'ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; soft=M2(nt,'MULTIPLY',M2(nt,'POWER',M2(nt,'SUBTRACT',1.0,lw.outputs['Facing']),2.4),ramp2(nt,u,.02,.16)); nz=node(nt,'ShaderNodeTexNoise',i_Scale=.09,i_Detail=5); L.new(node(nt,'ShaderNodeNewGeometry').outputs['Position'],nz.inputs['Vector'])
    k=M2(nt,'MULTIPLY',M2(nt,'MULTIPLY',fall,soft),M2(nt,'MULTIPLY_ADD',nz.outputs[0],1.3,.1)); lp=node(nt,'ShaderNodeLightPath'); k=M2(nt,'MULTIPLY',k,lp.outputs['Is Camera Ray']); kn=M2(nt,'MULTIPLY',k,G.get('beamk',.42)); kn.node.name='power'; L.new(kn,em.inputs[1]); L.new(tr.outputs[0],ad.inputs[0]); L.new(em.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],o.inputs[0])
    b=B(); b.cone((0,0,0),.8,Ln,m,48,ax=mu.Matrix.Rotation(math.pi,4,'X'),r2=r); b.f=b.f[:-2]; b.m=b.m[:-2]; b.r=b.r[:-2]; return b.obj('beam')
# ---- the road
ASPH=scan('asph','road_damaged',22,'#b9bcc4',1.0,.35,.35,snow=0,dirt=0,k2=('worn_asphalt',31),rv=None,rough=.7)
MOSS=scan('moss','forest_floor',16,'#c9d2b4',1.15,.9,.8,snow=0,dirt=0,k2=('brown_mud_leaves_01',23),rv=None)
CLIFF=scan('cliffs','rock_face_03',30,'#9aa3a4',.95,.35,.6,snow=0,dirt=.7,rv=None)
LINEM=ownmat('line','plastered_wall_04',4,'#f3e2a0',2.2,.1,.7,bump=.05,wear=('worn_asphalt',(.60,.70)))
POLE=ownmat('pole','rusty_painted_metal',4,'#8fa39a',1.0,.4,.5,metal=.3,bump=.08); SIGNY=ownmat('signy','plastered_wall_04',4,'#ffb400',1.9,0,.45,bump=.03,wear=('rusty_metal_02',(.60,.72))); PLNK=ownmat('plnk','brown_planks_09',6,'#8d8478',1.0,.5,.8,bump=.15)
def firs(n,seed=700,lo=17,hi=34):                                                    # the pines without their snow
    global SNOW
    keep=SNOW; SNOW=NEED; o=[pine(seed+i,R.uniform(lo,hi)) for i in range(n)]; SNOW=keep; return o
def busstop():
    """an old wooden shelter, a bench, a sign on a pole; opens to -X (the road)"""
    R.seed(3); b=B(); b.box((0,0,.15),(5.6,9.4,.5),ROCK)
    for i in range(15): b.box((2.5,-4.5+i*.645,4.2),(.18,.60,7.6),PLNK,j=.03)
    for s in(-1,1): [b.box((2.1-i*.62,s*4.55,4.2),(.58,.18,7.6),PLNK,j=.03) for i in range(6)]; b.box((-1.9,s*4.5,4.2),(.42,.42,8.0),PLNK)
    for i in range(10): b.box((2.9-i*.72,0,8.55-.02*i+(.22 if i%2 else 0)-(9-i)*.10),(.84,10.6,.16),PLNK,(0,-.13,0),.03)
    for i in range(3): b.box((1.3+.42*i,0,2.0),(.36,7.6,.20),PLNK,j=.02)
    for s in(-1,1): b.box((1.7,s*2.9,1.1),(.9,.3,1.7),PLNK)
    return b.obj('shelter')
def stopsign():
    b=B(); b.cone((0,0,-.5),.16,11.5,POLE,10); b.box((0,0,9.3),(.2,3.0,3.0),SIGNY); b.box((-.12,0,9.3),(.08,2.6,2.6),BLACK); b.box((-.17,0,9.3),(.08,2.4,2.4),SIGNY); b.box((-.23,0,9.55),(.06,1.75,.85),BLACK); b.box((-.27,-.45,9.65),(.05,.5,.36),SIGNY); b.box((-.27,.12,9.65),(.05,.46,.36),SIGNY); [b.cone((-.20,s*.52,9.02),.22,.1,BLACK,12,ax=mu.Matrix.Rotation(-math.pi/2,4,'Y')) for s in(-1,1)]; b.box((0,0,7.2),(.2,2.6,.7),SIGNY); return b.obj('stopsign')
