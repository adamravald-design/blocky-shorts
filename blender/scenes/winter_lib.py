# Shared tools for the winter film (town, road, house). Runs after the kits, inside a scene file: exec(open(HERE+'/scenes/winter_lib.py').read()).
# A shot is a class with a,b (pictures), act(f) -> info and cam(f) -> (eye, turn, angle). Everything that can be hidden is hidden before a shot starts, and the shot shows what it needs.
A=np.array; INTRO=open(HERE+'/scenes/winter_intro.py',encoding='utf-8').read(); part=lambda a,b:INTRO[INTRO.index(a):INTRO.index(b)]
WORDS[:]=json.load(open(HERE+'/../projects/winter/words.json'))['words']
A3=lambda *v:np.array(v,float); GD=dict(mouth=0.,soft=0.,gaze=(0,0),roll=0.,wind=.35)
def lerp(a,b,u): return np.asarray(a,float)*(1-u)+np.asarray(b,float)*u
f_=open(HERE+'/film.py',encoding='utf-8').read(); exec(compile('def gmix'+f_.split('def gmix')[1].split('\ndef ')[0],'gmix','exec'))
exec(compile(part('def noise1','# ---- Klerk: a mug'),'n','exec')); exec(compile(part('def ease','def gkeys'),'e','exec')); exec(compile(part('def rot_','def camera'),'r','exec'))
def fr_(R_,t): o=np.eye(4); o[:3,:3]=R_; o[:3,3]=t; return o
m4x=lambda M:mu.Matrix(np.asarray(M,float).tolist())
def keyf(f,KS,kind='s'):                                                          # numbers or places with times
    if f<=KS[0][0]: return np.asarray(KS[0][1],float)
    for (a,p),(b,q) in zip(KS,KS[1:]):
        if f<=b: return lerp(p,q,ease((f-a)/max(1e-6,b-a),kind) if kind!='l' else (f-a)/max(1e-6,b-a))
    return np.asarray(KS[-1][1],float)
def pk(f,KS,only=None):                                                           # poses of a person with times
    if f<=KS[0][0]: return KS[0][1]
    for (a,p),(b,q) in zip(KS,KS[1:]):
        if f<=b: return mix(p,q,ease((f-a)/max(1e-6,b-a)),only)
    return KS[-1][1]
def lookat(p,loc,yaw,tgt,w=1.0,k=1.0,lim=68):                                     # turn a head towards a place, never further than a neck can
    d=rz(-yaw)@nrm(np.asarray(tgt,float)-(np.asarray(loc,float)+[0,0,4.6*k])); y=math.degrees(math.atan2(d[0],-d[1])); y=max(-lim,min(lim,y)); return head(p,y,max(-42,min(38,-math.degrees(math.asin(clamp(d[2],-1,1))))),0,w)
def breath(f,seed=0,amt=1.0): t=f/30; s=math.sin(t*2.0+seed*1.7); return lean(arm(arm(rest(),'L',(.08+.02*s,-.05,-1)),'R',(.08+.02*s,-.05,-1)),(1.2+.9*s)*amt,math.sin(t*.9+seed)*.9*amt)
def say(f,ex,look='',seed=0,talk=True): return facekey(ex,f/30,talk,look,seed)
FACES_USED=set(); HAVE={os.path.basename(q)[5:-4] for q in glob.glob(PEOPLE_DIR+'face_*.png')}; _sf=Person.setface
def _setface(s,key): FACES_USED.add(key); _sf(s,key)
Person.setface=_setface
def act(P,loc,yaw,p,face=None,up=0.0,show=True,feet=True):
    if face: P.setface(face)
    if up: p=dict(p); p['up']=p.get('up',0.)+up
    P.solve(p,loc,yaw,feet=feet); P.apply(); P.show(show); TRACK.setdefault(P.name,[]).append((NOW[0],np.asarray(loc,float).copy(),yaw)); return P
