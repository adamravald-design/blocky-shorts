# A snowy mountain town at night (first Blender world, 2026-12-27). Runs inside render.py after kit.py.
def gh(x,y):                                                 # ground height; the yard is flat, the land rises behind
    d=max(0,y-4); hill=31*(1-math.exp(-(max(0,y-10)/52)**1.7)); r=max(0,min(1,(math.hypot(x*.7,(y+24))-13)/16))
    p=abs(x-6*math.sin(y*.035)*(1 if y>0 else 0)); path=-.35*math.exp(-(p/2.6)**2) if y>-8 else 0
    return hill+r*(.7*N.noise(V((x*.05,y*.05,1)))+.3*N.noise(V((x*.16,y*.16,4))))+.10*N.noise(V((x*.7,y*.7,9)))+path*min(1,max(0,(y+8)/10))
def ground():
    xs=[];x=-130
    while x<130: xs.append(x); x+=.28 if abs(x)<16 else .9 if abs(x)<45 else 3
    ys=[];y=-46
    while y<190: ys.append(y); y+=.25 if y<0 else .8 if y<50 else 3
    foot=[]; R.seed(3)
    for tr in range(9):
        a=R.uniform(0,6.28); px,py=R.uniform(-11,11),R.uniform(-44,-28); 
        for k in range(16): px+=math.cos(a)*1.15; py+=math.sin(a)*1.15; a+=R.uniform(-.2,.2); foot.append((px+math.sin(a)*.4*(-1)**k,py-math.cos(a)*.4*(-1)**k,a))
    H={}
    for fx,fy,a in foot:
        for i,x in enumerate(xs):
            if abs(x-fx)<1.4:
                for j,y in enumerate(ys):
                    if abs(y-fy)<1.4: dx,dy=x-fx,y-fy; u=dx*math.cos(a)+dy*math.sin(a); v=-dx*math.sin(a)+dy*math.cos(a); q=(u/.62)**2+(v/.36)**2; H[i,j]=H.get((i,j),0)-.26*math.exp(-q**2)+.07*math.exp(-(q-2)**2)
    vs=[(x,y,gh(x,y)+max(-.3,H.get((i,j),0))) for i,x in enumerate(xs) for j,y in enumerate(ys)]; n=len(ys); fs=[[i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1] for i in range(len(xs)-1) for j in range(n-1)]
    me=bpy.data.meshes.new('ground'); me.from_pydata(vs,[],fs); me.materials.append(SNOW); me.polygons.foreach_set('use_smooth',[True]*len(fs)); place(me,(0,0,0))
ground()
HS=[house(DARK,seed=1),house(RED,9.5,8.5,6.6,5,seed=2),house(GRN,10,8,7,5.4,seed=3),house(BLU,9,8.4,6.4,5.6,seed=4),house(OCH,9.6,8,7,5,seed=5)]
PS=[pine(11,15),pine(12,18),pine(13,12)]
place(HS[0],(0,0,-.1)); place(HS[1],(-17,1,gh(-17,1)-.2),.42); place(HS[2],(19,3,gh(19,3)-.2),-1.05); R.seed(21); spots=[]
for y,xs_ in ((22,(-27,-12,10,25)),(36,(-34,-19,-6,15,31)),(50,(-28,-12,8,22,40)),(64,(-38,-20,-3,14,32)),(80,(-28,-10,9,27))):
    for x in xs_: x+=R.uniform(-2,2); yy=y+R.uniform(-3,3); spots.append((x,yy)); place(HS[R.randrange(1,5)],(x,yy,gh(x,yy)-.3),(1 if x<0 else -1)*R.uniform(.75,1.35))
for k in range(230):
    x,y=R.uniform(-110,110),R.uniform(4,150)
    if any(math.hypot(x-a,y-b)<8 for a,b in spots+[(0,0),(-17,1),(17,2)]) or (abs(x)<5 and y<60): continue
    if y<90 and R.random()<.55: continue
    place(R.choice(PS),(x,y,gh(x,y)-.3),R.uniform(0,6),R.uniform(.7,1.15))
for x,y,s in ((-24,-12,1.0),(25,-13,1.05),(-29,-22,1.2),(31,-24,1.1)): place(PS[1],(x,y,gh(x,y)-.3),x,s)
# clock tower
b=B(); R.seed(5)
for r_ in range(30):
    for s in range(4):
        for i in range(4): p=-1.8+i*1.2+(r_%2)*.4; q={0:(p,-2.3),1:(2.3,p),2:(p,2.3),3:(-2.3,p)}[s]; b.blob((q[0],q[1],r_*.75),(.68,.4,.43) if s%2==0 else (.4,.68,.43),ROCK,2,.3,1.4)
