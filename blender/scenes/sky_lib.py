# Shared by the shots of "How High Is The Sky?" after the first one: Klerk with his jetpack, the ball of the Earth with its thin blue air, stars, suits.
exec(compile(open(HERE+'/scenes/deep_lib.py',encoding='utf-8').read(),'deep_lib','exec'))
WORDS[:]=json.load(open(HERE+'/../projects/sky/words.json'))['words']; cam.clip_end=400000
_s=open(HERE+'/scenes/deep_things.py',encoding='utf-8').read(); exec(compile(_s[_s.index('def orient('):_s.index('class Glow:')],'things1','exec')); SPACE=G['dir']+'/space/'
jetpack(K,(5.2,.62)); FL_=bpy.data.lights.new('flame','POINT'); FLO=bpy.data.objects.new('flame',FL_); col.objects.link(FLO); FL_.color=srgb('#ff9a3c')[:3]; HIDE.append(lambda f:setattr(FLO,'hide_render',True))
_FI=[e for e in K.extra if e[1] in [q[0] for q in K.fire]]; _FM=[e[2].copy() for e in _FI]; _FK={o:(s_,k_) for o,s_,k_ in K.fire}
def fire(f,L=1.0,e=1.0):                                                           # L: how long the flames are (0 = off), e: how much they light him
    t=f/30
    for q,M in zip(_FI,_FM):
        s_,k_=_FK[q[1]]; a=1+.10*math.sin(t*31+s_*2)+.07*math.sin(t*53+s_)+.05*math.sin(t*83+k_*9); b=1+.05*math.sin(t*41+s_*3); w=clamp(L*1.6,.02,1); N=M.copy(); N[2,2]*=max(.02,L*a); N[0,0]*=b*w; N[1,1]*=b*w; q[2]=N
    for m in(FIREO.materials[0],FIREI.materials[0]): m.node_tree.nodes['flow'].inputs['Location'].default_value[2]=t*4.2
    fire.L=L; fire.e=e
def fly(f,p,h,Rm=I3,face=None,L=.8,e=1.0,k=1.0):                                   # Klerk in the air: pose, hips, turn of the body, flames
    fire(f,L,e); whole(K,p,A(h,float),Rm,k); face and K.setface(face)
    if L<=.03: [setattr(q[1],'hide_render',True) for q in _FI]
    else: FLO.hide_render=False; FLO.location=tuple(A(h,float)+Rm@A([0,.9,-4.6])*k); FL_.energy=1500*e*L*k*k*(1+.12*math.sin(f*1.03)+.08*math.sin(f*1.77)); FL_.shadow_soft_size=1.2*k
HOV=arm(arm(lean(rest(),1),'L',(.90,-.45,-.45)),'R',(.90,-.40,-.45)); HOV['lL']=_limb(.16,.10); HOV['lR']=_limb(.02,-.10)
def alive(p,f,a=1.0,s=0):                                                          # small movements that never stop
    t=f/30
    for sd,ph in(('L',0),('R',2.1)): p=dict(p); p['a'+sd]=rx(.07*a*math.sin(t*4.1+ph+s))@ry(.06*a*math.sin(t*3.3+ph*1.7+s))@p['a'+sd]
    for sd,ph in(('L',0),('R',math.pi)): p['l'+sd]=_limb(.04+.07*a*math.sin(t*3.7+ph+s),0)@p['l'+sd]
    return p