TRACK={}; NOW=[0,None]
# ---- more people out of few: copies of one posed person, each with a life of its own
class Copy:
    def __init__(s,P,loc,yaw,k,i): s.P,s.loc,s.yaw,s.k,s.i=P,np.array(loc,float),yaw,k,i; s.parts=[(j,o.copy()) for j,L in P.parts.items() for o in L]; [col.objects.link(o) for _,o in s.parts]; s.ph=(i*2.399)%6.283; s.rz=(i*.618)%1; s.J=None; s.vis=None; s.show(False)
    def pose(s,p,dloc=(0,0,0),dyaw=0.0,up=0.0,z=None,feet=True): s.P.k=s.k; l=s.loc+np.array(dloc,float); l[2]=(gh(l[0],l[1]) if z is None else z)-.04+up; s.J=s.P.solve(p,l,s.yaw+dyaw,feet=feet); s.at=l; [setattr(o,'matrix_world',m4x(s.J[j])) for j,o in s.parts]; s.show(True)
    def hand(s,sd): return (s.J['arm'+sd]@A([.5 if sd=='L' else -.5,0,-2,1]))[:3]
    def show(s,v):
        if v!=s.vis: [setattr(o,'hide_render',not v) for _,o in s.parts]; s.vis=v
NAMES=['dad','dadout','mom','girl','tobias','may1','may2','woman1','woman2','man1']; CP={}
def protos():
    for n in NAMES: CP[n]=Person(n); CP[n].setface('worried__'); CP[n].show(False)
def faces(d): [CP[n].setface(d if isinstance(d,str) else d.get(n,d['*'])) for n in NAMES]
kid=lambda n,s=1.0:s*(.72 if n=='girl' else 1)
def sit(p,a=1.36): p=dict(p); p['lL']=_limb(a,.05); p['lR']=_limb(a-.06,-.05); return p              # stiff legs straight ahead; use feet=False, seat top 1.5 above the feet level
_b=FLAKE.node_tree.nodes['Principled BSDF']; _b.inputs['Emission Color'].default_value=(.8,.88,1,1); _b.inputs['Emission Strength'].default_value=G.get('flakeglow',.16)
# ---- things
def mk(b,name,**k): return put(b.obj(name,**k),(0,0,0))[0]
def place4(o,M,vis=True): o.matrix_world=m4x(M); o.hide_render=bool(not vis)
REDY,_n,_b=mat('redyarn','#d01a14',.75); _b.inputs['Sheen Weight'].default_value=.3; _b.inputs['Emission Color'].default_value=srgb('#d01a14'); _b.inputs['Emission Strength'].default_value=.10; REDB=_b
def knitmat(name,c,c2,n1=9.0,n2=26.0):                                            # rows of small V stitches, from the UV of the cloth
    m,nt,b=mat(name,c,.85); L=nt.links; tc=node(nt,'ShaderNodeTexCoord'); s=node(nt,'ShaderNodeSeparateXYZ'); L.new(tc.outputs['UV'],s.inputs[0]); u=M2(nt,'MULTIPLY',s.outputs[0],n1); fu=M2(nt,'ABSOLUTE',M2(nt,'SUBTRACT',M2(nt,'FRACT',u),.5)); v=M2(nt,'FRACT',M2(nt,'MULTIPLY_ADD',s.outputs[1],n2,M2(nt,'MULTIPLY',fu,-1.1))); hv=M2(nt,'SINE',M2(nt,'MULTIPLY',v,3.1416)); hu=M2(nt,'SINE',M2(nt,'MULTIPLY',M2(nt,'MULTIPLY',fu,2.0),3.1416)); h=M2(nt,'MULTIPLY',hv,M2(nt,'POWER',M2(nt,'MAXIMUM',hu,.001),.5))
    L.new(mixc(nt,h,srgb(c2),srgb(c)),b.inputs['Base Color']); bp=node(nt,'ShaderNodeBump',i_Strength=1.0,i_Distance=.12); L.new(h,bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); b.inputs['Sheen Weight'].default_value=.08; return m