b.box((0,0,11),(4.4,4.4,22.6),ROCK); b.cone((0,0,22.4),3.9,8,SNOW,4,r2=.05,ax=mu.Matrix.Rotation(math.pi/4,4,'Z')); b.cone((0,-2.75,18.5),1.6,.14,WIN,40,r2=1.6,ax=mu.Matrix.Rotation(math.pi/2,4,'X')); b.box((0,-2.95,18.95),(.14,.1,1.0),IRON); b.box((.35,-2.95,18.5),(.8,.1,.14),IRON); place(b.obj('tower'),(7.5,58,gh(7.5,58)-.5))
# fence, poles with bulbs over the table
b=B(); R.seed(9)
for sd in(-1,1):
    for k in range(9): x=sd*(21 if G.get('street') else 13); y=-14-k*2.5; z=gh(x,y); b.box((x,y,z+1.0),(.34,.34,2.6),PLANK,(R.uniform(-.06,.06),R.uniform(-.06,.06),0)); b.blob((x,y,z+2.36),(.32,.32,.2),SNOW,2,.3,2); [b.box((x,y-1.25,z+h_),(.14,2.6,.3),PLANK,(R.uniform(-.03,.03),0,0)) for h_ in(.9,1.7)] if k<8 else 0; b.blob((x,y-1.25,z+1.9),(.14,1.2,.09),SNOW,2,.4,3) if k<8 else 0
P=[(-10.5,-19.5),(10.5,-19.5),(-10.5,-30),(10.5,-30)]
for x,y in (P if not G.get('street') else []): b.cone((x,y,-.3),.2,9.4,PLANK,9,r2=.15); b.blob((x,y,9.15),(.3,.3,.2),SNOW,2)
lights=[]
for (x0,y0),(x1,y1) in (((P[0],P[1]),(P[2],P[0]),(P[3],P[1])) if not G.get('street') else ()):
    prev=None
    for i in range(41):
        u=i/40; p=V((x0+(x1-x0)*u,y0+(y1-y0)*u,8.9-1.5*4*u*(1-u))); 
        if prev: dv=p-prev; b.cone(prev,.025,dv.length,IRON,5,r2=.025,ax=dv.to_track_quat('Z','Y').to_matrix().to_4x4())
        if i%3==1: b.blob(p-V((0,0,.22)),(.13,.13,.18),BULB,2,0); lights.append(p) if i%9==4 else 0
        prev=p
if G.get('street'):
    for x,y in ((-9.5,-27),(25,-27),(-24,-10),(9.5,9),(13,25),(1,41),(15,62),(-26,-44)):
        z=gh(x,y); b.cone((x,y,z-.3),.17,6.2,IRON,9,r2=.11); b.cone((x,y,z-.1),.34,.7,IRON,9,r2=.2); b.box((x,y,z+6.4),(.62,.62,.95),BULB); [b.box((x+sx*.33,y+sy*.33,z+6.4),(.08,.08,1.05),IRON) for sx in(-1,1) for sy in(-1,1)]; b.cone((x,y,z+6.92),.62,.45,IRON,4,r2=.05,ax=mu.Matrix.Rotation(math.pi/4,4,'Z')); b.blob((x,y,z+7.3),(.5,.5,.24),SNOW,3,.2,2); lights.append(V((x,y,z+6.2)))
    for x,y,s in ((-13,-33,1.2),(-17,-36,1.7),(27,-21,1.4),(-21,-27,1.3)):
        z=gh(x,y); [b.blob((x+R.uniform(-1,1)*s,y+R.uniform(-.7,.7)*s,z+.6*s),(1.1*s,1.0*s,.9*s),NEED,3,.5,3) for _ in range(4)]; [b.blob((x+R.uniform(-1,1)*s,y+R.uniform(-.6,.6)*s,z+1.3*s),(.95*s,.85*s,.45*s),SNOW,3,.35,2) for _ in range(4)]
