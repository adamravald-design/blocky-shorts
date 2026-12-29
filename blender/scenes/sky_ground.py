# The Moon: grey dust with craters and stones, boot prints, the astronaut, the family photo. Runs after sky_lib.py.
_rg=np.random.default_rng(12); CR=[(9.,26.,7.5),(-21.,34.,11.),(-13.,9.5,3.4),(16.,9.,4.2),(34.,60.,16.),(-48.,80.,22.),(5.,58.,6.),(-7.,-19.,5.),(17.,-14.,6.5)]
while len(CR)<150:
    r=2.6*(1+30*_rg.uniform()**4)*_rg.uniform(.5,1); a,d=_rg.uniform(0,6.283),20+260*_rg.uniform()**1.1; x,y=d*math.cos(a),d*math.sin(a)
    if math.hypot(x,y)>r*2+16: CR.append((x,y,r))
SM=[(_rg.uniform(-26,26),_rg.uniform(-26,40),_rg.uniform(.25,.95)) for _ in range(150)]; SM=[c for c in SM if min(math.hypot(c[0]-x,c[1]-y) for x,y in((0,0),(-6,2),(4,-3),(2,3),(-3,-1),(0,6),(-9,5)))>c[2]*2+1.6]
def GZ(x,y):                                                                       # how high the ground is; quite flat where people walk
    x,y=np.asarray(x,float),np.asarray(y,float); r=np.hypot(x,y-2); fl=np.clip((r-9)/30,0,1); z=(fbm(x*.045+3,y*.045,5,5)-.5)*(.5+5.5*fl)+(fbm(x*.011,y*.011,9,4)-.5)*26*np.clip((r-30)/160,0,1)
    for cx,cy,R_ in CR+SM: d=np.hypot(x-cx,y-cy)/R_; z=z+np.where(d<2.6,R_*(np.where(d<1,.26*(d*d-1),0)+.10*np.exp(-((d-1.0)/.26)**2)+.03*np.exp(-np.maximum(d-1,0)*2.2)*(d>=1)),0)
    return z
PR=[]                                                                              # boot prints: x, y, direction, born at picture (or -1), depth, whose
def prints_z(X,Y,f):
    Z=np.zeros_like(X)
    for x,y,a,f0,dp,ln in PR:
        if f<f0: continue
        c,s_=math.cos(a),math.sin(a); u=(X-x)*c+(Y-y)*s_; v=-(X-x)*s_+(Y-y)*c; q=(np.abs(u)/.50)**6+(np.abs(v)/ln)**6; m=q<9
        if m.any(): Z=Z+np.where(q<1,-dp*(1+.0*u)+dp*.42*(np.sin(v*19)>0)*(q<.72),0)+dp*.42*np.exp(-((np.maximum(q,1e-6)**(1/6)-1.16)/.10)**2)*(q>=1)
    return Z