KNITG=knitmat('knitg','#c3130d','#5a0605',11,120)
class Rope:                                                                       # a string: any row of places, as thick as you like
    def __init__(s,n,r,m,name='rope',res=3): s.n=n; c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; sp=c.splines.new('POLY'); sp.points.add(n-1); c.materials.append(m); s.c,s.sp=c,sp; s.o=bpy.data.objects.new(name,c); col.objects.link(s.o); s.o.hide_render=True
    def set(s,P,show=True):
        P=np.asarray(P,float)
        if len(P)!=s.n: L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,L[-1],s.n); P=np.stack([np.interp(q,L,P[:,i]) for i in range(3)],1)
        s.sp.points.foreach_set('co',np.c_[P,np.ones(s.n)].astype(np.float32).ravel()); s.c.update_tag(); s.o.hide_render=not show
class Sheet:                                                                      # a strip of knitted cloth along a row of places
    def __init__(s,n,k,m,name='sheet'):
        s.n,s.k=n,k; me=bpy.data.meshes.new(name); id=np.arange(2*n*k).reshape(2,n,k); F=[]
        for i in range(n-1):
            for j in range(k-1): F.append([id[0,i,j],id[0,i+1,j],id[0,i+1,j+1],id[0,i,j+1]]); F.append([id[1,i,j],id[1,i,j+1],id[1,i+1,j+1],id[1,i+1,j]])
            F.append([id[0,i,0],id[1,i,0],id[1,i+1,0],id[0,i+1,0]]); F.append([id[0,i,k-1],id[0,i+1,k-1],id[1,i+1,k-1],id[1,i,k-1]])
        for j in range(k-1): F.append([id[0,0,j],id[0,0,j+1],id[1,0,j+1],id[1,0,j]]); F.append([id[0,n-1,j],id[1,n-1,j],id[1,n-1,j+1],id[0,n-1,j+1]])
        me.from_pydata([(0,0,0)]*(2*n*k),[],[list(map(int,q)) for q in F]); uv=me.uv_layers.new(); U=np.tile(np.stack(np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,k),indexing='ij')[::-1],-1).reshape(-1,2),(2,1)); vi=np.zeros(len(me.loops),int); me.loops.foreach_get('vertex_index',vi); uv.data.foreach_set('uv',U[vi].astype(np.float32).ravel()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); s.o=bpy.data.objects.new(name,me); col.objects.link(s.o); s.o.hide_render=True
    def set(s,C,W,th,show=True,bow=0.0):                                          # C: middle line (n,3), W: half width as a direction (n,3), th: thickness
        C,W=np.asarray(C,float),np.asarray(W,float); T=np.gradient(C,axis=0); N_=np.cross(T,W); N_/=np.maximum(np.linalg.norm(N_,axis=1,keepdims=True),1e-9); q=np.linspace(-1,1,s.k); P=C[:,None]+W[:,None]*q[None,:,None]+N_[:,None]*(bow*(1-q**2))[None,:,None]; e=(th*np.sqrt(np.clip(1-np.abs(q)**4,.05,1)))[None,:,None]; s.o.data.vertices.foreach_set('co',np.concatenate([P+N_[:,None]*e,P-N_[:,None]*e]).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=not show
def yarnball(r=.62,seed=5):
    rg=np.random.default_rng(seed); b=B(); b.blob((0,0,0),(r*.93,)*3,REDY,3,0); P=[]; ax=nrm(rg.normal(size=3)); d=nrm(np.cross(ax,[.3,.5,1])); 
    for i in range(1500): 
        if i%46==0: ax=nrm(np.cross(d,rg.normal(size=3)))
        d=nrm(axang(ax,2*math.pi/44)@d); P.append(d*(r+.012*math.sin(i*.37)))
    c=Rope(1500,.047*r/.62,REDY,'yarnball',2); c.set(P); return [mk(b,'yarncore'),c.o]
LANT,_n,LANB=mat('lantf','#ff9c3c',.5); LANB.inputs['Emission Color'].default_value=srgb('#ff9c3c'); LANB.inputs['Emission Strength'].default_value=9
LANT2=glow('lantcrowd','#ffa040',7)
def lantern_mesh(m,name,s=1.0):                                                   # hangs from (0,0,0)
    b=B(); q=lambda x,y,z:(x*s,y*s,(z-1.72)*s); b.box(q(0,0,-.75),(1.25*s,1.25*s,.22*s),IRON); b.box(q(0,0,.62),(1.25*s,1.25*s,.16*s),IRON); b.cone(q(0,0,.68),.86*s,.55*s,IRON,4,r2=.12*s); [b.box(q(sx*.52,sy*.52,-.05),(.13*s,.13*s,1.3*s),IRON) for sx in(-1,1) for sy in(-1,1)]; [b.box(q(math.cos(k*.5236)*.42,0,1.12+math.sin(k*.5236)*.5),(.24*s,.07*s,.07*s),IRON,(0,-k*.5236+1.57,0)) for k in range(7)]; b.box(q(0,0,-.06),(.78*s,.78*s,1.15*s),m); return b.obj(name)
LAN=put(lantern_mesh(LANT,'lantern',.86),(0,0,0))[0]; LANL=lamp('POINT',(0,0,0),'#ffa548',1500,.3); LANM2=lantern_mesh(LANT2,'lantern2',.80); LAN.hide_render=LANL.hide_render=True
def lantern(pos,yaw=0.0,swing=(0,0),lit=1.0,e=1500,side=(0,0,0)):                 # the only lantern that throws light
    M=fr_(rz(yaw)@rx(swing[0])@ry(swing[1]),pos); place4(LAN,M); c=(M@A([0,0,-1.5,1]))[:3]; LANL.hide_render=bool(lit<.01); LANL.location=tuple(c+A(side)); LANL.data.energy=e*lit; LANB.inputs['Emission Strength'].default_value=9*lit+.02; return c
def grip(who,sd):                                                                 # where a lantern hangs: inside the fist, just above its underside, so that the handle never comes out through the hand
    J=who.J['arm'+sd]; k=np.linalg.norm(J[:3,0]); C=(J@A([.5 if sd=='L' else -.5,0,-1.5,1]))[:3]; return C-A([0,0,max(0,.5*k/max(abs(J[2,i])/np.linalg.norm(J[:3,i]) for i in range(3))-.2*k)])
KEY_=lamp('AREA',(0,0,0),'#ffffff',1,8); KEY_.hide_render=True; KEY2=lamp('AREA',(0,0,0),'#ffffff',1,8); KEY2.hide_render=True
def keylight(pos,tgt,e,c='#ffffff',size=8,o=None): o=o or KEY_; o.hide_render=False; o.location=tuple(pos); o.data.energy=e; o.data.size=size; o.data.color=srgb(c)[:3]; o.rotation_euler=(V(tuple(tgt))-V(tuple(pos))).to_track_quat('-Z','Y').to_euler()
def flick(f): t=f/30; return 1+.10*math.sin(t*13)+.07*math.sin(t*23+1)+.04*math.sin(t*41+2)
# ---- snow in the air: a piece of sky around the picture, filled again and again; flakes stretch along the way they fly
class Snow:
    def __init__(s,n=2600,box=(44,44,24),r=(.022,.06),seed=3,m=None):
        rg=np.random.default_rng(seed); s.p=rg.uniform(0,1,(n,3)); s.box=A(box,float); s.r=rg.uniform(*r,n); s.v=rg.uniform(.75,1.25,n); s.w=rg.uniform(0,6.28,n); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1); s.b=A([v.co for v in bm.verts]); F=A([[q.index for q in f.verts] for f in bm.faces]); bm.free(); k=len(s.b); me=bpy.data.meshes.new('snowair'); F=(F[None]+np.arange(n)[:,None,None]*k).reshape(-1,3); me.vertices.add(n*k); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype=np.int32)); me.update(calc_edges=True); me.materials.append(m or FLAKE); s.o=bpy.data.objects.new('snowair',me); col.objects.link(s.o); s.o.hide_render=True
    used=[]
    def set(s,*q,**k): Snow.used.append((s,q,k)); s.o.hide_render=False                # drawn when the camera of the picture is known: flakes keep away from the real lens
    def draw(s,center,off,vel=(0,0,0),eye=None,size=1.0,near=5.0,amount=1.0):      # off: how far the wind has carried everything; vel: units a second now (for the stretch)
        c=np.asarray(center,float); P=(s.p*s.box+np.asarray(off,float)[None]*s.v[:,None]); P[:,0]+=.25*np.sin(s.w+off[2]*.9); P=(P-c+s.box/2)%s.box+c-s.box/2; r=s.r*size*(np.arange(len(s.r))<amount*len(s.r)); 
        if eye is not None: d=np.linalg.norm(P-np.asarray(eye,float),axis=1); r=r*np.clip((d-near)/1.5,0,1)
        if NOW[1] is not None: d=np.linalg.norm(P-NOW[1],axis=1); r=r*np.clip((d-np.maximum(near*.8,s.r*size*70))/1.5,0,1)
        v=np.asarray(vel,float)/60*.8; Q=s.b[None]*r[:,None,None]; L=np.linalg.norm(v)
        if L>1e-4: u=v/L; Q=Q+(Q@u)[...,None]*u*(L/np.maximum(r,1e-3))[:,None,None]*(r>0)[:,None,None]
        s.o.data.vertices.foreach_set('co',(P[:,None]+Q).astype(np.float32).ravel()); s.o.data.update()