bob=lambda f,s=0,a=1.0:A([.16*math.sin(f*.083+s),.10*math.sin(f*.061+s*2),.20*math.sin(f*.105+s*3)])*a
def suit(P,c='#e9ecef',c2='#d8402e',pack=True,visor='#e8a62a'):                     # a thick white space suit
    M_=ownmat('suit_'+P.name,'plastered_wall_04',3,c,1.8,.0,.7,bump=.03,dirt=.25); rubber(P,c); [o.data.materials.__setitem__(0,M_) for j,L in P.parts.items() if j!='head' for o in L]; b=B(); D_=mat('suitd','#8d949c',.5)[0]; S_=mat('suits_'+P.name,c2,.5)[0]
    b.box((0,-.56,3.05),(1.05,.34,.75),D_); [b.box((x,-.75,3.15),(.20,.10,.20),mat('btn%d'%i,q,.4)[0]) for i,(x,q) in enumerate(((-.3,'#d8402e'),(0,'#2f7fd0'),(.3,'#e8b021')))]; b.box((0,-.75,2.87),(.7,.06,.12),mat('suitk','#22262b',.4)[0]); b.cone((0,0,3.92),.74,.22,D_,28,r2=.70)
    if pack: b.box((0,.92,3.15),(1.7,.95,2.2),M_); b.box((0,1.0,4.35),(1.1,.6,.35),D_)
    P.add('torso',mk(b,'suit_'+P.name))
    for sd,sg in(('L',1),('R',-1)): b=B(); b.box((sg*.45,0,-.95),(1.02,1.04,.22),S_); b.box((sg*.45,0,-1.52),(1.06,1.06,.16),D_); P.add('arm'+sd,mk(b,'suita_'+P.name+sd)); b=B(); b.box((0,0,-.85),(1.04,1.05,.20),S_); b.box((0,-.06,-1.80),(1.12,1.30,.42),D_); P.add('leg'+sd,mk(b,'suitl_'+P.name+sd))
    for o in P.parts['head']: o.hide_render=True; o['off']=1
    b=B(); b.blob((0,0,.60),(.86,.86,.84),M_,4,0); P.add('head',mk(b,'helm_'+P.name)); b=B(); V_=mat('visor',visor,.07,Metallic=1.0,Coat_Weight=1.0)[0]; b.blob((0,-.20,.62),(.70,.72,.56),V_,4,0); P.add('head',mk(b,'vis_'+P.name)); b=B(); [b.box((s*.84,-.05,.62),(.16,.5,.6),D_) for s in(-1,1)]; P.add('head',mk(b,'ear_'+P.name)); P.parts['head']=[]; P.obs=[o for o in P.obs if not o.get('off')]; return P