def moonmat():
    m,nt,b=mat('moong','#8f8d8a',.95); L=nt.links; P=node(nt,'ShaderNodeNewGeometry').outputs['Position']; n1=node(nt,'ShaderNodeTexNoise',i_Scale=.16,i_Detail=8,i_Roughness=.6); L.new(P,n1.inputs['Vector']); n2=node(nt,'ShaderNodeTexNoise',i_Scale=5.0,i_Detail=9,i_Roughness=.72); L.new(P,n2.inputs['Vector']); vo=node(nt,'ShaderNodeTexVoronoi',i_Scale=2.6); L.new(P,vo.inputs['Vector']); c=mixc(nt,n1.outputs[0],srgb('#7b7977'),srgb('#a8a5a0')); c=mixc(nt,.35,c,n2.outputs[0],'OVERLAY'); at=node(nt,'ShaderNodeAttribute',attribute_name='dig'); c=mixc(nt,M2(nt,'MULTIPLY',at.outputs['Fac'],.55),c,srgb('#4f4d4c')); L.new(c,b.inputs['Base Color']); b.inputs['Specular IOR Level'].default_value=.12; h=M2(nt,'ADD',M2(nt,'MULTIPLY',n2.outputs[0],.55),M2(nt,'MULTIPLY',ramp2(nt,vo.outputs[0],.0,.34),.12)); bp=node(nt,'ShaderNodeBump',i_Strength=.55,i_Distance=.16); L.new(h,bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
class Moon:
    def __init__(s,cx=0.,cy=1.5,w=11.):
        m=moonmat(); k=2 if FAST else 1; q=np.linspace(-1,1,560//k); q=np.sign(q)*np.abs(q)**2.6*420; q=np.concatenate([q[np.abs(q)>w],np.linspace(-w,w,12)]); q=np.unique(np.sort(q)); X,Y=np.meshgrid(q+cx,q+cy,indexing='ij'); Z=GZ(X,Y); r=np.hypot(X-cx,Y-cy); Z=Z-r**2/(2*900.); inn=(np.abs(X-cx)<w-.2)&(np.abs(Y-cy)<w-.2); Z[inn]-=2.0; s.far=grid('moonfar',X,Y,Z,m)
        n=620 if FAST else 1050; g=np.linspace(-w,w,n); s.X,s.Y=np.meshgrid(g+cx,g+cy,indexing='ij'); s.Z=GZ(s.X,s.Y)-((s.X-cx)**2+(s.Y-cy)**2)/1800.; s.near=grid('moonnear',s.X,s.Y,s.Z,m); s.at=s.near.data.attributes.new('dig','FLOAT','POINT'); s.key=None; s.c=(cx,cy)
        b=B(); SM_=mat('moonst','#8b8986',.95)[0]; rg=np.random.default_rng(4); from mathutils import noise as N_
        for i in range(170):
            a,d=rg.uniform(0,6.283),7+90*rg.uniform()**2; x,y=d*math.cos(a)+cx,d*math.sin(a)+cy; r_=rg.uniform(.10,.42)*(1+d/26); b.blob((x,y,float(GZ(x,y))-((x-cx)**2+(y-cy)**2)/1800.+r_*.25),(r_,r_*rg.uniform(.7,1.2),r_*rg.uniform(.5,.9)),SM_,2,.22)
        s.st=mk(b,'moonst'); s.all=[s.far,s.near,s.st]; [setattr(o,'hide_render',True) for o in s.all]; HIDE.append(lambda f:[setattr(o,'hide_render',True) for o in s.all])
    def h(s,x,y): return float(GZ(x,y))-((x-s.c[0])**2+(y-s.c[1])**2)/1800.
    def pose(s,f):
        [setattr(o,'hide_render',False) for o in s.all]; k=tuple(i for i,p in enumerate(PR) if f>=p[3])
        if k!=s.key: s.key=k; D=prints_z(s.X,s.Y,f); P=np.stack([s.X,s.Y,s.Z+D],-1); s.near.data.vertices.foreach_set('co',P.reshape(-1,3).astype(np.float32).ravel()); s.at.data.foreach_set('value',np.clip(-D/.12,0,1).ravel().astype(np.float32)); s.near.data.update()
def flatpic(name,file,w,h,plastic=True):                                           # a printed photo with a white edge in a clear cover; it lies on its back, its middle is 0, up in the picture is +y
    m,nt,b=mat(name,'#ffffff',.35,Coat_Weight=.8 if plastic else .3); im=node(nt,'ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.abspath(file),check_existing=True); im.interpolation='Cubic'; im.extension='EXTEND'; nt.links.new(node(nt,'ShaderNodeTexCoord').outputs['UV'],im.inputs[0]); nt.links.new(im.outputs[0],b.inputs['Base Color']); b.inputs['Coat Roughness'].default_value=.12; X,Y=np.meshgrid(np.linspace(-w/2,w/2,24),np.linspace(-h/2,h/2,24),indexing='ij'); o=grid(name,X,Y,.05+.018*np.sin(X*3.1/w+1)*np.sin(Y*4/h),m); me=o.data; uv=me.uv_layers.new(name='UVMap') if not me.uv_layers else me.uv_layers[0]; vi=np.zeros(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); q=np.stack([(X.ravel()+w/2)/w,(Y.ravel()+h/2)/h],1); uv.data.foreach_set('uv',q[vi].astype(np.float32).ravel()); m2=mat('phback','#efece4',.6)[0]; b2=B(); b2.box((0,0,.0),(w,h,.05),m2); o2=mk(b2,name+'b'); return [o,o2]
class Puffs:                                                                       # dust kicked up on the Moon: it flies in clean arcs, with no air to hold it
    def __init__(s,n=340,name='mdust',c='#a19e99',seed=6): rg=np.random.default_rng(seed); s.q=rg.uniform(-1,1,(n,6)); T=A([[1,1,1],[-1,-1,1],[-1,1,-1],[1,-1,-1]],float); s.T=T; s.n=n; F=(np.array([[0,1,2],[0,3,1],[0,2,3],[1,3,2]])[None]+np.arange(n)[:,None,None]*4).reshape(-1,3); me=bpy.data.meshes.new(name); me.from_pydata(np.zeros((n*4,3)).tolist(),[],F.tolist()); me.materials.append(mat(name,c,1.0)[0]); s.o=bpy.data.objects.new(name,me); col.objects.link(s.o); s.o.hide_render=True; HIDE.append(lambda f:setattr(s.o,'hide_render',True))
    def pose(s,f,src,f0,every=0.,v=5.,up=3.,gr=3.2,z0=0.,size=.05,last=1e9,rim=0,yaw=0.):       # born at f0 (all at once) or one after another
        q=s.q; b=f0+np.arange(s.n)*every; t=np.maximum(0,(f-b)/30); an=np.pi*q[:,0]; sp=v*(.25+.75*np.abs(q[:,1])); vz=up*(.3+.7*np.abs(q[:,2])); P=np.stack([np.cos(an)*sp*t,np.sin(an)*sp*t,vz*t-.5*gr*t*t],1); P=P+(A([src(x) for x in b]) if callable(src) else A(src)[None]); d=np.stack([np.cos(an),np.sin(an)],1); e=d/np.maximum(np.abs(d[:,0])/1.0,np.abs(d[:,1])/.83)[:,None]*rim; P[:,0]+=e[:,0]*math.cos(yaw)-e[:,1]*math.sin(yaw); P[:,1]+=e[:,0]*math.sin(yaw)+e[:,1]*math.cos(yaw); vx=np.cos(an+yaw*(rim>0))*sp*t-np.cos(an)*sp*t; vy=np.sin(an+yaw*(rim>0))*sp*t-np.sin(an)*sp*t; P[:,0]+=vx; P[:,1]+=vy; on=(f>=b)&(b<=last)&(P[:,2]>z0-.1); r=size*(.4+.6*np.abs(q[:,3]))*on; P[~on]=(0,0,-50); s.o.data.vertices.foreach_set('co',(P[:,None]+s.T[None]*r[:,None,None]).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=not on.any()