# ---- snow on the ground that remembers feet
class Patch:
    """a fine piece of ground x0..x1, y0..y1; marks: (picture, x, y, half width, half length, depth, turn). A mark sinks in during three pictures and stays."""
    def __init__(s,x0,x1,y0,y1,cell,m,base=None,lift=.03):
        x=np.arange(x0,x1+cell,cell); y=np.arange(y0,y1+cell,cell); s.X,s.Y=np.meshgrid(x,y,indexing='ij'); s.Z=(base or ground_h)(s.X,s.Y)+lift; e=np.minimum(np.minimum(s.X-x0,x1-s.X),np.minimum(s.Y-y0,y1-s.Y)); s.Z=s.Z-.30*(1-np.clip(e/1.2,0,1)); s.o=grid('patch',s.X,s.Y,s.Z,m); s.x0,s.y0,s.c=x0,y0,cell; s.o.hide_render=True; s.marks=[]; s.done=None
    def dent(s,Z,x,y,a,b,d,yaw):
        r=max(a,b)*2.4; i0,i1=int((x-r-s.x0)/s.c),int((x+r-s.x0)/s.c)+2; j0,j1=int((y-r-s.y0)/s.c),int((y+r-s.y0)/s.c)+2; i0,j0=max(0,i0),max(0,j0)
        if i1<=i0 or j1<=j0: return
        X,Y=s.X[i0:i1,j0:j1]-x,s.Y[i0:i1,j0:j1]-y
        if not X.size: return
        c,n=math.cos(-yaw),math.sin(-yaw); U,W_=X*c-Y*n,X*n+Y*c; q=((np.abs(U)/a)**4+(np.abs(W_)/b)**4)**.25; Z[i0:i1,j0:j1]+=-d*(1-np.clip((q-.80)/.30,0,1))+d*.28*np.exp(-((q-1.38)/.20)**2)
    def set(s,f,marks=None):
        m=marks if marks is not None else s.marks; key=(id(m),sum(1 for q in m if q[0]<=f),any(0<=f-q[0]<3 for q in m) and f)
        s.o.hide_render=False
        if key==s.done: return
        Z=s.Z.copy(); [s.dent(Z,q[1],q[2],q[3],q[4],q[5]*clamp((f-q[0]+1)/3),q[6]) for q in m if q[0]<=f]; s.done=key; s.o.data.vertices.foreach_set('co',np.stack([s.X,s.Y,Z],-1).astype(np.float32).ravel()); s.o.data.update()
