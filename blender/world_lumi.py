# lumi, "Never Take Your Hand Off The Window" (2026-12-27): the snow giant, the bedroom with the window, the village under northern lights.
# Runs after kit.py. Sets: room(), frostwall(), village(), giant(...). The giant is built from rigid ice pieces, so every finger can be posed.
import mathutils.bvhtree
def icemat(n,deep,pale,tr=.55,rough=.16):                    # cloudy blue ice: clear in places, white and cracked in others
    m,nt,b=mat(n,deep,rough,Transmission_Weight=tr,IOR=1.31,Subsurface_Weight=.25,Subsurface_Scale=.6); L=nt.links; b.inputs['Subsurface Radius'].default_value=(.25,.6,1)
    tc=node(nt,'ShaderNodeTexCoord'); a=node(nt,'ShaderNodeTexNoise',i_Scale=1.1,i_Detail=8,i_Roughness=.65,i_Distortion=1.2); L.new(tc.outputs['Object'],a.inputs['Vector']); r=node(nt,'ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.38; e[0].color=srgb(deep); e[1].position=.68; e[1].color=srgb(pale); L.new(a.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color'])
    v=node(nt,'ShaderNodeTexVoronoi',i_Scale=1.6,feature='DISTANCE_TO_EDGE'); L.new(tc.outputs['Object'],v.inputs['Vector']); cr=node(nt,'ShaderNodeMapRange'); cr.inputs['From Max'].default_value=.05; L.new(v.outputs[0],cr.inputs['Value'])
    mr=node(nt,'ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.4; mr.inputs['From Max'].default_value=.7; mr.inputs['To Min'].default_value=tr; mr.inputs['To Max'].default_value=.05; L.new(a.outputs[0],mr.inputs['Value']); L.new(mr.outputs[0],b.inputs['Transmission Weight'])
    ad=node(nt,'ShaderNodeMath',operation='MULTIPLY_ADD'); ad.inputs[1].default_value=.35; L.new(cr.outputs[0],ad.inputs[0]); L.new(a.outputs[0],ad.inputs[2]); bp=node(nt,'ShaderNodeBump',i_Strength=.6,i_Distance=.12); L.new(ad.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
GICE=icemat('gice','#2f78b8','#d8ecff'); CLAW=icemat('claw','#1c5f9e','#8fd0ff',.7,.08); BLACK,_,_=mat('black','#010206',1,Specular_IOR_Level=.0); EYE=glow('eye','#58dcff',G.get('eye',9))
class SB(B):                                                # like B, but its snow melts together into one soft lump (voxel remesh), the ice stays sharp
    def __init__(s): super().__init__(); s.sn=B()
    def blob(s,c,size,m,*a,**k): (s.sn if m is SNOW else super()).blob(c,size,m,*a,**k)
    def put(s,name,vox=.07,puff=.10):
        if s.v: place(s.obj(name),(0,0,0))
        if s.sn.v:
            o=place(s.sn.obj(name+'snow'),(0,0,0)); m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=vox; m.use_smooth_shade=True; q=o.modifiers.new('s','SMOOTH'); q.factor=.5; q.iterations=7
            for sc_,st in((.9,puff*1.6),(.28,puff*.55)): t=bpy.data.textures.new('t','CLOUDS'); t.noise_scale=sc_*vox/.07; d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.texture_coords='GLOBAL'; d.strength=st*vox/.07; d.mid_level=.5
def basis(d): return V(d).to_track_quat('Z','Y').to_matrix().to_4x4()
def shard(b,p,q,r0,r1,m,n=7,j=.13,flat=1.0,up=None):         # one long crystal from p to q, uneven sides, a thicker middle
    p,q=V(p),V(q); L=(q-p).length; M=mu.Matrix.Translation(p)@basis(q-p); vs=[]; jit=[R.uniform(1-j,1+j) for _ in range(n)]; off=R.uniform(0,1)
    for z,r in((0,r0*.72),(L*.09,r0),(L*.5,(r0+r1)*.5*1.07),(L*.93,r1),(L,r1*.7)): vs+=[(r*jit[k]*math.cos((k+off)*2*math.pi/n),r*jit[k]*math.sin((k+off)*2*math.pi/n)*flat,z+R.uniform(-.02,.02)*L) for k in range(n)]
    fs=[[k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i] for k in range(4) for i in range(n)]+[list(range(n))[::-1],[4*n+i for i in range(n)]]; b.add(vs,fs,m,M)
def spike(b,p,d,L,r,m=None): n=6; M=mu.Matrix.Translation(V(p))@basis(d); a=R.uniform(0,1); vs=[(r*R.uniform(.8,1.2)*math.cos((k+a)*math.pi/3),r*R.uniform(.8,1.2)*math.sin((k+a)*math.pi/3),0) for k in range(n)]+[(r*.55*math.cos((k+a)*math.pi/3),r*.55*math.sin((k+a)*math.pi/3),L*.55) for k in range(n)]+[(0,0,L)]; b.add(vs,[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)]+[[n+i,n+(i+1)%n,2*n] for i in range(n)],m or CLAW,M)
def hand(M,side=1,spread=1.0,curl=(.0,.0,.0,.0,.0),s=1.0,seed=5,hang=True):
    """palm to -Y... the palm looks to +Y (the pane), the fingers point to +Z, the wrist is at the origin; side=1: thumb at +X. About 8 high at s=1."""
    R.seed(seed); b=SB(); K=M@mu.Matrix.Scale(s,4)
    def P(x,y,z): return K@V((x*side,y,z))
    for x,w in((-1.05,.62),(-.35,.68),(.35,.68),(1.0,.6)): shard(b,P(x*.72,-.05,.15),P(x*1.12,0,3.25),w*.82*s,w*s,GICE,7,.12)   # four bones of the palm
    b.blob(P(0,-.42,1.5),(1.2*s,.42*s,1.25*s),SNOW,4,.45,1.8)                                                                 # snow on the back of the hand
    ang=(-27,-9.5,9.5,27); ln=(3.9,4.75,4.6,3.7); tips=[]
    for k in range(4):
        a=math.radians(ang[k]*spread); d=V((math.sin(a),0,math.cos(a))); p=V(((-1.22,-.42,.42,1.2)[k],0,3.2)); L=ln[k]; c=curl[k]
        for sg,(f,r0,r1) in enumerate(((.40,.37,.31),(.33,.32,.25),(.40,.25,.15))):
            e=d.copy(); e=V((e.x*math.cos(c*sg),-math.sin(c*(sg+.4))*1.0,e.z*math.cos(c*sg))).normalized(); q=p+e*L*f*.97; shard(b,K@V((p.x*side,p.y,p.z)),K@V((q.x*side,q.y,q.z)),r0*s,r1*s,GICE if sg<2 else CLAW,7,.12)
            j_=K@V((p.x*side,p.y,p.z)); b.blob(j_,((r0+.07)*s,(r0+.05)*s,(r0+.02)*s),GICE,2,.35,2); b.blob(j_+(K.to_3x3()@V((0,-r0*.8,.0))),(.36*s,.13*s,.30*s),SNOW,3,.45,2.4) if sg==0 else [spike(b,j_,K.to_3x3()@V((R.uniform(-.7,.7),-1,R.uniform(-.1,.5))),R.uniform(.5,.95)*s,.13*s) for _ in range(3)]; p=q
            if sg==2: spike(b,K@V((q.x*side,q.y,q.z)),(K.to_3x3()@V((e.x*side,e.y,e.z))),1.0*s,.25*s); tips.append(q)
    p=V((1.15,0,.9)); 
    for f,r0,r1,a in((1.5,.5,.44,58),(1.35,.44,.34,38),(1.1,.34,.24,26)):
        a=math.radians(a); e=V((math.sin(a),-math.sin(curl[4]),math.cos(a))).normalized(); q=p+e*f; shard(b,K@V((p.x*side,p.y,p.z)),K@V((q.x*side,q.y,q.z)),r0*s,r1*s,GICE if f>1.2 else CLAW); spike(b,K@V((p.x*side,0,p.z)),K.to_3x3()@V((.5*side,-1,.2)),.6*s,.13*s); p=q
    spike(b,K@V((p.x*side,p.y,p.z)),K.to_3x3()@V((e.x*side,e.y,e.z)),.8*s,.24*s)
    if hang:
        for _ in range(14): x=R.uniform(-1.1,1.1); spike(b,P(x,-.45,R.uniform(.3,.6)),(0,-.05,-1),R.uniform(.5,1.5)*s,R.uniform(.05,.1)*s,ICE)
    return b
FURM=bpy.data.materials.new('frosthair'); FURM.use_nodes=True; _n=FURM.node_tree; _b=_n.nodes['Principled BSDF']; _b.inputs['Roughness'].default_value=.42; _b.inputs['Subsurface Weight'].default_value=.3; _b.inputs['Specular IOR Level'].default_value=.6; _a=node(_n,'ShaderNodeAttribute',attribute_name='tone'); _n.links.new(_a.outputs['Color'],_b.inputs['Base Color'])
def strands(roots,name='mane',pts=9,w=.05,seed=1,face=None):           # roots: (place, first direction, length); long frozen hair in clumps that falls by its own weight
    rg=np.random.default_rng(seed); n=len(roots); P=np.array([list(r[0]) for r in roots],float); D=np.array([list(V(r[1]).normalized()) for r in roots],float); L=np.array([r[2] for r in roots],float)*rg.uniform(.75,1.1,n); t=np.linspace(0,1,pts); out=np.zeros((n,pts,3)); out[:,0]=P; c=P.copy(); d=D.copy(); ph=rg.uniform(0,6.28,(n,2))
    for k in range(1,pts):
        g=min(1,.30+.62*k/pts*1.6); d=d*(1-g)+np.array([0,0,-1.0])*g; d/=np.linalg.norm(d,axis=1,keepdims=True); wv=np.c_[np.sin(ph[:,0]+k*.9),np.cos(ph[:,1]+k*.8),np.zeros(n)]*.10; q=d+wv; c=c+q*(L/(pts-1))[:,None]; out[:,k]=c
    if face:                                                  # face=(mask matrix, size): no strand hangs in front of it
        Mi=np.array(face[0].inverted()); q=(np.concatenate([out,np.ones((n,pts,1))],2)@Mi.T)[...,:3]/face[1]; bad=((q[...,1]<.12)&(np.abs(q[...,0])<.98-.2*np.clip(-q[...,2],0,1.5))&(q[...,2]>-2.2)&(q[...,2]<1.45)).any(1); out=out[~bad]; n=len(out)
    h=bpy.data.hair_curves.new(name); h.add_curves([pts]*n); h.materials.append(FURM); o=bpy.data.objects.new(name,h); col.objects.link(o); h.position_data.foreach_set('vector',out.astype(np.float32).ravel()); a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); rad=w*rg.uniform(.6,1.3,n)[:,None]*(1-t[None]**1.7*.93); a.data.foreach_set('value',rad.astype(np.float32).ravel())
    tn=h.attributes.new('tone','FLOAT_COLOR','CURVE'); u=rg.uniform(0,1,n)[:,None]; A_,B_=np.array(srgb('#7fa9d6')),np.array(srgb('#f4f9ff')); tn.data.foreach_set('color',(A_*(1-u)+B_*u).astype(np.float32).ravel()); return o