# ==== the Earth as a ball: real map (NASA), clouds, air that glows at the edge. R: how big; the place `lat,lon` lies on top
SUND=nrm(A([-.55,-.35,.62]))
def ballgrid(name,R0,m,p=3.0,n=(360,280)):
    s=2 if FAST else 1; th,u=np.meshgrid(np.linspace(0,2*np.pi,n[0]//s+1),np.linspace(0,1,n[1]//s),indexing='ij'); a=np.pi*u**p; return grid(name,R0*np.sin(a)*np.cos(th),R0*np.sin(a)*np.sin(th),R0*(np.cos(a)-1),m)
class Earth:
    def __init__(s,R0=40000.,lat=40.,lon=12.,turn=0.,file='earth.jpg',cloud=1.0,sea='#0d3f7a',cs=1.0,p=3.0,air=(.30,.58,1.0),val=1.9,sat=1.25,real=False):
        s.R=R0; m,nt,b=mat('earthm','#888888',.6); L=nt.links; O=node(nt,'ShaderNodeTexCoord').outputs['Object']; ad=node(nt,'ShaderNodeVectorMath',operation='ADD'); ad.inputs[1].default_value=(0,0,R0); L.new(O,ad.inputs[0]); nz=node(nt,'ShaderNodeVectorMath',operation='NORMALIZE'); L.new(ad.outputs[0],nz.inputs[0]); n=nz.outputs[0]
        la,lo=lat*D2R,lon*D2R; up=A([math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)]); east=A([-math.sin(lo),math.cos(lo),0]); north=np.cross(up,east); c_,s_=math.cos(turn),math.sin(turn); X=east*c_+north*s_; Y=north*c_-east*s_; s.M=np.stack([X,Y,up],1)       # from the ball's own frame to the globe
        comp=[]
        for i in range(3): d=node(nt,'ShaderNodeVectorMath',operation='DOT_PRODUCT'); L.new(n,d.inputs[0]); d.inputs[1].default_value=tuple(s.M[i]); comp.append(d.outputs['Value'])
        cx=node(nt,'ShaderNodeCombineXYZ'); [L.new(q,cx.inputs[i]) for i,q in enumerate(comp)]; g=cx.outputs[0]
        lo_=M2(nt,'MULTIPLY_ADD',M2(nt,'ARCTAN2',comp[1],comp[0]),1/(2*math.pi),.5); la_=M2(nt,'MULTIPLY_ADD',M2(nt,'ARCSINE',comp[2]),1/math.pi,.5); uv=node(nt,'ShaderNodeCombineXYZ'); L.new(lo_,uv.inputs[0]); L.new(la_,uv.inputs[1]); im=node(nt,'ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.abspath(SPACE+file),check_existing=True); im.interpolation='Cubic'; L.new(uv.outputs[0],im.inputs[0]); hs=node(nt,'ShaderNodeHueSaturation',i_Saturation=sat,i_Value=val); L.new(im.outputs[0],hs.inputs['Color']); c=hs.outputs[0]
        for sc_,am in(((90,.18),(700,.38)) if real else ((90,.55),(700,.45))): q=node(nt,'ShaderNodeTexNoise',i_Scale=sc_,i_Detail=8,i_Roughness=.62); L.new(g,q.inputs['Vector']); v=node(nt,'ShaderNodeMapRange'); L.new(q.outputs[0],v.inputs[0]); v.inputs[1].default_value=.3; v.inputs[2].default_value=.7; v.inputs[3].default_value=1-am; v.inputs[4].default_value=1+am; c=mixc(nt,1.0,c,v.outputs[0],'MULTIPLY')
        L.new(c,b.inputs['Base Color']); b.inputs['Specular IOR Level'].default_value=.25
        if real:                                                                   # the sea shines, the land does not; cities glow where it is night
            sr=node(nt,'ShaderNodeSeparateColor'); L.new(im.outputs[0],sr.inputs[0]); sea_=ramp2(nt,M2(nt,'SUBTRACT',sr.outputs[2],M2(nt,'MULTIPLY',sr.outputs[0],1.35)),.0,.035); h2=node(nt,'ShaderNodeHueSaturation',i_Saturation=.80,i_Value=.62); L.new(c,h2.inputs['Color']); L.new(mixc(nt,sea_,c,h2.outputs[0]),b.inputs['Base Color']); L.new(M2(nt,'MULTIPLY_ADD',sea_,-.52,.92),b.inputs['Roughness']); L.new(M2(nt,'MULTIPLY_ADD',sea_,.42,.06),b.inputs['Specular IOR Level']); li=node(nt,'ShaderNodeTexImage'); li.image=bpy.data.images.load(os.path.abspath(SPACE+'lights.jpg'),check_existing=True); L.new(uv.outputs[0],li.inputs[0]); nd=node(nt,'ShaderNodeVectorMath',operation='DOT_PRODUCT'); L.new(n,nd.inputs[0]); nd.inputs[1].default_value=tuple(SUND); s.sd2=nd; b.inputs['Emission Color'].default_value=(1.,.62,.28,1); L.new(M2(nt,'MULTIPLY',M2(nt,'MULTIPLY',li.outputs[0],2.4),M2(nt,'SUBTRACT',1.0,ramp2(nt,nd.outputs['Value'],-.12,.06))),b.inputs['Emission Strength'])
        s.o=ballgrid('earth',R0,m,p); s.all=[s.o]
        if cloud:
            m=bpy.data.materials.new('earthcl'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links; O=node(nt,'ShaderNodeTexCoord').outputs['Object']; ad=node(nt,'ShaderNodeVectorMath',operation='ADD'); ad.inputs[1].default_value=(0,0,R0); L.new(O,ad.inputs[0]); nz=node(nt,'ShaderNodeVectorMath',operation='NORMALIZE'); L.new(ad.outputs[0],nz.inputs[0]); g=nz.outputs[0]
            w=node(nt,'ShaderNodeTexNoise',i_Scale=5*cs,i_Detail=3); L.new(g,w.inputs['Vector']); sv=node(nt,'ShaderNodeVectorMath',operation='SCALE'); L.new(w.outputs[1],sv.inputs[0]); sv.inputs['Scale'].default_value=.22/cs; av=node(nt,'ShaderNodeVectorMath',operation='ADD'); L.new(g,av.inputs[0]); L.new(sv.outputs[0],av.inputs[1]); g2=av.outputs[0]
            n1=node(nt,'ShaderNodeTexNoise',i_Scale=7*cs,i_Detail=12,i_Roughness=.60); L.new(g2,n1.inputs['Vector']); n2=node(nt,'ShaderNodeTexNoise',i_Scale=120*cs,i_Detail=9,i_Roughness=.62); L.new(g2,n2.inputs['Vector']); d=M2(nt,'ADD',n1.outputs[0],M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',n2.outputs[0],.5),.34)); a=M2(nt,'MULTIPLY',ramp2(nt,d,.50,.66),.96*cloud)
            if real:                                                               # clouds of one real day, with finer cloud added for close views
                cp=[]
                for i in range(3): dd=node(nt,'ShaderNodeVectorMath',operation='DOT_PRODUCT'); L.new(g,dd.inputs[0]); dd.inputs[1].default_value=tuple(s.M[i]); cp.append(dd.outputs['Value'])
                u2=node(nt,'ShaderNodeCombineXYZ'); L.new(M2(nt,'MULTIPLY_ADD',M2(nt,'ARCTAN2',cp[1],cp[0]),1/(2*math.pi),.5),u2.inputs[0]); L.new(M2(nt,'MULTIPLY_ADD',M2(nt,'ARCSINE',cp[2]),1/math.pi,.5),u2.inputs[1]); ic=node(nt,'ShaderNodeTexImage'); ic.image=bpy.data.images.load(os.path.abspath(SPACE+'clouds.jpg'),check_existing=True); ic.image.colorspace_settings.name='Non-Color'; ic.interpolation='Cubic'; L.new(u2.outputs[0],ic.inputs[0]); d=M2(nt,'ADD',ic.outputs[0],M2(nt,'MULTIPLY',M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',n2.outputs[0],.5),.8),ramp2(nt,ic.outputs[0],.02,.25))); a=M2(nt,'MULTIPLY',ramp2(nt,d,.13,.86),.98)
            s.cl=a
            bd=node(nt,'ShaderNodeBsdfDiffuse'); bd.inputs[0].default_value=(.93,.95,.98,1); bp=node(nt,'ShaderNodeBump',i_Strength=.32 if real else .6,i_Distance=R0*.0009); L.new(d,bp.inputs['Height']); L.new(bp.outputs[0],bd.inputs['Normal']); T=node(nt,'ShaderNodeBsdfTransparent'); mx=node(nt,'ShaderNodeMixShader'); L.new(a,mx.inputs[0]); L.new(T.outputs[0],mx.inputs[1]); L.new(bd.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],node(nt,'ShaderNodeOutputMaterial').inputs[0]); s.c=ballgrid('earthcl',R0*1.0012,m,p); s.all.append(s.c)
        m=bpy.data.materials.new('earthair'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links; ge=node(nt,'ShaderNodeNewGeometry'); ce=node(nt,'ShaderNodeObjectInfo').outputs['Location']; sb=node(nt,'ShaderNodeVectorMath',operation='SUBTRACT'); L.new(ge.outputs['Position'],sb.inputs[0]); L.new(ce,sb.inputs[1]); s1=node(nt,'ShaderNodeVectorMath',operation='ADD'); L.new(sb.outputs[0],s1.inputs[0]); s.off=s1; s1.inputs[1].default_value=(0,0,R0); P=s1.outputs[0]
        cr=node(nt,'ShaderNodeVectorMath',operation='CROSS_PRODUCT'); L.new(P,cr.inputs[0]); L.new(ge.outputs['Incoming'],cr.inputs[1]); ln=node(nt,'ShaderNodeVectorMath',operation='LENGTH'); L.new(cr.outputs[0],ln.inputs[0]); S=node(nt,'ShaderNodeValue'); S.name='size'; S.outputs[0].default_value=1; s.sz=S; q=M2(nt,'SUBTRACT',M2(nt,'DIVIDE',ln.outputs['Value'],M2(nt,'MULTIPLY',S.outputs[0],R0)),1.0)    # how far beside the ball the sight goes past
        cd_=node(nt,'ShaderNodeCameraData').outputs['View Distance']; iv=node(nt,'ShaderNodeVectorMath',operation='SCALE'); L.new(ge.outputs['Incoming'],iv.inputs[0]); L.new(cd_,iv.inputs['Scale']); cv=node(nt,'ShaderNodeVectorMath',operation='ADD'); L.new(P,cv.inputs[0]); L.new(iv.outputs[0],cv.inputs[1]); cl=node(nt,'ShaderNodeVectorMath',operation='LENGTH'); L.new(cv.outputs[0],cl.inputs[0]); dd=node(nt,'ShaderNodeVectorMath',operation='DOT_PRODUCT'); L.new(cv.outputs[0],dd.inputs[0]); L.new(ge.outputs['Incoming'],dd.inputs[1]); up=M2(nt,'LESS_THAN',dd.outputs['Value'],0.0); qc=M2(nt,'SUBTRACT',M2(nt,'DIVIDE',cl.outputs['Value'],M2(nt,'MULTIPLY',S.outputs[0],R0)),1.0); q=M2(nt,'ADD',M2(nt,'MULTIPLY',q,M2(nt,'SUBTRACT',1.0,up)),M2(nt,'MULTIPLY',qc,up))      # looking up from inside the air: only what is above the eye
        H=node(nt,'ShaderNodeValue'); H.outputs[0].default_value=.0032; s.H=H.outputs[0]; I_=node(nt,'ShaderNodeValue'); I_.outputs[0].default_value=.016; s.I=I_.outputs[0]; out=M2(nt,'EXPONENT',M2(nt,'DIVIDE',M2(nt,'MULTIPLY',M2(nt,'MAXIMUM',q,0.0),-1.0),H.outputs[0])); inn=M2(nt,'EXPONENT',M2(nt,'DIVIDE',M2(nt,'MINIMUM',q,0.0),I_.outputs[0])); BS=node(nt,'ShaderNodeValue'); BS.outputs[0].default_value=.06; s.base=BS.outputs[0]; a=M2(nt,'MULTIPLY',out,M2(nt,'ADD',BS.outputs[0],M2(nt,'MULTIPLY',inn,.88)))
        no=node(nt,'ShaderNodeVectorMath',operation='NORMALIZE'); L.new(P,no.inputs[0]); dt=node(nt,'ShaderNodeVectorMath',operation='DOT_PRODUCT'); L.new(no.outputs[0],dt.inputs[0]); dt.inputs[1].default_value=tuple(SUND); s.sd=dt; a=M2(nt,'MULTIPLY',a,ramp2(nt,dt.outputs['Value'],-.25,.35)); E_=node(nt,'ShaderNodeEmission'); L.new(mixc(nt,ramp2(nt,q,-.004,.006),(air[0]*1.9,air[1]*1.45,1.05,1),(air[0]*.55,air[1]*.75,1.0,1)),E_.inputs[0]); E_.inputs[1].default_value=1.15; s.glow=E_.inputs[1]; T=node(nt,'ShaderNodeBsdfTransparent'); mx=node(nt,'ShaderNodeMixShader'); fr=node(nt,'ShaderNodeNewGeometry').outputs['Backfacing']; s.back=M2(nt,'MULTIPLY',a,1.0); L.new(s.back,mx.inputs[0]); L.new(T.outputs[0],mx.inputs[1]); L.new(E_.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],node(nt,'ShaderNodeOutputMaterial').inputs[0]); m.cycles.emission_sampling='NONE'
        s.a=ballgrid('earthair',R0*1.02,m,p); s.a.visible_shadow=False; s.noair=not cloud; s.a.visible_diffuse=False; s.all.append(s.a); s.show(False); HIDE.append(lambda f:s.show(False))
    def show(s,v): [setattr(o,'hide_render',not v) for o in s.all]
    def pose(s,top,k=1.0):                                                          # (a ball without clouds has no air either)                                                          # top: the highest point of the ground
        s.show(True); s.a.hide_render=s.noair; s.sz.outputs[0].default_value=k; s.off.inputs[1].default_value=(0,0,1.02*s.R*k)
        for o in s.all: rr={'earth':1,'earthcl':1.0012,'earthair':1.02}[o.name.split('.')[0]]; o.location=(top[0],top[1],top[2]+(rr-1)*s.R*k); o.scale=(k,)*3
class Stars:
    def __init__(s,n=2600,seed=4,R0=90000.):
        rg=np.random.default_rng(seed); d=rg.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; mg=rg.uniform(0,1,n)**5; r=R0*(.00045+.00125*mg); T=A([[1,1,1],[-1,-1,1],[-1,1,-1],[1,-1,-1]],float); V_=(d[:,None]*R0+T[None]*r[:,None,None]).reshape(-1,3); F=(np.array([[0,1,2],[0,3,1],[0,2,3],[1,3,2]])[None]+np.arange(n)[:,None,None]*4).reshape(-1,3); me=bpy.data.meshes.new('stars'); me.from_pydata(V_.tolist(),[],F.tolist()); s.m,s.e=glowmat('star','#eef4ff',3.0); me.materials.append(s.m); s.o=bpy.data.objects.new('stars',me); col.objects.link(s.o); s.o.visible_shadow=s.o.visible_diffuse=s.o.visible_glossy=False; s.o.hide_render=True; HIDE.append(lambda f:setattr(s.o,'hide_render',True))
    def pose(s,eye,a=1.0): s.o.hide_render=a<=.01; s.e.inputs[1].default_value=3.2*a; s.o.location=tuple(A(eye,float))
NOHAZE=dict(c=(.3,.5,.9),d=1e9,h=1e5,skyk=0.)
def black(k=1.0,sun=6.0,d=(-.55,-.35,.62),fill=.05,c=(.10,.16,.30)):                 # k: 0 = the blue day sky, 1 = the black of space
    day(1.6*(1-k)+fill*k*6,sun,d); _mx.inputs[0].default_value=k; _mx.inputs[7].default_value=(c[0]*fill*2,c[1]*fill*2,c[2]*fill*2,1); SUNO.data.color=(1.,.97,.92)
# the background itself is black for the camera, but a little blue light comes from all around
XT=[]                                                                              # more things that fly along and have to stay sharp
_trk=tracked
def tracked(): return _trk()+[o for o in XT if not o.hide_render]
alt=lambda km,R0=200000.:km/6371.*R0
def smoke(P,am,f,lit=(1.0,.98,.95),shade=(.42,.46,.54),k=1.2): return [dict(kind='puff',c=tuple(c),r=(r,)*3,lo=tuple(A(c,float)-r*1.5),hi=tuple(A(c,float)+r*1.5),t=f/30,move=(0,0,-.3),scale=r*1.1,amount=a,soft=1.5,rag=2.8,k=k/r*2.2,steps=16,lit=lit,shade=shade) for c,r,a in zip(P[0],P[1],am) if a>.02]