place(b.obj('yard'),(0,0,0))
lamp('SUN',(-60,90,95),'#8fb0ff',G.get('moon',1.6),1.2,(0,0,0)); lamp('AREA',(-18,-52,26),'#6f8fe0',G.get('fill',2600),16,(0,-16,8))
for p in lights: lamp('POINT',p-V((0,0,.3)),'#ffb562',G.get('bulb',330),.25)
RIM=lamp('AREA',(-30,-8,30),'#8fb4ff',G.get('rim',9000),10,(-2,-13,9)); FACE=lamp('AREA',(-4,-44,9),'#a9c4ff',G.get('face',1500),5,(1,-17,10)); lamp('POINT',(1.0,-5.4,4.6),'#ff9a40',260,.2); [lamp('POINT',(x,-23.9,3.3),'#ffa04a',45,.12) for x in((-2.6,2.6) if not G.get('street') else ())]
for x,y in spots[:14]: lamp('POINT',(x,y-7,gh(x,y)+3.2),'#ff9d48',420,.4)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; L=nt.links; bg=nt.nodes['Background']; tc=node(nt,'ShaderNodeTexCoord'); s=node(nt,'ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],s.inputs[0]); r=node(nt,'ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0.0; e[0].color=srgb('#5a6fb0'); e[1].position=.55; e[1].color=srgb('#070c24'); q=e.new(.2); q.color=srgb('#22326c'); L.new(s.outputs[2],r.inputs[0])
v=node(nt,'ShaderNodeTexVoronoi',i_Scale=170); L.new(tc.outputs['Generated'],v.inputs['Vector']); lt=node(nt,'ShaderNodeMath',operation='LESS_THAN'); lt.inputs[1].default_value=.075; L.new(v.outputs['Distance'],lt.inputs[0]); mu_=node(nt,'ShaderNodeMath',operation='MULTIPLY'); mu_.inputs[1].default_value=5; sp=node(nt,'ShaderNodeSeparateColor'); L.new(v.outputs['Color'],sp.inputs[0]); pw=node(nt,'ShaderNodeMath',operation='POWER'); pw.inputs[1].default_value=5; L.new(sp.outputs[0],pw.inputs[0]); m2=node(nt,'ShaderNodeMath',operation='MULTIPLY'); L.new(lt.outputs[0],m2.inputs[0]); L.new(pw.outputs[0],m2.inputs[1]); L.new(m2.outputs[0],mu_.inputs[0])
ad=node(nt,'ShaderNodeMix',data_type='RGBA',blend_type='ADD'); ad.inputs[0].default_value=1; L.new(r.outputs[0],ad.inputs[6]); L.new(mu_.outputs[0],ad.inputs[7]); L.new(ad.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=G.get('sky',.55)
# moon with craters
mm=bpy.data.materials.new('moon'); mm.use_nodes=True; nt=mm.node_tree; b_=nt.nodes['Principled BSDF']; n=node(nt,'ShaderNodeTexNoise',i_Scale=2.2,i_Detail=6); r=node(nt,'ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[0].color=srgb('#8fa0c4'); r.color_ramp.elements[1].position=.62; r.color_ramp.elements[1].color=srgb('#fff8ea'); tc=node(nt,'ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n.inputs[0]); nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b_.inputs['Emission Color']); b_.inputs['Emission Strength'].default_value=1.25; b_.inputs['Base Color'].default_value=(0,0,0,1)
bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); me=bpy.data.meshes.new('moon'); bm.to_mesh(me); me.materials.append(mm); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); place(me,(-60,420,150),0,33)
# air: thin mist that catches the light
if G.get('fog',1):
    fm=bpy.data.materials.new('air'); fm.use_nodes=True; nt=fm.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF']); vs=node(nt,'ShaderNodeVolumeScatter'); vs.inputs['Density'].default_value=.0014*G.get('fog',1); vs.inputs['Anisotropy'].default_value=.35; vs.inputs['Color'].default_value=srgb('#bcd0ff'); nt.links.new(vs.outputs[0],nt.nodes['Material Output'].inputs['Volume'])
    b=B(); b.box((0,60,22),(300,240,60),fm); place(b.obj('air'),(0,0,0))
R.seed(44); b=B()
for k in range(900): b.blob((R.uniform(-22,22),R.uniform(-60,30),R.uniform(0,26)),(.028,.028,.028),SNOW,1,0)
place(b.obj('flakes'),(0,0,0))
def follow(h): FACE.location=(h[0]-3,h[1]-24,h[2]+3); FACE.rotation_euler=(h-FACE.location).to_track_quat('-Z','Y').to_euler(); RIM.rotation_euler=(h-RIM.location).to_track_quat('-Z','Y').to_euler()
FOLLOW.append(follow)                                        # his key light and the moon's edge light stay on him while he walks