def eyeball(sg):                                              # a real eye for the end: white, a blue iris with rays, a wide black pupil, wet
    m,nt,b=mat('eyeball','#f7fbff',.12,Coat_Weight=1.0,Coat_Roughness=.02); L=nt.links; tc=node(nt,'ShaderNodeTexCoord'); s=node(nt,'ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],s.inputs[0]); cb=node(nt,'ShaderNodeCombineXYZ'); L.new(s.outputs[0],cb.inputs[0]); L.new(s.outputs[2],cb.inputs[1]); ln=node(nt,'ShaderNodeVectorMath',operation='LENGTH'); L.new(cb.outputs[0],ln.inputs[0])
    r=node(nt,'ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0; e[0].color=srgb('#02050c'); e[1].position=1; e[1].color=srgb('#f4f9ff')
    for q,c in((.335,'#02050c'),(.36,'#7fe4ff'),(.50,'#2f9be8'),(.60,'#134a94'),(.625,'#0c2c5c'),(.66,'#f4f9ff')): k=e.new(q); k.color=srgb(c)
    L.new(ln.outputs['Value'],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color']); L.new(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.22; return m
BLUSH,_,_=mat('blush','#e88aa0',.7)
def mask(M,s=1.0,mouth=0.0,soft=0.0,seed=3,look=(0,0)):
    """The face, looks to -Y. soft=0: hateful (blank black slanted eyes, heavy ice brows pulled down, a torn mouth full of ice teeth); soft=1: kind (round real eyes, brows up, a small smile).
    mouth: how far it is open (soft=0). look: where the real eyes look, right and up."""
    a_=1-soft; tilt=.52*a_-.20*soft; sh_={}; bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=160,v_segments=120,radius=1); bm.verts.index_update(); g=lambda dx,dz,a,c:math.exp(-(dx/a)**2-(dz/c)**2); ez=.13; ex=.36
    def rot(X,Z,sg): dx,dz=sg*X-ex,Z-ez; c,s_=math.cos(tilt),math.sin(tilt); return dx*c+dz*s_,-dx*s_+dz*c          # along the eye and across it: the inner corner is the low one when it is angry
    my=lambda X:-.52*a_-.56*soft-(.75*a_-1.7*soft)*X*X                    # the line of the mouth: corners down, later up
    for v in bm.verts:
        x,y,z=v.co; X,Z=x,z; w=1.0-(.36*a_+.24*soft)*max(0,-z)**1.5; x*=w; y*=.86 if y>0 else .95; z*=1.48-.16*soft; f=1 if y<0 else 0
        if f:
            d=0; sd=0
            for sg in(-1,1):
                u,t=rot(X,Z,sg); d+=(.52*a_+.34*soft)*g(u,t,.27,.13*a_+.20*soft); d-=(.26*a_+.05*soft)*g(u,t-.25,.36,.10); d-=.15*g(sg*X-.52,Z+.20,.17,.13); d+=.13*a_*g(sg*X-.50,Z+.48,.13,.22); sd=max(sd,(1.0*a_+.25*soft)*g(u,t,.33,.20)); sd+=.5*a_*g(sg*X-.50,Z+.48,.12,.20)
            d-=.15*g(X,Z+.05,.075,.24); d+=.10*a_*(g(X-.10,Z-.40,.03,.12)+g(X+.10,Z-.40,.03,.12)); wd=.46*a_+.25*soft; e_=g(X,Z-my(X),wd,.022+.15*mouth*a_)*(1 if abs(X)<wd*1.6 else 0); d+=(.05+.45*mouth*a_)*e_; y+=d; sh_[v.index]=min(1,sd+e_*min(1,.35+mouth*2*a_+.6*soft)*(1 if a_>.5 else 1.3))
        n_=N.noise(V((X*2.3,y*2.3,Z*2.3+seed)))*.045+N.noise(V((X*7,y*7,Z*7)))*(.016*a_+.006*soft); v.co=V((x,y,z))*(1+n_)
    zs=1.48-.16*soft; from_=mu.bvhtree.BVHTree.FromBMesh(bm); front=lambda X,Z:(from_.ray_cast(V((X,-3,Z)),V((0,1,0)))[0] or V((X,0,Z))).y      # the skin under a point
    me=bpy.data.meshes.new('mask'); bm.to_mesh(me); at=me.attributes.new('shade','FLOAT','POINT'); at.data.foreach_set('value',[sh_.get(i,0) for i in range(len(me.vertices))]); fm=FACEM.copy(); fm.node_tree.nodes['cracks'].inputs['To Min'].default_value=.8*a_+.22*soft; me.materials.append(fm); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('mask',me); col.objects.link(o); K=M@mu.Matrix.Scale(s,4); o.matrix_world=K; bm.free()
    b=SB(); R.seed(seed); K3=K.to_3x3().normalized()
    for sg in(-1,1):
        c=V((sg*ex,0,ez*zs)); c.y=front(c.x,c.z)
        T=K@mu.Matrix.Translation(c)@mu.Matrix.Rotation(-sg*tilt,4,'Y')
        if soft<.5:
            bb=bmesh.new(); bmesh.ops.create_uvsphere(bb,u_segments=40,v_segments=30,radius=1); eb=bpy.data.meshes.new('hole'); bb.to_mesh(eb); bb.free(); eb.materials.append(BLACK); eb.polygons.foreach_set('use_smooth',[True]*len(eb.polygons)); q=bpy.data.objects.new('hole',eb); col.objects.link(q); q.matrix_world=T@mu.Matrix.Translation((0,.03,-.01))@mu.Matrix.Diagonal((.30,.15,.20,1))
        else:
            bb=bmesh.new(); bmesh.ops.create_uvsphere(bb,u_segments=64,v_segments=48,radius=1); eb=bpy.data.meshes.new('eye'); bb.to_mesh(eb); bb.free(); eb.materials.append(eyeball(sg)); eb.polygons.foreach_set('use_smooth',[True]*len(eb.polygons)); q=bpy.data.objects.new('eye',eb); col.objects.link(q); r_=.325; q.matrix_world=K@mu.Matrix.Translation(c+V((0,.17,0)))@mu.Matrix.Rotation(look[0],4,'Z')@mu.Matrix.Rotation(-look[1],4,'X')@mu.Matrix.Scale(r_,4)
            for dx,dz,rr in((-.09,.115,.052),(.08,-.065,.024)): b.blob(K@V((c.x+dx+look[0]*.12,c.y+.17-math.sqrt(max(.01,r_*r_-dx*dx-dz*dz))-.004,c.z+dz)),(rr*s,rr*s,rr*s),SPARK,2,0)
        for k in range(5):                                    # brows: a row of ice splinters. Angry: heavy, down to the nose. Kind: thin and lifted in the middle
            u=(k-2)/2; L=.34*a_+.21*soft; ca,sa=math.cos(tilt),math.sin(tilt); up=.235*a_+.47*soft; X=sg*(ex+u*L*ca-up*sa*a_); Z=ez*zs+u*L*sa*1.25+up*ca+.02*soft; y=front(X,Z)-.05; r=(.105 if a_>.5 else .055)*(1-.25*abs(u))
            shard(b,K@V((X-sg*.12*ca,y-(.05*(1-u) if a_>.5 else 0),Z-.12*sa*1.25)),K@V((X+sg*.13*ca,y+.02,Z+.13*sa*1.25)),r*s,r*.8*s,GICE,6,.2)
            if a_>.5: spike(b,K@V((X,y,Z)),K3@V((sg*(.55+.5*u),-.35,1)),R.uniform(.22,.40)*s,.06*s,GICE)
    if mouth*a_>.15:
        n=11; h_=.25*mouth
        for k in range(n):                                    # crooked ice teeth, long ones by the corners
            u=(k-(n-1)/2)/((n-1)/2); X=u*.47; Z0=my(X)*zs; hh=h_*(1.05-.55*u*u); long=1.25 if abs(abs(u)-.6)<.15 else .8
            for z in(-1,1): Z=Z0+z*hh*1.05; y=front(X,Z)+.02; spike(b,K@V((X,y,Z)),K3@V((R.uniform(-.12,.12),-.06,-z)),hh*1.15*long*R.uniform(.7,1.1)*s,.042*s,TOOTH)
        bb=B(); bb.blob(K@V((0,front(0,my(0)*zs)+.02,my(0)*zs)),(.47*s,.12*s,h_*1.15*s),BLACK,3,0); place(bb.obj('throat'),(0,0,0))
    for k in range(17): a=(k-8)/8*1.25; spike(b,K@V((math.sin(a)*.66,-.12+R.uniform(-.1,.2),(1.12*math.cos(a*.8)+.02)*zs/1.48)),K3@V((math.sin(a)*.9,R.uniform(-.15,.15),math.cos(a)*1.0)),(1.0+.9*math.cos(a)**2*R.uniform(.5,1.2))*s*(1.25 if k%2==0 else .7),.105*s,GICE if k%3 else CLAW)
    b.put('crown',.05*s); return o
SPARK=glow('spark','#ffffff',6); TOOTH,_,_=mat('tooth','#e6f4ff',.12,Subsurface_Weight=.3)
FACEM=snowmat(); FACEM.name='facesnow'; FACEM.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=srgb('#cfe2f7')
def _face():                                                  # dark hollows round the eyes and mouth, thin blue cracks
    nt=FACEM.node_tree; L=nt.links; b=nt.nodes['Principled BSDF']; at=node(nt,'ShaderNodeAttribute',attribute_name='shade'); mx=node(nt,'ShaderNodeMix',data_type='RGBA'); mx.inputs[6].default_value=srgb('#c4d8ee'); mx.inputs[7].default_value=srgb('#16294a'); L.new(at.outputs['Fac'],mx.inputs[0]); tc=node(nt,'ShaderNodeTexCoord'); no=node(nt,'ShaderNodeTexNoise',i_Scale=2.5,i_Detail=4); L.new(tc.outputs['Object'],no.inputs['Vector']); v=node(nt,'ShaderNodeTexVoronoi',i_Scale=2.1,feature='DISTANCE_TO_EDGE'); ma=node(nt,'ShaderNodeMix',data_type='RGBA'); ma.inputs[0].default_value=.22; L.new(tc.outputs['Object'],ma.inputs[6]); L.new(no.outputs[1],ma.inputs[7]); L.new(ma.outputs[2],v.inputs['Vector']); mr=node(nt,'ShaderNodeMapRange'); mr.name='cracks'; mr.inputs['From Max'].default_value=.022; mr.inputs['To Min'].default_value=.75; mr.inputs['To Max'].default_value=0; L.new(v.outputs[0],mr.inputs['Value']); m2=node(nt,'ShaderNodeMix',data_type='RGBA'); m2.inputs[7].default_value=srgb('#2c5c94'); L.new(mr.outputs[0],m2.inputs[0]); L.new(mx.outputs[2],m2.inputs[6]); L.new(m2.outputs[2],b.inputs['Base Color'])
_face()
def giant(foot,shoulder,head,look,hands,H=1.0,seed=2,mouth=0.0,fur=30000,soft=0.0,gaze=(0,0)):
    """A tall thin thing of ice bones under a cloak of snow, long white hair, icicles everywhere. foot, shoulder, head: places; look: what the face turns to;
    hands: [(wrist matrix, side, spread, elbow place, scale)]"""
    R.seed(seed); foot,shoulder,head=V(foot),V(shoulder),V(head); b=SB(); roots=[]; mid=foot.lerp(shoulder,.55); sp=[]
    for k in range(17): u=k/16; p=foot*(1-u)**2+mid*2*u*(1-u)+shoulder*u*u; r=(3.3*(1-u)**1.1+1.75*u)*H; sp.append((p,r)); [b.blob(p+V((R.uniform(-.35,.35)*r,R.uniform(-.35,.35)*r,0)),(r*.72,r*.62,r*.8),SNOW,3,.4,1.6) for _ in range(2)]
    for sx in(-1,1): b.blob(shoulder+V((sx*2.1*H,0,.35*H)),(2.0*H,1.7*H,1.25*H),SNOW,3,.35,1.6); [spike(b,shoulder+V((sx*R.uniform(1.2,3.6),R.uniform(-.8,1),1.0))*H,(sx*R.uniform(.2,.9),R.uniform(-.3,.3),1),R.uniform(1.4,3.4)*H,.26*H,GICE) for _ in range(8)]
    for p,r in sp[2:]:                                        # a fringe of icicles round the cloak, layer over layer
        for _ in range(20): a=R.uniform(0,6.283); spike(b,p+V((math.cos(a)*r*1.12,math.sin(a)*r*1.0,R.uniform(-.3,.3)*r)),(math.cos(a)*.10,math.sin(a)*.10,-1),R.uniform(1.0,3.4)*H,R.uniform(.09,.2)*H,R.choice((GICE,GICE,ICE)))
    neck=shoulder.lerp(head,.5); b.blob(neck,(1.3*H,1.3*H,1.5*H),SNOW,3,.3,1.5); hd=head; F=(V(look)-hd).normalized(); M=mu.Matrix.Translation(hd)@F.to_track_quat('-Y','Z').to_matrix().to_4x4(); hs=2.55*H; mask(M,hs,mouth,soft,look=gaze)
    for _ in range(int(fur*.5)):                              # hair from the back of the head, down over the shoulders
        a=R.uniform(-2.3,2.3); q=V((math.sin(a)*.84,R.uniform(.05,.8),1.25*math.cos(a*.7)*R.uniform(.6,1))); roots.append((M@(q*hs),M.to_3x3()@V((math.sin(a)*.9,.6,.25)),R.uniform(4,10.5)*H))
    for _ in range(int(fur*.22)): a=R.uniform(0,6.283); d=V((math.cos(a),math.sin(a),R.uniform(.1,1))).normalized(); roots.append((shoulder+V((d.x*3.2,d.y*1.6,.2+d.z*1.3))*H,d,R.uniform(1.5,4.5)*H))
    for WR_,side,spr,elbow,s_ in hands:
        w=WR_.translation; el=V(elbow); sh=shoulder+V((math.copysign(2.9,(el-shoulder).x),0,.2))*H
        for p,q,r0,r1 in((sh,el,.95,.62),(el,w,.70,.62)):
            dv=q-p; L=dv.length; Bm=basis(dv)
            for k in range(3): o=Bm@V((math.cos(k*2.1)*.40*r0*H,math.sin(k*2.1)*.40*r0*H,0)); shard(b,p+o,q+o*.55,r0*.66*H,r1*.62*H,GICE,7,.15)
            for k in range(int(L/.55)): u=(k+.5)/int(L/.55); c=p.lerp(q,u); r=(r0*(1-u)+r1*u)*H; b.blob(c+V((R.uniform(-.1,.1),R.uniform(-.1,.1),.62*r+R.uniform(-.1,.1))),(R.uniform(.5,.8)*H,R.uniform(.45,.7)*H,.34*H),SNOW,3,.4,1.8); [spike(b,c+V((R.uniform(-.3,.3),R.uniform(-.45,.45)*r,-.55*r)),(R.uniform(-.06,.06),0,-1),R.uniform(.6,3.2)*H*(1.1-.4*u),R.uniform(.08,.17)*H,R.choice((GICE,ICE))) for _ in range(3)]
            for _ in range(int(fur*.05)): u=R.random(); a=R.uniform(0,6.283); d=(Bm@V((math.cos(a),math.sin(a),0))); roots.append((p.lerp(q,u)+d*(r0*(1-u)+r1*u)*.8*H,d,R.uniform(.8,2.6)*H*(1.1-.6*u)))
        b.blob(el,(.95*H,.95*H,.95*H),GICE,2,.4,1.5); [spike(b,el,(el-sh).normalized()+V((R.uniform(-.3,.3),R.uniform(-.3,.3),R.uniform(-.2,.4))),R.uniform(1.8,2.8)*H,.32*H,GICE) for _ in range(3)]; hand(WR_,side,spr,s=s_,seed=seed+3).put('hand',.07*max(.6,s_))
    b.put('giantbody',.15*H); strands(roots,'gianthair',10,.030*H,seed,(M,hs)); return M
# ---- the window and the bedroom. Window wall at y=0, the room is y>0, outside is y<0; the pane is 5.8 x 6.2
WX,WZ0,WZ1=2.9,2.05,8.25
def frostpane(warm=((-.62,3.95,.75),),amount=.55,bloom=None,y=0.0):    # frost ferns that grow from the edges; clear round each warm hand; bloom=(x,z,r): grown out from a cold one
    m=bpy.data.materials.new('frost'); m.use_nodes=True; nt=m.node_tree; L=nt.links; out=nt.nodes['Material Output']; b_=nt.nodes['Principled BSDF']; b_.inputs['Base Color'].default_value=srgb('#eaf5ff'); b_.inputs['Roughness'].default_value=.35; b_.inputs['Subsurface Weight'].default_value=.0
    tr=node(nt,'ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value=srgb('#cfe8ff'); ms=node(nt,'ShaderNodeMixShader'); ms.inputs[0].default_value=.55; L.new(b_.outputs[0],ms.inputs[1]); L.new(tr.outputs[0],ms.inputs[2])
    cl=node(nt,'ShaderNodeBsdfTransparent'); gl=node(nt,'ShaderNodeBsdfGlossy',i_Roughness=.03); cg=node(nt,'ShaderNodeMixShader'); cg.inputs[0].default_value=.045; L.new(cl.outputs[0],cg.inputs[1]); L.new(gl.outputs[0],cg.inputs[2]); mx=node(nt,'ShaderNodeMixShader'); L.new(cg.outputs[0],mx.inputs[1]); L.new(ms.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0])
    at=node(nt,'ShaderNodeAttribute',attribute_name='frost'); L.new(at.outputs['Fac'],mx.inputs[0]); nx,nz=560,600; X=np.linspace(-WX,WX,nx); Z_=np.linspace(WZ0,WZ1,nz); gx,gz=np.meshgrid(X,Z_,indexing='ij'); rg=np.random.default_rng(4)
    F=np.zeros((nx,nz)); ed=np.minimum(np.minimum(gx+WX,WX-gx),np.minimum(gz-WZ0,WZ1-gz))
    def fern(x,z,a,l,d):                                       # one branch with side twigs, drawn as thin soft lines
        k=0; st=.05
        while k<l:
            i,j=int((x+WX)/(2*WX)*(nx-1)),int((z-WZ0)/(WZ1-WZ0)*(nz-1))
            if not(2<i<nx-3 and 2<j<nz-3): return
            q=1-k/l; F[i-1:i+2,j-1:j+2]=np.maximum(F[i-1:i+2,j-1:j+2],.35+.6*q); F[i,j]=1
            if d>0 and rg.random()<.42: s=1 if rg.random()<.5 else -1; fern(x,z,a+s*rg.uniform(.75,1.1),l*.42*q+.08,d-1)
            a+=rg.normal(0,.05); x+=math.cos(a)*st*.45; z+=math.sin(a)*st*.45; k+=st*.45
    for _ in range(int(150*amount*2)):
        e=rg.integers(0,4); u=rg.uniform(0,1); x,z,a=[(-WX+.05,WZ0+u*(WZ1-WZ0),0),(WX-.05,WZ0+u*(WZ1-WZ0),math.pi),(-WX+2*WX*u,WZ0+.05,math.pi/2),(-WX+2*WX*u,WZ1-.05,-math.pi/2)][e]; fern(x,z,a+rg.normal(0,.5),rg.uniform(.5,2.3)*amount*1.5,2)
    if bloom:
        for k in range(46): fern(bloom[0]+rg.normal(0,.1),bloom[1]+rg.normal(0,.1),k/46*6.283+rg.normal(0,.05),bloom[2]*rg.uniform(.6,1.1),2)
    nz_=sum(np.interp(gx*f+gz*f*.6+7*k,np.arange(-80,120,1.0),rg.uniform(0,1,200))*np.interp(gz*f-gx*f*.4+3*k,np.arange(-80,120,1.0),rg.uniform(0,1,200)) for k,f in enumerate((2.0,4.3)))
    base=np.clip(1.15-ed/(amount*1.5)+(nz_-.5)*.6,0,.93)
    hz=.05+.09*nz_; A=np.maximum(np.maximum(base,F*.9),hz*amount*1.3)
    for x,z,r in warm: d=np.hypot(gx-x,gz-z)*(1+.12*np.sin(7*np.arctan2(gz-z,gx-x))); A*=np.clip((d-r*.75)/(r*.55),0,1)
    me=bpy.data.meshes.new('pane'); vs=np.c_[gx.ravel(),np.full(gx.size,y),gz.ravel()]; id_=np.arange(nx*nz).reshape(nx,nz); fs=np.stack([id_[:-1,:-1],id_[1:,:-1],id_[1:,1:],id_[:-1,1:]],-1).reshape(-1,4); me.from_pydata(vs,[],fs); a=me.attributes.new('frost','FLOAT','POINT'); a.data.foreach_set('value',A.astype(np.float32).ravel()); me.materials.append(m); return place(me,(0,0,0))
WALL=wood('wall','#3d5a78','#2c4058',.2); FLOOR=wood('floor','#8a5f3c','#5b3b24',.3); CURT,_,_=mat('curtain','#b8433a',.9,Sheen_Weight=.5); RUG,_,_=mat('rug','#d8a13c',1); QUILT,_,_=mat('quilt','#d85f3f',.95,Sheen_Weight=.4); PILL,_,_=mat('pillow','#f2ead8',.95); BEAR,_,_=mat('bear','#a8703f',1,Sheen_Weight=.8)
def windowframe(outside=True):
    b=B(); R.seed(3); w=.42
    for x in(-1,1): b.box((x*(WX+w/2),0,(WZ0+WZ1)/2),(w,.95,WZ1-WZ0+2*w),TRIM)
    for z in(WZ0-w/2,WZ1+w/2): b.box((0,0,z),(2*WX-.01,.93,w),TRIM)
    b.box((0,.62,WZ0-.36),(2*WX+1.9,1.15,.26),TRIM); b.box((0,-.62,WZ0-.36),(2*WX+1.9,1.15,.26),TRIM)
    if outside:
        q=SB(); q.blob((0,-.78,WZ0-.16),(WX+.75,.5,.26),SNOW,4,.3,1.6); [q.blob((R.uniform(-3.2,3.2),-.75-R.uniform(0,.25),WZ0-.05),(.6,.34,.2),SNOW,3,.3,2) for _ in range(9)]; q.put('sill')
    place(b.obj('frame'),(0,0,0))
def room(lamp_on=1.0,cold=1.0):
    b=B(); R.seed(8); T=11.5; W2=9.5
    x=-W2
    while x<W2:                                               # wall planks round the hole for the window
        w=.88
        for z0,z1 in(((0,WZ0-.35),(WZ1+.35,T)) if abs(x+w/2)<WX+.5 else ((0,T),)): b.box((x+w/2,.02+R.uniform(-.02,.02),(z0+z1)/2),(w*.97,.5,z1-z0),WALL)
        x+=w
    for sx in(-1,1): [b.box((sx*W2,y+.44,T/2),(.4,.86,T),WALL) for y in np.arange(0,17,.88)]
    [b.box((x+.45,8,-.15),(.87,17,.3),FLOOR) for x in np.arange(-W2,W2,.9)]; [b.box((x+.5,17,T/2),(.95,.4,T),WALL) for x in np.arange(-W2,W2,.98)]; b.box((0,.38,.35),(2*W2,.18,.7),TRIM); b.box((0,8.5,T),(2*W2,17.5,.3),DARK); [b.box((0,y,T-.5),(2*W2,.6,.8),PLANK) for y in(3,7.5,12)]
    for sx in(-1,1):                                          # curtains in deep folds
        n=60; vs=[];
        for i in range(n+1):
            u=i/n
            for j,z in enumerate((WZ1+1.0,6.8,5,3,1.0)): pin=1-.45*math.exp(-((z-3.3)/1.3)**2); xx=sx*(WX+.35+u*2.3*pin+(1-pin)*1.6*.6); vs.append((xx,.75+.24*math.sin(u*34)*(.6+.4*math.sin(u*9+j)),z))
        b.add(vs,[[i*5+j,(i+1)*5+j,(i+1)*5+j+1,i*5+j+1] for i in range(n) for j in range(4)],CURT); b.box((sx*(WX+1.75),.95,3.3),(1.7,.75,.22),RUG)
    b.cone((-WX-3.2,.8,WZ1+1.15),.11,2*WX+6.4,DARK,10,r2=.11,ax=mu.Matrix.Rotation(math.pi/2,4,'Y'))
    for k in range(5): b.blob((R.uniform(-.2,.2),4.6,.03),(4.4-k*.75,3.0-k*.5,.05+k*.012),(RUG,CURT)[k%2],4,.02)
    b.box((-6.4,9,1.0),(4.6,7.4,1.1),PLANK); b.box((-6.4,9,1.85),(4.3,7.1,.75),PILL); b.blob((-6.4,8.2,2.25),(2.35,2.9,.55),QUILT,4,.2,1.6); b.blob((-6.4,11.6,2.5),(1.6,.8,.5),PILL,4,.15,1.5); b.box((-6.4,12.8,2.0),(4.8,.35,3.6),PLANK)
    b.box((7.9,7.5,3.2),(2.2,5,.22),PLANK); b.box((7.9,7.5,5.6),(2.2,5,.22),PLANK); b.box((7.9,7.5,8.0),(2.2,5,.22),PLANK)
    for z in(3.35,5.75): 
        y=5.3
        while y<9.6: w=R.uniform(.16,.36); h=R.uniform(1.1,1.75); b.box((7.6,y,z+h/2),(1.2,w,h),R.choice((RED,BLU,OCH,GRN,TRIM,CURT)),(R.uniform(-.07,.07),0,0)); y+=w+.03
    for c,s in(((0,0,.62),(.55,.45,.62)),((0,-.05,1.5),(.45,.42,.42)),((-.36,-.05,1.85),(.17,.1,.17)),((.36,-.05,1.85),(.17,.1,.17)),((-.5,-.2,.8),(.2,.2,.42)),((.5,-.2,.8),(.2,.2,.42)),((-.3,-.45,.15),(.22,.42,.2)),((.3,-.45,.15),(.22,.42,.2)),((0,-.42,1.42),(.18,.14,.14))): b.blob(V((5.2,2.0,0))+V(c)*1.25,V(s)*1.25,BEAR,3,.06,2)
    for i in range(34):                                       # small warm lamps along the ceiling beam
        u=i/33; x=-8.6+17.2*u; z=T-1.35-.55*abs(math.sin(u*math.pi*5)); b.blob((x,.75,z),(.1,.1,.14),BULB if lamp_on else TRIM,2,0)
    place(b.obj('room'),(0,0,0))
    if lamp_on: lamp('POINT',(6.6,5,6.6),'#ff9d48',420*lamp_on,.5); lamp('POINT',(-5,11,6.5),'#ffa65a',520*lamp_on,.6); lamp('AREA',(0,1.6,T-1.2),'#ffb066',160*lamp_on,5,(0,3,2))
def aurora():
    m=bpy.data.materials.new('aurora'); m.use_nodes=True; nt=m.node_tree; L=nt.links; nt.nodes.remove(nt.nodes['Principled BSDF']); at=node(nt,'ShaderNodeAttribute',attribute_name='c'); em=node(nt,'ShaderNodeEmission'); L.new(at.outputs['Color'],em.inputs[0]); em.inputs[1].default_value=G.get('aurora',1.6); tp=node(nt,'ShaderNodeBsdfTransparent'); ad=node(nt,'ShaderNodeAddShader'); L.new(em.outputs[0],ad.inputs[0]); L.new(tp.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],nt.nodes['Material Output'].inputs[0]); rg=np.random.default_rng(11)
    for x0,y0,z0,hh,wd,ph,k in((-190,430,95,170,430,0,1.0),(-120,520,150,190,460,2.1,.75),(-260,380,60,120,300,4.0,.5)):
        nx,nz=900,40; u=np.linspace(0,1,nx); v=np.linspace(0,1,nz); X=x0+wd*u; Y=y0+45*np.sin(u*9+ph)+22*np.sin(u*21+ph*2); Zb=z0+30*np.sin(u*4+ph)+10*np.sin(u*13); ray=np.interp(u*260,np.arange(262),rg.uniform(.25,1,262))*np.interp(u*46,np.arange(48),rg.uniform(.3,1,48)); top=hh*(.45+.75*np.interp(u*70,np.arange(72),rg.uniform(.3,1,72)))
        P=np.stack([np.repeat(X[:,None],nz,1),np.repeat(Y[:,None],nz,1),Zb[:,None]+top[:,None]*v[None]],-1); I=(np.minimum(1,v/.05)*np.exp(-v*3.1))[None]*ray[:,None]*k*np.minimum(1,np.minimum(u,1-u)*7)[:,None]; g_,t_,p_=[np.array(srgb(c)[:3]) for c in('#2dff9a','#22c8e8','#9a4dff')]; a=np.clip(v*2.2,0,1)[None,:,None]; b2=np.clip(v*2.2-.8,0,1)[None,:,None]; C=(g_*(1-a)+t_*a)*(1-b2)+p_*b2; C=np.repeat(C,nx,0)*I[...,None]
        me=bpy.data.meshes.new('aurora'); id_=np.arange(nx*nz).reshape(nx,nz); me.from_pydata(P.reshape(-1,3),[],np.stack([id_[:-1,:-1],id_[1:,:-1],id_[1:,1:],id_[:-1,1:]],-1).reshape(-1,4)); q=me.attributes.new('c','FLOAT_COLOR','POINT'); q.data.foreach_set('color',np.c_[C.reshape(-1,3),np.ones(nx*nz)].astype(np.float32).ravel()); me.materials.append(m); o=place(me,(0,0,0)); o.visible_shadow=False
def sky(lo='#2a5a86',mid='#12274f',hi='#050a1e',k=.5,stars=5):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; L=nt.links; bg=nt.nodes['Background']; tc=node(nt,'ShaderNodeTexCoord'); s=node(nt,'ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],s.inputs[0]); r=node(nt,'ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=srgb(lo); e[1].position=.55; e[1].color=srgb(hi); q=e.new(.2); q.color=srgb(mid); L.new(s.outputs[2],r.inputs[0]); v=node(nt,'ShaderNodeTexVoronoi',i_Scale=190); L.new(tc.outputs['Generated'],v.inputs['Vector']); sp=node(nt,'ShaderNodeSeparateColor'); L.new(v.outputs['Color'],sp.inputs[0])
    f=lambda op,a,c:(lambda n:(L.new(a,n.inputs[0]),L.new(c,n.inputs[1]) if hasattr(c,'links') else setattr(n.inputs[1],'default_value',c),n.outputs[0])[-1])(node(nt,'ShaderNodeMath',operation=op)); st=f('MULTIPLY',f('MULTIPLY',f('LESS_THAN',v.outputs['Distance'],.07),f('POWER',sp.outputs[0],5)),stars); ad=node(nt,'ShaderNodeMix',data_type='RGBA',blend_type='ADD'); ad.inputs[0].default_value=1; L.new(r.outputs[0],ad.inputs[6]); L.new(st,ad.inputs[7]); L.new(ad.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=k
def flakes(n,lo,hi,r=.05,seed=44):
    R.seed(seed); b=B(); [b.blob([R.uniform(a,c) for a,c in zip(lo,hi)],(r*R.uniform(.5,1.3),)*3,SNOW,1,0) for _ in range(n)]; place(b.obj('flakes'),(0,0,0))
def air(lo,hi,d,c='#bcd8ff'):
    fm=bpy.data.materials.new('air'); fm.use_nodes=True; nt=fm.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF']); vs=node(nt,'ShaderNodeVolumeScatter'); vs.inputs['Density'].default_value=d; vs.inputs['Anisotropy'].default_value=.35; vs.inputs['Color'].default_value=srgb(c); nt.links.new(vs.outputs[0],nt.nodes['Material Output'].inputs['Volume']); b=B(); b.box([(a+c_)/2 for a,c_ in zip(lo,hi)],[c_-a for a,c_ in zip(lo,hi)],fm); place(b.obj('air'),(0,0,0))
def village(n=26,seed=5,house0=(0,0),clear=16):              # snowy hills with small lit houses and pines behind (y>0), the ground everywhere
    gz=lambda x,y: 34*(1-math.exp(-(max(0,y-14)/70)**1.8))+.6*N.noise(V((x*.06,y*.06,2)))*min(1,max(0,(math.hypot(x,y)-9)/10))+.12*N.noise(V((x*.6,y*.6,7)))
    xs=np.concatenate([np.arange(-170,-24,3.0),np.arange(-24,24,.35),np.arange(24,171,3.0)]); ys=np.concatenate([np.arange(-46,8,.35),np.arange(8,60,1.2),np.arange(60,240,4.0)]); vs=[(x,y,gz(x,y)-.15) for x in xs for y in ys]; m=len(ys); me=bpy.data.meshes.new('ground'); me.from_pydata(vs,[],[[i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1] for i in range(len(xs)-1) for j in range(m-1)]); me.materials.append(SNOW); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); place(me,(0,0,0))
    HS=[house(c,w_,8,h_,5.2,seed=k+1) for k,(c,w_,h_) in enumerate(((RED,9.5,6.6),(GRN,10,7),(BLU,9,6.4),(OCH,9.6,7)))]; PS=[pine(11,15),pine(12,18)]; R.seed(seed); sp=[]
    for k in range(400):
        if len(sp)>=n: break
        x,y=R.uniform(-75,75),R.uniform(20,120)
        if any(math.hypot(x-a,y-b)<13 for a,b in sp) or math.hypot(x-house0[0],y-house0[1])<clear: continue
        sp.append((x,y)); place(R.choice(HS),(x,y,gz(x,y)-.4),(1 if x<0 else -1)*R.uniform(0,.8)); lamp('POINT',(x,y-6.5,gz(x,y)+3),'#ff9d48',420,.4)
    for k in range(260):
        x,y=R.uniform(-130,130),R.uniform(6,190)
        if any(math.hypot(x-a,y-b)<8 for a,b in sp) or math.hypot(x-house0[0],y-house0[1])<clear+2: continue
        place(R.choice(PS),(x,y,gz(x,y)-.3),R.uniform(0,6),R.uniform(.6,1.15))
    return gz
def homefront(paint=RED,w=6.6,h=10.2,rise=6.2,deep=9):        # the outside of his house round the window wall at y=0: planks, gable, thick snow roof, icicles
    b=SB(); R.seed(6); pl=.88; x=-w
    while x<w-.01:
        top=h+rise*(1-abs(x+pl/2)/w)
        for z0,z1 in(((-.5,WZ0-.45),(WZ1+.4,top)) if abs(x+pl/2)<WX+.5 else ((-.5,top),)): b.box((x+pl/2,-.32+R.uniform(-.02,.02),(z0+z1)/2),(pl*.97,.3,z1-z0),paint)
        x+=pl
    for sx in(-1,1):
        b.box((sx*w,deep/2-.4,h/2),(.35,deep,h+.6),paint); b.box((sx*w,-.45,h/2),(.55,.5,h+.4),TRIM); a=math.atan2(rise,w); L=math.hypot(w+1.3,(w+1.3)*rise/w); c=V((sx*(w+1.3)/2,deep/2-1.2,h+rise-(w+1.3)/2*rise/w+.15)); b.box(c,(L,deep+2.6,.3),DARK,(0,sx*a,0)); b.box(c+V((0,-deep/2-1.35,-.05)),(L,.25,.62),TRIM,(0,sx*a,0))
        for i in range(17):
            for j in range(12): t=(i+.4)/16.4; X=sx*t*(w+1.45); b.sn.blob((X+R.uniform(-.2,.2),-2.25+(deep+2.1)*j/11,h+rise-abs(X)*rise/w+.62+R.uniform(-.1,.12)),(.78,.85 if j else 1.0,.62),SNOW,2,.3,2)
        for i in range(30): t=R.uniform(.04,1); X=sx*t*(w+1.3); spike(b,(X,-2.55+R.uniform(-.05,.2),h+rise-abs(X)*rise/w+.1),(0,0,-1),R.choice((.5,.8,1.2,1.9))*R.uniform(.7,1.2),.09,ICE)
    for k in range(22): t=(k+.5)/22*2-1; b.blob((t*(w+1),-2.62,h+rise-abs(t)*(w+1)*rise/w-.42),(.11,.11,.15),BULB,2,0)
    b.put('homefront',.11,.12)
_lamp=lamp
def lamp(*a,**k): o=_lamp(*a,**k); o.visible_glossy=False; return o      # no round lamp reflections in the window
def actor(d,loc,rot=0,s=1.0,touch=None):                                 # one baked person (bake.cjs + pack.py), put anywhere; rot 0 looks to -Y
    ME=json.load(open(d+'/meshes.json')); Zz=np.load(d+'/acting.npz'); bf=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=d+'/cast.glb',import_shading='NORMALS'); new=[o for o in bpy.data.objects if o not in bf]; C=np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1]],float); A=mu.Matrix.Translation(V(loc))@mu.Matrix.Rotation(rot,4,'Z')@mu.Matrix.Scale(s,4)
    for o in new:
        q=o.name.split('.')[0]
        if o.type=='MESH' and q[0]=='m' and q[1:].isdigit():
            i=int(q[1:]); o.parent=None; o.hide_render=not Zz['vis'][0,i] or ME[i]['op']<.99; o.matrix_world=A@mu.Matrix((C@Zz['world'][0,i].astype(float)@C.T).tolist())
    ms=[o for o in new if o.type=='MESH' and not o.hide_render]
    if touch is not None:                                     # slide him until the palm just rests on the pane (y=touch), never through it
        lo=min((o.matrix_world@v.co).y for o in ms for v in o.data.vertices); print('moved him',round(touch-lo,2))
        for o in ms: o.matrix_world=mu.Matrix.Translation((0,touch-lo,0))@o.matrix_world
    for o in [o for o in new if o.type=='EMPTY']: bpy.data.objects.remove(o)
def camera(pos,tgt,fov,focus=None,fstop=2.8,roll=0):
    cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); cam.sensor_fit='VERTICAL'; cam.angle=math.radians(fov); cam.clip_end=3000; cam.clip_start=.05; sc.camera=co; co.location=pos; co.rotation_euler=((V(tgt)-V(pos)).to_track_quat('-Z','Y').to_matrix().to_4x4()@mu.Matrix.Rotation(roll,4,'Z')).to_euler()
    if focus: cam.dof.use_dof=True; cam.dof.focus_distance=(V(focus)-V(pos)).length; cam.dof.aperture_fstop=fstop/ (1.0)
    return co
