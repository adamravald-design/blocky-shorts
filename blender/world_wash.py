# The world of "The Car Wash Opened Its Eyes": a night car wash, furry blue brushes that are alive, dad's old car, the thing with the long fingers. After kit.py, realkit.py and rig.py.
# The car looks to -Y, its floor is at z=1, the ground at z=0; 1 unit is 1/5 of a child. A brush is built with its face to -Y, its middle in (0,0,0).
D2R=math.pi/180; FROST=(9000,9100); A=np.array
_src=open(HERE+'/world_bus.py',encoding='utf-8').read(); exec(compile(_src[_src.index('def ownmat('):_src.index('PAINT=ownmat')],'ownmat','exec')); exec(compile(_src[_src.index('def text('):_src.index('def bus_body')],'text','exec'))
CARP=ownmat('carpaint','plastered_wall_04',7,'#d8452a',1.6,.0,.22,bump=.01,wear=('rusty_metal_02',(.70,.80)),coat=1.0); TRIMM=ownmat('trim','plastered_wall_04',5,'#17171a',1.0,.0,.5,bump=.03,dirt=.3)
RUBBER=ownmat('rubber','plastered_wall_04',3,'#0f0f11',.8,.0,.8,bump=.06); CHROME,_,_=mat('chrome','#c9ccd2',.14,Metallic=1.0); STEEL=ownmat('steel','rusty_metal_02',5,'#8f9aa4',.9,.3,.30,metal=.8,bump=.05)
CLOTH=ownmat('cloth','plastered_wall_04',5,'#8a5a3c',1.6,.0,.9,bump=.03,dirt=.5); CLOTH2=ownmat('cloth2','plastered_wall_04',5,'#4d3528',1.5,.0,.9,bump=.03,dirt=.5); LINER=ownmat('liner','plastered_wall_04',6,'#d8c6a6',1.6,.0,.95,bump=.015,dirt=.45)
TILE=ownmat('walltile','plastered_wall_04',9,'#3f6f78',1.5,.0,.18,bump=.03,dirt=.5,coat=.8); WETF=ownmat('wetfloor','worn_asphalt',9,'#5a6670',.9,.4,.10,bump=.05,dirt=.3,coat=1.0)
BARK=ownmat('bark','brown_mud_dry',1.6,'#b3a894',1.7,.2,.5,bump=.16,dirt=.7,coat=.35)
FOAM,_,_f=mat('foam','#f4f8ff',.55); _f.inputs['Subsurface Weight'].default_value=.35; _f.inputs['Subsurface Radius'].default_value=(.3,.35,.4)
GLAS,_,_=mat('glas','#dfeaf0',.03,Transmission_Weight=1.0,IOR=1.02,Alpha=.10); DROP,_,_=mat('drop','#ffffff',.0,Transmission_Weight=1.0,IOR=1.33)
NEONP=glow('neonp','#ff3f9e',26); NEONC=glow('neonc','#35d6ff',22); NEONG=glow('neong','#4dff8a',22); DOME=glow('dome','#ffd9a0',9); HEADL=glow('headl','#fff0d0',30); TAILL=glow('taill','#ff2010',9)
def mk1(b,n): return put(b.obj(n),(0,0,0))[0]
# ==== an eye: amber, a slit that can open and close, wet. Looks to -Y in its own space
def eyemat(n='beye'):
    m,nt,b=mat(n,'#000000',.06); L=nt.links; P=node(nt,'ShaderNodeTexCoord').outputs['Object']; vn=node(nt,'ShaderNodeVectorMath',operation='NORMALIZE'); L.new(P,vn.inputs[0]); sp=node(nt,'ShaderNodeSeparateXYZ'); L.new(vn.outputs[0],sp.inputs[0]); x,y,z=sp.outputs
    pw=node(nt,'ShaderNodeValue'); pw.outputs[0].default_value=.10; r=M2(nt,'SQRT',M2(nt,'ADD',M2(nt,'MULTIPLY',x,x),M2(nt,'MULTIPLY',z,z)))
    ang=M2(nt,'ARCTAN2',x,z); cb=node(nt,'ShaderNodeCombineXYZ'); L.new(M2(nt,'MULTIPLY',ang,9.0),cb.inputs[0]); L.new(M2(nt,'MULTIPLY',r,2.2),cb.inputs[1]); nz=node(nt,'ShaderNodeTexNoise',i_Scale=1.0,i_Detail=6); L.new(cb.outputs[0],nz.inputs['Vector']); st=nz.outputs[0]
    u=M2(nt,'ADD',r,M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',st,.5),.30)); c=mixc(nt,ramp2(nt,u,.14,.62),srgb('#ffe88a'),srgb('#ff8a12')); c=mixc(nt,ramp2(nt,u,.55,.80),c,srgb('#8a2a05')); front=M2(nt,'LESS_THAN',y,0.0)
    ir=M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',1.0,ramp2(nt,r,.76,.84)),front); c=mixc(nt,ir,srgb('#140a05'),c)
    ex=M2(nt,'DIVIDE',x,pw.outputs[0]); ez=M2(nt,'DIVIDE',z,.60); q=M2(nt,'SQRT',M2(nt,'ADD',M2(nt,'MULTIPLY',ex,ex),M2(nt,'MULTIPLY',ez,ez))); pu=M2(nt,'MULTIPLY',ramp2(nt,q,.86,1.06),M2(nt,'ADD',.0,1.0)); c=mixc(nt,M2(nt,'MULTIPLY',pu,front),srgb('#020101'),c)
    L.new(c,b.inputs['Base Color']); L.new(c,b.inputs['Emission Color']); L.new(M2(nt,'MULTIPLY',M2(nt,'MULTIPLY',ir,pu),G.get('eyeglow',1.5)),b.inputs['Emission Strength']); b.inputs['Coat Weight'].default_value=1; b.inputs['Coat Roughness'].default_value=.02; return m,pw.outputs[0]
EYEM,EYEW=eyemat()
def furmat(n,cols,rough=.42):
    m,nt,b=mat(n,cols[0],rough); L=nt.links; h=node(nt,'ShaderNodeHairInfo'); rp=node(nt,'ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].color=srgb(cols[0]); e[1].position=1; e[1].color=srgb(cols[-1])
    for i,c in enumerate(cols[1:-1]): q=e.new((i+1)/(len(cols)-1)); q.color=srgb(c)
    L.new(h.outputs['Random'],rp.inputs[0]); c=mixc(nt,ramp2(nt,h.outputs['Intercept'],.0,.55),srgb('#050a18'),rp.outputs[0]); c=mixc(nt,M2(nt,'MULTIPLY',ramp2(nt,h.outputs['Intercept'],.55,1.0),.35),c,srgb('#7fd0ff')); L.new(c,b.inputs['Base Color']); b.inputs['Coat Weight'].default_value=.6; b.inputs['Coat Roughness'].default_value=.12; return m
FURB=furmat('furb',('#0d2f86','#1a55c8','#1246a8','#2a7be0','#0f3a98','#1d62d2')); SKINB=mat('skinb','#0a1f55',.6)[0]
class Brush:
    """A brush that is an animal: a fat roller (axis x: hangs across, axis z: stands) full of soft thick strips, two eyes. pose() works out every strip anew from numbers, so any picture can be drawn alone."""
    def __init__(s,axis='x',half=5.6,rad=2.0,ln=2.5,n=5200,eyes=2.15,er=1.25,ez=.35,seed=1,m=None,out=.55):
        s.axis,s.half,s.rad,s.ln,s.eyes,s.er=axis,half,rad,ln,eyes,er; n=int(n*(.55 if G.get('fast') else 1)); g=np.random.default_rng(seed); s.n=n; s.k=8
        t=g.uniform(-1,1,n)*half; a=g.uniform(0,2*math.pi,n); s.t,s.a=t,a; s.rl=g.uniform(.72,1.12,n); s.j=g.normal(0,.16,(n,3)); s.ph=g.uniform(0,6.28,n)
        s.E=[A([-eyes,-(rad+out),ez if axis=='x' else 0]),A([eyes,-(rad+out),ez if axis=='x' else 0])]; s.ez=ez
        h=bpy.data.hair_curves.new('fur'); h.add_curves([s.k]*n); h.materials.append(m or FURB); s.o=bpy.data.objects.new('fur',h); col.objects.link(s.o); ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); u=np.tile(np.linspace(0,1,s.k),n); ra.data.foreach_set('value',(.115*(1-.45*u**3)*np.repeat(g.uniform(.7,1.2,n),s.k)).astype(np.float32)); s.h=h
        b=B(); b.cone((0,0,-half),rad,2*half,SKINB,24,r2=rad); s.core=bpy.data.objects.new('core',b.obj('core')); col.objects.link(s.core); s.R0=mu.Matrix.Rotation(math.pi/2,4,'Y') if axis=='x' else mu.Matrix()
        bm=bpy.data.meshes.new('eyeball'); import bmesh; q=bmesh.new(); bmesh.ops.create_uvsphere(q,u_segments=48,v_segments=32,radius=1.0); q.to_mesh(bm); q.free(); [setattr(p,'use_smooth',True) for p in bm.polygons]; bm.materials.append(EYEM); s.eo=[]
        for i in(0,1): o=bpy.data.objects.new('beye',bm); col.objects.link(o); s.eo.append(o)
        q=bmesh.new(); bmesh.ops.create_uvsphere(q,u_segments=40,v_segments=24,radius=1.0); bmesh.ops.delete(q,geom=[v for v in q.verts if v.co.z<-.02],context='VERTS'); lm=bpy.data.meshes.new('lid'); q.to_mesh(lm); q.free(); [setattr(p,'use_smooth',True) for p in lm.polygons]; lm.materials.append(SKINB); s.lids=[]
        for i in range(4): o=bpy.data.objects.new('lid',lm); col.objects.link(o); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.06; md.offset=1; s.lids.append(o)
        s.lf=[]
        for i in range(2):                                                         # short strips on the upper lids
            hh=bpy.data.hair_curves.new('lidfur'); nn=170; hh.add_curves([5]*nn); hh.materials.append(m or FURB); th=g.uniform(-1.45,1.45,nn); el=np.arcsin(g.uniform(.05,1,nn)); d=np.stack([np.sin(th)*np.cos(el),-np.cos(th)*np.cos(el),np.sin(el)],1); P=[]
            for j in range(5): w=j/4; P.append(d*(1.03+.34*w)+A([0,-.03,.13])*w*w*1.2+g.normal(0,.03,(nn,3))*w)
            hh.position_data.foreach_set('vector',np.stack(P,1).reshape(-1).astype(np.float32)); r_=hh.attributes.get('radius') or hh.attributes.new('radius','FLOAT','POINT'); r_.data.foreach_set('value',np.tile(np.linspace(.085,.045,5),nn).astype(np.float32)); o=bpy.data.objects.new('lidfur',hh); col.objects.link(o); s.lf.append(o)
    def pose(s,M,t=0.0,spin=0.0,fly=0.0,open_=1.0,look=None,glass=None,brow=0.0):
        """M: its place; spin: how far the roller has turned; fly 0..1: strips hang or stand straight out; open_: eyes; look: a place in the world; glass: a flat pane in front (its own y) that the strips press against; brow: + angry, - kind"""
        a=s.a+spin; c,si=np.cos(a),np.sin(a); O=np.zeros(s.n); rt=np.stack([s.t,-c*s.rad,si*s.rad],1) if s.axis=='x' else np.stack([si*s.rad,-c*s.rad,s.t],1); d=np.stack([O,-c,si],1) if s.axis=='x' else np.stack([si,-c,O],1); d=d+s.j; d/=np.linalg.norm(d,axis=1)[:,None]; L=(s.ln*s.rl)[:,None]; grav=(1-fly); P=[]
        inv=np.array(M.to_3x3().inverted()); gv=inv@A([0,0,-1.0])
        for k in range(s.k): w=k/(s.k-1); wob=.10*w*w*np.stack([np.sin(t*5+s.ph),np.cos(t*4.1+s.ph*1.7),O],1); P.append(rt+(d*(w-.30*grav*w*w)+gv*(.78*grav*w*w)+wob)*L)
        P=np.stack(P,1)
        out_=-s.E[0][1]-s.rad
        for E in s.E:                                                              # the strips part around the eyes
            q=P[:,:,[0,2]]-E[[0,2]]; r=np.linalg.norm(q,axis=2)+1e-6; fr=np.clip((-P[:,:,1]-s.rad*.35)/.8,0,1); R_=s.er*(1.16+.34*np.clip(-P[:,:,1]-(s.rad+out_+.2),0,2)); nw=np.where(r<R_,R_-.10*(1-r/R_)*R_,r); P[:,:,[0,2]]=E[[0,2]]+q*((1-fr)+fr*nw/r)[:,:,None]
        if glass is not None: P[:,:,1]=np.maximum(P[:,:,1],glass+.12+.10*np.sin(s.ph)[:,None])
        s.h.position_data.foreach_set('vector',P.reshape(-1).astype(np.float32)); s.h.update_tag(); s.o.matrix_world=M; s.core.matrix_world=M@s.R0
        for i,E in enumerate(s.E):
            p=M@V(E); Rm=M.to_3x3().to_4x4(); Lk=Rm
            if look is not None: v=(M.to_3x3().inverted()@(V(tuple(look))-p)).normalized(); yaw=max(-.6,min(.6,math.atan2(v.x,-v.y))); pit=max(-.5,min(.5,math.asin(max(-1,min(1,v.z))))); Lk=Rm@mu.Matrix.Rotation(yaw,4,'Z')@mu.Matrix.Rotation(-pit,4,'X')
            s.eo[i].matrix_world=mu.Matrix.Translation(p)@Lk@mu.Matrix.Scale(s.er,4); sg=1 if i==0 else -1; tw=mu.Matrix.Rotation(sg*brow*.42,4,'Y'); up=1.15*open_-.12; lo=.62*open_-.02
            s.lids[2*i].matrix_world=mu.Matrix.Translation(p)@Rm@tw@mu.Matrix.Rotation(-up,4,'X')@mu.Matrix.Scale(s.er*1.05,4); s.lids[2*i+1].matrix_world=mu.Matrix.Translation(p)@Rm@mu.Matrix.Rotation(math.pi+lo,4,'X')@mu.Matrix.Scale(s.er*1.045,4); s.lf[i].matrix_world=s.lids[2*i].matrix_world
# ==== dad's car, with a real inside
BELT_Z,TOP=4.25,7.75
def car():
    R.seed(4); b=B(); W=8.4; f0,f1,r1=-13.2,-6.6,8.6
    b.box((0,1.0,.95),(W-.5,14.6,.3),TRIMM); [b.box((s*(W/2-.18),1.1,2.6),(.36,15.0,3.2),CARP) for s in(-1,1)]; [b.box((s*(W/2-.42),1.1,2.6),(.14,14.6,3.0),CLOTH2) for s in(-1,1)]; [b.box((s*(W/2-.30),1.1,BELT_Z),(.62,15.0,.20),TRIMM) for s in(-1,1)]
    b.box((0,(f0+f1)/2,2.5),(W-.1,f1-f0,3.0),CARP); b.box((0,(f0+f1)/2+.3,4.0),(W-1.2,f1-f0-.9,.5),CARP); b.box((0,r1-.2,2.6),(W-.1,.5,3.3),CARP); b.box((0,r1-1.05,BELT_Z-.02),(W-.9,1.5,.18),CLOTH2)         # hood, tail, the shelf under the rear window
    b.box((0,1.55,TOP+.14),(W-1.7,11.2,.26),CARP); b.box((0,1.55,TOP-.04),(W-1.9,11.0,.12),LINER); [b.box((s*(W/2-.98),1.55,TOP-.02),(.42,11.2,.42),CARP,(0,s*.5,0)) for s in(-1,1)]
    def post(p,q,w,m): p,q=V(p),V(q); d=q-p; b.box((0,0,0),(w[0],w[1],d.length+.1),m,M=mu.Matrix.Translation((p+q)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    for s in(-1,1):
        post((s*3.95,-6.7,BELT_Z),(s*3.15,-4.0,TOP),(.42,.34),CARP); post((s*3.70,-6.6,BELT_Z),(s*2.98,-4.0,TOP-.1),(.22,.30),LINER)
        for y,w in((.05,.55),(4.95,.6)): post((s*3.98,y,BELT_Z),(s*3.30,y,TOP),(.24,w),TRIMM); post((s*3.80,y,BELT_Z),(s*3.12,y,TOP),(.14,w*.9),LINER)
        post((s*3.92,8.45,BELT_Z),(s*3.18,7.15,TOP),(.42,.5),CARP); post((s*3.70,8.35,BELT_Z),(s*3.0,7.1,TOP-.1),(.22,.42),LINER)
        b.cone((s*4.25,-10.4,1.35),1.45,.5,RUBBER,28,ax=mu.Matrix.Rotation(math.pi/2,4,'Y')) ; b.cone((s*4.25,5.6,1.35),1.45,.5,RUBBER,28,ax=mu.Matrix.Rotation(math.pi/2,4,'Y')); [b.cone((s*4.32-.02*s,y,1.35),.85,.5,CHROME,20,ax=mu.Matrix.Rotation(math.pi/2,4,'Y')) for y in(-10.4,5.6)]
        b.cone((s*2.9,f0-.05,2.9),.85,.35,CHROME,24,ax=mu.Matrix.Rotation(math.pi/2,4,'X')); b.cone((s*2.9,f0-.25,2.9),.68,.25,HEADL,24,ax=mu.Matrix.Rotation(math.pi/2,4,'X')); b.box((s*3.3,r1+.1,3.3),(1.2,.2,.8),TAILL); b.box((s*4.75,-5.6,4.65),(1.1,.4,.8),CARP); b.box((s*4.3,-5.6,4.4),(.5,.2,.2),TRIMM)
        [b.box((s*(W/2+.02),y,3.55),(.10,1.0,.16),CHROME) for y in(-.9,4.0)]; b.box((s*(W/2+.02),1.0,2.05),(.08,14.8,.14),CHROME)
    b.box((0,f0-.02,2.7),(3.6,.3,1.1),TRIMM); [b.box((0,f0-.2,2.3+.2*k),(3.5,.1,.07),CHROME) for k in range(5)]; b.box((0,f0-.2,1.35),(W+.1,.6,.55),CHROME); b.box((0,r1+.2,1.35),(W+.1,.6,.55),CHROME)
    b.box((0,-4.05,TOP-.02),(6.5,.35,.4),CARP); b.box((0,7.15,TOP-.02),(6.5,.35,.4),CARP); b.box((0,7.0,TOP-.12),(6.2,.3,.3),LINER); b.box((0,8.45,BELT_Z+.06),(7.6,.3,.22),TRIMM); b.box((0,-6.65,BELT_Z+.02),(7.8,.4,.3),TRIMM)
    # inside: seats, dashboard, wheel, lamp
    W0=mu.Matrix.Translation((2.15,-4.35,4.15))@mu.Matrix.Rotation(-1.15,4,'X'); q=[(1.05*math.cos(k*math.pi/16),1.05*math.sin(k*math.pi/16)) for k in range(32)]
    for k in range(32): (x0,y0),(x1,y1)=q[k],q[(k+1)%32]; d=V((x1-x0,y1-y0,0)); b.cone((0,0,0),.11,d.length*1.08,TRIMM,10,M=W0@mu.Matrix.Translation((x0,y0,0))@d.to_track_quat('Z','Y').to_matrix().to_4x4(),r2=.11)
    b.box((0,0,0),(2.0,.26,.12),TRIMM,M=W0); b.box((0,-.5,0),(.26,1.0,.12),TRIMM,M=W0); b.cone((0,0,-1.3),.14,1.35,TRIMM,10,M=W0,r2=.14)
    b.box((0,4.2,1.65),(6.6,2.7,1.3),CLOTH); b.box((0,5.75,3.35),(6.6,.75,3.0),CLOTH,(-.16,0,0)); [b.box((x,5.35,3.4),(.10,.12,2.5),CLOTH2,(-.16,0,0)) for x in(-1.35,1.35)]; [b.box((x,2.86,1.7),(.10,.12,1.1),CLOTH2) for x in(-1.35,1.35)]
    for x in(-2.15,2.15): b.box((x,-2.1,1.65),(2.5,2.6,1.3),CLOTH); b.box((x,-.65,3.3),(2.5,.7,3.0),CLOTH,(-.14,0,0)); b.box((x,-.35,5.25),(1.4,.45,.85),CLOTH,(-.10,0,0)); [b.cone((x+q,-.40,4.6),.06,.5,CHROME,8) for q in(-.35,.35)]
    b.box((0,-5.7,3.5),(7.2,1.5,1.5),TRIMM); b.box((0,.6,TOP-.13),(1.3,.7,.16),TRIMM); b.box((0,.6,TOP-.22),(1.0,.45,.10),DOME)
    return b.obj('car')
def panes():                                                                       # name: corner, along, up (all inside the holes of the car)
    q={'rear':((-3.62,8.40,BELT_Z+.15),(7.24,0,0),(0,-1.22,3.32)),'front':((-3.72,-6.62,BELT_Z+.12),(7.44,0,0),(0,2.55,3.32))}
    for s,n in((-1,'L'),(1,'R')): q['b'+n]=((s*3.93,.30,BELT_Z+.08),(0,4.4,0),(-s*.68,0,3.36)); q['f'+n]=((s*3.93,-5.6,BELT_Z+.08),(0,5.4,0),(-s*.68,0,3.36)); q['c'+n]=((s*3.93,5.25,BELT_Z+.08),(0,2.4,0),(-s*.68,0,3.36))
    return {k:tuple(V(x) for x in v) for k,v in q.items()}
def glass(b,only=None): 
    for k,(p,u,v) in panes().items():
        if only and k not in only: continue
        s=.74 if k in('rear','front') else 1.0; d=u*(1-s)/2 if k in('rear','front') else V((0,0,0)); n=u.cross(v).normalized()*.03; b.quad([p+n,p+u+n,p+u-d+v+n,p+d+v+n],GLAS)
def wet(b,k,n,rs,seed,side=1,foam=0,hole=None):                                    # drops and foam on a pane, on its outer side
    R.seed(seed); p,u,v=panes()[k]; N=u.cross(v).normalized()*side
    for _ in range(n):
        a,c=R.random(),R.random(); r=rs*(.35+R.random()**4*2.2); 
        if k in('rear','front') and abs(a-.5)>.5-.13*c-.02: continue
        q=p+u*a+v*c; M_=mu.Matrix.Translation(q+N*.05)@N.to_track_quat('Z','Y').to_matrix().to_4x4(); b.blob((0,0,0),(r,r*R.uniform(1,1.5),r*.45),DROP,1,.06,1,M_)
    for _ in range(foam):
        a,c=R.random(),R.random()**1.8
        if R.random()<.5: a=a**2.2*.5 if R.random()<.5 else 1-a**2.2*.5; c=R.random()
        if hole and hole(a,c): continue
        q=p+u*a+v*c+N*.10; [b.blob(q+V((R.gauss(0,.16),R.gauss(0,.08),R.gauss(0,.16))),(R.uniform(.05,.17),)*3,FOAM,2,.06) for _ in range(5)]
# ==== the thing from the forest: long thin fingers, more joints than a hand should have
def fingers(b,pts,r=.13):                                                          # one finger through these places
    for i,(p,q) in enumerate(zip(pts,pts[1:])): p,q=V(p),V(q); d=q-p; w=r*(1-.13*i); b.cone((0,0,0),w,d.length,BARK,9,M=mu.Matrix.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4(),r2=w*(.80 if i<len(pts)-2 else .12)); b.blob(p,(w*1.45,)*3,BARK,2,.20,3)
# ==== the wash itself
def tunnel(L0=-60,L1=48,w=12.5,h=15):
    s=2 if G.get('fast') else 1; x=np.linspace(-w,w,60//s); y=np.linspace(L0,L1,240//s); X,Y=np.meshgrid(x,y,indexing='ij'); grid('floor',X,Y,.05*(fbm(X*.35,Y*.35,3,4)-.5)-.10*np.exp(-(X/1.2)**4),WETF); b=B(); R.seed(8)
    for sd in(-1,1):
        for i in range(int((L1-L0)/3)):
            for j in range(5): b.box((sd*(w+.25),L0+1.5+i*3,1.5+j*3),(.5,2.94,2.94),TILE)
        b.box((sd*3.9,(L0+L1)/2,.18),(.35,L1-L0,.36),STEEL)
    b.box((0,(L0+L1)/2,h+.3),(2*w,L1-L0,.5),TRIMM)
    for k,x in enumerate((-8,-7.2,6.8,8.4)): b.cone((x,L0,h-.9-.25*(k%2)),.22,L1-L0,STEEL,10,ax=mu.Matrix.Rotation(-math.pi/2,4,'X'))
    return mk1(b,'tunnel')
def arch(y,m,w=11.2,h=13.2):
    b=B(); [b.box((s*w,y,h/2),(.9,1.1,h),STEEL) for s in(-1,1)]; b.box((0,y,h),(2*w+.9,1.1,.9),STEEL); [b.cone((s*(w-.62),y,.8),.13,h-1.6,m,12) for s in(-1,1)]; b.cone((-w+.8,y,h-.62),.13,2*w-1.6,m,12,ax=mu.Matrix.Rotation(math.pi/2,4,'Y')); [b.cone((s*(w-.7),y-.6,z),.10,.4,CHROME,8,ax=mu.Matrix.Rotation(s*math.pi/2,4,'Y')) for s in(-1,1) for z in(3,6,9)]; return mk1(b,'arch')