def steps_of(P,W_,f0,f1,depth=.34,k=1.0):                                         # where and when the feet of a walk stand on the ground
    out=[]; last={'L':None,'R':None}
    for f in range(int(f0),int(f1)+1):
        p,l,y=W_.at(f/30); P.solve(p,l,y)
        for sd in 'LR':
            q=P.soles[sd]; c=q.mean(0); flat=q[:,2].max()-q[:,2].min()<.30*k and q[:,2].min()-l[2]<.06
            if flat and (last[sd] is None or np.linalg.norm(c[:2]-last[sd][:2])>.7*k): out.append((f,c[0],c[1],.50*k,.62*k,depth,y)); last[sd]=c
    return out
# ---- frost that climbs up a person or a thing: everything below `level` turns white and hard
def frostable(obs):
    lv=[]; seen={}
    for o in obs:
        for i,m in enumerate(o.data.materials):
            if m is None: continue
            if m.name not in seen:
                q=m.copy(); seen[m.name]=q; nt=q.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links; bc=b.inputs['Base Color']; src=bc.links[0].from_socket if bc.links else None; g=node(nt,'ShaderNodeNewGeometry'); s=node(nt,'ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],s.inputs[0]); nz=node(nt,'ShaderNodeTexNoise',i_Scale=1.6,i_Detail=7); L.new(g.outputs['Position'],nz.inputs['Vector']); n2=node(nt,'ShaderNodeTexNoise',i_Scale=5.0,i_Detail=8); L.new(g.outputs['Position'],n2.inputs['Vector'])
                e=node(nt,'ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); L.new(M2(nt,'ADD',s.outputs[2],M2(nt,'MULTIPLY_ADD',nz.outputs[0],1.6,-.8)),e.inputs[0]); e.inputs[1].default_value=-99.; e.inputs[2].default_value=-98.6; e.inputs[3].default_value=1.; e.inputs[4].default_value=0.; k=M2(nt,'MULTIPLY',e.outputs[0],M2(nt,'MULTIPLY_ADD',n2.outputs[0],.55,.56))
                mx=node(nt,'ShaderNodeMix',data_type='RGBA'); L.new(k,mx.inputs[0]); L.new(src,mx.inputs[6]) if src else setattr(mx.inputs[6],'default_value',bc.default_value[:]); mx.inputs[7].default_value=srgb('#cfe3f6'); L.new(mx.outputs[2],bc); r0=b.inputs['Roughness'].default_value; rm=node(nt,'ShaderNodeMix'); L.new(e.outputs[0],rm.inputs[0]); rm.inputs[2].default_value=r0; rm.inputs[3].default_value=.22; [L.remove(l) for l in list(b.inputs['Roughness'].links)]; L.new(rm.outputs[0],b.inputs['Roughness']); bp=node(nt,'ShaderNodeBump',i_Strength=.5,i_Distance=.08); L.new(M2(nt,'MULTIPLY',n2.outputs[0],e.outputs[0]),bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); lv.append(e)
            o.data.materials[i]=seen[m.name]
    def level(z): 
        for e in lv: e.inputs[1].default_value=z-.25; e.inputs[2].default_value=z+.25
    return level
# ---- Winter: poses in his own space (one unit = his size k; he looks to -Y, his left hand is at +X), then placed in the world
H_=lambda w,z,y,c='relax',el=None,**k:dict(w=A3(*w),z=A3(*z),y=A3(*y),curl=c,**({'el':A3(*el)} if el is not None else {}),**k)
mirror=lambda h:{**h,'w':h['w']*[-1,1,1],'z':h['z']*[-1,1,1],'y':h['y']*[-1,1,1],**({'el':h['el']*[-1,1,1]} if 'el' in h else {})}
def GPOSE(sh=(0,-1.6,10.6),hd=(0,-4.0,11.4),L_=None,R_=None,foot=(0,0,-.25),**k): L_=L_ or H_((5.6,-2.2,4.4),(.05,-.3,-1),(-.9,0,0)); R_=R_ or mirror(H_((5.4,-1.2,4.0),(.05,-.2,-1),(-.9,0,0))); return dict(foot=A3(*foot),shoulder=A3(*sh),headp=A3(*hd),hands={'L':L_,'R':R_},**k)
STAND=GPOSE(); HUNCH=GPOSE((0,-3.2,10.4),(0,-6.4,10.6)); BOW=GPOSE((0,-6.0,9.0),(0,-9.2,7.6)); LOW=GPOSE((0,-8.0,8.4),(-.6,-10.4,6.6))
def gmixl(p,q,w): z=A3(0,0,0); r=gmix({**GD,'look':z,**p},{**GD,'look':z,**q},w); r.pop('look',None); return r
def gk(f,KS):
    if f<=KS[0][0]: return KS[0][1]
    for (a,p),(b,q) in zip(KS,KS[1:]):
        if f<=b: return gmixl(p,q,ease((f-a)/max(1e-6,b-a)))
    return KS[-1][1]
class Winter:
    def __init__(s,k=4.2): s.GI=winter_giant(k); s.k0=k; s.NECK=[o for n,o in s.GI.o.items() if n.startswith('neck')]; s.r0=None
    def hide(s): s.GI.show(False)
    def pose(s,f,p,loc,yaw,look,k,soft=0.0,mouth=0.0,gaze=(0,0),roll=0.0,calm=1.0,shake=0.0,wind=.35,tips=None,side='L',finger=3,worldhand=None):
        """tips: a place in the world for one fingertip; worldhand: {'L':{w,z,y,...}} given in world units instead"""
        GI=s.GI; t=f/30; GI.show(True)
        if k!=GI.k:
            r=(GI.k,k); GI.k=k
            if GI.hair: a=GI.hair.data.attributes['radius']; q=np.zeros(len(a.data),np.float32); a.data.foreach_get('value',q); a.data.foreach_set('value',q*np.float32(k/r[0]))
        R_=rz(yaw); T=lambda v:np.asarray(loc,float)+R_@(np.asarray(v,float)*k); D=lambda v:R_@np.asarray(v,float); j=A([noise1(t*9+q,q) for q in(1,4,7)])*shake*k*.10
        n1=A([noise1(t*.8,1),noise1(t*.7,4),noise1(t*1.1,7)])*.12*k*calm; n2=A([noise1(t*.8,2),noise1(t*.7,5),noise1(t*1.1,8)])*.16*k*calm; hs={}
        for sd in 'LR':
            h=dict(p['hands'][sd]); w=T(h['w'])+A([noise1(t*.9,3+(sd=='L')*5),noise1(t*.8,6),noise1(t*1.0,9)])*.12*k*calm+j*1.4; hs[sd]={**h,'w':w,'z':D(h['z']),'y':D(h['y']),**({'el':T(h['el'])} if 'el' in h else {'el':T(A(h['w'])*[1.9,.2,1]+[0,3.5,-2.5])})}
            if worldhand and sd in worldhand: hs[sd]={**hs[sd],**worldhand[sd]}
        q=dict(foot=T(p['foot']),shoulder=T(p['shoulder'])+n1+j,headp=T(p['headp'])+n2+j*1.2,look=np.asarray(look,float),hands=hs,yaw=yaw,mouth=mouth,soft=soft,gaze=gaze,roll=roll+p.get('roll',0),wind=wind,t=t); GI.pose(**q)
        if tips is not None:
            for _ in range(3): h=dict(q['hands'][side]); h['w']=h['w']+(np.asarray(tips,float)-GI.J[side]['tips'][finger]); q['hands'][side]=h; GI.pose(**q)
            MISS.append((f,float(np.linalg.norm(GI.J[side]['tips'][finger]-tips))))
        S_,H__=q['shoulder'],q['headp']
        for o in s.NECK: o.matrix_world=mu.Matrix.Translation(V(tuple(S_*.55+H__*.45)))@mu.Matrix.Scale(k*.85,4)
        s.q=q; return q
MISS=[]
# ---- camera and shots
def cam_(eye,tgt,fov=55,roll=0.0): return np.asarray(eye,float),rot_(eye,tgt,roll),math.radians(fov)
def ck(f,KS,hand=1.0,shake=0.0,s=0.0):                                            # keys: (picture, eye, target, angle[, roll]); moves all the time, never stops dead
    KS=[tuple(q)+((0.0,) if len(q)==4 else ()) for q in KS]; t=f/30; i=max(0,min(len(KS)-2,sum(f>=q[0] for q in KS)-1)); a,b=KS[i],KS[i+1]; u=(f-a[0])/max(1e-6,b[0]-a[0]); n=len(KS)
    def curve(j):                                                                 # a smooth way through all the keys
        g=lambda i_:np.asarray(KS[i_][j],float); p1,p2=g(i),g(i+1); T_=lambda i_:KS[i_][0]; m1=(p2-p1) if i==0 else (p2-g(i-1))/(T_(i+1)-T_(i-1))*(b[0]-a[0]); m2=(p2-p1) if i+2>=n else (g(i+2)-p1)/(T_(i+2)-T_(i))*(b[0]-a[0]); u_=max(-.03,min(1.03,u)); return (2*u_**3-3*u_**2+1)*p1+(u_**3-2*u_**2+u_)*m1+(-2*u_**3+3*u_**2)*p2+(u_**3-u_**2)*m2
    e=curve(1)+A([noise1(t,5+s),0,noise1(t,8+s)])*.05*hand; R_=rot_(e,curve(2),float(curve(4))+.010*hand*noise1(t,2+s))
    if shake: R_=R_@rx(shake*math.sin(f*1.45))@ry(shake*math.sin(f*1.17+1))
    return e,R_,math.radians(float(curve(3)))
def hit(f,f0,a=.010,d=6.0): return a*math.exp(-(f-f0)/d) if f>=f0 else 0.0        # how much the picture shakes after something heavy lands
SHOTS=[]
def shot(a,b):
    def w(c): o=c(); o.a,o.b=a,b; SHOTS.append(o); SHOTS.sort(key=lambda q:q.a); return c
    return w
def cutmesh(me,co_,no):                                                          # one mesh cut in two by a plane: (the part on the side of no removed, the other part)
    out=[]
    for sg in(1,-1): bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co_,plane_no=[q*sg for q in no],clear_outer=True); m2=bpy.data.meshes.new('cut'); bm.to_mesh(m2); bm.free(); [m2.materials.append(m) for m in me.materials]; out.append(m2)
    return out
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); cam.sensor_fit='VERTICAL'; cam.clip_end=6000; cam.clip_start=.12; sc.camera=co
HIDE=[]; CROWD=[]                                                                 # HIDE: things a shot must ask for; CROWD: all copies
def shot_at(f):
    for s in SHOTS:
        if s.a<=f<s.b: return s
    raise SystemExit('no shot at %s'%f)
def frame(f):
    s=shot_at(f); NOW[0]=f
    if frame.cur is not s:
        for o in HIDE: o.hide_render=True
        for c in CROWD: c.show(False)
        for P in PEOPLE_: P.show(False)
        WI.hide(); WI.GI.sad=0.0; KEY_.hide_render=KEY2.hide_render=True; frame.cur=s
    Snow.used.clear(); r=s.act(f); NOW[1]=np.asarray(s.cam(f)[0],float)
    for q in Snow.used: q[0].draw(*q[1],**q[2])
    r.setdefault('vols',[]); r.setdefault('focus',8); return r
frame.cur=None; PEOPLE_=[]
def camera(f): s=frame.cur; return s.cam(f)
